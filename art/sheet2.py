"""Moving things for level 2: the cat and the box from the first sheet, plus what gets knocked off in the laundry room, the yard and the greenhouse.
Run:  CANVAS=640x360 python3 sheet2.py   (after home2.py)"""
import json
from PIL import Image
from base import *
import indoor as N_
P_=N_.fillsm
SRC=np.array(Image.open('page/sheet.png').convert('RGBA')); AT=json.loads(open('page/sprites.js').read().split('SPR = ')[1].strip().rstrip(';'))
NAMES=[f'run{i}' for i in range(6)]+['jump','fall','sit0','sit1','blink','perch0','perch1','perch2','look','bat','climb0','climb1','box','box0','box1','box2','pot']
G=[(n,SRC[AT[n][1]:AT[n][1]+AT[n][3],AT[n][0]:AT[n][0]+AT[n][2]]) for n in NAMES]; KEY=(255,0,255)
def draw(n,fn,x0=60,y0=60,x1=180,y1=140):
    im[:]=KEY; fn(); a=im[y0:y1,x0:x1]; m=~((a==KEY).all(-1)); ys,xs=np.where(m); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]; m=m[ys.min():ys.max()+1,xs.min():xs.max()+1]; b=np.zeros(a.shape[:2]+(4,),np.uint8); b[m,:3]=np.clip(a[m],0,255); b[m,3]=255; G.append((n,b))
def iron():
    """An iron resting flat on its plate, nose to the left."""
    h=(em(114,96,12,9.4)&~em(113.4,98.4,7.6,5.4))&(Y<101)&(X>103); f(grow(h),K); f(h,'#33454c'); f(h&(Y<90),'#6d868f')
    b=pm([(97,109),(101,103),(107,100),(124,100),(126,109)]); f(grow(b),K); f(b,'#3f9aa6'); f(b&(Y<102),'#8fd0d4'); f(b&(Y>=107),'#2b6f7c'); f(em(119,104.6,2),'#fff1c0'); f(em(119,104.6,.8),'#d9695a')
    p=pm([(92,113),(97,109),(127,109),(127,113)]); f(ring(p),K); f(p,'#c9d6d6'); f(p&(Y<110.5),'#ffffff'); f(p&(Y>=112),'#7d9096')
def soap():
    """A jug of detergent: big cap, handle hole, a label with bubbles."""
    b=P_([(101,92),(116,92),(121,97),(121,113),(100,113),(100,95)]); f(ring(b),K); f(b,'#4f82a8'); f(b&(X<103),'#8fbdd4'); f(b&(X>=119),'#33597a'); f(b&(Y>=111),'#33597a')
    q=rm(113,96,117,103); f(ring(q),'#27455f'); f(q,KEY if False else '#1d3547'); c=rm(102,86,111,92); f(ring(c),K); f(c,'#e8b95c'); f(c&(X<104),'#ffe3a0'); [f(rm(x,87,x+1,92),'#c08a36') for x in (106,108,110)]
    l=rm(103,105,118,111)|rm(103,99,111,111); f(l,'#fffdf0'); [f(em(x,y,r),c) for x,y,r,c in ((106.6,103.4,2,'#8fbdd4'),(109.6,107.4,1.6,'#54bdb0'),(114.4,108,1.4,'#8fbdd4'))]
def pitcher():
    """A tall glass pitcher of lemonade, with ice and a slice of lemon on the rim."""
    h=em(120,100,7,8)&~em(119.4,100,4.4,5.4)&(X>117); f(grow(h),K); f(h,'#a9d2d8')
    b=pm([(102,86),(117,86),(116,92),(119,101),(118,113),(102,113),(101,101),(104,92)]); s=pm([(97,85),(104,86),(103,92)]); f(ring(b|s),K); f(b|s,'#a9d2d8'); f((b|s)&(Y<87.5),'#e4f4f4'); f(b&(X<104.5)&(Y<95),'#d8eef0')
    d=b&(Y>=94); f(d,'#f7e27a'); f(d&(Y<95.5),'#fff6c4'); f(d&(X<103.5),'#fff0a8'); f(d&(X>115.5),'#dcbb4a'); f(d&(Y>=111),'#dcbb4a')
    for x,y in ((106,97),(111,99)): q=rm(x,y,x+4,y+4); f(q,'#ffffff'); f(rm(x+1,y+1,x+4,y+4),'#e6f3e6')
    e=em(110,106.5,4.2); f(e,'#e8b23f'); f(em(110,106.5,3.2),'#fff9dc'); [f(ln(110,106.5,110+2.6*np.cos(a),106.5+2.6*np.sin(a),1),'#f0cf5a') for a in (.5,1.55,2.6)]
    l=em(116,85,4.6); f(grow(l),K); f(l,'#f0c94e'); f(em(116,85,3.4),'#fff9dc'); [f(ln(116-2.6*np.cos(a),85-2.6*np.sin(a),116+2.6*np.cos(a),85+2.6*np.sin(a),1),'#f0cf5a') for a in (.2,1.25,2.3)]
def sock():
    """Hangs by its cuff from a wooden clothespin. The top row is where the line runs."""
    m=P_([(105,84),(114,84),(114,97),(121,101),(122,106),(117,108),(109,107),(105,102)]); f(ring(m),K); f(m,'#8fbdd4'); f(m&(X<107),'#c3e0ea'); f(m&((Y+0).astype(int)%6<2)&(Y>88)&(Y<100),'#4f82a8'); f(m&(Y<87),'#fffdf0'); t=m&(((X-120)**2+(Y-105)**2)<20); f(t,'#e8b95c'); h=m&(((X-106)**2+(Y-104)**2)<17); f(h,'#e8b95c')
    p=rm(108,78,111,87); f(ring(p),K); f(p,'#e6b67e'); f(p&(X>=110),'#b07a48'); R(108,82,111,83,'#8d5637')
def can():
    """A watering can, spout to the left."""
    h=em(112,96,9,9)&~em(112,96,6.6,6.6)&(Y<97); f(grow(h),K); f(h,'#7fb0a0'); s=ln(104,109,91,95,4); f(grow(s),K); f(s,'#7fb0a0'); r=P_([(86,95),(93,89),(95,92),(89,98)]); f(ring(r),K); f(r,'#c4ddd0')
    b=rm(102,97,122,113); f(ring(b),K); f(b,'#5e9c8c'); f(b&(X<105),'#a6d3c4'); f(b&(X>=119),'#3d6f64'); f(b&(Y<99),'#c4ddd0'); f(b&(Y>=103)&(Y<105),'#3d6f64'); f(b&(Y>=111),'#3d6f64')
def ball():
    e=em(110,104,9); f(grow(e),K); f(e,'#fffdf0'); a=np.arctan2(Y+.5-101,X+.5-108); s=((a+np.pi)/(np.pi/3)).astype(int)%3; f(e&(s==0),'#4f82a8'); f(e&(s==1),'#f0bc4e'); f(e&(((X-107)**2+(Y-100.5)**2)>74),None if False else '#9fb4b4'); f(e&(s==0)&(((X-107)**2+(Y-100.5)**2)>74),'#33597a'); f(e&(s==1)&(((X-107)**2+(Y-100.5)**2)>74),'#c08a36'); f(em(108,101,1.8),'#fffdf0'); f(em(105.6,98.6,1.6,1.2),'#ffffff')
def gnome():
    """Pointed red hat, big white beard, blue coat, black boots."""
    f(grow(rm(103,112,109,116)|rm(111,112,117,116)),K); R(103,112,109,116,'#4a3a3a'); R(111,112,117,116,'#4a3a3a'); c=P_([(103,101),(117,101),(120,113),(100,113)]); f(ring(c),K); f(c,'#4f82a8'); f(c&(X<104),'#8fbdd4'); f(c&(X>116),'#33597a'); R(101,109,119,111,'#3a2c2c'); R(108,109,112,111,'#e8b95c')
    d=P_([(102,97),(118,97),(116,104),(110,110),(104,104)]); f(ring(d),K); f(d,'#fffdf0'); f(d&(X>113),'#d4dcd8'); [f(rm(x,101,x+1,105),'#d4dcd8') for x in (107,111)]; n=rm(102,94,118,99); f(ring(n)&(Y>=93),K); f(n,'#f3c9a4'); f(em(110,99,2.6,2.2),'#e59a80'); R(105,96,107,98,K); R(113,96,115,98,K)
    h=P_([(101,94),(119,94),(112,77),(109,76)]); f(ring(h),K); f(h,'#d9695a'); f(h&(X<106)&(Y>84),'#f0a08e'); f(h&(X>113),'#a8443e'); f(h&(Y>=93),'#b8504a')
def ketchup():
    """A squeeze bottle: white tip, red body, a tomato on the label."""
    t=pm([(108,80),(111,80),(113,86),(106,86)]); f(ring(t),K); f(t,'#fffdf0'); c=rm(104,86,115,89); f(ring(c),K); f(c,'#fffdf0'); f(c&(Y>=88),'#cfd8d2')
    b=pm([(104,89),(115,89),(118,94),(118,114),(101,114),(101,94)]); f(ring(b),K); f(b,'#d9695a'); f(b&(X<103.5),'#f3a596'); f(b&(X>115.5),'#a8443e'); f(b&(Y>=112),'#a8443e'); l=rm(103,97,117,108); f(l,'#fffdf0'); f(l&(X>=115),'#d9d2bf'); f(em(110,103,3.6,3.2),'#d9695a'); f(em(109,102,1),'#f3a596'); R(109,98,111,100,'#5e9350')
def cloth(m,c,l,d,x0,x1,y0,folds,band=None):
    f(ring(m),K); f(m,c); f(m&(X<x0+4),l); f(m&(X>=x1-5),d)
    for k,q in folds: f(m&(np.abs(X-x0-(x1-x0)*k-(Y-y0)*.04)<.6)&(Y>y0+q),d); f(m&(np.abs(X-x0-1-(x1-x0)*k-(Y-y0)*.04)<.6)&(Y>y0+q),l)
    if band:
        for a,b,cc in band: f(m&(Y>=a)&(Y<b),cc); f(m&(Y>=a)&(Y<b)&(X>=x1-5),d)
def bedsheet():
    """A sheet folded over the line."""
    m=pm([(80,70),(128,70),(127,126),(104,128),(81,126)]); cloth(m,'#e4edf0','#ffffff','#b3c4cf',80,128,70,((.30,14),(.64,26)),((112,115,'#7fb0c6'),(118,121,'#7fb0c6')))
def shirt():
    m=pm([(86,70),(94,70),(98,74),(102,74),(106,70),(114,70),(122,78),(118,85),(113,82),(113,112),(87,112),(87,82),(82,85),(78,78)]); cloth(m,'#efc963','#ffe9ae','#c39640',84,117,70,((.45,18),)); f(m&(((X-100)/6.)**2+((Y-71)/4.)**2<1),'#c39640'); e=em(100,92,5); f(e,'#fff3d3'); f(em(100,92,3),'#d98a4e')
def fly(up,c):
    def g():
        b=rm(100,96,101,104)
        w=(pm([(100,100),(95,94),(93,97),(95,101),(94,104),(98,104)])|pm([(101,100),(106,94),(108,97),(106,101),(107,104),(103,104)])) if up else (pm([(100,100),(97,94),(96,98),(97,104)])|pm([(101,100),(104,94),(105,98),(104,104)])); f(ring(w|b),K); f(w,c[0]); f(w&(Y<97),c[1]); f(w&(Y>=102),c[2]); f(b,K); R(98,93,99,94,K); R(102,93,103,94,K)
    return g
draw('bedsheet',bedsheet); draw('shirt',shirt)
for i,c in enumerate((('#f0bc4e','#ffe9ae','#c98a35'),('#f6a8b6','#ffdbe2','#c9607a'),('#fffdf0','#ffffff','#b9d6e4'))): draw(f'fly{i}a',fly(1,c)); draw(f'fly{i}b',fly(0,c))
for n,fn in (('iron',iron),('soap',soap),('pitcher',pitcher),('sock',sock),('can',can),('ball',ball),('gnome',gnome),('ketchup',ketchup)): draw(n,fn)
p=np.load('post2.npz'); G+=[(n,p[n]) for n in ('postA','postL','postR')]
W_=720; big=np.zeros((900,W_,4),np.uint8); x=y=r=0; pos={}
for n,a in G:
    h,w=a.shape[:2]
    if x+w>W_: x=0; y+=r; r=0
    big[y:y+h,x:x+w]=a; pos[n]=[x,y,w,h]; x+=w; r=max(r,h)
for n in ('bedsheet','shirt'):          # washing is scenery, so it is a little softer than the things you can use
    x0,y0,w,h=pos[n]; c=big[y0:y0+h,x0:x0+w,:3].astype(np.float32); m=big[y0:y0+h,x0:x0+w,3]>0; g=(c@np.array((.299,.587,.114),np.float32))[...,None]; t=np.array((143,163,156),np.float32); o=(c*.80+t*.20); o[g[...,0]<50]=np.array((74,92,98)); c[m]=o[m]; big[y0:y0+h,x0:x0+w,:3]=np.clip(c,0,255)
Image.fromarray(big[:y+r]).save('level2/sheet.png'); open('level2/sprites.js','w').write('/* Where each picture sits on sheet.png: [left, top, width, height]. Cat cells stand on the point 34, 48. */\nconst SPR = '+json.dumps(pos)+';\n'); print({n:p[n+'_at'].tolist() for n in ('postA','postL','postR')},{k:pos[k] for k in ('iron','soap','pitcher','sock','can','ball','gnome','ketchup')})
