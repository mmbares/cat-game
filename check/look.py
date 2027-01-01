"""One picture to look at after an art fix: the place in the real game before and after, then with the cat beside, behind and on top of it.

    python check/look.py level3 --object fridge          an object in art/objects/level3
    python check/look.py page --rect 900 640 980 720     or a rectangle in pixels of the level's picture

"Before" is main. It writes out/look/<level>.png. Needs Playwright and Chrome, like browser.py. It shows; it doesn't judge."""
import argparse, asyncio, base64, functools, http.server, io, json, os, re, shutil, subprocess, sys, tarfile, tempfile, threading
from PIL import Image, ImageDraw
from playwright.async_api import async_playwright


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


def serve(folder):
    s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=folder)); threading.Thread(target=s.serve_forever, daemon=True).start(); return f'http://127.0.0.1:{s.server_port}/index.html'


# stand the cat on every floor in and around the place, and keep the spots where it stays put
SPOTS = '''([x0,y0,x1,y1])=>{const G=__game,L=LEVEL,o=[];x0+=L.left;x1+=L.left;G.start(0);for(const p of L.plats){if(p.rope||p.after!==undefined||p.y<y0-6||p.y>y1+30)continue;for(const [x,name] of [[x0-14,'left'],[(x0+x1)/2,'middle'],[x1+14,'right']]){const X=Math.round(x);if(X<p.x0||X>p.x1)continue;Object.assign(G.s,{x:X,y:p.y,vx:0,vy:0,climb:-1,on:-1,won:0,face:name==='right'?-1:1});G.step(40);if(Math.abs(G.s.x-X)<3&&Math.abs(G.s.y-p.y)<3)o.push([X,p.y,`${name}, on: ${p.use||'floor'}`])}}return o}'''
SHOT = '''([x,y,cat])=>{const G=__game;G.start(0);const put=()=>Object.assign(G.s,{x,y,vx:0,vy:0,climb:-1,on:-1,won:0});put();G.step(cat?40:0);for(let i=0;i<240;i++){if(!cat)put();G.step(1)}if(!cat){const k=G.s.x;G.s.x=-9000;G.step(0);G.s.x=k}return G.view.toDataURL()}'''


async def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); a.add_argument('level'); g = a.add_mutually_exclusive_group(required=True); g.add_argument('--object'); g.add_argument('--rect', type=int, nargs=4); a.add_argument('--base', default='origin/main'); o = a.parse_args()
    if o.object:
        d = f'art/objects/{o.level}'; at = next((q for q in json.load(open(f'{d}/layout.json')) if q['name'] == o.object), None)
        if not at: sys.exit(f'{o.object} is not in {d}/layout.json')
        w, h = Image.open(f'{d}/{o.object}.png').size; o.rect = [at['x'], at['y'], at['x'] + w, at['y'] + h]
    left = int(re.search(r'left:\s*(-?\d+)', open(f'{o.level}/level.js').read())[1]); mid = [round((o.rect[0] + o.rect[2]) / 2) + left, o.rect[3] - 4]
    with tempfile.TemporaryDirectory() as t:
        old = subprocess.run(['git', 'archive', o.base, o.level], capture_output=True)
        if old.returncode == 0: tarfile.open(fileobj=io.BytesIO(old.stdout)).extractall(t, filter='data')
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path=None if os.environ.get('CI') else shutil.which('google-chrome') or shutil.which('chromium'), args=['--no-sandbox']); shots = []
            async def page(folder):
                q = await b.new_page(viewport={'width': 1280, 'height': 900}); await q.add_init_script('window.requestAnimationFrame=f=>0'); await q.goto(serve(folder)); await q.wait_for_timeout(900); return q
            async def shot(q, name, x, y, cat): shots.append((name, Image.open(io.BytesIO(base64.b64decode((await q.evaluate(SHOT, [x, y, cat])).split(',')[1]))).convert('RGB')))
            if os.path.exists(f'{t}/{o.level}/index.html'): await shot(await page(f'{t}/{o.level}'), 'before', *mid, 0)
            new = await page(o.level); await shot(new, 'after', *mid, 0); spots = await new.evaluate(SPOTS, o.rect); seen = set()
            for x, y, name in spots:
                if len(shots) < 10 and (x, y) not in seen: seen.add((x, y)); await shot(new, name, x, y, 1)
            await b.close()
    w, h = shots[0][1].size; k = 2 if w < 500 else 1; im = Image.new('RGB', (2 * (w * k + 8), (len(shots) + 1) // 2 * (h * k + 22)), '#222'); d = ImageDraw.Draw(im)
    for i, (name, q) in enumerate(shots): x, y = i % 2 * (w * k + 8), i // 2 * (h * k + 22); d.text((x + 4, y + 5), name, fill='white'); im.paste(q.resize((w * k, h * k), Image.NEAREST), (x, y + 22))
    os.makedirs('out/look', exist_ok=True); im.save(f'out/look/{o.level}.png'); print(f'out/look/{o.level}.png', im.size, *(f'\n  {n}' for n, _ in shots))
    if len(shots) < 3: print('The cat could not stand anywhere near it. Look at it while playing instead.')


asyncio.run(main())
