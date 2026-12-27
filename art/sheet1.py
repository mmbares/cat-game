"""Moving things for level 1: the cat, the box and the knock-offs come from the last level's sheet, plus the toaster and the near post of the archway.
Run:  CANVAS=640x360 python3 sheet1.py   (after home1.py)"""
import json
from PIL import Image
from base import *
import facade as FC
SRC=np.array(Image.open('page/sheet.png').convert('RGBA')); AT=json.loads(open('page/sprites.js').read().split('SPR = ')[1].strip().rstrip(';'))
NAMES=[f'run{i}' for i in range(6)]+['jump','fall','sit0','sit1','blink','perch0','perch1','perch2','look','bat','climb0','climb1','box','box0','box1','box2','mug','vase','globe','clock','teapot','pot']
G=[(n,SRC[AT[n][1]:AT[n][1]+AT[n][3],AT[n][0]:AT[n][0]+AT[n][2]]) for n in NAMES]; KEY=(255,0,255)
def draw(n,fn,x0=60,y0=60,x1=180,y1=140):
    im[:]=KEY; fn(); a=im[y0:y1,x0:x1]; m=~((a==KEY).all(-1)); ys,xs=np.where(m); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]; m=m[ys.min():ys.max()+1,xs.min():xs.max()+1]; b=np.zeros(a.shape[:2]+(4,),np.uint8); b[m,:3]=np.clip(a[m],0,255); b[m,3]=255; G.append((n,b))
def toaster():
    """Front 104 to 132, standing on y=120. Rounded chrome body, a lever on the end, two slots on top where the toast peeks out."""
    x0,x1,y0,y1=104,132,101,120; F,T,E,v,dep=FC.blockL(x0,x1,y0,y1-2,5,'#c9d6d6','#eef4f2','#7d9096','#ffffff','#a9b9bd'); c=rm(x1-2,y0,x1,y0+1)|rm(x1-1,y0,x1,y0+2); f(c,K); f(ring(c)&~F&~T,KEY)
    f(F&(X<x0+3),'#f4f8f6'); f(F&(X>=x0+6)&(X<x0+8)&(Y>y0+3)&(Y<y1-6),'#ffffff'); f(F&(X>=x1-4),'#8d9fa5'); f(F&(X>=x0+13)&(X<x0+19)&(Y>y0+2),'#dfe8e6'); f(F&(X>=x0+20)&(X<x0+22)&(Y>y0+2),'#a9b9bd'); f(F&(Y==y0+2),'#a9b9bd'); f((F&(Y>=y1-6))&~c,'#d9695a'); f(F&(Y==y1-6),'#f0a08e'); f(E&(v>=y1-6),'#96423c')
    d=y0-Y
    for k in (0,1): q=(d>=2)&(d<5)&(X>=x0+4+k*12-3*(d-2))&(X<x0+14+k*12-3*(d-2)); f(q&T,'#33272b')
    f(ring(rm(x1,y0+3,x1+2,y0+11))&(X>=x1),K); R(x1,y0+3,x1+2,y0+11,'#59656c'); m=rm(x1,y0+4,x1+6,y0+7); f(ring(m)&(X>=x1),K); f(m,'#33454c'); R(x1,y0+4,x1+6,y0+5,'#8d9aa0')
    for a in (x0+2,x1-7): R(a,y1-2,a+5,y1+1,K)
def toast():
    m=(rm(101,104,111,118)|em(103.5,104,3.6,3)|em(108.5,104,3.6,3)); f(ring(m),K); f(m,'#c07a38'); q=shrink(m,1); f(q,'#eebb70'); f(q&(Y<104),'#f7d49a'); f(em(105,110,1),'#d99b4e'); f(em(108,107,.8),'#d99b4e'); f(em(106.5,113,.8),'#d99b4e')
def plate():
    e=em(110,100.5,8.6); f(grow(e),K); f(e,'#fdf8ec'); f(em(110,100.5,6.6)&~em(110,100.5,5),'#d9695a'); f(em(107.6,97.4,2.2,1.6),'#ffffff'); f(e&(((X+.5-110)*.6+(Y+.5-100.5)*.8)>6.4),'#d8cdb4'); f(em(110,100.5,1.7),'#d9695a')
def cereal():
    f(grow(ln(117,99,125,90,2)),K); f(ln(117,99,125,90,2),'#c4cfcc'); f(ln(117,98,124,90),'#ffffff'); top=em(110,100,11,3.4); b=(em(110,100,11,10.4)&(Y>=100)&(Y<110))|top; f(ring(b),K); f(b,'#f0bc4e'); f(b&(X<103),'#ffdc86'); f(b&(X>116),'#c98a35'); f(top,'#ffe9ae'); f(em(110,100.2,9.2,2.4),'#fbf6ea'); [f(em(x,y,1.5,1.1),c) for x,y,c in ((104.5,100,'#c98440'),(108,101,'#e0a458'),(111.5,99.4,'#c98440'),(115,100.8,'#e0a458'),(110,100.2,'#d9695a'))]; R(105,109,115,111,'#c98a35'); f(ring(rm(105,109,115,111))&(Y>=110),K); f(b&(Y>=104)&(Y<106)&(X>101)&(X<119),'#d9695a')
def jar():
    m=N_.fillsm([(101,92),(119,92),(121,97),(121,107),(117,111),(103,111),(99,107),(99,97)]); f(ring(m),K); f(m,'#8fb9c6'); f(m&(X<102),'#c9e2e8'); f(m&(X>117),'#5f8696'); f(m&(Y>108),'#5f8696'); l=rm(101,87,119,92); f(ring(l),K); f(l,'#c08a56'); R(101,87,119,88,'#e6b67e'); R(101,91,119,92,'#8d5637'); k=em(110,85.4,2.8,2.4); f(grow(k)&(Y<87),K); f(k&(Y<87),'#e6b67e')
    e=em(110,101.5,6); f(ring(e),'#3f6470'); f(e,'#e0a458'); f(em(108.6,100,4),'#eebb70'); [f(em(x,y,1.1),'#6b3f22') for x,y in ((108,99),(112,100),(109.5,103),(113,103.6),(106.6,102.6))]
import indoor as N_
draw('toaster',toaster); draw('toast',toast); draw('plate',plate); draw('bowl',cereal); draw('jar',jar)
p=np.load('post1.npz'); G.append(('postA',p['p']))
W_=720; big=np.zeros((900,W_,4),np.uint8); x=y=r=0; pos={}
for n,a in G:
    h,w=a.shape[:2]
    if x+w>W_: x=0; y+=r; r=0
    big[y:y+h,x:x+w]=a; pos[n]=[x,y,w,h]; x+=w; r=max(r,h)
Image.fromarray(big[:y+r]).save('level1/sheet.png'); open('level1/sprites.js','w').write('/* Where each picture sits on sheet.png: [left, top, width, height]. Cat cells stand on the point 34, 48. */\nconst SPR = '+json.dumps(pos)+';\n'); print({k:pos[k] for k in ('toaster','toast','postA','plate','bowl','jar')},p['at'])
