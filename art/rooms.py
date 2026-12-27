"""The three rooms with the front wall taken away. Depth runs up and to the LEFT, 3 across for 1 up, like the houses:
the back wall ends at x=610, and the wall on the right (610..670) shows its inside face. The floor is 20 deep (312..332)."""
import sys, inspect
from base import *
import indoor as N, kitchen as KT, props as PR
from indoor import box3, grain, WD
P=Hn.P; H=S.H; BACK,NEAR,XB_,XF=312,332,610,670
U=XF-1-X; V=Y+U//3; SIDE=(X>=XB_)&(X<XF)&(V<NEAR); FLOOR=(X>=0)&(X<XF)&(Y>=BACK)&(Y<360)&~SIDE; ROOM=(X>=0)&(X<XF)&(Y>=0)&(Y<360)
def save(n): a=np.clip(im,0,255).astype(np.uint8)[:360,:XF]; np.save(n+'.npy',a); cv2.imwrite(f'out/{n}.png',cv2.resize(a[...,::-1],None,fx=2,fy=2,interpolation=cv2.INTER_NEAREST))
def stretch(c,n=16,x0=0,x1=None,a=im):
    """Everything below row c moves down n; row c is repeated in the gap."""
    a[c+n:,x0:x1]=a[c:-n,x0:x1].copy(); a[c:c+n,x0:x1]=a[c,x0:x1]
def side(x0,y0,y1,rise,c,inset=None):
    """Left side of a piece of furniture."""
    u=x0-1-X; v=Y+np.floor(u/3.); E=(u>=0)&(u<3*rise)&(v>=y0)&(v<y1); f(ring(E)&(X<x0)&(v>=y0),K); g=hx(c); f(E,g); f(E&(u<1),g*1.22); f(E&(u>=3*rise-2),g*.82); f(E&(v>=y1-5),g*.8)
    if inset: q=(u>=4)&(u<3*rise-4)&(v>=y0+9)&(v<y1-12); f(q,g*.90); f(q&((u==3*rise-5)|(v<y0+10)),g*.72); f(q&((u==4)|(v>=y1-13)),g*1.16)
def build(shell,scenery,cuts,floor,keep=(),after=None):
    """Shell and scenery are drawn at their old height, the wall is lengthened by 16, then the new floor and the right wall go in."""
    shell(); s0=im.copy(); mul=S.mul; clip=lambda m,c,a=1.:mul(m&(YY<296),c,a); YY=S.YB; N.mul=clip; S.mul=clip; scenery(); S.mul=mul; N.mul=mul; s1=im.copy(); stretch(255,a=s0)
    for x0,x1,c in cuts: stretch(c,16,x0,x1,s1)
    im[:]=s0; g=im.copy(); iy=np.clip(V-20,0,BACK-1); src=g[iy,np.clip(604-U,0,639)]; im[SIDE]=(src*np.array((.80,.79,.85)))[SIDE]; floor()
    D=(np.abs(s1-s0).sum(-1)>2)&~SIDE&(X<XB_); k=D&(Y<BACK); im[k]=s1[k]
    for x0,x1 in keep: k=D&(Y>=BACK)&(Y<BACK+14)&(X>=x0)&(X<x1); im[k]=s1[k]
    if after: after()
    # the corner where the two walls meet, and the foot of the right wall
    S.mul(rm(XB_-14,30,XB_,BACK),(.92,.92,.94)); S.mul(rm(XB_-5,30,XB_,BACK),(.90,.90,.93)); S.mul(SIDE&(U>=54),(.90,.90,.93)); S.mul((X==XB_)&SIDE,(.62,.62,.68)); S.mul(FLOOR&(X>=XB_)&(V<NEAR+3),(.70,.68,.74))
def boards(cols,line,hi,marks,seed=5):
    r=random.Random(seed); f(FLOOR,cols[0]); d=NEAR-Y
    for j in range(5):
        a=BACK+4*j; x=-60-r.randint(0,60); row=FLOOR&(Y>=a)&(Y<a+4)
        while x<XF+90:
            w=r.randint(84,140); u=X+3*d; m=row&(u>=x)&(u<x+w); f(m,r.choice(cols)); f(m&(Y==a),hi); f(m&(u<x+3),line)
            for _ in range(w//18): q=r.randint(x,x+w-10); f(m&(u>=q)&(u<q+r.randint(4,14))&(Y==a+r.randint(1,2)),r.choice(marks))
            x+=w
        f(row&(Y==a+3),line)
    f(FLOOR&(Y>=NEAR),cols[1]); f(rm(0,BACK-1,XB_,BACK),K); S.mul(rm(0,BACK,XB_,BACK+3)&FLOOR,(.66,.64,.72))
def tiles():
    d=NEAR-Y; u=X+3*d; f(FLOOR,'#e8d5b2')
    for j in range(4):
        row=FLOOR&(Y>=BACK+5*j)&(Y<BACK+5*j+5); i=np.floor(u/32.).astype(int); q=row&((i+j)%2==0); f(q,'#bf6d50'); f(row&(Y==BACK+5*j),'#f7ead0'); f(q&(Y==BACK+5*j),'#d98a68'); f(row&(Y==BACK+5*j+4),'#8a5a48'); f(row&(u%32<2),'#a87862')
    f(FLOOR&(Y>=NEAR),'#a87862'); f(rm(0,BACK-1,XB_,BACK),K); S.mul(rm(0,BACK,XB_,BACK+3)&FLOOR,(.66,.64,.72))
def oval(cx,cy,rx,rd):
    """A round rug lying on this floor: slanted, because depth runs to the left."""
    d=cy-(Y+.5); return np.sqrt(((X+.5-cx+3*d)/rx)**2+(d/rd)**2)
def patch(x0,x1,d0,d1): d=NEAR-Y; u=X+3*d; return FLOOR&(d>d0)&(d<=d1)&(u>=x0)&(u<x1)
def wall_shelf(x0,x1,y,h,dep,**k):
    q=int(round(1.5*dep)); [f(pm([(x+q-6,y+h-1),(x+q-1,y+h-1),(x+q-6,y+h+8)]),'#4a302a') for x in (x0+8,x1-6)]; shelf(x0,x1,y,h,dep,*WOOD,**k)
def frame(x0,x1,y):
    """White frame round a door or doorway in the back wall. The opening is x0..x1 and goes from y down to the floor."""
    m=rm(x0-8,y-8,x1+8,BACK); f(ring(m)&(Y<BACK),K); f(m,'#f1e6cb'); R(x0-8,y-8,x0-6,BACK,'#fffdf0'); R(x0-8,y-8,x1+8,y-7,'#fffdf0'); R(x1+5,y-8,x1+8,BACK,'#bfae93'); f(ring(rm(x0,y,x1,BACK))&(Y<BACK),K)
def hall(x0=524,x1=590,y=158):
    """An open doorway to the hall, with the stairs up to the bedroom going up to the right."""
    frame(x0,x1,y); M=rm(x0,y,x1,BACK); f(M,'#e2cfa4'); f(M&((X//8)%2==0),'#d9c497'); R(x0,y,x1,y+9,'#b7a27a'); R(x0,y,x0+5,BACK,'#b7a27a'); R(x0,BACK-6,x1,BACK,'#8a5c42')
    a,w,h=x0+15,13,14                                # first step, and the size of every step
    for i in range(4,-1,-1):
        x=a+i*w; t=BACK-4-(i+1)*h; q=rm(x,t,x1,BACK-2)&M; f(ring(q)&M,K); f(q,'#fbf3df'); f(rm(x,t+4,x+2,BACK-2)&M,'#d5c6a4'); m=rm(x-3,t,x1,t+4)&M; f(ring(m)&M,K); f(m,'#b9794f'); f(m&(Y==t),'#ecb98a')
    f(pm([(a+8,BACK-3),(x1,BACK-3),(x1,BACK-3-(x1-a-8)*h/float(w))])&M,'#cdbb95')            # panelled side under the steps
    f((ln(a+8,BACK-4,x1,BACK-4-(x1-a-8)*h/float(w)))&M,'#8f7f66')
    for i in range(4): x=a+i*w+6; t=BACK-4-(i+1)*h; R(x-1,t-36,x+3,t,K); R(x,t-36,x+2,t,'#fffdf0')          # railing
    r=lambda X_:BACK-46-(X_-a-6)*h/float(w); m=pm([(a-6,r(a-6)-3),(x1,r(x1)-3),(x1,r(x1)+2),(a-6,r(a-6)+2)])&M; f(ring(m)&M,K); f(m,WD['m']); f(m&np.roll(~m,1,0),WD['h'])
    m=rm(a-10,r(a-6)-5,a-4,BACK-3); f(ring(m),K); f(m,WD['m']); R(a-10,int(r(a-6)-5),a-8,BACK-3,WD['h']); e=em(a-7,r(a-6)-8,4.4); f(grow(e),K); f(e,WD['l'])
def room_door(x0=497,x1=561,y=158):
    """A shut door in the back wall, the same size as the front door."""
    frame(x0,x1,y); R(x0,y,x1,BACK,'#efe2c4'); R(x0,y,x0+2,BACK,'#fffdf0'); R(x1-3,y,x1,BACK,'#b9a983')
    for a in (x0+8,x0+36):
        for p,q in ((y+10,y+68),(y+84,y+142)): m=rm(a,p,a+20,q); f(m,'#dccda9'); R(a,p,a+20,p+1,'#a8977a'); R(a,p,a+1,q,'#a8977a'); R(a,q-1,a+20,q,'#fffdf0')
    e=em(x1-6,y+80,3.2); f(grow(e),K); f(e,'#ffd27a')
def breast(x0=184,x1=266):
    """The chimney from the stove downstairs passes behind this wall, papered over like the rest."""
    im[rm(x0,37,x1,BACK)]*=np.array((1.045,1.045,1.04),np.float32); S.mul(rm(x1,37,x1+5,BACK),(.80,.79,.86)); S.mul(rm(x0-1,30,x0,BACK),(.72,.70,.80)); S.mul(rm(x1-1,30,x1,BACK),(.66,.64,.76))
def tap(x=112,y=232):
    """The kitchen tap, at the back of the counter."""
    for a,b,c,d in ((x,y-17,x+4,y),(x-13,y-19,x+4,y-15),(x-13,y-15,x-9,y-10),(x+6,y-6,x+10,y),(x-4,y-3,x+12,y)): f(grow(rm(a,b,c,d))&(Y<y),K)
    for a,b,c,d in ((x,y-17,x+4,y),(x-13,y-19,x+4,y-15),(x-13,y-15,x-9,y-10),(x+6,y-6,x+10,y),(x-4,y-3,x+12,y)): R(a,b,c,d,'#a9b9bd'); R(a,b,c,b+1,'#f4f8f4')
# ------------------------------------------------------------------ living room
def hearth():
    S.bricks(184,30,266,BACK,S.LIT,17,rm(184,296,266,BACK)); R(267,296,272,BACK,'#7d5049'); [R(267,y,272,y+1,'#4b2a27') for y in range(299,BACK,5)]; f(rm(183,296,184,BACK)|rm(266,296,267,BACK)|rm(272,296,273,BACK),K)
    import facade as FC; F,T,E,v,d=FC.blockL(202,296,304,321,8,'#a9b5b4','#cdd5cd','#87969a','#eef0e4'); [f(F&(X==x),'#7d9094') for x in (226,252,275)]; f(F&(Y>=319),'#7d9094'); [f(T&(np.abs(X-x+3*(d-1))<=1),'#a9b5b4') for x in (232,264)]
    im[STOVE]=STOVE_[STOVE]
def living_scenery():
    N.front_door(); im[296:]=S0[296:]; N.coats(); q=(rm(103,254,171,264)|rm(105,262,115,306)|rm(158,262,168,306)); im[q]=S0[q]; N.stove(); q=rm(186,109,208,128); k_=im.copy(); S.bricks(184,30,266,296,S.LIT,17); b_=im[q].copy(); im[:]=k_; im[q]=b_; m=rm(196,216,256,299); k=(np.abs(im-S0).sum(-1)>2)&m; STOVE[:]=k&(Y>=296); STOVE_[:]=im; im[rm(172,296,290,360)]=S0[rm(172,296,290,360)]
    N.hanging_plant(); N.window(); N.drapes(); N.floor_lamp()
STOVE=np.zeros((S.H,S.W),bool); STOVE_=np.zeros_like(im); S0=np.zeros_like(im)
def living():
    d=N.drop; N.drop=lambda *a,**k:None; N.OPT.update(hats=False,pot=False,ladder=False); N.SKIP.update({(13,126,105,134),(108,150,166,155),(103,254,170,262),(N.WX0-14,60,N.WX1+14,68),(500,146,642,160)}); cu=N.curtain; N.curtain=lambda a,b,s,m=False:cu(a,b,s,False)
    def sh(): N.shell(); S0[:]=im
    def after():
        hearth()
        m=patch(38,112,5,14); f(ring(m),K); f(m,'#8f7a58'); f(m&((X+Y)%3==0),'#a38d68'); f(edge_(m),'#5f7a78'); [f(em(a,b,*r_),'#4a3a30') for a,b,r_ in ((48,323.2,(5.4,2)),(40,320,(1.9,1.1)),(45,319,(1.9,1.1)),(50,319,(1.9,1.1)),(55,320.4,(1.9,1.1)))]
        e=oval(300,322.4,112,8.6); m=e<=1; S.mul(np.roll(m,(1,3),(0,1))&~m&FLOOR,(.62,.60,.68))
        for a,c in ((1,'#ead9b4'),(.95,'#2b4a5e'),(.80,'#f0dfba'),(.73,'#c9604f'),(.56,'#f0dfba'),(.50,'#2f7f80'),(.27,'#f0dfba'),(.20,'#c9604f')): f(e<=a,c)
        t=np.floor((X+3*(322-Y))/9.)%2==0; f((e<=.92)&(e>.83)&t,'#6fa3b8'); f((e<=.48)&(e>.30)&t,'#54bdb0')
        for a,b in ((404,438),(446,480)): S.mix(patch(a,b,4,17),'#ffd88a',.34)
        origin(54,0); N.bits(); origin(0,0)
    build(sh,living_scenery,((0,106,255),(106,184,250),(273,None,255)),lambda:boards(('#a5734f','#99694a','#ad7c57','#905f44'),'#6a4534','#c4926a',('#855740','#b88862')),keep=((112,181),(350,380),),after=after); hall()
    N.drop=d; N.OPT.update(hats=True,pot=True,ladder=True); N.SKIP.clear(); w=ROOM&~FLOOR; Q.P[2:]=P[2:]; Q.push(w,'#5d7c82',P[2],P[3],.86); Q.push(FLOOR,'#83624c',.80,.95,.9,0)
    def add(fn,sx=5,sy=3,a=.48,only=w): place(fn,sx,sy,a,only)
    def bench():
        for x,y in ((99,314),(152,314)): box3(x,262,x+5,y,'#6f4836','#8a5c42','#4a302a')
        for x in (113,166): box3(x,262,x+6,319,'#9b6a4a','#c08a60','#6f4836')
        shelf(103,168,255,8,5,*WOOD,seed=5); grain(114,257,172,262,7,('#8a5c42','#c4926a'),4)
    def seat():
        m=rm(380,238,500,300); f(ring(m),K); f(m,'#2f8f8f'); R(380,238,382,300,'#6cc9bd'); R(497,238,500,300,'#1a5059'); R(380,238,500,243,'#1a5059')
        for x in (386,443): box3(x,248,x+51,290,'#2a7b7f','#6cc9bd','#184753'); n=rm(x+4,252,x+47,286); f(n,'#349292'); f(ring(n),'#1a5059'); e=em(x+25.5,262,2.6); f(grow(e),K); f(e,'#ffd27a')
        stretch(276); side(380,239,316,6,'#23686d',1); shelf(376,504,229,9,5,'#f6cf7c','#ffe9ae','#e0a23a','#a5702a',skew=0); [R(x,230,x+1,238,'#c98a2f') for x in range(392,500,16)]
    add(bench); add(lambda:shelf(176,275,129,8,5,*WOOD,seed=9),2,6); add(lambda:wall_shelf(296,338,171,5,4,seed=4),3,5); add(lambda:(Hn.chair(),stretch(288))); add(lambda:(origin(8,0),seat(),origin(0,0))); 
    T='#5d7c82'; PR.soft(lambda:PR.books(321,169,((4,12,'teal'),(4,15,'cream'),(5,11,'red')),(13,'gold')),T); PR.soft(lambda:PR.radio(386,226),T); PR.soft(lambda:PR.pile(474,226,((22,0,'blue'),(18,2,'cream'),(15,3,'red'))),T)
    add(lambda:(origin(-326,0),Hn.pouffe(),origin(0,0),stretch(303,8)),4,2,.35,None)
def edge_(m): return m&~shrink(m)
# ------------------------------------------------------------------ kitchen
def kitchen():
    k=KT; src=inspect.getsource(k.extras).split('    # table and chair')[0].replace('def extras():','def _ex():').replace('; f(ln(620,29,620,60),K); [f(grow(em(616+(i%2)*8,64+i*7,4.4)),K) or f(em(616+(i%2)*8,64+i*7,4.4),\'#f3e8d6\') for i in range(5)]',''); ns=dict(k.__dict__); exec(src,ns)
    def after(): S.mul(rm(352,BACK+6,424,BACK+9),(.62,.60,.68)); box3(359,293,413,313,'#d5cdb8','#fffdf0','#a89c84'); R(378,300,394,302,'#8d9aa0')
    build(k.shell,lambda:(k.window(),ns['_ex']()),((0,351,262),(351,421,290),(421,None,262)),tiles,keep=((350,422),),after=after); w=ROOM&~FLOOR; Q.push(w,'#8f8f76',P[2],P[3],.86); Q.push(FLOOR,'#a07a62',.78,.92,.9,0)
    def add(fn,sx=5,sy=3,a=.48,only=w): place(fn,sx,sy,a,only)
    def at(dx,fn): origin(dx,0); fn(); origin(0,0)
    def stool():
        for x,y in ((212,315),(232,315)): box3(x,276,x+4,y,'#6f4836','#8a5c42','#4a302a')
        for x in (224,244): box3(x,276,x+5,320,WD['m'],WD['l'],WD['d'])
        shelf(212,248,272,6,4,'#ec7f69','#ffc0a8','#c65a50','#8a3337',skew=1)
    def rack():
        for x,y,b in ((411,112,408),(440,112,436)): f(ln(x,29,b,y),'#5a4038')
        for a,b in ((426,421),(452,459)): f(ln(a,29,b,114),K)
        shelf(410,458,116,5,4,*WOOD,skew=2,seed=8)
        for x,h,c in ((424,16,'#8d9aa0'),(440,22,'#c98a55'),(456,14,'#59656c')): R(x,121,x+1,127,K); e=em(x,127+h*.5,7); f(grow(e),K); f(e,c); f(em(x-2,125+h*.5,2.6),'#fff3d3')
    add(lambda:at(9,lambda:(k.counter(),stretch(276),side(14,241,318,6,'#23666a',1)))); add(stool,a=.35,only=None); add(lambda:wall_shelf(210,250,186,5,4,seed=4)); add(lambda:at(8,lambda:(k.fridge(),stretch(262),side(286,150,320,5,'#cf8573')))); add(rack,3,5); add(lambda:at(-61,lambda:(k.dresser(),stretch(270),side(552,111,318,6,'#75492f',1))),only=None)
    T='#8f8f76'; PR.soft(tap,T); PR.soft(lambda:PR.crock(26,232),T); PR.soft(lambda:PR.loaf(72,232),T); PR.soft(lambda:PR.jars(207,185),T)
# ------------------------------------------------------------------ bedroom
def bed_shell():
    r=random.Random(5); R(0,0,640,360,'#b7b5cf'); f(rm(0,28,640,214)&((X//20)%2==0),'#b0aeca')
    for j,y in enumerate(range(42,212,24)):
        for x in range(10+(20 if j%2 else 0),640,40): R(x,y-2,x+1,y+3,'#d8d6e8'); R(x-2,y,x+3,y+1,'#d8d6e8'); R(x+16,y+8,x+18,y+10,'#a29fc0')
    R(0,0,640,20,'#5b4034'); [R(0,y,640,y+1,'#48312a') for y in (6,13)]
    for x in range(-14,640,58): box3(x,4,x+18,21,'#8a604a','#b98a66','#553a30'); grain(x+3,7,x+14,18,3,('#6f4836','#a87a5a'),x)
    m=rm(0,21,640,29); f(ring(m),K); f(m,'#efe2c4'); R(0,21,640,22,'#fffdf0'); R(0,25,640,26,'#cdbd9e'); R(0,28,640,29,'#b09f84'); S.mul(rm(0,30,640,37),(.70,.70,.80))
    R(0,226,640,296,'#5d5a80'); R(0,225,640,226,K); R(0,226,640,231,'#8482aa'); R(0,226,640,227,'#c2c0de'); R(0,231,640,234,'#47446a')
    for x in range(6,640,32): R(x,238,x+24,282,'#54517a'); R(x,238,x+24,239,'#3e3b60'); R(x,281,x+24,282,'#8482aa'); R(x+23,238,x+24,282,'#8482aa')
    R(0,285,640,286,K); R(0,286,640,296,'#47446a'); R(0,286,640,287,'#8482aa')
def bed_scenery():
    for x,y,w,h,c in ((210,58,30,38,'#93cbd9'),(432,64,34,28,'#8dba5c'),(306,58,28,34,'#f3b4bf')): box3(x,y,x+w,y+h,WD['m'],WD['h'],WD['d']); R(x+3,y+3,x+w-3,y+h-3,'#f6ead0'); f(em(x+w/2,y+h/2,w*.26,h*.24),c)
    for i in range(12):
        x=300+i*24; y=36+int(7*math.sin((i%6)/6*math.pi)); m=pm([(x,y),(x+18,y),(x+9,y+16)]); f(ring(m),K); f(m,('#d9695a','#f0bc4e','#54bdb0','#f3efe4')[i%4])
    R(300,34,588,35,'#4a3a50')
def bed():
    """Quilt with the headboard on the left: you see the outside of the headboard and the inside of the footboard."""
    C=(('#d9695a','#f8a58c','#9c3f3c'),('#fbf0d6','#fffdf0','#cbbfae')); [box3(x,300,x+8,320,WD['m'],WD['l'],WD['d']) for x in (322,470)]; x0,x1,y=318,480,270; dep=y-Y; T=(dep>0)&(dep<=6)&(X>=x0-3*dep)&(X<x1-3*dep); F=rm(x0,y,x1,312); f(ring(T|F),K)
    for i,x in enumerate(range(x0,x1,9)): c=C[i%2]; q=F&(X>=x)&(X<x+9); f(q,c[0]); f(q&(X<x+1),c[1]); f(q&(X>=x+8),c[2]); f(T&(X+3*dep>=x)&(X+3*dep<x+9),c[1])
    R(x0,y,x1,y+1,'#fff3da'); R(x0,310,x1,312,'#9c3f3c'); m=pm([(333,267),(332,257),(337,253),(362,253),(368,257),(369,267)]); f(ring(m),K); f(m,'#f3efe4'); f(m&(Y<256),'#fffdf3'); f(m&(X>363),'#c6ccdc'); f(m&(Y>264),'#d8d6dc')
    u=480-1-X; v=Y+np.floor(u/3.); E=(u>=0)&(u<18)&(v>=252)&(v<y); f(ring(E)&(X<480)&(v<y+1),K); f(E,'#8a5c42'); f(E&(v<254),WD['l'])
    side(308,216,319,6,'#7d5139'); m=rm(308,216,318,320); f(ring(m),K); f(m,WD['m']); R(308,216,310,320,WD['h']); R(316,216,318,320,WD['d']); e=em(313,213,5); f(grow(e),K); f(e,WD['l']); m=rm(480,252,488,320); f(ring(m),K); f(m,WD['m']); R(480,252,482,320,WD['h'])
def bookcase():
    r=random.Random(12); box3(218,126,286,303,WD['m'],WD['h'],WD['d']); 
    for a,b in ((134,172),(180,216),(224,258),(266,298)):
        R(224,a,280,b,'#5a4038'); x=226; R(218,b,286,b+4,WD['l']); R(218,b+4,286,b+5,WD['x'])
        while x<274:
            w=r.choice((5,6,7,8)); h=r.randint(int((b-a)*.6),b-a-5); c,l,d=r.choice((('#c9604f','#f0907a','#8a3337'),('#3f8f97','#7cc4b8','#235f69'),('#e8b23f','#ffe08a','#a8762a'),('#4f82a8','#8fbdd4','#2f587a'),('#efe2c4','#fffdf0','#b9a983'),('#6f8f5a','#a3c07a','#475f42')))
            if r.random()<.12: x+=5; continue
            R(x-1,b-h-1,x+w+1,b,K); R(x,b-h,x+w,b,c); R(x,b-h,x+1,b,l); R(x+w-1,b-h,x+w,b,d); R(x+1,b-h+5,x+w-1,b-h+6,l); x+=w+1
    im[rm(218,126,286,303)]*=np.array((.93,.93,.95),np.float32); stretch(255,8); stretch(309,8); box3(218,307,286,319,WD['m'],WD['h'],WD['d']); side(218,128,319,6,'#75492f',1); shelf(214,290,121,6,5,*WOOD,skew=0,seed=3)
def wardrobe():
    box3(64,113,146,303,'#5f8696','#a9cfd8','#35505e'); [box3(x,124,x+34,268,'#54798a','#8fb9c6','#304956') for x in (69,107)]; [box3(x+5,132,x+29,262,'#5f8696','#8fb9c6','#304956') for x in (69,107)]; box3(69,274,141,296,'#54798a','#8fb9c6','#304956')
    for x,y in ((99,196),(111,196),(105,285)): e=em(x,y,2.6); f(grow(e),K); f(e,'#ffd27a')
    stretch(240); side(64,115,319,6,'#456878',1); shelf(60,150,107,7,6,'#a9cfd8','#d8edf0','#6f95a4','#35505e',skew=0,seed=3)
def chest():
    box3(590,272,629,303,'#a86a48','#d79a6c','#6f4430'); R(590,284,629,286,'#6f4430'); [R(x,272,x+3,303,'#e8b95c') for x in (596,620)]; m=rm(605,281,613,289); f(ring(m),K); f(m,'#ffd27a'); stretch(295); side(590,273,319,5,'#7f4d34'); shelf(586,631,265,7,5,'#d79a6c','#f3c193','#b87850','#6f4430',skew=0)
def bedroom():
    def after():
        e=oval(262,322.4,84,7.6); m=e<=1; f(grow(m)&FLOOR,'#6d4a34')
        for a,c in ((1,'#d9a05a'),(.86,'#f0d7a6'),(.70,'#6f8fb0'),(.44,'#f0d7a6')): f(e<=a,c)
    build(bed_shell,bed_scenery,((0,None,255),),lambda:boards(('#b98a5e','#ae7f55','#c1946a','#a5764d'),'#7a5338','#d8ab7c',('#96683f','#cda076'),9),after=after); breast(); room_door(); w=ROOM&~FLOOR; Q.push(w,'#77789a',P[2],P[3],.86); Q.push(FLOOR,'#93694a',.80,.95,.9,0)
    def add(fn,sx=5,sy=3,a=.48,only=w): place(fn,sx,sy,a,only)
    at=lambda dx,fn:(lambda:(origin(dx,0),fn(),origin(0,0)))
    add(at(9,wardrobe),only=None); add(at(8,bookcase)); add(at(9,bed),5,2,.4,None); add(lambda:wall_shelf(424,476,175,5,4,seed=6),4,5); add(chest,only=None)
    T='#77789a'; PR.soft(lambda:PR.books(425,173,((5,13,'green'),(4,16,'blue'),(5,12,'gold'))),T); PR.soft(lambda:PR.photo(464,173,11,13,'#f3b4bf','#8a604a'),T); add(lambda:PR.brackets(357,376,149),3,2,.34)
for n in sys.argv[1:] or ('living','kitchen','bedroom'): origin(0,0); im[:]=0; dict(living=living,kitchen=kitchen,bedroom=bedroom)[n](); save('r_'+n)
