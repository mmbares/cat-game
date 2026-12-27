"""The greenhouse of level 2: a peaked glass roof on a white frame, brick at the bottom, sawn open at the front like the houses."""
from base import *
import indoor as N, props as PR, facade as FC, home1 as A
from indoor import box3, grain, WD
W,H,LX=S.W,S.H,S.LX; P=Hn.P; up=lambda h:480-h
BACK,NEAR,FL,GY=472,492,480,500
L0,L1,R0,R1=1496,1556,1956,2016                 # far and near edge of the side you see: left wall (its outside), right wall (its inside)
FL_,FR=L1,R1+18; MF=(FL_+FR)//2; EAVE,RIDGE=242,157; BASE=452      # front corners, middle, and heights measured at the front
WHT=('#efece0','#fffef8','#c8c6b6','#96998e')
def stamp(m,c,line=K): f(ring(m),line); f(m,c)
def poly(*p): return pm(list(p))
def wallspace(XF): U=XF-1-X; return U,Y+U//3
def roof_y(x): return 232-85*(1-abs(x-1765)/239.)       # halfway back, where things hang
RAF=np.where(X<MF,EAVE-(X-FL_)*(EAVE-RIDGE)/float(MF-FL_),RIDGE+(X-MF)*(EAVE-RIDGE)/float(FR-MF)).round()
BR=('#c96f55','#c2664c','#d58062','#b85c46','#cc7a5c','#b4553f','#dd8d6b')
def brick(M,u,v,sh=(1,1,1)):
    v=v.astype(int); u=u.astype(int); row=v//6; w=u+(row%2)*7+7000; k=w//14; i=(k*7+row*5+(k*row)%3)%7; sh=np.array(sh)
    for n,c in enumerate(BR): im[M&(i==n)]=np.array(hx(c))*sh
    im[M&(v%6==0)]=np.minimum(255,im[M&(v%6==0)]*1.10); m=M&((v%6==5)|(w%14==0)); im[m]=np.array(hx('#8a5a4c'))*sh
WINS=((R1,382,452,1),(R1,250,306,1),(L1,336,406,-1))          # near edge of the wall, top and bottom of the opening measured there, which side is outdoors
def opening(XF,y0,y1): U,V=wallspace(XF); return (U>=-18)&(U<54)&(V>=y0)&(V<y1)
# ------------------------------------------------------------------ what you see through the glass, and the plants along it
def shell(out):
    inside=(X>=L0)&(X<FR)&(Y>=RAF)&(Y<NEAR); im[inside]=out[inside]; S.mix(inside,'#dff2ec',.40); up_=inside&(Y<BACK)
    for a,w in ((1500,30),(1548,9),(1690,40),(1748,10),(1880,26),(1926,8)): d=X+(Y-157)*.62; S.mix(up_&(d>a)&(d<a+w),'#ffffff',.20)
    # back wall: brick, a sill, then bars. The bars go on up under the roof
    b=inside&(Y>=BASE-15)&(Y<BACK); brick(b,X,Y,(1,1,1)); q=inside&(Y>=BASE-20)&(Y<BASE-15); f(ring(q)&inside,'#7f8a80'); f(q,WHT[0]); f(q&(Y<BASE-19),WHT[1])
    for x in range(1522,1960,52): m=inside&(X>=x)&(X<x+4)&(Y<BASE-20); f(ring(m)&(Y<BASE-20)&inside,'#8fa39a'); f(m,WHT[0]); f(m&(X<x+1),WHT[1]); f(m&(X>=x+3),WHT[2])
    for y,h in ((224,6),(276,3),(362,3)): m=inside&(Y>=y)&(Y<y+h); f(ring(m)&inside,'#8fa39a'); f(m,WHT[0]); f(m&(Y<y+1),WHT[1]); f(m&(Y>=y+h-1),WHT[2])
    f(inside&(Y==BACK-1),K)
def pot(x,y,w=11,h=13,c=('#c4694c','#e89672','#8a4640')): m=poly((x-w+1,y-h+4),(x+w-1,y-h+4),(x+w-4,y),(x-w+4,y)); f(ring(m),K); f(m,c[0]); f(m&(X<x-w+5),c[1]); f(m&(X>x+w-6),c[2]); m=rm(x-w,y-h,x+w,y-h+5); f(ring(m),K); f(m,c[0]); R(x-w,y-h,x+w,y-h+1,c[1]); R(x+w-3,y-h,x+w,y-h+5,c[2])
def leaf(x0,y0,x1,y1,w,c,l,d):
    """One big leaf from its stalk to its tip."""
    n=math.hypot(x1-x0,y1-y0); a,b=(x1-x0)/n,(y1-y0)/n; u=(X+.5-x0)*a+(Y+.5-y0)*b; v=-(X+.5-x0)*b+(Y+.5-y0)*a; t=np.clip(u/n,0,1); m=(u>0)&(u<n)&(np.abs(v)<w*np.sin(t*np.pi)**.7*(1-.25*t)); f(ring(m),'#1b4540'); f(m,c); f(m&(v*(1 if a>=0 else -1)<0),l); f(m&(np.abs(v)<.7),d); f(m&(np.abs(v)>=.7)&(np.floor(u-np.abs(v)*.8)%6==0),d)
def banana(x,y,h,seed):
    r=random.Random(seed); C=(('#5e9350','#8dba5c','#3a7350'),('#4f8a52','#7fb35a','#2f6448'),('#6fa055','#a3cc6c','#3f7a50'))
    for i,(dx,dy) in enumerate(((-34,-.45),(36,-.5),(-28,-.78),(30,-.82),(-14,-1.0),(16,-1.05),(1,-1.2))): f(ln(x,y-8,x+dx*.25,y+h*dy*.45),'#3a7350'); leaf(x+dx*.12,y+h*dy*.35,x+dx,y+h*dy,8.5,*C[r.randrange(3)])
    pot(x,y)
def vine_on(x,y0,y1,seed):
    """Runner beans climbing a string: thick at the bottom, loose at the top, with a few red flowers."""
    r=random.Random(seed); f(ln(x,y0-14,x,y1),'#cbbd92'); n=int((y1-y0)/9); foliage([(x+r.randint(-4,4),y1-4-q*9,3.6+4.6*(1-q/float(n))**.6+r.random()*1.6) for q in range(n)],.20,seed,0,6)
    for _ in range(5): a,b=x+r.randint(-7,7),r.randint(y0+8,y1-12); e=em(a,b,2,1.8); f(e,'#e8745c'); R(a,b-1,a+1,b,'#ffc0a0')
def scenery():
    vine_on(1584,262,BASE-6,1); [vine_on(x,y,BASE-6,x) for x,y in ((1722,300),(1738,340),(1850,290))]
    banana(1722,BACK-1,104,3); banana(1846,BACK-1,84,4); # nothing tall stands right behind the tomato bed, or it looks as if the plants were not in it
    foliage([(1590,440,14),(1604,430,12),(1582,420,11)],.11,96,0,6); pot(1592,BACK-1)
    # a vine that has got into the roof, with a few flowers
    r=random.Random(4); pts=[(x,roof_y(x)-6+r.randint(-2,7),r.randint(5,9)) for x in range(1560,2000,11)]; foliage(pts,.16,97,0,6); foliage([(1660,196+q*8,6-q*.5) for q in range(5)]+[(1882,196+q*8,6-q*.5) for q in range(4)]+[(1962,226+q*7,5) for q in range(4)],.18,98,0,6)
    for _ in range(26): x=r.randint(1570,1996); y=roof_y(x)+r.randint(-4,8); e=em(x,y,2.6,2.3); f(e,r.choice(('#f6a8b6','#fff3d3','#d8b4e6'))); R(x,int(y),x+1,int(y)+1,'#e8b95c')
def floor(M):
    """Pale paving, a little damp."""
    d=NEAR-Y; u=X+3*d; f(M,'#cfc6ae')
    for j in range(4):
        row=M&(Y>=BACK+5*j)&(Y<BACK+5*j+5); k=np.floor((u+(17 if j%2 else 0))/34.).astype(int)
        for t,c in enumerate(('#cfc6ae','#c6bda6','#d8d0b8')): f(row&((k*5+j*3)%3==t),c)
        f(row&(Y==BACK+5*j),'#e6dfc9'); f(row&(Y==BACK+5*j+4),'#97907c'); f(row&((u+(17 if j%2 else 0))%34<2),'#a59d88')
    n=noise(22,5,45,2); S.mix(M&(n>.24),'#8fb3a8',.35)
def side_glass(XF,out,bottom,sh=1.,tint='#cfe9e4'):
    """One long wall: panes in a white frame on a brick base."""
    U,V=wallspace(XF); F=(U>=0)&(U<60)&(V>=EAVE)&(V<bottom); f(ring(F),K); im[F]=out[F]; S.mix(F,tint,.46); d=X*.9+Y*.9; [S.mix(F&(np.mod(d-a,96)<w),'#ffffff',.26) for a,w in ((10,13),(30,4))]
    b=F&(V>=BASE+5); brick(b,U,V-BASE-5,(.93*sh,.90*sh,.93*sh)); S.mul(b&(V<BASE+10),(.80,.78,.84))
    def bar(m,hi,lo): f(ring(m)&F,'#7f8f88'); f(m,WHT[0]); f(m&hi,WHT[1]); f(m&lo,WHT[2])
    for u in (18,38): bar(F&(U>=u)&(U<u+3)&(V<BASE),U==u+2,U==u)
    for y in ((290,) if XF==L1 else (344,)): bar(F&(V>=y)&(V<y+3),V==y,V==y+2)
    for X_,y0,y1,w in WINS:
        if X_==XF: bar(F&(V>=y0-6)&(V<y0),V<y0-4,V>=y0-1); bar(F&(V>=y1)&(V<y1+5),V<y1+1,V>=y1+4)
    bar(F&(V>=BASE)&(V<BASE+5),V<BASE+1,V>=BASE+4); bar(F&(V<EAVE+6),V<EAVE+2,V>=EAVE+5); bar(F&(U>=55)&(V<BASE),U>=59,U==55); bar(F&(U<4)&(V<BASE),U==3,U==0)
    return F
def cut_open(XF,y0,y1,way,out,inside_):
    """An opening: the pane has been slid away, so there is nothing in it but daylight. A plain board lines the far side, as deep as the wall is thick."""
    U,V=wallspace(XF); O=opening(XF,y0,y1); src=out if way>0 else inside_; im[O]=src[O]; k=(.40*np.clip(U/44.,0,1) if way>0 else np.full(U.shape,.30))[...,None]; im[O]=(im*(1-k)+hx('#fff1c4')*k)[O]          # brightest at the far side, fading out where the wall is sawn off
    xj=XF-54; J=rm(xj,y0-18,xj+18,y1-18)&O; f(ring(J)&O,'#6b6a5c'); f(J,WHT[0]); f(J&(X<xj+1),WHT[1]); f(J&(X>=xj+8)&(X<xj+10),WHT[2]); f(J&(X>=xj+15),WHT[2]); S.mix(J,'#ffe9b0',.30); S.mul(O&(V<y0+4)&(U>=0),(.80,.82,.88)); f(O&(V<y0+1)&(U>=0),K); f(O&(U>=53),K)
def slid(XF,y0,y1):
    """The pane that was in the hole, pushed up behind the one above it, or down behind the one below. Its frame shows through the glass."""
    U,V=wallspace(XF); a,b=(y0-52,y0-8) if y0>300 else (y1+9,y1+53); G=(U>=5)&(U<54)&(V>=a)&(V<b); S.mix(G,'#a9d3d8',.42); fr=G&((U<8)|(U>=51)|(V<a+3)|(V>=b-4)); f(fr,WHT[0]); f(fr&((V<a+1)|(U==7)|(U==53)),WHT[1]); f(fr&((V>=b-1)|(U==5)|(U==51)),WHT[2]); f(ring(G)&(U>=0)&(U<60),'#7f8f88'); d=X*.9+Y*.9; S.mix(G&~fr&(np.mod(d-8,60)<8),'#ffffff',.42)
    h=(U>=24)&(U<35)&(V>=(b-3 if y0>300 else a+1))&(V<(b-1 if y0>300 else a+3)); f(h,'#e8b95c')
def ledges():
    """Narrow boards along the bottom of each opening, hardly wider than the wall."""
    for XF,y0,y1,w in WINS: S.mul(rm(XF-3,y1+5,XF+22,y1+9)&(X<FR+6),(.70,.72,.78)); shelf(XF-6,XF+24,y1,5,18,'#f7f4e8','#ffffff','#dedbcb','#96998e',skew=0)
def near_mask():
    """What the game draws over the cat: the sawn edge of each side wall, the near end of its ledges and the corner of the brick foot."""
    o={}
    for n,XF,x1 in (('postL',L1,FL_+19),('postR',R1,FR+5)):
        m=rm(XF-1,EAVE-6,XF+19,NEAR+(21 if n=='postR' else 0))&(Y>=RAF+9)
        for X_,y0,y1,w in WINS:
            if X_==XF: m&=~((Y>=y0)&(Y<y1))
        for X_,y0,y1,w in WINS:
            if X_==XF: m|=rm(XF-7,y1-1,XF+25,y1+6)
        if n=='postR': m|=rm(XF-1,NEAR,FR+4,513)
        o[n]=m
    return o
def roof():
    """Its left slope, seen from above. The right one is exactly edge-on, so all you see of it is the rafter."""
    G=poly((FL_-60,EAVE-20),(MF-60,RIDGE-20),(MF,RIDGE),(FL_,EAVE)); f(ring(G),K); S.mix(G,'#d5ece8',.66); n=X*.5+Y*1.5; [S.mix(G&(np.mod(n-a,110)<w),'#ffffff',.42) for a,w in ((0,16),(24,5))]
    for i in range(1,8):
        x=FL_+(MF-FL_)*i/8.; y=EAVE+(RIDGE-EAVE)*i/8.; l=ln(x-60,y-20,x,y); f(np.roll(l,1,0)&G,'#8fa39a'); f(l&G,WHT[1]); f(np.roll(l,-1,0)&G,WHT[0])
    l=ln(FL_-30,EAVE-10,MF-30,RIDGE-10); f(np.roll(l,2,0)&G,'#8fa39a'); f(np.roll(l,1,0)&G,WHT[2]); f(l&G,WHT[1])
    # ridge and gutter
    for (x0,y0),(x1,y1),t in (((MF-60,RIDGE-20),(MF,RIDGE),4),((FL_-62,EAVE-21),(FL_-1,EAVE),5)):
        m=np.zeros((H,W),bool)
        for k in range(t): m|=ln(x0,y0-t//2+k,x1,y1-t//2+k)
        f(ring(m),K); f(m,WHT[0]); f(ln(x0,y0-t//2,x1,y1-t//2),WHT[1]); f(ln(x0,y0-t//2+t-1,x1,y1-t//2+t-1),WHT[2])
def front():
    """Where the saw went through: white posts and rafters, brick at the foot."""
    M=(X>=FL_-6)&(X<FR+6)&(Y>=RAF-1)&(Y<RAF+10); f(ring(M),K); f(M,WHT[0]); d=Y-RAF; f(M&(d<=0),WHT[1]); f(M&(d>=7),WHT[2]); f(M&(d==3),'#dedbcb'); f(M&((np.abs(X-MF)<1)),'#a9a897')
    for x0 in (FL_,FR-18):
        m=rm(x0,EAVE+8,x0+18,NEAR+4)&(Y>=RAF+10)
        for XF,y0,y1,w in WINS:
            if XF==x0: m&=~((Y>=y0)&(Y<y1))
        f(ring(m)&~M&(Y<NEAR+4),K); f(m,WHT[0]); f(m&(X<x0+2),WHT[1]); f(m&(X>=x0+15),WHT[2]); f(m&((X==x0+6)|(X==x0+11)),'#dcd9ca'); f(m&((X==x0+7)|(X==x0+12)),WHT[1]); b=m&(Y>=BASE+5); brick(b,X-x0,Y-BASE-5,(1.06,1.04,1.02)); R(x0,BASE,x0+18,BASE+4,WHT[1]); R(x0,BASE+3,x0+18,BASE+4,WHT[3]); f(rm(x0-1,BASE-1,x0+19,BASE)|rm(x0-1,BASE+4,x0+19,BASE+5),K)
    e=em(MF,RIDGE-7,5); stamp(rm(MF-4,RIDGE-3,MF+5,RIDGE+2),WHT[0]); f(grow(e),K); f(e,WHT[0]); f(em(MF-1.4,RIDGE-8.6,2),'#ffffff'); stamp(rm(MF,RIDGE-17,MF+1,RIDGE-12),'#e8b95c')
    f(rm(FL_,NEAR,FR,NEAR+1),K); m=rm(FL_-3,NEAR+1,FR+3,NEAR+6); f(ring(m),K); f(m,'#dfe3d6'); R(FL_-3,NEAR+1,FR+3,NEAR+2,'#fbfbf0'); R(FL_-3,NEAR+5,FR+3,NEAR+6,'#a3aea7'); [R(x,NEAR+2,x+1,NEAR+6,'#a3aea7') for x in range(FL_+34,FR,46)]
    b=rm(FL_,NEAR+7,FR,512); f(ring(b)&(Y>=NEAR+7),K); brick(b,X,Y-NEAR-7,(1.02,1.0,1.0))
# ------------------------------------------------------------------ furniture
def low_pots(): Q_=im.copy(); clay(1640,453,2); clay(1662,453,3); clay(1684,453,1); m=np.abs(im-Q_).sum(-1)>0; Q.push(m,'#8fb0a4',.86,.92,.72,.05) if tuple(im[0,0])!=(255,0,255) else None
def bench():
    x0,x1,py=1610,1700,up(72); A.frame(x0,x1,py+6,apron=9,low=lambda:(shelf(x0+1,x1-3,456,5,5,*Hn.WOOD,seed=5),low_pots())); shelf(x0,x1,py+3,6,7,*Hn.WOOD,seed=8); grain(x0+12,py+5,x1+8,py+8,9,('#8a5c42','#c4926a'),4)
def bench_back():
    """The board behind the bench, with the hand tools hung on it."""
    y=up(72)-30; box3(1600,y,1690,y+30,'#a5734f','#d9a472','#6f4836'); [R(1601,q,1689,q+1,'#7d5139') for q in (y+10,y+20)]; [R(1601,q,1689,q+1,'#c08a60') for q in (y+11,y+21)]
    for x,k in ((1616,0),(1630,1)):
        f(grow(ln(x,y+3,x,y+13,t=2)),K); f(ln(x,y+3,x,y+13,t=2),'#e8b95c'); m=poly((x-3,y+14),(x+4,y+14),(x+3,y+22),(x+.5,y+26),(x-2,y+22)) if k==0 else (rm(x-4,y+14,x+5,y+17)|rm(x-4,y+14,x-2,y+25)|rm(x,y+14,x+2,y+25)|rm(x+3,y+14,x+5,y+25)); f(ring(m),K); f(m,'#a9b9bd'); f(m&(X<x),'#eef4f2')
def clay(x,y,n,w=8):
    for i in range(n): q=y-i*5; m=poly((x-w,q-9),(x+w,q-9),(x+w-2,q),(x-w+2,q)); f(ring(m)&(Y<=q),K); f(m,'#c4694c'); f(m&(X<x-w+4),'#e89672'); f(m&(X>x+w-5),'#8a4640'); R(x-w,q-9,x+w,q-7,'#e89672'); R(x-w,q-7,x+w,q-6,'#8a4640')
def seedlings(x0,x1,y,seed=1):
    r=random.Random(seed); m=rm(x0,y-6,x1,y); f(ring(m)&(Y<y),K); f(m,'#46555e'); R(x0,y-6,x1,y-5,'#7f929b'); [R(x,y-5,x+1,y,'#2f3b43') for x in range(x0+6,x1,7)]
    for x in range(x0+3,x1-1,7): h=r.randint(4,8); R(x,y-6-h,x+1,y-6,'#6fa055'); f(em(x-1.5,y-7-h,2.2,1.4),'#8dba5c'); f(em(x+2.5,y-7-h,2.2,1.4),'#bdd873')
def stand():
    x0,x1,py=1752,1826,up(48); c=(('#5f9a86','#a4d0bd','#3b6a5b'),('#4b7c6c','#6fa593','#2c5146')); A.frame(x0,x1,py+6,*c,apron=0,low=lambda:(shelf(x0+1,x1-3,462,5,5,'#a4d0bd','#d5eee2','#5f9a86','#2c5146'),seedlings(1770,1794,459,1),seedlings(1798,1822,459,2))); shelf(x0,x1,py+3,6,6,'#b7ddcc','#e6f6ee','#5f9a86','#2c5146'); d=py+3-Y; [f((d>0)&(d<=6)&(np.abs(X-q+3*d)<1)&(X>x0-8)&(X<x1+8),'#7fb8a2') for q in range(x0+20,x1+8,12)]
def tomatoes():
    """Three tomato plants, each tied to a stake that stands in the soil. Painted after the bed, because they grow in it."""
    keep=im.copy(); S.mul(em(1901,445,28,2.4)&(Y<449),(.66,.66,.70)); r=random.Random(12)
    for n,(x,top) in enumerate(((1880,366),(1900,356),(1920,368))):
        g=446-(n%2); f(grow(ln(x,top,x,g,t=2))&(Y<=g),K); f(ln(x,top,x,g-1,t=2),'#d9b27a'); R(x,top,x+1,g,'#f0d2a0')
        for y in range(top+8,g-1): q=int(round(2.2*np.sin((y+n*5)*.24))); R(x+q,y,x+q+2,y+1,'#4f7f44' if y%5 else '#8dba5c')
        [f(em(x+.5,g,4.5,1.6)&(Y<449),'#4f3529')]; f(ln(x-1,g-1,x-6,g-6)|ln(x+2,g-1,x+7,g-7),'#5e9350')
        foliage([(x-5,426,7),(x+6,419,7),(x-4,407,7.5),(x+5,397,7),(x-3,385,6.5),(x+2,top+8,5.5)],.15,90+n,0,6)
    m=(Y>=449)&(X>1850)&(X<1960); im[m]=keep[m]
    for x,y in ((1874,430),(1887,424),(1878,410),(1885,398),(1876,388),(1894,430),(1907,421),(1896,407),(1906,399),(1898,386),(1914,430),(1927,422),(1916,409),(1926,399),(1918,387)):
        c=r.choice((('#d9493f','#ffb09c','#a63338'),('#d9493f','#ffb09c','#a63338'),('#efa73c','#ffe3a0','#b9742c'))); e=em(x,y,3.6); f(grow(e),'#1b4540'); f(e,c[0]); f(e&(X+Y>x+y+2.4),c[2]); f(em(x-1,y-1.2,1.3),c[1]); R(x-1,y-4,x+2,y-3,'#8dba5c')
def bed():
    x0,x1,py=1870,1932,up(34); F,T,E,v,dep=FC.blockL(x0+12,x1+12,py+4,FL-1,9,'#b98a5e','#d3b18a','#7d5a3e','#f0d2a0','#96714f'); a,b,y=x0+12,x1+12,py+4
    for q in (y+10,y+20): R(a,q,b,q+1,'#7d5a3e'); R(a,q+1,b,q+2,'#d3a878'); f(E&(v==q),'#5a4030')
    grain(a+7,y+3,b-7,FL-3,12,('#a0764f','#cf9f70'),5)
    for x in (a,b-6): R(x,y,x+6,FL-1,'#a87c54'); R(x,y,x+1,FL-1,'#e0b88a'); R(x+5,y,x+6,FL-1,'#6b4a34'); [R(x+2,q,x+4,q+1,'#e8eeea') for q in (y+5,y+15,y+25)]
    q=T&(dep>=3)&(dep<=7)&(X+3*dep>a+6)&(X+3*dep<b-5); f(q,'#6b4a3a'); f(q&((X*3+Y*7)%11<3),'#8a6248'); f(T&(dep==1),'#f4d8ae'); f(E&(v>FL-5),'#5a4030')
def hang_shelf():
    x0,x1,py=1776,1850,up(156)
    for x in (x0-2,x1-8): f(ln(x,roof_y(x)+2,x,py),'#7d6a4c')
    shelf(x0,x1,py+3,5,6,*Hn.WOOD,seed=8)
    for x in (x0+12,x1+6): f(grow(ln(x,roof_y(x)+8,x,py+4)),K); f(ln(x,roof_y(x)+8,x,py+4),'#d9b27a'); e=em(x+.5,py+5,2); f(grow(e),K); f(e,'#e8b95c')
def hang_basket():
    """A wire basket lined with coconut fiber. The cat sits on the packed soil."""
    cx,py=1916,up(184); y=py+1; b=(((X+.5-cx)/19.)**2+((Y+.5-y)/17.)**2<=1)&(Y>=y); f(ring(b),K); f(b,'#a8764a'); f(b&(X<cx-9),'#cf9c68'); f(b&(X>cx+9),'#7a5236'); f(b&((X*2+Y*5)%7==0),'#8a5e3c'); f(b&((X+Y)%9==0),'#46555e'); f(b&((X-Y)%9==0),'#46555e'); f(b&(np.hypot((X+.5-cx)/19.,(Y+.5-y)/17.)>.93),'#46555e')
    e=em(cx,y,19.5,4.2); f(ring(e),K); f(e,'#d9b27a'); f(e&(Y<y-2),'#f3d9a4'); q=em(cx,y+.2,15.5,2.6); f(q,'#7a563f'); f(q&((X*3+Y*7)%11<3),'#94694c')
def basket_leaves():
    """Petunias planted at both ends of the basket. They start in the soil and hang over the rim. The middle is where the cat fits."""
    foliage([(1901,294,4),(1897,299,5),(1893,307,5),(1892,316,4.4),(1894,324,3.4),(1931,294,4),(1935,299,5),(1938,307,4.6),(1937,315,3.6)],.22,41,1,7)
    for x,y,k in ((1899,293,0),(1892,302,1),(1896,310,0),(1891,318,0),(1933,293,1),(1939,302,0),(1935,310,1)):
        c=(('#f6a8b6','#ffd3da'),('#fffdf0','#ffffff'))[k]; e=em(x+.5,y+.5,2.7,2.5); f(grow(e),'#1b4540'); f(e,c[0]); f(em(x,y,1.4),c[1]); R(x,y,x+1,y+1,'#c98a35')
def chains():
    cx,py=1916,up(184); t=roof_y(cx)+4
    for x in (cx-17,cx+17,cx+3): m=ln(cx,t,x,py-(2 if x!=cx+3 else -2)); f(grow(m),K); f(m,'#c9d4d3')
    f(em(cx+.5,t,2.6),K); f(em(cx+.5,t,1.6),'#e8b95c')
def paint(H2):
    out=H2.OUT[:,::-1]; Q.P[2:]=P[2:]; keep=im.copy(); T1='#8fb0a4'
    shell(out); ins=(X>=L0)&(X<FR)&(Y>=RAF)&(Y<NEAR); layer=A.layer; layer(scenery,ins&(Y<BACK)); Q.push(ins&(Y<BACK),T1,P[2]*1.02,P[3]*1.0,.84)
    U,V=wallspace(R1); sideR=(U>=0)&(U<60)&(V>=EAVE)&(V<NEAR); fl=ins&(Y>=BACK)&~sideR; floor(fl); f(ins&(Y==BACK-1)&~sideR,K); S.mul(fl&(Y<BACK+3),(.70,.70,.76)); Q.push(fl,'#a09a86',.84,.94,.9,0)
    [S.mix(poly((x,158),(x+w,158),(x+w-190,NEAR),(x-190-20,NEAR))&ins&(Y>=RAF),'#fff6cf',k) for x,w,k in ((1800,46,.10),(1880,30,.09),(1980,60,.08))]
    inner=im.copy(); F=side_glass(R1,out,NEAR,.94); Q.push(F,T1,.80,.94,.9,.03); [cut_open(*w,out,inner) for w in WINS[:2]]
    w=ins&(Y<BACK); add=lambda fn,sx=5,sy=3,a=.40,only=None: place(fn,sx,sy,a,w if only is None else only); soft=lambda fn,k=.84,sx=3,sy=2: PR.soft(fn,T1,k,.92,sx,sy,.30,ins)
    A.FL=FL; soft(bench_back,.80); soft(chains,.96,2,1)
    add(lambda:A.wshelf(1636,1732,up(192),7),3,6); soft(lambda:clay(1722,up(192)+1,3),.88,2,1); add(hang_shelf,3,6); soft(lambda:(seedlings(1774,1794,up(156)+1,3),seedlings(1828,1851,up(156)+1,4)),.90,2,1); add(hang_basket,3,5); soft(basket_leaves,.94,2,1)
    add(bed,5,2,.40,ins); soft(tomatoes,.86); add(stand,4,2,.36,ins); add(bench,4,2,.36,ins); soft(lambda:(clay(1622,up(72)+1,2,7),clay(1638,up(72)+1,1,7)),.88,2,1)
    inner=im.copy(); O=side_glass(L1,inner,512,1.0,'#d5ece8'); cut_open(*WINS[2],out,inner); im[(X<L0-1)&(Y>200)]=keep[(X<L0-1)&(Y>200)]
    [slid(*w[:3]) for w in WINS]; roof(); front(); ledges(); H2.NEAR_=near_mask()
    # the rain barrel and the grass stand in front of the corner of the wall
    q=rm(1450,425,1512,512); d=np.abs(H2.WITH-H2.WITHOUT).sum(-1)>0; im[q&d]=H2.WITH[q&d]
    for r_,a_ in ((56,.13),(42,.16),(30,.20)): S.mix(em(1669,268,r_,r_*.76)&(Y<286)&(Y>RAF+10),'#fff6c8',a_)
