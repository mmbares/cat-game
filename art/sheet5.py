"""Moving things for level 5, The hollow house: the cat and the box, and the things the builders left lying around.
Run:  CANVAS=640x360 python3 art/sheet5.py"""
import json
from PIL import Image
from base import *
import indoor as N_
P_=N_.fillsm; KEY=(255,0,255)
def sheet(d): return Image.open(f'{d}/sheet.png').convert('RGBA'),json.loads(open(f'{d}/sprites.js').read().split('SPR = ')[1].strip().rstrip(';'))
src,AT=sheet('testroom')
CAT=[f'run{i}' for i in range(6)]+['jump','fall','sit0','sit1','blink','perch0','perch1','perch2','look','bat','climb0','climb1','flat0','flat1','flat2','flat3','box','box0','box1','box2']
G=[(n,src.crop((AT[n][0],AT[n][1],AT[n][0]+AT[n][2],AT[n][1]+AT[n][3]))) for n in CAT]
def draw(n,fn,x0=60,y0=50,x1=180,y1=140):
    im[:]=KEY; fn(); a=im[y0:y1,x0:x1]; m=~((a==KEY).all(-1)); ys,xs=np.where(m); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]; m=m[ys.min():ys.max()+1,xs.min():xs.max()+1]; b=np.zeros(a.shape[:2]+(4,),np.uint8); b[m,:3]=np.clip(a[m],0,255); b[m,3]=255; G.append((n,Image.fromarray(b)))
def part(m,c,l=None,d=None,left=2,right=3):
    """One solid part: outline, colour, a lit left side and a shaded right side."""
    f(ring(m),K); f(m,c); xs=X[m]
    if l: f(m&(X<xs.min()+left),l)
    if d: f(m&(X>xs.max()-right),d)
def bar(x0,y0,x1,y1,t): return ln(x0,y0,x1,y1,None,t)
def tape():
    """A tape measure, with some of its yellow tape pulled out and hooked down at the end."""
    t=rm(118,108,136,112); part(t,'#ffe08a'); f(t&(Y>=111),'#d9a63e'); [R(x,108,x+1,110,K) for x in (121,125,129,133)]; h=rm(136,106,138,114); f(ring(h),K); f(h,'#c9d6d6')
    b=P_([(99,92),(114,92),(120,98),(120,113),(97,113),(97,94)]); part(b,'#e2574a','#ff9a86','#a8382f'); f(b&(Y>=111),'#a8382f'); f(b&(Y<94),'#ff9a86')
    f(grow(em(108,103,6)),K); f(em(108,103,6),'#33454c'); f(em(108,103,4.4),'#ffd35c'); f(em(106.6,101.4,1.6),'#fff3c4')
def paint(c,l,d,brush):
    def g():
        """An open can of paint with a run down its side. brush: a brush lies across the top."""
        h=em(110,95,12.5,13)&~em(110,95,11.2,11.6)&(Y<92); f(grow(h)&(Y<93),K); f(h,'#c9d6d6')
        b=rm(98,93,122,114); part(b,'#d3dadb','#ffffff','#8d9ba1',3,4); f(b&(Y>=112),'#8d9ba1'); q=rm(98,99,122,109); f(q,'#fffdf0'); f(q&(X>=118),'#cfd3c4'); f(em(113,104,3.4),c); f(em(112,103,1.2),l)
        e=em(110,93,12.4,3.6); f(grow(e),K); f(e,'#e9eeee'); e=em(110,93.4,10.6,2.4); f(e,c); f(e&(Y<93),l)
        r=rm(100,94,107,101)|rm(101,94,104,107)|em(102.6,107,1.8); f(r,c); f(r&(X<101.5),l); f(r&(X>=106),d)
        if brush:
            q=bar(115,90,128,79,3); f(grow(q),K); f(q,'#e6a45c'); q=bar(111,93,115,89,5); f(grow(q),K); f(q,'#b9c6c8'); q=bar(107,95,110,93,6); f(grow(q)&(Y<96),K); f(q&(Y<96),c)
    return g
def bucket():
    """A black mortar bucket with plaster in it and a trowel stuck in the plaster."""
    q=bar(116,92,122,78,3); f(grow(q),K); f(q,'#e6a45c'); f(q&(X<119),'#ffd08a'); q=pm([(108,94),(115,90),(119,93),(114,99)]); f(ring(q),K); f(q,'#c9d6d6')
    b=pm([(96,95),(124,95),(120,114),(100,114)]); part(b,'#4d6670','#86a3ac','#30434b',4,5); f(b&(Y>=112),'#30434b'); e=em(110,95,14,4); f(grow(e),K); f(e,'#86a3ac'); e=em(110,95.4,12,2.8); f(e,'#efe6d6'); f(e&(X>112),'#cfc3ae')
    q=pm([(108,94),(115,90),(117,94),(113,96)]); f(q&(Y<95),'#c9d6d6'); r=rm(103,96,106,103); f(r,'#efe6d6')
def drill():
    """A cordless drill, the bit to the left, standing on its battery."""
    f(grow(rm(88,93,98,95)),K); R(88,93,98,95,'#dfe8e8'); c=pm([(97,90),(103,88),(103,100),(97,98)]); part(c,'#53666d','#93a7ad')
    h=P_([(112,99),(121,98),(124,109),(114,109)]); part(h,'#33454c','#53666d'); b=P_([(103,87),(122,87),(126,91),(125,100),(103,100)]); part(b,'#35a7a0','#8ce0d2','#20706f',2,4); f(b&(Y<89),'#8ce0d2'); f(b&(Y>=98),'#20706f'); [R(x,91,x+1,96,'#20706f') for x in (115,117,119)]
    q=rm(108,101,111,104); f(ring(q)&(Y>=101),K); f(q,'#e2574a'); a=rm(109,109,128,115); part(a,'#33454c','#6d868f'); R(111,111,117,113,'#ffd35c')
def hat():
    """A yellow hard hat, its peak to the left."""
    d=em(112,109,14,15)&(Y<109); f(grow(d),K); f(d,'#ffc83d'); f(d&(X<104),'#ffe694'); f(d&(X>120),'#d1912a'); r=rm(109,92,114,109)&(em(112,109,14.6,16.6)); f(ring(r)&(Y<109),K); f(r,'#ffe694'); f(r&(X>=113),'#e0a433')
    p=pm([(91,109),(98,107),(127,107),(128,112),(93,112)]); f(ring(p),K); f(p,'#ffc83d'); f(p&(Y<108.5),'#ffe694'); f(p&(Y>=111),'#d1912a')
def roller():
    """A paint roller lying on its fluffy sleeve, wet with paint, its handle in the air."""
    q=bar(124,109,127,109,2)|bar(127,101,127,109,2)|bar(112,99,127,99,2)|bar(112,93,112,99,2); f(grow(q),K); f(q,'#c9d6d6'); q=bar(112,92,112,82,5); f(grow(q),K); f(q,'#e2574a'); f(q&(X<111),'#ff9a86'); f(q&(X>=114),'#a8382f')
    b=rm(98,104,122,114)|em(98,109,2.6,5); e=em(121.5,109,3,5.2); f(ring(b|e),K); f(b,'#6fb7d6'); f(b&(Y<107),'#b5e2f0'); f(b&(Y>=111),'#3f7fa6'); f(e,'#f3e6cc'); f(em(121.5,109,1.3,1.8),'#33454c'); [R(x,107,x+2,108,'#8fcbe2') for x in (102,108,115)]
def level():
    """A builder's level: a long yellow bar with a green bubble in the middle."""
    b=rm(94,103,128,113); part(b,'#ffc83d','#ffe694','#d1912a',3,3); f(b&(Y<105),'#ffe694'); f(b&(Y>=111),'#d1912a'); f(b&((X<96)|(X>=126)),'#33454c')
    q=rm(105,104,117,110); f(ring(q),K); f(q,'#a6e05a'); f(q&(Y<106),'#e4ffb0'); f(em(111,107,2.4,1.7),'#fffdf0'); [R(x,104,x+1,110,K) for x in (108,113)]; [(f(grow(em(x,108,2.2)),K),f(em(x,108,2.2),'#b9774c')) for x in (100,122)]
for n,fn in (('tape',tape),('paint',paint('#2fb3a4','#8ff0dc','#1c7d76',False)),('bucket',bucket),('drill',drill),('hat',hat),('roller',roller),('level',level),('paint2',paint('#ef6f8f','#ffb7c6','#b8476a',True))): draw(n,fn)
W=720; big=Image.new('RGBA',(W,900)); x=y=r=0; pos={}
for n,i in G:
    w,h=i.size
    if x+w>W: x=0; y+=r; r=0
    big.paste(i,(x,y)); pos[n]=[x,y,w,h]; x+=w; r=max(r,h)
import os
for d in ('blockout5','level5'):
    if os.path.isdir(d): big.crop((0,0,W,y+r)).save(f'{d}/sheet.png'); open(f'{d}/sprites.js','w').write('/* Where each picture sits on sheet.png: [left, top, width, height]. Cat cells stand on the point 34, 48. */\nconst SPR = '+json.dumps(pos)+';\n')
print({n:pos[n][2:] for n in list(pos)[26:]})
