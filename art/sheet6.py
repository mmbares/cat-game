"""Moving things for level 6, The box in the window: the cat and the box, and the things to knock off in and around an antique shop.
The snow globe, the vase, the alarm clock and the teapot come from the other levels, so a level keeps the same teapot everywhere.
Run:  CANVAS=640x360 python3 art/sheet6.py"""
import json
from PIL import Image
from base import *
import indoor as N_
P_=N_.fillsm; KEY=(255,0,255)
def sheet(d): return Image.open(f'{d}/sheet.png').convert('RGBA'),json.loads(open(f'{d}/sprites.js').read().split('SPR = ')[1].strip().rstrip(';'))
def take(d,names): src,at=sheet(d); return [(n,src.crop((at[n][0],at[n][1],at[n][0]+at[n][2],at[n][1]+at[n][3]))) for n in names]
CAT=[f'run{i}' for i in range(6)]+['jump','fall','sit0','sit1','blink','perch0','perch1','perch2','look','bat','climb0','climb1','flat0','flat1','flat2','flat3','box','box0','box1','box2']
G=take('testroom',CAT)+take('page',['globe','vase','clock','teapot'])
def draw(n,fn,x0=60,y0=50,x1=180,y1=140):
    im[:]=KEY; fn(); a=im[y0:y1,x0:x1]; m=~((a==KEY).all(-1)); ys,xs=np.where(m); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]; m=m[ys.min():ys.max()+1,xs.min():xs.max()+1]; b=np.zeros(a.shape[:2]+(4,),np.uint8); b[m,:3]=np.clip(a[m],0,255); b[m,3]=255; G.append((n,Image.fromarray(b)))
def part(m,c,l=None,d=None,left=2,right=3):
    """One solid part: outline, colour, a lit left side and a shaded right side."""
    f(ring(m),K); f(m,c); xs=X[m]
    if l: f(m&(X<xs.min()+left),l)
    if d: f(m&(X>xs.max()-right),d)
def bar(x0,y0,x1,y1,t): return ln(x0,y0,x1,y1,None,t)
def paper():
    """The evening paper, rolled up with a rubber band."""
    b=rm(94,104,126,114)|em(94,109,2.8,5); e=em(125.5,109,3,5.2); f(ring(b|e),K); f(b,'#efe6d6'); f(b&(Y<106),'#fffdf0'); f(b&(Y>=112),'#bdb39d'); f(e,'#d8cdb4'); f(em(125.5,109,1.4,2.8),'#7d7566')
    [R(x,107,x+5,108,'#8a8578') for x in (97,113,119)]; [R(x,110,x+7,111,'#8a8578') for x in (96,113)]; R(106,104,109,114,'#5f8fc0')
def candle():
    """A brass candlestick with a half-burnt candle."""
    c=rm(107,80,113,96); part(c,'#fff3dc','#ffffff','#dccba6'); f(rm(107,80,109,86),'#ffffff'); R(110,76,111,80,K)
    d=em(110,97,7,2.4); part(d,'#ffd35c'); s=rm(108,99,112,109)|em(110,103,3.4,2.4); part(s,'#ffc83d','#ffe694','#b9822a',2,2); b=P_([(104,109),(116,109),(120,114),(100,114)]); part(b,'#ffc83d','#ffe694','#b9822a',3,4)
def lantern():
    """An old storm lantern with a wire handle."""
    h=em(110,90,9,10)&~em(110,90,7.8,8.8)&(Y<91); f(grow(h),K); f(h,'#c9d6d6'); t=P_([(105,87),(115,87),(119,93),(101,93)]); part(t,'#b9564a','#e58a78','#7c332d')
    g=rm(103,94,117,107); part(g,'#cfe8ea','#ffffff','#9cc3cb'); f(em(110,102,2.6,4),'#ffd35c'); f(em(110,103,1.2,2.2),'#fff6c9'); b=rm(100,108,120,115); part(b,'#b9564a','#e58a78','#7c332d')
def lunch():
    """A tin lunch box that a workman once forgot, with a rounded lid."""
    h=em(110,92,7,6)&~em(110,92,5,4)&(Y<92); f(grow(h),K); f(h,'#33454c'); b=P_([(94,98),(98,93),(122,93),(126,98),(126,114),(94,114)]); part(b,'#4f8fb0','#a4d2e2','#2f5f7c',3,4); f(b&(Y<95),'#a4d2e2'); f(b&(Y>=112),'#2f5f7c'); f(b&(Y==101),'#2f5f7c')
    for x in (100,117): q=rm(x,99,x+4,104); f(ring(q),K); f(q,'#ffd35c')
def ball():
    """A tennis ball that somebody's throw left on a window top."""
    b=em(110,108,7,7); part(b,'#c8e05a','#eef7a0','#8fa638'); [f(em(x,108,5,7)&~em(x,108,3.8,7)&b,'#fffdf0') for x in (101,119)]
def pot():
    """A clay flower pot with a red geranium."""
    for x,y in ((102,93),(110,88),(118,94),(108,97),(115,99)): part(em(x,y,5,4),'#5f9a68','#8fc48f','#3f6f4a')
    for x,y in ((103,89),(111,84),(117,90)): part(em(x,y,3,2.6),'#c8485a','#e98aa6','#8c2f40',1,1)
    part(P_([(101,103),(119,103),(116,116),(104,116)]),'#b9704a','#dc9a70','#7c452c',3,4); part(rm(99,100,121,105),'#c87f56','#e8a97e','#8c5236')
for n,fn in (('ball',ball),('pot',pot),('paper',paper),('candle',candle),('lantern',lantern),('lunch',lunch)): draw(n,fn)
W=720; big=Image.new('RGBA',(W,900)); x=y=r=0; pos={}
for n,i in G:
    w,h=i.size
    if x+w>W: x=0; y+=r; r=0
    big.paste(i,(x,y)); pos[n]=[x,y,w,h]; x+=w; r=max(r,h)
big.crop((0,0,W,y+r)).save('blockout6/sheet.png'); open('blockout6/sprites.js','w').write('/* Where each picture sits on sheet.png: [left, top, width, height]. Cat cells stand on the point 34, 48. */\nconst SPR = '+json.dumps(pos)+';\n')
print({n:pos[n][2:] for n in list(pos)[26:]})
