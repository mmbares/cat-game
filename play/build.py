"""Packs every level into one page that opens with a double-click, with no server and no internet: python3 play/build.py -> out/Cat game.html"""
import base64, io, json, os, re, subprocess
from PIL import Image
b64=lambda p:base64.b64encode(open(p,'rb').read()).decode(); uri=lambda p,t:f'data:{t};base64,{b64(p)}'
FONTS='<style>'+''.join(f"@font-face{{font-family:'{n}';font-weight:{w};font-display:block;src:url({uri('play/fonts/'+f,'font/woff2')}) format('woff2')}}" for n,w,f in (('Figtree',400,'figtree-latin-400-normal.woff2'),('Figtree',600,'figtree-latin-600-normal.woff2'),('Figtree',700,'figtree-latin-700-normal.woff2'),('Pixelify Sans',600,'pixelify-sans-latin-600-normal.woff2')))+'</style>'
# folder, number, name, picture. UNLISTED ones are not in the level list: T opens the test room from there
LEVELS=[('level1','1','Breakfast time','home.png'),
        ('level2','2','Out the window','yard.png'),
        ('level3','3','Curtain call','house.png'),
        ('level4','4','Behind the walls','house.png'),
        ('level5','5','The hollow house','house.png'),
        ('page','8','Over the rooftops','town.png'),
        ('testroom','T','Test room','flat.png')]
UNLISTED={'testroom'}
# the cats on the front page: name, and how many different things to knock off, over all the levels, before the cat joins. art/catsheet.py draws them
CATS=[('wonton','Wonton',0),('charlie','Charlie',15),('biscuit','Biscuit',30)]
CATPICS={c[0]:Image.open(f'play/cats/{c[0]}.png').convert('RGBA') for c in CATS}; WHERE=json.load(open('play/cats/where.json'))
NEXT=5          # levels before this one offer a Next level button
def png(im): o=io.BytesIO(); im.save(o,'PNG'); return 'data:image/png;base64,'+base64.b64encode(o.getvalue()).decode()
def sprites(d): return json.loads(re.search(r'const SPR = (\{.*?\});',open(f'{d}/sprites.js').read(),re.S).group(1))
def pose(c,p): x,y,w,h=WHERE[p]; return CATPICS[c].crop((x,y,x+w,y+h))
def sheet(d,c):
    """The level's sheet.png with this cat in place of the ginger one."""
    im=Image.open(f'{d}/sheet.png').convert('RGBA'); S=sprites(d)
    for p in WHERE:
        if p not in S: continue
        x,y,w,h=S[p]; q=pose(c,p); assert q.size==(w,h),f'{d}: {p} is not the size catsheet.py draws'; im.paste(q,(x,y))
    left=[p for p in S if re.match(r'(run|jump|fall|climb|sit|blink|perch|look|bat|flat|box)\d*$',p) and p not in WHERE and p!='box']; assert not left,f'{d}: catsheet.py does not draw {left}'
    return png(im)
BACK='''<style>#game:focus-visible{outline:0}</style>
<script>
{ /* this level runs inside the game's front page: start at once, and offer the way back and the next level */
const say=m=>parent.postMessage(m,'*'),btn=(t,m)=>{const b=document.createElement('button');b.textContent=t;b.addEventListener('click',()=>say(m));return b};
window.padMenu=()=>say('menu');document.querySelector('.tools').append(btn('Main menu','menu'));const pair=document.querySelector('#over .pair');if(NEXT)pair.append(btn('Next level','next'));pair.append(btn('Main menu','menu'));
let told='',was='';setInterval(()=>{const g=__game;if(g.mode==='demo'||!g.s)return;const o=LEVEL.knocks.map((_,i)=>i).filter(i=>g.s.off[i]),t=o.join();if(t&&t!==told){told=t;say({off:o})}
if(g.mode!==was){was=g.mode;if(was==='won')say({won:g.begin?0:document.getElementById('clock').textContent})}},150);
const go=()=>{if(!document.getElementById('wait').hidden)return setTimeout(go,40);__game.start(0);focus();document.getElementById('game').focus({preventScroll:true})};go();
}
</script>'''
def page(i,d,pic):
    s=open(f'{d}/index.html').read(); s=re.sub(r'<link[^>]*fonts\.g[^>]*>\n?','',s); s=s.replace('</head>',FONTS+'</head>',1)
    pics={'sheet.png':'@SHEET@',pic:uri(f'{d}/{pic}','image/png')}
    for n in ('front.png','near.png'):      # the parts of the picture that go over the cat
        if os.path.exists(f'{d}/{n}'): pics[n]=uri(f'{d}/{n}','image/png')
    first="<script>{const F="+json.dumps(pics)+",d=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');Object.defineProperty(HTMLImageElement.prototype,'src',{configurable:true,get(){return d.get.call(this)},set(v){d.set.call(this,F[v]||v)}})}</script>\n"
    s=s.replace('<script src="engine.js">',first+'<script src="engine.js">',1); s=re.sub(r'<script src="([\w.]+)"></script>',lambda m:'<script>\n'+open(f'{d}/{m.group(1)}').read().replace('</script','<\\/script')+'\n</script>',s)
    return s.replace('</body>',BACK.replace('NEXT','true' if i<NEXT else 'false')+'</body>')
MENU='play/menu/'; SPOT=json.load(open(MENU+'where.json')); menu=lambda n:uri(f'{MENU}{n}.png','image/png')
at=lambda x,y,w,h:f'left:{x/6.4:.4f}%;top:{y/3.6:.4f}%;width:{w/6.4:.4f}%;height:{h/3.6:.4f}%'          # a place in the 640 x 360 picture
def knocks(d): return int(subprocess.run(['node','-e',"const fs=require('fs');console.log(new Function(fs.readFileSync(process.argv[1]+'/level.js','utf8')+';return LEVEL.knocks.length')())",d],capture_output=True,text=True,check=True).stdout)
LIST=[(i,*l) for i,l in enumerate(LEVELS) if l[0] not in UNLISTED]
ROWS=''.join(f'<li><button class="row" data-i="{i}"><b>{n}</b><span class="t">{t}</span><span class="k"></span><span class="s"></span></button></li>' for i,_,n,t,_ in LIST)
LIGHTS=''.join(f'<img class="light" data-k="{d}" src="{menu("light-"+d)}" alt="" style="{at(*SPOT["light-"+d])}" hidden>' for _,d,*_ in LIST)
PICK=''.join(f'<button class="pick" role="radio" aria-checked="false" data-cat="{c}" aria-label="{n}" style="{at(*SPOT["sleep-"+c])}"><img src="{menu("sleep-"+c)}" alt=""><span class="tag" aria-hidden="true">{n}</span></button>' for c,n,_ in CATS)
# which build this is, shown on the front page: the number of commits, then the commit it was made from (+ if there were unsaved changes)
git=lambda *a:subprocess.run(['git',*a],capture_output=True,text=True).stdout.strip()
BUILD=f"Build {git('rev-list','--count','HEAD')} ({git('rev-parse','--short','HEAD')}{'+' if git('status','--porcelain') else ''})" if git('rev-parse','HEAD') else ''
PAGE=r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>A cat game</title>
<meta name="claude:search" content="A cozy pixel-art 2D platformer about a cat. Pick a level, then run, jump and climb to the cardboard box, knocking things off on the way. Plays with a keyboard, a controller or touch. Holds every finished level.">
<meta name="viewport" content="width=device-width, initial-scale=1">
@FONTS@
<style>
:root{color-scheme:dark;--ink:#fbf0d6;--soft:#d9c3c4;--ground:#2a1a26;--dark:#4a2e40;--gold:#ffe08a}
*{box-sizing:border-box}
html,body{height:100%}
body{margin:0;background:var(--ground);color:var(--ink);font:16px/1.4 Figtree,system-ui,sans-serif;overflow:hidden}
button{font:inherit;color:inherit;background:none;border:0;padding:0;cursor:pointer}
button:focus{outline:0}
main{position:fixed;inset:0;display:grid;place-items:center}
/* the room keeps its shape; --u is one pixel of the 640 x 360 picture */
#room{--u:min(100vw / 640,100vh / 360);position:relative;width:calc(640 * var(--u));height:calc(360 * var(--u));background:url(@ROOM@) 0 0/100% 100%;image-rendering:pixelated}
#room img{display:block;width:100%;height:100%;image-rendering:pixelated}
#room .light{position:absolute}
h1{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);margin:0}
.pick,.drawer{position:absolute}
.tag{position:absolute;left:50%;bottom:calc(100% + 3 * var(--u));transform:translateX(-50%);background:var(--ink);color:var(--dark);font-weight:700;font-size:max(12px,calc(9.5 * var(--u)));line-height:1;padding:.35em .6em;border-radius:.3em;white-space:nowrap;visibility:hidden}
.pick[aria-checked=true] .tag,.pick:hover .tag,.pick:focus .tag{visibility:visible}
.pick:focus .tag{background:var(--gold)}
.pick:not([aria-checked=true]) .tag{opacity:.85}
.drawer{display:flex;flex-direction:column;align-items:center;justify-content:center;color:var(--dark);font:600 calc(24 * var(--u))/1 "Pixelify Sans",Figtree,system-ui,sans-serif}
.drawer:focus,.drawer:hover{background:url(@ON@) 0 0/auto 100%}
#levels:focus,#levels:hover{background-position:100% 0}
.drawer small{font:600 max(9px,calc(8.4 * var(--u)))/1 Figtree,system-ui,sans-serif;margin-top:calc(2 * var(--u))}
.drawer small:empty{display:none}
#keys{position:absolute;right:calc(12 * var(--u));bottom:calc(8 * var(--u));font-size:max(11px,calc(9.5 * var(--u)));display:flex;gap:1.2em}
#build{position:absolute;left:calc(12 * var(--u));bottom:calc(8 * var(--u));font-size:max(10px,calc(7.5 * var(--u)));opacity:.6}
kbd{font:700 .92em/1 Figtree,system-ui,sans-serif;display:inline-block;background:var(--ink);color:var(--dark);border-radius:.25em;padding:.3em .5em;margin-right:.3em;box-shadow:0 .15em 0 #e6b784}
@media (pointer:coarse){#keys{display:none}}
/* the level list: words only */
#list{position:fixed;inset:0;background:var(--ground);display:grid;place-items:center;overflow:auto;padding:24px 16px}
#list>div{width:min(100%,760px)}
h2{font:600 clamp(32px,6vh,52px)/1 "Pixelify Sans",Figtree,system-ui,sans-serif;margin:0}
.head{display:flex;justify-content:space-between;align-items:baseline;gap:16px;margin-bottom:clamp(12px,3vh,28px)}
.head p{margin:0;color:var(--soft);font-size:clamp(15px,2.4vh,20px);text-align:right}
ol{list-style:none;margin:0;padding:0}
.row,.cols{display:grid;grid-template-columns:1.6em 1fr 7.5em 6em;align-items:baseline;gap:0 .5em;width:100%;text-align:left;padding:.5em .7em}
.row{font-size:clamp(17px,3vh,25px);border-radius:8px}
.row b{font-weight:700}
.row .t{font-weight:600}
.row .k,.row .s,.cols span{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.row .k,.row .s{color:var(--soft)}
.row:hover{background:rgba(251,240,214,.12)}
.row:focus{background:var(--gold);color:var(--dark)}
.row:focus .k,.row:focus .s{color:var(--dark)}
.cols{color:var(--soft);font-size:clamp(17px,3vh,25px);padding-bottom:0}
.cols span{font-size:max(13px,.68em)}
.foot{display:flex;justify-content:space-between;align-items:center;gap:16px;margin-top:clamp(12px,3vh,28px)}
#back{font-weight:600;font-size:17px;padding:.5em .8em;margin-left:-.1em;border-radius:8px}
#back:hover{background:rgba(251,240,214,.12)}
#back:focus{background:var(--gold);color:var(--dark)}
.foot .keys{display:flex;gap:1.2em;font-size:15px}
@media (pointer:coarse){.foot .keys{display:none}}
@media (max-width:560px){.row,.cols{grid-template-columns:1.2em 1fr 5em 4.4em;font-size:15px;padding-inline:.4em}.cols span{font-size:12px}.head p{font-size:14px}.foot .keys{display:none}}
#news{position:fixed;left:50%;bottom:24px;transform:translateX(-50%);z-index:2;width:max-content;max-width:calc(100% - 32px);margin:0;background:var(--ink);color:var(--dark);font-weight:600;border-radius:8px;padding:12px 18px;box-shadow:0 4px 0 #e6b784;pointer-events:none}
iframe{position:fixed;inset:0;width:100%;height:100%;border:0;background:#12363f}
[hidden]{display:none!important}
</style>
</head>
<body>
<main>
<div id="room">
<h1>A cat game</h1>
@LIGHTS@
<div role="radiogroup" aria-label="Your cat">@PICK@</div>
<button class="drawer" id="go" style="@GO@"><span></span><small></small></button>
<button class="drawer" id="levels" style="@LV@">Levels</button>
<div id="build">@BUILD@</div>
<div id="keys"><span><kbd>Arrows</kbd>choose</span><span><kbd>Space</kbd><kbd>A</kbd>select</span></div>
</div>
</main>
<section id="list" aria-labelledby="lh" hidden><div>
<div class="head"><h2 id="lh">Levels</h2><p id="total"></p></div>
<div class="cols" aria-hidden="true"><span></span><span></span><span>Knocked off</span><span>Best time</span></div>
<ol>@ROWS@</ol>
<div class="foot"><button id="back">Back</button><div class="keys"><span><kbd>Space</kbd><kbd>A</kbd>play</span><span><kbd>Esc</kbd><kbd>B</kbd>back</span></div></div>
</div></section>
<p id="news" role="status" hidden></p>
<script>
const LEVELS=@LEVELS@;
const SHEETS=@SHEETS@,KEYS=@KEYS@,NAMES=@NAMES@,ALL=@ALL@,CATS=@CATS@;
const $=i=>document.getElementById(i),main=document.querySelector('main'),rows=[...document.querySelectorAll('.row')],picks=[...document.querySelectorAll('.pick')],news=$('news');
let frame=null,now=0,cat='@FIRST@',off={},joined=[],best={},last='',timer=0;
/* kept in this browser: the cat, what has been knocked off in each level, the cats that have joined, the best times in seconds, and the level played last. A cat that has joined stays, even if a later build asks for more. Without storage it lasts until the page closes */
try{take(JSON.parse(localStorage.getItem('cat-game')||'{}'))}catch(e){}
function take(d){if(!d)return;if(d.off&&typeof d.off==='object')for(const k of KEYS)if(k&&Array.isArray(d.off[k]))add(k,d.off[k]);if(Array.isArray(d.joined))joined=d.joined.filter(c=>CATS[c]);else if(total()>=15)joined=['biscuit'];/* older saves: Biscuit needed 15 */
if(d.best&&typeof d.best==='object')for(const k of KEYS)if(k&&d.best[k]>0)best[k]=Math.min(best[k]||1/0,d.best[k]);if(KEYS.includes(d.last))last=d.last;if(CATS[d.cat]&&!locked(d.cat))cat=d.cat}
function add(k,a){off[k]=[...new Set([...(off[k]||[]),...a.filter(Number.isInteger)])]}
function total(){return Object.values(off).reduce((n,a)=>n+a.length,0)}
function locked(c){return!joined.includes(c)&&total()<CATS[c].need}
function data(){return{cat,off,joined,best,last}}
function save(){joined=Object.keys(CATS).filter(c=>!locked(c));try{localStorage.setItem('cat-game',JSON.stringify(data()))}catch(e){}}
const clock=t=>`${Math.floor(t/60)}:${(t%60).toFixed(1).padStart(4,'0')}`;
/* where Continue goes: the level played last, or the one after it once that is finished */
function goes(){const l=rows.map(r=>+r.dataset.i),i=l.indexOf(KEYS.indexOf(last));return i<0?l[0]:best[last]&&i+1<l.length?l[i+1]:l[i]}
function show(){
for(const b of picks){const c=b.dataset.cat;b.hidden=locked(c);b.setAttribute('aria-checked',c===cat);b.tabIndex=c===cat?0:-1}
for(const e of document.querySelectorAll('.light'))e.hidden=!best[e.dataset.k];
$('go').firstElementChild.textContent=last?'Continue':'Start';$('go').lastElementChild.textContent=last?NAMES[goes()]:'';
let all=0;for(const r of rows){const i=+r.dataset.i,k=KEYS[i],n=(off[k]||[]).length;all+=ALL[i];r.querySelector('.k').textContent=`${n} of ${ALL[i]}`;r.querySelector('.s').textContent=best[k]?clock(best[k]):'None yet';r.setAttribute('aria-label',`${r.querySelector('b').textContent}. ${NAMES[i]}. ${n} of ${ALL[i]} knocked off. ${best[k]?'Best time '+clock(best[k]):'No best time yet'}`)}
$('total').textContent=`${total()} of ${all} knocked off`}
function pick(c){if(locked(c))return;cat=c;save();show()}
function tell(t){news.textContent=t;news.hidden=false;clearTimeout(timer);timer=setTimeout(()=>news.hidden=true,6000)}
picks.forEach(b=>b.addEventListener('click',()=>pick(b.dataset.cat)));show();
function knocked(i,a){if(!KEYS[i]||!Array.isArray(a))return;const was=Object.keys(CATS).filter(locked);add(KEYS[i],a);save();show();for(const c of was)if(!locked(c))tell(`${CATS[c].name} wants to play too! Choose ${CATS[c].name} in the main menu.`)}
function won(i,t){const m=/^(\d+):(\d+\.\d)$/.exec(t),k=KEYS[i];if(!m||!k)return;const s=+m[1]*60+ +m[2];if(s>0&&(!best[k]||s<best[k]))best[k]=s;save();show()}
/* the list, opened over the room */
function list(open){$('list').hidden=!open;main.inert=open;if(open)(rows.find(r=>+r.dataset.i===goes())||rows[0]).focus();else $('levels').focus()}
$('levels').addEventListener('click',()=>list(true));$('back').addEventListener('click',()=>list(false));$('go').addEventListener('click',()=>play(goes()));
/* arrow keys and the controller: cats above, drawers below; or up and down the list */
function go(x,y){const e=document.activeElement;
if(!$('list').hidden){const l=[...rows,$('back')],i=l.indexOf(e);if(y||i<0)l[i<0?0:Math.min(l.length-1,Math.max(0,i+y))].focus();return}
const free=picks.filter(b=>!b.hidden),d=[$('go'),$('levels')],p=free.indexOf(e),i=d.indexOf(e);if(p<0&&i<0)return $('go').focus();
if(x){const l=p>=0?free:d;l[Math.min(l.length-1,Math.max(0,(p>=0?p:i)+x))].focus()}else if(y<0&&i>=0)free.find(b=>b.dataset.cat===cat).focus();else if(y>0&&p>=0)$('go').focus()}
addEventListener('keydown',e=>{if(frame||e.ctrlKey||e.metaKey||e.altKey)return;const d={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,-1],ArrowDown:[0,1],KeyA:[-1,0],KeyD:[1,0],KeyW:[0,-1],KeyS:[0,1]}[e.code];if(d){e.preventDefault();go(...d)}else if(!$('list').hidden&&(e.code==='Escape'||e.code==='Backspace')){e.preventDefault();list(false)}else if(!$('list').hidden&&e.code==='KeyT')play(KEYS.indexOf(null))});
function menu(){if(frame)frame.remove();frame=null;main.hidden=main.inert=false;$('list').hidden=true;document.title='A cat game';show();$('go').focus()}
function play(i){now=i;if(KEYS[i]){last=KEYS[i];save()}if(frame)frame.remove();main.hidden=$('list').hidden=true;frame=document.createElement('iframe');frame.allow='fullscreen; autoplay; gamepad';frame.title=NAMES[i];document.title=frame.title+' - A cat game';frame.srcdoc=LEVELS[i].replace('@SHEET@',()=>SHEETS[i][cat]);document.body.append(frame);frame.addEventListener('load',()=>frame&&frame.contentWindow.focus())}
rows.forEach(b=>b.addEventListener('click',()=>play(+b.dataset.i)));
addEventListener('message',e=>{if(!frame||e.source!==frame.contentWindow)return;if(e.data&&e.data.off)knocked(now,e.data.off);if(e.data&&e.data.won)won(now,e.data.won);if(e.data==='menu')menu();if(e.data==='next')play(Math.min(now+1,LEVELS.length-1))});
/* a controller works here too: stick or D-pad to move, A to select, B to go back */
let was=[],side=0,rise=0,mute=true;(function pads(){requestAnimationFrame(pads);if(frame){mute=true;return}let p=null;try{p=[...navigator.getGamepads()].find(q=>q&&q.connected&&q.buttons.length>3)}catch(e){}if(!p)return;
const b=p.buttons.map(q=>q.pressed||q.value>.5),x=b[14]?-1:b[15]?1:Math.abs(p.axes[0]||0)>.5?Math.sign(p.axes[0]):0,y=b[12]?-1:b[13]?1:Math.abs(p.axes[1]||0)>.5?Math.sign(p.axes[1]):0;if(!b.some(q=>q))mute=false;
if(x&&x!==side)go(x,0);else if(y&&y!==rise)go(0,y);if(!mute){if(b[0]&&!was[0]||b[9]&&!was[9]){const e=document.activeElement;if(e&&e.matches('button'))e.click();else go(0,0)}else if(b[1]&&!was[1]&&!$('list').hidden)list(false)}side=x;rise=y;was=b})();
addEventListener('focus',()=>frame&&frame.contentWindow.focus());
/* as an artifact, a new build reloads the page: go back to the level that was open */
const hot=window.claude&&window.claude.hot,back=d=>{if(d){take(d);show()}const i=d?NAMES.indexOf(d.level):-1;if(i>=0)play(i);else $('go').focus()};
if(hot&&hot.snapshot)hot.snapshot(()=>({level:frame?NAMES[now]:'',...data()}));hot&&hot.ready?hot.ready(back):back(hot&&hot.data);
</script>
</body>
</html>
'''
X=SPOT['on']; half=lambda x,w:at(x,X[1],w,X[3])
FILL=dict(FONTS=FONTS,ROOM=menu('room'),ON=menu('on'),LIGHTS=LIGHTS,PICK=PICK,ROWS=ROWS,BUILD=BUILD,GO=half(X[0],204),LV=half(X[0]+X[2]-204,204),FIRST=CATS[0][0],
 LEVELS=json.dumps([page(i,l[0],l[3]) for i,l in enumerate(LEVELS)]).replace('</','<'+chr(92)+'/'),SHEETS=json.dumps([{c[0]:sheet(l[0],c[0]) for c in CATS} for l in LEVELS]),
 KEYS=json.dumps([None if l[0] in UNLISTED else l[0] for l in LEVELS]),NAMES=json.dumps([l[2] for l in LEVELS]),ALL=json.dumps([knocks(l[0]) for l in LEVELS]),CATS=json.dumps({c[0]:dict(name=c[1],need=c[2]) for c in CATS}))
OUT=re.sub('@('+'|'.join(FILL)+')@',lambda m:FILL[m.group(1)],PAGE)          # @SHEET@ stays: the page fills it in when a level starts
os.makedirs('out',exist_ok=True); open('out/Cat game.html','w').write(OUT); print('out/Cat game.html',round(len(OUT)/1e6,1),'MB')
