"""Tries the front page of the packed game: picking a cat with the mouse, the keyboard and a controller, the level list, best times, the cat in every level, unlocking the other cats, and saved games from older builds.
Build first, then:   python3 check/menu.py [folder for pictures]   Needs Python with Playwright and Chrome."""
import asyncio, base64, json, os, shutil, sys
from playwright.async_api import async_playwright
PAGE = 'file://' + os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../out/Cat game.html'); CATS = os.path.dirname(os.path.abspath(__file__)) + '/../play/cats'; PICS = sys.argv[1] if len(sys.argv) > 1 else None; bad = 0
def ok(c, name, note=''):
    global bad; bad += not c; print('  ' + ('ok' if c else 'FAIL').ljust(5) + name + (f'  {note}' if note != '' else ''))
PAD = '''window.PAD={connected:true,buttons:Array.from({length:17},()=>({pressed:false,value:0})),axes:[0,0,0,0]};navigator.getGamepads=()=>window.PAD_ON||parent.PAD_ON?[parent.PAD||PAD]:[];'''
CHOSEN = "()=>document.querySelector('.pick[aria-checked=true]').dataset.cat"
async def main():
    async with async_playwright() as p:
        exe = next((x for x in (shutil.which('google-chrome'), shutil.which('chromium')) if x), None); b = await p.chromium.launch(executable_path=exe, args=['--no-sandbox', '--allow-file-access-from-files']); er = []
        c = await b.new_context(viewport={'width': 1280, 'height': 900}); await c.add_init_script(PAD); g = await c.new_page(); g.set_default_timeout(5000); g.on('pageerror', lambda e: er.append(str(e))); await g.goto(PAGE); await g.wait_for_timeout(400)
        shot = lambda n: g.screenshot(path=f'{PICS}/{n}.png') if PICS else asyncio.sleep(0)
        async def press(i):
            await g.evaluate('i=>{PAD_ON=1;PAD.buttons[i]={pressed:true,value:1}}', i); await g.wait_for_timeout(80); await g.evaluate('i=>{PAD.buttons[i]={pressed:false,value:0}}', i); await g.wait_for_timeout(80)
        cats = await g.evaluate('Object.keys(CATS)'); need = await g.evaluate('Object.values(CATS).map(c=>c.need)'); last = cats[-1]; levels = await g.evaluate('LEVELS.length'); on = "document.activeElement.id||document.activeElement.dataset.cat||document.activeElement.dataset.i"
        async def key(*k):
            for q in k: await g.keyboard.press(q)
            return await g.evaluate(on)
        print('\nThe front page'); ok(await g.evaluate(CHOSEN) == cats[0], 'the first cat is chosen at the start'); ok(await g.inner_text('#go') == 'Start' and await g.evaluate(on) == 'go', 'a new game says Start, and it is ready to press')
        ok(await g.locator('.pick:visible').count() == 1, 'only the cat that is there from the start is in the room'); ok(await g.locator('.light:visible').count() == 0, 'no window outside is lit yet'); await shot('menu')
        await g.evaluate('joined=Object.keys(CATS);show()'); ok(await g.locator('.pick:visible').count() == len(cats), 'cats that have joined are in the room'); await g.locator('.pick').nth(1).click(); ok(await g.evaluate(CHOSEN) == cats[1], 'a click picks a cat')
        ok(await key('ArrowDown') == 'go', 'down goes to the drawers'); ok(await key('ArrowUp') == cats[1], 'up goes to the chosen cat'); await key('ArrowLeft'); ok(await g.evaluate(CHOSEN) == cats[1], 'arrows alone do not change the cat'); await key('Space'); ok(await g.evaluate(CHOSEN) == cats[0], 'Space does')
        ok(await key('ArrowDown', 'ArrowRight') == 'levels', 'right goes to Levels'); ok(await key('Space') == '0' and await g.is_visible('#list'), 'Space opens the list'); ok(await key('ArrowDown') == '1', 'down goes to the next level'); await shot('list')
        n = await g.locator('.row').count(); ok(await key(*['ArrowDown'] * (n + 2)) == 'back', 'the list ends at Back'); ok(await key('Escape') == 'levels' and not await g.is_visible('#list'), 'Escape closes the list')
        await press(12); await press(15); await press(0); ok(await g.evaluate(CHOSEN) == cats[1], 'the controller picks a cat'); await press(13); await press(15); await press(0); ok(await g.is_visible('#list'), 'the controller opens the list'); await press(1); ok(not await g.is_visible('#list'), 'B closes it'); await press(0); await press(13); await press(0); await g.wait_for_timeout(700); ok(await g.evaluate('!!frame&&now') == 1, 'the controller starts a level from the list')
        await g.evaluate('PAD_ON=0;menu()'); ok('Continue' in await g.inner_text('#go') and 'Out the window' in await g.inner_text('#go'), 'then it says Continue, with the level')
        print('\nEvery cat in every level')
        own = {k: ['data:image/png;base64,' + base64.b64encode(open(f'{CATS}/{k}.png', 'rb').read()).decode(), *json.load(open(f'{CATS}/where.json'))['sit0'][:2]] for k in cats}
        async def tour(k):          # one page for each cat, side by side, to save time
            g = await c.new_page(); g.set_default_timeout(8000); g.on('pageerror', lambda e: er.append(str(e))); await g.goto(PAGE); out = []
            for i in range(levels):
                await g.evaluate('([i,k])=>{cat=k;play(i)}', [i, k]); await g.wait_for_timeout(300); f = g.frames[-1]
                for _ in range(60):
                    if await f.evaluate("!!window.__game&&document.getElementById('wait').hidden&&__game.mode==='play'"): break
                    await g.wait_for_timeout(100)
                q = await f.evaluate('SPR.sit0'); mode = await f.evaluate('__game.mode')          # the level got this cat's pictures, and they are where the level looks for them
                same = await g.evaluate("""async([i,k,q,own,x,y])=>{const get=async(u,x,y)=>{const m=new Image;m.src=u;await m.decode();const c=document.createElement('canvas');c.width=72;c.height=64;const v=c.getContext('2d');v.drawImage(m,-x,-y);return v.getImageData(0,0,72,64).data.join()};
                    return frame.srcdoc.includes(SHEETS[i][k])&&await get(SHEETS[i][k],q[0],q[1])===await get(own,x,y)}""", [i, k, q, *own[k]]); out.append((mode == 'play' and same, f'level {i + 1} plays with {k}'))
                if PICS: await g.screenshot(path=f'{PICS}/level{i + 1}-{k}.png')
            await g.close(); return out
        for q in await asyncio.gather(*map(tour, cats)): [ok(*r) for r in q]
        print('\nUnlocking')
        await g.evaluate('()=>{cat=Object.keys(CATS)[0];off={};joined=[];best={};last="";save();show();play(0)}'); await g.wait_for_timeout(700); f = g.frames[-1]
        n = await f.evaluate('''()=>{const G=__game,N=['l','r','u','d','jump'];let prev={};for(const t of DEMO.split(' ')){const c=t.charCodeAt(0)-48,n=+t.slice(1),q=c%9,x=Math.floor(q/3)-1,y=q%3-1,now={l:x<0,r:x>0,u:y<0,d:y>0,jump:c>=9};for(const k of N)if(!!prev[k]!==now[k])G.press(k,now[k]);prev=now;G.step(n)}for(const k of N)G.press(k,false);return G.s.off.filter(Boolean).length}'''); await g.wait_for_timeout(400)
        ok(n > 0 and await g.evaluate('total()') == n, 'things knocked off in a level are counted on the front page', n)
        time = await f.inner_text('#clock'); m, sec = time.split(':'); ok(await f.evaluate('__game.mode') == 'won' and abs(await g.evaluate('best.level1||0') - int(m) * 60 - float(sec)) < .01, 'reaching the box saves the time', time)
        await g.evaluate("won(0,'9:59.9')"); ok(await g.evaluate('clock(best.level1)') == time, 'a slower time does not replace it'); await g.evaluate('menu()'); ok(await g.locator('.light:visible').count() == 1 and 'Out the window' in await g.inner_text('#go'), 'its windows are lit, and Continue goes to the next level'); await g.click('#levels'); say = await g.locator('.row').first.inner_text(); ok(time in say and f'{n} of' in say, 'the list shows both', say.replace('\n', ' '))
        await g.evaluate('play(0)'); await g.wait_for_timeout(900); ok(await g.evaluate('total()') == n, 'starting the level again keeps the count')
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
            c = await b.new_context(viewport={'width': w, 'height': h}, has_touch=True, is_mobile=True); g = await c.new_page(); g.set_default_timeout(5000); g.on('pageerror', lambda e: er.append(str(e))); await g.goto(PAGE); await g.wait_for_timeout(300); ok(not await g.evaluate('document.documentElement.scrollWidth>innerWidth'), f'the front page fits a {n}'); await g.click('#levels'); ok(not await g.evaluate("$('list').scrollWidth>innerWidth"), '  and so does the list')
            if PICS: await g.screenshot(path=f'{PICS}/{n}.png')
            await c.close()
        ok(not er, 'no errors', '; '.join(er[:3])); await b.close()
asyncio.run(main()); print('\n' + ('FAILED, ' + str(bad) if bad else 'PASSED.')); sys.exit(bad > 0)
