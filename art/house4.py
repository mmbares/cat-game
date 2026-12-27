"""Level 4, Behind the walls, painted. Run:  CANVAS=1500x830 LEFT=260 python3 art/house4.py
Same tools, light and viewing direction as the other levels: depth runs up and to the LEFT, 3 across for every 1 up.
The cat walks halfway back. A room's back wall ends 10 above its floor line and the floor is cut away 10 below it.
Makes level4/house.png, which goes behind the cat, and level4/front.png with the near halves of walls and the sawn edges, which go over it.
level4/near.png has the fronts and near legs of the furniture. Those go over the cat as well, even while it crawls."""
import sys, os
from base import *
import props as PR, facade as FC
from indoor import box3, grain, WD
W,H,LX=S.W,S.H,S.LX; P=Hn.P; FLOOR=770; up=lambda h:FLOOR-h; ONE,TWO,GROUND=214,428,182
ONLY=set(os.environ.get('ONLY','').split())
def layer(fn,mask):
    keep=im.copy(); fn(); out=im.copy(); im[:]=keep; im[mask]=out[mask]
def poly(*p): return pm(list(p))
def stamp(m,c,line=K): f(ring(m),line); f(m,c)
def knob(x,y,r=2.4): e=em(x,y,r); f(grow(e),K); f(e,'#ffd27a'); f(em(x-.6,y-.6,1),'#fff3c4')
# ------------------------------------------------------------------ solid things. x0..x1 and y are where the cat stands, d is how deep it is
def half(d): b=int(round(d/6.)); return 3*b,b
def bx(x0,y,x1,base,c,d=30):
    """A plain box. c: front, top, side, light edge, dark foot"""
    a,b=half(d); F,T,E,V,dep=FC.blockL(x0+a,x1+a,y+b,base+b,2*b,c[0],c[1],c[2],c[3]); f(F&(X==x0+a),c[3]); f(F&(X>=x1+a-2),c[4]); f(F&(Y>=base+b-2),c[4]); f(E&(V>=base+b-3),hx(c[2])*.8); f(T&(dep==1),c[3]); f(E&(X==x0+a-1),hx(c[2])*1.18); return F,T,E,V,dep
def slab(x0,x1,y,h,d,pal,seed=0,step=0): a,b=half(d); shelf(x0,x1,y+b,h,2*b,*pal,seed=seed,step=step)
def fr(x0,y0,x1,y1,c,d=30): a,b=half(d); box3(x0+a,y0+b,x1+a,y1+b,*c)
def panel(x0,y0,x1,y1,c,d=30,seed=None):
    """A door or drawer front: a raised frame around a flat field."""
    a,b=half(d); fr(x0,y0,x1,y1,c,d); m=rm(x0+a+4,y0+b+4,x1+a-4,y1+b-4)
    if m.any(): f(ring(m),c[2]); f(m,hx(c[0])*.95); R(x0+a+4,y1+b-5,x1+a-4,y1+b-4,c[1])
def wood_front(F,c,seed,n=22):
    ys,xs=np.where(F); grain(xs.min()+3-LX,ys.min()+3,xs.max()-3-LX,ys.max()-3,n,c,seed)
OAK=('#a5714d','#d9a472','#7d5139','#edc08e','#6f4836'); OAKT=('#e2b180','#f6d3a0','#a8734f','#6a4431'); PINE=('#cf9f66','#f0cc94','#a3764a','#fbe2b0','#99693f'); PINET=('#f0cc94','#fbe6ba','#c99a62','#8a5f3a')
TEAL=('#2f8f8f','#6cc9bd','#23686d','#8fdccd','#1a5059'); STEEL=('#a9b9bd','#dfe8e6','#7d9096','#f4f8f6','#64787f'); WHITE=('#e9ebe4','#ffffff','#b9bfbb','#ffffff','#a3aca9'); PLUM=('#8a6a9a','#c3a6d0','#654a76','#dcc6e6','#553c66'); PLUMT=('#c3a6d0','#e6d3ee','#8a6a9a','#4c3459'); GOLD=('#e0b354','#f8dc92','#ad8233','#fff0bd','#94692a'); RED=('#c0574a','#ec8d7a','#8f3b36','#ffb9a4','#7a302e'); SKYB=('#6f9fcb','#a9cbe8','#4d79a5','#d0e4f4','#406892')
def two(c): return (c[1],c[3],c[0],c[4])
NM=np.zeros((H,W),bool)
def nearer(m): NM[m]=True
def solid(x0,x1,y,base,d=30):
    """The front of a box stands nearer than the cat, which lives halfway back. It goes over the cat, into near.png."""
    a,b=half(d); nearer(rm(x0+a,y+b,x1+a+1,y+b+7)|rm(x0+a+2,y+b,x1+a-1,base+b+1))
def set_back(fn,d):
    """Paint something half its depth further back, so that its front is where the cat walks, and the cat is always in front of it."""
    a,b=half(d); keep=im.copy(); fn(); m=(im!=keep).any(2); new=im.copy(); im[:]=keep; ys,xs=np.where(m); im[ys-b,xs-a]=new[ys,xs]
def legs(x0,x1,y,base,c=WD,d=30,apron=8,low=None):
    """Four legs and the board under the top. The top itself is a slab. The cat walks in front of these: see lanes in level.js."""
    a,b=half(d); dk=(c['d'],'#8a5c42','#4a302a') if c is WD else c['dk']; lt=(c['m'],c['l'],c['d'])
    for x in (x0-a+3,x1-a-7): box3(x,y,x+5,base-b,*dk)
    if low: low()
    m=rm(x0+a+5,y+b,x1+a-5,y+b+apron+5); f(ring(m),K); f(m,dk[1] if c is WD else lt[0]); f(m&(Y>=y+b+apron+3),dk[0]); S.mul(m&(Y<y+b+8),(.82,.80,.86))
    for x in (x0+a,x1+a-6): box3(x,y+b,x+6,base+b,*lt)
def on_floor(x0,x1,base,d=30,k=.66):
    a,b=half(d); m=poly((x0-a+2,base-b-1),(x1-a+10,base-b-1),(x1+a+10,base+b+1),(x0+a+2,base+b+1)); S.mul(m,(k,k-.02,k+.08))
# ------------------------------------------------------------------ rooms
def side_of(x1,top,fl):
    """The inside of a room's right wall. U runs back from its near edge, V runs down it."""
    U=x1+29-X; V=Y+np.floor(U/3.); return U,V,(U>=0)&(U<60)&(V>=top)&(V<fl+10)
def turned(x1,top,fl,k=(.80,.79,.85)):
    """The side wall is the back wall's own paper, laid along the slope and a little darker."""
    U,V,A=side_of(x1,top,fl); g=im.copy(); iy=np.clip(V-20,top+20,fl-11).astype(int); ix=np.clip(x1-38-U+LX,0,W-1).astype(int); im[A]=(g[iy,ix]*np.array(k,np.float32))[A]; S.mul(A&(U>=54),(.90,.90,.93)); S.mul(A&(U==59),(.62,.62,.68)); S.mul(rm(x1-44,top,x1-30,fl-10),(.93,.93,.95)); return U,V,A
def boards(M,fl,seed=5,cols=('#a5734f','#99694a','#ad7c57','#905f44'),line='#6a4534',hi='#c4926a',marks=('#855740','#b88862')):
    r=random.Random(seed); f(M,cols[0]); d=fl+10-Y
    for j in range(5):
        a=fl-10+4*j; x=60-r.randint(0,60); row=M&(Y>=a)&(Y<a+4)
        while x<1260:
            w=r.randint(84,140); m=row&(X+3*d>=x)&(X+3*d<x+w); f(m,r.choice(cols)); f(m&(Y==a),hi); f(m&(X+3*d<x+3),line)
            for _ in range(w//18): q=r.randint(x,x+w-10); f(m&(X+3*d>=q)&(X+3*d<q+r.randint(4,14))&(Y==a+r.randint(1,2)),r.choice(marks))
            x+=w
        f(row&(Y==a+3),line)
def checks(M,fl,a='#e8ece4',b='#8fbcc0',w=26):
    d=fl+10-Y; u=X+3*d
    for j in range(4): row=M&(Y>=fl-10+5*j)&(Y<fl-5+5*j); q=row&((np.floor(u/w).astype(int)+j)%2==0); f(row,a); f(q,b); f(row&(Y==fl-10+5*j),'#ffffff'); f(q&(Y==fl-10+5*j),'#b7dadb'); f(row&(Y==fl-6+5*j),'#7f9a9c'); f(row&(u%w<1.5),'#a8bcbc')
def slabs_floor(M,fl):
    d=fl+10-Y; u=X+3*d; n=noise(20,6,31,2); f(M,'#93a09f'); f(M&(n>.15),'#9dabaa'); f(M&(n<-.18),'#889695'); f(M&(np.mod(u,96)<2),'#6d7c7d'); f(M&(np.mod(u,96)==2),'#aebbb8'); f(M&(Y==fl+9),'#707f80'); f(M&(Y==fl-10),'#b4c0bd')
def foot(x0,x1,fl): f(rm(x0,fl-11,x1,fl-10),K); S.mul(rm(x0,fl-10,x1,fl-7),(.66,.64,.72))
def crown(x0,x1,y,c='#efe2c4',l='#fffdf0',d='#cdbd9e'): m=rm(x0-2,y,x1+2,y+8); f(m,c); R(x0-2,y+1,x1+2,y+2,l); R(x0-2,y+4,x1+2,y+5,d); R(x0-2,y+7,x1+2,y+8,K); S.mul(rm(x0-2,y+8,x1+2,y+15),(.74,.74,.82))
def skirt(x0,x1,fl,c,l): R(x0,fl-22,x1,fl-21,K); R(x0,fl-21,x1,fl-10,c); R(x0,fl-21,x1,fl-20,l); R(x0,fl-13,x1,fl-11,hx(c)*.86)
def stone_wall(x0,x1,t,fl,c,seed):
    """Painted basement blocks: big, quiet, with a damp line near the floor."""
    r=random.Random(seed); R(x0,t,x1,fl-10,c); g=hx(c)
    for j,y in enumerate(range(t,fl-10,17)):
        x=x0-(16 if j%2 else 0)
        while x<x1: m=rm(max(x,x0),y,min(x+33,x1),min(y+16,fl-10)); f(m,g*r.uniform(.965,1.035)); R(max(x,x0),y,min(x+33,x1),y+1,g*1.09); R(max(x,x0),min(y+15,fl-11),min(x+33,x1),min(y+16,fl-10),g*.93); x+=34
        R(x0,min(y+16,fl-11),x1,min(y+17,fl-10),g*.84)
        for x in range(x0-(16 if j%2 else 0)+33,x1,34): R(x,y,x+1,min(y+17,fl-10),g*.84)
    n=noise(26,9,seed+4,2); S.mul(rm(x0,fl-46,x1,fl-10)&(n*30>(fl-30-Y)),(.92,.95,.95))
def joists(x0,x1,t):
    R(x0,t,x1,t+13,'#4b372f'); 
    for x in range(x0-20,x1,46): box3(x,t-2,x+15,t+13,'#8a604a','#b98a66','#553a30'); grain(x+3,t+1,x+11,t+11,3,('#6f4836','#a87a5a'),x)
    R(x0,t+13,x1,t+14,K); S.mul(rm(x0,t+14,x1,t+21),(.74,.74,.82))
def paper_study(x0,x1,t,fl):
    R(x0,t,x1,fl-10,'#a9c1b3'); f(rm(x0,t,x1,fl-10)&((X//16)%2==0),'#a3bcae')
    for j,y in enumerate(range(t+24,fl-90,22)):
        for x in range(x0+8+(16 if j%2 else 0),x1,32):
            for a,b in ((0,-3),(0,-2),(-1,-1),(1,-1),(0,0),(-2,1),(2,1),(0,1),(0,2),(-3,0),(3,0)): R(x+a,y+b,x+a+1,y+b+1,'#bfd3c4')
    a=fl-88; R(x0,a,x1,fl-10,'#1f5560'); R(x0,a-1,x1,a,K); R(x0,a,x1,a+6,'#357f85'); R(x0,a,x1,a+1,'#7cc4b8'); R(x0,a+5,x1,a+6,'#184753'); R(x0,a+6,x1,a+9,'#184450')
    for x in range(x0-35,x1,40): m=rm(x,a+13,x+31,a+62); f(m,'#1b4b57'); R(x,a+13,x+31,a+14,'#0f2f3a'); R(x,a+13,x+1,a+62,'#0f2f3a'); R(x,a+61,x+31,a+62,'#3c8a8d'); R(x+30,a+13,x+31,a+62,'#3c8a8d'); n=rm(x+5,a+18,x+26,a+57); f(n,'#235f69'); R(x+5,a+18,x+26,a+19,'#3f8d90'); R(x+5,a+18,x+6,a+57,'#3f8d90')
    R(x0,fl-21,x1,fl-20,K); R(x0,fl-20,x1,fl-10,'#1b4b57'); R(x0,fl-20,x1,fl-19,'#4b9a98'); crown(x0,x1,t)
def paper_bath(x0,x1,t,fl):
    R(x0,t,x1,fl-10,'#a7cfd6'); [R(x,t,x+1,fl-10,'#b7dae0') for x in range(x0,x1,14)]; a=fl-96; R(x0,a,x1,fl-10,'#e6eee8'); R(x0,a-1,x1,a,K); R(x0,a,x1,a+6,'#4f9aa2'); R(x0,a,x1,a+1,'#9ed8d6'); R(x0,a+5,x1,a+6,'#2f6f78')
    for j,y in enumerate(range(a+6,fl-20,13)):
        R(x0,y+12,x1,y+13,'#bccbc5')
        for x in range(x0-(9 if j%2 else 0),x1,18): R(x+17,y,x+18,min(y+13,fl-20),'#bccbc5'); R(x,y,x+17,y+1,'#ffffff')
    skirt(x0,x1,fl,'#4f9aa2','#9ed8d6'); crown(x0,x1,t,'#f3f3ea','#ffffff','#c9d2cc')
def paper_kids(x0,x1,t,fl):
    R(x0,t,x1,fl-10,'#8fa6d2'); r=random.Random(6)
    for j,y in enumerate(range(t+22,fl-82,20)):
        for i,x in enumerate(range(x0+12+(15 if j%2 else 0),x1,30)):
            c='#b4c5e6' if (i+j)%3 else '#f2dfa0'
            for a,b in ((0,-2),(0,-1),(0,0),(0,1),(0,2),(-2,0),(-1,0),(1,0),(2,0)): R(x+a,y+b,x+a+1,y+b+1,c)
    a=fl-78; R(x0,a,x1,fl-10,'#e2e3dc'); R(x0,a-1,x1,a,K); R(x0,a,x1,a+4,'#fffdf0'); R(x0,a+4,x1,a+5,'#b0b3b4'); [R(x,a+6,x+1,fl-22,'#c2c6c6') or R(x+1,a+6,x+2,fl-22,'#f6f5ec') for x in range(x0,x1,12)]; skirt(x0,x1,fl,'#d5d8d3','#ffffff'); crown(x0,x1,t,'#f3f0e2','#ffffff','#c9c7b8')
def paper_sew(x0,x1,t,fl):
    R(x0,t,x1,fl-10,'#ecd2b0'); f(rm(x0,t,x1,fl-10)&((X//22)%2==0),'#e7caa6')
    for j,y in enumerate(range(t+24,fl-40,24)):
        for x in range(x0+11+(22 if j%2 else 0),x1,44):
            for a,b,c in ((0,-2,'#d98f83'),(-2,0,'#d98f83'),(2,0,'#d98f83'),(0,2,'#d98f83'),(0,0,'#f5dfa0'),(-1,-1,'#e6ab9c'),(1,1,'#e6ab9c'),(3,3,'#93ad84'),(4,4,'#93ad84'),(3,5,'#93ad84')): R(x+a,y+b,x+a+1,y+b+1,c)
    skirt(x0,x1,fl,'#b98a66','#e8c096'); crown(x0,x1,t,'#f3e3c4','#fffdf0','#cdb894')
def door(x,b,c,glass=None):
    """A shut door in the back wall. glass paints what is behind its panes."""
    t=b-150; m=rm(x-6,t-6,x+70,b); f(ring(m)&(Y<b),K); f(m,'#efe2c4'); R(x-6,t-6,x+70,t-5,'#fffdf0'); R(x-6,t-6,x-5,b,'#fffdf0'); R(x+68,t-5,x+70,b,'#b7a585'); D=rm(x,t,x+64,b); f(ring(D)&m,K); f(D,c[0]); R(x,t,x+1,b,c[1]); R(x,t,x+64,t+1,c[1]); R(x+62,t,x+64,b,c[2])
    if glass: glass(x+8,t+9,x+56,b)
    else:
        for y0,y1 in ((t+12,t+66),(t+80,b-12)):
            for q in (x+9,x+35): n=rm(q,y0,q+20,y1); f(n,hx(c[0])*.93); R(q,y0,q+20,y0+1,c[2]); R(q,y0,q+1,y1,c[2]); R(q,y1-1,q+20,y1,c[1]); R(q+19,y0,q+20,y1,c[1])
    knob(x+58 if not glass else x+60,b-73); S.mul(rm(x,b-3,x+64,b),(.7,.7,.76))
def stairs(down):
    def g(a,t,z,b):
        u=b-(46 if down else 14); G=rm(a,t,z,u); f(ring(G),K); f(G,'#e9d2a0'); f(G&((X//8)%2==0),'#e4ca94'); S.mix(em((a+z)/2,t+22,22,30)&G,'#fff3c4',.6)
        for i in range(6):
            x0=a+i*8; y=u-54+i*11 if down else u-8-i*15; s=rm(x0,max(t,y),x0+8,u); f(s,'#a5714d'); f(s&(Y<y+3),'#d9a472'); f(s&(Y==y+3),'#6f4836'); f(s&(X==x0),'#6f4836'); q=rm(x0+3,max(t,y-28),x0+5,max(t,y)); f(q,'#7d5139')
        r=ln(a,(u-86) if down else (u-36),z,(u-20) if down else (u-126),t=2)&G; f(grow(r)&G,'#5a3a2a'); f(r,'#c08a60'); m=(a+z)//2; R(m-1,t,m+2,u,K); R(m-1,t,m+1,u,'#8a5c42')
        for w,k,q in ((8,.20,12),(3,.26,26)): v=(X-a)+(Y-t)*.7; S.mix(G&(np.mod(v,64)>q)&(np.mod(v,64)<q+w),'#f4fdfb',k)
        if down: n=rm(a,u+8,z,b-9); f(ring(n),'#4a302a'); f(n,'#8a5c42')
    return g
WALD=('#8f5f43','#c08a60','#5e3e2e')
def picture(x,y,w,h,fn):
    box3(x-4,y-4,x+w+4,y+h+4,WD['m'],WD['h'],WD['d']); f(ring(rm(x,y,x+w,y+h)),K); layer(fn,rm(x,y,x+w,y+h)); S.drop(rm(x-4,y-4,x+w+4,y+h+4),3,4,.36)
def oval(cx,fl,rx,cols,M):
    d=fl-(Y+.5); A=M&(Y>=fl-9)&(Y<fl+9); e=lambda k:np.sqrt(((X+.5-cx+3*d)/rx)**2+(d/8.4)**2); m=(e(1)<=1)&A; S.mul(np.roll(m,(1,3),(0,1))&~m&A,(.64,.62,.70)); [f((e(1)<=a)&A,c) for a,c in cols]
# ---- openings in the walls: a pale steel frame, a dark hole, and the cover hanging open below it
def on_side(x,U0,U1,y0,y1): U=x+29-X; V=Y+np.floor(U/3.); return (U>=30-U1)&(U<30-U0)&(V>=y0+10)&(V<y1+10)
def rim(m,q,x): nearer(grow(m)&~q&(X>=x))      # the near half of the frame goes over the cat, and over the end of the duct when that shows
def register(x,y):
    """The opening of a vent: no bigger than the cat needs, with a thin frame of painted metal. Dark inside, so it still reads as a way in."""
    m=on_side(x,-13,13,y-16,y+3); q=on_side(x,-11,11,y-14,y+1); rim(m,q,x); S.mul(np.roll(np.roll(m,3,1),2,0)&~m,(.8,.8,.86)); stamp(m,'#aebbb8','#3d5158'); f(m&~np.roll(m,1,0),'#dde6e2'); f(m&~np.roll(m,-1,0),'#7d9096'); f(q,'#17333c'); f(q&~np.roll(q,4,0),'#0e222a')
def vent(x,y,flap=True):
    register(x,y)
    if flap:
        m=poly((x-11,y+3),(x+11,y+10),(x+4,y+24),(x-18,y+17)); stamp(m,'#aebbb8','#3d5158'); [f((np.abs((Y-(y+2+k*4))-(X-(x-15-k*2.2))/3.)<.7)&m&shrink(m,2),'#64787f') for k in (1,2,3)]; f(m&~np.roll(m,1,0),'#eef4f1'); [f(em(a,b,1.4),'#64787f') for a,b in ((x-8,y+7),(x+7,y+12))]
def hood(x,y):
    F,T,E,V,dep=bx(x,y-18,x+16,y+3,STEEL,26); a,b=half(26); [f(F&(Y>=y-18+b+q)&(Y<y-17+b+q)&(X<x+a+12),'#64787f') for q in (4,8,12,16)]; f(ring(rm(x+a+12,y-15+b,x+a+16,y+b))&F,K); nearer(grow(F|T|E)&(X>=x+2)) # a closed box: it hides the cat that comes through it
def bk(x,y,row): PR.books(x,y,row)
def rowof(w,h,seed):
    r=random.Random(seed); o=[]; x=0
    while x<w-4: q=min(r.randint(3,6),w-x-1); o.append((q,h-r.randint(0,6),r.choice(('red','teal','gold','blue','cream','green')))); x+=q+1
    return o
# ------------------------------------------------------------------ the garden and the ground
def outside():
    im[:]=hx('#4d83ab')
    for i,(y,c) in enumerate(((0,'#5890b4'),(50,'#66a5c5'),(120,'#78b9cd'),(210,'#93cbd9'),(310,'#b3dce2'),(410,'#cbe8e8'),(470,'#e2ecd8'))):
        R(-LX,y,W,H,c)
        if i: f(rm(-LX,y-1,W,y)&((X%4)<2),c)
    S.cloud([(-120,70,24),(-86,54,32),(-50,72,24),(-150,84,18)],21,100); S.cloud([(300,30,18),(336,20,26),(376,34,20)],33,54); S.cloud([(1010,34,26),(1050,20,34),(1096,38,26)],23,66); S.wisp(-60,150,60); S.wisp(620,40,70); S.wisp(1150,120,60); S.wisp(-190,250,50)
    G=up(GROUND); foliage([(x,G-96-(i*7)%13,26) for i,x in enumerate(range(-270,170,24))],.08,61,lo=1,hi=6); foliage([(x,G-96-(i*7)%13,26) for i,x in enumerate(range(1176,1250,24))],.08,62,lo=1,hi=6)
    n=noise(30,8,4,2); M=rm(-LX,G-86,W,G+10); f(M,'#79b264'); f(M&(n>.12),'#86bd6c'); f(M&(n<-.16),'#6da55d'); f(M&(Y==G-86),'#4d8a50'); f(M&(Y<G-80),'#6aa15c'); r=random.Random(9)
    for _ in range(620): x=r.randint(-LX,W-LX); y=r.randint(G-80,G+7); c=r.choice(('#a7d67f','#a7d67f','#5b9152','#96c974')); R(x,y,x+1,y+2,c); R(x+2,y-1,x+3,y+2,c)
    for x,y,c in ((-28,G-8,'#fffdf0'),(-6,G-20,'#fffdf0'),(30,G+2,'#ffe08a'),(-60,G-46,'#fffdf0'),(60,G-4,'#fffdf0'),(14,G-32,'#f6a8b6')): [R(x+a,y+b,x+a+1,y+b+1,c) for a,b in ((0,-1),(-1,0),(1,0),(0,1))]; R(x,y,x+1,y+1,'#e8b23f')
    Q.push(rm(-LX,0,W,G+10),'#8b9fa6',.78,.95)
def soil(x1):
    G=up(GROUND); M=rm(-LX,G+10,x1,H); n=noise(34,18,8,3); f(M,'#5b4638'); f(M&(n>.14),'#66503f'); f(M&(n<-.16),'#503d32'); f(M&(Y<G+14),'#4f8a4a'); f(M&(Y<G+12),'#8fca70'); f(M&(Y==G+10),'#b9e08c'); r=random.Random(4)
    for x in range(-LX,int(x1),3): f(rm(x,G+14,x+2,G+14+r.randint(0,5)),'#4f8a4a')
    f(M&(Y>=G+20)&(Y<G+30)&(n>-.05),'#6d5443')
    for _ in range(46):
        x,y,a=r.randint(-LX,int(x1)-14),r.randint(G+34,H-8),r.randint(3,8); e=em(x,y,a,a*.62)&M; f(ring(e)&M,'#382a24'); f(e,'#8d8a80'); f(e&(Y<y-a*.2),'#b1ada0')
    S.mul(M&(Y>G+90),(.86,.86,.92)); S.mul(M&(Y>G+150),(.88,.88,.93))
# ------------------------------------------------------------------ the long side of the house. k is how far back, h how high
def K_(): k=130-X; return k,Y+np.floor(k/3.)
def wside(k0,k1,h0,h1): k,v=K_(); return (k>=k0)&(k<k1)&(v>=up(h1))&(v<up(h0))
def long_side():
    M=wside(-30,230,GROUND,642); f(ring(M),K); f(M,'#dfd5b4'); k,v=K_(); r=random.Random(2)
    for y in range(up(642),up(GROUND),9): row=M&(v>=y)&(v<y+9); f(row,hx('#dfd5b4')*r.uniform(.98,1.02)); f(row&(v==y),'#f5edd2'); f(row&(v==y+8),'#a89c7c'); f(row&(v==y+7),'#c8bc98'); q=r.randint(-20,220); f(row&(k==q),'#b5a986')
    S.mix(M&(k>150),'#8fa3a8',.10); S.mix(M&(k>195),'#7f97a4',.10); q=wside(-30,230,GROUND,GROUND+13); f(ring(q)&M,K); f(q,'#b4bcb4'); f(q&(v<up(GROUND+11)),'#dfe3d8'); f(q&(np.mod(k,26)==0),'#87918d'); S.mul(M&(v<up(628)),(.68,.68,.78))
    for h in (416,): q=wside(-30,230,h-6,h+6); f(ring(q)&M,K); f(q,'#efe6cb'); f(q&(v<up(h+4)),'#fffdf0'); f(q&(v>=up(h-4)),'#b9ab88')
    for a in (221,-30): q=wside(a,a+9,GROUND,642); f(ring(q)&M,K); f(q,'#efe6cb'); f(q&(k>=a+7),'#fffdf0'); f(q&(k<a+2),'#b9ab88')
    for i,(a,b) in enumerate(((62,98),(122,158),(182,218))):
        for lo,hi in ((289,355),(498,564)): side_window(a,b,lo,hi,i==0,lo<400)
def side_window(a,b,lo,hi,lit,first):
    k,v=K_(); q=wside(a-5,b+5,lo-4,hi+6); f(ring(q),K); f(q,'#efe6cb'); f(q&(v<up(hi+4)),'#fffdf0'); f(q&(k>=b+4),'#fffdf0'); f(q&(k<a-3),'#b9ab88'); G=wside(a,b,lo,hi); f(ring(G)&q,K)
    if lit:
        f(G,'#f0d190'); S.mix(G&(v<up(hi-26)),'#fff3c4',.5)
        for i in range(6): t=wside(b-7-i*7,b-i*7,lo,lo+10+i*9) if first else wside(a+i*7,a+7+i*7,lo,lo+10+i*9); f(t&G,'#a5714d'); f(t&G&~np.roll(t,1,0),'#e2b180')
        p0,p1=(130-b,up(lo+40)-b//3),(130-a,up(lo+84)-a//3); q=ln(*(p0+p1) if first else (130-b,up(lo+84)-b//3,130-a,up(lo+40)-a//3),t=2)&G; f(q,'#6f4836')
    else:
        t=(v-up(hi))/float(hi-lo); [f(G&(t>=s),c) for s,c in ((0,'#3f6d86'),(.35,'#4a7e93'),(.7,'#5b939f'))]; c=G&(k>=b-9); f(c,'#e9dfc6'); f(c&(np.mod(k,4)==0),'#c3b697'); c=G&(k<a+7); f(c,'#e9dfc6'); f(c&(np.mod(k,4)==0),'#c3b697')
    u=(b-k)+(v-up(hi))*.7; [S.mix(G&(u>s)&(u<s+w),'#f4fdfb',z) for s,w,z in ((14,7,.24),(25,3,.32),(52,10,.18))]; S.mul(G&(v<up(hi-4)),(.72,.74,.84))
    m=(a+b)//2; h=(lo+hi)//2; q=(wside(m-1,m+2,h,hi)|wside(a,b,h-2,h+2))&G; f(ring(q)&G,K); f(q,'#efe6cb'); q=wside(a-8,b+8,lo-9,lo-4); f(ring(q),K); f(q,'#e6dcbe'); f(q&(v==up(lo-4)),'#fffdf0'); S.mul(wside(a-8,b+4,lo-15,lo-10),(.78,.78,.86))
def way_out(h,inside):
    """An open sash window: the lower half is pushed up, and the cat goes through under it."""
    k,v=K_(); q=wside(-30,27,h-1,h+72); f(ring(q),K); f(q,'#efe6cb'); f(q&(v<up(h+70)),'#fffdf0'); f(q&(k>=26),'#fffdf0'); G=wside(-30,21,h,h+67); f(ring(G)&q,K); f(G,inside); S.mix(G,'#ffd98c',.42); S.mix(G&(v>up(h+24)),'#fff0b8',.25)
    g=wside(-30,21,h+36,h+67); f(g,'#efe6cb'); g2=wside(-26,17,h+41,h+63); f(ring(g2)&g,K); f(g2,'#8cc6d6'); u=(k+30)+(v-up(h+67))*.8; f(g2&(np.mod(u,30)<8),'#c9ebef'); f(g2&(np.mod(u,30)>11)&(np.mod(u,30)<14),'#b9e2ea'); q=wside(-5,-2,h+41,h+63); f(q,'#efe6cb'); f(g&(v>=up(h+37)),'#b9ab88'); f(ring(g)&G,K); S.mul(G&(v>=up(h+36))&(v<up(h+30)),(.74,.72,.78))
    q=wside(-30,30,h-6,h-1); f(ring(q),K); f(q,'#e6dcbe'); f(q&(v==up(h-1)),'#fffdf0'); S.mul(wside(-30,26,h-12,h-7),(.78,.78,.86))
def drainpipe(x):
    for y0,y1 in ((up(642)-8,up(GROUND)-9),): m=rm(x-3,y0,x+4,y1); S.mul(np.roll(m,(3,5),(0,1))&~m,(.72,.72,.80)); stamp(m,'#5d7f8f'); R(x-2,y0,x,y1,'#a5c6cf'); R(x+2,y0,x+4,y1,'#3d5a68')
    for y in range(up(642)+32,up(GROUND)-20,78): m=rm(x-6,y,x+7,y+6); stamp(m,'#7f9fab'); R(x-6,y,x+7,y+1,'#cfe2e4'); R(x-6,y+5,x+7,y+6,'#3d5a68'); [f(em(x+q+.5,y+3,1),'#33454c') for q in (-4,4)]
    m=poly((x-3,up(GROUND)-10),(x+4,up(GROUND)-10),(x-2,up(GROUND)-1),(x-10,up(GROUND)-3)); stamp(m,'#5d7f8f'); f(m&~np.roll(m,1,1),'#a5c6cf')
def flowerbox(x0,x1,y):
    foliage([(x0+20,y-5,7),(x0+30,y-9,8),(x0+42,y-8,8),(x0+52,y-4,7)],.16,51,lo=1); r=random.Random(3)
    for a,b,c in ((22,10,'#f6a8b6'),(31,17,'#ffdc86'),(39,13,'#fffdf0'),(48,12,'#f6a8b6'),(54,6,'#ffdc86')): e=em(x0+a,y-b,2.6); f(grow(e),K); f(e,c); R(x0+a-1,y-b-1,x0+a+1,y-b+1,'#e8a23f')
    F,T,E,V,dep=bx(x0,y,x1,y+20,('#b9764c','#e2a878','#8a5236','#f4c79a','#7a4630'),24); a,b=half(24); f(T&(dep>1)&(dep<7)&(X>x0+a+3-3*dep)&(X<x1+a-3-3*dep),'#5b4032'); f(F&(Y==y+b+9),'#8a5236'); wood_front(F,('#a4633f','#cf8f62'),5,12)
    for x in (x0+a+8,x1+a-12): f(poly((x,y+20+b),(x+4,y+20+b),(x-8,y+34+b-4),(x-10,y+30+b-4)),K)
def roof():
    T=up(642); dep=T+10-Y; M=(dep>0)&(dep<=87)&(X>=160-3*dep)&(X<1184-3*dep); f(ring(M),K); r=random.Random(12); n=noise(60,14,5,2)
    for j in range(0,88,6):
        row=M&(dep>j)&(dep<=j+6); u=X+3*j+3*(dep-j)*0+(7 if (j//6)%2 else 0); i=np.floor(u/15).astype(int); P_=('#48697c','#517386','#41606f','#587b8c','#4a6b7e')
        for q,c in enumerate(P_): f(row&((i*7+j//6*3+i//4)%5==q),c)
        f(row&(np.mod(u,15)<1),'#2f4654'); f(row&(dep==j+1),'#2f4654'); f(row&(dep==j+6),'#7c9fae')
    S.mix(M&(n>.18),'#8fb0bb',.14); S.mul(M&(dep>78),(.90,.92,.96)); m=M&(dep>84); f(m,'#9fb7bd'); f(ring(m)&M,K)
    m=(X>=100)&(X<164)&False
    # the furnace chimney, far back on the roof
    x0,x1,y=580,634,T-74; m=rm(x0,y,x1,T-40); f(ring(m),K); S.bricks(x0,y,x1,T-40,S.LIT,5); E=(X>=x0-24)&(X<x0)&(Y+np.floor((x0-1-X)/3.)>=y)&(Y+np.floor((x0-1-X)/3.)<T-40); f(ring(E)&(X<x0),K); f(E,'#8f4c40'); f(E&(np.mod(Y+np.floor((x0-1-X)/3.),7)==0),'#6d3730'); shelf(x0-6-3,x1+6-3,y-1,8,9,*STONE,skew=0,seed=4,step=22)
    for x in (x0-2,x0+20): m=rm(x,y-26,x+14,y-6); stamp(m,'#c4694c'); f(m&(X<x+3),'#e89672'); f(m&(X>x+10),'#8a4640'); m=rm(x-1,y-28,x+15,y-24); stamp(m,'#d77f5e'); R(x-1,y-28,x+15,y-27,'#f6b896')
    for x,s in ((330,1),(350,-1),(960,1)): S.pigeon(x,T-10,s)
# ------------------------------------------------------------------ the yard
HOLDS=(('#d9695a','#f8a58c','#9c4238'),('#f2c14e','#ffe6a0','#b98a2a'),('#8a5fa8','#c39bdc','#5f3f78'),('#3f9a6c','#86d0a2','#2a6b4a'))
def climbtower():
    """A climbing tower for children: a deck on a box of boards, holds up the front, rails round the back."""
    x0,x1,y,b=-164,-104,up(GROUND+118),up(GROUND); on_floor(x0,x1,b,30,.70); a,q=half(30); P_=('#b98350','#e6b67e','#85573a')
    # behind the deck: two posts, a rail and thin uprights between them
    for x in range(x0-a+12,x1-a-6,9): box3(x,y-31,x+2,y-q+1,'#a3683f','#cf9a62','#7a4a30')
    for x in (x0-a+1,x1-a-7): box3(x,y-40,x+6,y-q+1,*P_)
    box3(x0-a-1,y-37,x1-a+1,y-31,*P_)
    F,T,E,V,dep=bx(x0+3,y+5,x1-3,b,PINE,30); [f(E&(V==k),'#7d5a38') for k in range(y+17,b-3,12)]
    # the climbing wall: a painted board, bolted on, with a hold for every paw
    m=rm(x0+a+6,y+q+12,x1+a-6,b+q-3); stamp(m,'#7fb2cf'); R(x0+a+6,y+q+12,x1+a-6,y+q+13,'#c3e2f0'); R(x0+a+6,y+q+12,x0+a+7,b+q-3,'#c3e2f0'); R(x1+a-8,y+q+13,x1+a-6,b+q-3,'#5b8ba8'); R(x0+a+7,b+q-5,x1+a-6,b+q-3,'#5b8ba8')
    r=random.Random(5)
    for i in range(15):
        c,l,d=HOLDS[(i*3+i//3)%4]; cx=x0+a+14+(i%3)*14+(i//3%2)*5; cy=y+q+22+(i//3)*17+r.choice((-2,0,2)); w=4.2 if i%2 else 3.4; e=em(cx,cy,w,3.1); S.mul(em(cx+2,cy+3,w+.6,3.2)&m,(.70,.72,.80)); f(grow(e),K); f(e,c); f(e&(Y>cy+1),d); f(em(cx-1,cy-1.4,w*.55,1.1)&e,l)
    slab(x0,x1,y,6,30,OAKT,seed=8)
def swing():
    """A swing under a beam. The beam rests on the tower and on a pair of legs: the far one is painted first, the near one goes over the cat."""
    x0,x1,y,b=-110,-6,up(GROUND+160),up(GROUND); s0,s1,sy=-72,-42,up(GROUND+26); P_=('#b98350','#e6b67e','#85573a'); e=x1-9
    def leg(k,c):
        z=5*k; m=poly((e-3,y+4),(e+3,y+4),(e+3+3*z,b+z),(e-3+3*z,b+z)); stamp(m,c[0]); u=X-(e+3*z*np.clip((Y-y-4)/(b+z-y-4.),0,1)); f(m&(u<-1.6),c[1]); f(m&(u>1.4),c[2]); return m
    # bare earth under the swing, where feet have worn the grass away
    n=noise(6,3,17,2); m=em((s0+s1)/2,b-1,34+n*10,5.5); S.mix(m,'#b08a5a',.75); S.mix(em((s0+s1)/2,b,20+n*8,3),'#c9a472',.7); S.mul(em((s0+s1)/2,b+1,17,2.6),(.74,.72,.78))
    S.mul(poly((e-14,b-6),(e+4,b-6),(e+32,b+5),(e+12,b+5)),(.8,.8,.86)); leg(-1.2,('#8a5f3a','#a87849','#6a4431')); box3(x0-1,y+6,x0+6,up(GROUND+118)+1,*P_)
    for x in (s0+3,s1-4):
        R(x-1,y+8,x+3,sy,K); R(x,y+8,x+2,sy,'#b9c7c9'); f(rm(x,y+8,x+2,sy)&((Y%4)==0),'#64787f'); f(rm(x,y+8,x+1,sy)&((Y%4)==2),'#ffffff')
    F,T,E,V,dep=bx(x0,y,x1,y+8,('#b98350','#e6b67e','#85573a','#f6d3a0','#6f4430'),8); wood_front(F,('#9a693f','#dba870'),2,9)
    for x in (s0+3,s1-4): box3(x-1,y+7,x+4,y+12,'#8d9aa0','#dfe8e6','#5d6f76')
    bx(s0,sy,s1,sy+4,('#d98a3a','#f7c272','#9c5a24','#ffe0a8','#8a4c1e'),12); nearer(grow(leg(1.2,P_)))
def evergreens():
    r=random.Random(8); A=np.zeros((H,W),bool); G=up(GROUND)
    for i,x in enumerate(range(-202,-320,-37)):
        y0=up(640)+(i%2)*26; m=np.zeros((H,W),bool); q=Y-y0; a=np.minimum(23,2+q*.2)+np.mod(q-7,13)*.42-2; n=noise(5,4,40+i,2); m=(np.abs(X-x)<=a+n*5)&(q>=0)&(Y<G+7); f(ring(m),'#12302f'); f(m,'#255a4d'); u=(X-x)/np.maximum(a,1); t=np.mod(q-np.abs(u)**1.6*7+n*5+(X-x)%7*.35,13)
        f(m&(u<-.1+n),'#3a7350'); f(m&(u<-.4+n)&(t>4),'#4f8a55'); f(m&(u>.45+n*.6),'#1b4540'); f(m&(t<2)&(n>-.25),'#17393a'); f(m&(t>=10)&(u<.5)&(n>.02),'#6fa35c'); f(m&(t>=11)&(u<.1)&(n>.12),'#9fc873'); A|=grow(m)
        if False: pass
    return A
# ------------------------------------------------------------------ furniture, room by room. fl is the floor line
def storage(fl):
    # from right to left: a thing stands in front of the left side of its right-hand neighbour
    x0,x1,y=478,522,fl-42; on_floor(x0,x1,fl); F,T,E,V,d=bx(x0,y,x1,fl,('#d0a06a','#ecc592','#a3764a','#f8dcae','#8f6540')); f(F&(np.mod(X+Y*0,9)==0)&(np.mod(Y,3)==0),'#c08f5a'); m=(x0+x1)//2; q=(np.abs(X-m-3*(-(y-Y)) )<5)&T; f(q,'#f6ead0'); R(m+11,y+6,m+20,y+17,'#efdcae'); R(m+11,y+16,m+20,y+17,'#c9b07a'); [R(x0+21,y+22+k,x0+21+w,y+24+k,'#8f6540') for k,w in ((0,16),(4,11))]; f(poly((x1+5,fl-7),(x1+9,fl-13),(x1+9,fl-7)),'#8f6540'); solid(x0,x1,y,fl)
    x0,x1,y=352,450,fl-72; on_floor(x0,x1,fl)
    legs(x0,x1,y,fl,apron=7); slab(x0,x1,y,7,30,OAKT,seed=6); grain(x0+18,y+2,x1+8,y+5,9,('#c4926a','#f6d3a0'),4)
    # a vice, screwed to the front of the top
    m=rm(x0+34,y+12,x0+52,y+20); stamp(m,'#4f7f9a'); R(x0+34,y+12,x0+52,y+13,'#9cc6da'); m=rm(x0+41,y+20,x0+45,y+29); stamp(m,'#8d9aa0'); R(x0+35,y+27,x0+52,y+29,K); R(x0+36,y+27,x0+51,y+28,'#dfe8e6')
def furnace_room(fl):
    x0,x1,y=960,1012,fl-115; solid(x0,x1,y,fl); on_floor(x0,x1,fl)
    for x,c in ((x0-4,('#c98a5a','#f0c096','#8f5a38')),(x0+12,('#b9c7c9','#f4f8f6','#7d9096'))): box3(x,up(190)+10,x+5,y-3,*c); box3(x-2,y-22,x+7,y-16,*c)
    F,T,E,V,d=bx(x0,y,x1,fl-3,WHITE); f(rm(x0+16,fl+1,x1+14,fl+5),'#33454c'); fr(x0+9,fl-44,x1-12,fl-16,('#b9c7c9','#eef4f1','#7d9096')); m=rm(x0+30,fl-34,x0+42,fl-22); stamp(m,'#33454c'); f(em(x0+36,fl-26,3.4,4.4),'#4f9ae0'); f(em(x0+36,fl-25,1.6,2.6),'#d9f0ff'); e=em(x0+42,y+28,6); f(grow(e),K); f(e,'#fdfaf0'); f(ln(x0+42,y+28,x0+45,y+25),'#d9695a'); [R(x0+15,q,x1+14,q+1,'#c2cac6') for q in (y+48,)]; R(x0+15,y+49,x1+14,y+50,'#ffffff')
    x0,x1,y=872,930,fl-76; on_floor(x0,x1,fl,30,.74); ST=dict(m='#a9b9bd',l='#eef4f1',d='#7d9096',dk=('#6f838a','#94a5aa','#4d6069')); legs(x0,x1,y,fl,ST,apron=2); F,T,E,V,d=bx(x0,y,x1,y+26,STEEL); q=(d>2)&(d<8)&(X>x0+21-3*d)&(X<x1+9-3*d); f(ring(q)&T,'#64787f'); f(q,'#4d6069'); f(q&(d<4),'#7fb0ba'); R(x0+16,y+22,x1+14,y+24,'#c4cfcc')
    for a in (rm(x1-24,y-30,x1-20,y-4),rm(x1-38,y-30,x1-20,y-26),rm(x1-38,y-30,x1-34,y-20)): f(grow(a),K)
    R(x1-24,y-30,x1-20,y-4,'#b9c7c9'); R(x1-24,y-30,x1-23,y-4,'#ffffff'); R(x1-38,y-30,x1-20,y-26,'#dfe8e6'); R(x1-38,y-30,x1-20,y-29,'#ffffff'); R(x1-38,y-26,x1-34,y-20,'#b9c7c9')
    x0,x1,y=800,842,fl-34; solid(x0,x1,y,fl,28); on_floor(x0,x1,fl,28); F,T,E,V,d=bx(x0,y,x1,fl,('#b98350','#e6b67e','#85573a','#f6d3a0','#6f4430'),28); a,b=half(28)
    for q in (y+11,y+22): R(x0+a,q+b,x1+a,q+b+1,'#5c3a28'); R(x0+a,q+b+1,x1+a,q+b+2,'#dba870'); f(E&(V==q+b),'#5c3a28')
    for x in (x0+a,x1+a-6): R(x,y+b+1,x+6,fl+b-1,'#cf9a62'); R(x+5,y+b+1,x+6,fl+b-1,'#85573a'); [f(em(x+3,q+b,1),'#5c3a28') for q in (y+6,y+17,y+28)]
    [f(T&(np.abs(X-x+3*(d-1))<=1),'#a3683f') for x in (x0+a+14,x0+a+28)]
def furnace(fl):
    """The furnace that heats the house, with its ducts: scenery against the back wall."""
    b=4*1; box3(636,up(182)+6,948,up(160)+6,'#a9b9bd','#dfe8e6','#7d9096'); [R(x,up(182)+7,x+2,up(160)+5,'#7d9096') or R(x+2,up(182)+7,x+3,up(160)+5,'#dfe8e6') for x in range(676,940,44)]; box3(690,up(160)+5,722,up(112),'#a9b9bd','#dfe8e6','#7d9096'); [R(690,y,722,y+2,'#7d9096') for y in (up(146),up(126))]
    F,T,E,V,d=bx(656,up(115),738,fl-8,('#6d8791','#a5bcc2','#4c626c','#c6d8db','#40545d'),20); fr(668,up(100),728,up(74),('#5b727c','#87a0a8','#40545d'),20); [R(680,q,732,q+1,'#33454c') for q in range(up(94),up(78),5)]; fr(672,up(64),724,up(20),('#4a5f69','#7b949c','#33454c'),20); m=rm(690,up(52),726,up(32)); stamp(m,'#e8842f'); f(em(701,up(33),6,13)&m,'#ffb04d'); f(em(714,up(33),6,16)&m,'#ffb04d'); f(em(701,up(33),3,7)&m,'#ffe9a8'); f(em(714,up(33),3,9)&m,'#ffe9a8'); [R(x,up(52),x+2,up(32),'#33454c') for x in (698,707,716)]
def bathroom(fl):
    x0,x1,y0,y1=888,984,up(262),up(228); a,b=half(30); on_floor(x0,x1,fl,30,.74)
    for x in (x0-6,x1-22): e=em(x,fl-5,4,7); f(grow(e),K); f(e,'#a8762a')
    # a roll-top tub: a round lip, sides that taper, and feet like paws
    F=poly((x0+a,y0+b+5),(x1+a,y0+b+5),(x1+a-5,y1+b),(x0+a+5,y1+b)); u=x0+a-1-X; V=Y+np.floor(u/3.); E=(u>=0)&(u<30)&(V>=y0+b+5)&(V<y1+b); f(ring(F|E),K); nearer(F|rm(x0+a,y0+b,x1+a+1,y0+b+6)); f(E,'#a9bfc0'); f(E&(V>y1+b-6),'#8ba4a7'); f(F,'#f1f3ec'); f(F&(Y>y1+b-9),'#d5ded9'); f(F&(Y>y1+b-4),'#b3c2c0'); f(F&(X>x1+a-12),'#cfd9d5'); f(F&(Y<y0+b+9),'#c9d4d0'); f(F&(X>x0+a+6)&(X<x0+a+9)&(Y>y0+b+11)&(Y<y1+b-10),'#ffffff')
    slab(x0,x1,y0,6,30,('#ffffff','#ffffff','#e6ebe5','#a3b3b1')); d=y0+b-Y; q=(d>2)&(d<9)&(X>x0+a+8-3*d)&(X<x1+a-6-3*d); f(ring(q)&(d>1)&(d<10),'#8ba4a7'); f(q,'#9fd2dc'); f(q&(d<5),'#c9ebef'); [f(em(x,y0-q_,3.2)&q,'#ffffff') for x,q_ in ((930,1),(935,0),(941,1))]
    for x in (x0+20,x1+9): e=em(x,fl,5,6); f(grow(e),K); nearer(grow(e)); f(e,'#e0b354'); f(em(x-1.5,fl-2,2,2.4),'#fff0bd')
    for m in (rm(x1-7,y0-26,x1-3,y0-3),rm(x1-19,y0-26,x1-3,y0-22),rm(x1-19,y0-26,x1-16,y0-18)): f(grow(m),K)
    R(x1-7,y0-26,x1-3,y0-3,'#e0b354'); R(x1-7,y0-26,x1-6,y0-3,'#fff0bd'); R(x1-19,y0-26,x1-3,y0-22,'#f8dc92'); R(x1-19,y0-22,x1-16,y0-18,'#ad8233')
def toilet(fl,cx=804):
    """Its back is to the back wall, so it faces us. t is how far something stands from that wall, h how high it is."""
    at=lambda x,t_,h:(x-30+t_,fl-10+t_/3.-h); L,M,D,DD='#ffffff','#f1f3ec','#cfd9d5','#a9b8b8'
    S.mul(poly(at(cx-14,2,0),at(cx+19,2,0),at(cx+16,37,0),at(cx-6,37,0)),(.74,.76,.84))
    def block(x0,x1,t0,t1,h0,h1):
        """A box: its front, its top and its left side."""
        F=poly(at(x0,t1,h0),at(x1,t1,h0),at(x1,t1,h1),at(x0,t1,h1)); T=poly(at(x0,t1,h1),at(x1,t1,h1),at(x1,t0,h1),at(x0,t0,h1)); E=poly(at(x0,t1,h0),at(x0,t1,h1),at(x0,t0,h1),at(x0,t0,h0)); f(grow(F|T|E),K); f(E,DD); f(T,L); f(F,M); return F
    def oval(tc,rx,rt,h): q=((Y+.5)-(fl-10+tc/3.-h))*3/rt; u=((X+.5)-(cx-30+tc)-q*rt)/rx; return u*u+q*q<=1,u
    F=block(cx-13,cx+13,1,10,30,58); f(F&(X>=int(at(cx+9,10,0)[0])),D); f(F&(Y<at(0,10,56)[1]),D); block(cx-15,cx+15,0,12,58,62)
    x,y=[int(q) for q in at(cx-9,10,53)]; f(rm(x-1,y-1,x+7,y+3),K); f(rm(x,y,x+6,y+2),'#e0b354'); f(rm(x,y,x+6,y+1),'#fff0bd')
    # the bowl on its foot, then the seat and the closed lid. Every slice is an oval that lies flat; the shading runs from side to side
    def stack(size,hs):
        m=np.zeros((H,W),bool)
        for h in hs: rx,rt,tc=size(h); m|=oval(tc,rx,rt,h)[0]
        return m
    def shade(m,bands):
        for y in np.where(m.any(1))[0]:
            xs=np.where(m[y])[0]; u=(np.arange(W)-xs[0])/max(1,xs[-1]-xs[0])
            for a_,b_,c in bands: im[y,m[y]&(u>=a_)&(u<b_)]=hx(c)
    foot=stack(lambda h:(9.5-h*.13,14-h*.1,19),range(0,13)); bowl=stack(lambda h:(8+10*((h-11)/18.)**.7*.62,12.6+(h-11)*.07,19+(h-11)*.13),range(11,29)); m=foot|bowl
    f(grow(m),K); B=((0,.2,DD),(.2,.42,D),(.42,.8,M),(.8,1.1,D)); shade(m,B); shade(bowl,((0,.14,DD),(.14,.3,D),(.3,.84,M),(.84,1.1,D)))
    seat=lambda r:(lambda h:(13.6+r,13.6+r,21.4)); m=stack(seat(0),(30,31)); f(grow(m),K); f(m,D); m=stack(seat(0),(33,34)); f(ring(m),'#5f7378'); f(grow(m)&~grow(stack(seat(0),(30,31)))&ring(m),K); f(m,D); top,_=oval(21.4,13.6,13.6,35); f(ring(top)&~m,K); f(top,L); q,_=oval(20.8,9.8,9.6,35); f(ring(q)&(Y>at(0,21,35)[1]),'#dfe6e2')
def vanity(fl):
    x0,x1,y=684,740,fl-75; on_floor(x0,x1,fl); solid(x0,x1,y,fl); bx(x0+2,y+5,x1-2,fl,TEAL); m=(x0+x1)//2; [panel(p,y+12,q,fl-6,(TEAL[0],TEAL[1],TEAL[4])) for p,q in ((x0+5,m-1),(m+1,x1-5))]; [knob(m+15+k,y+42) for k in (-6,6)]; slab(x0,x1,y,6,30,('#fbfbf4','#ffffff','#dfe5dc','#8ba4a7')); e=em(m-4,y+.5,15,2.6); f(ring(e),'#8ba4a7'); f(e,'#b7dadb'); f(em(m-4,y+1.4,11,1.4),'#dff1f2')
def study(fl):
    # a red vase shelf, the desk, its chair, a footstool and the bookcase. Right to left
    x0,x1,y=506,564,fl-110; solid(x0,x1,y,fl); on_floor(x0,x1,fl); F,T,E,V,d=bx(x0+2,y+5,x1-2,fl,OAK); wood_front(F,('#8a5c42','#c08a60'),9,14); a,b=half(30)
    for i,q in enumerate((36,68,101)): m=rm(x0+a+7,y+b+q-25,x1+a-7,y+b+q+1); f(ring(m),K); f(m,'#4a302a'); f(m&(Y<y+b+q-21),'#33211e'); bk(x0+a+8,y+b+q+1,rowof(x1-x0-16,21,30+i)); R(x0+a+6,y+b+q+1,x1+a-6,y+b+q+3,OAK[3])
    slab(x0,x1,y,6,30,OAKT,seed=5)
    x0,x1,y=412,488,fl-75; on_floor(x0,x1,fl,30,.72); legs(x0,x1,y,fl,apron=9); fr(x0+24,y+7,x1-26,y+14,(WD['m'],WD['l'],WD['d'])); knob((x0+x1)//2+14,y+15,1.8); slab(x0,x1,y,6,30,OAKT,seed=8)
    # the laptop. Its screen stands along the back, where drawTyped() in game.js puts the letters
    p=416; F,T,E,V,d=bx(p+4,y-2,p+38,y,('#59717a','#a9b9bd','#40545d','#dfe8e6','#33454c'),24); f(T&(d>2)&(d<8)&((X+3*d)%4<2)&(d%2==0),'#59717a'); m=rm(p-4,y-31,p+30,y-7); stamp(m,'#40545d'); R(p-4,y-31,p+30,y-30,'#94a5aa'); m=rm(p-1,y-28,p+28,y-10); f(m,'#cfe5e8'); f(m&(Y<y-26),'#8fb9c4')
    x0,x1,y=368,396,fl-40; on_floor(x0,x1,fl,24); C=dict(m='#4f7f9a',l='#9cc6da',d='#2f587a',dk=('#33546b','#4f7f9a','#223c50')); 
    for x in (x0-9,x1-16): box3(x,y-42,x+5,y,'#3f6a84','#7fb0c6','#2a4c62')
    for q in (40,27,14): box3(x0-7,y-q,x1-13,y-q+7,'#4f7f9a','#9cc6da','#2f587a')
    legs(x0,x1,y,fl,C,24,3); slab(x0,x1,y,5,24,('#9cc6da','#cfe5f0','#5d92b0','#2a4c62'))
    x0,x1,y=206,240,fl-40; solid(x0,x1,y,fl-2); on_floor(x0,x1,fl)
    for x in (x0-10,x1-20): box3(x,fl-12,x+5,fl-5,WD['d'],'#8a5c42','#4a302a')
    for x in (x0+16,x1+8): box3(x,fl-6,x+6,fl+5,WD['m'],WD['l'],WD['d'])
    a,b=half(30); F,T,E,V,d=bx(x0,y+3,x1,fl-7,('#c06a62','#e79a8c','#8f4a48','#f7c3b4','#7c3d3e')); [f(F&(X==x),'#a35550') for x in range(x0+a+8,x1+a,9)]; f(F&(Y>=fl-7+b-5),'#e8b95c'); f(F&(Y>=fl-7+b-5)&(X%4==0),'#a8762a'); slab(x0,x1,y,7,30,('#ec9f90','#ffd0c2','#c97468','#8f4a48')); [f(em(x,y+c,1.4),'#8f4a48') for x,c in ((x0+8,-1),(x0+21,1),(x0+34,-1))]
def study_shelf(fl):
    x0,x1,y=352,404,fl-122; [f(poly((x,y+8),(x+6,y+8),(x,y+20)),K) or f(poly((x+1,y+8),(x+5,y+8),(x+1,y+17)),'#6f4836') for x in (x0+14,x1)]; slab(x0,x1,y,5,24,OAKT,seed=4)
    bk(x0+2,y-1,((5,22,'red'),(4,18,'gold'),(5,20,'blue')))
def kids(fl):
    c=WD; x0,x1,y=524,698,fl-125; a,b=half(30); low=y+83; on_floor(x0,x1,fl); PN=dict(m='#cf9f66',l='#f0cc94',d='#a3764a',dk=('#a3764a','#c69560','#7a5534'))
    for x in (x0-13,x1-24): box3(x,y-34,x+6,fl-6,*PN['dk'])
    for q in (31,17): box3(x0-12,y-q,x1-19,y-q+7,'#b98754','#dcb27c','#8a5f3a')
    def bed(y,pillow):
        F,T,E,V,d=bx(x0,y,x1,y+18,('#6f9fcb','#8fb8de','#4d79a5','#c3dcf0','#406892')); f(F&(Y>=y+b+11),PN['m']); f(F&(Y==y+b+11),K); f(F&(Y==y+b+12),PN['l']); f(F&(Y>=y+b+16),PN['d']); f(E&(V>=y+b+11),'#8a5f3a')
        for i,x in enumerate(range(x0+a+44,x1+a-6,19)): R(x,y+b+(4 if i%2 else 7),x+3,y+b+(7 if i%2 else 10)-1,'#f2dfa0')
        q=T&(X<x0+a+40-3*d)&(d>1)&(d<9); f(ring(q)&T,K); f(q,'#fbf6e4'); f(q&(d>6),'#dcd8c6'); q=T&(X>=x0+a+40-3*d)&(X<x0+a+50-3*d); f(q,'#d0e4f4'); f(rm(x0+a+40,y+b,x0+a+50,y+b+11),'#d0e4f4'); R(x0+a+50,y+b,x0+a+51,y+b+11,'#4d79a5')
    bed(low,1); S.mul((X>=x0-a)&(X<x1+a)&(Y>=low-14)&(Y<low-6)&False,(.8,.8,.86)); bed(y,1)
    for x in (x0+15,x1+8): box3(x,y+6,x+7,fl+5,PN['m'],PN['l'],PN['d']); nearer(rm(x-1,y+5,x+8,fl+6))
    [nearer(rm(x0+a,q+b,x1+a+1,q+b+19)) for q in (y,low)]
    for x in (x0+34,x0+56): box3(x,y+7,x+5,fl+6,PN['m'],PN['l'],PN['d']); nearer(rm(x-1,y+6,x+6,fl+7))
    for q in range(y+24,fl,17): box3(x0+37,q,x0+58,q+5,PN['m'],PN['l'],PN['d']); nearer(rm(x0+37,q-1,x0+58,q+6))
    x0,x1,y=478,512,fl-84; solid(x0,x1,y,fl,28); a,b=half(28); on_floor(x0,x1,fl,28); bx(x0+1,y+5,x1-1,fl,TEAL,28)
    for q in (44,80): m=rm(x0+a+6,y+b+q-32,x1+a-6,y+b+q); f(ring(m),K); f(m,'#184450'); f(m&(Y<y+b+q-28),'#103440'); R(x0+a+6,y+b+q,x1+a-6,y+b+q+1,TEAL[3])
    bk(x0+a+7,y+b+44,rowof(23,24,8)); m=rm(x0+a+8,y+b+66,x0+a+18,y+b+80); f(ring(m)&(Y<y+b+80),K); f(m,'#e8b23f'); R(x0+a+8,y+b+66,x0+a+18,y+b+67,'#ffe08a'); e=em(x0+a+24,y+b+75,5); f(grow(e),K); f(e,'#d98aa0'); slab(x0,x1,y,6,28,two(TEAL))
    x0,x1,y=436,472,fl-42; solid(x0,x1,y,fl,28); on_floor(x0,x1,fl,28); F,T,E,V,d=bx(x0,y,x1,fl,RED,28); R(x0+a,y+b+12,x1+a,y+b+13,K); R(x0+a,y+b+13,x1+a,y+b+14,RED[1]); f(E&(V==y+b+12),K); [R(x,y+b+1,x+4,fl+b-1,'#e0b354') or R(x+3,y+b+1,x+4,fl+b-1,'#94692a') for x in (x0+a+4,x1+a-8)]; fr(x0+14,y+8,x0+23,y+18,('#e0b354','#fff0bd','#94692a'),28); f(em(x0+a+18.5,y+b+14,1.6),K)
    x0,x1,y=190,246,fl-72; solid(x0,x1,y,fl); on_floor(x0,x1,fl); bx(x0+1,y+5,x1-1,fl,GOLD); a,b=half(30); [panel(x0+4,y+9+q,x1-4,y+29+q,(GOLD[0],GOLD[1],GOLD[4])) or knob((x0+x1)//2+a-9,y+19+q+b) or knob((x0+x1)//2+a+9,y+19+q+b) for q in (0,21,42)]; slab(x0,x1,y,6,30,two(GOLD),seed=3)
def tunnel(fl):
    """A cloth play tunnel on wire hoops, green and purple."""
    x0,x1=328,384; cy=fl-16; own=np.zeros((H,W),bool); on_floor(x0,x1,fl,30,.72)
    for i,x in enumerate(range(x1-4,x0+2,-8)):
        c=('#54b0a0','#94dccb','#2f7f76') if i%2 else ('#8a6fb0','#bda6dc','#5f4685'); e=em(x+2,cy,10,18); f(grow(e),K); f(e,c[0]); f(e&(Y<cy-9),c[1]); f(e&(Y>cy+8),c[2]); own[grow(e)]=False; own[grow(e)]=i%2==0
    e=em(x0-1,cy,8.4,17); f(grow(e),K); f(e,'#e8b95c'); f(e&(Y>cy+4),'#a8762a'); e=em(x0-1,cy,6.6,14.6); f(e,'#17333c'); f(e&(X>x0),'#274a53'); own[grow(em(x0-1,cy,8.4,17))]=False; nearer(own)      # the cat shows between the purple hoops as it crawls through
def sewing(fl):
    x0,x1,y=1046,1118,fl-130; solid(x0,x1,y,fl); on_floor(x0,x1,fl); a,b=half(30); bx(x0+2,y+5,x1-2,fl,PLUM); m=(x0+x1)//2
    for p,q in ((x0+5,m-1),(m+1,x1-5)): panel(p,y+11,q,fl-8,(PLUM[0],PLUM[1],PLUM[4]))
    [knob(x+a,y+68+b) for x in (m-6,m+6)]; R(x0+a+2,fl+b-6,x1+a-2,fl+b,PLUM[4]); slab(x0,x1,y,7,30,PLUMT,seed=2)
    x0,x1,y=950,1026,fl-75; on_floor(x0,x1,fl,30,.72); legs(x0,x1,y,fl,apron=9); fr(x0+20,y+7,x1-22,y+14,(WD['m'],WD['l'],WD['d'])); knob((x0+x1)//2+14,y+15,1.8); slab(x0,x1,y,6,30,OAKT,seed=9)
    # a tape measure that hangs over the front edge
    m=rm(x0+24,y+5,x0+28,y+30); stamp(m,'#ffdc5e'); [R(x0+24,q,x0+26,q+1,K) for q in range(y+8,y+30,3)]
    x0,x1,q=985,1018,fl-94; solid(x0,x1,q,y,14); F,T,E,V,d=bx(x0,q,x1,y-1,RED,14); a,b=half(14); R(x0+a,q+b+6,x1+a,q+b+7,K); fr((x0+x1)//2-4,q+4,(x0+x1)//2+4,q+10,('#e0b354','#fff0bd','#94692a'),14); f(T&(d>1)&((X+3*d)%6<2),'#ffb9a4')
    x0,x1,y=906,934,fl-38; on_floor(x0,x1,fl,24); C=dict(m='#2f8f8f',l='#6cc9bd',d='#1a5059',dk=('#1f6468','#2f8f8f','#123f47')); legs(x0,x1,y,fl,C,24,3); slab(x0,x1,y,6,24,('#f0a694','#ffd0c2','#d27f70','#8f4a48'))
# ---- scenery on the walls, which is softened
def sc_storage(fl):
    door(266,fl-10,WALD,stairs(False))
    # tools on pegs, and paint tins on the floor of the corner
    for x,h,fn in ((392,150,0),(412,150,1),(434,150,2),(462,150,3)):
        y=fl-h; f(em(x,y-3,1.6),K)
        if fn==0: R(x-1,y,x+2,y+30,K); R(x,y,x+1,y+29,'#c08a60'); stamp(rm(x-7,y,x+8,y+7),'#8d9aa0')
        if fn==1: stamp(rm(x-1,y,x+2,y+15),'#d9695a'); stamp(rm(x,y+16,x+1,y+30),'#b9c7c9')
        if fn==2: m=poly((x-4,y+10),(x+18,y+16),(x+18,y+20),(x-4,y+24)); stamp(m,'#b9c7c9'); stamp(rm(x-8,y+2,x-2,y+24)&~rm(x-6,y+8,x-4,y+18),'#c08a60')
        if fn==3: e=em(x+3,y+8,9)&~em(x+3,y+8,5); f(grow(e),K); f(e,'#e8b23f')
def sc_furnace(fl): furnace(fl)
def sc_study(fl):
    door(266,fl-10,WALD,stairs(False)); x,y=440,fl-154
    def sea():
        R(x,y,x+52,y+36,'#f3d9a4'); R(x,y+12,x+52,y+36,'#f0b996'); f(em(x+36,y+15,6),'#fff3d3'); f((Y>y+18)&rm(x,y,x+52,y+36),'#5f98a8'); [R(x+a,y+b,x+a+w,y+b+1,'#a9d6de') for a,b,w in ((4,22,12),(28,21,16),(18,27,14),(38,30,10))]; f(poly((x+12,y+24),(x+24,y+24),(x+21,y+28),(x+14,y+28)),'#8a3f3a'); f(poly((x+18,y+8),(x+18,y+23),(x+27,y+23)),'#fffdf0'); f(poly((x+16,y+11),(x+16,y+23),(x+11,y+23)),'#f0dfc0')
    picture(x,y,52,36,sea)
def sc_bath(fl):
    door(816,fl-10,('#e3e6dd','#ffffff','#aeb8b4')); x,y=715,fl-146; m=em(x+21,y+26,20,28); f(grow(m,4),K); f(grow(m,3),'#e0b354'); f(grow(m,3)&~np.roll(grow(m,3),(1,1),(0,1)),'#fff0bd'); f(m,'#b9dce2'); [S.mix(m&(((X-x)+(Y-y)*.7)>s)&(((X-x)+(Y-y)*.7)<s+w),'#ffffff',.5) for s,w in ((18,7),(29,3))]
    # towels on a rail
    x,y=948,fl-150; box3(x-6,y,x+46,y+3,'#e0b354','#fff0bd','#94692a')
    for q,w,h,c in ((x,22,42,('#ec9f90','#ffd0c2','#b96a60')),(x+25,16,32,('#fbf6e4','#ffffff','#cfc9b4'))): m=rm(q,y+1,q+w,y+h); stamp(m,c[0]); R(q,y+1,q+2,y+h,c[1]); R(q+w-3,y+1,q+w,y+h,c[2]); R(q,y+h-8,q+w,y+h-5,c[2])
def sc_kids(fl):
    door(266,fl-10,WALD,stairs(True)); x,y=372,fl-144
    def rocket(): R(x,y,x+48,y+36,'#2f4a7a'); [R(x+a,y+b,x+a+1,y+b+1,'#fff3c4') for a,b in ((5,6),(12,20),(38,8),(43,25),(8,30),(30,31),(34,16))]; f(em(x+40,y+28,7),'#e8b23f'); m=poly((x+22,y+5),(x+27,y+13),(x+27,y+25),(x+17,y+25),(x+17,y+13)); stamp(m,'#fffdf0'); f(m&(Y<y+12),'#d9695a'); f(em(x+22.5,y+17,2.4),'#4f82a8'); f(poly((x+13,y+28),(x+17,y+19),(x+17,y+27)),'#d9695a'); f(poly((x+31,y+28),(x+27,y+19),(x+27,y+27)),'#d9695a'); f(poly((x+19,y+26),(x+25,y+26),(x+22,y+34)),'#ffb04d')
    picture(x,y,48,36,rocket)
def sc_sew(fl):
    door(836,fl-10,('#d9c4a0','#fbeccb','#a8906a')); x,y=982,fl-152
    def quilt():
        for i in range(4):
            for j in range(3): c=('#d98f83','#7fa58a','#e8c46a','#7f9fc4')[(i+2*j)%4]; R(x+i*11,y+j*11,x+i*11+11,y+j*11+11,c); f(poly((x+i*11,y+j*11),(x+i*11+11,y+j*11),(x+i*11,y+j*11+11)),hx(c)*.5+hx('#fffdf0')*.5)
    picture(x,y,44,33,quilt)
    # thread on a rack of pegs
    x,y=918,fl-146; 
    for j in range(2):
        for i in range(4): c=('#d9695a','#4f82a8','#e8b23f','#54bdb0','#8a6a9a','#6f8f5a','#f6a8b6','#efe2c4')[i+4*j]; q=x+i*11; p=y+4+j*15; stamp(rm(q,p,q+7,p+9),c); R(q-1,p-1,q+8,p+1,'#c08a60'); R(q-1,p+8,q+8,p+10,'#c08a60')
# ------------------------------------------------------------------ all of it
def room(x0,x1,h0,h1,shell,floor,scenery,tone,ftone,mats=None):
    """A room, from its back wall to the cut edge of its floor. Scenery is painted in and softened; furniture comes later, crisp."""
    fl,t=up(h0),up(h1)+10; U,V,A=side_of(x1,t-20,fl); back=rm(x0-6,t,x1-30,fl-10); fm=(Y>=fl-10)&(Y<fl+10)&(X>=x0-6)&(U>=0)&~A; allm=back|fm|(A&(Y>=t))
    def go():
        shell(x0-60,x1+40,t,fl); floor(fm); foot(x0-60,x1-30,fl); turned(x1,t-20,fl); keep=im.copy(); scenery(fl); im[A]=keep[A]; S.mix(poly((184,fl-(120 if x1==575 else 125)),(184,fl-(68 if x1==575 else 62)),(300,fl+10),(420,fl+10))&(x1 in (575,700)),'#ffe6a0',.15)          # what hangs on the back wall stays off the side wall
        if mats: mats(fm)
        S.mul(fm&(U<66)&(V<fl+13),(.72,.70,.76))
    layer(go,allm); Q.push(allm&~fm,tone,P[2]+.04,P[3],.86); Q.push(fm,ftone,.80,.94,.9,0); return allm
SH={}
def crisp(fn,m,sx=5,sy=2,a=.42): place(fn,sx,sy,a,m)
def cat_door(fl):
    """The door between the two basement rooms, in the side wall, shut, with a flap at the bottom."""
    q=on_side(560,-28,28,fl-156,fl+1); f(ring(q)&(X<590),K); f(q,'#efe2c4'); f(q&~np.roll(q,1,0),'#fffdf0'); D=on_side(560,-23,23,fl-151,fl+1); f(ring(D)&q,K); f(D,'#a06a48'); U=589-X
    for y0,y1 in ((fl-138,fl-84),(fl-72,fl-30)): p=on_side(560,-16,16,y0,y1); f(p,'#8f5c3e'); f(p&~np.roll(p,1,0),'#5e3e2e'); f(p&~np.roll(p,-1,0),'#c98f64')
    for x in (-23,): f(on_side(560,-23,-22,fl-151,fl),'#c98f64')
    p=on_side(560,-17,17,fl-22,fl+1); f(ring(p)&D,K); f(p,'#c9d4cf'); f(p&~np.roll(p,1,0),'#ffffff'); p=on_side(560,-14,14,fl-16,fl+1); f(ring(p)&D,'#5f7378'); f(p,'#17333c'); f(p&~np.roll(p,4,0),'#8fb9c4'); f(on_side(560,-20,-16,fl-80,fl-75),'#ffd27a')
def gap_low(x,fl): register(x,fl)      # at the foot of a wall, where the pipes come through
def screen():
    x,y0,y1=888,up(404)+10,up(262); m=poly((x-15,y0-5),(x+15,y0+5),(x+15,y1+5),(x-15,y1-5)); S.mix(m,'#e9fbfb',.40); u=(X-x)+(Y-y0)*.35; S.mix(m&(np.mod(u,46)>8)&(np.mod(u,46)<14),'#ffffff',.45); S.mix(m&(np.mod(u,46)>18)&(np.mod(u,46)<20),'#ffffff',.45); f(ln(x-15,y0-5,x-15,y1-5,t=2),'#c9d4cf'); f(ln(x+15,y0+5,x+15,y1+5,t=2),'#f4f8f6'); f(ln(x+17,y0+5,x+17,y1+5),'#64787f')
CUTS=[]
def cutm(x0,y0,x1,y1): m=rm(x0,y0,x1,y1); CUTS.append(m); return m
def cut_floor(x0,x1,y0,y1,top,seed):
    """A floor sawn through: the boards, the ends of the beams, and plaster underneath."""
    m=cutm(x0,y0,x1,y1); f(m,'#6a4a3a'); 
    for x in range(int(x0)-10,int(x1),46): b=rm(x,y0+4,x+17,y1-5)&m; f(b,'#b98a5e'); f(b&(X==x),'#d9b080'); f(b&(X>=x+15),'#8d6240'); f(b&((X+2*Y)%11==0),'#a3764c'); f(ring(b)&m,K)
    f(m&(Y<y0+4),top[0]); f(m&(Y==y0),top[1]); f(m&(Y==y0+4),K); f(m&(Y>=y1-5),'#f1e4c6'); f(m&(Y==y1-6),K); f(m&(Y==y1-1),'#b9a983')
def cut_wall(x0,x1,y0,y1,kind='plaster'):
    m=cutm(x0,y0,x1,y1)
    if kind=='stone':
        f(m,'#aeb8b4'); r=random.Random(int(x0)); 
        for j,y in enumerate(range(int(y0),int(y1),18)): R(x0,y,x1,min(y+18,y1),hx('#b4beb9')*r.uniform(.95,1.05)); R(x0,y,x1,y+1,'#d6ddd6'); R(x0,min(y+17,y1-1),x1,min(y+18,y1),'#7f8d8d')
    else:
        f(m,'#b98a5e'); f(m&(Y%9==0),'#8d6240'); f(m&((X+2*Y)%11==0),'#d2a676')
        if x1-x0>40: # a deep wall: studs with the space between them packed
            f(m,'#5d4235'); n=noise(14,9,int(x0),2); f(m&(n>.16),'#674a3b'); f(m&(Y%24==0),'#4b352b')
            for x in range(int(x0)+4,int(x1)-10,int((x1-x0-18)/2.) or 20): b=rm(x,y0,x+10,y1); f(b,'#b98a5e'); f(b&(X==x),'#d9b080'); f(b&(X==x+9),'#8d6240'); f(b&((X+2*Y)%13==0),'#a3764c'); f((ring(b)&m)&((X==x-1)|(X==x+10)),'#6f5138')
        R(x0,y0,x0+4,y1,'#f1e4c6'); R(x0,y0,x0+1,y1,'#fffaf0'); R(x0+4,y0,x0+5,y1,'#a08c70'); R(x1-4,y0,x1,y1,'#f1e4c6'); R(x1-1,y0,x1,y1,'#c9b896'); R(x1-5,y0,x1-4,y1,'#a08c70')
def main():
    outside(); soil(W); I=lambda n:not ONLY or n in ONLY; rooms=[]
    B1,B2='#93a09f','#a07a62'
    def mats_study(M): oval(322,up(ONE),82,((1,'#ead9b4'),(.94,'#7a3f42'),(.78,'#f0dfba'),(.72,'#a8605a'),(.42,'#f0dfba'),(.36,'#c98a35')),M)
    def mats_kids(M): oval(322,up(TWO),64,((1,'#fffdf0'),(.93,'#5f86c0'),(.66,'#f2dfa0'),(.58,'#5f86c0')),M)
    def mats_bath(M): oval(846,up(ONE),34,((1,'#cfe5e8'),(.9,'#3f8f97'),(.62,'#7cc4b8')),M)
    rooms.append(room(800,1130,TWO,618,paper_sew,lambda M:boards(M,up(TWO),7),sc_sew,'#b39a7d','#a07a62'))
    crisp(lambda:hood(800,up(553)),rooms[-1]); crisp(lambda:sewing(up(TWO)),rooms[-1])
    rooms.append(room(675,1020,ONE,404,paper_bath,lambda M:checks(M,up(ONE)),sc_bath,'#8fb0b5','#a9bcbc',mats_bath)); fl=up(ONE)
    def g(): hood(675,up(329)); gap_low(1020,fl)
    crisp(g,rooms[-1]); crisp(lambda:bathroom(fl),rooms[-1]); layer(screen,rooms[-1]); crisp(lambda:toilet(fl),rooms[-1]); crisp(lambda:vanity(fl),rooms[-1])
    def base_wall(c,seed): return lambda x0,x1,t,fl:(stone_wall(x0,x1,t,fl,c,seed),joists(x0,x1,t))
    rooms.append(room(610,1020,0,190,base_wall('#9aa9ad',5),lambda M:slabs_floor(M,up(0)),sc_furnace,'#74878e','#8d999a')); crisp(lambda:vent(1020,up(115)),rooms[-1]); crisp(lambda:furnace_room(up(0)),rooms[-1])
    [S.mix(em(708,up(34),a_,a_*.6)&rooms[-1]&(X<790),'#ffb04d',.045) for a_ in (30,42,54,66)]
    rooms.append(room(184,700,TWO,618,paper_kids,lambda M:boards(M,up(TWO),9),sc_kids,'#8496bd','#a07a62',mats_kids)); fl2=up(TWO); crisp(lambda:vent(700,up(553),False),rooms[-1]); crisp(lambda:kids(fl2),rooms[-1]); crisp(lambda:tunnel(fl2),rooms[-1])
    rooms.append(room(184,575,ONE,404,paper_study,lambda M:boards(M,up(ONE)),sc_study,'#5d7c82','#83624c',mats_study)); crisp(lambda:vent(575,up(329),False),rooms[-1]); crisp(lambda:study(fl),rooms[-1]); crisp(lambda:study_shelf(fl),rooms[-1],3,6)
    rooms.append(room(184,560,0,190,base_wall('#b9b6a4',3),lambda M:slabs_floor(M,up(0)),sc_storage,'#8d9088','#8d999a')); crisp(lambda:cat_door(up(0)),rooms[-1]); PR.soft(lambda:bed_for_cat(up(0)),'#8d9088',.94,.96,3,2,.3); crisp(lambda:storage(up(0)),rooms[-1])
    G=up(GROUND); layer(lambda:(outside(),soil(160)),rm(100,G-60,160,H)&(X<160)); long_side(); way_out(ONE+75,'#4a7f7c'); way_out(TWO+70,'#7f93c0'); drainpipe(96); roof()
    whole_=np.ones((H,W),bool); place(lambda:flowerbox(62,112,276 and up(276)),5,7,.40); place(lambda:set_back(climbtower,30),6,3,.36,rm(-LX,0,160,G+10)); place(swing,4,2,.3,rm(-LX,0,160,G+10))
    # the sawn edges of the house, and the near halves of the walls: these go over the cat as well
    T=up(642); front=np.zeros((H,W),bool)
    def near(x,y0,y1): m=(X>=x)&(X<x+31)&(Y>=y0+np.floor((X-x)/3.))&(Y<y1+np.floor((X-x)/3.)); return m
    # the cat door: the cat shows through the flap only, then is out of sight inside the wall until it comes out behind the sawn edge
    N=near(560,up(190),up(14))|near(560,up(14),up(0)+1)&~on_side(560,-14,14,up(0)-16,up(0)+1)|near(1020,up(115),up(0))|near(1020,up(ONE),up(129))|near(1020,up(404),up(228))|near(575,up(329),up(ONE))|near(575,up(404),up(343))|near(700,up(553),up(TWO))|near(700,up(618),up(567))|near(130,T,up(564))|near(130,up(498)+1,up(355))|near(130,up(289)+1,G)|near(1130,up(618),up(TWO))
    front|=N; FLR=('#c08a60','#e9bd8d')
    cut_wall(160,184,up(618)+10,up(564)+10); cut_wall(160,184,up(498)+10,up(355)+10); cut_wall(160,184,up(289)+10,up(GROUND)+10); cut_wall(160,184,up(GROUND)+10,up(0)+10,'stone'); cut_wall(1160,1184,up(618)+10,up(GROUND)+10); cut_wall(1160,1184,up(GROUND)+10,up(0)+10,'stone')
    cut_wall(1050,1160,up(190)+10,up(0)+10,'stone'); cut_wall(1050,1160,up(404)+10,up(ONE)+10); cut_wall(605,675,up(404)+10,up(ONE)+10); cut_wall(730,800,up(618)+10,up(TWO)+10); cut_wall(590,610,up(190)+10,up(0)+10)
    cut_floor(184,1160,up(ONE)+10,up(190)+10,FLR,1); cut_floor(184,1160,up(TWO)+10,up(404)+10,FLR,2); m=cutm(160,up(0)+10,1184,up(-24)+10); f(m,'#97a3a0'); f(m&(noise(7,5,3,2)>.14),'#a8b3af'); f(m&(noise(6,4,9,2)>.26),'#c3cbc5'); R(160,up(0)+10,1184,up(0)+12,'#c9d2cc')
    m=cutm(160,T+10,1184,up(618)+10); f(m,'#b98a5e'); f(m&((X+2*Y)%11==0),'#a3764c'); [R(x,T+10,x+1,up(618)+10,'#6f5138') for x in range(206,1184,58)]; R(160,T+10,1184,T+14,'#48697c'); R(160,T+10,1184,T+11,'#9fc0cc'); R(160,T+14,1184,T+15,K); R(160,up(618)+5,1184,up(618)+10,'#f1e4c6'); R(160,up(618)+4,1184,up(618)+5,K)
    C=np.zeros((H,W),bool)
    for m in CUTS: C|=m
    f(ring(C)&~C&((X>=159)&(X<=1184)),K); front|=grow(C)&(X>=159)&(X<=1184)
    # the foot of each open window in the cut wall
    for h in (ONE+75,TWO+70): m=rm(158,up(h)+8,188,up(h)+14); stamp(m,'#f3f2df'); R(158,up(h)+8,188,up(h)+9,'#ffffff'); R(158,up(h)+13,188,up(h)+14,'#a9b5b4'); front|=grow(m); m=rm(160,up(h)-57,184,up(h)+8); f(m,'#ead9b4'); f(m&(X<163),'#cbbb98'); f(m&(X>=181),'#fffaf0'); S.mul(m&(Y<up(h)-48),(.76,.74,.80))
    front|=evergreens(); a=np.clip(im,0,255).astype(np.uint8); out='level4'
    cv2.imwrite(f'{out}/house.png',a[...,::-1]); q=np.dstack([a[...,::-1],front.astype(np.uint8)*255]); q[~front]=0; cv2.imwrite(f'{out}/front.png',q); q=np.dstack([a[...,::-1],NM.astype(np.uint8)*255]); q[~NM]=0; cv2.imwrite(f'{out}/near.png',q); print(a.shape,int(front.sum()))
def bed_for_cat(fl):
    c,l,d='#b98a52','#e0b67c','#7d5937'; x=214; o=em(x,fl+1,32,8.5); f(grow(o),K); f(o,c); f(o&(((X//3)+(Y//2))%2==0),l); f(o&(((X//3)+(Y//2))%4==1),d); q=em(x,fl-.6,25,5); f(ring(q),K); f(q,'#d98aa0'); f(em(x-3,fl-2,18,2.6),'#f3b4bf')
if __name__=='__main__': main()
