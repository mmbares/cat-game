"""Original street, 640x360 pixel art. Style notes taken from the reference, layout and objects invented."""
import numpy as np, cv2, math, random
from matplotlib.path import Path
import os
W,H=map(int,os.environ.get('CANVAS','640x360').split('x'))
LX=int(os.environ.get('LEFT','0')); OFF=[LX,0]
rnd=random.Random(7); rng=np.random.default_rng(7)
hx=lambda s:np.array([int(s[i:i+2],16) for i in (1,3,5)],np.float32)
im=np.zeros((H,W,3),np.float32); Y,X=np.mgrid[0:H,0:W]; XB,YB=X.copy(),Y.copy(); X-=LX
K='#16222c'                                  # shared dark outline
B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.; BAY=np.tile(B4,(H//4+1,W//4+1))[:H,:W]; CHK=((X+Y)%2==0)
def rm(x0,y0,x1,y1): m=np.zeros((H,W),bool); a,b=OFF; m[max(0,int(y0)+b):max(0,int(y1)+b),max(0,int(x0)+a):max(0,int(x1)+a)]=True; return m
def origin(x,y): X[:]=XB-x-LX; Y[:]=YB-y; OFF[:]=[x+LX,y]
def whole(y=0): X[:]=XB; Y[:]=YB-y; OFF[:]=[0,y]          # from the very left edge of the picture
def pm(P):
    P=np.array(P,float)+np.array(OFF,float); x0,y0=np.floor(P.min(0)).astype(int); x1,y1=np.ceil(P.max(0)).astype(int); x0,y0=max(0,x0),max(0,y0); x1,y1=min(W,x1+1),min(H,y1+1); m=np.zeros((H,W),bool)
    if x1<=x0 or y1<=y0: return m
    yy,xx=np.mgrid[y0:y1,x0:x1]; m[y0:y1,x0:x1]=Path(P).contains_points(np.c_[xx.ravel()+.5,yy.ravel()+.5]).reshape(yy.shape); return m
def em(cx,cy,rx,ry=None): ry=rx if ry is None else ry; return ((X+.5-cx)/rx)**2+((Y+.5-cy)/ry)**2<=1
def f(m,c): im[m]=hx(c) if isinstance(c,str) else c
def R(x0,y0,x1,y1,c):
    a,b=OFF; im[max(0,int(y0)+b):max(0,int(y1)+b),max(0,int(x0)+a):max(0,int(x1)+a)]=hx(c) if isinstance(c,str) else c
CR=cv2.getStructuringElement(cv2.MORPH_CROSS,(3,3))
def grow(m,n=1):
    a=m.astype(np.uint8)
    for _ in range(n): a=cv2.dilate(a,CR)
    return a>0
def shrink(m,n=1): return ~grow(~m,n)
def ring(m): return grow(m)&~m
def edge(m): return m&~shrink(m)
def mul(m,c,a=1.): im[m]=im[m]*(1-a+a*np.array(c,np.float32))
def mix(m,c,a): im[m]=im[m]*(1-a)+hx(c)*a
def ln(x0,y0,x1,y1,c=None,t=1):
    m=np.zeros((H,W),np.uint8); cv2.line(m,(int(x0)+OFF[0],int(y0)+OFF[1]),(int(x1)+OFF[0],int(y1)+OFF[1]),1,t); m=m>0
    if c is not None: f(m,c)
    return m
def noise(sx,sy=None,seed=0,oct=3):
    sy=sy or sx; r=np.random.default_rng(seed); o=np.zeros((H,W),np.float32); a=1.
    for _ in range(oct):
        g=r.random((max(2,int(H/sy)+3),max(2,int(W/sx)+3)),np.float32); g=cv2.resize(g,(int(g.shape[1]*sx),int(g.shape[0]*sy)),interpolation=cv2.INTER_CUBIC)[:H,:W]; o+=a*(g-.5); a*=.5; sx=max(1.5,sx/2); sy=max(1.5,sy/2)
    return o
def clean(q,n=1):       # drop lone pixels from a tone map
    for _ in range(n):
        c=np.zeros_like(q,int)
        for dy,dx in ((0,1),(0,-1),(1,0),(-1,0)): c+=np.roll(q,(dy,dx),(0,1))==q
        s=np.roll(q,(0,1),(0,1)); q=np.where(c==0,s,q)
    return q
# ---------------------------------------------------------------- sky
def sky():
    B=[(0,'#4d83ab'),(30,'#5890b4'),(66,'#66a5c5'),(108,'#78b9cd'),(152,'#93cbd9'),(196,'#b3dce2'),(236,'#cbe8e8')]
    for i,(y,c) in enumerate(B):
        R(0,y,W,300,c)
        if i: f(rm(0,y-1,W,y)&((X%4)<2),c); f(rm(0,y,W,y+1)&((X%4)==0),B[i-1][1])
CL=['#8fc3d6','#a9d3de','#c4e3e7','#e2f0e6','#fbf6df','#fffdf0']
def cloud(cir,seed,flat,k=1.):
    """Billowing cloud from overlapping balls, lit from the upper left, in clean bands with a little checker dither."""
    r0=random.Random(seed); cir=list(cir)+[(x+math.cos(a)*r*.86,y+math.sin(a)*r*.8,r*r0.uniform(.26,.46)) for x,y,r in cir for a in [r0.uniform(-3.5,.35) for _ in range(6)]]
    n=noise(13,9,seed,3)*.7; n2=noise(6,4,seed+1,2); h=np.zeros((H,W),np.float32)-9
    for x,y,r in cir:
        d=((X-x)**2+((Y-y)*1.08)**2)/r**2; h=np.maximum(h,np.where(d<1.35,np.sqrt(np.clip(1.35-d,0,2))*r*.8+y*-.0,-9))
    m=(h+n*13+n2*7>6.2)&(Y<flat+n*16)
    hh=cv2.GaussianBlur((np.maximum(h,0)+n*12+n2*5).astype(np.float32),(0,0),1.5); gx=cv2.Sobel(hh,cv2.CV_32F,1,0,ksize=3)/8; gy=cv2.Sobel(hh,cv2.CV_32F,0,1,ksize=3)/8
    t=(gx*.62+gy*.80)/np.sqrt(gx**2+gy**2+.6); top=min(c[1]-c[2] for c in cir); t=t*.85+.34-.62*np.clip((Y-top)/(flat-top),0,1)**1.4+n2*.5
    q=np.clip(np.floor((t+.75)*3.1+(CHK*.5-.25)*.55),0,5).astype(int); q=clean(q,2)
    for i,c in enumerate(CL): f(m&(q==i),c)
def wisp(x,y,w,s=0):
    for j,(a,b,c) in enumerate(((.25,.6,'#fbf6df'),(.05,.85,'#e9f3e6'),(0,1,'#d2eaea'),(.3,.75,'#bfe0e6'))): R(x+w*a+s*j,y+j*2,x+w*b+s*j,y+j*2+2,c); R(x+w*a-3,y+j*2+1,x+w*a,y+j*2+2,c); R(x+w*b,y+j*2,x+w*b+4,y+j*2+1,c)
# ---------------------------------------------------------------- city behind
def tower(x0,y0,x1,c,l,d,win=None,seed=0,cap=0):
    r=random.Random(seed); R(x0,y0,x1,300,c); R(x0,y0,x0+2,300,l); R(x1-3,y0,x1,300,d); R(x0,y0,x1,y0+1,l)
    if cap: R(x0-2,y0,x1+2,y0+3,c); R(x0-2,y0,x1+2,y0+1,l); R(x0,y0+3,x1,y0+4,d)
    if win:
        w,h,sx,sy=win
        for y in range(y0+8,300,sy):
            for x in range(x0+5,x1-w-3,sx): R(x,y,x+w,y+h,l if r.random()<.28 else d)
def antenna(x,y,h,c):
    R(x,y-h,x+1,y,c)
    for j,w in ((2,4),(6,6),(10,3)): R(x-w,y-h+j,x+w+1,y-h+j+1,c)
def city():
    A=('#93bccb','#a8cdd7','#83adbf'); B=('#769fb4','#8fb7c6','#648da4'); C=('#5b849b','#739db0','#4a7088')
    for x0,y0,x1,w,s in ((196,150,226,(3,5,7,9),1),(226,128,254,None,2),(352,120,384,(4,4,8,8),3),(384,146,420,(3,6,6,10),4),(300,140,330,(3,5,7,9),9)): tower(x0,y0,x1,*A,w,s)
    for x0,y0,x1,w,s in ((208,178,246,(5,6,9,11),5),(268,160,300,(4,6,8,10),6),(338,168,366,(6,3,9,7),7),(372,182,412,(4,6,8,10),8)): tower(x0,y0,x1,*B,w,s,1)
    antenna(238,128,18,'#7fa9bb'); antenna(284,160,16,'#5f8aa0'); antenna(392,182,15,'#5f8aa0')
    # rooftop water tank
    R(346,155,348,168,'#4a7088'); R(357,155,359,168,'#4a7088'); f(ln(347,167,358,156),'#4a7088'); R(343,138,362,156,'#648da4'); R(343,138,347,156,'#769fb4'); R(357,138,362,156,'#527b92'); R(343,145,362,146,'#527b92'); f(pm([(341,138),(352.5,129),(364,138)]),'#4a7088')
# ---------------------------------------------------------------- foliage
LV=['#12302f','#1b4540','#255a4d','#3a7350','#5e9350','#8dba5c','#bdd873','#e6f0a6']
LEAF=[["0110","1111","1111","0110"],["01110","11111","01110"],["1110","1111","0111"],["0111","1111","1110"],["0110","1111","0111"],["11110","11111","01111"],["010","111","111","010"],["0111","1111","1111","0110"]]
def foliage(balls,dens=.062,seed=3,lo=0,hi=7,flow=None,light=(-.6,-.8),bias=0.):
    """Dark mass first, then layers of small leaves, brightest where the balls face the light."""
    r=random.Random(seed); m=np.zeros((H,W),bool); n=noise(7,6,seed,2); z=np.zeros((H,W),np.float32); t=np.full((H,W),-1.,np.float32)
    for x,y,a in balls:
        d2=(X-x)**2+(Y-y)**2; k=d2<(a+n*5)**2; hh=np.sqrt(np.clip(a*a-d2,0,None)); nx,ny=(X-x)/a,(Y-y)/a; nz=np.sqrt(np.clip(1-nx**2-ny**2,0,1)); tt=nx*light[0]+ny*light[1]+nz*.35; up=k&(hh+a*.25>z); z[up]=(hh+a*.25)[up]; t[up]=tt[up]; m|=k
    cy=np.average([b[1] for b in balls]); sp=max(b[1]+b[2] for b in balls)-min(b[1]-b[2] for b in balls); t=t-.35*(Y-cy)/sp+bias
    f(ring(m)&(Y<300),'#17353a'); bq=np.clip(((t+noise(5,4,seed+5,2)*.7+.62)*4.7-1.1).astype(int)+lo,lo,hi-3)
    for i in range(lo,hi-2): f(m&(bq==i),LV[i])
    pts=[(int(x),int(y)) for y,x in np.argwhere(m) if r.random()<dens]
    order=[]
    for x,y in pts: v=t[y,x]+r.uniform(-.17,.17); order.append((v+r.uniform(-.45,.45),x,y,v))
    order.sort()
    for _,x,y,v in order:
        i=int(np.clip((v+.62)*4.35+lo+1,lo+1,hi)); i=i-1 if i==7 and r.random()<.55 else i; p=r.choice(LEAF)
        for j,row in enumerate(p):
            for q,c in enumerate(row):
                a,b=x+q-1,y+j-1
                if c=='1' and 0<=a<W and 0<=b<H and (m[b,a] or r.random()<.7): im[b,a]=hx(LV[i])
        a,b=x+len(p[0])-1,y+len(p)-1
        if i>=3 and 0<=a<W and 0<=b<H: im[b,a]=hx(LV[max(lo,i-2)])      # tiny shadow keeps leaves apart
    return m
def save(n,s=2,crop=None):
    a=np.clip(im,0,255).astype(np.uint8)
    if crop: x0,y0,x1,y1=crop; a=a[y0:y1,x0:x1]
    cv2.imwrite(n,cv2.resize(a[...,::-1],None,fx=s,fy=s,interpolation=cv2.INTER_NEAREST))
def back():
    sky()
    cloud([(300,96,34),(334,72,38),(372,92,34),(268,122,30),(400,120,30),(344,118,44),(310,132,36),(240,144,22),(428,142,24)],11,168)
    cloud([(20,70,20),(-6,84,26),(44,90,18)],21,112); cloud([(612,40,16),(640,30,24),(590,52,12)],23,66)
    wisp(150,26,44); wisp(438,20,34); wisp(226,52,26); wisp(470,58,20)
    city()
# ---------------------------------------------------------------- materials
LIT=dict(mort='#4b2a27',b=['#c96f55','#c96f55','#c2664c','#d58062','#b85c46','#b85c46','#a04d3f','#dd8d6b','#8a4640','#7a4746'],hi=1.10)
SHD=dict(mort='#2c2229',b=['#7d5049','#7d5049','#74483f','#865a50','#6a423e','#5e3d3d','#8d6054','#54393d'],hi=1.07)
def bricks(x0,y0,x1,y1,pal=LIT,seed=1,mask=None,L=14,Hh=5):
    r=random.Random(seed); M=rm(x0,y0,x1,y1) if mask is None else mask&rm(x0,y0,x1,y1); f(M,pal['mort']); n=noise(34,22,seed,2); ox,oy=OFF
    def put(a,b,c,d,fn):
        a,b,c,d=max(0,int(a)+ox),max(0,int(b)+oy),max(0,int(c)+ox),max(0,int(d)+oy); m=M[b:d,a:c]; q=im[b:d,a:c]; q[m]=fn
    for j,y in enumerate(range(int(y0),int(y1),Hh)):
        x=x0-(L//2 if j%2 else 0)
        while x<x1:
            a,b=max(x0,x),min(x1,x+L-1)
            if b>a:
                yy=int(min(H-1,max(0,y+2+oy))); xx=int(min(W-1,max(0,(a+b)//2+ox))); k=pal['b']; i=int(np.clip((n[yy,xx]+.42)*len(k)*.95+r.uniform(-2.4,2.4),0,len(k)-1)); c=hx(k[i])*r.uniform(.965,1.035)
                put(a,y,b,min(y+Hh-1,y1),c); put(a,y,b,y+1,np.minimum(255,c*pal['hi'])); put(a,min(y+Hh-2,y1-1),b,min(y+Hh-1,y1),c*.90)
                if r.random()<.16: q=r.randint(int(a),max(int(a),int(b)-4)); put(q,y+1,min(b,q+r.randint(2,5)),y+2+(r.random()<.5),c*r.choice((.86,1.09)))
            x+=L
def slabs(x0,y0,x1,y1,w=22,c='#93a3a6',l='#c4cfcc',d='#5f7378',seed=0,joint='#41535a'):
    """Dressed stone: light top edge, dark underside, joints."""
    r=random.Random(seed); f(ring(rm(x0,y0,x1,y1)),K); R(x0,y0,x1,y1,c); x=x0+r.randint(8,w)
    while x<x1-6: R(x,y0,x+1,y1,joint); R(x+1,y0+1,x+2,y1-1,l) if y1-y0>4 else None; x+=w+r.randint(-4,5)
    R(x0,y0,x1,y0+1,l); R(x0,y1-1,x1,y1,d)
    for _ in range((x1-x0)//9): q=r.randint(x0+1,max(x0+1,x1-5)); yy=r.randint(y0+1,max(y0+1,y1-2)); R(q,yy,min(x1,q+r.randint(2,5)),yy+1,r.choice(('#a7b5b5','#7d9094')))
def drop(m,dx=0,dy=4,a=.42,only=None):     # hard cast shadow
    s=np.zeros_like(m)
    for i in range(1,dy+1): s|=np.roll(m,(i,min(i,dx) if dx else 0),(0,1))
    s&=~m
    if only is not None: s&=only
    mul(s,(.50,.52,.66),a*1.6)
def glass(x0,y0,x1,y1,seed=0,dark=0):
    M=rm(x0,y0,x1,y1); h=y1-y0; w=x1-x0; r=random.Random(seed); t=(Y-y0)/h
    for a,c in ((0,'#27506a'),(.30,'#2b5a74'),(.62,'#326a80'),(.86,'#3c7b8c')): f(M&(t>=a),c)
    f(rm(x0,y0,x1,y0+3)&M,'#1c3d52'); f(rm(x0,y0,x0+2,y1)&M,'#1f4459')
    u=(X-x0)+(Y-y0)*.75; o=r.uniform(.15,.5)*w
    for q,wd,c in ((o,w*.26,'#4d8fa0'),(o+w*.36,2.2,'#79b7bf'),(o+w*.52,w*.12,'#437f92')): f(M&(u>q+w*.35)&(u<q+wd+w*.35)&(Y>y0+3)&(Y<y1-2),c)
    f(pm([(x1-w*.55,y1),(x1,y1-h*.42),(x1,y1)])&M&CHK,'#5fa39f')
    if dark: mul(M,(.62,.64,.74))
def sash(x0,y0,x1,y1,seed=0,fr=('#f0c9a0','#fbe6c4','#b98a63'),split=.42,mull=True,sill=True,lint=True):
    if lint: slabs(x0-5,y0-9,x1+5,y0-3,30,seed=seed+3)
    m=rm(x0-1,y0-1,x1+1,y1+1); f(ring(m),K); f(m,fr[0]); R(x0-1,y0-1,x1+1,y0,fr[1]); R(x1,y0-1,x1+1,y1+1,fr[2]); ys=int(y0+(y1-y0)*split)
    for a,b in ((y0+1,ys-1),(ys+1,y1-1)):
        if mull and a==y0+1:
            xm=(x0+x1)//2; glass(x0+1,a,xm-1,b,seed); glass(xm+1,a,x1-1,b,seed+1)
        else: glass(x0+1,a,x1-1,b,seed+2)
    R(x0,ys-1,x1,ys,fr[1]); R(x0,ys,x1,ys+1,fr[2])
    if sill: s=rm(x0-5,y1+3,x1+5,y1+8); slabs(x0-5,y1+3,x1+5,y1+8,26,seed=seed+9); drop(grow(s),2,5,.42)
def pipe(x,y0,y1,c=('#5d7f8f','#8fb1bb','#38525f')):
    f(ring(rm(x,y0,x+4,y1)),K); R(x,y0,x+4,y1,c[0]); R(x+1,y0,x+2,y1,c[1]); R(x+3,y0,x+4,y1,c[2])
    for y in range(y0+14,y1-8,44): f(ring(rm(x-1,y,x+5,y+4)),K); R(x-1,y,x+5,y+4,c[0]); R(x-1,y,x+5,y+1,c[1]); R(x-1,y+3,x+5,y+4,c[2])
def text(s,x,y,c,sh=None):
    G=dict(F='1111 1000 1110 1000 1000',I='1 1 1 1 1',S='0111 1000 0110 0001 1110',H='1001 1001 1111 1001 1001',R='1110 1001 1110 1010 1001',E='111 100 110 100 111',C='0111 1000 1000 1000 0111',O='0110 1001 1001 1001 0110',P='1110 1001 1110 1000 1000',N='1001 1101 1011 1001 1001',A='0110 1001 1111 1001 1001',T='111 010 010 010 010',K='1001 1010 1100 1010 1001',B='1110 1001 1110 1001 1110',M='10001 11011 10101 10001 10001',L='100 100 100 100 111',D='1110 1001 1001 1001 1110',U='1001 1001 1001 1001 0110',Y='101 101 010 010 010')
    for ch in s:
        if ch==' ': x+=3; continue
        g=G[ch].split()
        for j,row in enumerate(g):
            for i,v in enumerate(row):
                if v=='1':
                    if sh: R(x+i,y+j+1,x+i+1,y+j+2,sh)
                    R(x+i,y+j,x+i+1,y+j+1,c)
        x+=len(g[0])+1
    return x
def awning(x0,x1,y0,y1,a=('#2f9a93','#54bdb0','#1c6a6d'),b=('#fbf0d6','#fffdf0','#cbbfae'),w=11,lean=7):
    H2=y1-y0; f(ring(pm([(x0+lean,y0),(x1-lean,y0),(x1,y1),(x0,y1)])),K); n=round((x1-x0)/w)
    for i in range(n):
        u0,u1=i/n,(i+1)/n; top=lambda u:x0+lean+(x1-x0-2*lean)*u; bot=lambda u:x0+(x1-x0)*u; c=a if i%2==0 else b; m=pm([(top(u0),y0),(top(u1),y0),(bot(u1),y1),(bot(u0),y1)]); f(m,c[0])
        f(m&(Y<y0+3),c[1]); f(m&(Y>=y1-4),c[2] if 0 else c[0]); f(m&(X+.5<top(u0)+(bot(u0)-top(u0))*(Y-y0)/H2+2),c[1]); f(m&(X+.5>top(u1)+(bot(u1)-top(u1))*(Y-y0)/H2-2),c[2])
        s=pm([(bot(u0),y1),(bot(u1),y1),(bot(u1),y1+4),(bot(u1)-2.5,y1+7),(bot(u0)+2.5,y1+7),(bot(u0),y1+4)]); f(ring(s)&(Y>=y1),K); f(s,c[2]); f(s&(Y<y1+4),c[0])
    R(x0,y1,x1,y1+1,'#173c42'); R(x0+lean,y0,x1-lean,y0+1,'#eafff2')
def shop():
    # ---- upper wall, parapet and band
    bricks(0,52,214,300,LIT,3); f(rm(214,40,215,300),K)
    slabs(0,38,218,46,26,seed=1); slabs(0,46,215,51,40,c='#7d9094',l='#a7b5b5',d='#4c6068',seed=2); drop(rm(0,40,216,52),0,6,.45,rm(0,52,214,60))
    # chimney with clay pots
    bricks(20,12,52,38,LIT,8,L=12); f(ring(rm(20,12,52,38))&(Y<38),K); mul(rm(44,12,52,38),(.66,.64,.76)); slabs(16,8,56,13,20,seed=4)
    for x in (23,38): m=pm([(x,8),(x+1.5,-3),(x+9.5,-3),(x+11,8)]); f(ring(m)&(Y<8),K); f(m,'#c2664c'); f(m&(X<x+4),'#e29a74'); f(m&(X>x+7),'#8a4640'); R(x,2,x+11,4,'#a04d3f')
    sash(38,86,76,146,5); sash(118,86,156,146,9)
    # flower box on the second window
    m=rm(112,148,162,159); f(ring(m),K); f(m,'#2b7f80'); R(112,148,162,150,'#58b8ae'); R(112,156,162,159,'#1c5a60'); drop(grow(m),3,6,.42)
    foliage([(120,146,7),(130,143,8),(141,144,8),(152,146,8),(158,149,5)],.10,31); r=random.Random(4)
    for x,y in ((117,142),(124,139),(131,144),(137,138),(144,142),(150,139),(156,145),(127,147),(147,147)): f(em(x,y,2.4,2.1),r.choice(('#e8564f','#f27a5e'))); R(x-1,y-2,x+1,y-1,'#ffc0a0')
    # air conditioner, a handy step
    m=rm(172,122,204,142); f(ring(m),K); f(m,'#a9b9bd'); R(172,122,204,124,'#e3ecea'); R(172,139,204,142,'#64787f'); R(202,124,204,140,'#7d9094'); e=em(184,131.5,8); f(grow(e),K); f(e,'#5b7079'); f(e&~em(184,131.5,5.6),'#7d9094'); f(em(184,131.5,2),'#c4cfcc')
    for q in range(125,139,3): R(178,q,190,q+1,'#41535a')
    for q in (126,129,132,135): R(195,q,201,q+1,'#5f7378')
    R(174,143,177,149,K); R(199,143,202,149,K); drop(rm(171,121,205,144),3,6,.42,rm(0,52,206,190))
    slabs(0,186,214,193,34,seed=6); drop(rm(0,186,214,194),0,4,.42)
    pipe(207,52,300)
    # ---- shop front
    F=rm(6,200,200,300); f(ring(F),K); f(F,'#1f5560'); R(6,200,200,202,'#4b8f95'); R(6,200,8,300,'#357780'); R(197,200,200,300,'#143a45')
    m=rm(12,203,194,215); f(ring(m),'#123340'); f(m,'#183f4c'); R(12,203,194,204,'#2c6673')
    e=text('FRESH FISH',74,207,'#ffe9b8','#8d6b45')
    for x,s in ((52,1),(150,-1)):      # two little fish on the sign
        b=em(x+4,209.5,6,3.1); f(b,'#ffd27a'); f(b&(Y>210),'#e0a24a'); t=pm([(x+4-s*5,209.5),(x+4-s*10,206),(x+4-s*10,213)]); f(t,'#e0a24a'); R(x+4+s*3-(s<0),208,x+5+s*3-(s<0),209,K)
    glass(16,246,122,284,41); f(ring(rm(16,246,122,284)),'#0f2d38'); mul(rm(16,246,122,264),(.78,.80,.88))
    # display: lamps, ice and the catch
    for x in (36,69,102): R(x,246,x+1,252,K); m=pm([(x-5,256),(x-2,252),(x+3,252),(x+6,256)]); f(m,'#e2b659'); R(x-4,256,x+5,257,'#fff3c4'); mix(pm([(x-5,257),(x+6,257),(x+15,276),(x-14,276)]),'#ffe9a8',.17)
    ice=rm(16,272,122,284)&(Y>273+noise(5,3,77,1)*5); f(ice,'#cfe9ee'); f(ice&(noise(4,3,78,1)>.05),'#f4fdfb'); f(ice&(noise(4,3,79,1)<-.18),'#9cc9d6')
    def fish(x,y,c,l,d,s=1,k=1.):
        b=em(x,y,8*k,3.3*k); t=pm([(x-s*7*k,y),(x-s*12*k,y-3.4*k),(x-s*12*k,y+3.6*k)]); f(ring(b|t)&rm(16,246,122,284),'#24505f'); f(b|t,c); f(b&(Y+.5<y-.6),l); f(b&(Y>y+1.2),d); R(x+s*4,y-1,x+s*4+1,y,K)
    fish(34,273,'#e8745c','#ffa98a','#b04a48'); fish(56,274,'#8fb4c4','#d7eaf0','#5a8399',-1); fish(79,273,'#e8745c','#ffa98a','#b04a48'); fish(102,274,'#8fb4c4','#d7eaf0','#5a8399')
    for x in (45,68,91): R(x,264,x+7,269,'#fffbe6'); R(x+1,266,x+6,267,'#8d6b45'); R(x+3,269,x+4,273,'#6b4a3a')
    f(rm(16,284,122,286),'#4b8f95'); 
    for x in range(16,122,27): m=rm(x+2,289,x+24,297); f(m,'#184753'); f(ring(m)&F,'#123340'); R(x+2,297,x+24,298,'#357780')
    # door
    D=rm(136,232,176,300); f(ring(D),K); f(D,'#2f7f80'); R(136,232,138,300,'#5bb3a8'); R(174,232,176,300,'#1a5059'); glass(143,240,169,276,52); f(ring(rm(143,240,169,276)),'#123340'); m=rm(143,281,169,295); f(m,'#27696e'); f(edge(m),'#1a5059'); R(143,295,169,296,'#5bb3a8')
    R(171,264,173,272,'#ffd27a'); R(171,264,172,268,'#fff1c0'); m=rm(149,250,164,258); f(ring(m),'#6b4a3a'); f(m,'#fbf0d6'); text('OPEN',149,252,'#c2504a') if 0 else [R(151+i*3,253,153+i*3,255,'#c2504a') for i in range(4)]; f(ln(156,246,150,250),'#6b4a3a'); f(ln(156,246,163,250),'#6b4a3a')
    mul(rm(6,216,200,300)&(Y<240),(.55,.58,.70)); awning(2,204,216,236); drop(rm(2,216,204,243),0,8,.45,F)
    slabs(130,296,182,302,30,seed=12)
def fence():
    r=random.Random(12); x=215; WD=[('#8a614e','#a87a60','#664539'),('#7d5748','#99705a','#5c3e35'),('#946a54','#b48667','#6e4b3d')]
    R(214,244,405,300,'#33262a')
    while x<405:
        w=r.choice((9,10,11)); t=234+r.choice((0,0,1,2,-1)); c,l,d=r.choice(WD); m=pm([(x,t+4),(x+2,t),(x+w-3,t),(x+w-1,t+4),(x+w-1,301),(x,301)]); f(ring(m)&(X<405)&(Y<300),K); f(m,c); f(m&(X<x+1),l); f(m&(X>=x+w-2),d); f(m&(Y<t+1),l)
        for _ in range(4): q=r.randint(t+8,290); a=x+r.randint(2,max(2,w-4)); R(a,q,a+1,q+r.randint(6,16),r.choice((d,d,l)))
        if r.random()<.4: q=r.randint(t+14,284); f(em(x+w/2,q,2,1.6),d); R(x+w//2,q,x+w//2+1,q+1,K)
        for q in (t+12,284): R(x+w//2-1,q,x+w//2,q+1,'#c4cfcc'); R(x+w//2-1,q+1,x+w//2,q+2,K)
        x+=w
    M=rm(214,230,405,300)&(Y>=232); drop(rm(205,40,216,300),16,16,.0); mul(pm([(215,232),(222,232),(232,300),(215,300)]),(.60,.60,.74))
    # fly posters
    m=pm([(330,250),(350,249),(351,276),(331,277)]); f(ring(m),'#4a3430'); f(m,'#f5e6c4'); f(m&(Y>272),'#d5c09b'); R(333,253,348,255,'#c2504a'); f(em(340.5,263,5,3),'#3f7f93'); f(pm([(336,263),(331.6,259.6),(331.6,266.4)]),'#3f7f93'); R(343,262,344,263,'#f5e6c4'); R(334,269,347,270,'#8d6b45'); R(336,271,345,272,'#8d6b45')
    m=pm([(306,256),(321,257),(320,279),(305,278)]); f(ring(m),'#4a3430'); f(m,'#e8b24d'); f(m&(Y>275),'#c98d36'); f(em(313,267,4,3.6),'#7a4746')
    for q in ((308,262),(311,260.4),(315,260.6),(318,262.6)): f(em(q[0],q[1],1.4,1.6),'#7a4746')
def crate(x,y,w=34,h=30,open_=False):
    m=rm(x,y,x+w,y+h); f(ring(m),K); f(m,'#4a3128'); n=3; hh=(h-2)//n
    for j in range(n):
        a=y+1+j*hh+(j>0); R(x+1,a,x+w-1,a+hh-1,'#c08a56'); R(x+1,a,x+w-1,a+1,'#e3b27a'); R(x+1,a+hh-2,x+w-1,a+hh-1,'#966541')
        for q in range(3): u=x+5+(q*11+j*5)%(w-12); R(u,a+3,u+5,a+4,'#a87446')
    for a in (x,x+w-5): R(a,y,a+5,y+h,'#ad7748'); R(a,y,a+1,y+h,'#dca86e'); R(a+4,y,a+5,y+h,'#7c5237'); R(a+2,y+4,a+3,y+5,'#e8eeea'); R(a+2,y+h-6,a+3,y+h-5,'#e8eeea')
    R(x,y,x+w,y+1,'#f3cb92'); R(x,y+h-1,x+w,y+h,'#6a4631')
def alley():
    fence()
    foliage([(222,300,9),(236,303,7),(350,302,8),(388,300,10),(400,303,8)],.10,51,lo=0,hi=6)
    # crates: the first steps up. The shadow falls to the right.
    mul(rm(302,262,309,300),(.55,.55,.68)); crate(268,272,34,30); crate(262,243,32,29); drop(rm(262,243,294,272),2,3,.42,rm(268,272,302,302)); 
    for a,b in (((269,243),(263,233)),((277,243),(277,231)),((286,243),(291,234))):   # fish tails sticking out
        pass
    crate(232,274,32,28)
    # bin
    m=pm([(372-0,0)]*3)
def lamp(x=366):
    P=('#2b4257','#4d6d84','#1a2a39')
    mul(pm([(x-6,317),(x+8,317),(x+30,322),(x+14,322)]),(.62,.64,.76))
    for a,b,c,d in ((x-7,304,x+8,317),(x-5,284,x+6,304),(x-2,196,x+3,284)):
        f(ring(rm(a,b,c,d)),K); R(a,b,c,d,P[0]); R(a+1,b,a+2+(c-a>8),d,P[1]); R(c-2,b,c,d,P[2]); R(a,b,c,b+1,'#7c9db0')
    m=rm(x-2,288,x+3,299); f(m,'#6fa9c4'); f(ring(m),P[2]); R(x-2,288,x,292,'#bfe0e6')
    for y in (222,252): R(x-3,y,x+4,y+3,P[1]); R(x-3,y+2,x+4,y+3,P[2])
    m=rm(x-15,200,x+16,203); f(ring(m),K); f(m,P[0]); R(x-15,200,x+16,201,'#7c9db0')              # cross bar, a perch
    for q in (x-15,x+14): f(grow(em(q+.5,201.5,2.2)),K); f(em(q+.5,201.5,2.2),P[1])
    f(ring(rm(x-4,190,x+5,196)),K); R(x-4,190,x+5,196,P[0]); R(x-4,190,x+5,191,P[1])
    g=pm([(x-9,168),(x+10,168),(x+6,190),(x-5,190)]); f(ring(g),K); f(g,'#c98a55'); f(em(x+.5,179,6,8)&g,'#eab06c'); f(em(x+.5,178,3.4,5),'#ffe3a0'); R(x-1,175,x+2,179,'#fffbe6'); f(g&(X<x-5+(Y-168)*.18),'#e9c48f'); f(g&(X>x+6-(Y-168)*.18),'#8a5a42')
    for q in (x-3,x+3): f(ln(q-(q<x)*0,168,q,190)&g,P[0])
    t=pm([(x-12,168),(x-6,159),(x+7,159),(x+13,168)]); f(ring(t),K); f(t,P[0]); f(t&(Y>165),P[1]); f(t&(X<x-2)&(Y<=165),P[1]); R(x-12,167,x+13,168,'#9fbccb')
    f(ring(rm(x-3,154,x+4,159)),K); R(x-3,154,x+4,159,P[0]); R(x-3,154,x-1,159,P[1]); f(ring(rm(x-1,149,x+2,154))&(Y<154),K); R(x-1,149,x+2,154,P[1])
def washing():
    f0=lambda x:104-6*(x-215)/190+15*(1-((x-310)/95.)**2)
    XS=range(215,405)
    for x in XS: R(x,int(f0(x)),x+1,int(f0(x))+1,'#f5efdc'); R(x,int(f0(x))+1,x+1,int(f0(x))+2,'#5b6f7d')
    def cloth(P,c,l,d,dec=None):
        m=pm(P); f(ring(m),K); f(m,c); a=min(p[0] for p in P); b=max(p[0] for p in P); f(m&(X<a+2),l); f(m&(X>b-4),d); w=(b-a)
        f(m&(np.abs((X-a)-w*.42-(Y%9>5))<1)&(Y>min(p[1] for p in P)+7),d)
        if dec: dec(m)
        for q in (a+3,b-4): y=int(f0(q)); R(q,y-2,q+2,y+3,'#d9a662'); R(q,y-2,q+1,y+3,'#f6d79c')
    y=lambda x:int(f0(x))+1
    cloth([(226,y(226)),(234,y(234)),(234,y(234)+12),(239,y(234)+15),(238,y(234)+19),(229,y(234)+18),(226,y(226)+13)],'#f6efe2','#fffdf3','#c6ccdc',lambda m:f(m&(Y>y(230)+3)&(Y<y(230)+6),'#e8745c'))
    a=y(262); cloth([(247,a-1),(276,a+2),(283,a+12),(277,a+15),(273,a+12),(272,a+31),(251,a+30),(251,a+11),(247,a+14),(241,a+10)],'#f0bc4e','#ffdc86','#c98a35',lambda m:(f(m&(em(262,a,5,4)),'#c98a35')))
    a=y(300); cloth([(290,a),(316,a+1),(316,a+35),(290,a+34)],'#f3efe4','#fffdf3','#c6ccdc',lambda m:[f(m&(Y>=a+q)&(Y<a+q+3),'#dd6654') for q in (5,11,22,28)])
    a=y(338); cloth([(327,a+1),(350,a-1),(351,a+33),(342,a+34),(340,a+14),(337,a+14),(335,a+35),(326,a+34)],'#4f82a8','#7fb0cb','#35607f',lambda m:(f(m&(Y<a+4),'#35607f')))
    a=y(376); cloth([(364,a+1),(388,a-1),(392,a+27),(360,a+28)],'#d88aa0','#f3b4bf','#a85f7c',lambda m:[f(em(q,w,1.3),'#fbe3e2') for q,w in ((370,a+9),(379,a+12),(372,a+18),(384,a+20),(365,a+23),(378,a+24))])
    for x_ in (213,): f(ring(rm(212,100,219,107)),K); R(212,100,219,107,'#5d7f8f'); R(212,100,219,101,'#8fb1bb')
def slates(M,x0,y0,x1,y1,seed=2):
    r=random.Random(seed); f(M,'#1c2f3c')
    for j,y in enumerate(range(y0,y1,8)):
        for x in range(x0-(6 if j%2 else 0),x1,12):
            c=r.choice(('#3d5c70','#456679','#355265','#3d5c70','#4f7285')); m=pm([(x,y),(x+11,y),(x+11,y+4),(x+8.6,y+7),(x+2.4,y+7),(x,y+4)])&M; f(m,c); f(m&(Y<y+1),'#1c2f3c' if 0 else '#5d8294'); f(m&(X<x+1),'#5d8294'); f(m&(X>x+8)&(Y>y+2),'#2a4354')
            if r.random()<.13: f(rm(x+2,y+2,x+7,y+4)&M,'#a9c9d0')
def shutter(x,y0,y1,w=12,c=('#557fa3','#86aec6','#365877')):
    m=rm(x,y0,x+w,y1); f(ring(m),K); f(m,c[0]); R(x,y0,x+1,y1,c[1]); R(x+w-1,y0,x+w,y1,c[2])
    for y in range(y0+3,y1-3,3): R(x+2,y,x+w-2,y+1,c[2]); R(x+2,y+1,x+w-2,y+2,c[1]) if (y//3)%4==0 else None
    R(x+1,(y0+y1)//2-1,x+w-1,(y0+y1)//2+2,c[0])
def plaster(M,seed=5):
    n=noise(17,9,seed,3); f(M,'#edd4a9'); f(M&(n>.20),'#f3deb8'); f(M&(n<-.22),'#e4c899'); r=random.Random(seed); ys,xs=np.where(M)
    for _ in range(260): i=r.randrange(len(xs)); f(rm(xs[i],ys[i],xs[i]+r.randint(2,5),ys[i]+1)&M,r.choice(('#dfc190','#f8e8c8','#e4c899')))
    for x0,x1,y,h in ((432,470,176,16),(504,542,176,16),(438,496,286,0),(590,616,140,14),(404,640,203,9)):
        for x in range(x0,x1):
            if r.random()<.34: f(rm(x,y,x+1,y+r.randint(3,max(4,h)))&M,'#dcbc8b')
def bare(cx,cy,rx,ry,seed,M):    # plaster fallen away to brick
    m=(((X-cx)/rx)**2+((Y-cy)/ry)**2+noise(9,6,seed,2)*1.5<1)&M; bricks(cx-rx-14,cy-ry-10-((cy-ry-10)%5),cx+rx+14,cy+ry+10,LIT,seed,m); f(edge(m)&~np.roll(m,1,0),'#8d6048'); f(np.roll(m,1,0)&~m&M,'#fff3d3'); return m
def house():
    M=rm(404,92,640,300); f(rm(403,92,404,300),K); plaster(M); bare(424,262,20,20,61,M); bare(566,112,20,13,62,M); mul(rm(404,92,640,103),(.66,.62,.74))
    for j,y in enumerate(range(106,286,12)): w=13 if j%2 else 9; m=rm(404,y,404+w,y+11); f(ring(m)&M,'#9c7a5b'); f(m,'#b9c1bb'); R(404,y,404+w,y+1,'#e0e6da'); R(404,y+10,404+w,y+11,'#87959a')
    # roof
    Rf=pm([(395,90),(640,90),(640,26),(414,26)]); f(ring(Rf),K); slates(Rf,384,27,644,92); mul(Rf&(Y<30),(.8,.82,.9)); slabs(410,20,640,26,40,c='#5b7f86',l='#a9d0c8',d='#345560',seed=22)
    for x in range(416,640,12): f(ring(pm([(x,20),(x+2.5,13),(x+5,20)]))&(Y<20),K); f(pm([(x,20),(x+2.5,13),(x+5,20)]),'#5b7f86')
    for x0 in (452,560):         # dormers
        m=rm(x0,50,x0+42,88); f(ring(m),K); f(m,'#dfc49a'); R(x0,50,x0+2,88,'#f7e6c1'); R(x0+38,50,x0+42,88,'#b08a66'); sash(x0+8,58,x0+34,84,x0,sill=False,lint=False,mull=True,split=.4)
        t=pm([(x0-6,51),(x0+21,33),(x0+48,51)]); f(ring(t),K); f(t,'#3d5c70'); f(t&(X+.5<x0+21)&(Y-51+(X-x0+6)*.667<4),'#8fb1bb'); f(pm([(x0+6,51),(x0+21,41),(x0+36,51)]),'#ecd2a5'); f(em(x0+21,47,2.4),'#7a5a4a'); R(x0-6,50,x0+48,52,'#6d93a3'); drop(rm(x0-6,50,x0+48,52),0,3,.4,m)
        mul(pm([(x0+43,52),(x0+52,60),(x0+52,90),(x0+43,90)])&Rf,(.62,.66,.78))
    slabs(393,88,640,94,60,c='#6f959f',l='#c3dfdb',d='#3f626e',seed=24,joint='#4c717c'); drop(rm(393,88,640,95),0,5,.5,M)
    # upper windows
    for x0,sd in ((436,71),(508,75)):
        shutter(x0-15,114,168); shutter(x0+31,114,168); drop(rm(x0+30,113,x0+44,169),3,3,.36,M); sash(x0,114,x0+28,166,sd,lint=False); slabs(x0-6,104,x0+34,110,26,seed=sd)
    e=em(603,124,13); f(grow(e,2),K); f(grow(e),'#f0c9a0'); m0=im.copy(); glass(589,110,617,138,83); g=im.copy(); im[:]=m0; f(e,'#27506a'); im[e]=g[e]; R(602,111,604,137,'#f0c9a0'); R(590,123,616,125,'#f0c9a0')
    slabs(404,196,640,203,34,seed=26); drop(rm(404,196,640,204),0,5,.42,M)
    # ground floor: window with a box of herbs, door, porch
    shutter(430,222,276); shutter(492,222,276); drop(rm(491,221,505,277),3,3,.36,M); sash(446,222,488,274,91,lint=False); slabs(424,212,510,218,30,seed=28)
    m=rm(440,274,494,285); f(ring(m),K); f(m,'#a9583f'); R(440,274,494,276,'#e08d66'); R(440,282,494,285,'#7a3f36'); drop(grow(m),3,5,.42)
    foliage([(446,272,6),(456,269,8),(467,271,7),(478,269,8),(488,272,6)],.11,95); r=random.Random(8)
    for x,y in ((449,268),(455,264),(462,268),(471,266),(477,263),(483,267),(489,270),(466,272)): f(em(x,y,2.1,1.9),r.choice(('#fff3d3','#ffd75e','#f6a8b6'))); R(x,y,x+1,y+1,'#e08d3c')
    slabs(404,288,640,300,30,c='#8b9da2',l='#b9c8c6',d='#56707a',seed=30)
    D=rm(592,232,626,300); f(ring(grow(D,3)),K); f(grow(D,3)&(Y<300),'#f3ead2'); R(589,229,591,300,'#fffdf0'); R(627,229,629,300,'#bfae93'); f(ring(D)&(Y<300),K); f(D,'#e0a23a'); R(592,232,594,300,'#ffd57a'); R(624,232,626,300,'#a86f28')
    for a,b,c,d in ((597,238,607,262),(611,238,621,262),(597,268,607,290),(611,268,621,290)): m=rm(a,b,c,d); f(m,'#c98a2f'); f(ring(m)&D,'#a86f28'); R(a,d,c,d+1,'#ffd57a')
    for a in (597,611): glass(a,238,a+10,250,a)
    f(em(622,266,1.8),'#fff3c4'); mul(grow(D,3)&(Y>=229)&(Y<240),(.62,.62,.74))
    P=rm(570,212,640,222); slabs(570,212,640,222,30,c='#9fb0b1',l='#eef3e6',d='#5f7378',seed=33); drop(grow(P),0,8,.45,rm(560,222,640,300))
    m=rm(576,222,583,300); f(ring(m),K); f(m,'#d8dcd0'); R(577,222,579,300,'#fbfaf0'); R(581,222,583,300,'#98a5a5'); slabs(573,222,586,226,40,seed=34); slabs(573,294,586,301,40,seed=35)
    slabs(584,294,640,303,34,seed=36)
def ground():
    G=rm(0,300,W,327); f(G,'#93a4a6'); n=noise(40,8,91,3); f(G&(n>.13),'#a1b0b0'); f(G&(n<-.17),'#84979c'); r=random.Random(21)
    x=-40
    while x<W+40:
        ln(x+39,300,x-39,326,'#526a73'); f(np.roll(ln(x+39,300,x-39,326),1,0)&G,'#b9c6c3'); x+=r.randint(62,80)
    for _ in range(70): x=r.randint(0,W-8); y=r.randint(305,324); R(x,y,x+r.randint(2,6),y+1,r.choice(('#7a8f95','#b4c1bf','#7a8f95','#62787f')))
    for _ in range(7):       # cracks
        x=r.randint(20,W-30); y=r.randint(306,314)
        for _ in range(r.randint(5,10)): R(x,y,x+2,y+1,'#5b727a'); x+=r.choice((1,2)); y+=r.choice((0,1,1,-1)); y=min(323,y)
    mul(rm(0,300,W,304),(.66,.68,.78)); mul(rm(214,304,404,308),(.80,.82,.90))
    f(rm(0,326,W,327),K); R(0,327,W,329,'#c9d4cf'); R(0,329,W,336,'#8396a0'); R(0,334,W,336,'#657b87'); x=-8
    while x<W: R(x,327,x+1,336,'#33474f'); R(x+1,329,x+2,335,'#a4b4b5'); x+=r.randint(30,42)
    for _ in range(30): x=r.randint(0,W-6); R(x,r.randint(330,333),x+r.randint(2,5),333,'#74899400'[:7])
    R(0,336,W,338,K); Q=rm(0,338,W,H); f(Q,'#3e6074'); n=noise(60,7,93,3); f(Q&(n>.14),'#466b7f'); f(Q&(n<-.16),'#365467')
    for x in range(-10,W,64): R(x,349,x+38,352,'#d6e3da'); R(x,351,x+38,352,'#9fb8b9'); R(x+r.randint(4,26),349,x+r.randint(27,31),350,'#a9c2c0')
    for _ in range(40): x=r.randint(0,W-10); y=r.randint(340,358); R(x,y,x+r.randint(3,10),y+1,r.choice(('#2f4b5c','#517689','#2f4b5c')))
    p=em(492,342.5,30,3.4)&(noise(12,4,95,2)>-.34)&Q; f(grow(p)&Q,'#2b4556'); f(p,'#79b2c7'); f(p&(Y<342),'#a9d6de'); f(p&em(484,342,9,1.6),'#e9f3e6'); f(p&(X>509),'#5d93ac')
    e=em(224,345,19,4.6); f(grow(e),'#22384a'); f(e,'#5f7f8d'); f(e&((X//4+Y//2)%2==0),'#4a6878'); f(edge(e),'#8aa8b1')
    for x,y in ((3,304),(131,303),(203,304),(312,306),(420,303),(515,304),(561,304),(338,326),(96,326),(548,326),(262,326),(618,336),(40,336),(389,336),(160,336)):   # grass
        for q in range(r.randint(3,6)): a=x+q*2+r.randint(-1,1); h_=r.randint(2,5); f(ln(a,y,a+r.choice((-1,0,1)),y-h_),r.choice(('#5e9350','#8dba5c','#3a7350')))
    for x,y,c in ((392,321,'#d98a3f'),(150,319,'#8dba5c'),(604,318,'#d98a3f'),(256,341,'#8dba5c')): f(pm([(x,y),(x+3,y-2),(x+6,y),(x+3,y+2)]),c)
def trunk():
    m=pm([(318,300),(321,250),(319,226),(313,206),(320,204),(327,220),(334,204),(341,207),(335,228),(336,252),(340,300)]); f(ring(m),K); f(m,'#5d443a'); f(m&(X<323),'#7d5e4c'); f(m&(X>331),'#43312d')
    for x,y,h in ((325,222,9),(329,232,12),(322,238,10),(333,226,8)): R(x,y,x+1,y+h,'#43312d')
def bike(x=511,y=306,k=11):
    P=[(x,y-k-1),(x+33,y-k-1)]
    for cx,cy in P:
        o=em(cx,cy,k+1)&~em(cx,cy,k-.6); f(o,K); q=em(cx,cy,k-.6)&~em(cx,cy,k-1.7); f(q,'#b9c8c8')
        for a in range(4): v=a*math.pi/4+.3; f(ln(cx-math.cos(v)*(k-3),cy-math.sin(v)*(k-3),cx+math.cos(v)*(k-3),cy+math.sin(v)*(k-3)),'#a99f8e')
        f(em(cx,cy,1.8),K)
    a,b=P; s=(x+10,y-27); h=(x+27,y-28); c=(x+14,y-11)
    for p,q in ((a,s),(a,c),(s,c),(s,h),(c,h),(h,b)): m=ln(*p,*q,None,1); m|=np.roll(m,1,0); f(grow(m)&~m,K)
    for p,q in ((a,s),(a,c),(s,c),(s,h),(c,h),(h,b)): m=ln(*p,*q,None,1); f(np.roll(m,1,0),'#a8332f'); f(m,'#ea6a52')
    f(ln(s[0],s[1],s[0]-1,s[1]-4),K); m=pm([(s[0]-6,s[1]-7),(s[0]+5,s[1]-7),(s[0]+4,s[1]-4),(s[0]-4,s[1]-3)]); f(ring(m),K); f(m,'#8a5a42'); R(s[0]-5,s[1]-7,s[0]+4,s[1]-6,'#c08a62')
    f(ln(h[0],h[1],h[0]-1,h[1]-6),K); f(ln(h[0]-5,h[1]-7,h[0]+2,h[1]-7),K); R(h[0]-6,h[1]-7,h[0]-3,h[1]-5,'#8a5a42')
    m=pm([(h[0]+3,h[1]-6),(h[0]+15,h[1]-6),(h[0]+13,h[1]+3),(h[0]+5,h[1]+3)]); f(ring(m),K); f(m,'#c99a5c'); f(m&(((X+Y)%3)==0),'#94683c'); f(m&(Y<h[1]-5),'#ecc68a')
    f(em(c[0],c[1],2.6),K); f(em(c[0],c[1],1.5),'#c4cfcc')
def pigeon(x,y,d=1,c=('#7f93a6','#a9bac6','#5a6c80')):
    b=em(x,y-4,5.2,3.6); hd=em(x+d*4,y-8.4,2.4); t=pm([(x-d*3,y-6),(x-d*10,y-3),(x-d*9,y-1),(x-d*3,y-1.6)]); m=b|hd|t; f(ring(m),K); f(m,c[0]); f((b&(Y<y-5))|(hd&(Y<y-9)),c[1]); f(t,c[2]); R(x-3,y-4,x+3,y-3,c[2]); f(em(x+d*3.4,y-6.2,1.5),'#5fa39f'); R(x+d*7-(d<0),y-9,x+d*7+(d>0),y-8,'#eab06c'); R(x+d*5-(d<0),y-9,x+d*5+(d>0),y-8,K)
    R(x-2,y-1,x-1,y,'#d8705f'); R(x+1,y-1,x+2,y,'#d8705f')
def props():
    # chalkboard outside the shop
    mul(pm([(183,305),(201,305),(214,309),(196,309)]),(.62,.64,.76)); m=pm([(182,276),(199,276),(202,306),(179,306)]); f(ring(m),K); f(m,'#8d5637'); f(pm([(182,276),(184,276),(181,306),(179,306)]),'#c08a56'); n=pm([(184,279),(197,279),(199.4,302),(181.6,302)]); f(n,'#24373f'); f(em(191,287,4,2.2)&n,'#ffe9b8'); f(pm([(187.6,287),(184,284.4),(184,289.6)]),'#ffe9b8'); R(192,286,193,287,'#24373f')
    for y,a,b in ((293,185,196),(296,186,194),(299,185,192)): R(a,y,b,y+1,'#9cc0bd')
    # clipped bush in a pot by the door
    m=pm([(552-0+5,286),(552+19,286),(552+17,305),(552+7,305)]); mul(pm([(560,304),(570,304),(583,308),(570,308)]),(.62,.64,.76)); f(ring(m),K); f(m,'#c4694c'); f(m&(X<561),'#e89672'); f(m&(X>567),'#8a4640'); R(556,284,572,288,'#d98062'); R(556,284,572,285,'#f3b08e'); f(ring(rm(556,284,572,288)),K); R(556,284,572,288,'#d98062'); R(556,284,572,285,'#f3b08e'); R(570,285,572,288,'#8a4640')
    foliage([(564,272,11),(559,278,7),(570,278,7)],.12,71)
    bike(); pigeon(96,38,1); pigeon(112,38,-1,('#c9cfcf','#eef3ec','#93a0a6')); pigeon(414,88,-1)
def sparkle(x,y,n,c='#fffdf0',c2='#ffd75e'):
    for i in range(-n,n+1): c_=c if abs(i)<n else c2; R(x+i,y,x+i+1,y+1,c_); R(x,y+i,x+1,y+i+1,c_)
def goal(glow=True):
    if glow:
        for r_,a in ((44,.16),(33,.2),(23,.24)): mix(em(602,190,r_,r_*.86)&(Y<211)&(X<640),'#fff6c8',a)
def paste(a,x,y):      # rgba sprite, bottom-left anchor
    h,w=a.shape[:2]; y0=y-h
    for j in range(max(0,-y0),h):
        if y0+j>=H: break
        for i in range(max(0,-x),min(w,W-x)):
            if a[j,i,3]: im[y0+j,x+i]=a[j,i,:3]
def street():
    back(); trunk(); foliage([(300,168,34),(332,140,38),(364,166,32),(318,196,34),(350,200,34),(284,196,24),(382,196,22)]); ground(); shop(); house(); alley(); washing(); props(); lamp(); goal()
if __name__=='__main__':
    street(); np.save('street.npy',np.clip(im,0,255).astype(np.uint8))
