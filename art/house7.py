"""Level 7, The rainy gap, painted. Run:  CANVAS=1860x1010 LEFT=60 python3 art/house7.py      (needs Node too: the walls are read from level7/level.js)
Same tools and viewing direction as the other levels: depth runs up and to the LEFT, 3 across for every 1 up. The cat walks halfway back.
Three old apartment buildings on a rainy evening. They are solid brick from the roof to the street, and only the rooms the cat visits are cut open.
Everything is painted in plain daylight first. evening() then puts the light on it: a blue dusk outside, lamps inside, and wet ground that mirrors the windows.
Makes level7/house.png, which goes behind the cat, level7/front.png with the fronts of the buildings and the near halves of their sides, which go over it,
level7/near.png with the near halves of what the cat climbs over, and check/light/level7.png, the light, which the level check takes off again."""
import json, subprocess
from base import *
import facade as FC, props as PR, solid3 as Z, house4 as H4, house3 as H3, house5 as H5
from clear import place
from indoor import box3
from house4 import bx,slab,fr,panel,knob,stamp,poly,half,on_floor,nearer,NM,boards,checks,slabs_floor,skirt,crown,wood_front,legs,OAK,OAKT,PINE,PINET,TEAL,WHITE,STEEL
from house5 import brickwork,sprigs,m_tile
W,H,LX=S.W,S.H,S.LX; up=lambda h:950-h; H4.up=up; H4.FLOOR=950; ONE,TWO,THREE=200,400,600; DEEP=150
A,B,C=(100,508,626,3),(580,1086,626,3),(1158,1730,826,4)
SHOP,KITCHEN,BEDROOM,LAUNDRY,LIVING=(154,454,0),(634,1032,ONE),(634,1032,TWO),(1212,1570,0),(1212,1610,THREE)
BRICK={A[0]:(('#b9705a','#b56b56','#be765f','#b0674f'),'#94584c'),B[0]:(('#b39a78','#ae9472','#b8a07f','#a98f6e'),'#8f7a62'),C[0]:(('#93858c','#8e8087','#998b91','#897b83'),'#756870')}
dim=lambda c,k:'#%02x%02x%02x'%tuple(int(v*k) for v in hx(c)) if isinstance(c,str) else [dim(q,k) for q in c]
zeros=lambda:np.zeros((H,W),bool); LIT,OUT_,HOME,WET,PUD,ROOFS=zeros(),zeros(),{},zeros(),zeros(),zeros(); HI,GLOW=zeros(),[]
def fresh(m):
    """A nearer thing covers m, so the light of what was there no longer counts."""
    for q in (LIT,OUT_,WET,PUD,ROOFS,HI,*HOME.values()): q[m]=False
# ------------------------------------------------------------------ the evening, and the street
DUSK=((0,'#3c4668'),(60,'#475173'),(120,'#555e80'),(178,'#666b8b'),(232,'#7b7795'),(300,'#92849b'),(400,'#a8929f'),(520,'#b79c9f'))
def sky():
    for i,(y,c) in enumerate(DUSK):
        R(-LX,y,W,H,c)
        if i: f(rm(-LX,y-1,W,y)&((X%4)<2),c); f(rm(-LX,y,W,y+1)&((X%4)==0),DUSK[i-1][1])
    # low rain clouds, torn flat
    cs=('#525a7a','#465070','#3a4464','#323b5a')
    for i,(x,y,w,t) in enumerate(((-120,-8,420,9),(210,-14,520,10),(640,-6,430,8),(980,-16,560,10),(1420,-8,460,9),(-90,54,260,5),(330,70,330,5),(760,48,280,5),(1240,36,300,4),(1560,50,260,5),(120,128,240,4),(560,140,300,4),(860,112,170,3),(1745,150,160,4))):
        r=random.Random(i*97+int(x))
        for j in range(5): q=abs(j-2)/2.; a=x+w*(.04+.30*q*r.random()+.10*q); b=x+w*(1-.34*q*r.random()-.06*q); c=cs[min(3,j)]; z=y+j*t; R(a,z,b,z+t,c); R(a-r.randint(4,12),z+t//2,a,z+t,c); R(b,z,b+r.randint(4,16),z+max(1,t//2),c)
    # towers far off in the rain, with people at home
    r=random.Random(8)
    for x0,w,h,c in ((-70,54,104,0),(-6,40,140,1),(60,60,92,0),(150,40,150,1),(352,52,118,0),(420,34,158,1),(470,62,98,0),(560,46,134,1),(622,58,88,0),(708,38,128,1),(764,60,104,0),(842,44,146,1),(900,58,96,0),(966,40,122,1)):
        t=300-h; k,l,d=(('#737494','#7f7f9c','#686a8b'),('#696c8e','#747697','#5f6285'))[c]; R(x0,t,x0+w,300,k); R(x0,t,x0+2,300,l); R(x0+w-3,t,x0+w,300,d); R(x0,t,x0+w,t+1,l)
        for y in range(t+9,300,12):
            for x in range(x0+6,x0+w-6,9): R(x,y,x+3,y+5,'#e6bb8a' if r.random()<.2 else d)
        if c: R(x0+w//2,t-16,x0+w//2+1,t,d)
    # the houses down the street, on the right
    for x0,x1,t,k,l,d in ((1700,1764,452,'#5e5f83','#6b6b8d','#515376'),(1752,1810,560,'#6a6485','#77708f','#5a5577')):
        R(x0,t,x1,900,k); R(x0,t,x1,t+2,l); R(x0,t+8,x1,t+10,d)
        for j,y in enumerate(range(t+24,870,50)):
            for i,x in enumerate(range(x0+8,x1-14,28)): on=(i*3+j*5+x0)%3==0; R(x-2,y-2,x+16,y+26,l); R(x,y,x+14,y+24,'#ffcf86' if on else d); R(x+6,y,x+8,y+24,l); R(x,y+11,x+14,y+13,l)
def street():
    g=up(0); m=rm(-LX,g-50,W,g+24); n=noise(26,6,4,2); d=g+24-Y; f(m,'#a7a6ae'); f(m&(n>.14),'#b1b0b6'); f(m&(n<-.18),'#9b9aa6'); u=X+3*d; f(m&(np.mod(u,58)<1.5),'#80808f'); f(m&(np.mod(u,58)>=1.5)&(np.mod(u,58)<2.5),'#c3c2c6')
    for y in (g-22,g+3): R(-LX,y,W,y+1,'#80808f')
    R(-LX,g+24,W,g+31,'#c4c4c8'); R(-LX,g+24,W,g+25,'#ecebe8'); R(-LX,g+30,W,g+31,K); [R(x,g+25,x+1,g+30,'#8f8f9b') for x in range(-40,W,64)]; m=rm(-LX,g+31,W,H); f(m,'#6f7488'); f(m&(n>.1),'#777c90'); f(m&(n<-.16),'#676c80'); R(-LX,g+31,W,g+33,'#555a70'); fresh(rm(-LX,g-50,W,H)); WET[rm(-LX,g-50,W,H)]=True
# ------------------------------------------------------------------ the outside of a building
def side(xb): k=xb-X; return k,Y+np.floor(k/3.)
def on(xb,k0,k1,h0,h1): k,v=side(xb); return (k>=k0)&(k<k1)&(v>=up(h1))&(v<up(h0))
GLASS=('#46587a','#526586','#5f7391')
def pane(G,x0,y0,x1,y1,kind,seed):
    """What a window shows. 0 is a dark one; the others are lit: somebody is at home."""
    if kind==0:
        t=(Y-y0)/float(y1-y0); [f(G&(t>=s),c) for s,c in ((0,GLASS[0]),(.4,GLASS[1]),(.75,GLASS[2]))]; u=(X-x0)+(Y-y0)*.7; [S.mix(G&(u>s)&(u<s+w),'#c9d6ea',a) for s,w,a in ((18,6,.22),(27,2,.3),(50,9,.16))]; return
    LIT[G]=True; f(G,'#ffd894'); S.mix(G&(Y<y0+22),'#fff0c0',.55); S.mix(G&(Y>y1-16),'#e8a862',.35); c=(x0+x1)//2
    if kind==2:      # a lamp on a table by the window
        q=x0+10; f(rm(q,y1-20,q+2,y1-6)&G,'#7d5139'); f(poly((q-4,y1-32),(q+6,y1-32),(q+10,y1-19),(q-8,y1-19))&G,'#fffbe6'); R(x0,y1-6,x1,y1,'#a5714d')
    if kind==3:      # a plant on the inner sill
        q=x1-12; [f(poly((q,y1-9),(q+a,y1-9-b),(q+a+3,y1-9-b+5),(q+2,y1-9))&G,'#5f7d4c') for a,b in ((-9,17),(-4,25),(3,27),(8,16),(-11,9),(9,8))]; f(rm(q-5,y1-9,q+7,y1)&G,'#b0603f')
    if kind==4:      # a roller blind, halfway down
        f(G&(Y<y0+27),'#eec98c'); f(G&(Y>=y0+25)&(Y<y0+27),'#b98a58'); f(rm(c-1,y0+27,c,y0+33)&G,'#8a5c42')
    if kind==5:      # books
        R(x0,y1-24,x1,y1-22,'#a5714d'); PR.books(x0+2,y1-24,H4.rowof(20,15,seed)); f(rm(x1-14,y1-17,x1-6,y1)&G,'#8a6a9a')
def front_window(x,h,kind,seed=0):
    y1=up(h)+10; y0=y1-66; x1=x+46
    for a,b,c,d in ((x-10,y0-15,x1+10,y0-5),(x-9,y1+4,x1+9,y1+10)): m=rm(a,b,c,d); f(ring(m),K); f(m,'#cfc8bf'); R(a,b,c,b+1,'#f0ebe0'); R(a,d-2,c,d,'#a39c98')
    [R(a,y0-14,a+1,y0-7,'#a39c98') for a in (x+6,x1-7)]; S.mul(rm(x-7,y1+11,x1+11,y1+15),(.76,.74,.82)); m=rm(x-4,y0-4,x1+4,y1+4); f(ring(m),K); f(m,'#efe6d2'); R(x-4,y0-4,x1+4,y0-3,'#fffdf3'); R(x1+2,y0-3,x1+4,y1+4,'#bcae97'); G=rm(x,y0,x1,y1); f(ring(G),K); pane(G,x,y0,x1,y1,kind,seed)
    for m in (rm(x+22,y0,x+25,y1),rm(x,y0+31,x1,y0+35)): f(grow(m)&G,'#6d5a50' if kind else K); f(m,'#efe6d2'); LIT[grow(m)]=False
    if kind: S.mul(G&(Y<y0+3),(.84,.78,.80)); GLOW.append((x+23,y0+36,74,.30))
def side_window(xb,k0,k1,lo,hi,kind):
    k,v=side(xb); q=on(xb,k0-5,k1+5,lo-4,hi+6); f(ring(q),K); f(q,'#efe6d2'); f(q&((v<up(hi+4))|(k>=k1+4)),'#fffdf3'); f(q&(k<k0-3),'#bcae97'); G=on(xb,k0,k1,lo,hi); f(ring(G)&q,K); t=(v-up(hi))/float(hi-lo)
    if kind:
        LIT[G]=True; f(G,'#ffd894'); S.mix(G&(t<.35),'#fff0c0',.55); S.mix(G&(t>.75),'#e8a862',.35); GLOW.append((xb-(k0+k1)/2,up((lo+hi)/2)-(k0+k1)/6,66,.30))
        if kind==4: f(G&(t<.42),'#eec98c'); f(G&(t>=.39)&(t<.42),'#b98a58')
    else: [f(G&(t>=s),c) for s,c in ((0,GLASS[0]),(.4,GLASS[1]),(.75,GLASS[2]))]; u=(k1-k)+(v-up(hi))*.7; [S.mix(G&(u>s)&(u<s+w),'#c9d6ea',a) for s,w,a in ((14,6,.24),(23,2,.3),(48,8,.18))]
    m=(k0+k1)//2; z=(lo+hi)//2; q=(on(xb,m-1,m+2,lo,hi)|on(xb,k0,k1,z-2,z+2))&G; f(grow(q)&G,'#6d5a50' if kind else K); f(q,'#efe6d2'); LIT[grow(q)]=False; q=on(xb,k0-8,k1+8,lo-10,lo-4); f(ring(q),K); f(q,'#cfc8bf'); f(q&(v==up(lo-4)),'#f0ebe0'); S.mul(on(xb,k0-8,k1+4,lo-16,lo-11),(.76,.74,.82))
def front_door(x,c):
    y=up(0)+10; m=rm(x-9,y-160,x+73,y); f(ring(m)&(Y<y),K); f(m,'#cfc8bf'); R(x-9,y-160,x-7,y,'#f0ebe0'); R(x+71,y-160,x+73,y,'#a39c98'); [R(a,q,a+7,q+1,'#a39c98') for a in (x-9,x+66) for q in range(y-140,y,20)]
    G=rm(x,y-152,x+64,y-134); f(ring(G),K); LIT[G]=True; f(G,'#ffdc9a'); [f(rm(q,y-152,q+2,y-134),'#6d5a50') for q in (x+20,x+42)]; D=rm(x,y-130,x+64,y); f(ring(D)&(Y<y),K); f(D,c[0]); R(x,y-130,x+64,y-129,c[1]); R(x,y-130,x+1,y,c[1]); R(x+62,y-130,x+64,y,c[2])
    G=rm(x+12,y-119,x+52,y-70); f(ring(grow(G,2)),c[2]); f(ring(G),K); LIT[G]=True; f(G,'#ffd894'); S.mix(G&(Y<y-100),'#fff0c0',.5); [f(m&G,'#6d5a50') for m in (rm(x+31,y-119,x+33,y-70),rm(x+12,y-96,x+52,y-94))]
    for a,b in ((x+10,x+29),(x+35,x+54)): m=rm(a,y-54,b,y-14); f(m,hx(c[0])*.92); R(a,y-54,b,y-53,c[2]); R(a,y-54,a+1,y-14,c[2]); R(a,y-15,b,y-14,c[1]); R(b-1,y-54,b,y-14,c[1])
    knob(x+58,y-62); R(x+6,y-8,x+58,y-3,'#c98f35'); R(x+6,y-8,x+58,y-7,'#ffe08a')
    # a small stone hood, and the step
    m=rm(x-16,y-172,x+80,y-161); f(ring(m),K); f(m,'#dcd5ca'); R(x-16,y-172,x+80,y-170,'#fbf7ee'); R(x-16,y-164,x+80,y-161,'#a39c98'); S.mul(rm(x-9,y-160,x+73,y-155),(.72,.70,.78)); m=rm(x-13,y-4,x+77,y+4); f(ring(m),K); f(m,'#cfc8bf'); R(x-13,y-4,x+77,y-3,'#f4efe4'); GLOW.append((x+32,y-100,110,.42))
def building(b,seed,xs,kinds,skinds,doors=()):
    """Solid from the roof to the street: the long side, the front, and the flat roof seen from above."""
    x0,x1,h,n=b; k,v=side(x0); cols,mort=BRICK[x0]; M=on(x0,-30,DEEP,0,h); F=rm(x0+30,up(h)+10,x1,up(0)+10); d=up(h)+10-Y; T=(d>0)&(d<=60)&(X>=x0+30-3*d)&(X<x1-3*d); fresh(M|F|T); f(ring(M|F|T),K)
    brickwork(M,DEEP-k,v,dim(cols,.80),dim(mort,.80),16,7,seed,1.05,.95); S.mix(M&(k>100),'#5d6680',.10); brickwork(F,X-x0,Y-up(h)-10,cols,mort,16,7,seed+1,1.05,.95); q=noise(60,40,seed,2); S.mul(F&(q>.2),(1.03,1.03,1.03)); S.mul(F&(q<-.22),(.96,.96,.97)); f(F&(X==x0+30),hx(cols[2])*1.2); f(M&(k==-29),K)
    # wet at the foot, a stone base, a band at every floor, and a cornice
    for m,vv in ((M,v),(F,Y-10)):
        s=.86 if m is M else 1.; z=m&(vv>=up(16)); f(ring(z)&m&(vv<up(16)),K); f(z,hx('#b7b2b0')*s); f(z&(vv<up(14)),hx('#e3ded6')*s); f(z&(np.mod(X,34)<1),hx('#8f8b8e')*s); S.mul(m&(vv>=up(40))&(vv<up(16)),(.88,.88,.92))
        for j in range(1,n): y=up(j*200)+3; z=m&(vv>=y)&(vv<y+7); f(ring(z)&m,K); f(z,hx('#cfc8bf')*s); f(z&(vv<y+1),hx('#f0ebe0')*s); f(z&(vv>=y+5),hx('#a39c98')*s); S.mul(m&(vv>=y+8)&(vv<y+12),(.76,.74,.82))
        z=m&(vv<up(h)+17); f(ring(z)&m,K); f(z,hx('#cfc8bf')*s); f(z&(vv<up(h)+4),hx('#f0ebe0')*s); f(z&(vv>=up(h)+4)&(vv<up(h)+5),hx('#857e80')*s); u=X if m is F else -k; f(z&(vv>=up(h)+8)&(vv<up(h)+14)&(np.mod(u,10)<6),hx('#e6dfd3')*s); f(z&(vv>=up(h)+8)&(vv<up(h)+14)&(np.mod(u,10)==6),hx('#857e80')*s); f(z&(vv>=up(h)+14),hx('#a39c98')*s); S.mul(m&(vv>=up(h)+18)&(vv<up(h)+25),(.72,.70,.78))
    # the roof: tar paper in strips, with a stone edge. It is wet, and there are puddles on it
    r=noise(34,7,seed+5,2); f(T,'#838aa0'); f(T&(r>.16),'#8b92a8'); f(T&(r<-.2),'#7a8197'); [f(T&(d==q),'#666d86') for q in (14,28,42)]; [f(T&(d==q+1),'#99a0b4') for q in (14,28,42)]
    E=T&((d<=3)|(d>57)|(X<x0+30-3*d+9)|(X>=x1-3*d-9)); f(ring(E)&T,'#5a6078'); f(E,'#cfc8bf'); f(E&(d==1),'#f4efe4'); f(ring(T)&(M|F),K); PUD[T&~grow(E,2)&(noise(46,5,seed+9,2)>.24)]=True
    for x,h_,kd in xs: front_window(x,h_,kd,x+h_)
    for k0,lo,kd in skinds: side_window(x0,k0,k0+30,lo,lo+66,kd)
    for x,c in doors: front_door(x,c)
def window_out(xb,h,sill=True):
    """An open window on the side of a building, seen from outside. The lower half is pushed up, and the cat goes in under it."""
    k,v=side(xb); H4.K_=lambda:side(xb); G=on(xb,-30,21,h,h+67); H4.way_out(h,'#f0c98e'); LIT[G]=True; LIT[grow(on(xb,-30,21,h+36,h+67))]=False; g=on(xb,-26,17,h+41,h+63)&~on(xb,-5,-2,h+41,h+63); LIT[g]=True; f(g,'#f3cf92'); S.mix(g&(np.mod((k+30)+(v-up(h+67))*.8,30)<8),'#fff6da',.6); GLOW.append((xb-0,up(h+30),84,.40))
# ------------------------------------------------------------------ the rooms
def room(r,shell,floor,scenery,tone,ftone,left=True,mats=None):
    """The room's own picture, then the edge of the cut through the bricks around it."""
    x0,x1,h=r; e=x1+30; y0,y1=up(h+176)+10,up(h)+10; M=rm(x0,y0,e,y1); fresh(grow(M,5)); keep=im.copy(); H4.room(x0,x1,h,h+176,shell,floor,scenery,tone,ftone,mats); new=im.copy(); im[:]=keep; im[M]=new[M]; HOME[r]=M.copy()
    q=grow(M,5)&~M; q=rm(x0-5,y0-5,e+5,y1+(5 if h else 0)); q&=~M; f(ring(q)&~M,K); f(q,'#efe2c6'); f(q&(X<x0)&(X>=x0-1),'#fffaf0'); f(q&(Y>=y1)&(Y<y1+2),'#d9a878'); f(q&((X==x0-5)|(Y==y0-5)|(X==e+4)),'#b7a585'); f(ring(M)&q,K)
def opening(r,h,side_):
    """The open window in the wall that was cut through: its frame, seen from the end, and a thin sill."""
    x0,x1,_=r; a,b=(x0-24,x0) if side_<0 else (x1+30,x1+54); t=up(h)+10; m=rm(a,t-67,b,t); f(ring(m),K); f(m,'#ead9b4'); f(m&(X<a+3),'#fffaf0' if side_>0 else '#cbbb98'); f(m&(X>=b-3),'#fffaf0' if side_<0 else '#cbbb98'); f(m&(X==(a+b)//2),'#cbbb98'); S.mul(m&(Y<t-58),(.76,.74,.80)); HOME[r][m]=True
    s=rm(a-2,t-1,b+5,t+4); f(ring(s),K); f(s,'#f3f2df'); R(a-2,t-1,b+5,t,'#ffffff'); R(a-2,t+3,b+5,t+4,'#a9b5b4'); SILLS[grow(s)]=True
SILLS=zeros()
def look_out(r,h,bricks):
    """The open window in the right wall of a room. Outside is the next building, in the rain."""
    x1=r[1]; k,v=side(x1); q=on(x1,-30,27,h-1,h+72); f(ring(q)&(k<=27),K); f(q,'#efe6d2'); f(q&((v<up(h+70))|(k>=26)),'#fffdf3'); G=on(x1,-30,21,h,h+67); f(ring(G)&q,K); brickwork(G,-k,v,dim(BRICK[bricks][0],.86),dim(BRICK[bricks][1],.86),16,7,4,1.03,.97); OUT_[G]=True
    j=on(x1,13,21,h,h+67); f(j,'#dccdae'); f(j&(k==13),'#a8977c'); f(j&(k>=20),'#fffaf0'); OUT_[j]=False; s=G&(v>=up(h+4)); f(s,'#e9e3d2'); f(s&(v==up(h+4)),K); OUT_[s]=False
    g=on(x1,-30,21,h+36,h+67); f(ring(g)&G,K); f(g,'#efe6d2'); f(g&(v>=up(h+37)),'#b9ab88'); g2=on(x1,-26,17,h+41,h+63); f(ring(g2)&g,K); f(g2,'#6f86a6'); u=(k+30)+(v-up(h+67))*.8; S.mix(g2&(np.mod(u,30)<8),'#dfeaf4',.45); f(on(x1,-5,-2,h+41,h+63),'#efe6d2')
def paper(p,sk,cr=('#f3f0e2','#ffffff','#c9c7b8')): return lambda x0,x1,t,fl:(p(x0,x1,t,fl-10),skirt(x0,x1,fl,*sk),crown(x0,x1,t,*cr))
def shop_wall(x0,x1,t,fl):
    R(x0,t,x1,fl-10,'#d3dcc0'); [R(x,t,x+1,fl-10,'#c0cbac') or R(x+1,t,x+2,fl-10,'#e2e9d2') for x in range(x0-x0%14,x1,14)]; H3.wainscot(x0,x1,fl,70,'#4f8574','#86b8a0','#355f54','#477a6a',36); crown(x0,x1,t,'#f3f0e2','#ffffff','#c9c7b8')
def kitchen_wall(x0,x1,t,fl):
    R(x0,t,x1,fl-10,'#efd49a'); [R(x,t,x+2,fl-10,'#f5dfae') for x in range(x0-x0%18,x1,18)]; a=fl-112; R(x0,a,x1,fl-10,'#eeeade'); R(x0,a-1,x1,a,K); R(x0,a,x1,a+5,'#5f9a86'); R(x0,a,x1,a+1,'#a9d6c0'); R(x0,a+4,x1,a+5,'#3f6f60')
    for j,y in enumerate(range(a+5,fl-20,11)):
        R(x0,y+10,x1,y+11,'#c6c4b4')
        for x in range(x0-x0%22-(11 if j%2 else 0),x1,22): R(x+21,y,x+22,min(y+11,fl-20),'#c6c4b4')
    skirt(x0,x1,fl,'#5f9a86','#a9d6c0'); crown(x0,x1,t)
def wood_door(x,fl,c=('#a8785a','#d3a585','#7d5440')): H4.door(x,fl-10,c)
def picture(x,y,w,h,fn): H4.picture(x,y,w,h,fn)
def hills(x,y,w,h):
    def g(): R(x,y,x+w,y+h,'#f3d9a4'); f(em(x+w*.7,y+h*.34,h*.17),'#fff3d3'); f(em(x+w*.25,y+h*1.1,w*.42,h*.55)&rm(x,y,x+w,y+h),'#7fa58a'); f(em(x+w*.8,y+h*1.15,w*.46,h*.5)&rm(x,y,x+w,y+h),'#5f8a78')
    return g
def sea(x,y,w,h):
    def g(): R(x,y,x+w,y+h,'#cfe5ea'); R(x,y+h*.55,x+w,y+h,'#5f98a8'); [R(x+a,y+h*.55+b,x+a+c,y+h*.55+b+1,'#a9d6de') for a,b,c in ((4,4,12),(26,7,14),(12,11,10))]; f(poly((x+20,y+6),(x+20,y+h*.6),(x+31,y+h*.6)),'#fffdf0'); f(poly((x+14,y+h*.62),(x+33,y+h*.62),(x+29,y+h*.75),(x+18,y+h*.75)),'#8a3f3a')
    return g
def sc_shop(fl):
    wood_door(164,fl,('#4f8574','#86b8a0','#355f54')); x,y=246,fl-146; box3(x-3,y-3,x+47,y+37,'#a5714d','#d9a472','#6f4836'); R(x,y,x+44,y+34,'#3f5a50')          # a slate with a drawn flower and today's prices
    for a,b in ((0,-4),(4,-1),(2,4),(-2,4),(-4,-1)): f(em(x+11+a,y+12+b,2.4),'#f3b4bf')
    f(em(x+11,y+12,2),'#ffe08a'); R(x+11,y+18,x+12,y+29,'#a9d6a0'); [R(x+22,y+8+i*7,x+22+w,y+9+i*7,'#e6ece2') for i,w in enumerate((16,12,17,9))]
def sc_kitchen(fl):
    wood_door(812,fl); x,y=974,fl-138; e=em(x,y,13); f(grow(e),K); f(e,'#5f9a86'); f(em(x,y,10.4),'#fffdf0'); [f(em(x+9*math.sin(q*math.pi/6),y-9*math.cos(q*math.pi/6),.9),'#59656c') for q in range(12)]; f(ln(x,y,x,y-7),K); f(ln(x,y,x+5,y+3),K)          # the wall clock
def sc_bedroom(fl): wood_door(720,fl); picture(886,fl-140,46,32,hills(886,fl-140,46,32))
def sc_laundry(fl):
    wood_door(1462,fl); x,y=1250,fl-138; box3(x-3,y-3,x+45,y+35,'#4f82a8','#9cc6e0','#2f587a'); R(x,y,x+42,y+32,'#f3f0e2')          # a sign: a shirt
    m=poly((x+12,y+6),(x+17,y+6),(x+21,y+9),(x+25,y+6),(x+30,y+6),(x+37,y+13),(x+32,y+17),(x+30,y+15),(x+30,y+27),(x+12,y+27),(x+12,y+15),(x+10,y+17),(x+5,y+13)); f(ring(m),'#2f587a'); f(m,'#7fb0cc')
def sc_living(fl): wood_door(1502,fl); picture(1290,fl-136,54,36,sea(1290,fl-136,54,36))
# ------------------------------------------------------------------ furniture. What the cat goes over has a near half, which is drawn over it again
def near_half(b,x0,d=30): F,T,E,V,dep=b; m=F|(T&(dep<=half(d)[1]))|(E&(X>=x0)); nearer(m|(ring(F|T|E)&grow(m)))
FLOWERS=(('#f6a8b6','#d9708a'),('#ffdc86','#e8a23f'),('#c3a6e6','#8f70c0'),('#fffdf0','#e6d9b8'))
def flowerpot(x,y,i,w=8,h=11):
    """A pot with a plant in bloom, at the back of a table: the cat walks in front of it."""
    foliage([(x-5,y-h-6,7),(x+5,y-h-7,7),(x,y-h-12,7)],.16,60+i*7,lo=1,hi=6)
    for a,b in ((-8,-8),(0,-18),(7,-13),(2,-7),(-5,-14),(9,-6)): e=em(x+a+.5,y-h+b+.5,2.8); f(grow(e),K); f(e,FLOWERS[i][0]); f(em(x+a+.5,y-h+b+1.5,1.5),FLOWERS[i][1])
    m=poly((x-w,y-h),(x+w,y-h),(x+w-2,y),(x-w+2,y)); stamp(m,'#c4694c'); f(m&(X<x-w+4),'#e89672'); f(m&(X>x+w-5),'#8a4640'); m=rm(x-w-1,y-h-2,x+w+1,y-h+2); stamp(m,'#d77f5e'); R(x-w-1,y-h-2,x+w+1,y-h-1,'#f6b896')
def shop(fl):
    x0,x1,y=414,446,fl-42; crate(x0,x1,y,fl,'#f6a8b6')
    x0,x1,y=334,382,fl-64; on_floor(x0,x1,fl,28); legs(x0,x1,y,fl,d=28,apron=7); slab(x0,x1,y,6,28,OAKT,seed=4)
    x0,x1,y=236,304,fl-44; on_floor(x0,x1,fl); legs(x0,x1,y,fl,apron=7); slab(x0,x1,y,6,30,OAKT,seed=6); [flowerpot(x0+a,y-2,i) for i,a in enumerate((0,22,44))]
def crate(x0,x1,y,base,mark=None):
    d=28; a,b=half(d); on_floor(x0,x1,base,d); G=bx(x0,y,x1,base,('#c48d58','#ecbd84','#8c5d3d','#f8d9a4','#75492f'),d); F,T,E,V,q=G; near_half(G,x0,d); wood_front(F,('#b27d4c','#d9a46c'),x0,9); n=max(2,int(round((base-y)/14.)))
    for i in range(1,n): z=int(y+(base-y)*i/n); R(x0+a,z+b,x1+a,z+b+1,'#5c3a28'); R(x0+a,z+b+1,x1+a,z+b+2,'#e6b67e'); f(E&(V==z+b),'#5c3a28')
    for x in (x0+a,x1+a-6): R(x,y+b+1,x+6,base+b-1,'#d59f66'); R(x,y+b+1,x+1,base+b-1,'#f4cd96'); R(x+5,y+b+1,x+6,base+b-1,'#8c5d3d')
    if mark: c,z=(x0+x1)//2+a,(y+base)//2+b; m=rm(c-8,z-8,c+8,z+8); f(ring(m),'#5c3a28'); f(m,'#f1e2c0'); [f(em(c+3.4*math.cos(q),z+3.4*math.sin(q),2.3),mark) for q in np.arange(5)*1.257-1.57]; f(em(c,z,1.8),'#e8a23f')
def kitchen(fl):
    a,b=half(30); x0,x1,y=980,1026,fl-42; on_floor(x0,x1,fl,28); bx(x0+1,y+4,x1-1,fl,OAK,28); m=(x0+x1)//2; [panel(p,y+9,q,fl-5,(OAK[0],OAK[1],OAK[4]),28) for p,q in ((x0+4,m-1),(m+1,x1-4))]; [knob(m+14+q,y+22+5,1.9) for q in (-5,5)]; slab(x0,x1,y,5,28,OAKT,seed=5)
    x0,x1,y=888,948,fl-44; on_floor(x0,x1,fl,28); legs(x0,x1,y,fl,d=28,apron=7); slab(x0,x1,y,6,28,PINET,seed=8)
    x0,x1,y=742,788,fl-118; on_floor(x0,x1,fl); C_=('#8fc4b4','#d0ede0','#5f9486','#e6f8ee','#4d7d70'); F,T,E,V,d=bx(x0,y,x1,fl-3,C_); f(rm(x0+a+2,fl+b-4,x1+a-2,fl+b),'#33454c'); R(x0+a,y+38+b,x1+a,y+39+b,K); R(x0+a,y+39+b,x1+a,y+40+b,C_[3]); f(E&(V==y+38+b),K)
    for q in (14,46): m=rm(x0+a+5,y+b+q,x0+a+9,y+b+q+17); stamp(m,'#e8eeea'); R(x0+a+5,y+b+q,x0+a+6,y+b+q+17,'#ffffff')
    m=rm(x0+a+20,y+b+52,x0+a+34,y+b+68); f(ring(m),'#4d7d70'); f(m,'#fbf0d6'); [R(x0+a+22,y+b+z,x0+a+22+w,y+b+z+1,'#8d9aa0') for z,w in ((57,9),(60,7),(63,10))]; f(em(x0+a+27,y+b+52,1.9),'#d9695a'); f(em(x0+a+28,y+b+18,2.2),'#ffd75e')
    # the counter: a sink with a tap, and the stove at the end, where the teapot stands
    x0,x1,y=644,728,fl-60; on_floor(x0,x1,fl); bx(x0+2,y+5,x1-2,fl,TEAL); R(x0+a+3,fl+b-5,x1+a-3,fl+b,TEAL[4]); m=x0+48; panel(x0+6,y+11,x0+26,fl-7,(TEAL[0],TEAL[1],TEAL[4])); panel(x0+28,y+11,m-1,fl-7,(TEAL[0],TEAL[1],TEAL[4])); [knob(x0+a+q,y+26,1.9) for q in (22,32)]
    fr(m+1,y+6,x1-3,fl-4,('#d9dfdc','#ffffff','#93a1a3')); q=rm(m+a+6,y+b+21,x1+a-8,y+b+43); stamp(q,'#4d5a62'); f(q&(((X-Y)%13)<4),'#6d7c85'); R(m+a+5,y+b+16,x1+a-7,y+b+18,'#7d9096'); [f(em(m+a+z,y+b+11,1.6),'#4d5a62') for z in (8,14,20,26)]
    slab(x0,x1,y,6,30,('#fbfbf4','#ffffff','#dfe5dc','#8ba4a7'),seed=3); d=y+b-Y; q=(d>2)&(d<9)&(X>=x0+a+8-3*d)&(X<x0+a+38-3*d); f(ring(q)&(d>1)&(d<10),K); f(q,'#a9b9bd'); f(q&(d<7),'#7d9096'); q=(d>1)&(d<10)&(X>=m+a+2-3*d)&(X<x1+a-3-3*d); f(q,'#4d5a62'); [f(((X+3*d-m-a-z)/6.)**2+((d-5.5)/2.6)**2<1,'#33454c') for z in (9,25)]
    X0=x0+10
    for m in (rm(X0,y-20,X0+3,y-4),rm(X0,y-20,X0+13,y-17),rm(X0+10,y-20,X0+13,y-12)): f(grow(m),K)
    R(X0,y-20,X0+3,y-4,'#c4cfcc'); R(X0,y-20,X0+1,y-4,'#ffffff'); R(X0,y-20,X0+13,y-17,'#eef4f1'); R(X0+10,y-17,X0+13,y-12,'#a9b9bd')
def low_books(x0,x1,y,fl,c,t,seed):
    a,b=half(26); on_floor(x0,x1,fl,26); bx(x0+1,y+4,x1-1,fl,c,26); m=rm(x0+a+5,y+b+8,x1+a-5,fl+b-4); f(ring(m),K); f(m,'#6f4a39'); f(m&(Y<y+b+11),'#4a302a'); PR.books(x0+a+6,fl+b-4,H4.rowof(x1-x0-14,26,seed)); slab(x0,x1,y,5,26,t,seed=seed)
def bedroom(fl):
    low_books(956,1020,fl-42,fl,H3.WALN,H3.WALNT,31)
    x0,x1,y=816,902,fl-30; a,b=half(30); on_floor(808,x1,fl); C_=H3.WALN; m=rm(x1+a-9,fl+b-8,x1+a-3,fl+b); stamp(m,C_[0]); nearer(grow(m)); bx(x0,y+16,x1,fl-6,C_); G=F,T,E,V,d=bx(x0,y,x1,y+18,('#d8a24e','#f0c676','#a87632','#fbe2a4','#8f6128')); near_half(G,x0); nearer(rm(x0+a,y+16,x1+a+1,fl-6+b+1)); u=X+3*d
    # a quilted cover, turned down at the pillow
    f(T&(np.mod(u-x0-a,17)<1),'#d8a24e'); f(T&((d==4)|(d==8)),'#d8a24e'); f(F&(np.mod(X-x0-a,17)==0),'#b07f38'); f(F&(Y==y+b+9),'#b07f38'); q=T&(u<x0+a+34); f(q,'#fffaf0'); f(F&(X<x0+a+34),'#ece4d0'); f((F&(X==x0+a+34))|(T&(np.abs(u-x0-a-34)<1.5)),'#a9a290'); q=T&(u>=x0+a+4)&(u<x0+a+24)&(d>1)&(d<9); f(ring(q)&T,K); f(q,'#ffffff'); f(q&(d<4),'#dfe4ea')
    near_half(bx(808,fl-50,816,fl,C_),808); low_books(644,700,fl-42,fl,H3.WALN,H3.WALNT,33)
def round_door(cx,cy,r=13):
    e=em(cx,cy,r); f(grow(e),K); f(e,'#b9c7c9'); f(e&(X-cx+Y-cy<-r*.8),'#ffffff'); e=em(cx,cy,r-4); f(ring(e),'#59707a'); f(e,'#4f7f9a'); f(em(cx+1,cy+3,r-6,r-8),'#8fb8cc'); S.mix(e&(np.abs((X-cx)+(Y-cy)*.6+3)<1.6),'#ffffff',.7); R(cx+r-3,cy-3,cx+r-1,cy+4,'#7d9096')
def laundry(fl):
    a,b=half(30); x0,x1,y=1404,1444,fl-102; on_floor(x0,x1,fl); F,T,E,V,d=bx(x0,y,x1,fl-2,WHITE); f(rm(x0+a+3,fl+b-3,x1+a-3,fl+b),'#33454c'); z=(y+fl)//2; f(rm(x0+a,z+b,x1+a,z+b+1)|(E&(V==z+b)),K); R(x0+a,z+b+1,x1+a,z+b+2,'#ffffff')
    for q in (y,z): R(x0+a+4,q+b+5,x1+a-4,q+b+12,'#b9c7c9'); f(em(x0+a+10,q+b+8.5,2),'#59656c'); R(x0+a+18,q+b+7,x0+a+30,q+b+10,'#8dba5c'); round_door((x0+x1)//2+a,q+b+30)
    for i,x0 in enumerate((1340,1292)):
        x1,y=x0+48,fl-58; on_floor(x0,x1,fl); F,T,E,V,d=bx(x0,y,x1,fl-2,WHITE); f(rm(x0+a+3,fl+b-3,x1+a-3,fl+b),'#33454c'); R(x0+a+1,y+b+12,x1+a-2,y+b+13,'#a3aca9'); f(em(x0+a+9,y+b+7,2.6),'#59656c'); f(em(x0+a+8.4,y+b+6.4,1),'#ffffff'); R(x0+a+18,y+b+4,x0+a+34,y+b+9,'#4f82a8'); R(x0+a+18,y+b+4,x0+a+34,y+b+5,'#9cc6e0'); [f(em(x0+a+q,y+b+6.5,1.4),c) for q,c in ((39,'#8dba5c'),(43,'#d9695a'))]; round_door((x0+x1)//2+a,y+b+34,15)
    x0,x1,y=1234,1274,fl-42; on_floor(x0,x1,fl); G=F,T,E,V,d=bx(x0,y,x1,fl,('#d0a06a','#ecc592','#a3764a','#f8dcae','#8f6540')); near_half(G,x0); f(F&(np.mod(X,9)==0)&(np.mod(Y,3)==0),'#c08f5a'); m=(x0+x1)//2; f((np.abs(X-m-3*(Y-y))<5)&T,'#f6ead0'); R(m+11,y+6,m+20,y+17,'#efdcae'); R(m+11,y+16,m+20,y+17,'#c9b07a'); [R(x0+21,y+24+k,x0+21+w,y+26+k,'#8f6540') for k,w in ((0,16),(4,11))]
def sofa(x0,x1,fl):
    """A small two-seat sofa, as solid shapes, so that its layers always sit in the right order."""
    y0=fl+5.; dp=10.; AL,AR=x0+20.,x1+10.; q0,q1=AL+4,AR-4; mid=(q0+q1)/2.; pal=('#43212c','#6d343c','#94484a','#b96456','#db9072','#f6c4a0'); cd=pal[0]
    parts=[('back',Z.box(q0-3,q1+3,7.,dp,6,62,5)),('c1',Z.box(q0+.5,mid-.3,4.6,7.4,29,53,5)),('c2',Z.box(mid+.3,q1-.5,4.6,7.4,29,53,5)),('s1',Z.box(q0+.4,mid-.2,.6,7.2,18,32,3)),('s2',Z.box(mid+.2,q1-.4,.6,7.2,18,32,3)),('base',Z.box(q0-1,q1+1,1.,9.6,6,18.5,1.)),('pL',Z.box(AL-5,AL+5,.2,dp,6,35,1.5)),('pR',Z.box(AR-5,AR+5,.2,dp,6,35,1.5)),('aL',Z.roll(AL,35,5.6,0,dp)),('aR',Z.roll(AR,35,5.6,0,dp))]+[('ft%d%d'%(i,k),Z.box(x-2.4,x+2.4,d,d+1.1,.2,7,1.)) for i,x in enumerate((AL,AR)) for k,d in enumerate((.5,dp-1.6)) if (i,k)!=(1,1)]
    v=Z.look(parts,y0,AL-10,AR+12,66,dp); p=v['part']; d,h=v['d'],v['h']; q=v['all']&(d<dp/2)&~(p['back']|p['c1']|p['c2']); nearer(q|(ring(v['all'])&grow(q))); on_floor(x0,x1,fl); f(ring(v['all']),K); t=Z.tone(v,5.2,3.05,1.05,1.7); Z.paint(v['all'],t,pal); Z.seams(v,cd); fr_=v['n'][1]<-.75
    f(p['base']&fr_&(h<8),cd)
    for n,a in (('L',AL),('R',AR)): r=np.hypot(v['x']-a,h-35); q=p['a'+n]&fr_; f(q&(r>=3.4)&(r<4.4),cd); f(q&(r<1.6),'#f0c98e')
    [Z.paint(p[n],t,('#5e3e2e','#5e3e2e','#8a5c42','#a5714d','#d9a472','#edc08e')) for n in p if n.startswith('ft')]
def living(fl): sofa(1414,1492,fl); low_books(1234,1290,fl-42,fl,OAK,OAKT,35)
# ------------------------------------------------------------------ on the roofs and between the buildings
def roof_things():
    g=up(626); a,b=half(30); x0,x1,y=922,958,g-40; on_floor(x0,x1,g); cols,mort=BRICK[A[0]]
    for x in (x0-3,x0+15):          # the pots stand at the back, so the cat walks in front of them
        for p,q,r,s in ((x,y-22,x+12,y-5),(x-1,y-24,x+13,y-20)): stamp(rm(p,q,r,s),'#c4694c'); R(p,q,p+3,s,'#e89672'); R(r-3,q,r,s,'#8a4640')
        R(x-1,y-24,x+13,y-23,'#f3b08c'); R(x+1,y-24,x+11,y-22,'#3a2226')
    G=F,T,E,V,d=bx(x0+2,y+7,x1-2,g,('#b56b56','#d9a088','#85483c','#e3a890','#7a4238')); near_half(G,x0); brickwork(F,X-x0,Y-y,cols,mort,12,6,3,1.05,.95); brickwork(E,x0-X+40.,V-y,dim(cols,.76),dim(mort,.76),12,6,4,1.05,.95); q=im.copy(); slab(x0,x1,y,8,30,('#cfc8bf','#f0ebe0','#a39c98','#5f5a63')); dd=y+b-Y; nearer((im!=q).any(2)&(dd<=b)&(X>=x0-3)|rm(x0+a-1,y+b,x1+a+1,y+b+9))
    crate(796,828,g-28,g)
    x0,x1,y=692,746,g-34; on_floor(x0,x1,g); G=F,T,E,V,d=bx(x0,y,x1,g,STEEL); near_half(G,x0); m=rm(x0+a+6,y+b+7,x1+a-6,g+b-6); stamp(m,'#64787f'); f(m&(np.mod(Y-y-b-7,5)<3),'#8fa1a7'); f(m&(np.mod(Y-y-b-7,5)==0),'#dfe8e6'); f(E&((V==y+b+8)|(V==g+b-7)),STEEL[4]); [f(em(q,z,1),'#64787f') for q in (x0+a+3,x1+a-4) for z in (y+b+4,g+b-4)]
def hut():
    """The little house on the roof where the stairs come up."""
    g=up(626); x0,x1,y=176,262,up(770); a,b=half(30); G=F,T,E,V,d=bx(x0,y,x1,g,('#b56b56','#d9a088','#85483c','#e3a890','#7a4238')); fresh(F|T|E); cols,mort=BRICK[A[0]]; brickwork(F,X-x0,Y-y,cols,mort,16,7,8,1.05,.95); brickwork(E,x0-X+60.,V-y,dim(cols,.8),dim(mort,.8),16,7,9,1.05,.95)
    x=x0+a+10; s=g+b; m=rm(x-5,s-127,x+57,s); f(ring(m)&(Y<s),K); f(m,'#cfc8bf'); R(x-5,s-127,x-4,s,'#f0ebe0'); R(x+55,s-127,x+57,s,'#a39c98'); m=rm(x,s-122,x+52,s); f(ring(m)&(Y<s),K); f(m,'#5f8794'); R(x,s-122,x+1,s,'#9cc0c8'); R(x,s-122,x+52,s-121,'#9cc0c8'); R(x+50,s-122,x+52,s,'#3f626e'); G=rm(x+16,s-108,x+36,s-82); f(ring(G),K); f(G,'#ffd894'); LIT[G]=True; f(rm(x+25,s-108,x+27,s-82),'#6d5a50'); R(x+4,s-9,x+48,s-4,'#3f626e'); m=rm(x+42,s-62,x+46,s-50); stamp(m,'#c4cfcc')
    slab(x0-4,x1+4,y-7,9,42,('#838aa0','#c3c8d4','#666d86','#3f455c')); GLOW.append((x+26,s-95,70,.30))
def landing(b0,b1,h):
    """An iron fire escape that fills a gap from wall to wall: rails at the back, a grating to stand on, and its front edge."""
    I=('#8499a4','#c6d6da','#536671'); y=up(h); l=b0-30
    for x in range(l-28,b1-28,9): R(x-1,y-50,x+3,y-9,K)
    for x in range(l-28,b1-28,9): R(x,y-50,x+2,y-9,I[0]); R(x,y-50,x+1,y-9,I[1])
    for z in (y-52,y-18): m=rm(l-30,z,b1-26,z+3); f(ring(m),K); f(m,I[0]); f(m&(Y==z),I[1])
    d=y+10-Y; T=(d>0)&(d<=19)&(X>=b0-3*d)&(X<b1+30-3*d); fresh(T); HI[T]=True; f(ring(T),K); f(T,'#5f707a'); f(T&(d%4==1),I[1]); f(T&(d%4==2),I[0]); f(T&(np.mod(X+3*d,14)<2),'#a3b6bd'); m=rm(b0,y+10,b1+30,y+18); f(ring(m),K); f(m,I[0]); R(b0,y+10,b1+30,y+11,'#c9d8dc'); R(b0,y+15,b1+30,y+18,I[2]); [f(em(x,y+13,1.2),I[2]) for x in range(b0+8,b1+28,16)]; fresh(m); HI[m]=True
def rain_cover():
    x0,x1,y=1126,1158,up(122); a,b=half(30); S.mul(poly((x1-2,y+10),(x1+13,y+14),(x1+13,y+24),(x1-2,y+20)),(.7,.7,.78)); G=F,T,E,V,d=bx(x0,y,x1,y+8,('#7f9aa0','#c3d4d4','#587077','#eaf4f0','#4d6067')); near_half(G,x0); f(T&(np.mod(X+3*d-x0-a,8)<1),'#8fa8ac'); m=rm(x0+a+1,y+b+8,x0+a+3,y+b+14)
def street_lamp(x):
    y=up(0)-14; I=('#2f4756','#5d7f92','#1c2c38'); S.mul(em(x+14,y+1,22,3),(.7,.7,.78))
    for a,b,c,d in ((x-8,y-12,x+9,y),(x-6,y-34,x+7,y-12),(x-3,y-196,x+4,y-34)): m=rm(a,b,c,d); f(ring(m),K); f(m,I[0]); R(a+1,b,a+3,d,I[1]); R(c-2,b,c,d,I[2]); R(a,b,c,b+1,'#8fb0be')
    for z in (y-150,y-60): R(x-5,z,x+6,z+4,I[1]); R(x-5,z+3,x+6,z+4,I[2])
    m=rm(x-6,y-203,x+7,y-196); stamp(m,I[0]); R(x-6,y-203,x+7,y-202,I[1]); G=poly((x-13,y-236),(x+14,y-236),(x+8,y-203),(x-7,y-203)); f(ring(G),K); f(G,'#ffd894'); f(em(x+.5,y-218,6,11)&G,'#fff3cf'); f(em(x+.5,y-217,3,6),'#ffffff'); LIT[G]=True; [f(ln(x+q*4,y-236,x+q*3,y-203)&G,I[0]) for q in (-1,1)]
    t=poly((x-18,y-236),(x-8,y-249),(x+9,y-249),(x+19,y-236)); f(ring(t),K); f(t,I[0]); f(t&(X<x-3),I[1]); R(x-18,y-238,x+19,y-236,'#9fbccb'); m=rm(x-3,y-256,x+4,y-249); stamp(m,I[0]); R(x-3,y-256,x-1,y-249,I[1])
W_='10001 10001 10101 11011 10001'
def sign():
    x0,x1,y=194,424,up(196)-6; m=rm(x0,y,x1,y+27); f(ring(m),K); f(m,'#3f7a6c'); R(x0,y,x1,y+1,'#a9d6c0'); R(x0,y,x0+1,y+27,'#86b8a0'); R(x0,y+25,x1,y+27,'#2a564c'); q=rm(x0+5,y+5,x1-5,y+21); f(ring(q),'#2a564c'); f(q,'#477f72'); S.mul(rm(x0+3,y+28,x1,y+33),(.74,.72,.80))
    G=dict(F='1111 1000 1110 1000 1000',L='1000 1000 1000 1000 1111',O='0110 1001 1001 1001 0110',W=W_,E='1111 1000 1110 1000 1111',R='1110 1001 1110 1010 1001',S='0111 1000 0110 0001 1110'); x=0; cells=[]
    for ch in 'FLOWERS':
        g=G[ch].split(); cells+=[(x+i,j) for j,row in enumerate(g) for i,v in enumerate(row) if v=='1']; x+=len(g[0])+2
    s=2; a=(x0+x1-(x-2)*s)//2; [R(a+i*s+1,y+8+j*s+1,a+i*s+s+1,y+8+j*s+s+1,'#1f4038') for i,j in cells]; [(R(a+i*s,y+8+j*s,a+i*s+s,y+8+j*s+s,'#ffe9b0'),LIT.__setitem__(rm(a+i*s,y+8+j*s,a+i*s+s,y+8+j*s+s),True)) for i,j in cells]; GLOW.append(((x0+x1)//2,y+13,120,.34))
    for c in (a-22,a+(x-2)*s+20): [f(em(c+4.4*math.cos(q),y+13+4.4*math.sin(q),2.8),'#f6a8b6') for q in np.arange(5)*1.257-1.57]; f(em(c,y+13,2.2),'#ffdc86')
def pend(x,t,y,c,l,d,w=20):
    """A lamp on a cord. It hangs well over the furniture, at the back of the room."""
    R(x-1,t,x+2,y-6,K); R(x,t,x+1,y-6,'#8a6a4a'); m=poly((x-5,y-6),(x+6,y-6),(x+w+1,y+8),(x-w,y+8)); f(ring(m),K); f(m,c); f(m&(X<x-4),l); f(m&(X>x+w*.5),d); e=em(x+.5,y+8,w+.5,3.6); f(grow(e),K); f(e,'#ffe9a8'); f(em(x+.5,y+9,w*.45,2),'#fffbe6'); LIT[e]=True
# ------------------------------------------------------------------ the light
LAMPS=((SHOP,((330,0),),(1,.80,.46),.62,300,('#4f8574','#86b8a0','#355f54')),(KITCHEN,((700,0),(930,0)),(1,.78,.42),.46,240,('#d9695a','#f3a08e','#9c3f3c')),(BEDROOM,((856,0),),(1,.74,.44),.62,300,('#8a6a9a','#c3a6d0','#654a76')),(LAUNDRY,((1330,0),),(.90,.90,.74),.56,320,('#7d9096','#dfe8e6','#59656c')),(LIVING,((1380,0),),(1,.72,.38),.66,330,('#e0a65a','#ffd894','#a8702f')))
def evening(SKY):
    """Puts the evening on the finished picture. L is what each pixel is multiplied by."""
    L=np.ones((H,W,3),np.float32); painted=np.abs(im-SKY).max(2)>.5; painted|=zeros(); step=lambda v,n:np.floor(np.clip(v,0,1)*n+.5)/n
    def lamp(x,y,r,col,k,only,ry=None,n=7): d=np.sqrt(((X-x)/r)**2+((Y-y)/(ry or r))**2); L[:]+=(step((1-d)*(d<1),n)*k*only)[...,None]*np.array(col,np.float32)
    L[painted]=np.array((.60,.65,.86)); L[HI]=np.array((.82,.85,.98)); rooms=zeros()
    for r,q,col,k,rad,_ in LAMPS:
        M=HOME[r]; rooms|=M; L[M]=np.array((.66,.64,.76)); [lamp(x,up(r[2]+176)+58,rad,col,k,M,rad*.82) for x,_ in q]
    out=painted&~rooms
    for x,y,r,k in GLOW: lamp(x,y,r,(1,.70,.34),k,out,n=5)
    lamp(24,up(0)-232,250,(1,.72,.36),.55,out,n=8); [lamp(x,up(0)+12,120,(1,.70,.34),.30,out,34) for x in (24,868,1672)]; lamp(330,up(0)+16,170,(1,.76,.40),.24,out,30)
    for x,y in ((540,up(30)),(1122,up(30))): lamp(x,y,120,(1,.74,.42),.22,out)          # light from the open windows on the ground
    L[LIT]=np.array((1.04,.98,.86)); L[OUT_]=np.array((.62,.66,.86)); L[:]=np.clip(L,0,1.32); a=im*L; a[~painted]=im[~painted]; im[:]=np.clip(a,0,255)
    for r,q,*_ in LAMPS:
        for x,_ in q:
            for rr,k in ((34,.07),(24,.09),(14,.12)): S.mix(em(x,up(r[2]+176)+46,rr,rr*.8)&HOME[r]&~LIT,'#ffcf7a',k)
    for rr,k in ((92,.06),(62,.08),(38,.11)): S.mix(em(24,up(0)-232,rr)&~LIT,'#ffcf7a',k)
    # the wet ground mirrors what is above it, pulled long; puddles on the roofs mirror the sky
    g=up(0)+10; keep=im.copy(); r=random.Random(4); blur=cv2.GaussianBlur(keep,(0,0),sigmaX=2.2,sigmaY=5)
    for y in range(g,H): j=y-g; row=np.roll(blur[max(0,g-14-j*7)],r.randint(-2,2),0); k=(.22 if y<up(0)+31 else .40)*(1. if y%3 else .7); m=WET[y]; im[y][m]=(im[y]*(1-k*.45)+row*k)[m]
    sk=PUD&~rooms; S.mix(sk,'#8f9ac0',.42); S.mix(sk&~np.roll(sk,1,0),'#d3d9ee',.45); q=random.Random(3); top=ROOFS&~sk
    for _ in range(420): x,y=q.randint(-LX,W-LX),q.randint(70,335); S.mix(rm(x,y,x+q.randint(3,11),y+1)&top,'#b9c6e2',.38)
    np.clip(im,0,255,out=im); return L,painted
def top_of(b,e=0):
    """The flat roof of a building, e in from its edges."""
    d=up(b[2])+10-Y; return (d>e)&(d<=60-e)&(X>=b[0]+30+3*e-3*d)&(X<b[1]-3*e-3*d)
def main():
    sky(); SKY=im.copy(); street(); crisp=lambda fn,r,a=.36: place(fn,5,2,a,HOME[r] if r else None)
    def lamps(r): [pend(x,up(r[2]+176)+11,up(r[2]+176)+38,*c) for q,ls,_,_,_,c in LAMPS if q is r for x,_ in ls]
    def add(r,fn): lamps(r); crisp(lambda:fn(up(r[2])),r)
    top=lambda b:ROOFS.__setitem__(top_of(b,3),True)
    # right to left, so that a nearer building covers what is behind it
    kinds={ONE:(3,0,2,0,5),TWO:(0,4,0,1,0)}; building(C,3,[(x,h+58,kinds[h][i]) for h in kinds for i,x in enumerate((1236,1340,1444,1548,1652))],0,[(36,258,1),(36,458,0),(36,658,1),(92,658,0),(92,58,0),(92,258,0),(92,458,4)],[(1640,('#8a4f4a','#c98a7c','#5f3337'))]); top(C)
    [window_out(C[0],h) for h in (42,THREE+42)]
    room(LIVING,paper(lambda x0,x1,y0,y1:H5.stripes('#e3b48c','#e9be98','#d9a87f',26)(x0,x1,y0,y1),('#8a5f45','#bd8c66')),lambda M:boards(M,up(THREE),7),sc_living,'#c39a78','#a07a62',mats=lambda M:H4.oval(1400,up(THREE),86,((1,'#ead9b4'),(.94,'#3f7f86'),(.78,'#f0dfba'),(.70,'#5f98a0'),(.40,'#f0dfba')),M)); opening(LIVING,THREE+42,-1); add(LIVING,living)
    room(LAUNDRY,H4.paper_bath,lambda M:slabs_floor(M,up(0)),sc_laundry,'#9cb8bd','#8d999a'); opening(LAUNDRY,42,-1); add(LAUNDRY,laundry)
    q=im.copy(); place(rain_cover,4,4,.36); LIT[(im!=q).any(2)]=False; HI[(im!=q).any(2)]=True; landing(B[1],C[0],THREE)
    building(B,11,[(636,58,0),(740,58,3),(960,58,4)],0,[(36,58,4),(36,258,1),(36,458,0),(92,58,0)],[(836,('#4f8574','#86b8a0','#355f54'))]); top(B); [window_out(B[0],h) for h in (ONE+42,TWO+42)]
    room(BEDROOM,paper(lambda x0,x1,y0,y1:sprigs('#b7a6cc','#bdadd1',('#d9cbe6','#f0d9a8','#8fa58c'),(34,26))(x0,x1,y0,y1),('#e6e0d6','#fbf7ee')),lambda M:boards(M,up(TWO),9),sc_bedroom,'#a294b8','#a07a62',mats=lambda M:H4.oval(856,up(TWO),96,((1,'#fffdf0'),(.93,'#8a6a9a'),(.72,'#f2dfc0'),(.62,'#a88ab8')),M)); look_out(BEDROOM,TWO+42,C[0]); opening(BEDROOM,TWO+42,-1); opening(BEDROOM,TWO+42,1); add(BEDROOM,bedroom)
    room(KITCHEN,kitchen_wall,lambda M:checks(M,up(ONE),'#ece6d6','#c98f6e'),sc_kitchen,'#d3bf96','#b39a84'); look_out(KITCHEN,ONE+42,C[0]); opening(KITCHEN,ONE+42,-1); opening(KITCHEN,ONE+42,1); add(KITCHEN,kitchen)
    q=im.copy(); place(roof_things,5,2,.36,top_of(B)); fresh((im!=q).any(2)); HI[(im!=q).any(2)&(top_of(B)|(Y<up(626)-40)|(X>900))]=True; landing(A[1],B[0],TWO+30)
    building(A,21,[(150,258,0),(254,258,2),(358,258,1),(150,458,3),(254,458,0),(358,458,0)],0,[(36,58,1),(36,258,0),(36,458,4),(92,58,1),(92,258,2),(92,458,0)]); top(A); q=im.copy(); place(hut,5,3,.36,top_of(A)); q=(im!=q).any(2); PUD[q]=ROOFS[q]=False
    room(SHOP,shop_wall,lambda M:checks(M,up(0),'#e6e4d2','#9db59a'),sc_shop,'#aebfa0','#a3ad98'); look_out(SHOP,42,B[0]); opening(SHOP,42,1); add(SHOP,shop); sign(); street_lamp(24)
    keep=im.copy(); L,painted=evening(SKY)
    # what goes over the cat: the near halves of the outside walls and the fronts of the buildings, by the walls in level.js
    walls=json.loads(subprocess.check_output(['node','-e','console.log(JSON.stringify(require("./level7/level.js").walls))'])); front=SILLS.copy(); outer={A[0],B[0],C[0]}; ends={r[1] for r in HOME}
    for w in walls:
        if not w['use'].split()[-1] in ('wall','roof','floor'): continue
        x0,x1,t,b=w['x0'],w['x1'],w['y0'],w['y1']
        if x0 in outer: k,v=side(x0); front|=(k>=-30)&(k<=0)&(v>=t)&(v<b)
        l=x0+30 if x0 in outer or x0 in ends else x0; e=x1+(30 if x1 in ends else 0); front|=rm(l,t+10,e,b+10)
    for a,b,h in ((A[1],B[0],TWO+30),(B[1],C[0],THREE)): front|=rm(a,up(h)+10,b+30,up(h)+19)
    for r in HOME: front&=~(HOME[r]&rm(r[0],up(r[2]+176)+10,r[1]+30,up(r[2])+10)&~SILLS)
    a=np.clip(im,0,255).astype(np.uint8); out='level7'; cv2.imwrite(f'{out}/house.png',a[...,::-1])
    for n,m in (('front',front),('near',NM)): q=np.dstack([a[...,::-1],m.astype(np.uint8)*255]); q[~m]=0; cv2.imwrite(f'{out}/{n}.png',q)
    cv2.imwrite('check/light/level7.png',np.dstack([np.clip(L*100+.5,0,255)[...,::-1],painted*255.]).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,9]); print(a.shape,int(front.sum()),int(NM.sum()))
if __name__=='__main__': main()
