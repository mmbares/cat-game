"""Level 3, Curtain call, painted. Run:  CANVAS=2456x710 LEFT=170 python3 art/house3.py
This is the first painting, in one piece, by plain daylight. The level is now put together from separate objects: node art/assemble.js level3
A change here no longer reaches the level, and running this by hand overwrites its pictures.
Same tools, light and viewing direction as the other levels: depth runs up and to the LEFT, 3 across for every 1 up.
The cat walks halfway back. A room's back wall ends 10 above its floor line and the floor is cut away 10 below it.
Things that stand side by side are painted from right to left, because the right end of each one is nearer to us than the left end of the next.
Makes level3/house.png, which goes behind the cat, and level3/front.png with the near halves of walls, stairs, gates and posts, which go over it.
Furniture stands against the back wall (set_back), so the cat walks past in front of it and jumps up onto it from there.
The cat sits in the sofa and the bed, so those are in the middle of the room. level3/near.png has their near halves, which go over the cat.
The numbers for walls and windows are the same as in level3/level.js."""
import sys, os
from base import *
import props as PR, facade as FC, solid3 as Z, spruce
from indoor import box3, grain, WD
W,H,LX=S.W,S.H,S.LX; P=Hn.P; FLOOR=640; up=lambda h:FLOOR-h; U_,TOP,GROUND=240,460,-20; CEIL=U_-20
OUT,DINE,MID,HALL,END,GATE,GATE2=290,868,1428,1798,2200,1944,922; SILL,RAIL,HEAD,OVER,OVERTOP=48,102,156,158,212
EAVE,DEEP,RISE=TOP+20,180,62; FOOT,TREAD,STEP,N_,LAND=GATE+10,22,15,7,120; TURN=FOOT+N_*TREAD
F0,F1=up(0),up(U_); G=up(GROUND)
FRONT=np.zeros((H,W),bool)
def front(m): FRONT[m]=True
NM=np.zeros((H,W),bool)
def nearer(m): NM[m]=True
def near_half(b,x0,d=30):
    """The half of a box from bx() that is nearer than the cat, for something the cat sits in or on."""
    F,T,E,V,dep=b; m=F|(T&(dep<=half(d)[1]))|(E&(X>=x0)); nearer(m|(ring(F|T|E)&grow(m)))
def layer(fn,mask):
    keep=im.copy(); fn(); out=im.copy(); im[:]=keep; im[mask]=out[mask]
def poly(*p): return pm(list(p))
def stamp(m,c,line=K): f(ring(m),line); f(m,c)
def knob(x,y,r=2.4): e=em(x,y,r); f(grow(e),K); f(e,'#ffd27a'); f(em(x-.6,y-.6,1),'#fff3c4')
def crisp(fn,m,sx=5,sy=2,a=.42): return place(fn,sx,sy,a,m)
def set_back(fn,m,d=30,sx=5,sy=2):
    """Paint something half its depth further back, so that its front is where the cat walks and the cat is always in front of it."""
    a,b=half(d); kept=NM.copy(); im[:]=np.roll(im,(b,a),(0,1)); crisp(fn,np.roll(m,(b,a),(0,1)),sx,sy); im[:]=np.roll(im,(-b,-a),(0,1)); NM[:]=kept
# ------------------------------------------------------------------ solid things. x0..x1 and y are where the cat stands, d is how deep it is
def half(d): b=int(round(d/6.)); return 3*b,b
def bx(x0,y,x1,base,c,d=30):
    """A plain box. c: front, top, side, light edge, dark foot"""
    a,b=half(d); F,T,E,V,dep=FC.blockL(x0+a,x1+a,y+b,base+b,2*b,c[0],c[1],c[2],c[3]); f(F&(X==x0+a),c[3]); f(F&(X>=x1+a-2),c[4]); f(F&(Y>=base+b-2),c[4]); f(E&(V>=base+b-3),hx(c[2])*.8); f(T&(dep==1),c[3]); f(E&(X==x0+a-1),hx(c[2])*1.18); return F,T,E,V,dep
def slab(x0,x1,y,h,d,pal,seed=0,step=0): a,b=half(d); shelf(x0,x1,y+b,h,2*b,*pal,seed=seed,step=step)
def fr(x0,y0,x1,y1,c,d=30): a,b=half(d); box3(x0+a,y0+b,x1+a,y1+b,*c)
def panel(x0,y0,x1,y1,c,d=30):
    """A door or drawer front: a raised frame around a flat field."""
    a,b=half(d); fr(x0,y0,x1,y1,c,d); m=rm(x0+a+4,y0+b+4,x1+a-4,y1+b-4)
    if m.any(): f(ring(m),c[2]); f(m,hx(c[0])*.95); R(x0+a+4,y1+b-5,x1+a-4,y1+b-4,c[1])
def wood_front(F,c,seed,n=22):
    ys,xs=np.where(F); grain(xs.min()+3-LX,ys.min()+3,xs.max()-3-LX,ys.max()-3,n,c,seed)
OAK=('#a5714d','#d9a472','#7d5139','#edc08e','#6f4836'); OAKT=('#e2b180','#f6d3a0','#a8734f','#6a4431'); PINE=('#cf9f66','#f0cc94','#a3764a','#fbe2b0','#99693f'); PINET=('#f0cc94','#fbe6ba','#c99a62','#8a5f3a')
WALN=('#83553c','#b98560','#5f3b2b','#cf9d74','#53331f'); WALNT=('#b98560','#dcae84','#83553c','#4a2d1f')
TEAL=('#2f8f8f','#6cc9bd','#23686d','#8fdccd','#1a5059'); WHITE=('#ecebe0','#ffffff','#bdbfb6','#ffffff','#a5aaa4'); NAVY=('#3f6488','#7ea6c8','#2c4966','#a4c6e0','#243d57'); GOLD=('#e0b354','#f8dc92','#ad8233','#fff0bd','#94692a')
GREEN=('#5f8f74','#9cc7a4','#44705a','#bcdcbc','#375c4a'); PLUM=('#8a6a9a','#c3a6d0','#654a76','#dcc6e6','#553c66'); CORALB=('#d08163','#f3b597','#a05b45','#ffd3ba','#8c4c3a'); STEEL=('#a9b9bd','#dfe8e6','#7d9096','#f4f8f6','#64787f')
def two(c): return (c[1],c[3],c[0],c[4])
def legs(x0,x1,y,base,c=WD,d=30,apron=8,low=None):
    """Four legs and the board under the top. The top itself is a slab."""
    a,b=half(d); dk=(c['d'],'#8a5c42','#4a302a') if c is WD else c['dk']; lt=(c['m'],c['l'],c['d'])
    for x in (x0-a+3,x1-a-7): box3(x,y,x+5,base-b,*dk)
    if low: low()
    m=rm(x0+a+5,y+b,x1+a-5,y+b+apron+5); f(ring(m),K); f(m,dk[1] if c is WD else lt[0]); f(m&(Y>=y+b+apron+3),dk[0]); S.mul(m&(Y<y+b+8),(.82,.80,.86))
    for x in (x0+a,x1+a-6): box3(x,y+b,x+6,base+b,*lt); nearer(rm(x-1,y+b,x+7,base+b+1))
    nearer(rm(x0+a,y+b,x1+a+1,y+b+apron+6))
def on_floor(x0,x1,base,d=30,k=.66):
    a,b=half(d); m=poly((x0-a+2,base-b-1),(x1-a+10,base-b-1),(x1+a+10,base+b+1),(x0+a+2,base+b+1)); S.mul(m,(k,k-.02,k+.08))
def rowof(w,h,seed):
    r=random.Random(seed); o=[]; x=0
    while x<w-4: q=min(r.randint(3,6),w-x-1); o.append((q,h-r.randint(0,6),r.choice(('red','teal','gold','blue','cream','green')))); x+=q+1
    return o
# ------------------------------------------------------------------ walls that run away from us. x is the wall's left side in level.js
def of(x): D=29-(X-x); return D,Y+np.floor(D/3.)-10
def side(x,d0,d1,h1,h0):
    """A piece of a wall that faces left. d0 and d1: how far to the front, from -30 at the back wall to 30 at the cut."""
    D,V=of(x); return (X>=x+d0)&(X<x+d1)&(V>=up(h1))&(V<up(h0))
def turned(x,t,fl,k=(.80,.79,.85)):
    """The side wall is the back wall's own paper, laid along the slope and a little darker."""
    D,V=of(x); A=(D>=0)&(D<60)&(V+10>=t-20)&(V<fl)&(Y>=t); g=im.copy(); iy=np.clip(V-10,t,fl-11).astype(int); ix=np.clip(x-38-D+LX,0,W-1).astype(int); im[A]=(g[iy,ix]*np.array(k,np.float32))[A]; S.mul(A&(D>=54),(.90,.90,.93)); S.mul(A&(D==59),(.62,.62,.68)); S.mul(rm(x-44,t,x-30,fl-10),(.93,.93,.95))
def boards(M,fl,seed=5,cols=('#a5734f','#99694a','#ad7c57','#905f44'),line='#6a4534',hi='#c4926a',marks=('#855740','#b88862')):
    r=random.Random(seed); f(M,cols[0]); d=fl+10-Y; xs=np.where(M)[1]; a0,a1=xs.min()-LX-60,xs.max()-LX+80
    for j in range(5):
        a=fl-10+4*j; x=a0-r.randint(0,60); row=M&(Y>=a)&(Y<a+4)
        while x<a1:
            w=r.randint(84,140); m=row&(X+3*d>=x)&(X+3*d<x+w); f(m,r.choice(cols)); f(m&(Y==a),hi); f(m&(X+3*d<x+3),line)
            for _ in range(w//18): q=r.randint(x,x+w-10); f(m&(X+3*d>=q)&(X+3*d<q+r.randint(4,14))&(Y==a+r.randint(1,2)),r.choice(marks))
            x+=w
        f(row&(Y==a+3),line)
def checks(M,fl,a='#e9e6d6',b='#7f9fae',w=26):
    d=fl+10-Y; u=X+3*d
    for j in range(4): row=M&(Y>=fl-10+5*j)&(Y<fl-5+5*j); q=row&((np.floor(u/w).astype(int)+j)%2==0); f(row,a); f(q,b); f(row&(Y==fl-10+5*j),'#ffffff'); f(q&(Y==fl-10+5*j),'#a9c4cf'); f(row&(Y==fl-6+5*j),'#7f8f94'); f(row&(u%w<1.5),'#a8b2b0')
def foot(x0,x1,fl): f(rm(x0,fl-11,x1,fl-10),K); S.mul(rm(x0,fl-10,x1,fl-7),(.66,.64,.72))
def crown(x0,x1,y,c='#efe2c4',l='#fffdf0',d='#cdbd9e'): m=rm(x0-2,y,x1+2,y+8); f(m,c); R(x0-2,y+1,x1+2,y+2,l); R(x0-2,y+4,x1+2,y+5,d); R(x0-2,y+7,x1+2,y+8,K); S.mul(rm(x0-2,y+8,x1+2,y+15),(.74,.74,.82))
def skirt(x0,x1,fl,c,l): R(x0,fl-22,x1,fl-21,K); R(x0,fl-21,x1,fl-10,c); R(x0,fl-21,x1,fl-20,l); R(x0,fl-13,x1,fl-11,hx(c)*.86)
def dots(pts,c): [R(x,y,x+1,y+1,c) for x,y in pts]
def wainscot(x0,x1,fl,h,c,l,d,field,step=40):
    """Panelling along the foot of a wall."""
    a=fl-h; R(x0,a,x1,fl-10,c); R(x0,a-1,x1,a,K); R(x0,a,x1,a+6,l); R(x0,a,x1,a+1,'#ffffff' if sum(hx(l))>560 else hx(l)*1.2); R(x0,a+5,x1,a+6,d); R(x0,a+6,x1,a+9,hx(c)*.86)
    for x in range(x0-x0%step,x1,step): q=step-9; R(x,a+13,x+q,fl-28,field); R(x,a+13,x+q,a+14,d); R(x,a+13,x+1,fl-28,d); R(x,fl-29,x+q,fl-28,l); R(x+q-1,a+13,x+q,fl-28,l)
    skirt(x0,x1,fl,c,l)
# ------------------------------------------------------------------ wallpapers. t: ceiling, fl: floor
def paper_living(x0,x1,t,fl):
    R(x0,t,x1,fl-10,'#dcc79c'); f(rm(x0,t,x1,fl-10)&((X//18)%2==0),'#d6c094')
    for j,y in enumerate(range(t+26,fl-92,24)):
        for x in range(x0-x0%36+(18 if j%2 else 0),x1,36): dots([(x,y+k) for k in range(-4,5)],'#a9a56e'); dots([(x+s*a,y-a+b) for s in (-1,1) for a in (1,2,3) for b in (-1,3)],'#b5b27c'); dots([(x,y-5),(x-1,y-5),(x+1,y-5),(x,y-6)],'#cf8f62')
    wainscot(x0,x1,fl,84,'#8a5f45','#bd8c66','#5f3d2c','#7d5440'); crown(x0,x1,t)
def paper_dining(x0,x1,t,fl):
    R(x0,t,x1,fl-10,'#8fb0a0')
    for j,y in enumerate(range(t+18,fl-96,20)):
        for x in range(x0-x0%40+(20 if j%2 else 0),x1,40):
            dots([(x+a,y+b) for a in range(-7,8) for b in range(-9,10) if abs(abs(a)/7.+abs(b)/9.-1)<.09],'#a9c6b2'); dots([(x,y-2),(x,y+2),(x-2,y),(x+2,y),(x,y)],'#dfe4bf')
    wainscot(x0,x1,fl,88,'#e6e2d0','#fbf8ea','#b7b39f','#dedac6'); crown(x0,x1,t,'#f3f0e2','#ffffff','#c9c7b8')
def paper_kitchen(x0,x1,t,fl):
    R(x0,t,x1,fl-10,'#a9c6d6'); [R(x,t,x+2,fl-10,'#b9d3e0') for x in range(x0-x0%16,x1,16)]; a=fl-124; R(x0,a,x1,fl-10,'#eeeade'); R(x0,a-1,x1,a,K); R(x0,a,x1,a+5,'#4f82a8'); R(x0,a,x1,a+1,'#9cc6e0'); R(x0,a+4,x1,a+5,'#2f587a')
    for j,y in enumerate(range(a+5,fl-20,11)):
        R(x0,y+10,x1,y+11,'#c6c4b4')
        for x in range(x0-x0%22-(11 if j%2 else 0),x1,22): R(x+21,y,x+22,min(y+11,fl-20),'#c6c4b4'); R(x,y,x+21,y+1,'#ffffff')
    skirt(x0,x1,fl,'#4f82a8','#9cc6e0'); crown(x0,x1,t,'#f3f0e2','#ffffff','#c9c7b8')
def paper_hall(x0,x1,t,fl):
    R(x0,t,x1,fl-10,'#b3a9c4'); f(rm(x0,t,x1,fl-10)&((X//22)%2==0),'#ada2be')
    for j,y in enumerate(range(t+22,fl-92,26)):
        for x in range(x0-x0%44+(33 if j%2 else 11),x1,44): dots([(x,y),(x-2,y+1),(x+2,y+1),(x-3,y-1),(x+3,y-1),(x,y+2),(x,y+3),(x,y+4)],'#cdc3da'); dots([(x,y-2),(x-1,y-1),(x+1,y-1)],'#f0d9a8')
    wainscot(x0,x1,fl,84,'#e6e0d6','#fbf7ee','#b5adab','#ded7cd'); crown(x0,x1,t,'#f3f0e2','#ffffff','#c9c7b8')
def paper_bed(x0,x1,t,fl):
    R(x0,t,x1,fl-10,'#a3b4d0')
    for j,y in enumerate(range(t+20,fl-30,22)):
        for x in range(x0-x0%44+(22 if j%2 else 0),x1,44): dots([(x-1,y),(x+1,y),(x,y-1),(x,y+1)],'#f3ead2'); dots([(x,y)],'#e8c46a'); dots([(x+2,y+3),(x+3,y+4),(x+4,y+4),(x-2,y+3),(x-3,y+4)],'#86a89a')
    skirt(x0,x1,fl,'#e6e2d6','#ffffff'); crown(x0,x1,t,'#f3f0e2','#ffffff','#c9c7b8')
def paper_kid(x0,x1,t,fl):
    R(x0,t,x1,fl-10,'#f0d79a'); r=random.Random(6)
    for j,y in enumerate(range(t+24,fl-84,26)):
        for i,x in enumerate(range(x0-x0%52+(26 if j%2 else 0),x1,52)): f(em(x,y,6,3),'#fbecc4'); f(em(x-3,y-2,3.4,2.6),'#fbecc4'); f(em(x+2,y-3,4,3),'#fbecc4'); R(x-6,y+2,x+6,y+3,'#e3c680')
    a=fl-76; R(x0,a,x1,fl-10,'#8fc0b4'); R(x0,a-1,x1,a,K); R(x0,a,x1,a+4,'#c9e6da'); R(x0,a+4,x1,a+5,'#5f8f86'); [R(x,a+6,x+1,fl-22,'#78a99e') or R(x+1,a+6,x+2,fl-22,'#a9d3c6') for x in range(x0-x0%12,x1,12)]; skirt(x0,x1,fl,'#c9e6da','#f0fbf4'); crown(x0,x1,t,'#f3f0e2','#ffffff','#c9c7b8')
# ------------------------------------------------------------------ what hangs on the back walls. All of this is softened
def picture(x,y,w,h,fn,c=(WD['m'],WD['h'],WD['d'])):
    box3(x-4,y-4,x+w+4,y+h+4,*c); f(ring(rm(x,y,x+w,y+h)),K); layer(fn,rm(x,y,x+w,y+h)); S.drop(rm(x-4,y-4,x+w+4,y+h+4),3,4,.36)
def portrait(x,y,bg,hair,coat):
    def g(): R(x,y,x+16,y+20,bg); f(em(x+8,y+20,8,8),coat); f(em(x+8,y+8.5,5,6),hair); f(em(x+8,y+9.5,3.4,4.2),'#f0c9a4'); R(x+6,y+9,x+7,y+10,K); R(x+9,y+9,x+10,y+10,K)
    return g
def door(x,b,c,w=56):
    """A shut door in the back wall."""
    t=b-150; m=rm(x-6,t-6,x+w+6,b); f(ring(m)&(Y<b),K); f(m,'#efe2c4'); R(x-6,t-6,x+w+6,t-5,'#fffdf0'); R(x-6,t-6,x-5,b,'#fffdf0'); R(x+w+4,t-5,x+w+6,b,'#b7a585'); D=rm(x,t,x+w,b); f(ring(D)&m,K); f(D,c[0]); R(x,t,x+1,b,c[1]); R(x,t,x+w,t+1,c[1]); R(x+w-2,t,x+w,b,c[2]); q=(w-24)//2
    for y0,y1 in ((t+12,t+66),(t+80,b-12)):
        for a in (x+8,x+w-8-q): n=rm(a,y0,a+q,y1); f(n,hx(c[0])*.93); R(a,y0,a+q,y0+1,c[2]); R(a,y0,a+1,y1,c[2]); R(a,y1-1,a+q,y1,c[1]); R(a+q-1,y0,a+q,y1,c[1])
    knob(x+w-6,b-73); S.mul(rm(x,b-3,x+w,b),(.7,.7,.76))
CREAMD=('#d9cdb4','#fbf3df','#a89a80'); WALD=('#8f5f43','#c08a60','#5e3e2e')
def music():
    """A wide cased opening with the music room behind it: an upright piano, its stool and two pictures. It is dimmer, so it reads as further away."""
    x0,x1,t,b=514,606,up(160)-10,F0-10; m=rm(x0-7,t-7,x1+7,b); f(ring(m)&(Y<b),K); f(m,'#efe2c4'); R(x0-7,t-7,x1+7,t-6,'#fffdf0'); R(x0-7,t-7,x0-6,b,'#fffdf0'); R(x1+5,t-6,x1+7,b,'#b7a585'); O=rm(x0,t,x1,b); f(ring(O)&m,K)
    def g():
        R(x0,t,x1,b,'#5f8290'); [R(x,t,x+1,b,'#6c8f9c') for x in range(x0+4,x1,9)]; fl=b-14; R(x0,fl-9,x1,fl,'#c9c2ac'); R(x0,fl-9,x1,fl-8,'#ece6d0'); R(x0,fl,x1,b,'#7a543f'); R(x0,fl,x1,fl+1,K); [f(rm(x0,fl+1+k*4,x1,fl+2+k*4),'#5f3f30') for k in (1,2)]
        J=poly((x0,t),(x0+1,t),(x0+1,b),(x0,b)); E=(X<x0+10)&rm(x0,t,x1,b)&(Y<b-(X-x0)*0.); f(E,'#d9cba9'); R(x0+9,t,x0+10,fl,'#a08c70'); R(x0,t,x0+1,b,'#fffaf0'); f(poly((x0,b),(x0+10,b),(x0+10,fl),(x0,fl)),'#d9cba9')
        picture(x0+22,t+20,16,20,portrait(x0+22,t+20,'#cfd8c4','#5a3a2a','#8a5a4a')); picture(x0+52,t+24,22,14,lambda:(R(x0+52,t+24,x0+74,t+38,'#a9d0dc'),f(em(x0+60,t+40,10,7),'#6f9a6a'),f(em(x0+70,t+40,8,5),'#4f7f5f')))
        # the piano: a tall case, the lid over the keys, a music stand with a sheet
        a,z,y=x0+20,x0+82,fl-62; box3(a,y,z,fl,'#6a3f30','#a8694c','#45281f'); box3(a-3,y-4,z+3,y+1,'#8a543d','#c98a64','#4f2f24'); R(a+4,y+5,z-4,y+24,'#5a3428'); R(a+4,y+5,z-4,y+6,'#3a201a'); box3(a-3,y+30,z+3,y+38,'#8a543d','#c98a64','#4f2f24'); R(a,y+31,z,y+35,'#fffaf0'); [R(q,y+31,q+2,y+33,K) for q in range(a+3,z-2,5) if (q-a)//5%7 not in (2,6)]; [R(q,y+34,q+1,y+35,'#b9b29c') for q in range(a+2,z,3)]
        box3(a+20,y+9,a+42,y+26,'#fbf6e4','#ffffff','#cfc9b4'); [R(a+22,y+12+k*4,a+40,y+13+k*4,'#9a9a90') for k in range(3)]; [box3(q,y+38,q+4,fl,'#6a3f30','#a8694c','#45281f') for q in (a-2,z-2)]; [R(q,fl-4,q+3,fl-2,'#e8b95c') for q in (a+26,a+32)]
        box3(a+18,fl-14,a+44,fl-9,'#a6474a','#dc7f78','#6f2d34'); [box3(q,fl-9,q+3,fl+5,'#6a3f30','#a8694c','#45281f') for q in (a+20,a+39)]
    layer(g,O); Q.push(O,'#5f7f88',.80,.86,.86); S.mul(rm(x0,t,x1,t+8),(.76,.76,.84))
def sc_living(fl): music()
def sc_dining(fl):
    y=up(160); picture(1156,y,16,20,portrait(1156,y,'#d8c79a','#e8e2d0','#4f6f8f'),(GOLD[0],GOLD[3],GOLD[4])); picture(1190,y,16,20,portrait(1190,y,'#d8c79a','#6a4532','#9a5a5f'),(GOLD[0],GOLD[3],GOLD[4]))
def sc_kitchen(fl):
    x,y=1510,up(172); e=em(x,y,13); S.drop(e,3,4,.36); f(grow(e),K); f(e,'#5f8f74'); f(em(x-1,y-1,12),'#9cc7a4'); f(em(x,y,10.4),'#fbf6e4'); [f(em(x+8.4*math.sin(q),y-8.4*math.cos(q),.9),'#5a5876') for q in np.arange(12)*math.pi/6]; f(ln(x,y,x+5,y-2),K); f(ln(x,y,x-1,y-7),K)
def sc_hall(fl):
    door(1844,F0-10,WALD)
    # the children as they grew, going up the wall along the stairs
    for x,h,a in ((2010,330,('#a9c9d6','#8a5636','#d08163')),(2060,306,('#cfd8a9','#8a5636','#4f82a8')),(2110,282,('#e8c9a4','#c98a4a','#5f8f74'))): picture(x,up(h),16,20,portrait(x,up(h),*a),(WALN[0],WALN[3],WALN[4]))
def sc_up(fl):
    door(1570,F1-10,CREAMD); door(1740,F1-10,CREAMD); y=up(U_+126)
    def sea(): R(1662,y,1704,y+28,'#f3d9a4'); R(1662,y+10,1704,y+28,'#f0b996'); f(em(1692,y+12,5),'#fff3d3'); R(1662,y+16,1704,y+28,'#5f98a8'); [R(1662+a,y+b,1662+a+w,y+b+1,'#a9d6de') for a,b,w in ((4,20,10),(22,18,14),(14,24,12))]; f(poly((1670,y+18),(1682,y+18),(1679,y+22),(1672,y+22)),'#8a3f3a'); f(poly((1676,y+5),(1676,y+17),(1683,y+17)),'#fffdf0')
    picture(1662,y,42,28,sea)
def sc_bed(fl):
    x,y=480,up(U_+146)
    def hill(): R(x,y,x+28,y+22,'#f3d9a4'); f(em(x+21,y+7,4),'#fff6d8'); f(em(x+8,y+24,13,12),'#7fa58a'); f(em(x+24,y+24,12,8),'#4f7f6f'); f(ln(x+9,y+22,x+12,y+15),'#f3ead2')
    picture(x,y,28,22,hill)
def sc_kid(fl):
    # letters on a string of flags, and a height chart
    y=up(U_+186); P_=[(946+i*15,y+int(7*math.sin(math.pi*i/14.))) for i in range(15)]; [f(ln(*a,*b),'#8a6a4a') for a,b in zip(P_,P_[1:])]
    for i,(x,q) in enumerate(P_[1:-1]): m=poly((x-5,q),(x+6,q),(x+.5,q+13)); c=('#4f82a8','#e8b23f','#54a090','#d08163')[i%4]; f(ring(m)&(Y>q),K); f(m,c); f(m&(X<x-2),hx(c)*1.18)
# ------------------------------------------------------------------ a room
def rug(cx,fl,rx,cols,M):
    d=fl-(Y+.5); A=M&(Y>=fl-9)&(Y<fl+9); e=np.sqrt(((X+.5-cx+3*d)/rx)**2+(d/8.4)**2); m=(e<=1)&A; S.mul(np.roll(m,(1,3),(0,1))&~m&A,(.64,.62,.70)); [f((e<=a)&A,c) for a,c in cols]; t=np.floor((X+3*(fl-Y))/9.)%2==0; f((e<=.95)&(e>.90)&t&A,cols[0][1])
def room(x0,x,h0,h1,shell,floor,scenery,tone,ftone,mats=None,hole=None,keepout=None):
    """A room up to the wall whose left side is x: its back wall, its floor and that wall, down to the cut edge of the floor. hole: what stays open."""
    fl,t=up(h0),up(h1)+10; D,V=of(x); A=(D>=0)&(D<60)&(V<fl)&(Y>=t); back=rm(x0,t,x-30,fl-10); fm=(Y>=fl-10)&(Y<fl+10)&(X>=x0)&(D>=0)&~A; allm=back|fm|A
    if hole is not None: allm&=~hole
    if keepout is not None: allm&=~keepout; fm&=~keepout
    def go():
        shell(x0-60,x+40,t,fl); floor(fm); foot(x0-60,x-30,fl); turned(x,t,fl); keep=im.copy(); scenery(fl); im[A]=keep[A]
        if mats: mats(fm)
        S.mul(fm&(D<66)&(V<fl+3),(.72,.70,.76))
    layer(go,allm); Q.push(allm&~fm,tone,P[2]+.06,P[3],.86); Q.push(fm&allm,ftone,.80,.94,.9,0); return allm
def doorhole(x,fl,h=160): D,V=of(x); return (D>=0)&(D<50)&(V>=up(h))&(V<fl)
def archway(x,fl,M,h=160):
    """An open doorway in a wall between two rooms: the trim on this side, the lining on the far side of the opening, a wooden threshold."""
    hole=doorhole(x,fl,h); D,V=of(x); E=x+30; ty=up(h)
    L=V>=fl; T=(Y>=fl-10)&(Y<fl+10)&(Y+np.floor((E+17-X)/3.)-10>=fl)&~L&(X>=E-50); lx=X-(E-3*(fl+9-Y)); f(T,'#b07a50'); f(T&(lx<2),'#e2b180'); f(T&(lx>=8)&(lx<9),'#8a5c42'); f(T&(lx>=16),'#7a4f35')
    x0=E-50; J=rm(x0,ty-20,x0+18,fl-6)&hole; f(J,'#efe1c1'); f(J&(X<x0+2),'#cbbb98'); f(J&(X>=x0+7)&(X<x0+11),'#dccca9'); f(J&(X==x0+7),'#fffaf0'); f(J&(X==x0+11),'#b7a585'); f(J&(X>=x0+16),'#c9b896'); S.mul(J&(V<ty+6),(.78,.77,.82)); f(rm(x0+18,ty-20,x0+19,fl-6)&hole,K); f(rm(x0,fl-6,x0+19,fl-5)&(V<fl),K); S.mul(hole&(V<ty+4)&(X>=x0+19),(.84,.84,.88))
    C_=(X<E)&(D>=0)&(D<58)&(V>=ty-9)&(V<fl)&~hole; f(ring(C_)&(X<E)&(V<fl+1),K); f(C_,'#e9dcc0'); s_=C_&(D>=50); top_=C_&(V<ty)&~((D>=50)&(D-50>=(V-(ty-9))*8/9.)); f(s_,'#e9dcc0'); f(s_&(D>=56),'#fffaf0'); f(s_&(D>=53)&(D<54),'#cdbd9e'); f(s_&(D<51),'#b7a585'); f(top_,'#efe3c9'); f(top_&(V<ty-7),'#fffaf0'); f(top_&(V>=ty-5)&(V<ty-4),'#cdbd9e'); f(top_&(V>=ty-1),'#b7a585'); f(hole&np.roll(~hole,1,0)&(V==ty),K); f(hole&(X==x0),K)
def sidedoor(x,fl,c):
    """A shut door in a side wall."""
    A=side(x,-26,30,154+fl_h(fl),fl_h(fl)); h=fl_h(fl); f(ring(A)&(X<x+30),K); f(A,'#efe2c4'); f(A&~np.roll(A,1,0),'#fffdf0'); q=side(x,-20,26,h+149,h); f(ring(q)&A,K); f(q,c[0]); f(q&(X<x-18),c[1]); f(q&(X>=x+24),c[2])
    for a,b in ((-14,0),(6,20)):
        for h1,h0 in ((138,84),(70,14)): p=side(x,a,b,h+h1,h+h0); f(p,hx(c[0])*.92); f(p&~np.roll(p,1,0),c[2]); f(p&(X==x+a),c[2]); f(p&~np.roll(p,-1,0),c[1])
    knob(x+22,up(h+77)+17,2.2)
def fl_h(fl): return FLOOR-fl
def overwindow(x,opened):
    """The small window over a bedroom door."""
    h0,h1=U_+OVER,U_+OVERTOP; fr_=side(x,-27,30,h1+6,h0-5); hole=side(x,-21,30,h1,h0); f(ring(fr_&~hole)&(X<x+30)&~hole,K); f(fr_&~hole,'#efe2c4'); f(fr_&~hole&(X<x-25),'#fffdf0'); f(ring(hole)&fr_,K)
    if opened: J=side(x,-21,-9,h1,h0); f(J,'#d9cba9'); f(J&(X>=x-10),'#a08c70'); f(J&(X<x-19),'#b7a585'); S.mul(hole&(of(x)[1]<up(h1)+5),(.80,.80,.86))
    else: g=hole; f(g,'#a9cfd8'); D,V=of(x); u=(29-D)+(V-up(h1))*.7; f(g&(np.mod(u,36)<9),'#cbe8ea'); f(g&(np.mod(u,36)>13)&(np.mod(u,36)<16),'#bfe0e4'); q=side(x,3,6,h1,h0); f(ring(q)&g,K); f(q,'#efe2c4'); f(hole&(V<up(h1)+3),'#7fa9b5')
# ------------------------------------------------------------------ the garden
def outside():
    im[:]=hx('#4d83ab')
    for i,(y,c) in enumerate(((0,'#5890b4'),(50,'#66a5c5'),(120,'#78b9cd'),(210,'#93cbd9'),(310,'#b3dce2'),(430,'#cbe8e8'),(500,'#e2ecd8'))):
        R(-LX,y,W,H,c)
        if i: f(rm(-LX,y-1,W,y)&((X%4)<2),c)
    S.cloud([(-110,96,26),(-74,78,34),(-34,98,26),(-140,110,18)],21,128); S.cloud([(560,26,20),(600,14,30),(644,28,22)],33,46); S.cloud([(1500,24,22),(1540,12,30),(1582,26,22)],35,46); S.cloud([(2170,34,18),(2206,20,28),(2246,36,24)],23,60); S.wisp(20,40,60); S.wisp(-150,210,70); S.wisp(1050,24,70); S.wisp(1830,20,60)
    far=G-76
    foliage([(x,far-54-(i*7)%15,27) for i,x in enumerate(range(-190,130,25))],.08,61,lo=1,hi=6); foliage([(x,far-54-(i*7)%15,27) for i,x in enumerate(range(2216,2320,25))],.08,62,lo=1,hi=6)
    r=random.Random(12); C=[('#b08a6a','#cfab88','#8a674c'),('#a6805f','#c59f7a','#7f5d43'),('#b8937a','#d3b194','#8f6d57')]
    for a,z in ((-LX,90),(2230,W-LX)):
        x=a
        while x<z: w=r.choice((13,14,15)); c,l,d=r.choice(C); m=poly((x,far-42),(x+3,far-46),(x+w-4,far-46),(x+w-1,far-42),(x+w-1,far+4),(x,far+4)); f(ring(m),K); f(m,c); f(m&(X<x+2),l); f(m&(X>x+w-4),d); x+=w
        R(a,far-34,z,far-31,'#8a674c'); R(a,far-34,z,far-33,'#cfab88')
    n=noise(30,8,4,2); M=rm(-LX,far,W,G+10); f(M,'#79b264'); f(M&(n>.12),'#86bd6c'); f(M&(n<-.16),'#6da55d'); f(M&(Y==far),'#4d8a50'); f(M&(Y<far+6),'#6aa15c'); r=random.Random(9)
    for _ in range(560): x=r.choice((r.randint(-LX,300),r.randint(2240,W-LX))); y=r.randint(far+5,G+7); c=r.choice(('#a7d67f','#a7d67f','#5b9152','#96c974')); R(x,y,x+1,y+2,c); R(x+2,y-1,x+3,y+2,c)
    for x,y,c in ((-60,G-8,'#fffdf0'),(-30,G-26,'#fffdf0'),(10,G+2,'#ffe08a'),(-84,G-40,'#fffdf0'),(44,G-4,'#fffdf0'),(2262,G-30,'#f6a8b6'),(-20,G+4,'#f6a8b6'),(2274,G-8,'#fffdf0')): [R(x+a,y+b,x+a+1,y+b+1,c) for a,b in ((0,-1),(-1,0),(1,0),(0,1))]; R(x,y,x+1,y+1,'#e8b23f')
    Q.push(rm(-LX,0,W,G+10),'#8b9fa6',.78,.95)
def soil():
    M=rm(-LX,G+10,W,H); n=noise(34,18,8,3); f(M,'#5b4638'); f(M&(n>.14),'#66503f'); f(M&(n<-.16),'#503d32'); f(M&(Y<G+14),'#4f8a4a'); f(M&(Y<G+12),'#8fca70'); f(M&(Y==G+10),'#b9e08c'); r=random.Random(4)
    for x in range(-LX,W-LX,3): f(rm(x,G+14,x+2,G+14+r.randint(0,5)),'#4f8a4a')
    for _ in range(60): x,y,a=r.randint(-LX,W-LX-14),r.randint(G+30,H-6),r.randint(3,7); e=em(x,y,a,a*.62)&M; f(ring(e)&M,'#382a24'); f(e,'#8d8a80'); f(e&(Y<y-a*.2),'#b1ada0')
    S.mul(M&(Y>G+34),(.88,.88,.93))
# ------------------------------------------------------------------ the side of the house. d counts from the cut (30) to the back (-210)
TRIM=('#f1e6cb','#fffdf0','#b9ab88'); SID='#a3b88f'
def long_side():
    D,V=of(OUT); A=(X>=OUT-30-DEEP)&(X<OUT+30); e=up(EAVE); gab=poly((OUT-30-DEEP,e-10-DEEP/3),(OUT-DEEP/2,e-DEEP/6-RISE),(OUT+30,e+11),(OUT+30,e+20),(OUT-30-DEEP,e+20)); M=(A&(V>=e)&(V<G))|(gab&A&(V<e+2)); f(ring(M),K); f(M,SID); r=random.Random(2)
    for y in range(e-108,G,9): row=M&(V>=y)&(V<y+9); f(row,hx(SID)*r.uniform(.98,1.02)); f(row&(V==y),'#c3d3ad'); f(row&(V==y+8),'#728a66'); f(row&(V==y+7),'#8ca37a'); q=r.randint(-200,20); f(row&(X-OUT==q),'#83996f')
    S.mix(M&(X<OUT-120),'#7f97a4',.10); S.mix(M&(X<OUT-165),'#6f8a9a',.10); q=A&(V>=up(-7))&(V<G); f(ring(q)&M,K); f(q,'#b4bcb4'); f(q&(V<up(-9)),'#dfe3d8'); f(q&(np.mod(X,26)==0),'#87918d')
    for a in (OUT-30-DEEP,OUT+21): q=(X>=a)&(X<a+9)&(V>=e)&(V<up(-7)); f(ring(q)&M,K); f(q,TRIM[0]); f(q&(X<a+2),TRIM[1]); f(q&(X>=a+7),TRIM[2])
    # attic window
    q=side(OUT,-109,-77,EAVE+38,EAVE+1); f(ring(q),K); f(q,TRIM[0]); f(q&(X<OUT-107),TRIM[1]); g=side(OUT,-103,-83,EAVE+33,EAVE+6); f(ring(g),K); f(g,'#4a7e93'); u=(X-OUT)+(V-e)*.7; S.mix(g&(np.mod(u,30)<9),'#f4fdfb',.3); f(side(OUT,-94,-92,EAVE+33,EAVE+6),TRIM[0]); f(side(OUT,-103,-83,EAVE+20,EAVE+18),TRIM[0])
def side_window(d0,d1,h,opened,inside='#c9b084'):
    """A sash window, all of them the same size. opened: 0 shut, 1 the top half pulled down, 2 the bottom half pushed up."""
    D,V=of(OUT); e1=min(d1+6,30); q=side(OUT,d0-6,e1,h+HEAD+7,h+SILL-5); f(ring(q)&(X<OUT+30),K); f(q,TRIM[0]); f(q&(V<up(h+HEAD+5)),TRIM[1]); f(q&(X<OUT+d0-4),TRIM[1]); f(q&(X>=OUT+d1+4),TRIM[2]); GL=side(OUT,d0,d1,h+HEAD,h+SILL); f(ring(GL)&q,K); m=(d0+d1)//2
    def pane(h1,h0,k):
        g=side(OUT,d0,d1,h+h1,h+h0); f(g,TRIM[0]); f(g&~np.roll(g,1,0),TRIM[1]); f(g&~np.roll(g,-1,0),TRIM[2]); p=side(OUT,d0+4,d1-4,h+h1-5,h+h0+5); f(ring(p)&g,K); t=(V-up(h+h1))/float(h1-h0); [f(p&(t>=s),c) for s,c in ((0,'#4a7e93'),(.35,'#5b939f'),(.7,'#6fa6b0'))]; u=(X-OUT)+(V-up(h+h1))*.7; S.mix(p&(np.mod(u+k,58)>8)&(np.mod(u+k,58)<17),'#f4fdfb',.34); S.mix(p&(np.mod(u+k,58)>21)&(np.mod(u+k,58)<24),'#f4fdfb',.40); f(side(OUT,m-1,m+1,h+h1-5,h+h0+5),TRIM[0])
    if not opened:
        for k,(h1,h0) in enumerate(((HEAD,RAIL),(RAIL,SILL))): pane(h1,h0,k*17); c=side(OUT,d0+4,d0+11,h+h1-5,h+h0+5)|side(OUT,d1-11,d1-4,h+h1-5,h+h0+5); f(c,'#e9dfc6'); f(c&(np.mod(X,4)==0),'#c3b697')
        f(side(OUT,d0,d1,h+RAIL+1,h+RAIL),K)
    else:
        o=(HEAD,RAIL) if opened==1 else (RAIL,SILL); s=(RAIL,SILL) if opened==1 else (HEAD,RAIL); g=side(OUT,d0,d1,h+o[0],h+o[1]); f(g,inside); S.mix(g,'#ffd98c',.45); S.mix(g&(V>up(h+(o[0]+o[1])//2)),'#fff0b8',.22); S.mul(g&(V<up(h+o[0]-6)),(.76,.74,.80)); pane(*s,5); f(ring(side(OUT,d0,d1,h+s[0],h+s[1]))&GL,K)
    S.mul(GL&(V<up(h+HEAD-3))&(opened!=2),(.74,.76,.84))
    q=side(OUT,d0-9,min(d1+9,30),h+SILL-5,h+SILL-10); f(ring(q)&(X<OUT+30),K); f(q,TRIM[0]); f(q&~np.roll(q,1,0),TRIM[1]); S.mul(side(OUT,d0-9,min(d1+4,30),h+SILL-11,h+SILL-16),(.78,.78,.86))
def roof():
    e=up(EAVE); a=(OUT-DEEP/2-8,e-DEEP/6-RISE); x1=END+48; M=poly(a,(x1-DEEP/2-30,a[1]),(x1,e+10),(OUT+22,e+10)); f(ring(M),K); dep=e+10-Y; r=random.Random(12); n=noise(60,14,5,2); u=np.floor(X+1.18*dep)
    P_=('#8d5a4e','#96645a','#84524a','#9d6c5e','#8a5650')
    for j in range(0,104,6):
        row=M&(dep>j)&(dep<=j+6); v=X+1.18*j+(7 if (j//6)%2 else 0); i=np.floor(v/15).astype(int)
        for q,c in enumerate(P_): f(row&((i*7+j//6*3+i//4)%5==q),c)
        f(row&(np.mod(v,15)<1),'#5c3833'); f(row&(dep==j+1),'#5c3833'); f(row&(dep==j+6),'#b98474')
    S.mix(M&(n>.18),'#c99a86',.14); S.mul(M&(dep>94),(.90,.92,.96)); m=M&(dep>97); f(m,'#b98474'); f(ring(m)&M,K)
    # the board along the slope of the gable
    b=poly((a[0],a[1]),(a[0]-7,a[1]+3),(OUT+14,e+16),(OUT+30,e+16),(OUT+22,e+10)); f(ring(b),K); f(b,TRIM[0]); f(b&~np.roll(b,(1,-1),(0,1)),TRIM[1]); f(b&~np.roll(b,-1,0),TRIM[2])
    q=poly((OUT-38-DEEP,e-10-DEEP/3-1),(a[0]+8,a[1]-1),(a[0]+12,a[1]+5),(OUT-30-DEEP,e-10-DEEP/3+6)); q&=(X<a[0]+4); f(ring(q),K); f(q,TRIM[0]); f(q&~np.roll(q,1,0),TRIM[1])
    x0,xb,y=1290,1344,a[1]-34; m=rm(x0,y,xb,a[1]+30); f(ring(m),K); S.bricks(x0,y,xb,a[1]+30,S.LIT,5); u_=x0-1-X; V=Y+np.floor(u_/3.); E=(u_>=0)&(u_<24)&(V>=y)&(V<a[1]+30); f(ring(E)&(X<x0),K); f(E,'#8f4c40'); f(E&(np.mod(V,7)==0),'#6d3730'); shelf(x0-9,xb+3,y-1,8,9,*STONE,skew=0,seed=4,step=22)
    for x in (x0-2,x0+20): m=rm(x,y-22,x+14,y-6); stamp(m,'#c4694c'); f(m&(X<x+3),'#e89672'); f(m&(X>x+10),'#8a4640'); m=rm(x-1,y-24,x+15,y-20); stamp(m,'#d77f5e'); R(x-1,y-24,x+15,y-23,'#f6b896')
    for x,s in ((700,1),(720,-1),(1760,1)): S.pigeon(x,a[1],s)
# ------------------------------------------------------------------ the porch
DECK=('#b98d68','#d9b58c','#8a6448','#f0d3a8','#75523a')
def deck(): F,T,E,V,d=bx(66,up(-2),OUT,G,DECK,60); [f(T&(d==q),'#a37a58') for q in (4,8,12,16)]; f(T&(d==19),'#c9a07a'); a,b=half(60); [R(x,up(-2)+b+4,x+1,G+b,'#8a6448') for x in range(66+a+14,OUT+a,14)]; f(F&(Y<up(-2)+b+4),'#cfa67f'); R(66+a,up(-2)+b+4,OUT+a,up(-2)+b+5,'#75523a')
def post(x,d,y1=None): a=int(round(d/3.)); x+=d; y0,y1=F1+14+a,up(-2)+a; box3(x-4,y0,x+5,y1,*TRIM); box3(x-6,y1-14,x+7,y1,*TRIM); box3(x-6,y0,x+7,y0+7,*TRIM)
def porch_roof():
    F,T,E,V,d=bx(40,F1,OUT,F1+14,('#efe3c8','#8d5a4e','#cbbd9c','#fffdf0','#b9ab88'),60); P_=('#8d5a4e','#96645a','#84524a','#9d6c5e','#8a5650')
    for j in range(0,20,5):
        row=T&(d>j)&(d<=j+5); v=X+3*j+(7 if (j//5)%2 else 0); i=np.floor(v/15).astype(int); [f(row&((i*7+j)%5==q),c) for q,c in enumerate(P_)]; f(row&(np.mod(v+3*(d-j),15)<1.5),'#5c3833'); f(row&(d==j+1),'#5c3833'); f(row&(d==j+5),'#b98474')
    a,b=half(60); f(T&(d==1),'#c99a86'); f(rm(40+a,F1+b+5,OUT+a,F1+b+6),'#b9ab88'); f(E&(V==F1+b+5),'#a3977a')
def under_porch(): D,V=of(OUT); S.mul((X>=OUT-34)&(X<OUT+30)&(V>=F1+8)&(V<F1+34),(.74,.74,.82)); S.mul((X>=OUT-210)&(X<OUT-34)&(Y>=F1+10)&(V<F1+2)&False,(.8,.8,.8))
def bench():
    b0=up(-2); B=('#5f97a8','#a4cdd6','#3f6f82'); a=178; on_floor(178,262,b0,24,.72)
    for x in (178-13,262-15): box3(x,up(62),x+5,b0-4,'#4a7c8e','#7fb0be','#33596a')
    for h in (64,49): fr(166,up(h),250,up(h)+10,B,6)
    C=dict(m=B[0],l=B[1],d=B[2],dk=('#3f6f82','#4a7c8e','#2c4f5f')); legs(178,262,up(34),b0,C,24,3); slab(178,262,up(34),5,24,('#a4cdd6','#cfe8ec','#5f97a8','#33596a')); d=up(34)+4-Y
    for q in (2,5): f((d==q)&(X>=178+12-3*q)&(X<262+12-3*q),'#5f97a8')
def planter():
    y,b0=up(16),up(-2); foliage([(106,y-6,8),(116,y-11,10),(127,y-8,8)],.16,51,lo=1)
    for a,b,c in ((104,11,'#f6a8b6'),(113,19,'#fffdf0'),(121,15,'#ffdc86'),(129,12,'#f6a8b6'),(118,8,'#fffdf0')): e=em(a,y-b,2.8); f(grow(e),K); f(e,c); R(a-1,y-b-1,a+1,y-b+1,'#e8a23f')
    F,T,E,V,d=bx(100,y,134,b0,('#c4694c','#e2a07e','#8f4a3a','#f3b89a','#7d3f34'),24); a,b=half(24); f(T&(d>1)&(d<7)&(X>100+a+3-3*d)&(X<134+a-3-3*d),'#5b4032'); R(100+a,y+b+5,134+a,y+b+6,'#8f4a3a')
def downspout(x):
    y0,y1=F1-2,G-2; m=rm(x-4,y0,x+5,y1); stamp(m,'#5d7f8f'); R(x-3,y0,x-1,y1,'#a5c6cf'); R(x+3,y0,x+5,y1,'#3d5a68'); [stamp(rm(x-7,y,x+8,y+7),'#7f9fab') or R(x-7,y,x+8,y+1,'#cfe2e4') or R(x-7,y+6,x+8,y+7,'#3d5a68') for y in range(y0+22,y1-12,52)]
    m=poly((x-4,y1-8),(x+5,y1-8),(x-3,y1+3),(x-13,y1+1)); stamp(m,'#5d7f8f'); f(m&~np.roll(m,1,1),'#a5c6cf'); q=rm(x-7,y0-4,x+12,y0+5); stamp(q,'#7f9fab'); R(x-7,y0-4,x+12,y0-3,'#cfe2e4')
# ------------------------------------------------------------------ furniture, room by room, right to left
def shades(c,l,d,dd): return dict(m=c,l=l,d=d,dk=(dd,d,hx(dd)*.7))
MINT=('#8fc0b0','#c9e8dc','#639486','#e2f6ee','#4d7a6e'); HANDLE=('#dfe7e4','#ffffff','#7d8d90'); LID=('#59656c','#8d9aa0','#3f4b54','#262d36')
def fridge(fl):
    """The fridge, freezer on top, with a child's drawing and two magnets on its door."""
    x0,x1,y=1708,1766,fl-136; on_floor(x0,x1,fl); C=MINT[:3]; bx(x0,y,x1,fl,MINT); fr(x0+3,y+4,x1-3,y+40,C); fr(x0+3,y+44,x1-3,fl-5,C); fr(x0+7,y+16,x0+11,y+34,HANDLE); fr(x0+7,y+50,x0+11,y+78,HANDLE)
    fr(x0+24,y+56,x0+44,y+80,('#fffdf0','#ffffff','#cfc9b4')); a,b=half(30); X0,Y0=x0+a,y+b; f(em(X0+34,Y0+68,5),'#e8b23f'); R(X0+27,Y0+75,X0+42,Y0+78,'#6f9f5a'); f(em(X0+34,Y0+57,2),'#c9463c'); f(em(X0+48,Y0+20,2.2),'#4f82a8'); f(em(X0+42,Y0+26,2.2),'#e8b23f')
def pedal_bin(fl):
    x0,x1,y=1656,1676,fl-36; d=18; a,b=half(d); on_floor(x0,x1,fl,d); bx(x0+1,y+8,x1-1,fl,STEEL,d); R(x0+a+4,y+b+12,x0+a+6,fl+b-6,'#eef4f1'); fr(x0+5,fl-4,x1-5,fl+1,('#4b5560','#7d8a94','#262d36'),d+6); slab(x0-1,x1+1,y,8,d+2,LID)
def counter(fl):
    x0,x1,y=1504,1610,fl-66; on_floor(x0,x1,fl); C=GREEN; bx(x0,y+6,x1,fl,C); a,b=half(30); R(x0+a+2,fl+b-6,x1+a-2,fl+b,C[4])
    # the dishwasher, then two cupboard doors under the sink
    fr(x0+5,y+11,x0+43,fl-6,('#c6d0d0','#f4f8f6','#8a9a9e')); R(x0+a+5,y+b+20,x0+a+43,y+b+21,'#8a9a9e'); fr(x0+10,y+23,x0+38,y+26,('#8a9a9e','#ffffff','#59656c')); [f(em(x0+a+k,y+b+15.5,1.4),c) for k,c in ((30,'#8dba5c'),(35,'#59656c'))]
    for p,q,k in ((x0+47,x0+74,q_:=x0+a+70),(x0+77,x1-4,x0+a+81)): panel(p,y+12,q,fl-8,(C[0],C[1],C[4])); knob(k,y+28+b)
    slab(x0-3,x1+3,y,6,30,PINET,seed=3); d=y+b-Y; q=(d>2)&(d<9)&(X>=x0+a+52-3*d)&(X<x0+a+82-3*d); f(ring(q)&(d>1)&(d<10),K); f(q,'#8fa1a7'); f(q&(d<8),'#59707a'); f(q&(d<4),'#7d9094')
    X0=x0+58
    for m in (rm(X0,y-20,X0+3,y-4),rm(X0,y-20,X0+13,y-17),rm(X0+10,y-20,X0+13,y-12)): f(grow(m),K)
    R(X0,y-20,X0+3,y-4,'#c4cfcc'); R(X0,y-20,X0+1,y-4,'#ffffff'); R(X0,y-20,X0+13,y-17,'#eef4f1'); R(X0+10,y-17,X0+13,y-12,'#a9b9bd')
def brackets_(x0,x1,y,c=WALN):
    for x in (x0+16,x1-6): m=poly((x,y+7),(x+7,y+7),(x+1,y+22),(x-4,y+20)); stamp(m,c[0]); f(m&(X<x),c[1])
def spices(fl): brackets_(1546,1614,fl-116); slab(1546,1614,fl-116,5,22,WALNT,seed=4)
def jars(fl):
    for i,c in enumerate(('#d9893f','#8dba5c','#b8433c','#e8c65a','#7a5138','#6f8f5a')):
        x=1540+i*7; h=12 if i%3 else 14; y=fl-120; m=rm(x,y-h,x+6,y); f(ring(m)&(Y<y),K); f(m,c); R(x,y-h,x+1,y,'#fdf3dc'); R(x,y-h,x+6,y-h+3,'#e8dfc8'); R(x+1,y-6,x+5,y-3,'#fdf3dc')
def chair(x0,x1,y,fl,back,c,seat):
    """A dining chair seen from its side. back: which end the chair's back is on."""
    on_floor(x0,x1,fl,24); xb=x0+2 if back<0 else x1-4; lt=(c['m'],c['l'],c['d'])
    def bk():
        for q in (39,27,15): m=poly((xb-9,y-q-3),(xb+10,y-q+3),(xb+10,y-q+10),(xb-9,y-q+4)); stamp(m,c['m']); f(m&~np.roll(m,1,0),c['l'])
        box3(xb-11,y-44,xb-7,y-3,*lt)
    bk(); legs(x0,x1,y,fl,c,24,3); slab(x0,x1,y,5,24,seat); box3(xb+8,y-37,xb+13,y+4,*lt); nearer(rm(xb+7,y-38,xb+14,y+5))
def dining(fl):
    C=shades(WALN[0],WALN[1],WALN[2],'#5f3b2b'); ST=('#d8a24a','#f6d58e','#a8762a','#7a5420')
    chair(1368,1394,fl-34,fl,1,C,ST); on_floor(1208,1346,fl,24,.72); legs(1208,1346,fl-50,fl,C,24,8); slab(1208,1346,fl-50,6,24,WALNT,seed=6); grain(1216,fl-51,1346,fl-47,14,('#9a6848','#dcae84'),4); chair(1160,1186,fl-34,fl,-1,C,ST)
def sideboard(fl):
    x0,x1,y=1064,1130,fl-72; on_floor(x0,x1,fl,28); a,b=half(28); F=bx(x0+1,y+5,x1-1,fl,WALN,28)[0]; m=(x0+x1)//2
    for p,q,k in ((x0+5,m-1,m+a-6),(m+1,x1-5,m+a+6)): fr(p,y+10,q,y+22,(WALN[0],WALN[1],WALN[4]),28); knob((p+q)//2+a,y+16+b,1.8); panel(p,y+25,q,fl-6,(WALN[0],WALN[1],WALN[4]),28); knob(k,y+44+b,1.8)
    slab(x0,x1,y,5,28,WALNT,seed=5)
def china(fl):
    x0,x1,y=960,1022,fl-108; on_floor(x0,x1,fl,28); a,b=half(28); C=NAVY; bx(x0+1,y+5,x1-1,fl,C,28); g=rm(x0+a+6,y+b+11,x1+a-6,y+b+58); f(ring(g),K); f(g,'#22384a'); m=(x0+x1)//2+a
    for q in (34,57):
        R(x0+a+6,y+b+q,x1+a-6,y+b+q+2,C[1])
        if q==34: [(f(grow(em(x,y+b+q-8,7))&g,K),f(em(x,y+b+q-8,7),'#f6f1e4'),f(em(x,y+b+q-8,5)&~em(x,y+b+q-8,3.6),'#4f9a92')) for x in (x0+a+16,x0+a+46)]
        else:
            for x,c in ((x0+a+11,'#e8b23f'),(x0+a+38,'#e8b23f')): n=poly((x,y+b+q-7),(x+13,y+b+q-7),(x+10,y+b+q),(x+3,y+b+q)); f(ring(n)&g,K); f(n,'#f6f1e4'); f(n&(Y<y+b+q-5),c)
    for x in (m-1,): box3(x-1,y+b+10,x+3,y+b+59,C[0],C[1],C[4])
    u=(X-x0)+(Y-y)*.8; S.mix(g&(np.mod(u,44)>10)&(np.mod(u,44)<17),'#e9fbfb',.26); S.mix(g&(np.mod(u,44)>21)&(np.mod(u,44)<24),'#e9fbfb',.30); [knob(k,y+b+38,1.7) for k in (m-5,m+7)]
    for p,q,k in ((x0+5,(x0+x1)//2-1,m-5),((x0+x1)//2+1,x1-5,m+6)): panel(p,y+63,q,fl-6,(C[0],C[1],C[4]),28); knob(k,y+79+b,1.7)
    slab(x0,x1,y,5,28,two(C),seed=5)
def pendant():
    x,t=1288,up(CEIL)+10; y=up(188); R(x-1,t+8,x+2,y-6,K); R(x,t+8,x+1,y-6,'#8a6a4a'); m=poly((x-6,y-6),(x+7,y-6),(x+27,y+10),(x-26,y+10)); stamp(m,'#4f9a92'); f(m&(X<x-4),'#8fcfc0'); f(m&(X>x+13),'#2f6f6c'); e=em(x+.5,y+10,26.5,4.4); f(grow(e),K); f(e,'#ffe9a8'); f(em(x+.5,y+11,12,2.6),'#fffbe6'); f(rm(x-7,y-8,x+8,y-5),'#e8b95c')
def side_table(x0,x1,y,fl,seed): on_floor(x0,x1,fl,24); legs(x0,x1,y,fl,WD,24,9); fr(x0+7,y+6,x1-7,y+13,(WD['m'],WD['l'],WD['d']),24); knob((x0+x1)//2+12,y+13,1.7); slab(x0,x1,y,5,24,OAKT,seed=seed)
def sofa(fl):
    """The two-seat sofa, as solid shapes (solid3.py), so its layers always sit in the right order."""
    y0=fl+5.; dp=10.; AL,AR=694.5,784.5; q0,q1=AL+7,AR-7; mid=(q0+q1)/2.; pal=('#123b40','#1d5a5e','#26757a','#2f9191','#62bdb2','#a4e3d3'); cd=pal[0]
    back=Z.box(692,796,7.,dp,6,71.5,5); c1,c2=Z.box(q0+.5,mid-.3,4.4,7.6,31,62,6),Z.box(mid+.3,q1-.5,4.4,7.6,31,62,6)
    def cushion(cx,ch): 
        def g(x,z,h): u,v=(x-cx)/12.,(h-ch)/11.5; p=1+.17*(np.abs(u)**2+np.abs(v)**2-1.5); u,v=u/p,v/p; t=np.sqrt(np.clip((1-u*u)*(1-v*v),0,None)); return np.where((np.abs(u)<1)&(np.abs(v)<1)&(np.abs(x-cx)<15)&(np.abs(h-ch)<15),np.abs(z-(15.5+(h-ch)*.10))-1.2-5*t,9.)
        return g
    parts=[('back',back),('c1',c1),('c2',c2),('pil',cushion(715,46)),('s1',Z.box(q0+.4,mid-.2,.6,7.2,19,35,3)),('s2',Z.box(mid+.2,q1-.4,.6,7.2,19,35,3)),('base',Z.box(q0-1,q1+1,1.,9.6,6,19.5,1.)),('pL',Z.box(AL-7,AL+7,.2,dp,6,42,1.5)),('pR',Z.box(AR-7,AR+7,.2,dp,6,42,1.5)),('aL',Z.roll(AL,42,8,0,dp)),('aR',Z.roll(AR,42,8,0,dp))]+[('ft%d%d'%(i,k),Z.box(x-2.6,x+2.6,d,d+1.1,.2,7,1.)) for i,x in enumerate((AL,AR)) for k,d in enumerate((.5,dp-1.6)) if (i,k)!=(1,1)]
    v=Z.look(parts,y0,AL-12,AR+14,74,dp); p=v['part']; x,h,d=v['x'],v['h'],v['d']; q=v['all']&(d<dp/2)&~(p['back']|p['c1']|p['c2']|p['pil']); nearer(q|(ring(v['all'])&grow(q))); nx,nz,nh=v['n']; fr_=nz<-.75; on_floor(676,776,fl,30); f(ring(v['all']),K); t=Z.tone(v,5.2,3.05,1.05,1.7); Z.paint(v['all'],t,pal); Z.seams(v,cd)
    for n in ('s1','s2'): f(p[n]&(nh>.55)&(nh<.86)&(nz<0),pal[5])
    for bx_ in ((q0+mid)/2,(q1+mid)/2):
        for n in ('c1','c2'): f(p[n]&fr_&(np.hypot(x-bx_,h-49)<1.8),cd)
    f(p['base']&fr_&(h<8),cd)
    for n,a in (('L',AL),('R',AR)): r_=np.hypot(x-a,h-42); q=p['a'+n]&fr_; f(q,'#47a7a2'); f(q&(r_>=5)&(r_<6),cd); f(q&(r_<2.4),'#e8b46a'); q=p['p'+n]&fr_; f(q&(x<a-4.6),pal[4]); f(q&(x>a+4.8),pal[2]); f(q&(h<8),cd)
    [Z.paint(p[n],t,(WD['d'],WD['d'],'#8a5c42',WD['m'],WD['l'],WD['h'])) for n in p if n.startswith('ft')]
    q=p['pil']; a=(x-715)*.75-(h-46); [f(q&(a<k),c) for k,c in ((99,'#8f4a38'),(13,'#b5654a'),(7,'#d08163'),(-7,'#e59a7a'),(-14,'#f8c3a6'))]; f(ring(q),'#5e2f24'); e=np.maximum(np.abs(x-715)/12.,np.abs(h-46)/11.5); f(q&(e>.78)&(e<.87),'#f8c3a6')
def bookcase(fl):
    x0,x1,y=384,440,fl-126; on_floor(x0,x1,fl,24); a,b=half(24); F=bx(x0+1,y+5,x1-1,fl,WALN,24)[0]; PR.OFFSET=0
    for i,q in enumerate((33,62,90,117)): m=rm(x0+a+6,y+b+q-23,x1+a-6,y+b+q+1); f(ring(m),K); f(m,'#3d241a'); f(m&(Y<y+b+q-19),'#2a1812'); PR.books(x0+a+7,y+b+q+1,rowof(x1-x0-(14 if i%2 else 26),20,41+i)); (PR.pile(x1+a-19,y+b+q+1,((12,0,'gold'),(10,1,'teal'))) if i%2==0 else None); R(x0+a+5,y+b+q+1,x1+a-5,y+b+q+3,WALN[3])
    slab(x0,x1,y,5,24,WALNT,seed=5)
CARPET=('#d8c3a5','#f1e3cb','#ab9478','#f8eedc','#9a8268'); SISAL=('#a9824f','#d9b377','#ecd09a','#e0bd84','#cfa56a','#b58a55','#93703f')
def sisal(x,y0,y1,w=16):
    """A post wound with rope. x is its middle."""
    x0=x-w//2; m=rm(x0,y0,x0+w,y1); f(ring(m),K); [f(m&(((X-x0+.5)/w*7).astype(int)==i),c) for i,c in enumerate(SISAL)]; t=np.mod(Y+np.floor((X-x0)/6.),4); f(m&(t==0),'#8a6538'); f(m&(t==1)&(X<x0+11),'#f6e2b4'); S.mul(m&(Y<y0+10),(.72,.70,.78))
def cat_tower(fl):
    """A carpeted hideaway, a rope post to a perch as high as the window ledge, and a second post to a bed above the bookcase."""
    x0,x1=348,384; bx(x0,fl-38,x1,fl,CARPET,24); cx,cy=x1-6,fl-13; q=em(cx,cy,11.5,11.5); g=grow(grow(q)); f(g,'#2f8f8f'); f(ring(g),K); f(grow(q),K); f(q,'#4a3640'); f(q&(Y<cy-3),'#33242e'); f(q&em(cx,cy+11,13,6),'#e0b354'); f(q&em(cx,cy+13,12,6),'#c79a50')
    sisal(362,fl-104,fl-36); bx(x0,fl-108,x1,fl-101,TEAL,24)
    sisal(376,fl-144,fl-107); bx(364,fl-150,393,fl-142,CARPET,24); q=em(379,fl-150,12,3); f(ring(q),'#ab9478'); f(q,'#e0b354'); f(q&(Y>fl-150),'#f8dc92')
    x=x1+9; R(x,fl-97,x+1,fl-84,'#6a4431'); e=em(x+.5,fl-82,4.6); f(grow(e),K); f(e,'#e0b354'); f(em(x-.6,fl-83.2,2),'#fff0bd')
def bedroom(fl):
    x0,x1,y=720,808,fl-132; on_floor(x0,x1,fl); bx(x0+1,y+6,x1-1,fl,PINE); a,b=half(30); m=(x0+x1)//2
    for p,q in ((x0+6,m-1),(m+1,x1-6)): panel(p,y+12,q,y+62,(PINE[0],PINE[1],PINE[4])); panel(p,y+64,q,fl-26,(PINE[0],PINE[1],PINE[4]))
    fr(x0+6,fl-22,x1-6,fl-7,(PINE[0],PINE[1],PINE[4])); [knob(k,fl-15+b,2) for k in (x0+a+24,x1+a-24)]; [knob(m+a+k,y+70+b,2) for k in (-6,6)]; R(x0+a+3,fl+b-4,x1+a-3,fl+b,PINE[4]); slab(x0,x1,y,7,30,PINET,seed=2)
def fig(fl):
    """A tall fiddle leaf fig: three thin trunks in one pale pot, and big leaves from knee height to the top. The cat climbs the middle trunk."""
    a_,b_=half(24); x,fl=648+a_,fl+b_; y=fl-30; fl-=4; r=random.Random(8); G_=(('#3f7a48','#79ad57','#245240'),('#356b45','#64994f','#1f493b'),('#4f8c4b','#92c066','#2c5f43')); BARK=('#8f6547','#c39468','#5f402f')
    S.mul(em(x+4,fl+2,25,4.5),(.64,.62,.70))
    trunks=[[(x+a+(top-a)*t+1.6*math.sin(t*7+a),y+2-(h-30)*t) for t in np.linspace(0,1,14)] for a,top,h in ((-8,-13,150),(8,11,181),(0,-1,168))]
    def leaf(a,b,ang,n,w,c,dead=False):
        """One leaf: narrow at its stalk, broad and round at its end, with a pale middle vein. ang: 0 points right, 90 up."""
        ca,sa=math.cos(math.radians(ang)),-math.sin(math.radians(ang)); u=((X+.5-a)*ca+(Y+.5-b)*sa)/n; v=(X+.5-a)*-sa+(Y+.5-b)*ca; v=v+np.clip(u,0,1)**2*(2.2 if ca>0 else -2.2)*-1
        half_=w*np.sqrt(np.clip(u*(1-u),0,None))*(1.25+.75*np.clip(u,0,1))*(1-.16*np.exp(-((u-.42)/.13)**2)); m=(u>0)&(u<1)&(np.abs(v)<half_)
        f(grow(m),'#17353a'); f(m,c[0]); up_=(v<0) if ca>0 else (v>0); f(m&up_,c[1]); f(m&~up_&(np.abs(v)>half_*.62),c[2]); f(m&(np.abs(v)<.55)&(u<.9),'#cfe08e'); f(m&up_&(np.mod(u*n,5)<1)&(np.abs(v)>1.2),c[0])
    def trunk(q):
        for i,(p0,p1) in enumerate(zip(q,q[1:])):
            w=2 if i<8 else 1; m=poly((p0[0]-w,p0[1]+1),(p0[0]+w,p0[1]+1),(p1[0]+w,p1[1]),(p1[0]-w,p1[1])); f(grow(m)&~TR,K); f(m,BARK[0]); f(m&(X<(p0[0]+p1[0])/2.-.6),BARK[1]); f(m&(X>(p0[0]+p1[0])/2.+1),BARK[2]); TR[m]=True
    TR=np.zeros((H,W),bool); L_=[]
    for k,q in enumerate(trunks):
        for i in range((3,2,4)[k],13):
            for s in (((-1,1)[k],) if k<2 and i%2 else (-1 if (i//2+k)%2 else 1,) if i%2==0 and (k<2 or i%4==0) else ()):
                n=r.randint(22,27) if i<11 else r.randint(17,21); L_.append((k,q[i][0],q[i][1],(r.randint(-4,30) if i<11 else r.randint(28,55)),s,n,n*r.uniform(.38,.45),r.choice(G_)))
        L_.append((k,q[-1][0],q[-1][1]+2,r.randint(80,98),1,18,8,G_[2]))
    draw=lambda l:leaf(l[1],l[2],l[3] if l[4]>0 else 180-l[3],l[5],l[6],l[7])
    far=[l for i,l in enumerate(L_) if i%3==0]; close=[l for i,l in enumerate(L_) if i%3]
    [draw((*l[:7],G_[1])) for l in far]; [trunk(q) for q in trunks]; [draw(l) for l in sorted(close,key=lambda l:l[2])]
    # the pot: round, a little narrower at the foot, with soil inside the rim
    t=np.clip((Y-y)/(fl+3.-y),0,1); hw=17.5-4.5*t**2; m=(np.abs(X+.5-x)<hw)&(Y>=y)&(Y<fl+1)|em(x,fl,13.,3.4); rim=em(x,y,17.5,4.4); f(grow(m|rim),K); u=(X+.5-x)/hw
    [f(m&(u>=k),c) for k,c in ((-2,'#e9e6df'),(-.72,'#ffffff'),(-.35,'#ece9e3'),(.12,'#d8d5d3'),(.5,'#bcbbc0'),(.8,'#a09fa9'))]; f(rim,'#fffdf6'); s_=em(x,y+.4,14.6,2.9); f(s_,'#4a342b'); f(s_&(Y>y+1),'#6a4a3a')
    [f(rm(int(q[0][0])-2,y-5,int(q[0][0])+2,y+2),BARK[0]) or f(rm(int(q[0][0])-2,y-5,int(q[0][0])-1,y+2),BARK[1]) for q in trunks]
def bed(fl):
    x0,x1,y=434,536,fl-45; a,b=half(30); on_floor(424,546,fl); C=PINE; near_half(bx(536,fl-88,546,fl,C),536)
    bx(x0,y+24,x1,fl-9,C); Q_=('#4f9a92','#74bdb0','#33706c','#b5e3d4','#2a5f5d'); B=F,T,E,V,d=bx(x0,y,x1,y+26,Q_); near_half(B,x0); nearer(rm(x0+a,y+26,x1+a,fl-9+b+1)); u=X+3*d
    # a quilt of plain squares, laid the way the bed runs
    k=np.floor((u-x0-a)/13.).astype(int); c4=('#74bdb0','#f0dfba','#8fb8d0','#e8c678'); j=np.floor((d-1)/5.).astype(int); end=x1+a-36
    for i,c in enumerate(c4): f(T&((k+2*j)%4==i),c); f(F&((k_f:=np.floor((X-x0-a)/13.).astype(int))%4==(i+2)%4)&(Y<y+b+13),hx(c)*.92); f(F&((k_f+1)%4==i)&(Y>=y+b+13),hx(c)*.86)
    f(T&(np.mod(u-x0-a,13)<1),'#3f7f78'); f(T&(d==6),'#3f7f78'); f(F&(np.mod(X-x0-a,13)==0),'#3f7f78'); f(F&(Y==y+b+13),'#3f7f78'); f(F&(Y>=y+b+23),'#3f7f78'); f(T&(d==1),'#fffaf0')
    q=T&(u>=end-12); f(q,'#fffaf0'); f(F&(X>=end-12),'#ece4d0'); f(F&(X==end-12)|(T&(np.abs(u-end+12)<1.5)),'#a9a290'); q=T&(u>=end+3)&(u<x1+a-3)&(d>1)&(d<9); f(ring(q)&T,K); f(q,'#ffffff'); f(q&(d>6),'#dfe4ea')
    near_half(bx(424,fl-58,434,fl,C),424)
def dresser(fl):
    x0,x1,y=356,396,fl-42; on_floor(x0,x1,fl,24); a,b=half(24); bx(x0+1,y+4,x1-1,fl,WHITE,24)
    for q in (0,17): panel(x0+5,y+8+q,x1-5,y+23+q,('#ecebe0','#ffffff','#a5aaa4'),24); [knob(k,y+15+q+b,1.8) for k in (x0+a+12,x1+a-12)]
    slab(x0,x1,y,5,24,PINET,seed=3)
def kids(fl):
    # the closet
    x0,x1,y=1302,1390,fl-132; on_floor(x0,x1,fl,28); a,b=half(28); C=('#6f9fcb','#a9cbe8','#4d79a5','#d0e4f4','#406892'); bx(x0+1,y+6,x1-1,fl,C,28); m=(x0+x1)//2
    for p,q in ((x0+6,m-1),(m+1,x1-6)): panel(p,y+13,q,fl-9,(C[0],C[1],C[4]),28); [R(p+a+7,z,q+a-7,z+2,C[2]) or R(p+a+7,z+2,q+a-7,z+3,C[1]) for z in range(y+30,y+70,7)]
    [knob(m+a+k,y+84+b,2) for k in (-6,6)]; R(x0+a+3,fl+b-5,x1+a-3,fl+b,C[4]); slab(x0,x1,y,6,28,two(C),seed=2)
def bookshelf(fl): brackets_(1208,1268,fl-138,CORALB); slab(1208,1268,fl-138,5,22,two(CORALB),seed=4)
def bunk(fl):
    x0,x1,y=1048,1178,fl-112; a,b=half(30); low=fl-32; on_floor(x0,x1,fl); pn=(PINE[0],PINE[3],PINE[4]); dk=('#a3764a','#c69560','#7a5534')
    for x in (x0-13,x1-20): box3(x,y-22,x+6,fl-6,*dk)
    for q in (20,9): box3(x0-12,y-5-q,x1-15,y-5-q+5,'#b98754','#dcb27c','#8a5f3a')
    def one(y,c,seed):
        F,T,E,V,d=bx(x0,y,x1,y+16,c); f(F&(Y>=y+b+9),PINE[0]); f(F&(Y==y+b+9),K); f(F&(Y==y+b+10),PINE[3]); f(F&(Y>=y+b+14),PINE[4]); f(E&(V>=y+b+9),'#8a5f3a'); u=X+3*d; e=x1+a
        q=T&(u>=e-44); f(q,'#fffaf0'); f(rm(e-44,y+b+1,e-2,y+b+9),'#ece4d0'); f(T&(np.abs(u-e+44)<1.5),c[2]); q=T&(u>=e-34)&(u<e-4)&(d>1)&(d<9); f(ring(q)&T,K); f(q,'#ffffff'); f(q&(d>6),'#dcd8c6')
        for i,x in enumerate(range(x0+a+8,e-50,16)): f(T&(((u-x)/3.)**2+((d-3-(i%2)*4)/1.2)**2<1),c[3]); R(x,y+b+3+(i%2)*2,x+3,y+b+5+(i%2)*2,c[3])
    one(low,('#e0a23f','#f0bf5e','#b07a2a','#fff0c0','#94692a'),1); one(y,('#5f8f74','#82b592','#44705a','#e4f3d8','#375c4a'),2)
    for x in (x0+12,x1+9): box3(x,y+5,x+6,fl+5,*pn)
    [box3(x0+q,y+5,x0+q+5,fl+5,*pn) for q in (27,56)]; [box3(x0+31,q,x0+57,q+5,*pn) for q in range(y+24,fl,16)]
def teddy(fl):
    x,y=1240,fl+3; c,l,d='#b98a5e','#e0b586','#8a603c'
    for dx,dy,a_,b_ in ((-7,-44,3.6,3.6),(8,-44,3.6,3.6),(-12,-21,4,7),(13,-21,4,7),(.5,-15,11,12.5),(-8,-4,6,4.6),(9,-4,6,4.6),(.5,-36,9.4,8.6)): e=em(x+dx,y+dy,a_,b_); f(grow(e),K); f(e,c); f(em(x+dx-a_*.25,y+dy-b_*.3,a_*.55,b_*.5),l)
    f(em(x+.5,y-14,6,7.5),l); f(em(x+.5,y-33,4.4,3.4),'#f3d3a4'); R(x-1,y-36,x+2,y-34,K); [R(x+q,y-39,x+q+2,y-37,K) for q in (-4,4)]; m=poly((x-6,y-29),(x+.5,y-26),(x+7,y-29),(x+7,y-23),(x+.5,y-26),(x-6,y-23)); f(ring(m),K); f(m,'#4f82a8')
def toychest(fl):
    x0,x1,y=952,998,fl-34; on_floor(x0,x1,fl,28); a,b=half(28); bx(x0+1,y+4,x1-1,fl,CORALB,28); fr(x0+5,y+10,x1-5,fl-5,(CORALB[0],CORALB[1],CORALB[4]),28); X0,Y0=x0+a+23,y+b+21
    e=em(X0-3,Y0,7.5,4.6)|poly((X0+3,Y0),(X0+10,Y0-5),(X0+10,Y0+5)); f(grow(e),CORALB[4]); f(e,'#fdf0d2'); f(em(X0-7,Y0-1,1),K); slab(x0,x1,y,5,28,('#f3b597','#ffd9c2','#d08163','#8c4c3a'),seed=3)
# ------------------------------------------------------------------ the stairs: up to a landing, then back over themselves on the far side
RISER=('#e6e0d6','#d9a472','#b5adab','#fffdf6','#a59c98')
def stairs():
    bx(TURN,up(LAND),END,F0,RISER,60); a,b=half(60); [panel(p,up(LAND)+12,p+38,F0-14,('#ded7cd','#fbf7ee','#a59c98'),60) for p in (TURN+6,TURN+48)]; slab(TURN-2,END,up(LAND),5,60,OAKT,seed=0); shelf(TURN-2,END,up(LAND)+b,5,20,*OAKT)
    for i in range(1,N_):          # the second flight: the far half of the staircase. Its last step is the floor upstairs
        x0,x1=TURN-i*TREAD,TURN-(i-1)*TREAD; y=up(LAND+i*STEP); bx(x0-15,y-5,x1-15,y+2,RISER,30); slab(x0-17,x1-15,y-5,4,30,OAKT)
    b1,b0=up(LAND)+12,up(LAND+N_*STEP)+16; q=poly((TURN,b1),(FOOT,b0),(FOOT-30,b0-10),(TURN-30,b1-10)); stamp(q,'#a59c98')          # the sloping underside
    q=poly((TURN,up(LAND)-20),(TURN,up(LAND)+12),(FOOT,up(LAND+N_*STEP)+16),(FOOT,up(LAND+N_*STEP)-6)); stamp(q,'#ded7cd'); f(q&~np.roll(q,1,0)&~np.roll(q,2,0),'#fffdf6'); f(q&~np.roll(q,-3,0),'#a59c98')
    def rail(xa,ya,xb,yb,n,h=42):
        for i in range(n+1): t=(i+.5)/(n+1); x=int(xa+(xb-xa)*t); y=int(ya+(yb-ya)*t); box3(x,y-h,x+3,y,'#efe9dd','#ffffff','#b5adab')
        m=poly((xa,ya-h-4),(xb,yb-h-4),(xb,yb-h+3),(xa,ya-h+3)); stamp(m,WALN[0]); f(m&~np.roll(m,1,0),WALN[3])
    def newel(x,y,h): box3(x-4,y-h,x+5,y,'#efe9dd','#ffffff','#b5adab'); box3(x-6,y-h-5,x+7,y-h,WALN[0],WALN[3],WALN[4])
    rail(TURN-2,up(LAND)-20,FOOT+18,up(LAND+N_*STEP)+5,11); newel(TURN+3,up(LAND)-1,60)
    for i in range(N_,0,-1): x0,x1=FOOT+(i-1)*TREAD,FOOT+i*TREAD; y=up(i*STEP); bx(x0+15,y+5,x1+15,F0+5,RISER,30); slab(x0+13,x1+15,y+5,4,30,OAKT)
    # the closed side of the first flight, in one piece, with one panel that follows the steps
    fy=F0+10; m=np.zeros((H,W),bool)
    for i in range(1,N_+1): m|=rm(FOOT+(i-1)*TREAD+30,up(i*STEP)+15,FOOT+i*TREAD+30,fy)
    f(m,RISER[0]); f(m&(Y<fy-1)&~np.roll(m,1,0)&~np.roll(m,2,0),'#b5adab'); q=poly((FOOT+72,fy-7),(TURN+22,up(LAND)+44),(TURN+22,fy-7)); f(ring(q),'#a59c98'); f(q,'#d9d2c8'); f(q&~np.roll(q,-1,0),'#fffdf6')
    newel(TURN+26,up(LAND)+11,58); rail(FOOT+34,up(STEP)+9,TURN+24,up(LAND)+11,13); newel(FOOT+33,F0+9,62)
def gate(x,fl):
    """A child gate: bars in a frame, from the back of the opening to the front. Returns its near half, which goes over the cat."""
    y0=fl-78; at=lambda k:(x+4-18+k*6,-6+k*2); n=np.zeros((H,W),bool); L=('#f6efdd','#ffffff','#b7ab92')
    for k in range(7):
        a,d=at(k); w=2 if k%6==0 else 1; box3(a-w+1,y0+d,a+w+1,fl+d,*L)
        if k>=3: n|=rm(a-w,y0+d-1,a+w+2,fl+d+1)
    for y in (y0,fl-7):
        for k in range(36): a=x-14+k; d=int(np.floor((k-18)/3.)); R(a,y+d-1,a+1,y+d+4,K); R(a,y+d,a+1,y+d+3,L[0]); R(a,y+d,a+1,y+d+1,L[1])
        if True: n|=(X>=x+4)&(X<=x+22)&(Y>=y+np.floor((X-x-4)/3.)-1)&(Y<y+np.floor((X-x-4)/3.)+5)
    e=rm(x+17,y0+9,x+23,y0+17); stamp(e,'#4f82a8'); n|=grow(e); front(n)
# ------------------------------------------------------------------ the sawn edges
CUTS=np.zeros((H,W),bool)
def cutm(x0,y0,x1,y1): m=rm(x0,y0,x1,y1); CUTS[m]=True; return m
def cut_floor(x0,x1,y0,y1,top):
    """A floor sawn through: the boards, the ends of the beams, and plaster underneath."""
    m=cutm(x0,y0,x1,y1); f(m,'#6a4a3a')
    for x in range(int(x0)-10,int(x1),46): b=rm(x,y0+4,x+17,y1-5)&m; f(b,'#b98a5e'); f(b&(X==x),'#d9b080'); f(b&(X>=x+15),'#8d6240'); f(b&((X+2*Y)%11==0),'#a3764c'); f(ring(b)&m,K)
    f(m&(Y<y0+4),top[0]); f(m&(Y==y0),top[1]); f(m&(Y==y0+4),K); f(m&(Y>=y1-5),'#f1e4c6'); f(m&(Y==y1-6),K); f(m&(Y==y1-1),'#b9a983')
def cut_wall(x,h1,h0):
    x0,x1,y0,y1=x+30,x+48,up(h1)+10,up(h0)+10; m=cutm(x0,y0,x1,y1); f(m,'#b98a5e'); f(m&(Y%9==0),'#8d6240'); f(m&((X+2*Y)%11==0),'#d2a676'); R(x0,y0,x0+4,y1,'#f1e4c6'); R(x0,y0,x0+1,y1,'#fffaf0'); R(x0+4,y0,x0+5,y1,'#a08c70'); R(x1-4,y0,x1,y1,'#f1e4c6'); R(x1-1,y0,x1,y1,'#c9b896'); R(x1-5,y0,x1-4,y1,'#a08c70')
def reveal(x,h1,h0,glass=None):
    """The opening in a cut wall: you see the lining on its far side. glass: the half where the sashes are, seen from their edge."""
    m=rm(x+30,up(h1)+10,x+48,up(h0)+10); f(m,'#ead9b4'); f(m&(X<x+33),'#cbbb98'); f(m&(X>=x+45),'#fffaf0'); S.mul(m&(Y<up(h1)+18),(.76,.74,.80)); f(rm(x+29,up(h1)+10,x+30,up(h0)+10)|rm(x+48,up(h1)+10,x+49,up(h0)+10),K)
    if glass:
        a,b=glass; y0,y1=up(a)+10,up(b)+10
        for q in (x+34,x+41): g=rm(q,y0,q+4,y1); f(ring(g)&m,K); f(g,'#8cc6d6'); R(q,y0,q+1,y1,'#d3f0f2'); R(q,y0,q+4,y0+5,TRIM[0]); R(q,y1-5,q+4,y1,TRIM[0])
        front(rm(x+29,y0,x+49,y1))
def near(x,h1,h0): front(side(x,0,30,h1,h0))
def thin_sill(x,h): slab(x-2,x+28,up(h),3,54,(TRIM[1],'#ffffff',TRIM[0],TRIM[2]))
def main():
    outside(); soil(); long_side()
    for h in (0,U_):
        side_window(-193,-142,h,0); side_window(-107,-56,h,0)
    LW,BW='#d0b887','#c9c0a8'; side_window(-21,30,0,1,LW); side_window(-21,30,U_,2,BW)
    wood='#a07a62'
    # upstairs hall and the stairwell are one space
    stairwell=(X+3*(F1+10-Y)*-1>=0)&False
    a=room(HALL-24,END,0,TOP,paper_hall,lambda M:boards(M,F0,3),sc_hall,'#a59db2',wood,lambda M:rug(1886,F0,42,((1,'#e6d6ac'),(.88,'#4f7f8f'),(.55,'#e6d6ac'),(.45,'#d08163')),M)); hallg=a
    edge=(X<=FOOT+30-3*(F1+10-Y))|(Y<F1-10); ur=rm(MID+48,up(TOP)+10,FOOT+31,F1+10)&edge&((X<FOOT-30)|(Y>=F1-10))
    def uphall(): paper_hall(MID,FOOT+60,up(TOP)+10,F1); fm=rm(MID,F1-10,FOOT+40,F1+10); boards(fm,F1,8); foot(MID,FOOT+40,F1); keep=im.copy(); sc_up(F1)
    layer(uphall,ur); fm=ur&(Y>=F1-10); Q.push(ur&~fm,'#a59db2',P[2]+.06,P[3],.86); Q.push(fm,wood,.80,.94,.9,0); box3(FOOT-36,F1-95,FOOT-29,F1-10,'#cfc9c2','#e2ddd5','#a09a98'); f(ln(FOOT-30,F1-11,FOOT+30,F1+9),K)
    crown(HALL-20,FOOT+20,up(CEIL)+10,'#e4dfd0','#f3f0e6','#bdb8a8')
    crisp(stairs,a|ur); gate(GATE,F1); gate(GATE,F0)
    front((X>=GATE+34)&(X<END+31)&(Y>up(LAND+N_*STEP+50))&(Y<F0+10)&(X>FOOT+26))
    # kitchen
    r=room(MID-24,HALL,0,CEIL,paper_kitchen,lambda M:checks(M,F0),sc_kitchen,'#a9b3b0','#a3adab',None,doorhole(HALL,F0)); archway(HALL,F0,r); fl=F0
    set_back(lambda:fridge(fl),r); set_back(lambda:pedal_bin(fl),r,18); set_back(lambda:counter(fl),r); set_back(lambda:spices(fl),r,22,3,6); PR.soft(lambda:jars(fl),'#a9b3b0',.90,.94,2,1,.3)
    # dining room
    r=room(DINE-24,MID,0,CEIL,paper_dining,lambda M:boards(M,F0,7),sc_dining,'#93a69a',wood,lambda M:rug(1268,F0,132,((1,'#e6d6ac'),(.93,'#6f4f6f'),(.74,'#e6d6ac'),(.69,'#8f6f8f'),(.40,'#e6d6ac'),(.35,'#6f4f6f')),M),doorhole(MID,F0)); archway(MID,F0,r)
    crisp(pendant,r,4,5,.3); [S.mix(em(1288,up(176),a_,a_*.6)&r,'#fff0b8',.07) for a_ in (34,52,74)]
    set_back(lambda:dining(fl),r,24); set_back(lambda:sideboard(fl),r,28); set_back(lambda:china(fl),r,28); gate(GATE2,F0)
    # living room
    r=room(OUT+30,DINE,0,CEIL,paper_living,lambda M:boards(M,F0),sc_living,'#b9a883','#8a6750',lambda M:rug(706,F0,128,((1,'#ead9b4'),(.94,'#8f4f42'),(.78,'#f0dfba'),(.72,'#c98a35'),(.44,'#f0dfba'),(.38,'#2f7f80')),M),doorhole(DINE,F0)); archway(DINE,F0,r)
    S.mix(poly((338,up(156)),(338,up(104)),(430,fl+8),(560,fl+8))&r,'#fff0b8',.16)
    set_back(lambda:side_table(812,846,fl-42,fl,3),r,24); crisp(lambda:sofa(fl),r); set_back(lambda:side_table(454,488,fl-42,fl,4),r,24); set_back(lambda:bookcase(fl),r,24); set_back(lambda:cat_tower(fl),r,24,4,2)
    # kid's room
    fl=F1; r=room(DINE-24,MID,U_,TOP,paper_kid,lambda M:boards(M,F1,9),sc_kid,'#c2b48e',wood,lambda M:rug(1262,F1,84,((1,'#fffdf0'),(.92,'#5f86c0'),(.62,'#f2dfa0'),(.54,'#5f86c0')),M)); sidedoor(MID,F1,CREAMD)          # plain wall above this door: only the bedroom door has a window over it, because the cat goes through that one
    set_back(lambda:kids(fl),r,28); set_back(lambda:bookshelf(fl),r,22,3,6); PR.soft(lambda:PR.books(1201,fl-142,((5,17,'blue'),(6,14,'gold'),(4,18,'green'),(7,15,'red'),(5,17,'cream'))),'#c2b48e',.92,.96,2,1,.3); PR.soft(lambda:teddy(fl),'#c2b48e',.90,.95,4,2,.4); set_back(lambda:bunk(fl),r); set_back(lambda:toychest(fl),r,28)
    # bedroom
    r=room(OUT+30,DINE,U_,TOP,paper_bed,lambda M:boards(M,F1,6),sc_bed,'#93a0b4',wood,lambda M:rug(546,F1,80,((1,'#ead9b4'),(.92,'#7f6a9a'),(.66,'#ead9b4'),(.58,'#a58fbf')),M),side(DINE,-21,30,U_+OVERTOP,U_+OVER)); sidedoor(DINE,F1,CREAMD); overwindow(DINE,True)
    S.mix(poly((338,up(U_+100)),(338,up(U_+50)),(356,fl+8),(470,fl+8))&r,'#fff0b8',.16)
    set_back(lambda:bedroom(fl),r); set_back(lambda:fig(fl),r,24,5,3); crisp(lambda:bed(fl),r); set_back(lambda:dresser(fl),r,24)
    roof()
    # the porch, back to front
    ow=rm(-LX,0,OUT+30,G+10); wall_=(X>=OUT-DEEP-30)&(X<OUT+30)&(Y<G-40); under_porch(); crisp(deck,ow&(Y>G-70),5,3); [crisp(lambda x=x:post(x,-22),wall_) for x in (76,270)]; set_back(planter,ow,24); set_back(bench,ow,24); downspout(36); 
    crisp(porch_roof,wall_,4,8,.34); post(76,24); front(rm(76+24-7,F1+30,76+24+8,up(-2)+9))
    front(spruce.tree(-138,84,G,92,17))          # the tip of the cat's nose goes in among the boughs
    # near halves of the walls, and the sawn edges
    near(OUT,EAVE+4,U_+RAIL-1); near(OUT,U_+SILL-1,HEAD); near(OUT,RAIL+1,GROUND); front((X>=OUT)&(X<OUT+30)&(Y>F1+1)&(Y<F1+26)); front((X>=OUT)&(X<OUT+30)&(Y>up(-2)+1)&(Y<G+10))
    near(DINE,TOP,U_+OVERTOP); near(DINE,U_+OVER-1,U_); near(MID,TOP,U_); [near(x,CEIL,160) for x in (DINE,MID,HALL)]; near(END,TOP,0)
    cut_wall(OUT,EAVE,U_+HEAD); cut_wall(OUT,U_+SILL,HEAD); cut_wall(OUT,SILL,GROUND); cut_wall(DINE,TOP,U_+OVERTOP); cut_wall(DINE,U_+OVER,U_); cut_wall(MID,TOP,U_); [cut_wall(x,CEIL,160) for x in (DINE,MID,HALL)]; cut_wall(END,EAVE,GROUND)
    reveal(OUT,U_+HEAD,U_+SILL,(U_+HEAD,U_+RAIL)); reveal(OUT,HEAD,SILL,(RAIL,SILL)); reveal(DINE,U_+OVERTOP,U_+OVER)
    FLR=('#c08a60','#e9bd8d'); cut_floor(OUT+48,FOOT+30,F1+10,up(CEIL)+10,FLR); cut_floor(OUT+30,END+48,F0+10,G+10,FLR); R(OUT+30,G+4,END+48,G+10,'#aeb8b4'); R(OUT+30,G+4,END+48,G+5,'#d6ddd6'); [R(x,G+4,x+1,G+10,'#7f8d8d') for x in range(OUT+60,END+48,34)]; T=up(EAVE); m=cutm(OUT+30,T+10,END+48,up(TOP)+10); f(m,'#b98a5e'); f(m&((X+2*Y)%11==0),'#a3764c'); [R(x,T+10,x+1,up(TOP)+10,'#6f5138') for x in range(OUT+80,END+48,58)]; R(OUT+30,T+10,END+48,T+14,'#8d5a4e'); R(OUT+30,T+10,END+48,T+11,'#c99a86'); R(OUT+30,T+14,END+48,T+15,K); R(OUT+30,up(TOP)+5,END+48,up(TOP)+10,'#f1e4c6'); R(OUT+30,up(TOP)+4,END+48,up(TOP)+5,K)
    f(ring(CUTS)&~CUTS&(X>=OUT+29)&(X<=END+48)&(Y>=T+9),K); front(CUTS|(grow(CUTS)&(X>=OUT+29)&(X<=END+48)&(Y>=T+9)))
    for x,h in ((OUT,RAIL+2),(OUT,U_+SILL),(DINE,U_+OVER)): crisp(lambda:thin_sill(x,h),np.ones((H,W),bool),3,3,.3)
    save()
def save(out=None):
    out=out or os.environ.get('OUTDIR','level3'); a=np.clip(im,0,255).astype(np.uint8); cv2.imwrite(f'{out}/house.png',a[...,::-1]); q=np.dstack([a[...,::-1],FRONT.astype(np.uint8)*255]); q[~FRONT]=0; cv2.imwrite(f'{out}/front.png',q); q=np.dstack([a[...,::-1],NM.astype(np.uint8)*255]); q[~NM]=0; cv2.imwrite(f'{out}/near.png',q); print(a.shape,int(FRONT.sum()))
if __name__=='__main__': main()
