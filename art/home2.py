"""Level 2, Out the window, painted. Run:  CANVAS=2588x560 LEFT=36 python3 home2.py
Same tools, light and viewing direction as the other levels: depth runs up and to the LEFT, 3 across for every 1 up.
The cat walks at y=480 indoors and y=500 in the yard. Rooms start at y=148; the back wall meets the floor at 472 and the floor is cut away at 492."""
import sys, os
from base import *
import indoor as N, props as PR, facade as FC, home1 as A
from indoor import box3, grain, WD
W,H,LX=S.W,S.H,S.LX; MX=FC.MX; P=Hn.P
TOP,BACK,NEAR,FL,GY=148,472,492,480,500; A.TOP,A.BACK,A.NEAR,A.FL=TOP,BACK,NEAR,FL
layer,side,shelf_=A.layer,A.side,shelf
XB,XF=470,530                                   # right wall of the laundry room: far and near edge of the side you see
GL,GR=1526,2034                                 # the greenhouse, outside to outside
def poly(*p): return pm(list(p))
def stamp(m,c,line=K): f(ring(m),line); f(m,c)
def top_of(x0,x1,py,r,y1,front,top,sidec,hi=None,edge=None):
    """A box the cat stands on between x0 and x1 at height py, r deep. Its front is drawn half that depth nearer to us."""
    return FC.blockL(x0+int(1.5*r),x1+int(1.5*r),py+r//2,y1,r,front,top,sidec,hi,edge)
# ------------------------------------------------------------------ backdrop: sky, the houses behind, the fence, the lawn
def sky():
    for i,(y,c) in enumerate(((0,'#5890b4'),(50,'#66a5c5'),(120,'#78b9cd'),(200,'#93cbd9'),(280,'#b3dce2'),(350,'#cbe8e8'))):
        R(-LX,y,W,H,c)
        if i: f(rm(-LX,y-1,W,y)&((X%4)<2),c)
    S.cloud([(720,96,30),(764,74,38),(812,98,32),(850,110,20)],23,136); S.cloud([(1190,60,24),(1230,44,32),(1274,64,26)],33,92); S.cloud([(2150,58,26),(2196,40,34),(2240,62,28)],21,92); S.cloud([(150,60,24),(190,44,30),(230,62,22)],29,88); S.cloud([(1500,110,20),(1536,96,26),(1570,114,18)],37,138); S.cloud([(2390,110,24),(2424,92,30),(2462,112,24)],41,142)
    for x,y,w in ((330,30,64),(610,50,60),(960,34,76),(1040,120,54),(1420,40,64),(1700,30,70),(1990,56,60),(2330,34,60)): S.wisp(x,y,w)
def neighbor(x0,x1,wall_y,ridge,c,l,d,rf,seed,wins,chim=None):
    """A house on the next street, small with distance: siding, a gable roof and a few windows. Only its top shows over the fence."""
    m=(x0+x1)//2; r=random.Random(seed)
    if chim: a=chim; stamp(rm(a,ridge-12,a+15,wall_y),'#b0705c'); R(a,ridge-12,a+4,wall_y,'#c98a72'); R(a-2,ridge-15,a+17,ridge-11,'#c9cfc6'); f(ring(rm(a-2,ridge-15,a+17,ridge-11)),K)
    M=rm(x0,wall_y,x1,430); stamp(M,c); [R(x0,y,x1,y+1,d) for y in range(wall_y+6,430,6)]; R(x0,wall_y,x0+3,430,l); R(x1-4,wall_y,x1,430,d)
    G=poly((x0-9,wall_y+4),(m,ridge),(x1+9,wall_y+4)); stamp(G,rf[0]); q=poly((x0+8,wall_y+4),(m,ridge+11),(x1-8,wall_y+4)); stamp(q,c,rf[2]); [f(q&(Y==y),d) for y in range(ridge+16,wall_y+4,6)]; f(G&~q&(X<m),rf[1]); f(ring(G)&(Y>wall_y+3),K); e=em(m,(ridge+wall_y)//2+8,6); stamp(e,'#5f8fa8'); f(e&(X+Y<m+(ridge+wall_y)//2+4),'#a9cfd8')
    for x,y in wins:
        w=rm(x-3,y-3,x+27,y+39); stamp(w,'#f1e6cb'); g=rm(x,y,x+24,y+36); f(g,'#4c7f95'); f(g&((X-x)+(Y-y)*.7>14)&((X-x)+(Y-y)*.7<22),'#8fc3d0'); R(x+11,y,x+13,y+36,'#f1e6cb'); R(x,y+17,x+24,y+19,'#f1e6cb'); R(x-5,y+38,x+29,y+42,'#d8cfb8')
def fence(x0,x1,top=362,foot=486,seed=12):
    r=random.Random(seed); C=[('#a07560','#bf917a','#7c5648'),('#956a56','#b28671','#6f4c40'),('#a97d64','#c89a7e','#825b4a')]; R(x0,top+10,x1,foot,'#4a3430'); x=x0
    while x<x1:
        w=r.choice((19,21,23)); t=top+r.choice((0,0,2,4,-2)); c,l,d=r.choice(C); q=rm(x0,t-4,x1,foot); m=poly((x,t+8),(x+5,t),(x+w-6,t),(x+w-1,t+8),(x+w-1,foot),(x,foot))&q; f(ring(m)&q,K); f(m,c); f(m&(X<x+2),l); f(m&(X>=x+w-4),d); f(m&(Y<t+2),l)
        for _ in range(8): q_=r.randint(t+14,foot-20); a=x+r.randint(3,w-6); f(rm(a,q_,a+1,q_+r.randint(8,22))&m,r.choice((d,d,l)))
        if r.random()<.4: q_=r.randint(t+26,foot-30); f(em(x+w/2,q_,3.2,2.6)&m,d); f(em(x+w/2,q_,1.3,1.1)&m,K)
        for q_ in (t+22,foot-24): R(x+w//2-1,q_,x+w//2+1,q_+2,'#d3dad4')
        x+=w
def lawn():
    """Grass from the foot of the fence to the bottom of the picture: light where the cat walks, darker toward us."""
    M=rm(-LX,482,W,H); f(M,'#7fae58'); n=noise(46,9,91,3); n2=noise(9,4,92,2)
    for a,c in ((488,'#8cb95f'),(496,'#97c267'),(508,'#86b259'),(518,'#6f9f50'),(532,'#5a8a48'),(546,'#467440')): f((Y>=a+n*9)&M,c)
    f(M&(n2>.24)&(Y>=486)&(Y<518),'#a5cd72'); f(M&(n2<-.26)&(Y>=486)&(Y<520),'#79a853'); f(M&(n2>.25)&(Y>=520),'#6a9a4e'); f(M&(n2<-.27)&(Y>=520),'#3f6b3c')
    r=random.Random(8)
    for _ in range(2600):                       # blades, longer toward us
        x=r.randint(-LX,W-LX); y=r.randint(484,H-2); k=(y-484)/76.; h=1+int(k*5+r.random()*1.5); c=r.choice(('#b9dc82','#a9d076') if y<516 else ('#8fbd60','#7dac55','#5f9048')); R(x,y-h,x+1,y,c); R(x+1,y-h+1,x+2,y,'#5f9048' if y<516 else '#38613a') if r.random()<.6 else None
    S.mul(rm(-LX,482,W,488),(.74,.78,.80))
def daisies(x,y,n=5,seed=1,c=('#fffdf0','#ffd75e')):
    r=random.Random(seed)
    for _ in range(n): a=x+r.randint(-14,14); b=y+r.randint(-3,3); R(a,b,a+1,b+4,'#4f7f44'); R(a-1,b-1,a+2,b,c[0]); R(a,b-2,a+1,b+1,c[0]); R(a,b-1,a+1,b,c[1])
def paving():
    """The patio, the pad under the air conditioner and the stepping stones, all lying along the same slope."""
    def slab(x0,x1,y0,y1,step,seed):
        r=random.Random(seed); d=y1-Y; u=X-3*0+3*(d-1); M=(d>0)&(Y>=y0)&(u>=x0)&(u<x1); f(ring(M)&(Y>=y0-1),'#5f7378'); f(M,'#cfd3c6'); n=noise(14,6,seed,2)
        for j,a in enumerate(range(y0,y1,8)):
            row=M&(Y>=a)&(Y<a+8); k=np.floor((u+(step//2 if j%2 else 0))/float(step)).astype(int)
            for t,c in enumerate(('#cfd3c6','#c6ccc1','#d8dacb')): f(row&((k*7+j*3)%3==t),c)
            f(row&((u+(step//2 if j%2 else 0))%step<2),'#93a19c'); f(row&(Y==a),'#e6e8da'); f(row&(Y==a+7),'#a3aea7')
        f(M&(n>.24),'#dfe1d3'); f(M&(n<-.26),'#bcc4ba')
        F=rm(x0,y1,x1,y1+3); f(ring(F)&(Y>=y1),'#5f7378'); f(F,'#a3aea7'); return M
    slab(588,668,488,506,80,3); slab(938,1318,486,510,46,5)
    for i,x in enumerate((1346,1384)):
        y=501+(i%2)*2; e=em(x,y,15,4.6); S.mul(em(x+1,y+2,16,4.8),(.66,.72,.66)); f(ring(e),'#6f8468'); f(e,'#c9cec1'); f(e&(Y<y-1),'#e2e5d7'); f(e&(Y>y+2),'#a6b0a6')
def backdrop():
    sky(); SH_=('#8a7f8a','#a99fa6','#665d6b'); SL=('#5f7f93','#86a5b4','#45606f')
    neighbor(604,770,286,226,'#d9c9a2','#e9dcba','#c4b38c',SL,3,((632,300),(716,300)),738); neighbor(1130,1326,276,204,'#c7a08c','#d9b5a0','#b08873',SH_,5,((1156,292),(1216,292),(1276,292)),1166); neighbor(2078,2212,292,236,'#9fb9b4','#b9cec8','#86a39e',SL,7,((2098,306),(2166,306)))
    neighbor(1650,1830,284,222,'#cdbf9c','#ddd2b4','#b6a884',SH_,9,((1676,300),(1772,300)),1800)
    old=(S.slabs,S.drop); foliage([(560,340,34),(590,366,30),(548,376,24)],.055,31); foliage([(850,322,48),(900,350,46),(816,356,40),(946,366,34),(870,372,44)],.05,32); foliage([(1060,340,34),(1092,366,30),(1030,372,28)],.055,33); foliage([(1400,318,46),(1450,346,44),(1364,352,38),(1490,366,32)],.05,34); foliage([(1890,336,40),(1932,360,36),(1850,364,32)],.055,35); foliage([(2280,330,44),(2330,352,42),(2246,362,34),(2380,344,40),(2440,350,44)],.05,36)
    import yard2 as YD; YD.neighbor_trees(); fence(540,YD.CORNER+2); foliage([(556,482,12),(572,486,9)],.12,51,0,6); foliage([(1108,482,12),(1130,485,10),(1090,486,8)],.12,52,0,6); foliage([(1342,482,11),(1362,485,9)],.12,53,0,6); foliage([(2300,482,13),(2322,485,10)],.12,54,0,6); foliage([(1960,482,12),(1984,485,10)],.12,55,0,6)
    lawn(); paving(); [daisies(*a) for a in ((900,512,6,1),(1346,520,6,2),(1470,526,7,3),(690,522,5,4),(2290,516,6,5),(2160,528,7,6),(2380,522,5,7),(1180,534,7,8),(980,532,5,9),(560,524,4,10))]
    Q.push(rm(-LX,0,W,484),'#93a9ae',P[0]*.98,P[1]); Q.push(rm(-LX,484,W,H),'#8aa56e',.86,.94,.9,0)
# ------------------------------------------------------------------ the laundry room
def laundry_shell(x0=-40,x1=700):
    R(x0,TOP,x1,BACK,'#c3d9da'); f(rm(x0,TOP+28,x1,384)&((X//20)%2==0),'#bbd2d4')
    for j,y in enumerate(range(TOP+44,382,24)):
        for x in range(x0-x0%40+(20 if j%2 else 0),x1,40): R(x-1,y,x+2,y+1,'#e6f0ec'); R(x,y-1,x+1,y+2,'#e6f0ec'); R(x+20,y,x+21,y+1,'#9fbec3')
    A.ceiling(x0,x1); a=384
    R(x0,a,x1,BACK,'#6f98a6'); R(x0,a-1,x1,a,K); R(x0,a,x1,a+5,'#a9c9cf'); R(x0,a,x1,a+1,'#e3f0ee'); R(x0,a+4,x1,a+5,'#547b8a'); R(x0,a+5,x1,a+8,'#587f8d')
    for x in range(x0,x1,12): R(x,a+8,x+1,BACK-6,'#587f8d'); R(x+1,a+8,x+2,BACK-6,'#86adb8')
    R(x0,BACK-11,x1,BACK-10,K); R(x0,BACK-10,x1,BACK,'#587f8d'); R(x0,BACK-10,x1,BACK-9,'#9cc0c7')
def laundry_floor(M):
    d=NEAR-Y; u=X+3*d; f(M,'#e9e2cf')
    for j in range(4):
        row=M&(Y>=BACK+5*j)&(Y<BACK+5*j+5); i=np.floor(u/30.).astype(int); q=row&((i+j)%2==0); f(q,'#6d8f9c'); f(row&(Y==BACK+5*j),'#f9f4e4'); f(q&(Y==BACK+5*j),'#8fb0ba'); f(row&(Y==BACK+5*j+4),'#6f7f84'); f(row&(u%30<2),'#8d989a')
def laundry_room():
    """Walls and floor, then the side wall on the right, which the open window goes through."""
    U,V,S_=A.wall_of(XB,XF); room=rm(28,TOP,XF,NEAR)
    def paint():
        laundry_shell(); fl=rm(-LX,BACK,XF,NEAR)&~S_; laundry_floor(fl); A.foot_of_wall(rm(-LX,BACK-1,XB,NEAR)); A.side_wall(XB,XF,rm(XB,TOP,XF,NEAR)); S.mul(fl&(X>=XB)&(V<NEAR+3),(.70,.68,.74)); S.mul(rm(XB-14,TOP+30,XB,BACK),(.92,.92,.94))
    layer(paint,room); return room,room&(Y>=BACK)&~S_
def door():
    """The door to the rest of the house. It is shut."""
    x,y,w,h=46,318,64,154; c=('#e8e2d0','#fffdf3','#b9b09a','#d8d0ba'); m=rm(x-9,y-8,x+w+9,y+h); f(ring(m)&(Y<y+h),K); f(m,'#f1e6cb'); R(x-9,y-8,x-7,y+h,'#fffdf0'); R(x+w+6,y-8,x+w+9,y+h,'#bfae93'); D=rm(x,y,x+w,y+h); f(ring(D)&(Y<y+h),K); f(D,c[0]); R(x,y,x+2,y+h,c[1]); R(x+w-3,y,x+w,y+h,c[2])
    for a in (x+8,x+35):
        for p,q in ((y+9,y+66),(y+84,y+144)): m=rm(a,p,a+21,q); f(m,c[3]); R(a,p,a+21,p+1,c[2]); R(a,p,a+1,q,c[2]); R(a,q-1,a+21,q,c[1]); R(a+20,p,a+21,q,c[1])
    e=em(x+w-8,y+78,3.6); f(grow(e),K); f(e,'#ffd27a'); f(em(x+w-9,y+77,1.3),'#fff6d2')
def shirts():
    """A rail on the wall with shirts that have just been ironed."""
    y=262; [box3(x,y-9,x+5,y+4,WD['m'],WD['h'],WD['d']) for x in (164,316)]; f(ring(rm(160,y-4,326,y)),K); R(160,y-4,326,y,WD['m']); R(160,y-4,326,y-3,WD['h'])
    for x,c,l,d,st in ((196,'#f3efe4','#fffdf3','#b9c4cc','#7fa7c0'),(240,'#8fb7d0','#c3dfec','#5f8aa6',None),(284,'#f0cf7e','#ffe9ae','#c39c48',None)):
        f(ln(x,y-2,x,y+5),K); f(ln(x,y+5,x-15,y+12),K); f(ln(x,y+5,x+15,y+12),K)
        m=poly((x-6,y+8),(x+6,y+8),(x+17,y+13),(x+22,y+34),(x+15,y+37),(x+13,y+28),(x+13,y+62),(x-13,y+62),(x-13,y+28),(x-15,y+37),(x-22,y+34),(x-17,y+13)); f(ring(m),K); f(m,c); f(m&(X<x-9),l); f(m&(X>x+9),d); f(poly((x-6,y+8),(x+6,y+8),(x,y+17)),d); f(m&(np.abs(X-x)<1)&(Y>y+17),d); [f(em(x+1.5,q,1),l) for q in range(y+24,y+60,10)]
        if st: [f(m&(np.abs((X-x+3)%7)<1)&(Y>y+15)&(np.abs(X-x)>2),st) for _ in (0,)]
def calendar():
    m=rm(388,206,418,244); stamp(m,'#fbf6e4'); R(388,206,418,216,'#4f82a8'); R(388,206,418,208,'#8fbdd4'); [R(392+i*6,221+j*6,395+i*6,224+j*6,'#b9b7a6') for i in range(4) for j in range(3)]; stamp(em(404,235,2.6),'#d9695a','#a8443e'); R(402,202,404,206,K)
def mop():
    """Broom and mop in the corner by the door."""
    f(grow(ln(134,352,129,456,t=2)),K); f(ln(134,352,129,456,t=2),'#d9b27a'); m=poly((121,454),(137,454),(142,474),(117,474)); stamp(m,'#e8b95c'); [f(ln(x,458,x-3+(x-129)//3,473)&m,'#b98a35') for x in range(121,140,4)]; R(121,452,138,456,'#8d5637'); R(121,452,138,453,'#c08a56')
def laundry_scenery(): door(); shirts(); calendar(); mop()
def mat():
    e=em(84,482,36,8); S.mul(em(88,486,38,7)&(Y>=BACK),(.70,.70,.76)); stamp(e,'#3f7f93'); f(em(84,482,32,6.6),'#eadfc3'); f(em(84,482,27,5.2),'#3f7f93'); f(em(84,482,22,4),'#7cc4b8'); f(e&(Y>488),'#2b5a6b')
WICK=('#c99a5c','#e6c083','#8f6536')
def wicker(m,F=None):
    c,l,d=WICK; f(m,c); f(m&(((X//4)+(Y//3))%2==0),l); f(m&(Y%3==2),d); f(m&((X//4+Y//3)%4==1)&(X%4==3),d)
def basket(x0,x1,py,y1,heap):
    """A wicker laundry basket. The washing in it is flat enough to stand on."""
    F,T,E,v,dep=top_of(x0,x1,py,7,y1,WICK[0],WICK[1],WICK[2]); wicker(F); f(E,'#a37640'); f(E&((((x0+10-X)//3)+(v.astype(int)//3))%2==0),'#8a6030')
    a,b,y=x0+10,x1+10,py+3; [ (f(ring(rm(q,y+8,q+11,y+12)),WICK[2]),R(q,y+8,q+11,y+12,'#5a3f24')) for q in ((a+b)//2-6,)]
    # washing folded over the rim, in two colours
    f(T,heap[0]); u=X+3*dep; w=b-a; f(T&(u>=a+w*.30)&(u<a+w*.64),heap[1]); f(T&(u>=a+w*.64),heap[2]); f(T&(dep==1),'#fffdf3'); f(T&(np.abs(u-a-w*.30)<1),K if False else '#8a8f92'); f(T&(np.abs(u-a-w*.64)<1),'#8a8f92')
    R(a,y,b,y+3,WICK[1]); R(a,y,b,y+1,'#f6dca8'); R(a,y+3,b,y+4,WICK[2])
    for q,k,c in ((a+5,9,heap[1]),(b-17,6,heap[0])): m=rm(q,y,q+11,y+k); f(ring(m)&(Y>y),'#7d5a34'); f(m,c); f(m&(X<q+2),'#fffdf3')
def ironing_board():
    """Long padded board on crossed steel legs, narrow end to the left."""
    x0,x1,py=222,326,410; st=('#a9b9bd','#eef4f2','#5f7378')
    for a,b in (((250,py+8),(312,478)),((312,py+8),(244,478))): m=ln(*a,*b,t=3); f(grow(m),K); f(m,st[0]); f(np.roll(ln(*a,*b),-1,0)&m,st[1])
    for x in (243,311): R(x-3,477,x+6,480,K); R(x-2,477,x+5,479,'#33454c')
    f(grow(em(280,447,2.6)),K); f(em(280,447,2.6),st[1])
    y=py+3; d=y-Y; c,l,dk='#7fb0c6','#c0dfea','#44748c'
    F=rm(x0+8,y,x1+8,y+6); T=(d>0)&(d<=5)&(X>=x0+8-3*d+np.where(d>3,4,0))&(X<x1+8-3*d); nose=em(x0+9,y-1,17,6)&(X<x0+10)&(Y>=y-5); u=x0+7-X; E=(u>=0)&(u<15)&(Y+np.floor(u/3.)>=y)&(Y+np.floor(u/3.)<y+6); M=F|T|E; f(ring(M),K); f(T,l); f(F,c); f(E,dk); R(x0+8,y,x1+8,y+1,'#ffffff'); f(F&(Y>=y+4),dk)
    [f(em(x-3*k,y-1-k,1.2,.9)&T,'#7fb0c6') for x in range(x0+14,x1+10,11) for k in (1,3)]; [f(em(x,y+2.6,1.1),l) for x in range(x0+14,x1+6,11)]
    m=rm(x1+2,y+6,x1+7,y+10); f(ring(m)&(Y>=y+6),K); f(m,st[0])
def machine(x0,x1,py,kind):
    """Washer or dryer, seen from the front: a round door, a row of controls."""
    F,T,E,v,dep=top_of(x0,x1,py,8,FL-1,'#e6ebe4','#fbfdf8','#a9b7b8','#ffffff','#cfd9d6'); a,b,y=x0+12,x1+12,py+4; m=(a+b)//2; R(b-3,y,b,FL-1,'#a9b7b8'); R(a,y,a+2,FL-1,'#fbfdf8'); f(E&(v>=FL-6),'#7d8f94'); R(a,FL-6,b,FL-1,'#8d9ea2'); R(a,FL-6,b,FL-5,'#5f7378'); f(T&(dep>=7),'#cfd9d6')
    R(a,y+13,b,y+14,'#a9b7b8'); R(a,y+14,b,y+15,'#fbfdf8'); q=rm(a+5,y+4,a+19,y+10); f(ring(q),'#7d8f94'); f(q,'#2f5866'); f(rm(a+7,y+6,a+13,y+8),'#8fe0c8' if kind=='washer' else '#ffd98c'); e=em(b-10,y+7.4,4); f(grow(e),K); f(e,'#c9d4d3'); f(em(b-11,y+6.4,1.6),'#ffffff'); R(b-11,y+4,b-10,y+7,'#d9695a' if kind=='dryer' else '#4f82a8'); [f(em(x,y+7.4,1.6),c) for x,c in ((a+25,'#d9695a'),(a+31,'#7fa58a'))]
    cy=y+38; f(em(m,cy,20.4),K); f(em(m,cy,19.4),'#c4d0d0'); f(em(m-1,cy-1,17.6),'#f4f8f5'); f(em(m,cy,16),'#8fa3a8'); f(em(m,cy,14.4),K); g=em(m,cy,13.4); f(g,'#3b6274' if kind=='washer' else '#4a4a52')
    if kind=='washer':
        w=g&(Y>cy+1+1.4*np.sin(X/2.6)); f(w,'#6fb0c4'); f(w&(Y<cy+3.4+1.4*np.sin(X/2.6)),'#dff3f3'); [f(em(m+p,cy+q,r)&g,c) for p,q,r,c in ((-6,6,4,'#f0bc4e'),(4,8,5,'#d9695a'),(8,4,3,'#f3efe4'),(-2,2,2.4,'#ffffff'),(6,-1,1.6,'#ffffff'))]
    else: [f(em(m+p,cy+q,r)&g,c) for p,q,r,c in ((-5,7,6,'#d8b27a'),(5,8,6,'#8fb7d0'),(1,4,4,'#f3efe4'))]; f(g&(np.hypot(X+.5-m,Y+.5-cy)>11),'#33333a')
    f(g&((X-m)+(Y-cy)*.8>-13)&((X-m)+(Y-cy)*.8<-8),'#a9d3de'); f(g&((X-m)+(Y-cy)*.8>-6)&((X-m)+(Y-cy)*.8<-4.4),'#a9d3de'); q=rm(m+15,cy-4,m+20,cy+5); f(ring(q),K); f(q,'#eef4f2')
def fold_towels():
    y=342
    for i,(c,l,d) in enumerate((('#7fa7c0','#b9d6e4','#54809b'),('#f3efe4','#fffdf3','#bcb8a6'),('#8fb58f','#bfdcb8','#638a66'))): q=y-7*i; m=A.rrect(418,q-7,446,q,2); f(ring(m)&(Y<y),K); f(m,c); f(m&(Y<q-5),l); f(m&(X>441),d); R(420,q-3,440,q-2,d)
def laundry_furniture(room,fl):
    T1='#7f979c'; w=room&~fl; add=lambda fn,sx=5,sy=3,a=.44,only=None: place(fn,sx,sy,a,w if only is None else only); soft=lambda fn,k=.80,sx=3,sy=2: PR.soft(fn,T1,k,.90,sx,sy,.34)
    PR.soft(mat,T1,.90,.95,2,1,.25,room); add(lambda:(A.wshelf(362,446,340,6)),3,6); soft(fold_towels,.88,2,1); add(lambda:machine(412,466,414,'dryer'),5,2,.42,room); add(lambda:machine(356,410,414,'washer'),5,2,.42,room); add(ironing_board,4,2,.36,room); add(lambda:basket(140,190,454,FL-1,('#f3efe4','#8fbdd4','#f6a8b6')),5,2,.42,room)
def house_outside():
    """The stone wall on the left, the sawn edge on the right with its open window, the roof and the stone foot."""
    FC.flipped(lambda:FC.wall(MX(10),TOP-9,NEAR+4,'stone',(1.0,.99,.96),[],lit=True,cutto=NEAR))
    FC.flipped(lambda:FC.inner(MX(XF),TOP-9,NEAR,'stone',[('postA',382,59,21,'blue',1,NEAR,126,403)],cutto=NEAR,out=OUT))
def sun(xi,sill,floor,x_from):
    h=floor-sill; a,b=xi-int((h+58)*1.05)-26,xi-int(h*1.05)-16; b_=poly((xi-20,sill-66),(xi-6,sill-3),(b,floor-6),(a-30,floor-6))&rm(xi-420,sill-80,xi,floor); S.mix(b_,'#ffe6a0',.13); d=floor-Y; u=X+3*d; S.mix((d>3)&(d<=17)&(u>=max(a,x_from))&(u<b),'#fff0b8',.34)
def house_roof():
    shelf(4,554,496,14,4,*STONE,skew=0,seed=2,step=52); origin(0,-456); FC.flipped(lambda:FC.foot(MX(10),True)); origin(0,0)
    FC.roof(2,568,124); Q_=im.copy(); S.bricks(210,72,266,126,S.LIT,5); f(ring(rm(210,72,266,126)),K); shelf(204,272,70,7,5,*STONE,skew=0,seed=4,step=22); [box3(x,52,x+14,66,'#c4694c','#e89672','#8a4640') for x in (218,242)]; S.antenna(420,126,40,'#3f5a66'); S.pigeon(330,126,1); S.pigeon(352,126,-1); m=np.abs(im-Q_).sum(-1)>0; Q.push(m,'#8b9fa6',P[0]*1.02,P[1])
OUT=None
def stage(n,fn):
    """Slow stages are kept between runs while working: set KEEP=1 to use them."""
    p=f'/tmp/h2_{n}.npy'
    if os.environ.get('KEEP') and os.path.exists(p): im[:]=np.load(p); return
    fn(); np.save(p,im)
def house():
    room,fl=laundry_room(); layer(laundry_scenery,room); Q.P[2:]=P[2:]; Q.push(room&~fl,'#8a9ea1',P[2],P[3],.86); Q.push(fl,'#97907f',.80,.92,.9,0); laundry_furniture(room,fl); house_outside(); sun(XF,390,NEAR,28); house_roof()
def main():
    global OUT
    global WITH,WITHOUT
    stage('back',backdrop); OUT=im[:,::-1].copy(); stage('house',house)
    import yard2 as YD
    WITHOUT=im.copy(); stage('yard',lambda:YD.paint(sys.modules[__name__])); WITH=im.copy(); import green2 as GH; GH.paint(sys.modules[__name__])
    a=np.clip(im,0,255).astype(np.uint8); cv2.imwrite(os.environ.get('SAVE','level2/yard.png'),a[...,::-1]); o={}
    for n,m in [('postA',FC.POSTS['postA'])]+list(NEAR_.items()): ys,xs=np.where(m); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; o[n]=np.dstack([a[y0:y1,x0:x1],m[y0:y1,x0:x1].astype(np.uint8)*255]); o[n+'_at']=np.array([x0-LX,y0])
    np.savez('post2.npz',**o); print(a.shape,{n:tuple(int(q) for q in v) for n,v in o.items() if n.endswith('_at')})
if __name__=='__main__': main()
