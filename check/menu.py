"""Tries the front page of the packed game: picking a cat with the mouse, the keyboard and a controller, the cat in every level, unlocking the other cats, and saved games from older builds.
Build first, then:   python3 check/menu.py [folder for pictures]   Needs Python with Playwright and Chrome."""
import asyncio, os, shutil, sys
from playwright.async_api import async_playwright
PAGE = 'file://' + os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../out/Cat game.html'); PICS = sys.argv[1] if len(sys.argv) > 1 else None; bad = 0
def ok(c, name, note=''):
    global bad; bad += not c; print('  ' + ('ok' if c else 'FAIL').ljust(5) + name + (f'  {note}' if note != '' else ''))
PAD = '''window.PAD={connected:true,buttons:Array.from({length:17},()=>({pressed:false,value:0})),axes:[0,0,0,0]};navigator.getGamepads=()=>window.PAD_ON||parent.PAD_ON?[parent.PAD||PAD]:[];'''
CHOSEN = "()=>document.querySelector('.pick[aria-checked=true]').dataset.cat"
async def main():
    async with async_playwright() as p:
        exe = None if os.environ.get('CI') else next((x for x in (shutil.which('google-chrome'), shutil.which('chromium')) if x), None); b = await p.chromium.launch(executable_path=exe, args=['--no-sandbox', '--allow-file-access-from-files']); er = []
        c = await b.new_context(viewport={'width': 1280, 'height': 900}); await c.add_init_script(PAD); g = await c.new_page(); g.set_default_timeout(5000); g.on('pageerror', lambda e: er.append(str(e))); await g.goto(PAGE); await g.wait_for_timeout(400)
        shot = lambda n: g.screenshot(path=f'{PICS}/{n}.png') if PICS else asyncio.sleep(0)
        async def press(i):
            await g.evaluate('i=>{PAD_ON=1;PAD.buttons[i]={pressed:true,value:1}}', i); await g.wait_for_timeout(80); await g.evaluate('i=>{PAD.buttons[i]={pressed:false,value:0}}', i); await g.wait_for_timeout(80)
        cats = await g.evaluate('Object.keys(CATS)'); need = await g.evaluate('Object.values(CATS).map(c=>c.need)'); last = cats[-1]; levels = await g.evaluate('LEVELS.length')
        print('\nThe front page'); ok(await g.evaluate(CHOSEN) == cats[0], 'the first cat is chosen at the start')
        for i in range(1, len(cats)):
            q = g.locator('.pick').nth(i); say = (await q.inner_text()).replace('\n', ' '); ok(await q.get_attribute('aria-disabled') == 'true' and str(need[i]) in say, f'{cats[i]} is locked and says how many things are left', say)
            await q.click(force=True); ok(await g.evaluate(CHOSEN) == cats[0], f'a click on {cats[i]} does nothing yet')
        await shot('menu'); await g.evaluate('joined=Object.keys(CATS);show()'); await g.locator('.pick').nth(1).click(); ok(await g.evaluate(CHOSEN) == cats[1], 'a click picks a cat that has joined')
        await g.locator('.pick').nth(1).focus(); await g.keyboard.press('ArrowLeft'); ok(await g.evaluate(CHOSEN) == cats[0], 'arrow keys pick a cat'); await g.keyboard.press('ArrowDown'); ok(await g.evaluate("document.activeElement.dataset.i") == '0', 'down goes to the levels'); await g.keyboard.press('ArrowRight'); ok(await g.evaluate("document.activeElement.dataset.i") == '1', 'right goes to the next level')
        for _ in range(levels): await g.keyboard.press('ArrowUp')
        ok(await g.evaluate('document.activeElement.dataset.cat') == cats[0], 'up goes back to the chosen cat')
        await press(15); ok(await g.evaluate(CHOSEN) == cats[1], 'the controller picks a cat'); await press(13); await press(0); await g.wait_for_timeout(700); ok(await g.evaluate('!!frame'), 'the controller starts a level')
        await g.evaluate('PAD_ON=0;menu()')
        print('\nDesktop replay')
        ok(not await g.locator('[data-watch-i="0"]').is_visible(), 'mobile replay entry is hidden on desktop')
        await g.locator('[data-i="0"]').click()
        q = g.frame_locator('iframe'); await q.locator('#wait').wait_for(state='hidden'); f = g.frames[-1]
        await f.wait_for_function('window.__game && __game.mode === "play" && document.getElementById("wait").hidden')
        ok(not await q.locator('#mobile-watch').is_visible(), 'mobile replay controls are hidden on desktop')
        await q.locator('#watch').click()
        await f.wait_for_function('__game.mode === "demo"')
        ok(await q.locator('#hint').is_visible(), 'desktop Watch a run starts the original demo')
        await q.locator('#hint').click()
        await f.wait_for_function('__game.mode === "play"')
        ok(await q.locator('#hint').is_hidden(), 'desktop demo hint returns to play')
        await g.evaluate('menu()')
        print('\nEvery cat in every level')
        for i in range(levels):
            for k in cats:
                await g.evaluate('([i,k])=>{cat=k;play(i)}', [i, k]); await g.wait_for_timeout(500); f = g.frames[-1]
                for _ in range(40):
                    if await f.evaluate("!!window.__game&&document.getElementById('wait').hidden&&__game.mode==='play'"): break
                    await g.wait_for_timeout(100)
                q = await f.evaluate('SPR.sit0'); mode = await f.evaluate('__game.mode')          # the level got this cat's pictures, and they are where the level looks for them
                same = await g.evaluate("""async([i,k,q])=>{const get=async(u,x,y)=>{const m=new Image;m.src=u;await m.decode();const c=document.createElement('canvas');c.width=72;c.height=64;const v=c.getContext('2d');v.drawImage(m,-x,-y);return v.getImageData(0,0,72,64).data.join()};
                    return frame.srcdoc.includes(SHEETS[i][k])&&await get(SHEETS[i][k],q[0],q[1])===await get(POSES[k].sit0,0,0)}""", [i, k, q]); ok(mode == 'play' and same, f'level {i + 1} plays with {k}')
                if PICS: await g.screenshot(path=f'{PICS}/level{i + 1}-{k}.png')
        print('\nUnlocking')
        await g.evaluate('()=>{cat=Object.keys(CATS)[0];off={};joined=[];save();show();play(0)}'); await g.wait_for_timeout(700); f = g.frames[-1]
        n = await f.evaluate('''()=>{const G=__game,N=['l','r','u','d','jump'];let prev={};for(const t of DEMO.split(' ')){const c=t.charCodeAt(0)-48,n=+t.slice(1),q=c%9,x=Math.floor(q/3)-1,y=q%3-1,now={l:x<0,r:x>0,u:y<0,d:y>0,jump:c>=9};for(const k of N)if(!!prev[k]!==now[k])G.press(k,now[k]);prev=now;G.step(n)}for(const k of N)G.press(k,false);return G.s.off.filter(Boolean).length}'''); await g.wait_for_timeout(400)
        ok(n > 0 and await g.evaluate('total()') == n, 'things knocked off in a level are counted on the front page', n); await g.evaluate('play(0)'); await g.wait_for_timeout(900); ok(await g.evaluate('total()') == n, 'starting the level again keeps the count')
        await g.evaluate("i=>play(i)", levels - 1); await g.wait_for_timeout(900); await g.frames[-1].evaluate('LEVEL.knocks.forEach((_,i)=>__game.s.off[i]=true)'); await g.wait_for_timeout(400); ok(await g.evaluate('total()') == n, 'the test room does not count')
        i = 0
        for k in cats[1:]:
            while i < levels - 1 and await g.evaluate('k=>locked(k)', k):
                await g.evaluate('i=>play(i)', i); await g.wait_for_timeout(900)
                for q in range(await g.frames[-1].evaluate('LEVEL.knocks.length')):          # one at a time, to stop where the cat joins
                    if not await g.evaluate('k=>locked(k)', k): break
                    had = await g.evaluate('total()'); new = await g.evaluate('([i,q])=>!(off[KEYS[i]]||[]).includes(q)', [i, q]); await g.frames[-1].evaluate('q=>{__game.s.off[q]=true}', q)
                    if new: await g.wait_for_function('n=>total()>n', arg=had)          # the level reports it a moment later
                else: i += 1
            say = await g.inner_text('#news'); ok(await g.evaluate('total()') == need[cats.index(k)] and k in say.lower(), f'{k} joins at {need[cats.index(k)]}, and the game says so', say); await shot('unlock-' + k)
        await g.evaluate('menu()'); await g.locator('.pick').nth(2).click(); await g.reload(); await g.wait_for_timeout(400); ok(await g.evaluate(CHOSEN) == last, 'the unlocked cat and the choice are still there after a reload'); await shot('unlocked')
        print('\nSaved games from older builds')
        for name, d, chosen, free in (('Charlie chosen, 5 knocked off', {'cat': 'charlie', 'off': {'level1': [0, 1, 2, 3, 4]}}, 'wonton', ['wonton']), ('Charlie chosen, 14 knocked off', {'cat': 'charlie', 'off': {'page': [*range(14)]}}, 'wonton', ['wonton']), ('Biscuit already joined at 15', {'cat': 'biscuit', 'off': {'page': [*range(15)]}}, 'biscuit', cats), ('a broken save', {'cat': 'x', 'off': 3, 'joined': 'x'}, 'wonton', ['wonton'])):
            await g.evaluate("d=>localStorage.setItem('cat-game',JSON.stringify(d))", d); await g.reload(); await g.wait_for_timeout(300); got = await g.evaluate('Object.keys(CATS).filter(c=>!locked(c))'); ok(await g.evaluate(CHOSEN) == chosen and got == free, name, f'{chosen} chosen, free: {", ".join(got)}')
            await g.evaluate('save()'); await g.reload(); await g.wait_for_timeout(300); ok(await g.evaluate('Object.keys(CATS).filter(c=>!locked(c))') == free, '  and the same after saving again')
        await c.close()
        for n, w, h in (('phone', 390, 844), ('small phone', 360, 640)):
            c = await b.new_context(viewport={'width': w, 'height': h}, has_touch=True, is_mobile=True); g = await c.new_page(); g.set_default_timeout(5000); g.on('pageerror', lambda e: er.append(str(e))); await g.goto(PAGE); await g.wait_for_timeout(300); ok(not await g.evaluate('document.documentElement.scrollWidth>innerWidth'), f'the front page fits a {n}')
            if PICS: await g.screenshot(path=f'{PICS}/{n}.png')
            await c.close()
        ok(not er, 'no errors', '; '.join(er[:3])); await b.close()
asyncio.run(main()); print('\n' + ('FAILED, ' + str(bad) if bad else 'PASSED.')); sys.exit(bad > 0)
