"""Packs every level into one page that opens with a double-click, with no server and no internet: python3 play/build.py -> out/Cat game.html"""
import base64, io, json, os, re, subprocess
from PIL import Image
b64=lambda p:base64.b64encode(open(p,'rb').read()).decode(); uri=lambda p,t:f'data:{t};base64,{b64(p)}'
FONTS='<style>'+''.join(f"@font-face{{font-family:'{n}';font-weight:{w};font-display:block;src:url({uri('play/fonts/'+f,'font/woff2')}) format('woff2')}}" for n,w,f in (('Figtree',400,'figtree-latin-400-normal.woff2'),('Figtree',600,'figtree-latin-600-normal.woff2'),('Figtree',700,'figtree-latin-700-normal.woff2'),('Pixelify Sans',600,'pixelify-sans-latin-600-normal.woff2')))+'</style>'
# folder, number, name, what to say, picture, where the thumbnail is cut from (level x, y), cat pose and where it stands
LEVELS=[('level1','Level 1','Breakfast time','Get to the box on top of the china cupboard.','home.png',(226,246),'sit0',(317,376)),
        ('level2','Level 2','Out the window','Through the yard and into the greenhouse.','yard.png',(1990,286),'sit0',(2136,402)),
        ('level3','Level 3','Curtain call','The stairs are gated off, so climb: up the cat tower, out over the porch and through the bedrooms.','house.png',(20,310),'sit0',(200,400)),
        ('level4','Level 4','Behind the walls','Up a tall house, through its vents and low gaps.','house.png',(880,164),'sit0',(1000,304)),
        ('level5','Level 5','The hollow house','No stairs left. Knock ladders and planks into place to climb to the top.','house.png',(516,410),'sit0',(664,559)),
        ('level7','Level 7','The rainy gap','Between two buildings, jump at a wall and press jump again to kick your way up.','house.png',(500,586),'sit0',(607,708)),
        ('page','Level 8, a preview','Over the rooftops','Two houses, an alley and the roofs. Much harder. Level 6 is not built yet.','town.png',(700,640),'sit0',(885,700)),
        ('testroom','Test room','Three new moves','Knock it into place, squeeze, wall kick. Plain shapes, to try how they feel.','flat.png',(280,316),'bat',(552,400))]
# the cats on the front page: name, what to say, and how many different things to knock off, over all the levels, before the cat joins. art/catsheet.py draws them
CATS=[('wonton','Wonton','Fluffy, and never impressed.',0),('charlie','Charlie','Quick paws, tidy white socks.',15),('biscuit','Biscuit','Warm, round and a little grumpy.',30)]
UNCOUNTED={'testroom'}          # knock-offs here do not count toward a new cat
CATPICS={c[0]:Image.open(f'play/cats/{c[0]}.png').convert('RGBA') for c in CATS}; WHERE=json.load(open('play/cats/where.json'))
NEXT=6          # levels before this one offer a Next level button
def png(im): o=io.BytesIO(); im.save(o,'PNG'); return 'data:image/png;base64,'+base64.b64encode(o.getvalue()).decode()
def sprites(d): return json.loads(re.search(r'const SPR = (\{.*?\});',open(f'{d}/sprites.js').read(),re.S).group(1))
def pose(c,p): x,y,w,h=WHERE[p]; return CATPICS[c].crop((x,y,x+w,y+h))
def thumb(d,pic,at):
    left=int(re.search(r'left:\s*(-?\d+)',open(f'{d}/level.js').read()).group(1)); x,y=at; return png(Image.open(f'{d}/{pic}').convert('RGB').crop((x-left,y,x-left+320,y+180)))
def sheet(d,c):
    """The level's sheet.png with this cat in place of the ginger one."""
    im=Image.open(f'{d}/sheet.png').convert('RGBA'); S=sprites(d)
    box_strip=Image.open(f"play/cats/{c}-breakfast.png").convert("RGBA") if d in ("level1","level2","level3","level5") else None
    for p in WHERE:
        if p not in S: continue
        x,y,w,h=S[p]; q=pose(c,p); assert q.size==(w,h),f'{d}: {p} is not the size catsheet.py draws'; im.paste(q,(x,y))
        if box_strip is not None and p in ("box0","box1","box2"):
            a=int(p[-1])*w
            im.paste(box_strip.crop((a,0,a+w,h)),(x,y))
    left=[p for p in S if re.match(r'(run|jump|fall|climb|sit|blink|perch|look|bat|flat|box)\d*$',p) and p not in WHERE and p!='box']; assert not left,f'{d}: catsheet.py does not draw {left}'
    return png(im)
BACK='''<style>#game:focus-visible{outline:0}</style>
<script>
{ /* this level runs inside the game's front page: start at once, and offer the way back and the next level */
const say=m=>parent.postMessage(m,'*'),btn=(t,m)=>{const b=document.createElement('button');b.textContent=t;b.addEventListener('click',()=>say(m));return b};
window.padMenu=()=>say('menu');document.querySelector('.tools').append(btn('All levels','menu'));
const nav=document.createElement('nav');nav.className='mobile-nav';nav.append(btn('All levels','menu'));const title=document.createElement('span');title.textContent=document.querySelector('h1').textContent;nav.append(title);
const watch=document.createElement('button');watch.id='mobile-watch';watch.textContent='Watch a run';watch.disabled=true;nav.append(watch);document.body.prepend(nav);
const syncWatch=()=>{const watching=__game.mode==='demo';document.body.classList.toggle('watching-run',watching);const label=watching?'Play':'Watch a run';if(watch.textContent!==label)watch.textContent=label;watch.disabled=false};
watch.addEventListener('click',()=>{if(__game.mode==='demo')document.getElementById('play').click();else document.getElementById('watch').click();syncWatch()});
const pair=document.querySelector('#over .pair');if(NEXT)pair.append(btn('Next level','next'));pair.append(btn('All levels','menu'));
let told='',ready=false;setInterval(()=>{const g=__game;if(!ready||!g.s)return;syncWatch();if(g.mode==='demo')return;const o=LEVEL.knocks.map((_,i)=>i).filter(i=>g.s.off[i]),t=o.join();if(t&&t!==told){told=t;say({off:o})}},150);
const go=()=>{if(!document.getElementById('wait').hidden)return setTimeout(go,40);if(@WATCH@)document.getElementById('watch').click();else __game.start(0);ready=true;syncWatch();focus();document.getElementById('game').focus({preventScroll:true})};go();
}
</script>'''
def page(i,d,pic):
    s=open(f'{d}/index.html').read(); s=re.sub(r'<link[^>]*fonts\.g[^>]*>\n?','',s); s=s.replace('</head>',FONTS+'</head>',1)
    pics={'sheet.png':'@SHEET@',pic:uri(f'{d}/{pic}','image/png')}
    for n in ('front.png','near.png'):      # the parts of the picture that go over the cat
        if os.path.exists(f'{d}/{n}'): pics[n]=uri(f'{d}/{n}','image/png')
    first="<script>{const F="+json.dumps(pics)+",d=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');Object.defineProperty(HTMLImageElement.prototype,'src',{configurable:true,get(){return d.get.call(this)},set(v){d.set.call(this,F[v]||v)}})}</script>\n"
    s=s.replace('<script src="engine.js">',first+'<script src="engine.js">',1); s=re.sub(r'<script src="([\w.]+)"></script>',lambda m:'<script>\n'+open(f'{d}/{m.group(1)}').read().replace('</script','<\\/script')+'\n</script>',s)
    return s.replace('</body>','<style>'+open('play/mobile.css').read()+'</style>'+BACK.replace('NEXT','true' if i<NEXT else 'false')+'</body>')
CARDS=''.join(f'<li><button data-i="{i}"><span class="pic"><img src="{thumb(d,pic,at)}" alt="" width="640" height="360"><i class="cat" data-pose="{p}" style="left:{(cat[0]-at[0]-34)/3.2:.3f}%;top:{(cat[1]-at[1]-48)/1.8:.3f}%"></i></span><span class="n">{n}</span><b>{t}</b><span class="w">{w}</span></button><button class="watch-card" data-watch-i="{i}" aria-label="Watch a run: {t}">Watch a run</button></li>' for i,(d,n,t,w,pic,at,p,cat) in enumerate(LEVELS))
PICK=''.join(f'<button class="pick" role="radio" aria-checked="false" data-cat="{c}"><span class="tile"><i class="face"></i></span><span><b>{n}</b><span class="w" data-say="{w}">{w}</span></span></button>' for c,n,w,_ in CATS)
# which build this is, shown on the front page: the number of commits, then the commit it was made from (+ if there were unsaved changes)
git=lambda *a:subprocess.run(['git',*a],capture_output=True,text=True).stdout.strip()
BUILD=f"Build {git('rev-list','--count','HEAD')} ({git('rev-parse','--short','HEAD')}{'+' if git('status','--porcelain') else ''})" if git('rev-parse','HEAD') else ''
OUT=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Cat game</title>
<meta name="claude:search" content="A cozy pixel-art 2D platformer about a cat. Pick a level, then run, jump and climb to the cardboard box, knocking things off on the way. Plays with a keyboard, a controller or touch. Holds every finished level and a test room for new moves.">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{FONTS}
<style>
:root{{color-scheme:dark;--ground:#12363f;--ink:#fbf0d6;--soft:#b9cfc6;--wood:#a5714c;--lit:#e6b784;--shade:#6f4836;--goal:#b98cf0}}
*{{box-sizing:border-box}}
html,body{{height:100%}}
body{{margin:0;background:var(--ground);color:var(--ink);font:16px/1.5 Figtree,system-ui,sans-serif}}
main{{max-width:1240px;margin:0 auto;padding:clamp(28px,7vh,72px) 24px 40px}}
h1{{font:600 clamp(44px,7vw,72px)/1 "Pixelify Sans",Figtree,system-ui,sans-serif;margin:0 0 10px}}
p{{margin:0;color:var(--soft);font-size:18px}}
ul{{list-style:none;margin:0 0 30px;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:24px}}
li button{{display:flex;flex-direction:column;justify-content:flex-start;width:100%;height:100%;text-align:left;font:inherit;color:inherit;background:none;border:0;padding:0;cursor:pointer}}
.pic{{display:block;position:relative;border:8px solid var(--wood);border-top-color:var(--lit);border-bottom-color:var(--shade);margin-bottom:12px;overflow:hidden}}
.pic img{{display:block;width:100%;height:auto;image-rendering:pixelated}}
.cat{{position:absolute;width:22.5%;height:35.556%;background-size:100% 100%;image-rendering:pixelated}}
.watch-card{{display:none}}
li button:hover .pic{{border-color:var(--ink)}}
h2{{font:600 28px/1.15 "Pixelify Sans",Figtree,system-ui,sans-serif;margin:30px 0 12px}}
#cats{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:12px 24px}}
.pick{{display:flex;align-items:center;gap:14px;text-align:left;font:inherit;color:inherit;background:#0c2830;border:3px solid transparent;border-radius:8px;padding:10px 14px;cursor:pointer;min-height:116px}}
.pick:hover{{border-color:var(--wood)}}
.pick[aria-checked=true]{{border-color:var(--lit)}}
.pick:focus{{outline:3px solid var(--goal);outline-offset:3px}}
.pick b{{display:block;font:600 26px/1.15 "Pixelify Sans",Figtree,system-ui,sans-serif;margin-bottom:2px}}
.tile{{flex:none;background:#8fa9ac;border-radius:4px}}
.pick[aria-disabled=true] .tile{{background:#1c4d58}}
.face{{display:block;width:92px;height:92px;background-size:100% 100%;image-rendering:pixelated}}
.pick[aria-disabled=true]{{cursor:default}}
.pick[aria-disabled=true] .face{{filter:brightness(0) opacity(.7)}}
.pick[aria-disabled=true]:hover{{border-color:transparent}}
#news{{position:fixed;left:50%;bottom:24px;transform:translateX(-50%);z-index:2;width:max-content;max-width:calc(100% - 32px);background:var(--ink);color:#12363f;font-weight:600;border-radius:8px;padding:12px 18px;box-shadow:0 4px 0 var(--lit);pointer-events:none}}
li button:focus{{outline:3px solid var(--goal);outline-offset:6px}}
.n{{display:block;color:var(--lit);font-weight:600}}
li b{{display:block;font:600 28px/1.15 "Pixelify Sans",Figtree,system-ui,sans-serif;margin:2px 0 4px}}
.w{{display:block;color:var(--soft)}}
kbd{{font:600 14px/1 Figtree,system-ui,sans-serif;display:inline-block;background:var(--ink);color:#12363f;border-radius:4px;padding:5px 8px;margin:0 2px;box-shadow:0 2px 0 var(--lit)}}
p.c{{margin-top:14px}}
p.b{{font-size:15px}}
iframe{{position:fixed;inset:0;width:100%;height:100%;border:0;background:var(--ground)}}
@media(pointer:coarse){{
li{{display:flex;flex-direction:column;gap:8px}}
li button[data-i]{{height:auto;flex:1}}
li .watch-card{{display:flex;align-items:center;justify-content:center;height:auto;min-height:44px;border-radius:6px;background:#1c4d58;font-weight:600;touch-action:manipulation}}
main{{padding-left:max(16px,env(safe-area-inset-left));padding-right:max(16px,env(safe-area-inset-right));padding-top:max(24px,env(safe-area-inset-top));padding-bottom:max(24px,env(safe-area-inset-bottom))}}
iframe{{inset:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left);width:calc(100% - env(safe-area-inset-left) - env(safe-area-inset-right));height:calc(100% - env(safe-area-inset-top) - env(safe-area-inset-bottom));height:calc(100dvh - env(safe-area-inset-top) - env(safe-area-inset-bottom))}}
}}
.touch-help{{display:none}}@media(pointer:coarse){{.touch-help{{display:block}}}}
[hidden]{{display:none!important}}
</style>
</head>
<body>
<main>
<h1>Cat game</h1>
<p>Get the cat into the cardboard box. Knock things off on the way.</p>
<h2 id="who">Choose your cat</h2>
<div id="cats" role="radiogroup" aria-labelledby="who">{PICK}</div>
<h2>Choose a level</h2>
<ul>{CARDS}</ul>
<p><kbd>Arrows</kbd> or <kbd>WASD</kbd> to move, <kbd>Space</kbd> to jump. Hold it to jump higher. <kbd>R</kbd> goes back to the last safe spot.</p>
<p class="c">A controller works too: stick or D-pad to move, <kbd>A</kbd> to jump, <kbd>Y</kbd> to go back, <kbd>Menu</kbd> for this page. Plug it in and press any button.</p>
<p class="c touch-help">Touch: hold the direction pad and Jump together. Turn your phone sideways for a wider view.</p>
<p class="c b">{BUILD}</p>
</main>
<p id="news" role="status" hidden></p>
<script>
const LEVELS={json.dumps([page(i,l[0],l[4]) for i,l in enumerate(LEVELS)]).replace('</','<'+chr(92)+'/')};
const SHEETS={json.dumps([{c[0]:sheet(l[0],c[0]) for c in CATS} for l in LEVELS])},KEYS={json.dumps([None if l[0] in UNCOUNTED else l[0] for l in LEVELS])},CATS={json.dumps({c[0]:dict(name=c[1],need=c[3]) for c in CATS})};
const POSES={json.dumps({c[0]:dict(face=png(pose(c[0],'sit0').crop((8,2,56,50))),**{p:png(pose(c[0],p)) for p in sorted({l[6] for l in LEVELS})}) for c in CATS})};
const main=document.querySelector('main'),cards=[...document.querySelectorAll('[data-i]')];let frame=null,now=0;
/* which cat, what has been knocked off in each level, and which cats have joined. A cat that has joined stays, even if a later build asks for more. Kept in this browser; without storage it lasts until the page closes */
const picks=[...document.querySelectorAll('.pick')],news=document.getElementById('news');let cat='{CATS[0][0]}',off={{}},joined=[],timer=0;
try{{const d=JSON.parse(localStorage.getItem('cat-game')||'{{}}');take(d)}}catch(e){{}}
function take(d){{if(d&&d.off&&typeof d.off==='object')for(const k of KEYS)if(k&&Array.isArray(d.off[k]))add(k,d.off[k]);if(d&&Array.isArray(d.joined))joined=d.joined.filter(c=>CATS[c]);else if(total()>=15)joined=['biscuit'];/* older saves: Biscuit needed 15 */if(d&&CATS[d.cat]&&!locked(d.cat))cat=d.cat}}
function add(k,a){{off[k]=[...new Set([...(off[k]||[]),...a.filter(Number.isInteger)])]}}
function total(){{return Object.values(off).reduce((n,a)=>n+a.length,0)}}
function locked(c){{return!joined.includes(c)&&total()<CATS[c].need}}
function save(){{joined=Object.keys(CATS).filter(c=>!locked(c));try{{localStorage.setItem('cat-game',JSON.stringify({{cat,off,joined}}))}}catch(e){{}}}}
function show(){{for(const b of picks){{const c=b.dataset.cat,l=locked(c),w=b.querySelector('.w'),n=CATS[c].need-total();b.setAttribute('aria-checked',c===cat);b.setAttribute('aria-disabled',l);b.tabIndex=c===cat?0:-1;w.textContent=l?`Knock off ${{n}} more ${{n===1?'thing':'things'}} to unlock.`:w.dataset.say}}
document.querySelectorAll('.cat').forEach(e=>e.style.backgroundImage=`url(${{POSES[cat][e.dataset.pose]}})`)}}
function pick(c){{if(locked(c))return;cat=c;save();show()}}
function tell(t){{news.textContent=t;news.hidden=false;clearTimeout(timer);timer=setTimeout(()=>news.hidden=true,6000)}}
picks.forEach(b=>{{b.querySelector('.face').style.backgroundImage=`url(${{POSES[b.dataset.cat].face}})`;b.addEventListener('click',()=>pick(b.dataset.cat))}});show();
function knocked(i,a){{if(!KEYS[i]||!Array.isArray(a))return;const was=Object.keys(CATS).filter(locked);add(KEYS[i],a);save();show();for(const c of was)if(!locked(c))tell(`${{CATS[c].name}} wants to play too! Choose ${{CATS[c].name}} on the front page.`)}}
/* arrow keys and the controller move between the cats and the levels */
function go(x,y){{const e=document.activeElement,p=picks.indexOf(e),i=cards.indexOf(e);if(p<0&&i<0)return cards[now].focus();
if(x){{const row=p>=0?picks:cards,k=Math.min(row.length-1,Math.max(0,(p>=0?p:i)+x));row[k].focus();if(p>=0)pick(picks[k].dataset.cat);return}}
const all=p>=0?picks:cards,here=e.getBoundingClientRect(),mid=here.left+here.width/2,near=q=>Math.abs(q.getBoundingClientRect().left+q.getBoundingClientRect().width/2-mid);
const rows=[...picks,...cards].filter(q=>{{const r=q.getBoundingClientRect();return y>0?r.top>here.top+20:r.top<here.top-20}});if(!rows.length)return;const t=(y>0?Math.min:Math.max)(...rows.map(q=>q.getBoundingClientRect().top)),line=rows.filter(q=>Math.abs(q.getBoundingClientRect().top-t)<20),to=line.every(q=>picks.includes(q))&&all!==picks?picks.find(q=>q.dataset.cat===cat):line.sort((a,b)=>near(a)-near(b))[0];to.focus();if(picks.includes(to))pick(to.dataset.cat)}}
addEventListener('keydown',e=>{{if(frame||e.ctrlKey||e.metaKey||e.altKey)return;const d={{ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,-1],ArrowDown:[0,1],KeyA:[-1,0],KeyD:[1,0],KeyW:[0,-1],KeyS:[0,1]}}[e.code];if(d){{e.preventDefault();go(...d)}}}});
function menu(){{if(frame)frame.remove();frame=null;main.hidden=false;document.title='Cat game';cards[now].focus()}}
function play(i,watch=false){{now=i;if(frame)frame.remove();main.hidden=true;frame=document.createElement('iframe');frame.allow='fullscreen; autoplay; gamepad';frame.title=cards[i].querySelector('b').textContent;document.title=frame.title+' - Cat game';frame.srcdoc=LEVELS[i].replace('@SHEET@',()=>SHEETS[i][cat]).replace('@WATCH@',watch?'true':'false');document.body.append(frame);frame.addEventListener('load',()=>frame&&frame.contentWindow.focus())}}
cards.forEach((b,i)=>b.addEventListener('click',()=>play(i)));
document.querySelectorAll('[data-watch-i]').forEach(b=>b.addEventListener('click',()=>play(Number(b.dataset.watchI),true)));
addEventListener('message',e=>{{if(!frame||e.source!==frame.contentWindow)return;if(e.data&&e.data.off)knocked(now,e.data.off);if(e.data==='menu')menu();if(e.data==='next')play(Math.min(now+1,LEVELS.length-1))}});
/* a controller works here too: stick or D-pad to move, then A */
let was=[],side=0,rise=0,mute=true;(function pads(){{requestAnimationFrame(pads);if(frame){{mute=true;return}}let p=null;try{{p=[...navigator.getGamepads()].find(q=>q&&q.connected&&q.buttons.length>3)}}catch(e){{}}if(!p)return;
const b=p.buttons.map(q=>q.pressed||q.value>.5),x=b[14]?-1:b[15]?1:Math.abs(p.axes[0]||0)>.5?Math.sign(p.axes[0]):0,y=b[12]?-1:b[13]?1:Math.abs(p.axes[1]||0)>.5?Math.sign(p.axes[1]):0;if(!b.some(q=>q))mute=false;
if(x&&x!==side)go(x,0);else if(y&&y!==rise)go(0,y);if(!mute&&(b[0]&&!was[0]||b[9]&&!was[9])){{const i=cards.indexOf(document.activeElement),k=picks.indexOf(document.activeElement);if(k>=0&&!b[9])pick(picks[k].dataset.cat);else{{mute=true;play(i<0?now:i)}}}}side=x;rise=y;was=b}})();
addEventListener('focus',()=>frame&&frame.contentWindow.focus());
/* as an artifact, a new build reloads the page: go back to the level that was open */
const name=i=>cards[i].querySelector('b').textContent,hot=window.claude&&window.claude.hot,back=d=>{{if(d){{take(d);show()}}const i=d?cards.findIndex((c,i)=>name(i)===d.level):-1;if(i>=0)play(i)}};
if(hot&&hot.snapshot)hot.snapshot(()=>({{level:frame?name(now):'',cat,off,joined}}));hot&&hot.ready?hot.ready(back):back(hot&&hot.data);
</script>
</body>
</html>
'''
os.makedirs('out',exist_ok=True); open('out/Cat game.html','w').write(OUT); print('out/Cat game.html',round(len(OUT)/1e6,1),'MB')
