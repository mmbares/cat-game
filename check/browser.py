"""Plays a level's page in a real browser: buttons, end screen, the reaction, phone and desktop layout.
Needs Python with Playwright and Chrome:   python3 browser.py [folder of the level]   (check.js needs neither)"""
import asyncio, http.server, os, shutil, sys, threading
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); GAME = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else next(d for d in (HERE + '/../page', HERE + '/..') if os.path.exists(d + '/index.html')); bad = 0
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=GAME, **k)
    def log_message(s, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Q); threading.Thread(target=srv.serve_forever, daemon=True).start(); U = f'http://127.0.0.1:{srv.server_port}/index.html'
def ok(c, name, note=''):
    global bad; bad += not c; print('  ' + ('ok' if c else 'FAIL').ljust(5) + name + (f'  {note}' if note != '' else ''))
async def main():
    async with async_playwright() as p:
        exe = next((x for x in (shutil.which('google-chrome'), shutil.which('chromium')) if x), None); b = await p.chromium.launch(executable_path=exe, args=['--no-sandbox']); er = []
        print('\n8. The page in a browser'); g = await b.new_page(viewport={'width': 1280, 'height': 900}); g.on('pageerror', lambda e: er.append(str(e))); await g.add_init_script("window.requestAnimationFrame=f=>0"); await g.goto(U); await g.wait_for_timeout(900)
        r = await g.evaluate('''()=>{const G=__game,names=['l','r','u','d','jump'],bird=[],toast=[],flit=[],pl=new Set();G.start(0);let prev={},last=0;for(const t of DEMO.split(' ')){const c=t.charCodeAt(0)-48,n=+t.slice(1),q=c%9,x=Math.floor(q/3)-1,y=q%3-1,now={l:x<0,r:x>0,u:y<0,d:y>0,jump:c>=9};for(const k of names)if(!!prev[k]!==now[k])G.press(k,now[k]);prev=now;for(let i=0;i<n;i++){G.step(1);pl.add(G.place);if(G.toast&&G.toast[0]===1)toast.push(G.s.x);if(G.flit&&G.flit[0]&&G.flit[1]===0)flit.push(G.s.x);if(G.bird&&G.bird.st!==last){bird.push([last,G.bird.st,G.s.y]);last=G.bird.st;}}}for(const k of names)G.press(k,false);const m=[G.mode,G.s.won,G.s.off.filter(Boolean).length,pl.size];G.step(60);return {m,bird:G.bird?bird:null,toast,flit:G.flit?flit:null}}''')
        lv = await g.evaluate('Object.keys(LEVEL)')
        ok(r['m'][0] == 'won' and r['m'][1] == 1, 'the whole level, played with the buttons', f"{r['m'][2]} knocked off, {r['m'][3]} places visited"); ok([q[:2] for q in r['bird']][:3] == [[0, 1], [1, 2], [2, 3]] and r['bird'][0][2] == 690, 'the bird waits, bolts when the cat lands on its roof, and leaves') if r['bird'] is not None else ok(len(r['flit']) == 1, 'the butterflies take off once when the cat lands on the planter') if r['flit'] is not None else 'toaster' not in lv or ok(len(r['toast']) == 1, 'the toast pops up once when the cat lands beside the toaster')
        await g.wait_for_timeout(1800); e = await g.evaluate("[document.getElementById('over').hidden,document.getElementById('done').textContent]"); ok(not e[0] and bool(e[1]), 'the end screen comes up', e[1])
        k = await g.evaluate("()=>{const n=__game.s.off.filter(Boolean).length;document.getElementById('keep').click();__game.step(40);return [__game.mode,__game.s.on>=0,__game.s.off.filter(Boolean).length===n]}"); ok(k == ['play', True, True], '"Keep looking" puts the cat back on the roof and keeps the count')
        k = await g.evaluate("()=>{const G=__game,o=[];for(let i=0;i<LEVEL.starts.length;i++){G.start(i);G.step(30);const p=LEVEL.spots[LEVEL.starts[i].spot];o.push(G.s.on>=0&&Math.abs(G.s.x-p.x)<2);}G.start(LEVEL.starts.length>2?2:1);G.press('l',1);for(let i=0;i<400&&G.s.y<LEVEL.plats[0].y-40;i++)G.step(1);G.press('l',0);document.getElementById('back').click();G.step(40);const p=LEVEL.spots[Math.max(0,G.s.spot)];return [o.every(Boolean),Math.abs(G.s.x-p.x)<2&&Math.abs(G.s.y-p.y)<3]}"); ok(k[0], 'every "Start somewhere else" button works'); ok(k[1], '"Back to the last window" works')
        # stand the cat to the right of every wall and piece of furniture, facing it, and see that nothing of the cat is drawn over its front
        k = await g.evaluate('''()=>{const G=__game,L=LEVEL,o=[],seen=new Set;let n=0;G.start(0);for(const w of L.walls){const e=NEAR.edge(L,w);if(w.look==='none'||w.edge===0||(typeof live==='function'&&!live(w,G.s)))continue;for(const q of L.plats){const x=w.x1+7,y=q.y;if(q.rope||q.after!==undefined||q.x0>x+6||q.x1<x-6||y<=w.y0+14||y>w.y1+2||seen.has(x+','+y)||inside(L,x,y,G.s))continue;seen.add(x+','+y);
            for(const face of [-1,1]){Object.assign(G.s,{x,y,vx:0,vy:0,rx:0,ry:0,climb:-1,on:-1,face,won:0});G.step(40);const s=G.s;if(Math.abs(s.x-x)>2||Math.abs(s.y-y)>2)continue;n++;const cx=Math.round(G.cam.x),cy=Math.round(G.cam.y),x0=Math.max(0,x-60-cx),x1=e-cx,y0=Math.max(0,Math.max(y-46,w.y0+11)-cy),y1=Math.min(y+4,w.y1)-cy;if(x1<=x0||y1<=y0)continue;const pic=()=>G.view.getContext('2d').getImageData(x0,y0,x1-x0,y1-y0).data;const a=pic(),keep=s.x;s.x=-900;G.step(0);const b=pic();s.x=keep;let d=0;for(let i=0;i<a.length;i+=4)if(a[i]!==b[i]||a[i+1]!==b[i+1]||a[i+2]!==b[i+2])d++;if(d)o.push(`${w.use} at ${x}, ${y}: ${d} pixels`)}}}return [n,o]}''')
        ok(k[0] > 0 and not k[1], 'the cat is never drawn over the front of a wall or furniture on its left', '; '.join(k[1][:4]) or f'{k[0]} places')
        await g.close()
        for n, w, h, t in (('desktop', 1280, 900, False), ('phone', 390, 844, True), ('small phone', 360, 640, True)):
            c = await b.new_context(viewport={'width': w, 'height': h}, has_touch=t, is_mobile=t); g = await c.new_page(); g.on('pageerror', lambda e: er.append(str(e))); await g.goto(U); await g.wait_for_timeout(1500); ok(not await g.evaluate('document.documentElement.scrollWidth>innerWidth') and await g.evaluate('__game.mode') == 'demo', f'{n} layout fits, and the demo is running')
            x0 = 0
            if t: q = await g.locator('#t-jump').bounding_box(); await g.touchscreen.tap(q['x'] + q['width'] / 2, q['y'] + q['height'] / 2); await g.wait_for_timeout(120); ok(await g.evaluate('__game.mode') == 'play' and await g.evaluate('__game.s.y<LEVEL.spots[0].y'), f'{n} jump button makes the cat jump')
            else: await g.click('#play'); await g.wait_for_timeout(200); await g.keyboard.down('ArrowRight'); await g.wait_for_timeout(300); await g.keyboard.up('ArrowRight'); ok(await g.evaluate('__game.s.x') > 110, 'keyboard moves the cat')
            await c.close()
        # a pretend controller: every button and both sticks can be set from here
        PAD = "window.__p={b:Array(17).fill(0),a:[0,0,0,0]};navigator.getGamepads=()=>[{connected:true,mapping:'standard',axes:window.__p.a,buttons:window.__p.b.map(v=>({pressed:!!v,value:v}))}];"
        c = await b.new_context(viewport={'width': 1280, 'height': 900}); g = await c.new_page(); g.on('pageerror', lambda e: er.append(str(e))); await c.add_init_script(PAD); await g.goto(U); await g.wait_for_timeout(1300)
        put = lambda k, v: g.evaluate('([k,v])=>{if(k==="x")__p.a[0]=v;else __p.b[k]=v}', [k, v])
        await put(0, 1); await g.wait_for_timeout(120); m = await g.evaluate("[__game.mode,__game.s.vy]"); await put(0, 0); await g.wait_for_timeout(100); x0 = await g.evaluate('__game.s.x'); await put('x', .8); await g.wait_for_timeout(350); await put('x', 0); x1 = await g.evaluate('__game.s.x'); await g.wait_for_timeout(700)
        y0 = await g.evaluate('__game.s.y'); await put(0, 1); await g.wait_for_timeout(130); y1 = await g.evaluate('__game.s.y'); await put(0, 0); await g.wait_for_timeout(700); await put(14, 1); await g.wait_for_timeout(200); await put(14, 0); x2 = await g.evaluate('__game.s.x'); await g.wait_for_timeout(300); await put(3, 1); await g.wait_for_timeout(80); await put(3, 0); await g.wait_for_timeout(900); x3 = await g.evaluate('__game.s.x-LEVEL.spots[Math.max(0,__game.s.spot)].x')
        ok(m[0] == 'play' and m[1] == 0 and x1 > x0 + 30 and y1 < y0 - 12 and x2 < x1 and abs(x3) < 3, 'a controller starts, moves, jumps and goes back', f'start {m}, stick {x1 - x0}, jump {y0 - y1}, D-pad {x2 - x1}, back {x3}')
        await g.evaluate("()=>{const q=LEVEL.goal;__game.s.x=Math.round((q[0]+q[2])/2);__game.s.y=q[3]-4;__game.s.on=-1}")
        try: await g.wait_for_function("!document.getElementById('over').hidden", timeout=9000); await g.wait_for_timeout(150)
        except Exception: pass
        f0 = await g.evaluate("document.activeElement.id"); await put(15, 1); await g.wait_for_timeout(80); await put(15, 0); await g.wait_for_timeout(120); f1 = await g.evaluate("document.activeElement.id"); await put(0, 1); await g.wait_for_timeout(100); await put(0, 0); await g.wait_for_timeout(200)
        ok(f0 == 'keep' and f1 == 'again' and await g.evaluate("__game.mode==='play'&&document.getElementById('over').hidden"), 'a controller works on the end screen', f'{f0}, then {f1}'); await c.close()
        ok(not er, 'no errors on the page', '; '.join(er)); await b.close(); print('\n' + (f'FAILED: {bad} to fix' if bad else 'PASSED') + '.'); sys.exit(1 if bad else 0)
asyncio.run(main())
