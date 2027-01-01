"""Test the actual Pages bundle under a project subpath; Chromium touch + WebKit when installed."""
import asyncio
import functools
import http.server
import os
from pathlib import Path
import shutil
import sys
import threading
from playwright.async_api import async_playwright

class Handler(http.server.SimpleHTTPRequestHandler):
    # Simulate a newly deployed HTML and service-worker version without altering the bundle.
    version = 0
    def log_message(self, *args): pass
    def do_GET(self):
        if self.version and self.path in ('/pages/', '/pages/index.html', '/pages/service-worker.js'):
            name = 'service-worker.js' if self.path.endswith('.js') else 'index.html'
            payload = (Path('out/pages') / name).read_bytes()
            if name.endswith('.js'):
                payload = payload.replace(b"const CACHE = PREFIX + '", b"const CACHE = PREFIX + 'test-update-")
            else:
                payload = payload.replace(b'<title>Cat game</title>', b'<title>Cat game</title><meta name="test-deploy" content="new">', 1)
            self.send_response(200)
            self.send_header('Content-Type', 'application/javascript' if name.endswith('.js') else 'text/html')
            self.send_header('Content-Length', str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
        else:
            super().do_GET()

server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Handler, directory='out'))
threading.Thread(target=server.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{server.server_port}/pages/'

async def level(page, i, watch=False):
    attr = 'data-watch-i' if watch else 'data-i'
    button = page.locator(f'[{attr}="{i}"]')
    if watch:
        r = await button.bounding_box()
        assert r and r['height'] >= 44, (i, r)
    await button.tap()
    f = page.frame_locator('iframe')
    await f.locator('#wait').wait_for(state='hidden')
    frame = page.frames[-1]
    await frame.wait_for_function('mode => window.__game && __game.mode === mode && !document.getElementById("mobile-watch").disabled', arg='demo' if watch else 'play')
    return f, frame

async def layout(page, f, watching=False):
    selectors = ['#game', '.mobile-nav button:first-child', '#mobile-watch']
    if watching:
        await f.locator('#touch').wait_for(state='hidden')
        await f.locator('#hint').wait_for(state='visible')
    else:
        await f.locator('#touch').wait_for(state='visible')
        selectors += ['#dpad', '#t-jump']
    for selector in selectors:
        q = f.locator(selector)
        assert await q.is_visible(), selector
        r = await q.bounding_box()
        size = page.viewport_size
        assert r and r['x'] >= -1 and r['y'] >= -1 and r['x']+r['width'] <= size['width']+1 and r['y']+r['height'] <= size['height']+1, (selector, r, size)

async def watch_progress(page, frame):
    # Advance the real recorded demo until it knocks something off. Demo-only
    # collectibles must never unlock cats or modify the persisted save.
    before = await page.evaluate("({count:total(),save:localStorage.getItem('cat-game')})")
    knocked = await frame.evaluate("""() => {
        for(let i=0;i<100 && !__game.s.off.some(Boolean);i++) __game.step(30);
        return __game.s.off.filter(Boolean).length;
    }""")
    assert knocked > 0, 'the recorded demo knocked something off'
    await page.wait_for_timeout(250)
    assert await page.evaluate("({count:total(),save:localStorage.getItem('cat-game')})") == before
    assert await frame.evaluate('__game.mode') == 'demo'

async def multitouch(context, page, f, frame):
    # Real simultaneous touch contacts in Chromium, with distinct pointer IDs.
    session = await context.new_cdp_session(page)
    d = await f.locator('#dpad').bounding_box()
    j = await f.locator('#t-jump').bounding_box()
    p = {'x': d['x']+d['width']*.82, 'y': d['y']+d['height']/2, 'id': 1}
    q = {'x': j['x']+j['width']/2, 'y': j['y']+j['height']/2, 'id': 2}
    await frame.evaluate('__game.start(0)')
    await page.wait_for_timeout(150)
    x, y = await frame.evaluate('[__game.s.x,__game.s.y]')
    await session.send('Input.dispatchTouchEvent', {'type':'touchStart','touchPoints':[p]})
    # Chromium's CDP touch implementation applies the event to the listed IDs.
    # Add the jump contact without starting the existing direction contact again.
    await session.send('Input.dispatchTouchEvent', {'type':'touchStart','touchPoints':[q]})
    await page.wait_for_timeout(130)
    a, b = await frame.evaluate('[__game.s.x,__game.s.y]')
    assert a > x and b < y, (x,y,a,b)
    assert await f.locator('#t-jump').evaluate("e=>e.classList.contains('on')"), 'jump contact is held'
    assert await f.locator('#knob').evaluate('e=>!!e.style.transform'), 'direction contact is held'
    # A nonempty touchEnd lists contacts to release, NOT contacts to keep.
    # Release jump (q) while keeping direction (p) active.
    await session.send('Input.dispatchTouchEvent', {'type':'touchEnd','touchPoints':[q]})
    await page.wait_for_timeout(100)
    assert not await f.locator('#t-jump').evaluate("e=>e.classList.contains('on')"), 'jump released independently'
    assert await f.locator('#knob').evaluate('e=>!!e.style.transform'), 'direction still held'
    await session.send('Input.dispatchTouchEvent', {'type':'touchCancel','touchPoints':[]})
    await page.wait_for_timeout(50)
    assert not await f.locator('#knob').evaluate('e=>!!e.style.transform')
    await session.detach()

async def run(browser, label, real_multi=False):
    for width,height in [(393,852),(852,393),(360,640),(640,360)]:
        context = await browser.new_context(viewport={'width':width,'height':height}, has_touch=True, is_mobile=True, device_scale_factor=3)
        page = await context.new_page()
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        await page.goto(URL)
        await page.wait_for_function('!!navigator.serviceWorker.controller', timeout=30000)
        assert await page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        count = await page.locator('[data-i]').count()
        for i in range(count):
            # Every level has a direct replay entry point, including the test room.
            f, frame = await level(page,i,watch=True)
            await layout(page,f,watching=True)
            assert await f.locator('#mobile-watch').inner_text() == 'Play'
            if i == 0:
                await watch_progress(page,frame)
            await f.locator('#mobile-watch').tap()
            await frame.wait_for_function('__game.mode === "play"')
            assert await f.locator('#mobile-watch').inner_text() == 'Watch a run'
            await layout(page,f)
            # Keep the original regression for direct play on every level.
            await f.locator('.mobile-nav button:first-child').tap()
            await page.locator('iframe').wait_for(state='detached')
            f, frame = await level(page,i)
            await layout(page,f)
            if i == 0:
                await f.locator('#mobile-watch').tap()
                await frame.wait_for_function('__game.mode === "demo"')
                await layout(page,f,watching=True)
                # The existing demo hint remains a supported way to start playing.
                await f.locator('#hint').tap()
                await frame.wait_for_function('__game.mode === "play"')
                await layout(page,f)
                if real_multi: await multitouch(context,page,f,frame)
                else:
                    await frame.evaluate('__game.start(0)')
                    await page.wait_for_timeout(150)
                    y = await frame.evaluate('__game.s.y')
                    await f.locator('#t-jump').tap()
                    await page.wait_for_timeout(80)
                    assert await frame.evaluate('__game.s.y') < y
            await f.locator('.mobile-nav button:first-child').tap()
            await page.locator('iframe').wait_for(state='detached')
        # Persist user progress and verify offline navigation uses cached HTML.
        await page.evaluate("localStorage.setItem('cat-game',JSON.stringify({cat:'charlie',joined:['charlie'],off:{level1:[0]}}))")
        await context.set_offline(True)
        await page.reload()
        assert await page.locator('.pick[aria-checked=true]').get_attribute('data-cat') == 'charlie'
        f, frame = await level(page,0,watch=True)
        await layout(page,f,watching=True)
        # It is possible to leave a replay without starting the level.
        await f.locator('.mobile-nav button:first-child').tap()
        await page.locator('iframe').wait_for(state='detached')
        f, frame = await level(page,0,watch=True)
        await f.locator('#mobile-watch').tap()
        await frame.wait_for_function('__game.mode === "play"')
        await layout(page,f)
        assert not errors, errors
        if width == 393:
            await f.locator('.mobile-nav button:first-child').tap()
            await page.locator('iframe').wait_for(state='detached')
            await context.set_offline(False)
            Handler.version = 1
            try:
                await page.reload()
                assert await page.locator('meta[name="test-deploy"]').count() == 1
                await page.evaluate('async()=>{const r=await navigator.serviceWorker.ready; await r.update()}')
                await page.wait_for_function("async()=> (await caches.keys()).filter(k=>k.includes('cat-game:')).length === 1 && (await caches.keys()).some(k=>k.includes('test-update-'))")
                await context.set_offline(True)
                await page.reload()
                assert await page.locator('meta[name="test-deploy"]').count() == 1
                assert await page.locator('.pick[aria-checked=true]').get_attribute('data-cat') == 'charlie'
            finally:
                Handler.version = 0
        await context.close()
        print(f'PASS {label} {width}x{height}: all {count} levels, watch/play, menu, offline and progress', flush=True)

async def main():
    async with async_playwright() as p:
        only = sys.argv[1] if len(sys.argv) > 1 else ''          # chromium or webkit. Both without a name
        assert only in ('', 'chromium', 'webkit'), only
        exe = None if os.environ.get('CI') else next((x for x in (shutil.which('google-chrome'),shutil.which('chromium')) if x),None)
        if only != 'webkit':
            b = await p.chromium.launch(executable_path=exe,args=['--no-sandbox'])
            await run(b,'Chromium',True)
            await b.close()
        if only == 'chromium': return
        if Path(p.webkit.executable_path).exists():
            b = await p.webkit.launch()
            await run(b,'WebKit')
            await b.close()
        elif os.environ.get('CI') or only:
            raise RuntimeError('WebKit is required in CI')
        else:
            print('SKIP WebKit: install using python -m playwright install webkit')

asyncio.run(main())
