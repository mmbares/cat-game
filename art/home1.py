"""Level 1, Breakfast time, painted. Run:  CANVAS=1696x480 LEFT=36 python3 home1.py
Same tools, light and viewing direction as Over the rooftops: depth runs up and to the LEFT, 3 across for every 1 up.
The cat walks at y=420. Rooms start at y=88; the back wall meets the floor at 412 and the floor is cut away at 432."""
import sys, os
from base import *
import indoor as N, kitchen as KT, props as PR, facade as FC
from indoor import box3, grain, WD
W,H,LX=S.W,S.H,S.LX; MX=FC.MX; P=Hn.P
TOP,BACK,NEAR,FL=88,412,432,420
LXB,LXF=450,510          # right wall of the living room: far edge and near edge of the side you see
KXB,KXF=1566,1626        # right wall of the kitchen
CREAM=('#f1e2c0','#fffaf0','#d8c39a','#a08a66'); PALE=('#f0c992','#fde3b6','#c58f5c','#7a4f35')
def wall_of(XB_,XF):
    U=XF-1-X; V=Y+U//3; return U,V,(X>=XB_)&(X<XF)&(V<NEAR)&(V>=TOP)
def layer(fn,mask):
    """Paint something in full, but keep only the part inside mask."""
    keep=im.copy(); fn(); out=im.copy(); im[:]=keep; im[mask]=out[mask]
def side(x0,y0,y1,rise,c,inset=None):
    """Left side of a piece of furniture."""
    u=x0-1-X; v=Y+np.floor(u/3.); E=(u>=0)&(u<3*rise)&(v>=y0)&(v<y1); f(ring(E)&(X<x0)&(v>=y0),K); g=hx(c); f(E,g); f(E&(u<1),g*1.22); f(E&(u>=3*rise-2),g*.82); f(E&(v>=y1-5),g*.8)
    if inset: q=(u>=4)&(u<3*rise-4)&(v>=y0+9)&(v<y1-12); f(q,g*.90); f(q&((u==3*rise-5)|(v<y0+10)),g*.72); f(q&((u==4)|(v>=y1-13)),g*1.16)
# ------------------------------------------------------------------ shells
def ceiling(x0,x1):
    y=TOP; R(x0,y,x1,y+20,'#5b4034'); [R(x0,y+q,x1,y+q+1,'#48312a') for q in (6,13)]
    for x in range(x0-14,x1,58): box3(x,y+4,x+18,y+21,'#8a604a','#b98a66','#553a30'); grain(x+3,y+7,x+14,y+18,3,('#6f4836','#a87a5a'),x)
    m=rm(x0-2,y+21,x1+2,y+29); f(ring(m),K); f(m,'#efe2c4'); R(x0,y+21,x1,y+22,'#fffdf0'); R(x0,y+25,x1,y+26,'#cdbd9e'); R(x0,y+28,x1,y+29,'#b09f84'); S.mul(rm(x0,y+30,x1,y+37),(.70,.70,.80))
def living_shell(x0=-40,x1=700):
    R(x0,TOP,x1,BACK,'#a9c1b3'); f(rm(x0,TOP+28,x1,322)&((X//16)%2==0),'#a3bcae')
    for j,y in enumerate(range(TOP+40,320,22)):
        for x in range(8+(16 if j%2 else 0),x1,32):
            for a,b in ((0,-3),(0,-2),(-1,-1),(1,-1),(0,0),(-2,1),(2,1),(0,1),(0,2),(-3,0),(3,0)): R(x+a,y+b,x+a+1,y+b+1,'#bfd3c4')
            R(x,y,x+1,y+1,'#8fab9e')
    ceiling(x0,x1); a=322
    R(x0,a,x1,BACK,'#1f5560'); R(x0,a-1,x1,a,K); R(x0,a,x1,a+6,'#357f85'); R(x0,a,x1,a+1,'#7cc4b8'); R(x0,a+5,x1,a+6,'#184753'); R(x0,a+6,x1,a+9,'#184450')
    for x in range(-35,x1,40): m=rm(x,a+14,x+31,a+72); f(m,'#1b4b57'); R(x,a+14,x+31,a+15,'#0f2f3a'); R(x,a+14,x+1,a+72,'#0f2f3a'); R(x,a+71,x+31,a+72,'#3c8a8d'); R(x+30,a+14,x+31,a+72,'#3c8a8d'); n=rm(x+5,a+19,x+26,a+67); f(n,'#235f69'); R(x+5,a+19,x+26,a+20,'#3f8d90'); R(x+5,a+19,x+6,a+67,'#3f8d90')
    R(x0,BACK-11,x1,BACK-10,K); R(x0,BACK-10,x1,BACK,'#1b4b57'); R(x0,BACK-10,x1,BACK-9,'#4b9a98')
TILE=(846,1262)          # tiled splashback, from the breakfast bar to the end of the counter
def kitchen_shell(x0=400,x1=1680):
    R(x0,TOP,x1,BACK,'#ecd6a2'); f(rm(x0,TOP+28,x1,322)&((X//12)%2==0),'#e7cf98')
    for y in range(TOP+44,320,20):
        for x in range(x0-x0%24+10+(12 if (y//20)%2 else 0),x1,24): R(x-1,y,x+2,y+1,'#f5e6bd'); R(x,y-1,x+1,y+2,'#f5e6bd')
    ceiling(x0,x1); a=326
    R(x0,a,x1,BACK,'#4f7a62'); R(x0,a-1,x1,a,K); R(x0,a,x1,a+3,'#8bb38f'); [R(x,a+4,x+1,BACK-6,'#3f6450') or R(x+1,a+4,x+2,BACK-6,'#62907a') for x in range(x0,x1,10)]
    t0,t1=TILE; R(t0,272,t1,340,'#dfe8dc'); R(t0,271,t1,272,K); R(t0,272,t1,276,'#7fb0a0'); R(t0,272,t1,273,'#b7dccb')
    for j,y in enumerate(range(277,340,13)):
        R(t0,y+12,t1,min(340,y+13),'#b3c4bb')
        for x in range(t0-(6 if j%2 else 0),t1,13): R(max(t0,x+12),y,min(t1,x+13),min(340,y+13),'#b3c4bb'); R(max(t0,x),y,min(t1,x+12),y+1,'#f6faf0')
    for x in (t0,t1-3): R(x,272,x+3,340,'#7fb0a0'); R(x,272,x+1,340,'#b7dccb')
    f(rm(t0-1,272,t0,340)|rm(t1,272,t1+1,340),K)
    R(x0,BACK-11,x1,BACK-10,K); R(x0,BACK-10,x1,BACK,'#3f6450'); R(x0,BACK-10,x1,BACK-9,'#7ba887')
def boards(M,cols=('#a5734f','#99694a','#ad7c57','#905f44'),line='#6a4534',hi='#c4926a',marks=('#855740','#b88862'),seed=5):
    r=random.Random(seed); f(M,cols[0]); d=NEAR-Y
    for j in range(5):
        a=BACK+4*j; x=-60-r.randint(0,60); row=M&(Y>=a)&(Y<a+4)
        while x<640:
            w=r.randint(84,140); u=X+3*d; m=row&(u>=x)&(u<x+w); f(m,r.choice(cols)); f(m&(Y==a),hi); f(m&(u<x+3),line)
            for _ in range(w//18): q=r.randint(x,x+w-10); f(m&(u>=q)&(u<q+r.randint(4,14))&(Y==a+r.randint(1,2)),r.choice(marks))
            x+=w
        f(row&(Y==a+3),line)
def tiles(M):
    d=NEAR-Y; u=X+3*d; f(M,'#e8d5b2')
    for j in range(4):
        row=M&(Y>=BACK+5*j)&(Y<BACK+5*j+5); i=np.floor(u/32.).astype(int); q=row&((i+j)%2==0); f(q,'#bf6d50'); f(row&(Y==BACK+5*j),'#f7ead0'); f(q&(Y==BACK+5*j),'#d98a68'); f(row&(Y==BACK+5*j+4),'#8a5a48'); f(row&(u%32<2),'#a87862')
def foot_of_wall(M): f(M&(Y==BACK-1),K); S.mul(M&(Y>=BACK)&(Y<BACK+3),(.66,.64,.72))
def side_wall(XB_,XF,M):
    """The side wall is the back wall's own paper and panelling, laid along the slope and a little darker."""
    U,V,A=wall_of(XB_,XF); M=M&A; g=im.copy(); iy=np.clip(V-20,TOP,BACK-1); src=g[iy,np.clip(XB_-8-U+LX,0,W-1)]; im[M]=(src*np.array((.80,.79,.85),np.float32))[M]
    S.mul(M&(U>=XF-XB_-6),(.90,.90,.93)); S.mul(M&(X==XB_),(.62,.62,.68)); return A
def sash(x0,y0,x1,y1,view,bar=.40,mull=True):
    """A window in the back wall, seen from the room. view(x0,y0,x1,y1) paints what is outside."""
    m=rm(x0-7,y0-7,x1+7,y1+7); G=rm(x0,y0,x1,y1); f(ring(m),K); f(m,'#f1e6cb'); R(x0-7,y0-7,x1+7,y0-6,'#fffdf0'); R(x0-7,y0-7,x0-5,y1+7,'#fffdf0'); R(x1+5,y0-6,x1+7,y1+7,'#bfae93'); layer(lambda:view(x0,y0,x1,y1),G); f(ring(G)&m,K)
    for a,w,k in ((14,8,.22),(28,3,.3),(66,13,.17),(86,3,.26)): u=(X-x0)+(Y-y0)*.7; S.mix(G&(u>a)&(u<a+w),'#f4fdfb',k)
    ys=int(y0+(y1-y0)*bar); q=rm(x0,ys,x1,ys+5); f(ring(q)&G,K); f(q,'#f1e6cb'); R(x0,ys,x1,ys+1,'#fffdf0'); R(x0,ys+4,x1,ys+5,'#bfae93')
    if mull: c=(x0+x1)//2; q=rm(c-2,y0,c+2,ys); f(ring(q)&G&(Y<ys),K); f(q,'#f1e6cb'); R(c+1,y0,c+2,ys,'#bfae93')
    q=rm(x0-11,y1+7,x1+11,y1+11); f(ring(q),K); f(q,'#e9dcc0'); R(x0-11,y1+7,x1+11,y1+8,'#fffdf0'); S.drop(q,2,4,.34)
def morning(x0,y0,x1,y1,seed,low='garden'):
    """Early morning outside: a peach glow low in the sky, then hedges and a fence, or the house next door."""
    h=y1-y0
    for t,c in ((0,'#8fc3d6'),(.22,'#a9d3de'),(.42,'#cfe3d8'),(.58,'#f3e3bd'),(.72,'#f7d3a4')): R(x0,int(y0+h*t),x1,y1,c)
    r=random.Random(seed); w=x1-x0
    S.cloud([(x0+w*.30,y0+h*.36,h*.11),(x0+w*.46,y0+h*.30,h*.13),(x0+w*.62,y0+h*.37,h*.10)],seed,y0+h*.46)
    if low=='houses':
        for a,b,t,c,l,d,rf in ((0,.42,.56,'#d8c39a','#ead9b4','#b9a680','#8a6d66'),(.40,.74,.48,'#c08a7a','#d3a392','#9a6d66','#6d8797'),(.72,1.1,.60,'#8fb0b4','#aac8c8','#6f9197','#8a6d66')):
            p,q,v=x0+w*a,x0+w*b,y0+h*t; R(p,v,q,y1,c); R(p,v,p+1,y1,l); R(q-2,v,q,y1,d); f(pm([(p-3,v),(p+6,v-h*.10),(q-6,v-h*.10),(q+3,v)]),rf)
            for x in range(int(p)+6,int(q)-8,13):
                for y in range(int(v)+7,y1,18): R(x-1,y-1,x+7,y+11,l); R(x,y,x+6,y+10,'#f0c98a' if r.random()<.35 else '#6f9db0')
    foliage([(x0+w*k,y1-4+r.randint(-5,3),h*.13+r.randint(0,4)) for k in np.linspace(-.05,1.05,max(4,int(w//18)))],.10,seed+3,lo=2,hi=6); im[rm(x0,y0,x1,y1)]=im[rm(x0,y0,x1,y1)]*.90+hx('#fbe9c8')*.10
def beam(p,k=.13,c='#ffe6a0'): S.mix(pm(p),c,k)
# ------------------------------------------------------------------ outside
def outside():
    im[:]=hx('#4d83ab')
    for i,(y,c) in enumerate(((0,'#5890b4'),(16,'#66a5c5'),(36,'#78b9cd'),(60,'#93cbd9'),(110,'#b3dce2'),(220,'#cbe8e8'),(330,'#e2ecd8'))):
        R(-LX,y,W,H,c)
        if i: f(rm(-LX,y-1,W,y)&((X%4)<2),c)
    S.cloud([(150,34,22),(186,22,28),(222,36,20)],21,60); S.cloud([(720,30,26),(764,14,34),(812,32,26),(850,42,18)],23,66); S.cloud([(1290,36,20),(1326,22,28),(1366,38,20)],33,62)
    for x,y,w in ((330,18,60),(560,40,70),(1010,16,64),(1160,44,70),(1480,20,60)): S.wisp(x,y,w)
    foliage([(-30,404,30),(-24,374,22),(-34,340,18),(1652,400,28),(1660,366,22),(1650,424,24)],.08,61)
    t=np.load('town.npy')[962:1000].astype(np.float32); im[442:480]=t[:38,60:60+W]          # the same pavement and road as the last level of this world
    Q.push(rm(-LX,0,W,H),'#8b9fa6',P[0]*1.02,P[1])
def shell_and_walls():
    """Back walls, floors, the wall between the rooms with its archway, and the two outside walls."""
    kin=rm(LXB-20,TOP,KXF,NEAR); layer(kitchen_shell,kin)
    U,V,A=wall_of(KXB,KXF); fl=rm(LXB-20,BACK,KXF,NEAR)&~A; tiles(fl); foot_of_wall(rm(LXB-20,BACK-1,KXB,NEAR)); side_wall(KXB,KXF,rm(KXB,TOP,KXF,NEAR)); S.mul(fl&(X>=KXB)&(V<NEAR+3),(.70,.68,.74)); S.mul(rm(KXB-14,TOP+30,KXB,BACK),(.92,.92,.94))
def living_walls():
    """The living room side. The wall between the rooms stands on a slanted line, so the boards stop there and the tiles start beyond it."""
    U,V,A=wall_of(LXB,LXF); hole=(U>=0)&(U<50)&(V>=270)&(V<NEAR)&(X<LXF); strip=rm(LXF,TOP,LXF+18,270)
    floor=(Y>=BACK)&(Y<NEAR)&(X>=28)&(X<LXF)&((X<LXB)|(V>=NEAR)); wallm=(rm(28,TOP,LXB,BACK)|((X>=LXB)&(X<LXF)&(V>=TOP)&(V<NEAR)&(Y>=TOP)))&~hole; room=floor|wallm|(rm(LXB,TOP,LXF,TOP+30)&~hole)
    def paint():
        living_shell(); boards(rm(-LX,BACK,700,H)); foot_of_wall(rm(-LX,BACK-1,LXB,NEAR)); side_wall(LXB,LXF,rm(LXB,TOP,LXF,NEAR)); S.mul((X>=LXB)&(V>=NEAR)&(V<NEAR+3)&(U>=50),(.70,.68,.74)); S.mul(rm(LXB-14,TOP+30,LXB,BACK),(.92,.92,.94))
    layer(paint,room); return hole,strip,U,V,room
def archway(hole,strip,U,V):
    """The doorway between the rooms, sawn open at the front like the rest of the house. Three things only: the trim on the living room wall,
    the lining on the far side of the opening, and the sawn end of the wall above. Every line either runs straight up or along the slope."""
    # threshold: a wooden board as wide as the wall is thick, lying along the same slope
    L=(Y+np.floor((LXF-1-X)/3.)>=NEAR); T=(Y>=BACK)&(Y<NEAR)&(Y+np.floor((LXF+17-X)/3.)>=NEAR)&~L&(X>=LXF-50); a=np.mod(X+3*(Y-NEAR)+3000,1000)
    f(T,'#b07a50'); lx=X-(LXF-3*(NEAR-1-Y)); f(T&(lx<2),'#e2b180'); f(T&(lx>=8)&(lx<9),'#8a5c42'); f(T&(lx>=16),'#7a4f35'); f(ring(T)&(Y>=BACK)&(Y<NEAR)&~L&(lx>=18),'#6b4a38')
    # lining on the far side: a flat board as wide as the wall is thick
    x0=LXF-50; J=rm(x0,254,x0+18,416)&hole; f(J,'#efe1c1'); f(J&(X<x0+2),'#cbbb98'); f(J&(X>=x0+7)&(X<x0+11),'#dccca9'); f(J&(X==x0+7),'#fffaf0'); f(J&(X==x0+11),'#b7a585'); f(J&(X>=x0+16),'#c9b896'); S.mul(J&(V<276),(.78,.77,.82)); f(rm(x0+18,254,x0+19,416)&hole,K); f(rm(x0,416,x0+19,417)&(V<NEAR),K)
    S.mul(hole&(V<274)&(X>=x0+19),(.84,.84,.88))          # shade just under the wall
    # trim on the living room side: up the far edge and along the top, ending where the wall meets the floor
    C_=(X<LXF)&(U>=0)&(U<58)&(V>=261)&(V<NEAR)&~hole; f(ring(C_)&(X<LXF)&(V<NEAR+1),K); f(C_,'#e9dcc0'); side_=C_&(U>=50); top_=C_&(V<270)&~((U>=50)&(U-50>=(V-261)*8/9.))
    f(side_,'#e9dcc0'); f(side_&(U>=56),'#fffaf0'); f(side_&(U>=53)&(U<54),'#cdbd9e'); f(side_&(U<51),'#b7a585'); f(top_,'#efe3c9'); f(top_&(V<263),'#fffaf0'); f(top_&(V>=265)&(V<266),'#cdbd9e'); f(top_&(V>=269),'#b7a585'); P_=side_&(V>=418); f(P_,'#e3d5b7'); f(P_&(V<420),'#fffaf0'); f(P_&(U>=56),'#fffaf0'); f(side_&(V==417),'#a89878')
    f(hole&(np.roll(~hole,1,0))&(U<50)&(V==270),K); f(hole&(X==x0),K)
    # sawn end of the wall above the opening: plaster, studs, plaster, and the end of the board that lines the top
    a,b=LXF,LXF+18; R(a,TOP,b,270,'#b98a5e'); [f(rm(a+5,y,b-5,y+1),'#8d6240') for y in range(TOP+6,262,9)]; f(rm(a+5,TOP,b-5,264)&((X+2*Y)%11==0),'#d2a676'); R(a,TOP,a+5,270,'#f1e4c6'); R(a,TOP,a+1,270,'#fffaf0'); R(b-5,TOP,b,270,'#f1e4c6'); R(b-1,TOP,b,270,'#c9b896'); R(a+4,TOP,a+5,264,'#a08c70'); R(b-5,TOP,b-4,264,'#a08c70')
    R(a,264,b,270,'#efe1c1'); R(a,264,b,265,'#a08c70'); R(a,268,b,270,'#c3b28f'); f(rm(a-1,TOP,a,271)|rm(b,TOP,b+1,271)|rm(a-1,270,b+1,271),K)
    POST['postA']=rm(a-1,218,b+1,271).copy()               # the game draws this end over the cat, which passes behind it
POST={}
def cut_walls():
    FC.flipped(lambda:FC.wall(MX(10),TOP-9,NEAR+4,'stone',(1.0,.99,.96),[],lit=True,cutto=NEAR))
    FC.flipped(lambda:FC.cut(MX(1644),MX(KXF),TOP-9,NEAR,'stone',True))
    shelf(4,1650,436,14,4,*STONE,skew=0,seed=2,step=52); origin(0,-516); FC.flipped(lambda:FC.foot(MX(10),True)); origin(0,0)
    def extras():
        S.bricks(1180,14,1236,66,S.LIT,5); f(ring(rm(1180,14,1236,66)),K); shelf(1174,1242,12,7,5,*STONE,skew=0,seed=4,step=22); [box3(x,-6,x+14,8,'#c4694c','#e89672','#8a4640') for x in (1188,1212)]; S.antenna(470,66,40,'#3f5a66'); S.pigeon(300,66,1); S.pigeon(322,66,-1); S.pigeon(900,66,1)
    FC.roof(2,1664,64); Q_=im.copy(); extras(); m=np.abs(im-Q_).sum(-1)>0; Q.push(m,'#8b9fa6',P[0]*1.02,P[1])
# ------------------------------------------------------------------ scenery: drawn first, then softened
def picture(x0,y0,x1,y1,fn,c=(WD['m'],WD['h'],WD['d'])):
    box3(x0-4,y0-4,x1+4,y1+4,*c); f(ring(rm(x0,y0,x1,y1)),K); layer(fn,rm(x0,y0,x1,y1)); S.drop(rm(x0-4,y0-4,x1+4,y1+4),3,4,.36)
def hills():
    for y,c in ((170,'#f3d9a4'),(186,'#f7c99a'),(198,'#e9a98c')): R(330,y,430,240,c)
    f(em(396,190,7),'#fff3d3'); f((Y>206+6*np.sin(X/13.))&(Y<240),'#6f9db0'); f((Y>214+5*np.sin(X/9.+2)),'#4a7f86'); f((Y>224+3*np.sin(X/7.+1)),'#2f5f68'); [f(pm([(x-5,226),(x,212),(x+5,226)]),'#24505a') for x in (350,358,404)]
def boat():
    R(180,200,240,260,'#93cbd9'); R(180,246,240,260,'#4f82a8'); f(pm([(200,246),(222,246),(217,252),(205,252)]),'#c9604f'); f(pm([(211,222),(211,243),(221,243)]),'#fffdf0'); f(pm([(209,226),(209,243),(202,243)]),'#f6ead0')
def vine(P_,seed=1):
    r=random.Random(seed); pts=[]
    for (a,b),(c,d) in zip(P_,P_[1:]): f(ln(a,b,c,d),'#2f5f45'); n=max(1,int(math.hypot(c-a,d-b)//3.4)); pts+=[(a+(c-a)*i/n,b+(d-b)*i/n) for i in range(n)]
    for i,(x,y) in enumerate(pts+[P_[-1]]):
        s_=1 if i%2 else -1; x=int(round(x+s_*2)); y=int(round(y)); m=np.zeros((H,W),bool)
        for a,b in ((0,0),(1,0),(-1,0),(0,1),(0,-1),(s_,1),(s_*2,0)): m|=rm(x+a,y+b,x+a+1,y+b+1)
        f(ring(m)&(np.roll(m,1,0)|np.roll(m,1,1)),'#1b4540'); f(m,r.choice(('#5e9350','#8dba5c','#8dba5c','#3a7350'))); R(x-(s_<0),y-1,x+1-(s_<0),y,'#d3e88f')
def wall_clock(x,y):
    e=em(x,y,13); S.drop(e,3,4,.36); f(grow(e),K); f(e,'#4f82a8'); f(em(x-1,y-1,12),'#8fbdd4'); f(em(x,y,10.4),'#fbf6e4'); [f(em(x+8.4*math.sin(q),y-8.4*math.cos(q),.9),'#5a5876') for q in np.arange(12)*math.pi/6]; f(ln(x,y,x+4,y+3),K); f(ln(x,y,x,y-7),K); f(em(x+.5,y+.5,1.3),'#d9695a')
def print_():
    R(640,130,720,200,'#f3ead2'); foliage([(680,176,5),(674,170,4),(686,170,4),(680,163,4)],.2,41,lo=2); f(ln(680,176,680,190),'#5e7a4a'); [f(em(a,b,2.6),'#e08d66') for a,b in ((674,166),(686,164),(680,158))]
def living_scenery():
    sash(60,184,146,300,lambda *a:morning(*a,71,'houses')); picture(342,178,414,228,hills); picture(200,216,224,250,boat)
    v=N.vine; N.vine=vine; origin(-96,TOP); N.hanging_plant(); origin(0,0); N.vine=v
def living_floor():
    d=lambda cy:cy-(Y+.5); oval=lambda cx,cy,rx,rd:np.sqrt(((X+.5-cx+3*d(cy))/rx)**2+(d(cy)/rd)**2); A=rm(28,BACK+1,LXB+40,NEAR)&~((X>=LXB)&(wall_of(LXB,LXF)[1]<NEAR+3))
    e=oval(284,422.4,118,8.6); m=(e<=1)&A; S.mul(np.roll(m,(1,3),(0,1))&~m&A,(.62,.60,.68))
    for a,c in ((1,'#ead9b4'),(.95,'#2b4a5e'),(.80,'#f0dfba'),(.73,'#c98a35'),(.56,'#f0dfba'),(.50,'#2f7f80'),(.27,'#f0dfba'),(.20,'#c98a35')): f((e<=a)&A,c)
    t=np.floor((X+3*(422-Y))/9.)%2==0; f((e<=.92)&(e>.83)&t&A,'#6fa3b8'); f((e<=.48)&(e>.30)&t&A,'#54bdb0')
def basket():
    """The cat's own basket, in the morning sun. It is behind the cat, so it stays soft."""
    c,l,d='#b98a52','#e0b67c','#7d5937'; o=em(84,413,37,9.5); S.mul(em(92,424,42,5)&(Y>=BACK),(.66,.64,.72)); f(grow(o),K); f(o,c); f(o&(((X//3)+(Y//2))%2==0),l); f(o&(((X//3)+(Y//2))%4==1),d); f(ring(em(84,411.6,31,6.4)),K); f(em(84,411.6,31,6.4),'#8d5637'); q=em(84,413,29,5.4); f(q,'#d98aa0'); f(em(80,411.4,20,3),'#f3b4bf'); f(rm(47,412,121,413)&o&~q,l)
    b=(em(84,414,37,9.5)&(Y>=416)); f(ring(b)&(Y>=416),K); f(b,c); f(b&(((X//3)+(Y//2))%2==0),l); f(b&(((X//3)+(Y//2))%4==1),d); f(b&(Y==416),'#f3d3a0')
def kitchen_scenery():
    sash(636,272,736,322,lambda *a:morning(*a,83,'houses'),.99,False); c=(636+736)//2; q=rm(c-2,272,c+2,322); f(ring(q)&rm(636,272,736,322),K); f(q,'#f1e6cb'); R(c+1,272,c+2,322,'#bfae93')
    sash(970,232,1020,320,lambda *a:morning(*a,91)); sash(1284,240,1370,318,lambda *a:morning(*a,97),.46)
    picture(664,148,696,190,print_); wall_clock(1160,168)
    # the duct behind the range hood runs up to the ceiling
    m=rm(1036,117,1062,262); f(ring(m),K); f(m,'#a9b9bd'); f(m&(X<1041),'#dfe8e6'); f(m&(X>=1055),'#7d9096'); [R(1036,y,1062,y+2,'#7d9096') for y in (164,214)]; S.drop(m,4,0,.36)
def bowl():
    S.mul(em(1368,420,14,2.6)&(Y>=BACK),(.62,.60,.68)); m=pm([(1355,409),(1381,409),(1378,419),(1358,419)]); f(ring(m),K); f(m,'#4f82a8'); f(m&(X<1361),'#8fbdd4'); f(m&(X>1375),'#2f587a'); e=em(1368,409,12.8,2.8); f(ring(e)&(Y<409),K); f(e,'#8d5637'); [f(em(a,b,1.6),'#c08a60') for a,b in ((1361,408),(1366,407),(1371,408.6),(1376,408))]
# ------------------------------------------------------------------ furniture: crisp, in its own colours
TEAL=('#2f8f8f','#6cc9bd','#1a5059','#23686d'); WALN=('#a5714d','#d9a472','#6f4836','#7d5139'); SAGE=('#7fa58a','#b9d6b4','#547460','#66897a')
def frame(x0,x1,y,c=None,dk=None,foot=None,apron=8,low=None,ac=None):
    """Four legs and what runs between them, back to front: back legs, a lower shelf, the board under the top, then the front legs over all of it."""
    c=c or (WD['m'],WD['l'],WD['d']); dk=dk or (WD['d'],'#8a5c42','#4a302a'); g=foot or FL
    for x in (x0-3,x1-9): box3(x,y,x+5,g-4,*dk)
    if low: low()
    a,b=x0+18,x1+2
    if apron: m=rm(a,y,b,y+apron); f(ring(m)&(Y>=y),K); f(m,(ac or dk)[1] if ac is None else ac[0]); f(m&(Y>=y+apron-2),(ac or dk)[0] if ac is None else ac[1]); S.mul(m&(Y<y+2),(.80,.78,.84))
    for x in (x0+13,x1+1): box3(x,y,x+6,g,*c)
def knob(x,y): e=em(x,y,2.6); f(grow(e),K); f(e,'#ffd27a'); f(em(x-.6,y-.6,1),'#fff3c4')
def legs(x0,x1,y,c=(WD['m'],WD['l'],WD['d']),dk=(WD['d'],'#8a5c42','#4a302a')):
    for x in (x0-3,x1-9): box3(x,y,x+5,FL-4,*dk)
    for x in (x0+13,x1+1): box3(x,y,x+6,FL,*c)
def base(x0,x1,py,n,pal,top=CREAM,glass=False):
    """A cupboard that stands on the floor. x0..x1 and py are where the cat walks."""
    a,b,y=x0+12,x1+6,py+9; box3(a,y,b,FL-1,pal[0],pal[1],pal[2]); R(a,FL-5,b,FL-1,pal[2]); w=(b-a-4)/n
    for i in range(n): p,q=int(round(a+3+i*w)),int(round(a+i*w+w)); box3(p,y+5,q,FL-9,pal[3],pal[1],pal[2]); m=rm(p+4,y+9,q-4,FL-13); f(m,pal[0]); f(ring(m),pal[2]); knob(p+5 if (i%2 and n>1) else q-6,y+17)
    side(a,y,FL-1,6,pal[3],1); shelf(x0,x1,py+3,7,6,*top)
def upper(x0,x1,n,pal,glass=False,top=PALE):
    """A cupboard on the wall. The cat walks along its top (y=224) and ducks under it (y=286)."""
    a,b,y0,y1=x0+11,x1+7,232,288; F=rm(a,y0,b,y1); f(ring(F),K); f(F,pal[0]); R(a,y0,b,y0+3,pal[2]); R(a,y1-3,b,y1,pal[2]); R(a,y0,a+1,y1,pal[1]); w=(b-a-4)/n
    for i in range(n):
        p,q=int(round(a+3+i*w)),int(round(a+i*w+w)); box3(p,y0+5,q,y1-5,pal[3] if not glass else pal[0],pal[1],pal[2])
        if glass:
            g=rm(p+5,y0+10,q-5,y1-10); f(ring(g),K); f(g,'#3f5f66'); yy=(y0+y1)//2+1; R(p+5,yy,q-5,yy+2,pal[1])
            for x in range(p+10,q-7,9): e=em(x,yy-6,4.4); f(grow(e)&g,'#24404c'); f(e&g,'#f3efe4'); f(em(x,yy-6,2.4)&g,'#8fbdd4')
            for x in range(p+9,q-7,8): m=rm(x-3,y1-17,x+3,y1-10); f(ring(m)&g,'#24404c'); f(m&g,('#f6ead0','#7cc4b8','#f0c178')[(x//8)%3]); R(x-3,y1-17,x-2,y1-10,'#fffdf0')
            u=(X-p)+(Y-y0)*.8; S.mix(g&(u>22)&(u<31),'#e9fbfb',.34); S.mix(g&(u>35)&(u<38),'#e9fbfb',.40)
        else: m=rm(p+4,y0+9,q-4,y1-9); f(m,pal[0]); f(ring(m),pal[2])
        knob(p+4 if (i%2 and n>1) else q-5,(y0+y1)//2+6)
    side(a,y0,y1,6,pal[3]); shelf(x0,x1,227,5,6,*top)
def solid(m,n,top,sidec,line=True):
    """Give a flat front any shape some depth: it runs back up and to the left, 3 across for 1 up. Returns the parts seen from above and from the left."""
    b=np.zeros_like(m)
    for k in range(1,3*n+1): b|=np.roll(m,(-((k+2)//3),-k),(0,1))
    b&=~m; up=np.zeros_like(m); 
    for k in range(1,n+3): up|=np.roll(m,-k,0)
    t=b&up; l=b&~up
    if line: f(ring(m|b),K)
    f(l,sidec); f(t,top); return t,l
def rrect(x0,y0,x1,y1,r=3): return (rm(x0+r,y0,x1-r,y1)|rm(x0,y0+r,x1,y1-r)|em(x0+r,y0+r,r)|em(x1-r,y0+r,r)|em(x0+r,y1-r,r)|em(x1-r,y1-r,r))
CO=dict(c='#4a80a8',l='#6fa5c8',h='#a6cfe6',p='#d3ecf6',d='#356487',x='#224a66',dd='#2a5474')
def couch():
    """Two-seat couch. It is described as solid shapes (solid3.py), so the arms, the cushions and the back always fit together and nothing can be painted in the wrong order.
    x is along the front; the cat's line is 3.5 back, which puts it 10.5 to the left of these numbers."""
    import solid3 as Z
    C=CO; pal=(C['x'],C['dd'],C['d'],C['c'],C['l'],C['h']); y0=423.5; AL,AR=327.5,437.5; deep=9.; q0,q1=AL+7,AR-7; mid=(q0+q1)/2.
    back=Z.box(AL-6,AR+6,6.2,deep,7,62.5,6); cL,cR=Z.box(q0+.5,mid-.3,3.9,6.8,31,57,6),Z.box(mid+.3,q1-.5,3.9,6.8,31,57,6)
    def pillow(x,z,h):
        u,v=(x-371)/14.5,(h-46)/13.5; p=1+.17*(np.abs(u)**2+np.abs(v)**2-1.5); u,v=u/p,v/p; t=np.sqrt(np.clip((1-u*u)*(1-v*v),0,None)); return np.where((np.abs(u)<1)&(np.abs(v)<1)&(np.abs(x-371)<18)&(np.abs(h-46)<17),np.abs(z-(12.5+(h-46)*.10))-1.2-6*t,9.)
    def throw(x,z,h): return np.maximum(np.minimum(back(x,z,h),cR(x,z,h))-1.4,np.maximum(np.maximum(401-x,x-424),39-h))
    parts=[('back',back),('cL',cL),('cR',cR),('throw',throw),('pillow',pillow),('sL',Z.box(q0+.4,mid-.2,.5,6.4,19,34.5,3.4)),('sR',Z.box(mid+.2,q1-.4,.5,6.4,19,34.5,3.4)),('base',Z.box(q0-1,q1+1,.9,8.6,7,19.5,1.)),
        ('postL',Z.box(AL-7,AL+7,.2,deep,7,36,1.5)),('postR',Z.box(AR-7,AR+7,.2,deep,7,36,1.5)),('armL',Z.roll(AL,35,9,0,deep)),('armR',Z.roll(AR,35,9,0,deep))]+[('foot%d%d'%(i,k),Z.box(x-2.6,x+2.6,d,d+1.1,.2,8,1.)) for i,x in enumerate((AL,AR)) for k,d in enumerate((.5,deep-1.6)) if (i,k)!=(1,1)]
    v=Z.look(parts,y0,AL-10,AR+10,66,deep); p=v['part']; x,h,d=v['x'],v['h'],v['d']; nx,nz,nh=v['n']; front=nz<-.75
    S.mul((X>=AL-8-3*3)&(X<AR+10)&(Y>=y0-9)&(Y<y0+1)&(X+3*(y0-Y)>=AL-6)&(X+3*(y0-Y)<AR+12),(.60,.58,.68)); f(ring(v['all']),K)
    t=Z.tone(v,5.2,3.05,1.05,1.7); cloth=v['all']&~p['pillow']&~p['throw']; Z.paint(cloth,t,pal); Z.seams(v,C['x'])
    # seat cushions: piping along the front edge; back cushions: a button each, with the cloth pulled toward it
    for n in ('sL','sR'): f(p[n]&(nh>.55)&(nh<.86)&(nz<0),C['h'])
    for bx in (349.,394.):
        for n in ('cL','cR'): r_=np.hypot(x-bx,h-45); a=np.abs(np.abs(x-bx)-np.abs(h-45)); f(p[n]&front&(r_>1.8)&(r_<6)&(a<.75),C['d']); f(p[n]&front&(r_<=1.8),C['x']); f(p[n]&front&(np.hypot(x-bx+.7,h-46)<.9),C['h'])
    f(p['base']&front&(h<9),C['dd']); f(p['base']&front&(h>=9)&(np.mod(x-q0,12)<1),C['x']); f(p['base']&front&(h>=9)&(np.mod(x-q0,12)>=1),C['d'])
    # the round end of each arm: piping and a brass button; two folds in the cloth below
    for n,a in (('L',AL),('R',AR)):
        r_=np.hypot(x-a,h-35); q=p['arm'+n]&front; f(q,'#5f95bd'); f(q&(r_>=6)&(r_<7),C['x']); f(q&(r_<2.6),'#e8b46a'); f(q&(np.hypot(x-a+.8,h-35.8)<1.1),'#fff0c0'); q=p['post'+n]&front; f(q&(x<a-4.6),C['l']); f(q&(x>a+4.8),C['d']); f(q&((np.abs(x-a+2.4)<.5)|(np.abs(x-a-2.6)<.5))&(h>12)&(h<21),C['d']); f(q&(h<9),C['dd'])
    [Z.paint(p[n],t,(WD['d'],WD['d'],'#8a5c42',WD['m'],WD['l'],WD['h'])) for n in p if n.startswith('foot')]
    # the throw: stripes across, a woven texture, a fringe
    q=p['throw']; run=np.where(d>6.2,70+d,h); f(q,'#efe2c4'); b=(np.floor((run-1)/3.6).astype(int)%3==1)&(run<64); f(q&((np.floor(x)+np.floor(h/2.))%4==0),'#d8c8a4'); f(q&b,'#3f8f97'); f(q&b&((np.floor(x)+np.floor(h/2.))%4==0),'#2f7a80'); f(q&(nh>.7),'#fffdf0'); f(q&(x>422),'#b9a983'); f(q&(h<41)&(np.mod(np.floor(x),3)==0),C['c'])
    # the pillow: lighter toward the light, a stitched edge and a fish
    q=p['pillow']; a=(x-371)*.75-(h-46); [f(q&(a<k),c) for k,c in ((99,'#a06f20'),(15,'#c18a2c'),(8,'#e3ac3a'),(-9,'#f3c65c'),(-17,'#ffe08a'))]; f(ring(q),'#6b4417'); e=np.maximum(np.abs(x-371)/14.5,np.abs(h-46)/13.5); f(q&(e>.80)&(e<.88),'#c98a35')
    fish=(((x-372.5)/6.4)**2+((h-46)/3.6)**2<1)|((x<367.4)&(x>361.6)&(np.abs(h-46)<(367.8-x)*.62)); f(q&fish,'#fdf3dc'); f(q&(np.hypot(x-376,h-46.9)<.8),'#6b4417')
def footstool():
    """A long, low footstool that goes with the couch."""
    c,l,h,d,x='#c9785a','#e39a78','#f7c3a4','#96503a','#5e2f24'
    for a in (165,221): box3(a,408,a+5,416,WD['d'],'#8a5c42','#4a302a')          # back legs, reaching up under the frame
    F=rm(182,413,237,416); solid(F,6,WD['l'],WD['d']); f(F,WD['m']); R(182,413,237,414,WD['h']); [R(q,414,q+1,415,'#ffd27a') for q in range(185,236,5)]
    m=rrect(181,404,238,413,4); solid(m,6,l,d); f(m,c); f(m&(Y<406),l); f(m&(Y<405),h); f(m&(Y>=411),d); f(m&(X<183),l); dep=404-Y; u=X+3*dep; T=(dep>0)&(dep<=5)&(u>=187)&(u<233)
    for q in range(191,236,11): f(T&(np.abs(np.mod(u+dep*2-q,22)-0)<1),d); f(T&(np.abs(np.mod(u-dep*2-q,22)-0)<1),d); e=(np.abs(u-q)<1.6)&(dep==3); f(e&T,h); R(q,406,q+1,411,d)
    for a in (184,229): m=em(a+3,418.4,3.4,2.9); f(ring(m)&(Y>=416),K); f(m&(Y>=416),WD['m']); f(m&(X<a+2)&(Y>=416),WD['h'])
def wshelf(x0,x1,py,seed=4): [f(pm([(x,py+7),(x+5,py+7),(x,py+16)]),'#4a302a') for x in (x0+12,x1-2)]; shelf(x0,x1,py+3,5,5,*WOOD,seed=seed)
def chair_back(x0,x1,py,c=(WD['m'],WD['h'],WD['d'])):
    """The back of a chair that faces us stands behind the seat, against the wall side. Scenery, so it is softened."""
    a,b=x0-4,x1-4
    for x in (a,b-5): box3(x,py-42,x+5,py+4,*c)
    for y in (py-38,py-26): box3(a+2,y,b-2,y+7,*c)
def chair(x0,x1,py,c=None): legs(x0,x1,py+6,*(WHITE if c else ())); shelf(x0,x1,py+3,5,5,*(c or WOOD),seed=3)
def dining_table():
    frame(600,702,355,apron=10); shelf(600,702,351,7,7,*WOOD,seed=6); grain(614,353,710,357,12,('#8a5c42','#c4926a'),4)
WHITE=(('#e9e2cf','#fffdf0','#a9a18c'),('#b9b19b','#d8d0ba','#8d8570'))
def breakfast_table():
    frame(1306,1410,357,WHITE[0],WHITE[1],apron=10,ac=('#d8d0ba','#a9a18c')); shelf(1306,1410,353,7,7,'#7cb8c9','#c3e2ee','#4f8fa8','#2c5f74',skew=None)
def bar():
    """The raised end of the counter: tongue-and-groove boards under a thick wooden top."""
    F,T,E,v,dep=FC.blockL(841,885,344,419,6,TEAL[0],TEAL[1],TEAL[3],TEAL[1],TEAL[1]); [f(F&(X==x),'#1f6a6c') for x in range(847,885,7)]; [f(F&(X==x+1),'#4aa7a1') for x in range(847,885,7)]; R(841,414,885,419,TEAL[2]); f(E&(np.mod(840-X,6)==5),'#174d52'); f(E&(v>=414),'#143f45'); S.mul(F&(Y<350),(.70,.70,.78)); shelf(830,878,339,8,6,*PALE,seed=0)
def sink():
    q=pm([(941,345),(976,345),(967,341),(932,341)]); f(ring(q),K); f(q,'#59707a'); f(q&(Y<342),'#33454c'); f(q&(Y>=344),'#8fa6ad')
def faucet():
    for a in (rm(951,326,954,341),rm(951,326,964,329),rm(961,326,964,334)): f(grow(a),K)
    R(951,326,954,341,'#c4cfcc'); R(951,326,964,329,'#e8eeea'); R(961,326,964,334,'#c4cfcc'); R(951,326,952,341,'#ffffff'); f(em(947,339,2.2),K); f(em(947,339,1.4),'#d9695a'); f(em(958.5,339,2.2),K); f(em(958.5,339,1.4),'#4f82a8')
def soap():
    m=rm(926,331,934,344); f(ring(m)&(Y<344),K); f(m,'#8dba5c'); f(m&(X<928),'#dcf0a8'); f(m&(X>931),'#5e7a4a'); R(928,336,933,340,'#fbf6e4'); f(ring(rm(928,326,932,331)),K); R(928,326,932,331,'#efe2c4'); R(925,326,929,328,'#efe2c4'); f(ring(rm(925,326,928,328))&(X<925),K)
def stool():
    legs(984,1014,386); shelf(984,1014,383,6,5,'#f0bc4e','#ffe9ae','#c98a35','#7d5122')
def stove():
    a,b=1032,1102; box3(a,352,b,FL-1,'#e9e2cf','#fffdf0','#b3a78f'); m=rm(a+8,368,b-8,402); f(ring(m),K); f(m,'#40525c'); f(pm([(a+12,402),(a+34,368),(a+44,368),(a+22,402)]),'#61798a'); f(pm([(a+48,368),(a+51,368),(a+29,402),(a+26,402)]),'#61798a'); R(a+8,363,b-8,365,'#8d9aa0'); R(a+8,363,b-8,364,'#c4cfcc'); [f(grow(em(x,357.5,2.8)),K) or f(em(x,357.5,2.8),'#d9695a') for x in (a+10,a+22,b-22,b-10)]; R(a+4,407,b-4,408,'#b3a78f'); box3(a+26,410,b-26,413,'#8d9aa0','#c4cfcc','#59656c')
    side(a,353,FL-1,6,'#bdb39b',1); shelf(1020,1096,345,7,6,'#6b7a81','#a9b9bd','#4a585f','#26343b'); [f(em(x,342,9,1.7),'#33454c') or f(ring(em(x,342,9,1.7)),'#8d9aa0') for x in (1040,1078)]
def trash():
    c=('#a9b9bd','#e8eeea','#64787f'); m=pm([(1108,384),(1144,384),(1142,FL-1),(1110,FL-1)]); f(ring(m),K); f(m,c[0]); f(m&(X<1113),c[1]); f(m&(X>=1116)&(X<1119),'#d3dddc'); f(m&(X>1136),c[2]); f(m&(Y>FL-6),c[2]); f(m&(Y>=390)&(Y<391),c[2]); box3(1120,FL-4,1132,FL,'#33454c','#59656c','#1c2b33')
    shelf(1100,1134,379,5,5,'#c4d2d4','#ffffff','#8fa1a7','#4d6069'); e=em(1117,376.4,5,1.4); f(e,'#8fa1a7')
def hood():
    """Steel range hood. Its flat top is wide enough for a cat; the slope and the row of buttons say what it is."""
    c,l,d='#b9c7c9','#f4f8f6','#7d9096'; F,T,E,v,dep=FC.blockL(1037,1113,258,280,6,c,'#e3ebea',d,l,'#a9b9bd'); f(T&(dep==1),'#ffffff')
    for k in range(5): q=F&(np.abs((X+.5-1075)/38.)>.30+.70*(Y-258)/22.+k*.0); 
    sl=(X+.5<1053-(Y-258)*.72)|(X+.5>1097+(Y-258)*.72); f(F&sl,'#94a5aa'); f(F&~sl&(X+.5<1056-(Y-258)*.72),'#ffffff'); f(F&~sl&(X>=1060)&(X<1063),'#d6e0e0'); f(F&~sl&(X+.5>1093+(Y-258)*.72),d); R(1037,258,1113,259,l)
    m=rm(1033,280,1117,289); f(ring(m),K); f(m,'#a9b9bd'); R(1033,280,1117,282,l); R(1033,287,1117,289,'#64787f'); [f(em(x,284.6,1.5),'#33454c') for x in (1086,1093,1100)]; f(em(1107,284.6,1.5),'#d9695a'); R(1044,284,1070,287,'#ffe9a8')
    u=1032-X; q=(u>=0)&(u<18)&(Y+np.floor(u/3.)>=280)&(Y+np.floor(u/3.)<289); f(ring(q)&(X<1033)&(Y+np.floor(u/3.)>=280),K); f(q,'#6f838a'); f(q&(Y+np.floor(u/3.)<282),'#c4d2d4')
def fridge():
    a,b=1535,1595; m=rm(a,276,b,FL-2)&~(rm(a,276,a+3,278)|rm(b-3,276,b,278)); f(ring(m),K); f(m,'#ef9f8a'); f(m&(X<a+4),'#ffd0bc'); f(m&(X>b-8),'#b8665a'); R(a,320,b,321,K); R(a,321,b,322,'#ffd0bc'); R(a,FL-7,b,FL-2,'#a5564c'); [(f(ring(rm(a+5,p,a+9,q)),K),R(a+5,p,a+9,q,'#e8eeea'),R(a+5,p,a+6,q,'#ffffff')) for p,q in ((292,314),(330,360))]
    n=pm([(1558,340),(1577,338),(1578,358),(1559,360)]); f(n,'#fbf0d6'); R(1562,346,1573,347,'#8d9aa0'); R(1562,351,1571,352,'#8d9aa0'); f(em(1567,340,1.9),'#4f82a8'); f(em(1580,300,3),'#ffd75e'); f(em(1573,305,2.4),'#7cc4b8')
    side(a,277,FL-2,6,'#c9786a'); shelf(1526,1586,275,5,6,'#ffd6c8','#fff6ee','#ef9f8a','#b8665a')
def panrack():
    for a,b in ((1436,1433),(1470,1468)): f(ln(a,117,b,236),'#5a4038')
    for a,b in ((1450,1446),(1484,1484)): f(ln(a,117,b,238),K)
    shelf(1430,1478,237,5,5,*WOOD,seed=8)
    for x,h_,c in ((1446,16,'#8d9aa0'),(1463,22,'#c98a55'),(1479,14,'#59656c')): R(x,242,x+1,248,K); e=em(x,248+h_*.5,7); f(grow(e),K); f(e,c); f(em(x-2,246+h_*.5,2.6),'#fff3d3')
def dryrack():
    for a,b in ((1282,1278),(1364,1362)): f(ln(a,117,b,226),'#5a4038')
    for a,b in ((1296,1292),(1382,1380)): f(ln(a,117,b,228),K)
    shelf(1270,1376,227,4,6,*WOOD,seed=0); d=227-Y; T=(d>1)&(d<=6)&(X>=1279-3*d+4)&(X<1385-3*d-4); f(T&(d%2==0),'#a8734f')
def towels():
    for x,w,h_,c,l,d,st in ((1290,26,40,'#6fa3c6','#a9cfe4','#4a7ca3','#f3efe4'),(1322,20,32,'#f0bc4e','#ffdc86','#c98a35',None),(1348,24,44,'#7fa58a','#b9d6b4','#547460','#f3efe4')):
        m=pm([(x,231),(x+w,231),(x+w-1,231+h_),(x+1,231+h_-1)]); f(ring(m)&(Y>=231),K); f(m,c); f(m&(X<x+3),l); f(m&(X>=x+w-4),d); f(m&(np.abs(X-x-w*.45)<.6)&(Y>240),d)
        if st: [f(m&(Y>=231+h_-q)&(Y<231+h_-q+2),st) for q in (6,11)]
def herbs():
    for i,x in enumerate((968,986,1004)): m=pm([(x-6,248),(x+6,248),(x+4,258),(x-4,258)]); f(ring(m),K); f(m,'#c4694c'); f(m&(X<x-3),'#e89672'); f(m&(X>x+2),'#8a4640'); f(rm(x-6,248,x+6,250),'#e89672'); foliage([(x,243,6),(x-4,246,4),(x+4,246,4)],.20,7+i)
def plates():
    for x,c in ((640,'#4f82a8'),(658,'#e8b23f'),(694,'#54bdb0'),(712,'#4f82a8'),(730,'#e8b23f')): e=em(x,243.4,7.4); f(grow(e)&(Y<252),K); f(e&(Y<252),'#f6f1e4'); f(em(x,243.4,5.2)&~em(x,243.4,4),c); f(em(x-2,240,1.6),'#ffffff')
def fruit():
    m=pm([(783,342),(811,342),(806,353),(788,353)]); [f(grow(em(x,y,4.6)),K) or f(em(x,y,4.6),c) or f(em(x-1.4,y-1.4,1.4),l) for x,y,c,l in ((790,339,'#e0604f','#ffb09c'),(798,337,'#efb84a','#fff0b8'),(805,339,'#8dba5c','#dcf0a8'))]; f(ring(m)&(Y<353),K); f(m,'#4f82a8'); f(m&(X<787),'#8fbdd4'); f(m&(X>805),'#2f587a'); R(784,345,810,347,'#f3efe4')
def main():
    outside(); shell_and_walls(); hole,strip,U,V,lroom=living_walls(); kroom=rm(LXB,TOP,KXF,NEAR)&~lroom
    layer(living_scenery,lroom); layer(living_floor,lroom); layer(kitchen_scenery,kroom); lf=lroom&(Y>=BACK)&~((X>=LXB)&(V<NEAR)); KU,KV,KA=wall_of(KXB,KXF); kf=kroom&(Y>=BACK)&~KA
    Q.P[2:]=P[2:]; T1,T2='#5d7c82','#8f8f76'; Q.push(lroom&~lf,T1,P[2],P[3],.86); Q.push(lf,'#83624c',.80,.95,.9,0); Q.push(kroom&~kf,T2,P[2],P[3],.86); Q.push(kf,'#a07a62',.78,.92,.9,0)
    # sun through the living room window, onto the basket
    beam([(62,190),(146,190),(150,424),(20,424)],.10); S.mix(lf&pm([(34,412),(134,412),(150,426),(20,426)]),'#fff0b8',.30); beam([(972,236),(1020,236),(1012,342),(936,342)],.12); S.mix(rm(970,232,1020,320),'#fff3c4',.20); S.mix(rm(1284,240,1370,318),'#fff3c4',.12)
    PR.soft(basket,T1,.92,.96,3,2,.3); PR.soft(bowl,T2,.86,.92,3,2,.3)
    w=(lroom&~lf)|(kroom&~kf); add=lambda fn,sx=5,sy=3,a=.46,only=None: place(fn,sx,sy,a,w if only is None else only); anyw=lroom|kroom; soft=lambda fn,t,k=.80,sx=3,sy=2: PR.soft(fn,t,k,.90,sx,sy,.34)
    # living room
    add(footstool,5,2,.4,anyw); add(lambda:wshelf(250,302,274,4),3,5); add(lambda:wshelf(352,404,310,9),3,5); add(couch,5,2,.42,anyw)
    soft(lambda:PR.photo(288,276,11,14,'#f3b4bf','#8a604a'),T1); soft(lambda:PR.books(391,312,((4,13,'gold'),(5,16,'teal'),(4,12,'cream'))),T1); soft(lambda:PR.pile(352,312,((16,0,'blue'),(13,1,'green'))),T1)
    # up on the wall, right to left
    add(dryrack,3,6); soft(towels,T2,.86); add(panrack,3,5); add(lambda:upper(1104,1216,3,TEAL),5,5); add(hood,5,5); add(lambda:shelf(950,1028,263,4,5,*WOOD,seed=2),3,5); soft(herbs,T2,.86,2,1); add(lambda:upper(862,950,2,TEAL),5,5); add(lambda:upper(752,850,2,WALN,True),5,5); add(lambda:shelf(612,752,255,5,5,*WOOD,seed=7),3,6); soft(plates,T2,.88,2,1); add(lambda:upper(528,612,2,WALN,True),5,5)
    # along the floor, right to left
    add(fridge,5,2,.42,anyw); add(lambda:wshelf(1436,1482,312,5),3,5); soft(lambda:(PR.jars(1450,314,('#d9695a','#e8b23f','#6f8f5a')),PR.jars(1470,314,('#a86a48','#e8b23f','#d9695a'))),T2,.86)
    soft(lambda:chair_back(1424,1452,380,('#e9e2cf','#fffdf0','#a9a18c')),T2,.80); add(breakfast_table,4,2,.36,anyw); add(lambda:chair(1424,1452,380,('#7cb8c9','#c3e2ee','#4f8fa8','#2c5f74')),4,2,.36,anyw)
    add(lambda:base(1138,1250,342,3,TEAL),5,2,.42,anyw); add(trash,4,2,.36,anyw); add(stove,5,2,.42,anyw); add(stool,4,2,.36,anyw); add(lambda:(base(878,978,342,2,TEAL),sink()),5,2,.42,anyw); soft(faucet,T2,.9,2,1); soft(soap,T2,.88,2,1); add(bar,5,2,.42,anyw); add(lambda:base(738,830,354,2,WALN,PALE),5,2,.42,anyw); soft(fruit,T2,.86)
    soft(lambda:chair_back(562,592,380),T2,.80); add(dining_table,4,2,.36,anyw); add(lambda:chair(562,592,380),4,2,.36,anyw)
    archway(hole,strip,U,V); cut_walls()
    for r_,a_ in ((56,.13),(42,.16),(30,.20)): S.mix(em(567,204,r_,r_*.76)&(Y<222)&kroom,'#fff6c8',a_)
    a=np.clip(im,0,255).astype(np.uint8); cv2.imwrite(os.environ.get('SAVE','level1/home.png'),a[...,::-1]); m=POST['postA']; ys,xs=np.where(m); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; np.savez('post1.npz',p=np.dstack([a[y0:y1,x0:x1],m[y0:y1,x0:x1].astype(np.uint8)*255]),at=np.array([x0-LX,y0])); print(a.shape,'post at',x0-LX,y0)
if __name__=='__main__': main()
