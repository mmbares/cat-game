"""Level 5, The hollow house: its first painting, in one piece. The level is now put together from art/objects/level5 by: node art/assemble.js level5
A change here no longer reaches the level. To bring the first painting back, without any later fix to the objects:
CANVAS=1630x890 LEFT=230 python3 art/house5.py --first-painting          (house7.py still uses the tools in this file)
Same tools and viewing direction as the other levels: depth runs up and to the LEFT, 3 across for every 1 up. The cat walks halfway back.
A gutted town house at golden hour. It is one room deep, so its back windows look out on the street behind, and the low sun shines in through them.
Makes level5/house.png, which goes behind the cat, level5/front.png with the cut edges and the near posts of the scaffold, which go over it, and
level5/near.png with the fronts of the furniture, which go over it as well. What the cat can knock is drawn by things.js, because it moves."""
import json,sys
from base import *
import facade as FC
from clear import place
from house4 import bx,slab,fr,panel,knob,stamp,poly,half,on_floor,solid,nearer,layer,NM,boards,OAK,OAKT,PINE,PINET,TEAL,RED,wood_front
W,H,LX=S.W,S.H,S.LX; FLOOR=830; up=lambda h:FLOOR-h; ONE,TWO,TOP=230,460,690; T=up(TOP); SUN=(766,478)

def tint(m,c,a): im[m]=im[m]*(1-a)+hx(c)*a
def sh(m,k=(.72,.68,.76)): S.mul(m,k)
def roll(m,dx,dy): return np.roll(m,(dy,dx),(0,1))
# ------------------------------------------------------------------ bricks, laid along any two directions
def brickwork(M,u,v,cols,mort,L=22,Hh=8,seed=1,hi=1.07,lo=.92):
    row=np.floor(v/Hh).astype(int); w=u+(row%2)*(L//2); col=np.floor(w/L).astype(int); a,b=w-col*L,v-row*Hh; r=np.random.default_rng(seed); k=(row*1931+col*7177)%8191
    c=np.array([hx(q) for q in cols],np.float32)[r.integers(0,len(cols),8191)]*r.uniform(.965,1.035,8191)[:,None].astype(np.float32); m=M; im[m]=c[k[m]]
    im[m&(b<1)]*=hi; im[m&(b>=Hh-2)]*=lo; q=m&((b>=Hh-1)|(a>=L-1)); im[q]=hx(mort)
WALL=('#b27d62','#ad785e','#b78467','#a87259','#ba8869','#a36d56'); MORT='#8f6250'
OUTER=('#b86f55','#b0674f','#c0785b','#a86049','#c58063','#9f5a47'); OMORT='#7d4a42'
# ------------------------------------------------------------------ the evening outside
SKYC=((0,'#6e96b6'),(52,'#8daab6'),(112,'#b5b8ab'),(186,'#d9c59a'),(268,'#f0cc86'),(360,'#fad27a'),(462,'#ffdd85'),(560,'#ffe8a6'))
def outside():
    for i,(y,c) in enumerate(SKYC):
        R(-LX,y,W,H,c)
        if i: f(rm(-LX,y-1,W,y)&((X%4)<2),c); f(rm(-LX,y,W,y+1)&((X%4)==0),SKYC[i-1][1])
    old=S.CL; S.CL=['#a4939d','#c4a39a','#e2b995','#f5d09a','#ffe6b0','#fff6d8']
    S.cloud([(-150,92,22),(-112,72,32),(-72,94,24),(-184,108,16)],21,124); S.cloud([(470,50,20),(508,36,28),(552,54,20)],33,78); S.cloud([(842,44,16),(874,34,22),(904,50,16)],23,66); S.CL=old
    for i,(x,y,w) in enumerate(((-210,196,120),(-60,150,90),(220,40,130),(690,96,110),(1010,30,120),(1330,120,90),(640,300,110),(520,404,90),(-190,330,130),(900,250,120),(960,440,130),(1130,300,120),(330,420,120),(130,250,110))):
        for j,(a,b,c) in enumerate(((.25,.6,'#fff3cf'),(.05,.85,'#ffe7b4'),(0,1,'#f6cf96'),(.3,.75,'#e6b48c'))): R(x+w*a,y+j*2,x+w*b,y+j*2+2,c); R(x+w*b,y+j*2,x+w*b+5,y+j*2+1,c); R(x+w*a-5,y+j*2+1,x+w*a,y+j*2+2,c)
    for r,k in ((330,.07),(250,.08),(180,.10),(122,.14),(78,.20),(46,.34)): S.mix(em(*SUN,r,r*.94),'#fff0b0',k)
    f(em(*SUN,26),'#fff6d2'); f(em(*SUN,22),'#fffdf0')
    # towers far away, then the row of houses on the other side of the street, both in the haze
    r=random.Random(5)
    for x0,w,h in ((-236,40,96),(-176,28,130),(-128,46,84),(-60,30,112),(30,44,92),(120,30,126),(206,48,80),(300,34,118),(396,42,90),(478,30,122),(560,46,86),(652,32,102),(850,40,112),(930,30,88),(1010,44,120),(1100,34,96),(1190,46,116),(1290,30,90),(1340,44,128)): S.tower(x0,600-h,x0+w,'#eebd86','#f8cf96','#e0a97c',(3,5,8,10),r.randint(1,99))
    x=-250; i=0; G=F0=up(60)
    while x<W-LX:
        w=(96,118,84,108,126,92)[i%6]; t=600-(0,22,8,30,14,26)[i%6]; c,l,d=(('#c98f77','#dda98a','#a97264'),('#d3a37e','#e8bd92','#b08268'),('#b98479','#cf9d8a','#996a66'),('#c7987f','#ddb192','#a47a6b'))[i%4]
        R(x,t,x+w,G,c); R(x+w-3,t,x+w,G,d); R(x-2,t-5,x+w+2,t,l); R(x-2,t-6,x+w+2,t-5,'#8f6460'); R(x-2,t,x+w+2,t+2,d); q=x+(12 if i%2 else w-30); R(q,t-24,q+18,t-6,d); R(q-1,t-26,q+19,t-23,l); [R(q+a,t-32,q+a+4,t-26,'#b9705a') for a in (3,11)]
        n=3 if w>100 else 2; s=(w-10)/n
        for j,y in enumerate(range(t+16,G-44,44)):
            for k in range(n):
                a=int(x+7+k*s+(s-20)/2); lit=(i*3+j*5+k*7)%4==0; R(a-3,y-3,a+21,y+29,l); R(a,y,a+18,y+26,'#ffe3a0' if lit else '#87798c'); R(a,y,a+18,y+8,'#fff0bd' if lit else '#a3909a'); R(a+8,y,a+10,y+26,l); R(a,y+12,a+18,y+14,l); R(a-5,y+28,a+23,y+31,l); R(a-5,y+31,a+23,y+32,d)
        if n==3: a=int(x+7+s+(s-20)/2); R(a-4,G-38,a+22,G,l); R(a,G-34,a+18,G,('#5f8a86','#8a6f8f','#a8705a')[i%3]); f(em(a+14,G-16,1.4),'#ffe3a0')
        x+=w; i+=1
    # their street, and on our side a yard of dust and gravel
    R(-LX,G,W,G+5,'#d9b58f'); R(-LX,G+5,W,G+6,'#a9836f'); R(-LX,G+6,W,G+26,'#a08a86'); R(-LX,G+6,W,G+8,'#8a7575'); n=noise(26,6,4,2); f(rm(-LX,G+8,W,G+26)&(n>.14),'#a9928b'); R(-LX,G+26,W,G+30,'#cfae8b'); R(-LX,G+30,W,G+31,'#97786a')
    M=rm(-LX,G+31,W,H); f(M,'#c19a76'); f(M&(n>.12),'#cba57f'); f(M&(n<-.16),'#b38c6c'); r=random.Random(9)
    for _ in range(760): x=r.randint(-LX,W-LX); y=r.randint(G+33,H-2); R(x,y,x+r.randint(1,3),y+1,r.choice(('#dcb98f','#a98465','#a98465','#e6c79c','#94735c')))
    for x,y in ((-214,838),(-40,866),(-206,874),(-22,812),(1352,872),(1386,832),(1336,816)): foliage([(x,y,6),(x+7,y+1,5),(x-6,y+1,5)],.16,x+300,lo=1,hi=6)
def yard():
    """What stands outside, on the building site: a skip full of rubble on the left, bricks on a pallet on the right."""
    # the skip: sides that slope outwards, a rim, two lugs for the chains
    x0,x1,y,b=-186,-62,800,866; C=('#dba23a','#f7cd72','#9f6d27','#ffe6a8','#7f5423'); sh(poly((x0+14,b-8),(x1+20,b-8),(x1+34,b+3),(x0+16,b+3)),(.70,.66,.72))
    E=poly((x0-30,y-10),(x0,y),(x0+16,b),(x0-12,b-10)); stamp(E,C[2]); [f(E&(np.abs(X-(x0-q)-(Y-y)*.26)<1),C[4]) for q in (10,20)]
    m=poly((x0-30,y-10),(x1-30,y-10),(x1,y),(x0,y)); stamp(m,'#5e4640')
    r=random.Random(4)
    for k in range(3):      # rubble, heaped
        for i in range(26):
            a=r.randint(x0-18+k*5,x1-20-k*3); q=y-4-k*7-r.randint(0,5)+abs(a-(x0+x1)/2+14)*.10*k; w,h=r.choice(((13,6),(9,7),(7,5),(11,5)))
            if a+w<x1-6: c=r.choice(OUTER+('#d9c3a2','#cdb494')); e=rm(a,q,a+w,q+h); f(ring(e),K); f(e,c); R(a,q,a+w,q+1,hx(c)*1.18); R(a,q+h-1,a+w,q+h,hx(c)*.78)
    for p,c in ((((-150,y+2),(-122,y-54),(-112,y-51),(-138,y+4)),('#8fa79b','#c0d2c4','#667f76')),(((-98,y+2),(-82,y-40),(-77,y-39),(-91,y+2)),('#c9925c','#efc48c','#8f5f3a')),(((-112,y+2),(-72,y-26),(-69,y-22),(-104,y+3)),('#d8a56c','#f5cf98','#9a6a42'))): m=poly(*p); stamp(m,c[0]); f(m&~roll(m,1,0),c[1]); f(m&~roll(m,-1,0),c[2])
    F=poly((x0,y),(x1,y),(x1-14,b),(x0+16,b)); stamp(F,C[0]); f(F&(Y>=b-7),C[2]); f(F&(Y<y+8),C[1]); R(x0+2,y+8,x1-1,y+9,C[4])
    for q in (.2,.5,.8): x=x0+16+(x1-x0-30)*q; m=rm(x-3,y+10,x+3,b-8); f(m,C[1]); R(x+2,y+10,x+3,b-8,C[2]); R(x+3,y+10,x+5,b-8,'#c08a30')
    for a,b_ in ((-150,846),(-96,838),(-124,852)): f(em(a,b_,5,2.4)&F,'#b5792c')
    for x in (x0+12,x1-20): box3_(x,y+14,x+8,y+20,'#8d8a8c','#c9c4bd','#5f5a63')
    # bricks on a pallet
    x0,x1,b=1346,1386,866; sh(poly((x0-6,b-12),(x1+4,b-12),(x1+24,b+3),(x0+10,b+3)),(.70,.66,.72))
    F,T_,E,V,dep=bx(x0-8,b-62,x1-8,b-9,('#b0674f','#d99a78','#7e483d','#eab08c','#6b3b34')); brickwork(F,X-x0,Y-b,OUTER,OMORT,13,6,4); brickwork(E,(x0+30-X)*1.,V-b,('#8a5144','#83493e','#935a4a'),'#603630',13,6,5); f(T_&((X+3*dep)%13<1),'#a86049'); R(x0+7,b-57,x0+48,b-56,'#eab08c')
    F,T_,E,V,dep=bx(x0-10,b-9,x1-6,b-2,PINE); [R(x,b-1,x+7,b+3,'#4a332c') for x in (x0+11,x0+26,x0+41)]
def box3_(x0,y0,x1,y1,c,l,d): m=rm(x0,y0,x1,y1); f(ring(m),K); f(m,c); R(x0,y0,x1,y0+1,l); R(x0,y0,x0+1,y1,l); R(x1-2,y0+1,x1,y1,d); R(x0,y1-1,x1,y1,d)
# ------------------------------------------------------------------ the back wall. Everything on it is scenery and gets softened
def torn(x0,x1,y0,y1,free,seed,rough=30,inset=0):
    """A patch of the old rooms that is still on the wall. free: the sides where it has come off (l r t b)"""
    n=noise(26,26,seed,3)*rough+noise(5,5,seed+7,2)*9; d=np.full((H,W),99.,np.float32)
    if 'l' in free: d=np.minimum(d,X-x0)
    if 'r' in free: d=np.minimum(d,x1-X)
    if 't' in free: d=np.minimum(d,Y-y0)
    if 'b' in free: d=np.minimum(d,y1-Y)
    return rm(x0,y0,x1,y1)&(d-inset-12+n>0)
def patch(x0,x1,h0,h1,free,seed,paper,skirt=None):
    """Plaster first, a little wider, and the wallpaper on it."""
    y0,y1=up(h1),up(h0)-10; a=torn(x0,x1,y0,y1,free,seed); a=S.clean(a.astype(int),2)>0; f(ring(a)&rm(x0,y0,x1,y1),'#7d5850'); f(roll(a,2,2)&~a&rm(x0,y0,x1,y1),'#86605a'); f(a,'#d8bd9c'); n=noise(12,9,seed+3,2); f(a&(n>.2),'#e0c8a8'); f(a&(n<-.22),'#ccaf8f'); f(a&~roll(a,0,1),'#f0dcbc')
    b=torn(x0,x1,y0,y1,free,seed,30,11); b=S.clean(b.astype(int),2)>0; b&=a; keep=im.copy(); paper(x0,x1,y0,y1); new=im.copy(); im[:]=keep; im[b]=new[b]; f(ring(b)&a,'#b99b80'); f(b&~roll(b,-1,0)&~roll(b,-1,-1)&(noise(9,9,seed+5,1)>0),'#efe2c8')
    if skirt: m=a&(Y>=y1-13); f(m,skirt[0]); f(m&(Y==y1-13),K); f(m&(Y==y1-12),skirt[1]); f(m&(Y>=y1-3),skirt[2])
def sprigs(c,l,dots,step=(30,24)):
    def g(x0,x1,y0,y1):
        R(x0,y0,x1,y1,c); f(rm(x0,y0,x1,y1)&((X//15)%2==0),l)
        for j,y in enumerate(range(y0+10,y1,step[1])):
            for x in range(x0+8+(step[0]//2 if j%2 else 0),x1,step[0]):
                for a,b,q in ((0,-3,0),(0,-2,0),(-1,-1,0),(1,-1,0),(-2,0,0),(2,0,0),(0,0,1),(0,1,2),(0,2,2),(0,3,2),(-2,2,2),(2,3,2)): R(x+a,y+b,x+a+1,y+b+1,dots[q])
    return g
def stripes(c,l,d,w=20):
    def g(x0,x1,y0,y1): R(x0,y0,x1,y1,c); q=np.mod(X,w); m=rm(x0,y0,x1,y1); f(m&(q<w//2),l); f(m&((q==0)|(q==w//2-1)),d); f(m&(q==w//2+w//4)&(Y%6<3),l)
    return g
def tiled(c,l,d):
    def g(x0,x1,y0,y1):
        R(x0,y0,x1,y1,'#ddc79f'); a=y1-104; R(x0,a,x1,y1,c); r=random.Random(3)
        for j,y in enumerate(range(a,y1,13)):
            for i,x in enumerate(range(x0,x1,13)):
                if r.random()<.07: R(x,y,x+13,y+13,'#c9ad8d'); R(x,y,x+13,y+1,'#a88a70'); continue
                R(x,y,x+13,y+1,l); R(x+12,y,x+13,y+13,d); R(x,y+12,x+13,y+13,d)
                if (i+j)%7==0: R(x+4,y+4,x+8,y+8,'#7fa59d')
        R(x0,a-6,x1,a,'#6f9a94'); R(x0,a-6,x1,a-5,'#a9c9be'); R(x0,a-1,x1,a,'#4d736f')
    return g
def hall(x0,x1,y0,y1):
    stripes('#ddc194','#e4cb9f','#d2b385',26)(x0,x1,y0,y1); a=y1-78; R(x0,a,x1,y1,'#8f7a6c'); R(x0,a-1,x1,a,K); R(x0,a,x1,a+5,'#b39c87'); R(x0,a,x1,a+1,'#d8c3a8'); R(x0,a+5,x1,a+6,'#6d5a51')
    for x in range(x0+4,x1,38): R(x,a+12,x+30,y1-20,'#7f6b5f'); R(x,a+12,x+30,a+13,'#5f4e47'); R(x,a+12,x+1,y1-20,'#5f4e47'); R(x,y1-21,x+30,y1-20,'#ab947f'); R(x+29,a+12,x+30,y1-20,'#ab947f')
def hearth(cx,h,kind):
    """A fireplace that hangs in the air, because the floor in front of it is gone."""
    b=up(h)-10; c,l,d=kind; m=rm(cx-40,b-84,cx+40,b); f(ring(m),K); f(m,c); R(cx-40,b-84,cx-38,b,l); R(cx+37,b-84,cx+40,b,d); o=rm(cx-22,b-54,cx+22,b)|em(cx,b-54,22,10)&(Y<b-54); f(ring(o),K); f(o,'#3a2a30'); f(o&(Y>b-12),'#54403f'); [R(x,b-16,x+2,b-4,'#1f171d') for x in range(cx-14,cx+15,7)]; R(cx-16,b-17,cx+17,b-15,'#1f171d')
    for x in (cx-36,cx+27): R(x,b-66,x+9,b-4,l); R(x+7,b-66,x+9,b-4,d); R(x+3,b-62,x+4,b-8,d)
    R(cx-7,b-76,cx+7,b-68,l); f(em(cx,b-72,3,2.6),d); m=rm(cx-46,b-91,cx+46,b-84); f(ring(m),K); f(m,l); R(cx-46,b-86,cx+46,b-84,d); sh(rm(cx-42,b-84,cx+42,b-80),(.8,.78,.84))
WIN=[(164,TWO+60,'sash'),(350,TWO+60,'film'),(540,TWO+60,'bare'),(750,TWO+60,'bare'),(964,TWO+60,'bare'),(1140,TWO+60,'sash'),(164,ONE+56,'film'),(350,ONE+56,'sash'),(540,ONE+56,'bare'),(750,ONE+56,'bare'),(964,ONE+56,'bare'),(1140,ONE+56,'sash'),(164,56,'sash'),(350,56,'bare'),(964,56,'sash'),(1140,56,'film')]
def hole(x,h,e=0):
    x0=x-30; y1=up(h)-10; y0=y1-120
    if h<TWO: return rm(x0-e,y0-e,x0+84+e,y1+e)
    return rm(x0-e,y0+42,x0+84+e,y1+e)|(em(x0+42,y0+42,42+e)&(Y<y0+42))
def window(x,h,kind,SKY):
    """An opening as deep as the wall is thick: what is further back sits further up and to the left, so its right side and its foot show."""
    x0=x-30; y1=up(h)-10; y0=y1-120; f(hole(x,h,7),K); f(hole(x,h,6),'#d9c3a2'); m=hole(x,h,6)&~hole(x,h,4); f(m&(X<x0+30),'#f3e3c4'); f(hole(x,h,2),'#b89c80'); f(hole(x,h,1),K); A=hole(x,h); B=A&roll(A,-13,-4); im[A]=SKY[A]; S.mix(A&~em(*SUN,27),'#ffe9ae',.22)
    q=A&~B; f(q,'#e6bd90'); f(q&(X>=x0+79),'#cfa27c'); f(q&(X<x0+74),'#f3cf9e'); f(q&(Y%8==0)&(Y<y1-4),'#d3a67f'); f(q&(Y>=y1-4),'#ffe9b4'); f(ring(B)&A,'#94654f')
    if kind!='bare':
        # the old sash, against the light
        r=B&~(hole(x,h,-5)&roll(hole(x,h,-5),-13,-4)) if h<TWO else B&~(roll(hole(x,h,-5),-13,-4)&hole(x,h,-5)); C=('#9a7565','#c79f80','#6f4d47')
        bars=r|(B&(np.abs(X-(x0+36))<2))|(B&(np.abs(Y-(y0+62))<3)); 
        if kind=='sash':
            g=B&~bars; S.mix(g,'#d7e4dc',.16); u=(X-x0)+(Y-y0)*.7; [S.mix(g&(u>s)&(u<s+w),'#ffffff',.34) for s,w in ((34,8),(46,3),(96,9))]
        f(grow(bars)&B&~bars,'#5b3f3c'); f(bars,C[0]); f(bars&~roll(bars,1,0),C[1]); f(bars&~roll(bars,-1,0),C[2]); f(bars&~roll(bars,0,1),C[1])
        if kind=='film':
            # builder's plastic, taped over it. One corner has come loose
            m=B&~poly((x0+46,y1+2),(x0+90,y1-30),(x0+90,y1+2)); S.mix(m,'#ffe9c0',.62); q_=X-x0+np.sin((Y+x)/17.)*1.6+np.sin((Y+x)/7.)*.7
            for z,c_,k in ((9,'#d9a878',.40),(11,'#fffaf0',.8),(24,'#fffaf0',.55),(41,'#d9a878',.35),(43,'#fffaf0',.8),(57,'#d9a878',.40),(59,'#fffaf0',.55)): S.mix(m&(np.abs(q_-z)<1),c_,k)
            f(ring(m)&B&(X>x0+36)&(Y>y1-40),'#fffdf0'); f(roll(ring(m)&B&(X>x0+36)&(Y>y1-40),1,1)&B&~m,'#a5765c')
            for a,b,w,h_ in ((x0+4,y0+44,9,4),(x0+62,y0+44,9,4),(x0+2,y1-30,4,9),(x0+2,y0+70,4,9),(x0+20,y1-9,10,4)): R(a,b,a+w,b+h_,'#6fa9b4'); R(a,b,a+w,b+1,'#a9d2d4')
    s=rm(x0-9,y1,x0+93,y1+5); f(ring(s),K); f(s,'#e8d3ae'); R(x0-9,y1,x0+93,y1+1,'#fff1cc'); R(x0-9,y1+4,x0+93,y1+5,'#a98c72'); sh(rm(x0-6,y1+6,x0+94,y1+10),(.78,.74,.80))
    return A
def stairs_gone():
    """Where the stairs used to go up: the wall under them was painted, and every step has left its edge."""
    n=13; x,y=906,up(0)-10; dx,dy=15,(up(0)-up(ONE))/n; m=np.zeros((H,W),bool)
    for i in range(n): m|=rm(x-(i+1)*dx,y-(i+1)*dy,x-i*dx,y)
    m&=torn(700,906,up(ONE)-10,y,'',12); q=torn(700,1000,up(ONE)-60,y,'b',14,40); f(m&q,'#cdb594'); nn=noise(40,26,8,2); f(m&q&(nn>.24),'#d4bd9c'); f(m&q&(nn<-.24),'#c5ac8c')
    for i in range(n):
        a,b=x-(i+1)*dx,y-(i+1)*dy; R(a,b-3,a+dx+2,b,'#6f4b44'); R(a,b-4,a+dx+2,b-3,'#c79f86'); R(a+dx,b,a+dx+2,b+dy-3,'#6f4b44')
def back_wall(SKY):
    M=rm(54,T-10,1242,F0b); brickwork(M,X,Y-F0b,WALL,MORT); n=noise(120,70,3,2); S.mix(M&(n>.16),'#c79a7e',.16); S.mix(M&(n<-.18),'#7a5257',.16); S.mix(M&(Y>F0b-90)&(Y>F0b-60-n*60),'#7a5257',.10)
    for y in range(T+4,F0b,8):      # a brick stands out here and there
        r=random.Random(y)
        for _ in range(5): x=54+r.randint(0,53)*22+(11 if ((y-F0b)//8)%2 else 0); c=r.choice(('#c1917a','#8f6257','#b98a72')); q=F0b+((y-F0b)//8)*8; R(x,q,x+21,q+7,c); R(x,q,x+21,q+1,hx(c)*1.08)
    # the chimney breast, black from smoke around each fireplace
    C=rm(600,T-10,704,F0b); brickwork(C,X-600,Y-F0b,('#b08170','#aa7a69','#b78a76','#a57363'),MORT,20,8,6); R(600,T-10,602,F0b,'#cfa388'); R(701,T-10,704,F0b,'#7f564e'); sh(rm(704,T-10,712,F0b),(.86,.83,.88))
    for h in (0,ONE,TWO): n=noise(18,26,h+5,2); q=up(h)-10; d=np.sqrt(((X-652)/34.)**2+((Y-(q-92))/76.)**2)+n*.8; S.mix(C&(d<1)&(Y<q-80),'#4f3639',.34); S.mix(C&(d<.62)&(Y<q-80),'#3f2b30',.3)
    stairs_gone()
    patch(54,290,TWO,TWO+186,'tr',41,sprigs('#a9b79a','#a2b194',('#c8cfae','#e2b08e','#839a7c')),('#c4b294','#e8d9b8','#93836d'))
    patch(960,1242,TWO,TWO+186,'tl',42,stripes('#d6ad68','#dfba78','#c79c58'),('#c4b294','#e8d9b8','#93836d'))
    patch(54,430,ONE,ONE+188,'r',43,sprigs('#b592a0','#ae8a99',('#d6b6b8','#f0d2a6','#8f7a86')),('#cdb9a0','#eddcc0','#998672'))
    patch(930,1242,ONE,ONE+188,'l',44,stripes('#92a8ae','#9db2b5','#83999f',24),('#c4c1ae','#e6e1c8','#93917f'))
    patch(54,410,0,188,'r',45,hall); patch(1010,1242,0,188,'l',46,tiled('#d9d6c0','#eceada','#b9b7a4'))
    # where the missing floors sat: a dark line, and a pocket for every beam
    for h in (ONE,TWO):
        y=up(h)-10; m=rm(470,y-2,838,y+22); S.mix(m,'#6b474a',.30); R(470,y-3,838,y-2,'#c9a284')
        for x in range(478,832,46): m=rm(x,y+3,x+18,y+19); f(ring(m),K); f(m,'#3d2a33'); f(m&(Y<y+6),'#2a1c26'); R(x,y+17,x+18,y+19,'#6f4b46')
    hearth(652,TWO,('#a9b0a2','#c9cdb9','#7f877d')); hearth(652,ONE,('#d9c8aa','#f1e4c8','#a99779')); hearth(652,0,('#8d6552','#b08871','#66463f'))
    # an old gas pipe and a run of cable
    for x,a,b in ((880,up(ONE+190),up(ONE)-10),): f(rm(x-1,a,x+4,b),K); R(x,a,x+3,b,'#b7785a'); R(x,a,x+1,b,'#e0a582'); [R(x-2,q,x+5,q+4,'#8f5a48') for q in range(a+20,b,52)]
    # holes in the wall where the light comes in
    G=np.zeros((H,W),bool)
    for x,h,k in WIN: G|=window(x,h,k,SKY)
    return G
F0b=up(0)-10
# ------------------------------------------------------------------ light
def reach(x,h):
    """How far down the light from an opening goes: to the floor under it, or on down through the hollow."""
    base=max(q for q in (0,ONE,TWO) if q<=h); fl=up(base)-10
    if base and 470<x+12<846: return (F0b if base==ONE else up(ONE)+60),True
    return fl,False
def lean(x): return float(np.clip((x+12-SUN[0])/520.,-1,1))
def shaft(x,h,a=.13,only=None):
    """The low sun, straight through an opening and down into the house. The beams spread out from the sun and fade."""
    x0=x-30; y1=up(h)-10; y0=y1-120; end,open_=reach(x,h); L=float(end-y0-18); k=lean(x)*1.15; wide=lambda u,s,g:(X>=x0+s+k*(Y-y0-18)*.72-g*(Y-y0-18)*.06)&(X<x0+u+k*(Y-y0-18)*.72+g*(Y-y0-18)*.10)
    B=(Y>=y0+18)&(Y<end)
    if only is not None: B&=only
    for m,w in ((B&wide(78,2,1),1.),(B&wide(58,20,.4),.8)):
        for i in range(6): t=(Y-y0-18)/L; S.mix(m&(t>=i/6.)&(t<(i+1)/6.),'#ffdc8e' if w==1 else '#ffe9ae',a*w*(1-.13*i))
def pool(x,h,only,a=.40):
    """Where the light lands on a floor."""
    c=x+12+lean(x)*110; y=up(h); S.mix(poly((c-46,y-10),(c+30,y-10),(c+96,y+10),(c+4,y+10))&only,'#ffe9ae',a)
# ------------------------------------------------------------------ the shell of the house
def side(k0,k1,h0,h1): k=30-X; v=Y+np.floor(k/3.); return (k>=k0)&(k<k1)&(v>=up(h1))&(v<up(h0)),k,v
RISE=76
def gable(X0): k=X0-X; v=Y+np.floor(k/3.); return k,v,(np.abs(k)<=30)&(v>=T-RISE*(1-np.abs(k)/30.))
def left_side():
    k,v,G=gable(30); M=G&(k<30)&(v<up(-24)); f(ring(M),K); brickwork(M,k+40,v-up(0),OUTER,OMORT,17,8,12); n=noise(40,40,6,2); S.mix(M&(n>.2),'#dc9f78',.18); S.mix(M&(n<-.2),'#7a4a4c',.18); sh(M,(.92,.88,.92)); m=M&(v>=up(12)); f(m,'#b7a794'); f(m&(v<up(10)),'#e0d0b6'); f(m&(np.mod(k,20)<1),'#8a7a6d'); f(m&(v==up(12)),K)
    m=M&(v<T-RISE*(1-np.abs(k)/30.)+7); f(m,'#d9c8aa'); f(m&(v<T-RISE*(1-np.abs(k)/30.)+2),'#f6e9cb'); f(ring(m)&M,K)
    for h in (ONE-14,TWO-14): m=M&(v>=up(h+6))&(v<up(h)); f(m,'#cdb999'); f(m&(v==up(h+6)),'#f1e1c0'); f(ring(m)&M,K)
    # one window on each floor, boarded up
    for i,h in enumerate((56,ONE+56,TWO+56)):
        w=lambda a,b,c,d:(k>=a)&(k<b)&(v>=up(d))&(v<up(c)); q=w(-20,21,h-4,h+104); f(ring(q),K); f(q,'#dcc9a8'); f(q&(k>=19),'#f6e7c6'); q=w(-16,17,h,h+100); f(ring(q),K); f(q,'#3d2a33')
        for j,z in enumerate((4,30,55,79)):
            t=(j%2*2-1)*(i%2*2-1); vv=v+np.floor(k*t/11.); b=(k>=-19)&(k<20)&(vv>=up(h+z+17))&(vv<up(h+z)); c=('#d3a066','#cb965e','#daa970')[(i+j)%3]; f(ring(b),K); f(b,c); f(b&(vv==up(h+z+17)),'#f2cc94'); f(b&(vv>=up(h+z+2)),'#9a6c42'); f(b&((k*3+vv*7)%23==0),'#b07e4e'); [f(b&(np.abs(k-a)<1)&(np.abs(vv-up(h+z+9))<1),K) for a in (-15,15)]
        q=w(-24,25,h-10,h-4); f(ring(q),K); f(q,'#e6d4b2'); f(q&(v==up(h-4)),'#fff3d0')
def right_side():
    """The inside of the right wall."""
    k,v,G=gable(1270); M=G&(k<30)&(v<up(0)); f(ring(M),K); brickwork(M,k+40,v-up(0),('#8f6259','#8a5d55','#96695f','#845850'),'#70494a',17,8,14)
    for h,c,l in ((TWO,'#a8895c','#b19264'),(ONE,'#6f8288','#778b90'),(0,'#a39f8c','#b0ad9a')): q=M&(v>=up(h+176))&(v<up(h))&(k>-8+noise(20,20,h+3,2)*40); f(ring(q)&M,'#5e3f40'); f(q,c); f(q&((k//10)%2==0),l); f(q&(v>=up(h+13)),'#8d7d6c'); f(q&(v==up(h+13)),K)
    sh(M&(k>=26),(.8,.78,.84)); return M
def frame(x,back):
    """Two rafters that lean against each other over the depth of the house. The far one is painted first."""
    P0,P1,P2=(x+30,T+10),(x,T-RISE),(x-30,T-10); C=('#c18a55','#eabb82','#875a3a') if not back else ('#94684a','#c08f63','#6b4836'); (a,b),(c,d)=((P1,P2) if back else (P1,P0)); m=poly((a-4,b),(a+4,b),(c+4,d),(c-4,d)); stamp(m,C[0]); f(m&~roll(m,1,0),C[1]); f(m&~roll(m,-1,0),C[2])
def roof():
    def ridge(a,b): m=rm(a,T-RISE-3,b,T-RISE+6); stamp(m,'#a8744a'); R(a,T-RISE-3,b,T-RISE-1,'#efc48c'); R(a,T-RISE+4,b,T-RISE+6,'#7a5236')
    def batten(a,b,t,c): x,y=-30*t,-RISE+(RISE-10)*t; R(a+x-1,T+y-1,b+x+1,T+y+4,K); R(a+x,T+y,b+x,T+y+3,c); R(a+x,T+y,b+x,T+y+1,'#dcab76')
    L_=list(range(62,430,44)); R_=list(range(902,1262,44))
    for xs in (L_,R_): [frame(x,True) for x in xs]
    [batten(902,1262,t,'#a87850') for t in (.3,.55,.8)]; [batten(62,240,t,'#a87850') for t in (.45,.75)]
    # some slates are still on the far side of the roof, by the right wall
    for j in range(5):
        t0=.24+j*.15; y=T-RISE+(RISE-10)*t0; x1=1262-30*t0; x=x1-(150-j*26)
        while x<x1-2: w=min(15,x1-x); m=rm(x,y,x+w,y+12); f(ring(m),K); c=('#6d8390','#647a88','#768c97')[int(x+j*5)%3]; f(m,c); R(x,y,x+w,y+1,'#a9bcc0'); R(x+w-2,y+1,x+w,y+12,'#50636f'); x+=16
    left_side(); ridge(30,412); ridge(884,1270)
    for xs in (L_,R_): [frame(x,False) for x in xs]
def stack():
    """The chimney, on top of the back wall."""
    x0,x1,y,b=604,700,40,T-10; E=np.zeros((H,W),bool); u=x0-1-X; V=Y+np.floor(u/3.); E=(u>=0)&(u<24)&(V>=y)&(V<b); m=rm(x0,y,x1,b); f(ring(E|m),K); brickwork(m,X-x0,Y-b,OUTER,OMORT,15,7,15); brickwork(E,u*1.,V-b,('#8a5144','#83493e','#935a4a'),'#603630',15,7,5); shelf(x0-6,x1+6,y+3,9,8,'#e3d2b2','#f8ecd0','#bba88c','#6b5650',skew=0,seed=4,step=26); shelf(x0-3,x1+3,y+22,5,4,'#c98a6a','#e0a582','#9f5f4b','#5e3a36',skew=0)
    for x in (x0+4,x0+30,x0+56): m=rm(x,y-24,x+16,y-3); stamp(m,'#c4694c'); f(m&(X<x+4),'#eb9a74'); f(m&(X>x+12),'#8a4640'); m=rm(x-2,y-27,x+18,y-22); stamp(m,'#d77f5e'); R(x-2,y-27,x+18,y-26,'#f9c09c')
    # weathered top of the wall, where the roof is missing
    for a,b_ in ((430,600),(704,892)):
        r=random.Random(a); x=a-34
        while x<b_-34: w=r.randint(26,36); h=r.choice((0,0,3,0,5)); m=rm(x,T-15+h,min(x+w-1,b_-34),T-8); f(ring(m),K); f(m,'#cbb596'); R(x,T-15+h,min(x+w-1,b_-34),T-14+h,'#f0ddbb'); x+=w
# ------------------------------------------------------------------ floors
def deck_boards(M,y,seed,x0,x1,ragged=(False,False)):
    """New floor boards, five rows of them. ragged: this end was torn out, so the boards stop where they broke."""
    r=random.Random(seed); cols=('#d3a173','#cb9869','#dba97b','#c79264')
    for j in range(5):
        a=y-10+4*j; d=y+10-a-2; L0=x0+30-3*d; R0=x1+30-3*d; l=L0-(r.randint(4,24) if ragged[0] else 0); q=R0+(r.randint(4,26) if ragged[1] else 0)
        row=rm(l,a,q,a+4); u=X+3*(y+10-Y)
        if ragged[0] or ragged[1]: e=row&~M; f(ring(row)&~M&(Y>=a-1),K); 
        m=row&((X<L0)|(X>=R0)|M); x=x0-r.randint(20,70); f(m,cols[0])
        while x<x1+90:
            w=r.randint(70,130); p=m&(u>=x)&(u<x+w); f(p,r.choice(cols)); f(p&(u<x+2),'#8a5c40')
            for _ in range(w//22): z=r.randint(x,x+w-10); f(p&(u>=z)&(u<z+r.randint(5,14))&(Y==a+r.randint(1,2)),r.choice(('#b98458','#e6ba8a')))
            x+=w
        f(m&(Y==a),'#edc593'); f(m&(Y==a+3),'#9a6a48')
        if ragged[1]: f(m&(X>=q-1),'#f3d6a4'); f(rm(q,a+1,q+2,a+3),'#dcb07c')
        if ragged[0]: f(rm(l-2,a+1,l,a+3),'#dcb07c')
def slab_(x0,x1,h,ragged,seed):
    y=up(h); a,b=half(60); dep=y+b-Y; wall_=x0==84; Tm=(dep>0)&(dep<=2*b)&(X>=(x0 if wall_ else x0+a-3*dep))&(X<x1+a-3*dep); u=x0+a-1-X; V=Y+np.floor(u/3.); E=(u>=0)&(u<60)&(V>=y+b)&(V<y+b+24)&(not wall_); F=rm(x0 if wall_ else x0+a,y+b,x1+a,y+b+24); f(ring(Tm|E|F),K)
    if not wall_:      # the end of the floor: a beam seen from its side, boards on it and laths under it
        f(E,'#9a6a48'); f(E&(V<y+b+4),'#c79264'); f(E&(V==y+b+4),K); f(E&(V==y+b+5),'#c0906a'); f(E&(V>=y+b+19),'#cdb594'); f(E&(V==y+b+18),K); f(E&((u*3+V*5)%29==0),'#7f5439')
    deck_boards(Tm,y,seed,x0,x1,ragged); return F
def floor_front(x0,x1,h,seed):
    y=up(h)+10; l=x0 if x0==84 else x0+30; m=rm(l,y,x1+30,y+24); f(ring(m),K); f(m,'#5c3f3c'); f(m&(Y<y+4),'#d9a878'); f(m&(Y==y),'#f6d3a0'); f(m&(Y==y+4),K)
    for x in range(l+10,x1+24,46):
        w=min(16,x1+29-x); b=rm(x,y+5,x+w,y+18); f(ring(b)&m,K); f(b,'#dba970'); f(b&(X==x),'#f6d3a0'); f(b&(Y==y+5),'#f6d3a0'); f(b&(X>=x+w-2),'#a87449'); c=em(x+6,y+12,5,4)&~em(x+6,y+12,4,3)|em(x+6,y+12,2,1.5); f(c&b,'#b98352')
    f(m&(Y>=y+19),'#e2cba6'); f(m&(Y==y+18),K); f(m&(Y==y+23),'#a98c72'); r=random.Random(seed)
    for _ in range(int((x1-x0)/60)): x=r.randint(x0+34,x1+4); w=r.randint(8,22); q=rm(x,y+19,x+w,y+24); f(q&m,'#8d6448'); f(q&m&(Y%2==0),'#c08e62')      # laths, where the plaster fell off
    return grow(m)
# ------------------------------------------------------------------ the scaffold
STL=('#8fa0a8','#dfe6e2','#5c6c78')
def tube(x,y0,y1,far=False,w=5):
    c,l,d=STL if not far else ('#76838c','#a8b2b2','#535f6b'); m=rm(x-w//2,y0,x-w//2+w,y1); f(ring(m),K); f(m,c); R(x-w//2+1,y0,x-w//2+2,y1,l); R(x-w//2+w-2,y0,x-w//2+w,y1,d); f(rm(x-w//2+1,y0,x-w//2+w-1,y0+1),K); return ring(m)|m
def clampit(x,y,far=False): m=rm(x-5,y-4,x+6,y+4); c=('#c98a45','#f3c27a','#8a5a30') if not far else ('#9a7350','#bf946a','#6d5040'); f(ring(m),K); f(m,c[0]); R(x-5,y-4,x+6,y-3,c[1]); R(x-5,y+2,x+6,y+4,c[2]); R(x-1,y-1,x+2,y+1,K); return grow(m)
def bar(x0,y0,x1,y1,far=True):
    n=math.hypot(x1-x0,y1-y0); a,b=-(y1-y0)/n*2,(x1-x0)/n*2; m=poly((x0+a,y0+b),(x1+a,y1+b),(x1-a,y1-b),(x0-a,y0-b)); f(ring(m),K); f(m,'#76838c'); f(m&~roll(m,0,1),'#a8b2b2')
DECK=(ONE+42,TWO); PX=(593,727); PT=up(TWO+74)
def scaffold_far():
    bar(569,F0b,699,up(DECK[0])); bar(699,up(DECK[0])-9,569,up(DECK[1]))
    for x in PX:
        tube(x-26,PT-9,F0b,True); R(x-34,F0b-3,x-17,F0b+1,K); R(x-33,F0b-3,x-18,F0b,'#6f5340')
        for h in DECK: clampit(x-26,up(h)+4,True)
    for h in DECK: m=rm(567,up(h)+2,701,up(h)+6); f(ring(m),K); f(m,'#76838c'); R(567,up(h)+2,701,up(h)+3,'#a8b2b2')
def deck(h):
    x0,x1,y=590,730,up(h); a,b=27,9; dep=y+b-Y; Tm=(dep>0)&(dep<=2*b)&(X>=x0+a-3*dep)&(X<x1+a-3*dep); u=x0+a-1-X; V=Y+np.floor(u/3.); E=(u>=0)&(u<54)&(V>=y+b)&(V<y+b+7); F=rm(x0+a,y+b,x1+a,y+b+7); f(ring(Tm|E|F),K); j=np.floor((dep-1)/6).astype(int); f(Tm,'#deb273')
    for q,c in enumerate(('#e3b87b','#d8aa69','#e6bf85')): p=Tm&(j==q); f(p,c); f(p&(np.mod(dep-1,6)==5),'#f7dca6'); f(p&(np.mod(dep-1,6)==0),'#a97a48'); r=random.Random(int(h)+q); [f(p&(X+3*dep>=z)&(X+3*dep<z+r.randint(6,16))&(np.mod(dep-1,6)==r.randint(2,4)),r.choice(('#c89555','#f2d199'))) for z in [r.randint(600,740) for _ in range(9)]]
    f(E,'#a97a48'); f(E&(V==y+b),'#d9ac70'); f(F,'#cf9c5c'); f(F&(Y==y+b),'#f7dca6'); f(F&(Y>=y+b+5),'#9a6c42'); f(E&(V>=y+b+5),'#7d5636')
    for x in (x0+a+1,x1+a-5): f(rm(x,y+b,x+4,y+b+7),'#8fa0a8'); R(x,y+b,x+4,y+b+1,'#dfe6e2')
    return F
def scaffold_near():
    m=np.zeros((H,W),bool)
    for h in DECK: F=rm(617,up(h)+9,757,up(h)+16); m|=grow(F); q=rm(612,up(h)+17,762,up(h)+21); f(ring(q),K); f(q,STL[0]); R(612,up(h)+17,762,up(h)+18,STL[1]); R(612,up(h)+20,762,up(h)+21,STL[2]); m|=grow(q)
    for x in PX:
        m|=tube(x+26,PT+9,up(0)+7); [m.__ior__(clampit(x+26,up(h)+19)) for h in DECK]; q=rm(x+16,up(0)+5,x+37,up(0)+10); f(ring(q),K); f(q,'#b0805a'); R(x+16,up(0)+5,x+37,up(0)+6,'#dcb07c'); m|=grow(q); q=rm(x+20,up(0)+2,x+33,up(0)+5); f(ring(q),K); f(q,STL[0]); R(x+20,up(0)+2,x+33,up(0)+3,STL[1]); m|=grow(q)
    return m
# ------------------------------------------------------------------ furniture
CLO=('#a8968f','#c4b3a4','#dccdb6','#efe2c8','#fbf3dc','#fffdf0')
def drape(x0,x1,y,base,drop,seed,d=30,lift=0,slope=0):
    """A dust sheet over something that is already painted: its top, its front and its left side, with a hem that hangs unevenly.
    drop: how far down it reaches. slope: how much further on the left than on the right."""
    a,b=half(d); r=random.Random(seed); X0,X1=x0-1,x1+1; dep=y+b-Y; Tm=(dep>0)&(dep<=2*b)&(X>=X0+a-3*dep)&(X<X1+a-3*dep); u=X0+a-1-X; V=Y+np.floor(u/3.)
    waves=[(r.uniform(9,14),r.uniform(0,6),1.),(r.uniform(19,28),r.uniform(0,6),1.2),(r.uniform(5,7),r.uniform(0,6),.45)]; g=lambda s:sum(k*np.sin(s*2*math.pi/w+p) for w,p,k in waves)
    s=X-X0-a; wide=X1-X0; hem=y+b+drop+g(s*1.)*1.6+slope*(1-s/wide); F=(s>=0)&(s<wide)&(Y>=y+b)&(Y<np.minimum(hem,base+b-1)); s2=-u*1.; hem2=y+b+drop+slope+g(s2*1.3+3)*1.5; E=(u>=0)&(u<6*b)&(V>=y+b)&(V<np.minimum(hem2,base+b-1)); sh(roll(F,0,3)&~F&(s>=0)&(s<wide)&(Y<base+b),(.74,.70,.78)); f(ring(Tm|F|E),K)
    t=(Y-y-b)/float(max(8,drop)); z=g(s*1.); tone=3.1+z*.62*np.clip(t*2.4,.15,1)-t*.55-(s>wide-5)*.8+(s<3)*.9; paint_tones(F,tone); z=g(s2*1.3+3); paint_tones(E,1.35+z*.55*np.clip((V-y-b)/float(max(8,drop))*2.4,.15,1)-((V-y-b)/float(max(8,drop)))*.4)
    n=noise(16,4,seed+3,2); paint_tones(Tm,4.35+n*1.5); f(F&(Y==y+b),CLO[5]); f(E&(V==y+b),CLO[3]); f((F&~roll(F,0,-1))|(E&~roll(E,0,-1)),CLO[1]); return Tm,F,E
def paint_tones(m,t): q=np.clip(np.floor(t+(((X+Y)%2)*.5-.25)*.30+.5),0,5).astype(int); [f(m&(q==i),c) for i,c in enumerate(CLO)]
def backrest(x0,x1,y,h,seed,d=30):
    """The back of a covered armchair, behind the cat: high and round, with the sheet pulled tight over it."""
    a,b=half(d); l,r=x0-a+4,x1-a+1; t=y-b-h; m=(rm(l,t+15,r,y-b+3)|em(l+17,t+15,17,15)|em(r-17,t+15,17,15)|rm(l+17,t,r-17,y-b+3))&(Y<y-b+3); side_=np.any([roll(m,-3*q,-q) for q in range(1,4)],0)&~m; f(ring(m|side_),K); paint_tones(side_,1.6+0*Y); n=noise(15,22,seed,2); paint_tones(m,3.6+n*2.0-(Y-t)/float(h)*1.3-(X>r-6)*1.2); f(m&~roll(m,0,1),CLO[5]); f(m&~roll(m,1,0),CLO[4]); f(ring(m)&side_,CLO[2])
def feet(x0,x1,base,c=('#6f4836','#a5714d','#4a302a'),d=30,w=6,h=7):
    a,b=half(d)
    for x in (x0-a+3,x1-a-9): box3_(x,base-b-h,x+w-1,base-b,c[2],c[0],'#33211e')
    for x in (x0+a+3,x1+a-w-3): box3_(x,base+b-h,x+w,base+b,*c)
def crate(x0,x1,y,base,mark=None):
    a,b=half(30); on_floor(x0,x1,base); F,Tm,E,V,d=bx(x0,y,x1,base,('#c48d58','#ecbd84','#8c5d3d','#f8d9a4','#75492f')); wood_front(F,('#b27d4c','#d9a46c'),x0,11); n=max(2,int(round((base-y)/14.))); q=[y+(base-y)*i/n for i in range(1,n)]
    for z in q: z=int(z); R(x0+a,z+b,x1+a,z+b+1,'#5c3a28'); R(x0+a,z+b+1,x1+a,z+b+2,'#e6b67e'); f(E&(V==z+b),'#5c3a28')
    for x in (x0+a,x1+a-7): R(x,y+b+1,x+7,base+b-1,'#d59f66'); R(x,y+b+1,x+1,base+b-1,'#f4cd96'); R(x+6,y+b+1,x+7,base+b-1,'#8c5d3d'); [f(em(x+3.5,z+b,1),'#5c3a28') for z in (y+5,(y+base)//2,base-5)]
    for z in (10,20): f(Tm&(np.abs(d-z/3.*1.5)<.6),'#b57f4e')
    u=x0+a-1-X; f(E&((u<5)|(u>=25)),'#a06c46'); f(E&((u==5)|(u==24)),'#5c3a28')
    if mark:
        c=(x0+x1)//2+a; z=(y+base)//2+b; m=rm(c-10,z-8,c+10,z+8); f(ring(m),'#5c3a28'); f(m,'#f1e2c0'); mark(c,z)
    solid(x0,x1,y,base)
def m_knob(c,z): f(em(c-2,z,4.4),'#7a4a30'); f(em(c-2.4,z-.4,3.2),'#e0b354'); R(c+3,z-1,c+7,z+1,'#7a4a30')
def m_nail(c,z): [ (R(c+q,z-4,c+q+1,z+5,'#4d5a62'),R(c+q-1,z-5,c+q+2,z-4,'#4d5a62')) for q in (-5,0,5)]
def m_tile(c,z): [R(c+i*5-5,z+j*5-5,c+i*5-1,z+j*5-1,('#4f9aa2','#e0a65a')[(i+j)%2]) for i in (0,1) for j in (0,1)]; R(c+5,z-5,c+7,z+4,'#4d5a62')
def lumber(x0,x1,y,base):
    a,b=half(30); on_floor(x0,x1,base); F,Tm,E,V,d=bx(x0,y,x1,base-3,('#deb077','#f2d09a','#a9784c','#ffe9bd','#8f623f')); u=x0+a-1-X; r=random.Random(3); n=4; step=(base-3-y)/n
    for x in (x0+20,(x0+x1)//2,x1-26): box3_(x+a,base+b-4,x+a+9,base+b,'#8f623f','#c08a58','#5c3a28')
    for i in range(n):
        z0,z1=int(y+i*step)+b,int(y+(i+1)*step)+b; c=('#deb077','#d6a66c','#e4ba84','#d9a970')[i]; m=F&(Y>=z0)&(Y<z1); f(m,c); f(m&(Y==z0),'#ffe3b0'); f(m&(Y>=z1-2),'#a9784c'); f(m&(Y==z1-1),'#5c3a28')
        for _ in range(12): q=r.randint(x0+a+4,x1+a-20); g=z0+2+r.randint(0,4); R(q,g,min(x1+a-2,q+r.randint(6,18)),g+1,r.choice(('#c08e58','#f0c98f')))
        for w in range(3):      # the sawn ends of three boards side by side
            p=E&(V>=z0)&(V<z1)&(u>=w*10)&(u<w*10+10); f(p,('#c89560','#c08c58','#cf9d68')[(w+i)%3]); f(p&(V==z0),'#e6bc85'); f(p&((V==z1-1)|(u==w*10+9)),'#5c3a28'); f(p&(np.abs((u-w*10-4.5)**2/9.+(V-(z0+z1)/2.)**2/6.-1)<.5),'#9a6a42')
    for q in (4,7): f(Tm&(d==q),'#b98650')
    solid(x0,x1,y,base)
def pillow(x0,x1,y0,y1,q=5):
    """A rectangle with round corners."""
    return rm(x0+q,y0,x1-q,y1)|rm(x0,y0+q,x1,y1-q)|em(x0+q,y0+q,q)|em(x1-q,y0+q,q)|em(x0+q,y1-q,q)|em(x1-q,y1-q,q)
def sacks(x0,x1,y,base,n):
    """Paper sacks of plaster, one on top of the other. They bulge, and the ends are folded and sewn."""
    a,b=half(30); on_floor(x0,x1,base); h=(base-y)/n
    for i in reversed(range(n)):
        z0,z1=int(round(y+i*h)),int(round(y+(i+1)*h)); s=(0,2,-1)[i%3] if i else 0; l,r=x0+max(s,0),x1+min(s,0); c=(('#d2a878','#ecca98','#a37a55','#f7deb0'),('#c89c6c','#e2bd8b','#98704e','#efd2a2'))[i%2]
        # from the wall toward us: the same soft outline over and over, so the long side comes out round as well
        parts=[pillow(l-a+3*q,r-a+3*q,z0-b+q,z1-b+q) for q in range(2*b+1)]; A=np.any(parts,0); f(ring(A),K); f(A,c[2]); Tm=A&(Y<z0+b)&(X<r+a-3*(z0+b-Y)); f(Tm,c[1])
        for q in range(2*b): f((parts[q]&~roll(parts[q],0,1))&Tm,c[1])
        u=l+a-X; V=Y+np.floor(u/3.); E=A&(u>0)&(V>=z0+b+3); f(E,c[2]); f(E&(V<z0+b+5),hx(c[2])*1.14); f(E&(V>=z1+b-4),hx(c[2])*.86); [f(E&(u==q)&(V>z0+b+5)&(V<z1+b-4),hx(c[2])*.84) for q in (6,22)]
        F=parts[-1]; f(F,c[0]); f(F&(Y<z0+b+3),c[1]); f(F&~roll(F,0,1),c[3]); f(F&(Y>=z1+b-4),hx(c[0])*.88); f(F&~roll(F,0,-1),c[2]); f(F&~roll(F,-1,0),c[2])
        for q in (l+a+5,r+a-7): R(q,z0+b+3,q+1,z1+b-3,c[2]); [R(q-1,w,q+2,w+1,'#f7deb0') for w in range(z0+b+4,z1+b-3,3)]
        e=(l+r)//2+a; m=rm(e-10,z0+b+4,e+10,z1+b-4); f(m,'#4f8794'); R(e-10,z0+b+4,e+10,z0+b+5,'#86b6bb'); f(poly((e-5,z1+b-6),(e+6,z1+b-6),(e+3,z0+b+6),(e-2,z0+b+6))&m,'#f3e3c0')
    solid(x0,x1,y,base)
def tiles(x0,x1,y,base):
    a,b=half(30); on_floor(x0,x1,base); F,Tm,E,V,d=bx(x0,y,x1,base-8,('#c9d3c8','#eef0e0','#8fa09d','#ffffff','#7d8f8e')); u=x0+a-1-X; r=random.Random(5)
    for i,z in enumerate(range(y+b,base-8+b,6)):
        c=('#d3dccf','#c2cec4','#dbe2d5')[(i*2)%3]; o=r.choice((0,0,1)); m=F&(Y>=z)&(Y<z+6); f(m,c); f(m&(Y==z),'#eef2e2'); f(m&(Y==z+5),'#87a19f'); m=E&(V>=z)&(V<z+6); f(m,'#9db0ab'); f(m&(V==z),'#b2c2ba'); f(m&(V==z+5),'#6f8a8a')
    q=Tm&(d>1)&(d<10)&(X>x0+a+4-3*d)&(X<x1+a-4-3*d); f(q,'#d9e0d0'); c=(np.floor((X+3*d-x0-a)/12.).astype(int)+np.floor((d-1)/4.5).astype(int))%2==0; f(q&c,'#6fa5a5'); f(q&~c&(np.mod(X+3*d-x0-a,12)>4)&(np.mod(X+3*d-x0-a,12)<8),'#e0a65a'); f(Tm&(d==1),'#ffffff')
    for x in (x0+10,x1-14): R(x+a,y+b,x+a+3,base-8+b,'#4d7f95'); R(x+a,y+b,x+a+1,base-8+b,'#8fc0cf'); f(Tm&(np.abs(X+3*d-x-a-1)<1.6),'#6aa0b3')
    F,Tm,E,V,d=bx(x0-1,base-8,x1+1,base,PINE); [f(m_,'#3f2b29') for m_ in (F&(Y>=base-5+b)&(((X-x0-a)%22)>6)&(((X-x0-a)%22)<20),)]; solid(x0,x1,y,base)
def toolchest(x0,x1,y,base):
    a,b=half(30); on_floor(x0,x1,base); C=('#b8504a','#e58673','#7c3538','#ffb49c','#632a30'); F,Tm,E,V,d=bx(x0,y,x1,base-4,C); [box3_(x,base+b-5,x+6,base+b,'#3f474f','#7d8a90','#23292f') for x in (x0+a+3,x1+a-9)]
    for z in (3,13,23): m=rm(x0+a+4,y+b+z+2,x1+a-4,y+b+z+10); f(ring(m),C[4]); f(m,C[0]); R(x0+a+4,y+b+z+2,x1+a-4,y+b+z+3,C[1]); R(x0+a+12,y+b+z+5,x1+a-12,y+b+z+7,'#e8e2d0'); R(x0+a+12,y+b+z+7,x1+a-12,y+b+z+8,C[4])
    f(Tm&(d>2)&(d<9)&(X>x0+a+5-3*d)&(X<x1+a-5-3*d),'#4b4a52'); f(Tm&(d==8)&(X>x0+a+5-3*d)&(X<x1+a-5-3*d),'#33333b'); f(Tm&(d>2)&(d<9)&((X+3*d)%9<1)&(X>x0+a+5-3*d)&(X<x1+a-5-3*d),'#5d5c64'); solid(x0,x1,y,base)
def armchair(x0,x1,y,base,seed,c):
    """An armchair under a sheet that is a little too short for it. The seat is where the cat stands, the arms are higher, and their near halves go over the cat."""
    a,b=half(30); on_floor(x0,x1,base); backrest(x0,x1,y,34,seed); feet(x0,x1,base); bx(x0+1,y+6,x1-1,base-6,c); F=rm(x0+1+a,y+6+b,x1-1+a,base-6+b); f(F&(Y>=base-6+b-3),c[4]); f(F&(Y==base-6+b-4),'#e0b354'); w=11; drop=base-y-18
    def arm(l,r,s): T_,F_,E_=drape(l,r,y-9,base,drop+9,s,slope=2); nearer(F_&(Y<y+b+7)|(T_|E_)&(Y>=y-9)&(X>=l-2)&(Y<y+b)); f(ring(em((l+r)/2.+a+.5,y+b-1,4,4))&F_,CLO[2])
    arm(x1-w,x1,seed+1); drape(x0+w,x1-w,y,base,drop,seed,slope=0); arm(x0,x0+w,seed+2); solid(x0,x1,y,base)
def piano(x0,x1,y,base):
    a,b=half(30); on_floor(x0,x1,base); C=('#6f4238','#a06a53','#4a2c2c','#c08a6c','#3a2226'); feet(x0,x1,base,('#e0b354','#fff0bd','#94692a'),w=5,h=5); bx(x0+1,y+2,x1-1,base-5,C); l,r=x0+a+1,x1+a-1; wood_front(rm(l,y+b+3,r,base-6+b),('#643a32','#7d4d41'),7,40)
    # upper panel, the keys, the lip in front of them, the lower panel and the pedals
    m=rm(l+8,y+b+10,r-8,y+b+36); f(ring(m),C[4]); f(m,'#7a4a3e'); R(l+8,y+b+10,r-8,y+b+11,C[3]); m=rm(l+4,y+b+44,r-4,y+b+54); f(ring(m),K); f(m,'#fff8e6'); f(m&(Y>=y+b+52),'#cfc3ae')
    for i,x in enumerate(range(l+8,r-4,5)): R(x,y+b+44,x+1,y+b+54,'#8f8378'); (R(x-1,y+b+44,x+2,y+b+50,'#2a2024') if i%7 not in (2,6) else None)
    R(l,y+b+55,r,y+b+59,C[1]); R(l,y+b+55,r,y+b+56,C[3]); R(l,y+b+59,r,y+b+60,K); [box3_(x,y+b+42,x+4,y+b+59,C[0],C[1],C[2]) for x in (l,r-4)]; m=rm(l+10,y+b+66,r-10,base+b-12); f(ring(m),C[4]); f(m,'#6b3f36'); R(l+10,base+b-13,r-10,base+b-12,C[1])
    c=(l+r)//2; [ (R(c+q-1,base+b-10,c+q+6,base+b-4,K),R(c+q,base+b-9,c+q+5,base+b-5,'#e0b354'),R(c+q,base+b-9,c+q+5,base+b-8,'#fff0bd')) for q in (-9,3)]
    drape(x0,x1,y,base,24,31,slope=22); solid(x0,x1,y,base)
def drawers(x0,x1,y,base):
    a,b=half(30); on_floor(x0,x1,base); C=('#8d9f7c','#b8c69f','#647559','#d4dfb8','#55654c'); feet(x0,x1,base); bx(x0+1,y+2,x1-1,base-6,C); l,r=x0+a+1,x1+a-1; c=(l+r)//2
    for p,q in ((l+5,c-2),(c+2,r-5)): m=rm(p,y+b+8,q,base+b-11); f(ring(m),C[4]); f(m,'#98aa86'); R(p,y+b+8,q,y+b+9,C[1]); R(p,base+b-12,q,base+b-11,C[2]); [knob(z,y+b+25) for z in (p+12,q-12)]
    drape(x0,x1,y,base,13,35,slope=5); solid(x0,x1,y,base)
def clock(x0,x1,y,base):
    a,b=half(30); on_floor(x0,x1,base); C=('#935f42','#c48f64','#623d30','#e6b685','#4f3029'); bx(x0+1,y+2,x1-1,base,C); l,r=x0+a+1,x1+a-1; c=(l+r)//2; R(l,base+b-9,r,base+b,C[4]); R(l,base+b-9,r,base+b-8,C[1]); R(l,y+b+38,r,y+b+39,K); R(l,y+b+39,r,y+b+41,C[3])
    e=em(c,y+b+25,11); f(grow(e),K); f(e,'#e0b354'); e=em(c,y+b+25,9); f(e,'#fff8e6'); [R(c+int(round(7*math.sin(q)))-(0),y+b+25-int(round(7*math.cos(q))),c+int(round(7*math.sin(q)))+1,y+b+26-int(round(7*math.cos(q))),'#4a302a') for q in [i*math.pi/6 for i in range(12)]]; f(ln(c,y+b+25,c,y+b+20),K); f(ln(c,y+b+25,c+4,y+b+27),K)
    m=rm(l+7,y+b+45,r-7,base+b-14); f(ring(m),K); f(m,'#3f2b30'); R(c-1,y+b+45,c+1,base+b-27,'#e0b354'); e=em(c,base+b-23,4.6); f(grow(e)&m,K); f(e,'#e0b354'); f(em(c-1.4,base+b-24.4,1.8),'#fff0bd'); S.mix(m&((X-l)+(Y-y)*.6>42)&((X-l)+(Y-y)*.6<48),'#ffffff',.25)
    drape(x0,x1,y,base,10,37,slope=6); solid(x0,x1,y,base)
def dresser(x0,x1,y,base):
    a,b=half(30); c=x0-a+(x1-x0)//2+4; q=y-b-24; [box3_(c+k,y-b-30,c+k+4,y-b+3,'#8f623f','#d3a066','#6f4836') for k in (-25,21)]; e=em(c,q,17,21); f(grow(e,5),K); f(grow(e,4),'#b9824f'); f(grow(e,4)&~roll(grow(e,4),1,1),'#f0c68e'); f(grow(e),'#6f4836'); f(e,'#e9c98f'); f(e&(Y<q-6),'#c9c2a3'); f(e&(Y>q+7),'#f8dc97'); u=(X-c)+(Y-q)*.7; [S.mix(e&(u>s)&(u<s+w),'#fffdf0',.6) for s,w in ((-9,7),(2,3))]
    on_floor(x0,x1,base); C=('#7fa0a5','#b2cbc6','#587479','#d6e6dc','#4a6469'); feet(x0,x1,base,h=9); bx(x0+1,y+2,x1-1,base-8,C); l,r=x0+a+1,x1+a-1
    for z in (y+b+7,y+b+21): m=rm(l+5,z,r-5,z+11); f(ring(m),C[4]); f(m,'#8aabae'); R(l+5,z,r-5,z+1,C[1]); [knob(q,z+6,2) for q in (l+16,r-16)]
    drape(x0,x1,y,base,11,39,slope=8); solid(x0,x1,y,base)
def wardrobe(x0,x1,y,base):
    a,b=half(30); on_floor(x0,x1,base); C=('#8a5a48','#bd8a6a','#5c3a35','#e0b08a','#482c2b'); feet(x0,x1,base,C[:3],h=6,w=9); bx(x0+2,y+6,x1-2,base-6,C); l,r=x0+a+2,x1+a-2; c=(l+r)//2; wood_front(rm(l,y+b+8,r,base+b-8),('#7d4f40','#9a6852'),4,46)
    for p,q in ((l+5,c-2),(c+2,r-5)):
        m=rm(p,y+b+16,q,base+b-34); f(ring(m),K); f(m,'#94634f'); R(p,y+b+16,q,y+b+17,C[1]); R(p,y+b+16,p+1,base+b-34,C[1]); n=rm(p+6,y+b+30,q-6,base+b-42)|em((p+q)/2.,y+b+30,(q-p)/2.-6,8)&(Y<y+b+30); f(ring(n),C[4]); f(n,'#a4715a'); f(n&~roll(n,1,0),C[4]); f(n&~roll(n,0,1),C[4]); f(n&~roll(n,-1,0),C[1]); f(n&~roll(n,0,-1),C[1])
    m=rm(l+5,base+b-29,r-5,base+b-12); f(ring(m),K); f(m,'#94634f'); R(l+5,base+b-29,r-5,base+b-28,C[1]); [knob(q,base+b-20) for q in (l+22,r-22)]; [knob(c+q,y+b+66) for q in (-7,8)]
    slab(x0,x1,y,8,30,('#c79472','#ecc39a','#a06e55','#5c3a35'),seed=2); solid(x0,x1,y,base)
def horse(x0,x1,y,base,paint=False):
    """Boards on two sawhorses. The legs of each stand apart, one toward us and one toward the wall."""
    a,b=half(30); on_floor(x0,x1,base,30,.72); C=('#c48d58','#efc48c','#875a3a')
    for x in (x0+4,x1-6):
        m=poly((x-3,y+6),(x+2,y+6),(x-a+3,base-b),(x-a-3,base-b)); stamp(m,'#8f623f'); f(m&~roll(m,1,0),'#b07e4e')
    for x in (x0+4,x1-6):
        q=poly((x-9,base-20),(x+9,base-14),(x+9,base-10),(x-9,base-16)); stamp(q,'#a8744a'); m=poly((x-2,y+6),(x+4,y+6),(x+a+4,base+b),(x+a-3,base+b)); stamp(m,C[0]); f(m&~roll(m,1,0),C[1]); f(m&~roll(m,-1,0),C[2])
    slab(x0,x1,y,6,30,PINET,seed=x0,step=0); d=y+b-Y; Tm=(d>0)&(d<=2*b)&(X>=x0+a-3*d)&(X<x1+a-3*d); [f(Tm&(d==q),'#c99a62') for q in (4,7)]
    if paint:
        m=Tm&(X>x0+a+10-3*d)&(X<x1+a-8-3*d)&(d<9); f(m,'#ece2cc'); f(m&(d%2==0)&((X+3*d)%17>3)&((X+3*d)%17<14),'#b3a99a'); q=rm(x0+a+10,y+b,x1+a-8,y+b+9)&(Y<y+b+7+((X//5)%2)); f(ring(q)&(Y>y+b),K); f(q,'#dccfb6'); [R(x0+a+14,y+b+z,x1+a-14,y+b+z+1,'#b3a99a') for z in (2,5)]
        for x,c in ((x0+a+18,'#e0a65a'),(x0+a+30,'#5f97a5')): f(em(x-6,y,3,1.4),c)
# ------------------------------------------------------------------ all of it
def cut_brick(x0,x1,y0,y1):
    m=rm(x0,y0,x1,y1); f(ring(m),K); brickwork(m,X-x0,Y-y0,('#d98d6b','#d2835f','#e09a77','#cb7a58'),'#a5634e',15,7,8,1.12,.88); return m
def main():
    outside(); SKY=im.copy(); yard(); stack(); G=back_wall(SKY); wall=rm(54,T-10,1242,F0b)&~G
    M=right_side(); Q.push(wall,'#b08468',.72,.90,.80,.08); Q.push(M,'#87655a',.76,.88,.80,.08)
    # around each opening the wall catches the light
    for x,h,k in WIN: [S.mix(hole(x,h,e)&~hole(x,h,8)&wall,'#ffcf86',.10) for e in (30,22,14)]
    for r,k in ((300,.05),(230,.06),(170,.08),(120,.10),(80,.12)): S.mix(em(*SUN,r,r*.94)&wall,'#ffcf80',k)
    inside=(wall|M|rm(30,T,1300,up(0)+10))&~G
    for x,h,k in WIN: shaft(x,h,only=inside&(wall|M))
    # the ground floor
    fm=(Y>=F0b)&(Y<up(0)+10)&(X>=84)&(X<1300-3*(up(0)+10-Y)); f(rm(54,F0b-1,1242,F0b),K); boards(fm,up(0),5,('#b98560','#b07c58','#c08e69','#a87350'),'#7a5040','#d8a87c',('#9a6a4c','#cfa078')); sh(fm&(Y<F0b+3),(.70,.66,.74))
    for x,h,k in WIN[12:]: pool(x,0,fm)
    [pool(x,0,fm,.22) for x in (540,750)]; roof()
    crisp=lambda fn,m=None,sx=5,sy=2,a=.36: place(fn,sx,sy,a,inside if m is None else m)
    crisp(scaffold_far); g=up(0)
    # floor by floor, from the bottom, and from right to left
    crisp(lambda:crate(1078,1118,g-42,g,m_tile)); crisp(lambda:piano(864,1000,g-92,g)); crisp(lambda:armchair(800,850,g-46,g,33,('#9a6f8f','#c39bb8','#6a4a68','#dcbcd0','#573a56'))); crisp(lambda:horse(680,742,g-46,g)); crisp(lambda:sacks(466,508,g-48,g,3)); crisp(lambda:lumber(230,384,g-46,g)); crisp(lambda:crate(108,150,g-40,g,m_knob))
    fronts=[]
    def storey(h,parts,seed):
        for i,(x0,x1,rg) in enumerate(parts):
            sh(rm(x0-30,up(h)+13,x1-6,up(h)+32)&wall,(.74,.70,.78)); sh(rm(x0-30,up(h)+32,x1+2,up(h)+42)&wall,(.88,.85,.89)); slab_(x0,x1,h,rg,seed+i); fronts.append((x0,x1,h,seed+i))
            for x,q,k in WIN:
                d=up(h)+10-Y
                if abs(q-h-58)<6 and x0-40<x<x1: pool(x,h,(d>0)&(d<=20)&(X>=np.maximum(84,x0+30-3*d))&(X<x1+30-3*d))
    storey(ONE,[(1196,1270,(False,False)),(866,1130,(False,False)),(84,500,(False,True))],50); deck(DECK[0]); g1=up(ONE)
    crisp(lambda:horse(1034,1096,g1-44,g1)); crisp(lambda:sacks(946,988,g1-32,g1,2)); crisp(lambda:toolchest(872,916,g1-42,g1)); crisp(lambda:armchair(400,462,g1-44,g1,38,('#4f8f8c','#8cc6b8','#316264','#b4dfcf','#274f54'))); crisp(lambda:tiles(212,262,g1-84,g1)); crisp(lambda:crate(160,196,g1-44,g1,m_nail))
    storey(TWO,[(880,1270,(True,False)),(150,440,(False,True))],60); deck(DECK[1]); g2=up(TWO)
    crisp(lambda:wardrobe(1180,1270,g2-132,g2)); crisp(lambda:horse(1080,1146,g2-48,g2,True)); crisp(lambda:dresser(936,996,g2-46,g2)); crisp(lambda:clock(318,352,g2-86,g2)); crisp(lambda:drawers(208,318,g2-44,g2))
    for x,h,k in WIN: shaft(x,h,a=.05,only=inside)
    # what goes over the cat: the near half of the right wall, the cut edges and the near posts of the scaffold
    front=np.zeros((H,W),bool); m=(X>=1270)&(X<1301)&(Y>=T+np.floor((X-1270)/3.))&(Y<up(0)+np.floor((X-1270)/3.)); front|=m
    for x0,x1,h,s in fronts: front|=floor_front(x0,x1,h,s)
    front|=scaffold_near()
    for m in (cut_brick(60,84,T+10,up(0)+10),cut_brick(1300,1324,T+10,up(0)+10)): front|=grow(m)
    m=rm(60,up(0)+10,1324,up(-24)+10); f(ring(m),K); f(m,'#b7a794'); n=noise(7,5,3,2); f(m&(n>.14),'#c4b5a0'); f(m&(n<-.18),'#a59482'); R(60,up(0)+10,1324,up(0)+12,'#e6d6ba'); R(60,up(-24)+8,1324,up(-24)+10,'#86766b'); [R(x,up(0)+12,x+1,up(-24)+8,'#8f7f72') for x in range(112,1320,52)]; front|=grow(m)
    for a,b in ((60,440),(890,1324)): m=rm(a,T-4,b,T+10); f(ring(m),K); f(m,'#c08a56'); R(a,T-4,b,T-2,'#f0c48c'); R(a,T+7,b,T+10,'#875a3a'); grain_(a+4,T,b-4,T+7,int((b-a)/9)); front|=grow(m)
    a=np.clip(im,0,255).astype(np.uint8); out='level5'; cv2.imwrite(f'{out}/house.png',a[...,::-1])
    for n,m in (('front',front),('near',NM)): q=np.dstack([a[...,::-1],m.astype(np.uint8)*255]); q[~m]=0; cv2.imwrite(f'{out}/{n}.png',q)
    print(a.shape,int(front.sum()),int(NM.sum()))
def grain_(x0,y0,x1,y1,n):
    r=random.Random(n)
    for _ in range(n): x=r.randint(x0,x1-14); y=r.randint(y0,y1-1); R(x,y,x+r.randint(5,14),y+1,r.choice(('#a87449','#dba970')))
if __name__=='__main__':
    if '--first-painting' not in sys.argv: sys.exit('Level 5 is made of separate objects: node art/assemble.js level5. To paint it in one piece again, which undoes every later fix to an object, add --first-painting.')
    main()
