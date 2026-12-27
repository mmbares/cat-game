"""Packs every level into one page that opens with a double-click, with no server and no internet: python3 play/build.py -> out/Cat game.html"""
import base64, io, json, os, re, subprocess
from PIL import Image
b64=lambda p:base64.b64encode(open(p,'rb').read()).decode(); uri=lambda p,t:f'data:{t};base64,{b64(p)}'
FONTS='<style>'+''.join(f"@font-face{{font-family:'{n}';font-weight:{w};font-display:block;src:url({uri('play/fonts/'+f,'font/woff2')}) format('woff2')}}" for n,w,f in (('Figtree',400,'figtree-latin-400-normal.woff2'),('Figtree',600,'figtree-latin-600-normal.woff2'),('Figtree',700,'figtree-latin-700-normal.woff2'),('Pixelify Sans',600,'pixelify-sans-latin-600-normal.woff2')))+'</style>'
# folder, number, name, what to say, picture, where the thumbnail is cut from (level x, y), cat pose and where it stands
LEVELS=[('level1','Level 1','Breakfast time','Get to the box on top of the china cupboard.','home.png',(226,246),'sit0',(317,376)),
        ('level2','Level 2','Out the window','Through the yard and into the greenhouse.','yard.png',(1990,286),'sit0',(2136,402)),
        ('level4','Level 4','Behind the walls','Up a tall house, through its vents and low gaps.','house.png',(800,164),'sit0',(920,304)),
        ('page','Level 6, a preview','Over the rooftops','Two houses, an alley and the roofs. Much harder. Levels 3 and 5 are not built yet.','town.png',(700,640),'sit0',(885,700)),
        ('testroom','Test room','Three new moves','Knock it into place, squeeze, wall kick. Plain shapes, to try how they feel.','flat.png',(280,316),'bat',(552,400))]
NEXT=3          # levels before this one offer a Next level button
def thumb(d,pic,at,pose,cat):
    src=open(f'{d}/level.js').read(); left=int(re.search(r'left:\s*(-?\d+)',src).group(1)); spr=json.loads(re.search(r'const SPR = (\{.*?\});',open(f'{d}/sprites.js').read(),re.S).group(1)); im=Image.open(f'{d}/{pic}').convert('RGBA'); x,y=at; t=im.crop((x-left,y,x-left+320,y+180)); r=spr[pose]; c=Image.open(f'{d}/sheet.png').convert('RGBA').crop((r[0],r[1],r[0]+r[2],r[1]+r[3])); t.alpha_composite(c,(cat[0]-x-34,cat[1]-y-48)) if 0<=cat[0]-x-34 and 0<=cat[1]-y-48 else None
    o=io.BytesIO(); t.convert('RGB').resize((640,360),0).save(o,'PNG'); return 'data:image/png;base64,'+base64.b64encode(o.getvalue()).decode()
BACK='''<style>#game:focus-visible{outline:0}</style>
<script>
{ /* this level runs inside the game's front page: start at once, and offer the way back and the next level */
const say=m=>parent.postMessage(m,'*'),btn=(t,m)=>{const b=document.createElement('button');b.textContent=t;b.addEventListener('click',()=>say(m));return b};
window.padMenu=()=>say('menu');document.querySelector('.tools').append(btn('All levels','menu'));const pair=document.querySelector('#over .pair');if(NEXT)pair.append(btn('Next level','next'));pair.append(btn('All levels','menu'));
const go=()=>{if(!document.getElementById('wait').hidden)return setTimeout(go,40);__game.start(0);focus();document.getElementById('game').focus({preventScroll:true})};go();
}
</script>'''
def page(i,d,pic):
    s=open(f'{d}/index.html').read(); s=re.sub(r'<link[^>]*fonts\.g[^>]*>\n?','',s); s=s.replace('</head>',FONTS+'</head>',1)
    pics={'sheet.png':uri(f'{d}/sheet.png','image/png'),pic:uri(f'{d}/{pic}','image/png')}
    for n in ('front.png','near.png'):      # the parts of the picture that go over the cat
        if os.path.exists(f'{d}/{n}'): pics[n]=uri(f'{d}/{n}','image/png')
    first="<script>{const F="+json.dumps(pics)+",d=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');Object.defineProperty(HTMLImageElement.prototype,'src',{configurable:true,get(){return d.get.call(this)},set(v){d.set.call(this,F[v]||v)}})}</script>\n"
    s=s.replace('<script src="engine.js">',first+'<script src="engine.js">',1); s=re.sub(r'<script src="([\w.]+)"></script>',lambda m:'<script>\n'+open(f'{d}/{m.group(1)}').read().replace('</script','<\\/script')+'\n</script>',s)
    return s.replace('</body>',BACK.replace('NEXT','true' if i<NEXT else 'false')+'</body>')
CARDS=''.join(f'<li><button data-i="{i}"><img src="{thumb(d,pic,at,pose,cat)}" alt="" width="640" height="360"><span class="n">{n}</span><b>{t}</b><span class="w">{w}</span></button></li>' for i,(d,n,t,w,pic,at,pose,cat) in enumerate(LEVELS))
# which build this is, shown on the front page: the number of commits, then the commit it was made from (+ if there were unsaved changes)
git=lambda *a:subprocess.run(['git',*a],capture_output=True,text=True).stdout.strip()
BUILD=f"Build {git('rev-list','--count','HEAD')} ({git('rev-parse','--short','HEAD')}{'+' if git('status','--porcelain') else ''})" if git('rev-parse','HEAD') else ''
OUT=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Cat game</title>
<meta name="claude:search" content="A cozy pixel-art 2D platformer about a cat. Pick a level, then run, jump and climb to the cardboard box, knocking things off on the way. Plays with a keyboard, a controller or touch. Holds every finished level and a test room for new moves.">
<meta name="viewport" content="width=device-width, initial-scale=1">
{FONTS}
<style>
:root{{color-scheme:dark;--ground:#12363f;--ink:#fbf0d6;--soft:#b9cfc6;--wood:#a5714c;--lit:#e6b784;--shade:#6f4836;--goal:#b98cf0}}
*{{box-sizing:border-box}}
html,body{{height:100%}}
body{{margin:0;background:var(--ground);color:var(--ink);font:16px/1.5 Figtree,system-ui,sans-serif}}
main{{max-width:1240px;margin:0 auto;padding:clamp(28px,7vh,72px) 24px 40px}}
h1{{font:600 clamp(44px,7vw,72px)/1 "Pixelify Sans",Figtree,system-ui,sans-serif;margin:0 0 10px}}
p{{margin:0;color:var(--soft);font-size:18px}}
ul{{list-style:none;margin:32px 0 30px;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:24px}}
li button{{display:flex;flex-direction:column;justify-content:flex-start;width:100%;height:100%;text-align:left;font:inherit;color:inherit;background:none;border:0;padding:0;cursor:pointer}}
img{{display:block;width:100%;height:auto;image-rendering:pixelated;border:8px solid var(--wood);border-top-color:var(--lit);border-bottom-color:var(--shade);margin-bottom:12px}}
li button:hover img{{border-color:var(--ink)}}
li button:focus{{outline:3px solid var(--goal);outline-offset:6px}}
.n{{display:block;color:var(--lit);font-weight:600}}
li b{{display:block;font:600 28px/1.15 "Pixelify Sans",Figtree,system-ui,sans-serif;margin:2px 0 4px}}
.w{{display:block;color:var(--soft)}}
kbd{{font:600 14px/1 Figtree,system-ui,sans-serif;display:inline-block;background:var(--ink);color:#12363f;border-radius:4px;padding:5px 8px;margin:0 2px;box-shadow:0 2px 0 var(--lit)}}
p.c{{margin-top:14px}}
p.b{{font-size:15px}}
iframe{{position:fixed;inset:0;width:100%;height:100%;border:0;background:var(--ground)}}
[hidden]{{display:none!important}}
</style>
</head>
<body>
<main>
<h1>Cat game</h1>
<p>Get the cat into the cardboard box. Knock things off on the way.</p>
<ul>{CARDS}</ul>
<p><kbd>Arrows</kbd> or <kbd>WASD</kbd> to move, <kbd>Space</kbd> to jump. Hold it to jump higher. <kbd>R</kbd> goes back to the last safe spot.</p>
<p class="c">A controller works too: stick or D-pad to move, <kbd>A</kbd> to jump, <kbd>Y</kbd> to go back, <kbd>Menu</kbd> for this page. Plug it in and press any button.</p>
<p class="c b">{BUILD}</p>
</main>
<script>
const LEVELS={json.dumps([page(i,l[0],l[4]) for i,l in enumerate(LEVELS)]).replace('</','<'+chr(92)+'/')};
const main=document.querySelector('main'),cards=[...document.querySelectorAll('[data-i]')];let frame=null,now=0;
function menu(){{if(frame)frame.remove();frame=null;main.hidden=false;document.title='Cat game';cards[now].focus()}}
function play(i){{now=i;if(frame)frame.remove();main.hidden=true;frame=document.createElement('iframe');frame.allow='fullscreen; autoplay; gamepad';frame.title=cards[i].querySelector('b').textContent;document.title=frame.title+' - Cat game';frame.srcdoc=LEVELS[i];document.body.append(frame);frame.addEventListener('load',()=>frame&&frame.contentWindow.focus())}}
cards.forEach((b,i)=>b.addEventListener('click',()=>play(i)));
addEventListener('message',e=>{{if(!frame||e.source!==frame.contentWindow)return;if(e.data==='menu')menu();if(e.data==='next')play(Math.min(now+1,LEVELS.length-1))}});
/* a controller can pick a level too: left and right, then A */
let was=[],side=0,mute=true;(function pads(){{requestAnimationFrame(pads);if(frame){{mute=true;return}}let p=null;try{{p=[...navigator.getGamepads()].find(q=>q&&q.connected&&q.buttons.length>3)}}catch(e){{}}if(!p)return;
const b=p.buttons.map(q=>q.pressed||q.value>.5),x=b[14]?-1:b[15]?1:Math.abs(p.axes[0]||0)>.5?Math.sign(p.axes[0]):0,i=Math.max(0,cards.indexOf(document.activeElement));if(!b.some(q=>q))mute=false;
if(x&&x!==side)cards[Math.min(cards.length-1,Math.max(0,i+x))].focus();if(!mute&&(b[0]&&!was[0]||b[9]&&!was[9])){{mute=true;play(i)}}side=x;was=b}})();
addEventListener('focus',()=>frame&&frame.contentWindow.focus());
/* as an artifact, a new build reloads the page: go back to the level that was open */
const name=i=>cards[i].querySelector('b').textContent,hot=window.claude&&window.claude.hot,back=d=>{{const i=d?cards.findIndex((c,i)=>name(i)===d.level):-1;if(i>=0)play(i)}};
if(hot&&hot.snapshot)hot.snapshot(()=>({{level:frame?name(now):''}}));hot&&hot.ready?hot.ready(back):back(hot&&hot.data);
</script>
</body>
</html>
'''
os.makedirs('out',exist_ok=True); open('out/Cat game.html','w').write(OUT); print('out/Cat game.html',round(len(OUT)/1e6,1),'MB')
