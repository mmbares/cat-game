"""Everything that stands in the back yard of level 2. home2.py calls paint(). Heights: up(h) is h above the indoor floor; the grass is up(-20)=500."""
from base import *
import os
import scene, indoor as N, props as PR, facade as FC, home1 as A
from indoor import box3, grain, WD
W,H,LX=S.W,S.H,S.LX; P=Hn.P; GY=500; up=lambda h:480-h
def stamp(m,c,line=K): f(ring(m),line); f(m,c)
def poly(*p): return pm(list(p))
def top_of(x0,x1,py,r,y1,front,top,sidec,hi=None,edge=None): return FC.blockL(x0+int(1.5*r),x1+int(1.5*r),py+r//2,y1,r,front,top,sidec,hi,edge)
def ground(x0,x1,k=.62): S.mul(em((x0+x1)/2.+5,GY+3,(x1-x0)/2.+10,5.5)&(Y>=488),(k,k+.04,k+.04))
def foot(m,y=503,seed=1):
    """A few blades of grass grow over the bottom edge of things that stand on the lawn."""
    r=random.Random(seed); ys,xs=np.where(m); a,b=xs.min()-LX,xs.max()-LX
    for x in range(a,b,3):
        if r.random()<.62: h=r.randint(1,4); R(x,y-h+1,x+1,y+2,r.choice(('#97c267','#7fae58','#a9d076','#6f9f50')))
# ------------------------------------------------------------------ the laundry corner
def aircon():
    F,T,E,v,dep=top_of(594,650,up(60),9,503,'#c9d3cf','#eef3ee','#93a3a6','#ffffff','#cfd8d5'); a,b,y=607,663,up(60)+4; f(T&(dep==1),'#ffffff')
    G=rm(a+5,y+7,b-5,496); f(ring(G)&F,'#5f7378'); f(G,'#8a9a9d'); [f(G&(Y==q),'#dfe6e2') for q in range(y+8,496,5)]; [f(G&((Y==q+2)|(Y==q+3)),'#4a5c64') for q in range(y+8,493,5)]; [R(x,y+7,x+2,496,'#b3bfbd') for x in (a+18,b-20)]
    g=E&(v>=y+7)&(v<496)&(X<a-4)&(X>a-24); f(g,'#6f8085'); f(g&((v-y-8)%5==0),'#b3bfbd'); f(g&(((v-y-8)%5==2)|((v-y-8)%5==3)),'#3d4d55'); f(F&(Y>=498),'#7d8d90'); f(E&(v>=498),'#5f7378')
    # the fan under its round grille
    c=(a+b)/2.-13; e=em(c,up(60),20,4.2); f(grow(e)&T,'#5f7378'); f(e,'#4a5c64'); f(e&(((X+.5-c)/20.)**2+((Y+.5-up(60))/4.2)**2>.62),'#aab8b7'); f(e&(((X+.5-c)/20.)**2+((Y+.5-up(60))/4.2)**2>.62)&((X.astype(int))%4==0),'#5f7378'); f(em(c,up(60),12,2.4)&((X+Y*3)%6<2),'#7d8d90'); f(em(c,up(60),3.4,1.2),'#e8eeea')
    q=rm(b-19,489,b-8,494); f(q,'#e8b95c'); R(b-19,489,b-8,490,'#ffe08a')
def flowers():
    """Flowers that grow out of the soil in the planter, so this is painted after the planter. Drawn for a planter at 712 to 756."""
    clip=im.copy(); base=lambda x:461+(1 if x%3 else 0); r=random.Random(6)
    S.mul(em(733,460.5,19,2.6),(.66,.66,.70))                                            # the shade under the leaves, on the soil
    spots=((716,433,1),(722,441,2),(727,426,0),(733,436,1),(738,424,2),(743,433,0),(749,439,1),(730,445,0),(741,446,2),(719,449,0),(752,448,2))
    for x,y,k in spots:                                                                  # each stem starts in the soil
        gx=x*.72+734*.28; [R(int(round(gx+(x-gx)*t)),int(462-(462-y)*t),int(round(gx+(x-gx)*t))+1,int(462-(462-y)*t)+2,'#3f7048') for t in np.arange(0,1,.06)]
    foliage([(718,455,6.5),(727,453,7.5),(737,452,7.5),(746,454,7)],.16,61,0,6)
    m=(Y>=463)&(X>690)&(X<775)&(Y<475); im[m]=clip[m]                                     # nothing grows through the front board
    for x,y in ((715,461),(724,462),(733,462),(742,462),(750,461)): f(ln(x,y-6,x-3,y-9)|ln(x,y-6,x+3,y-10)|ln(x,y,x,y-6),'#5e9350'); R(x-3,y-9,x-2,y-8,'#a7cf68')
    foliage([(757,462,4.6),(760,467,4),(761,473,3)],.24,63,1,7)                          # one trails over the corner
    for x,y,k in spots+((760,469,1),(756,460,0)):
        c=(('#f6a8b6','#ffd3da','#c9607a'),('#ffd75e','#fff0a8','#c98a35'),('#fffdf0','#ffffff','#c9c3ae'))[k]; e=em(x+.5,y+.5,3.6,3.2); f(grow(e),K); f(e,c[0]); f(em(x-.3,y-.4,2),c[1]); f(e&(Y>y+1),c[2]); R(x,y,x+1,y+1,'#c98a35' if k!=1 else '#8a5a2c')
def planter():
    F,T,E,v,dep=top_of(712,756,up(18),7,503,'#3f8f97','#7cc4b8','#256069','#a9e0d4','#5fb0aa'); a,b,y=722,766,up(18)+3; [f(F&(Y==q),'#2d747c') for q in (y+13,y+26)]; [f(F&(Y==q+1),'#5fb0aa') for q in (y+13,y+26)]; [f(E&(v==q),'#1b4a52') for q in (y+13,y+26)]; R(a,498,b,503,'#256069')
    for x in (a,b-5): R(x,y+4,x+5,503,'#3a868e'); R(x,y+4,x+1,503,'#7cc4b8'); R(x+4,y+4,x+5,503,'#256069'); [R(x+2,q,x+3,q+1,'#d3e8e2') for q in (y+8,y+20,y+33)]
    f(F&(Y<y+4),'#5fb0aa'); R(a,y,b,y+1,'#c4efe4'); R(a,y+4,b,y+5,'#1b4a52'); q=T&(dep>=2)&(dep<=6)&(X+3*dep>a+4)&(X+3*dep<b-3); f(q,'#6b4a3a'); f(q&((X*3+Y*7)%11<3),'#8a6248')
def pole(x,y=364):
    """T-shaped steel post for the clothesline. Its arm runs back like everything else."""
    c,l,d='#dfe5de','#ffffff','#93a19f'; m=rm(x-2,y,x+3,503); f(ring(m)&(Y<503),K); f(m,c); R(x-2,y,x-1,503,l); R(x+1,y,x+3,503,d); [R(x-2,q,x+3,q+1,d) for q in (430,)]
    u=x+12-X; V=Y+np.floor(u/3.); q=(u>=0)&(u<26)&(V>=y+1)&(V<y+6); f(ring(q),K); f(q,c); f(q&(V<y+2),l); f(q&(V>=y+5),d); [ (f(grow(em(a,b,1.6)),K),f(em(a,b,1.6),'#e8b95c')) for a,b in ((x+10,y+4),(x-10,y-3))]
def clothesline():
    y=lambda x:370+12*(1-(2*(x-706)/206.-1)**2); [pole(x) for x in (912,706)]
    for x in range(706,913): q=int(round(y(x))); R(x,q-1,x+1,q+3,K)
    for x in range(706,913): q=int(round(y(x))); R(x,q,x+1,q+1,'#fffdf0'); R(x,q+1,x+1,q+2,'#cfc6ac')
# ------------------------------------------------------------------ the patio
WHT=(('#f1ede0','#ffffff','#b9b7a6'),('#c4c2b2','#e2e0d2','#94948a'))
def patio_chair(x0,x1): A.chair(x0,x1,up(15),('#3f8f97','#7cc4b8','#2d747c','#1b4a52')); y=up(15); d=y+3-Y; [f((d>0)&(d<=5)&(np.abs(X-q+3*d)<1)&(X>x0-6)&(X<x1+7),'#5fb0aa') for q in range(x0+16,x1+8,8)]
def chair_legs_white(fn): old=A.WD.copy(); fn()
def patio_table():
    x0,x1,py=1008,1092,up(36); A.frame(x0,x1,py+6,*WHT,foot=GY+1,apron=8,ac=('#d3d1c2','#a5a497')); shelf(x0,x1,py+3,6,7,'#f7f4ea','#ffffff','#dedbcd','#a5a497'); d=py+3-Y
    for k in (2,4,6): f((d==k)&(X>=x0+13-3*d)&(X<x1+8-3*d),'#d3d1c2')
    # an umbrella pole hole, and the napkins
def sweep(prof,x0,x1,y,pal,side,edge):
    """A shape that keeps the same outline all the way across, such as a barrel or a grill lid. prof: (depth, height) from the front bottom, over the top, to the back.
    Depth runs up and to the left like everything else."""
    pts=[(d,h) for d,h in prof]; sm=[]
    for (d0,h0),(d1,h1) in zip(pts,pts[1:]):
        n=max(2,int(abs(d1-d0)*3+abs(h1-h0)*3)); sm+=[(d0+(d1-d0)*k/n,h0+(h1-h0)*k/n,np.arctan2(d1-d0,h1-h0)) for k in range(n)]
    sm.append(pts[-1]+(sm[-1][2],)); E=pm([(x0-3*d,y-h-d) for d,h in pts]+[(x0-3*pts[-1][0],y-pts[-1][0]),(x0,y)]); M=np.zeros((H,W),bool); ang=np.zeros((H,W),np.float32)
    for d,h,a in sm:
        if a>np.pi/2+.2: continue
        q=int(np.floor(y-h-d)); r_=rm(int(round(x0-3*d)),q,int(round(x1-3*d)),q+1); M|=r_; ang[r_]=a
    E&=~M; f(ring(M|E),K); f(E,side); i=np.clip((ang/(np.pi/2)*(len(pal)-1)).round().astype(int),0,len(pal)-1)
    for n,c in enumerate(pal): f(M&(i==n),c)
    f(E&(np.roll(M,-1,1)|np.roll(M,1,0)),edge); f(M&~np.roll(M,-1,1),pal[0]); return M,E
def grill():
    """A gas grill with its lid shut: a steel cabinet on casters, a panel with knobs, a curved lid and one side shelf. Everything is as deep as everything else, so the parts line up."""
    a,b=1249,1291; T0=446; st=('#c3cdcc','#e9efec','#8a999c','#5f7076')
    for x,y,r_ in ((a-19,493,3.4),(a+6,500,4),(b-6,500,4)): e=em(x,y,r_); f(grow(e),K); f(e,'#33424a'); f(em(x,y,r_*.42),'#c9d4d3')
    # the cabinet: two doors
    F,T,E,v,dep=FC.blockL(a,b,T0+13,497,9,st[0],st[1],st[2],st[1],'#aebabb'); f(E&(v>=494),st[3]); R(a,494,b,497,'#93a1a3')
    for x0,x1 in ((a+3,a+20),(a+22,b-3)): m=rm(x0,T0+17,x1,492); f(ring(m),'#7b8b8f'); f(m,'#d5dedb'); R(x0,T0+17,x1,T0+18,'#f3f7f4'); R(x0,T0+17,x0+1,492,'#f3f7f4'); R(x1-1,T0+18,x1,492,'#a9b6b6'); R(x0,491,x1,492,'#a9b6b6')
    for x in (a+16,a+24): m=rm(x,T0+21,x+2,T0+33); f(ring(m),'#46555e'); f(m,'#6d7f88')
    # the panel with the knobs, dark like the lid
    F,T,E,v,dep=FC.blockL(a,b,T0,T0+13,9,'#46555e','#5a6b74','#3b4851','#7f929b','#4f5e67'); R(a,T0+11,b,T0+13,'#303c44')
    for x in (a+7,a+17,a+27): f(em(x,T0+6,3.7),K); f(em(x,T0+6,2.8),'#dfe7e4'); f(em(x-.5,T0+5.4,1.2),'#ffffff'); R(x,T0+3,x+1,T0+6,'#d9695a')
    m=rm(b-9,T0+4,b-4,T0+9); f(ring(m),K); f(m,'#ffd98c'); R(b-9,T0+4,b-4,T0+5,'#fff0c0')
    # the lid
    prof=[(0,0),(0,13)]+[(4*(1-np.cos(t)),13+16.5*np.sin(t)) for t in np.linspace(.12,np.pi/2,14)]+[(9,29.5)]
    M,E=sweep(prof,a,b,T0,('#46555e','#4d5d67','#5d6f79','#7b8e97','#a7b6bb','#97a8ae','#8497a0'),'#3b4851','#7f929b'); f((M|E)&(Y>=T0-2+0*X)&(X>=a),'#303c44')
    h=rm(a+6,T0-9,b-6,T0-6); f(rm(a+7,T0-6,b-5,T0-4)&M,'#36434b'); [stamp(rm(x,T0-10,x+3,T0-4),'#8d9ea2') for x in (a+6,b-9)]; stamp(h,'#eef3f0'); R(a+6,T0-7,b-6,T0-6,'#9fb0b3')
    c=(a+b)/2.-2; e=em(c,T0-16,4.4,4.2); f(grow(e),K); f(e,'#fbf6e4'); f(ln(int(c),T0-16,int(c)+2,T0-19),'#d9695a')
    # the side shelf, with the tools hanging from it
    shelf(1204,1236,up(38)+3,4,6,*('#c9d4d3','#f4f8f6','#8d9ea2','#5f7378'))
    m=A.rrect(1204,430,1211,441,2); f(ring(m),K); f(m,'#e9ece4'); f(m&(X>1208),'#b7c2c0'); f(m&(Y<434),'#8d9ea2'); f(m&(Y<434)&(X<1207),'#c9d4d3')          # a salt shaker, right at the back
    for x,k in ((1218,0),(1229,1)):
        f(grow(ln(x,449,x,464,t=2)),K); f(ln(x,449,x,464,t=2),'#a5714c' if k==0 else '#c9d4d3'); f(rm(x,449,x+1,464),'#d6a273' if k==0 else '#f4f8f6'); m=rm(x-3,464,x+5,474) if k==0 else (rm(x-3,464,x+5,467)|rm(x-3,464,x-1,474)|rm(x+3,464,x+5,474)); f(ring(m),K); f(m,'#c9d4d3'); f(m&(X<x-1),'#f4f8f6')
        if k==0: [R(q,466,q+1,472,'#6d7f88') for q in (x-1,x+2)]
# ------------------------------------------------------------------ by the greenhouse
def crate():
    F,T,E,v,dep=top_of(1408,1440,up(12),8,503,'#4a3128','#e6b67e','#3a2620'); a,b,y=1420,1452,up(12)+4; n=3; hh=(503-y-3)//n
    for j in range(n):
        q=y+3+j*hh; R(a+1,q,b-1,q+hh-2,'#c08a56'); R(a+1,q,b-1,q+1,'#e3b27a'); R(a+1,q+hh-3,b-1,q+hh-2,'#966541'); [R(a+7+(i*11+j*7)%18,q+3,a+12+(i*11+j*7)%18,q+4,'#a87446') for i in range(2)]; e=E&(v>=q)&(v<q+hh-2); f(e,'#8a5d3c'); f(e&(v==q),'#a8744a')
    for x in (a,b-5): R(x,y,x+5,503,'#ad7748'); R(x,y,x+1,503,'#dca86e'); R(x+4,y,x+5,503,'#7c5237'); [R(x+2,q,x+3,q+1,'#e8eeea') for q in (y+5,498)]
    for k in (0,19): e=E&(a-1-X>=k)&(a-1-X<k+5); f(e,'#7c5237')
    R(a,y,b,y+2,'#d9a56c'); R(a,y,b,y+1,'#f6d3a0'); f(E&(v<y+2),'#a8744a'); [f(T&(np.abs(X-q+3*(dep-1))<=1),'#b98350') for q in (a+11,a+22)]; f(T&(dep==1),'#f9dcae')
def barrel():
    """Oak barrel that catches the rain from the greenhouse roof."""
    cx,py,b=1479,up(50),503; w0=22
    u=np.clip((Y-py)/float(b-py),0,1); w=w0+4.5*np.sin(u*np.pi); body=(Y>=py)&(Y<b)&(np.abs(X+.5-cx)<w); foot_=em(cx,b-1,w0,4.6)&(Y>=b-1); m=body|foot_|em(cx,py,w0,5.4); f(ring(m),K); t=(X+.5-cx)/np.maximum(w,1); st=np.floor((t+1)*6.5).astype(int); f(m,'#b07a4c')
    for i,c in enumerate(('#8a5a38','#c08a58','#d29c68','#cf9762','#c48b58','#b98050','#c08a58','#ab744a','#a87048','#96603e','#8a5638','#7a4a32','#6a4030')): f(m&(st==i),c)
    e_=(st!=np.roll(st,1,1))&m; f(e_,'#7a4f35'); r=random.Random(4); [f(rm(cx+q,yy,cx+q+1,yy+r.randint(6,14))&m,'#96653f') for q,yy in ((-15,450),(-6,470),(3,446),(8,478),(14,462),(-11,484),(-1,490))]
    for k in (.10,.34,.68,.90): y=py+int((b-py)*k); q=m&(Y+np.floor(2.6*(1-t**2))*-1>=y)&(Y-np.floor(2.6*(1-t**2))<y+5)&(np.abs(t)<1); f(q,'#5f7378'); f(q&(Y-np.floor(2.6*(1-t**2))<y+1),'#a9b9bd'); f(q&(Y-np.floor(2.6*(1-t**2))>=y+4),'#33454c'); f(q&(t<-.62)&(t>-.8),'#c4d2d4')
    # a plank lid keeps the leaves out; the round screen lets the rain in
    e=em(cx,py,w0,5.4); f(ring(e)&m,'#5a3a28'); f(e,'#e6b67e'); f(e&(Y<py-3),'#f6d3a0'); [f(e&(np.abs(X-q+3*(Y-py))<1),'#b98350') for q in (cx-14,cx-5,cx+5,cx+14)]; q=em(cx-3,py-.6,5.6,1.8); f(ring(q)&e,'#8a5a38'); f(q,'#5f7378'); f(q&((X+Y)%2==0),'#a9b9bd')
def tap():
    m=rm(1474,486,1484,489)|rm(1481,489,1484,493); f(ring(m),K); f(m,'#e8b95c'); R(1474,486,1484,487,'#ffe9ae'); m=rm(1476,482,1481,484); f(ring(m),K); f(m,'#d9695a')
# ------------------------------------------------------------------ behind the greenhouse
def compost():
    F,T,E,v,dep=top_of(2078,2128,up(34),9,503,'#574439','#c9a57c','#51402f'); a,b,y=2091,2141,up(34)+4; n=5; hh=(503-y)//n
    for j in range(n):
        q=y+j*hh; R(a,q,b,q+hh-3,'#9a7a5c'); R(a,q,b,q+1,'#c9a57c'); R(a,q+hh-4,b,q+hh-3,'#6f5441'); e=E&(v>=q)&(v<q+hh-3); f(e,'#6f5441'); f(e&(v==q),'#8a6c52'); grain(a+6,q+2,b-6,q+hh-4,4,('#8a6c52','#b08e6c'),j)
        if j<n-1: [f(em(x,q+hh-1,2.4,1.6),c) for x,c in ((a+9+(j*13)%30,'#8dba5c'),(a+22+(j*7)%20,'#c98440'),(a+38-(j*5)%14,'#5e9350'))]
    for x in (a,b-6): R(x,y,x+6,503,'#a5846a' if x==a else '#8a6c52'); R(x,y,x+1,503,'#d3b18a'); R(x+5,y,x+6,503,'#5a4434'); [R(x+2,q,x+4,q+1,'#e8eeea') for q in (y+4,y+26,498)]
    for k in (0,22): e=E&(a-1-X>=k)&(a-1-X<k+5); f(e,'#5a4434')
    R(a,y,b,y+3,'#b8946e'); R(a,y,b,y+1,'#e9cda6'); R(a,y+3,b,y+4,'#5a4434'); f(T,'#d3b18a'); f(T&(dep==1),'#efd6b0'); [f(T&(dep==k),'#a5846a') for k in (3,6)]
def peel():
    f(em(2110,up(30)-1,3,1.6),'#8dba5c')
def firewood():
    """A small stack of logs, cut ends toward us. Solid shapes, so they sit on each other and not in anything else."""
    import solid3 as Z
    ends=[(2153,7,0.),(2167.4,7,.5),(2181.8,7,.1),(2160.2,19.4,.3),(2174.6,19.4,0.)]; r=7.; bark=('#3d2b22','#553a2c','#6f4c38','#8a6248','#a87f5e','#c39a74'); v=Z.look([('l%d'%k,Z.roll(x,h,r,d,7+d*.5,1.)) for k,(x,h,d) in enumerate(ends)],503.5,2145,2190,28,7.6); f(ring(v['all'])&(Y<505),K); t=Z.tone(v,4.6,2.6,1.3,1.4); rnd=random.Random(5)
    for k,(cx,ch,d) in enumerate(ends):
        m=v['part']['l%d'%k]; face=m&(v['n'][1]<-.7); a=np.arctan2(v['h']-ch,v['x']-cx); streak=((np.floor(a*7).astype(int)*5+np.floor(v['d']*1.3).astype(int)*3+k)%7<2); Z.paint(m&~face,t-.9*streak,bark)
        q=np.hypot(v['x']-cx,v['h']-ch); f(face,'#6f4c38'); f(face&(q<6.1),'#e9c795'); f(face&(q<6.1)&(v['x']+v['h']<cx+ch-3.4),'#f6deae'); f(face&(q<6.1)&(v['x']-v['h']>cx-ch+4.6),'#d3aa78'); f(face&(np.abs(q-4.3)<.45),'#cfa06c'); f(face&(np.abs(q-2.3)<.45),'#cfa06c'); f(face&(q<.9),'#a8734f'); g=rnd.uniform(0,6.28); f(face&(q<5.2)&(np.abs((v['x']-cx)*np.sin(g)-(v['h']-ch)*np.cos(g))<.5)&((v['x']-cx)*np.cos(g)+(v['h']-ch)*np.sin(g)>0),'#a8734f')
    Z.seams(v,'#2f211b')
def stump():
    cx,py,b=2324,up(4),503; w=19; m=((Y>=py)&(Y<b)&(np.abs(X+.5-cx)<w+np.clip((Y-(b-9)),0,9)*.7))|em(cx,py,w,5); f(ring(m),K); f(m,'#8a6248'); t=(X+.5-cx)/w; f(m&(t<-.55),'#a87f5e'); f(m&(t>.4),'#6f4c38'); f(m&(t>.78),'#553a2c'); r=random.Random(3); [f(rm(x,q,x+1,q+r.randint(6,14))&m,r.choice(('#553a2c','#a87f5e'))) for x in range(cx-18,cx+19,3) for q in (r.randint(484,494),)]
    e=em(cx,py,w,5); f(ring(e)&m,'#553a2c'); f(e,'#e9c795'); f(em(cx,py,w-1.6,4.1)&~em(cx,py,w-4,3.3),'#cfa572'); f(em(cx,py,w-7,2.6)&~em(cx,py,w-9.4,1.9),'#cfa572'); f(em(cx,py,4,1.2),'#c08a58'); f(ln(cx,py,cx+13,py+2)&e,'#a8734f'); [f(em(x,y,2,1.2),'#7fae58') for x,y in ((cx-16,498),(cx-12,500),(cx+18,499))]
def path(P,n=3.):
    """Points along a smooth curve through P=(x,y,radius)."""
    P=[np.array(p,float) for p in P]; P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o=[]
    for a,b,c,d in zip(P,P[1:],P[2:],P[3:]):
        k=max(2,int(np.hypot(*(c-b)[:2])/1.5))
        for t in np.arange(k)/float(k): o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o+[P[-2]]
TREE=np.zeros((H,W),bool)          # what the tree being painted covers so far, so that its leaves can throw shadows on it
def new_tree():
    global TREE
    TREE=np.zeros((H,W),bool)
def leaves(balls,seed,lo=0,hi=7,dens=.11,pal=None,shade=.62,off=(5,8),bias=0.):
    """One clump of leaves. It throws a shadow on whatever part of the tree is already behind it."""
    global TREE
    if shade:
        m=np.zeros((H,W),bool)
        for x,y,a in balls: m|=(X-x-off[0])**2+(Y-y-off[1])**2<(a+1)**2
        S.mul(m&TREE,(shade,shade+.07,shade+.09))
    was,had=im.copy(),TREE.copy(); old=scene.LV; scene.LV=pal or old; m=foliage(balls,dens,seed,lo,hi,bias=bias); scene.LV=old; q=ring(m)&~m&had; im[q]=was[q]; TREE|=m; return m
def wood(paths,pal,seed=1,style='rough',low=505,line=None,grain=.8):
    global TREE
    best=np.full((H,W),9.,np.float32); ox=np.zeros((H,W),np.float32); oy=ox.copy(); sv=ox.copy(); wv=ox.copy(); rv=ox.copy(); id_=np.zeros((H,W),np.int32)
    for n,P in enumerate(paths):
        o=path(P); s_=0.
        for k,p in enumerate(o):
            q=o[min(k+1,len(o)-1)]; u=o[max(k-1,0)]; t=q[:2]-u[:2]; l=np.hypot(*t) or 1.; t=t/l; r=max(p[2],.9); a,b=int(p[0]-r)-2+LX,int(p[1]-r)-2; c,e=int(p[0]+r)+3+LX,int(p[1]+r)+3; a,b=max(0,a),max(0,b)
            if c<=a or e<=b or a>=W: continue
            z=(slice(b,min(H,e)),slice(a,min(W,c))); dx,dy=X[z]+.5-p[0],Y[z]+.5-p[1]; d=np.sqrt(dx*dx+dy*dy)/r; m=d<best[z]-.02
            for A_,v in ((best,d),(ox,dx/r),(oy,dy/r),(wv,-dx*t[1]+dy*t[0])): A_[z][m]=v[m]
            sv[z][m]=s_; rv[z][m]=r; id_[z][m]=n; s_+=l/2.
    m=(best<1)&(Y<low); f(ring(m)&(Y<low),line or K); TREE|=m; lit=-(ox*.70+oy*.72); h_=np.random.default_rng(seed).random((16,90,400)); G=len(pal)
    if style=='birch':
        v=lit*1.05+.25; i=np.digitize(v,(-.62,-.12,.30,.80)); [f(m&(i==n),pal[n]) for n in range(5)]
        row=np.floor(sv/3.).astype(int); g=h_[id_%16,np.clip(np.floor((wv/np.maximum(rv,1)+1)*1.5).astype(int),0,89),np.clip(row,0,399)]; f(m&(g>.87)&(rv>3)&(np.mod(sv,3)<1.4),'#3b3f45'); f(m&(g>.81)&(g<=.87)&(rv>3)&(np.mod(sv,3)<1.4),'#8b8d8f'); return m
    w_=2.6 if style=='smooth' else 2.1; col=np.clip(np.floor(wv/w_).astype(int)+40,0,89); row=np.clip(np.floor((sv+col*5)/(17. if style=='smooth' else 11.)).astype(int),0,399); v=lit*1.15+(h_[id_%16,col,row]-.5)*grain; i=np.digitize(v,(-.74,-.24,.34,.88)); [f(m&(i==n),pal[n]) for n in range(5)]
    if style=='rough': f(m&(rv>5)&(h_[id_%16,np.clip(col+3,0,89),row]>.82)&(np.abs(wv/2.1-np.floor(wv/2.1)-.5)<.26),pal[0])
    return m
def shade_ground(cx,w,k=.60): S.mul(em(cx+6,505,w,6)&(Y>=488),(k,k+.06,k))
def blades(x0,x1,seed=3):
    r=random.Random(seed)
    for x in range(x0,x1,3):
        if r.random()<.6: h=r.randint(1,5); R(x,505-h,x+1,506,r.choice(('#97c267','#7fae58','#a9d076','#6f9f50')))
BROWN=('#40302a','#5d4639','#7d6049','#a07d5c','#c6a076'); PLUM=('#2f2530','#493641','#654b52','#866764','#ab8a7c'); WHITE=('#6d7a80','#a4aeae','#d3d8d2','#eff0e8','#ffffff')
LIME=['#2f5136','#467044','#66934c','#8bb459','#afcf6c','#cfe28b','#e8f2b8','#f8fbdc']
def spray(P,seed,n=7,w=6,hi=7,dens=.16):
    """Small leaves along a thin, hanging twig."""
    o=path([(x,y,1.) for x,y in P]); r=random.Random(seed); f(ln(int(P[0][0]),int(P[0][1]),int(o[len(o)//3][0]),int(o[len(o)//3][1])),'#6d6258'); b=[(o[int(len(o)*(k+.5)/n)][0]+r.uniform(-3,3),o[int(len(o)*(k+.5)/n)][1]+r.uniform(-2,2),w*(1.05-.5*k/n)) for k in range(n)]; leaves(b,seed,1,hi,dens,LIME,shade=.86,off=(3,5))
ROOTS=[[(2234,482,13),(2216,496,8.6),(2196,505,4)],[(2252,482,13),(2274,497,8.6),(2296,506,4)],[(2238,488,14),(2230,508,8)]]
def deck(P):
    """The level stretch of a limb where the cat stands: worn smooth, with the light along it."""
    global TREE
    for x0,x1,y in P:
        z=rm(x0,y-9,x1,y); im[z]=UNDER[z]; m=rm(x0,y,x1,y+4); w=m&(TREE|(Y>=y+1)); f(w&(Y<y+2),'#d3b184'); f(w&(Y==y),'#ecd3a4'); f(w&(Y>=y+2),BROWN[3]); q=rm(x0,y-1,x1,y); f(q,K); TREE|=m
def knot(x,y,r_=4.8): e=em(x,y,r_,r_*1.4); f(e,BROWN[0]); f(em(x+.8,y+.8,r_*.62,r_*.95),BROWN[1]); f(em(x+.8,y+.8,r_*.3,r_*.46),BROWN[0])
def tips(L,seed): [leaves([(x,y,8),(x-8,y-3,7),(x+4,y+6,6)],seed+k,1,7,.18,shade=.8) for k,(x,y) in enumerate(L)]
def full_crown(B,holes,P,limbs,seed,trunk_marks=(),gap=37,size=(23,28),fringe=True,dark=True,hide=(),left=-9999):
    """A crown full of leaves with gaps in it. B: balls that give the outline. holes: (x, y, wide, high) where you can see in.
    P: where the cat stands. Leaves never cover those, or the air the cat needs above them. left: nothing grows past this line."""
    global UNDER
    r=random.Random(seed); B=list(B)+([(x+q*(a-min(a,b)),y+k*(b-min(a,b)),min(a,b)+5) for x,y,a,b in holes for q in (-1,-.5,0,.5,1) for k in (-1,0,1)] if dark else []); leaves(B,seed,0,4,.085,shade=0)
    for x,y,a,b in holes: q=em(x,y,a+7,b+7)&TREE; S.mul(q,(.72,.78,.80)); q=em(x,y,a,b)&TREE; S.mul(q,(.74,.80,.82))
    UNDER=im.copy(); wood(limbs,BROWN,seed); [knot(*k) for k in trunk_marks]; deck(P)
    inside=lambda x,y,k=.88: any((x-u)**2+(y-v)**2<(a*k)**2 for u,v,a in B)
    def free(x,y,a):
        if x-a<left: return False
        for x0,x1,y0 in P:
            u,v=min(max(x,x0+5),x1-5),min(max(y,y0-31),y0+2)
            if (x-u)**2+(y-v)**2<(a+1.5)**2: return False
        return all(((x-u)/(w+a*.72))**2+((y-v)/(h+a*.72))**2>=1 for u,v,w,h in holes)
    x0,x1=min(b[0]-b[2] for b in B),max(b[0]+b[2] for b in B); y0,y1=min(b[1]-b[2] for b in B),max(b[1]+b[2] for b in B); pts=[]
    calm=min(y-b for x,y,a,b in holes)-14          # above the gaps: big, separate clumps with shade between them
    for _ in range(6000):
        x,y=r.uniform(x0,x1),r.uniform(y0,y1); g=gap*1.42 if y<calm else gap
        if inside(x,y,.84) and all((x-u)**2+((y-v)*1.22)**2>g**2 for u,v in pts): pts.append((x,y))
    pts.sort(key=lambda p:p[1]+r.uniform(-9,9)); n=0
    for x,y in pts:
        a=r.uniform(*size)*(1.06 if y<calm else 1.); s=1 if x>(x0+x1)/2.+r.uniform(-30,30) else -1; L=[(x,y,a),(x+s*r.uniform(17,22),y+r.uniform(8,15),a*r.uniform(.72,.86)),(x-s*r.uniform(17,22),y-r.uniform(4,11),a*r.uniform(.70,.84))]
        for k in (1.,.74,.5,.36):
            q=[(x+(u-x)*k,y+(v-y)*k,c*k) for u,v,c in L if c*k>7]; q=[b for b in q if free(*b)]
            if len(q)>1 or (q and k<.6): break
        if q: n+=1; leaves(q,seed+n,1,7,.12,shade=.50,off=(6,11),bias=.02-.18*(y-y0)/(y1-y0)-.08*(x-(x0+x1)/2.)/(x1-x0))
    for x,y in hide: n+=1; leaves([(x,y,17),(x-15,y+6,13),(x+15,y+5,13)],seed+n,1,7,.12,shade=.5,off=(6,11),bias=-.06)          # where a limb goes on up into the leaves
    if fringe:                          # small sprays along the edges of the gaps, and under the branches
        for u,v,w,h in holes:
            for k in range(int((w+h)/6.)):
                a=k/int((w+h)/6.)*2*np.pi+r.uniform(-.2,.2); x,y=u+(w+3)*np.cos(a),v+(h+3)*np.sin(a); c=r.uniform(7,10)
                if free2(x,y,c,P) and inside(x,y,.95) and x-c-6>left: n+=1; leaves([(x,y,c),(x+r.uniform(-8,8),y+r.uniform(2,7),c*.75)] if free2(x,y+5,c+6,P) else [(x,y,c)],seed+n,1,7,.17,shade=.76)
        for a,b,y in P:
            for x in range(a+4,b-2,15):
                if r.random()<.62 and inside(x,y+14,1.): n+=1; leaves([(x+r.uniform(-3,3),y+17,8.5),(x+r.uniform(4,9),y+21,6.5)],seed+n,1,6,.17,shade=.78,bias=-.06)
def free2(x,y,a,P): return all((x-min(max(x,p+3),q-3))**2+(y-min(max(y,h-29),h+3))**2>=(a+1)**2 for p,q,h in P)
BRANCHES=[(2116,2166,402),(2154,2202,366),(2102,2144,331),(2046,2076,322),(2276,2318,366)]          # where the cat stands: the same numbers as in level2/level.js
def shade_tree_4c():
    """The big shade tree: a thick, round crown with small openings, each with a short branch across it. The cat pops out of one and into the next."""
    shade_ground(2236,96,.56); P=BRANCHES
    L=[[(2248,514,26),(2244,490,21),(2242,456,18),(2240,416,16),(2240,372,15),(2238,330,13)]]+ROOTS+[[(2234,428,11),(2204,412,9),(2160,410,7.6),(2110,410,6)],[(2234,392,10),(2214,375,8),(2176,373,7),(2154,371,5)],[(2234,352,10),(2190,340,8),(2140,339,7),(2096,338,6),(2070,330,5.4),(2040,328,3.4)],[(2246,396,11),(2274,375,8),(2322,374,6)]]
    leaves([(2226,244,46),(2200,262,34),(2262,262,40)],639,0,4,.085,shade=0)
    full_crown([(2222,168,64),(2158,212,60),(2292,206,60),(2110,272,54),(2344,266,54),(2096,336,48),(2362,336,46),(2124,392,42),(2336,392,42),(2186,410,38),(2276,412,38),(2226,320,80),(2148,342,30)],[(2141,384,33,26),(2182,348,31,26),(2123,312,30,25),(2064,304,22,22),(2297,348,31,26)],P,L,640,((2243,466),),gap=33,size=(20,26),hide=((2238,326),),left=2038)
    blades(2190,2302); return dict(route=[(2139,402),(2192,366),(2124,331),(2061,322)],ball=(2297,366),cat=1)
def neighbor_trees():
    """The trees in the yard next door: a big round one, and three birches close to the fence. Painted before the fence, which hides their feet."""
    new_tree(); leaves([(2468,268,40),(2502,232,44),(2540,250,42),(2488,310,38),(2532,312,40),(2456,318,26),(2550,352,38)],600,0,4,.085,shade=0)
    for b,sd in (([(2462,250,24),(2482,232,24),(2452,274,18)],1),([(2510,214,24),(2532,222,22)],2),([(2474,300,24),(2496,288,20)],3),([(2534,286,24),(2552,270,20)],4)): leaves(b,610+sd,1,6,.11)
    new_tree(); leaves([(2484,176,26),(2508,150,30),(2538,164,30),(2500,196,22),(2550,196,22)],620,1,5,.085,LIME,shade=0)
    T=[[(2488,430,7.6),(2486,360,6.8),(2478,290,5.8),(2474,230,4.4),(2478,180,2.4)],[(2510,430,8.6),(2512,350,7.8),(2510,270,6.6),(2514,200,4.8),(2512,140,2.4)],[(2534,430,7.6),(2540,350,6.6),(2550,280,5.4),(2552,210,4),(2546,160,2.2)]]
    wood(T+[[(2479,300,3.6),(2464,282,2.8),(2454,262,1.8)],[(2511,280,3.8),(2526,258,2.8),(2534,238,1.8)],[(2546,300,3.4),(2532,288,2.4),(2524,272,1.6)],[(2475,240,3),(2462,222,1.8)]],WHITE,45,'birch',line='#2f3b43',low=440)
    for b,sd in (([(2478,166,17),(2464,180,14),(2494,158,14)],1),([(2512,132,19),(2532,142,16),(2496,142,13)],2),([(2546,152,17),(2562,168,14)],3),([(2488,192,13),(2506,184,13)],4),([(2534,186,14),(2550,196,13)],5)): leaves(b,630+sd,2,7,.15,LIME,shade=.76)
    for k,(P,w) in enumerate((([(2460,186),(2448,208),(2446,236),(2448,258)],8),([(2468,200),(2466,226),(2470,248)],7),([(2498,198),(2502,224),(2498,250)],7),([(2526,196),(2530,226),(2526,254),(2528,272)],8),([(2548,204),(2546,232),(2550,256)],7),([(2454,260),(2444,276),(2442,294)],6),([(2534,236),(2542,252),(2540,272)],6))): spray(P,650+k,7,w)
CORNER=2440          # where the back fence turns and comes toward us
def side_fence():
    """The fence down the right side of the yard. It comes toward us from the corner, so every board stands 10 further right and 3 lower than the last."""
    r=random.Random(21); C=[('#8b6350','#a87d67','#67463b'),('#81594a','#9b705d','#5d3f35'),('#926a55','#b08570','#6d4c3f')]; top=lambda x:362+(x-CORNER)/3.; base=lambda x:486+(x-CORNER)/3.
    z=(X>=CORNER)&(Y>=np.floor(362+(X-CORNER)/3.)+8)&(Y<np.floor(486+(X-CORNER)/3.)); f(z,'#3f2c28'); S.mul((X>=CORNER-26)&(X<CORNER)&(Y>=364)&(Y<486),(.80,.78,.82)); S.mul((X>=CORNER+3)&(X<W)&(Y>=np.floor(486+np.maximum(X-CORNER,0)/3.))&(Y<np.floor(491+np.maximum(X-CORNER,0)/3.)),(.62,.66,.62))
    x=CORNER
    while x<W-LX:
        w=r.choice((10,11,10)); c,l,d=r.choice(C); o=r.choice((0,0,1,2,-1)); tp=np.floor(362+o+(X-CORNER)/3.)+np.where((X<x+3),(x+3-X)*1.6,0)+np.where(X>=x+w-3,(X-(x+w-4))*1.6,0); m=(X>=x)&(X<x+w-1)&(Y>=tp)&(Y<np.floor(486+(X-CORNER)/3.)); e=m&~np.roll(m,1,0)
        f(np.roll(e,-1,0)&~m,K); f(m,c); f(m&(X<x+1),l); f(m&(X>=x+w-3),d); f(e,l)
        for _ in range(4): a,q=x+r.randint(2,w-4),r.randint(24,92); y=int(top(a))+q; f(rm(a,y,a+1,y+r.randint(8,20))&m,r.choice((d,d,l)))
        for q in (22,100): y=int(top(x+w//2))+q; R(x+w//2-1,y,x+w//2,y+2,'#c3c9c2')
        x+=w
    # the corner post
    m=rm(CORNER-4,354,CORNER+4,488); f(ring(m)&(Y<488),K); f(m,'#8b6350'); f(m&(X<CORNER-2),'#b08a72'); f(m&(X>=CORNER+2),'#5d3f35'); q=rm(CORNER-6,351,CORNER+6,355); f(ring(q),K); f(q,'#a87d67'); R(CORNER-6,351,CORNER+6,352,'#cda68c')
    r=random.Random(4)
    for x in range(CORNER-2,W-LX,3):
        if r.random()<.7: h=r.randint(2,6); y=int(base(x))+2; R(x,y-h,x+1,y+1,r.choice(('#97c267','#7fae58','#a9d076','#6f9f50')))
def hose():
    """The garden hose, coiled on a hook on the back fence. Only for looks."""
    c,l,d='#4f9a63','#8fc986','#2f6644'; cx,cy=1384,430
    for k,(a,b) in enumerate(((13,15),(9.6,11.4))): o=em(cx,cy+k,a,b)&~em(cx,cy+k,a-3,b-3); f(ring(o),K); f(o,c); f(o&(X+Y<cx+cy-6),l); f(o&(X+Y>cx+cy+10),d)
    f(grow(ln(cx+8,cy+12,cx+12,cy+26,t=2)),K); f(ln(cx+8,cy+12,cx+12,cy+26,t=2),c); q=rm(cx+10,cy+26,cx+15,cy+32); f(ring(q),K); f(q,'#e8b95c'); m=rm(cx-3,cy-18,cx+4,cy-10); f(ring(m),K); f(m,'#8d9ea2')
def paint(H2):
    all_=rm(500,0,W,H); add=lambda fn,sx=5,sy=3,a=.36,only=all_: place(fn,sx,sy,a,only); T1='#8fa39c'; soft=lambda fn,k=.86,sx=3,sy=2,a=.3: PR.soft(fn,T1,k,.94,sx,sy,a,all_)
    A.FL=GY+2
    side_fence(); soft(hose,.84,2,2); ground(594,660); add(aircon)
    [S.mul(em(x+4,503,9,2.6),(.62,.68,.62)) for x in (706,912)]; add(clothesline,3,2,.3); mv=lambda fn:(lambda:(origin(20,0),fn(),origin(0,0))); ground(732,790); add(mv(planter)); soft(mv(flowers),.90); ground(822,880); add(lambda:H2.basket(822,864,up(6),504,('#f3efe4','#8fbdd4','#f6cf7e')))
    ground(962,1150,.74); soft(lambda:A.chair_back(1106,1138,up(15),WHT[0]),.84); soft(lambda:A.chair_back(962,994,up(15),WHT[0]),.84); wd=A.WD.copy(); A.WD.update(m=WHT[0][0],l=WHT[0][1],d=WHT[0][2],h='#ffffff')
    add(lambda:A.legs(1106,1138,up(15)+6,*WHT),4,2); A.WD.update(wd); add(lambda:shelf(1106,1138,up(15)+3,5,5,'#5fb0aa','#b7e6dc','#3f8f97','#1b4a52'),3,3); add(patio_table,4,2); add(lambda:(A.legs(962,994,up(15)+6,*WHT),shelf(962,994,up(15)+3,5,5,'#5fb0aa','#b7e6dc','#3f8f97','#1b4a52')),4,2)
    ground(1236,1300,.70); add(grill,5,3); ground(1456,1506); add(barrel); add(tap,1,1); ground(1402,1448); add(lambda:(origin(-6,0),crate(),origin(0,0)))
    # behind the greenhouse: the tree first, because the rest stands in front of it
    if os.environ.get('TREE')=='none': np.save('/tmp/yard_bare.npy',im)          # for trying out other trees: see trees.py
    else: new_tree(); shade_tree_4c()
    ground(2056,2120); add(lambda:(origin(-22,0),compost(),origin(0,0))); ground(2136,2186); add(firewood); ground(2306,2348); add(stump);
    [foot(rm(a,0,b,H),503,a) for a,b in ((728,788),(820,876),(702,712),(908,918),(1402,1448),(1456,1504),(2054,2120),(2126,2190),(2184,2314),(2302,2348))]
    A.FL=480
