"""The light, sky and weather of the painted levels: python3 art/mood.py level1 level2 level3 level4 page   (no names: all of them; about 4 minutes)
Every level has a mood of its own: 1 early morning, 2 bright noon, 3 a windy afternoon, 4 a stormy night, page (level 8) sunset.
The other scripts paint every level by plain daylight. This one runs them in a folder of its own, gives the finished painting a new sky and relights it,
and only then writes the pictures into the level's folder. So shapes and places never change here, and nobody has to run home1.py and the others by hand.
To find out where the sky shows, also through glass, it paints the level once with a black sky and once with a white one.
What moves (rain, lightning, leaves) is in weather.js in the folders of levels 3 and 4."""
import sys,os,re,json,math,random,shutil,subprocess,tempfile,types
import numpy as np, cv2
from concurrent.futures import ThreadPoolExecutor
# folder: script, picture, canvas, left, how many wisps of cloud its sky ends with (the sky is done after the last one), which paintings are needed
LEVELS={'level1':('home1','home.png','1696x480',36,5,('base','black','white','inblack','inwhite')),'level2':('home2','yard.png','2588x560',36,8,('base','black','white')),
        'level3':('house3','house.png','2456x710',170,4,('base','black','white')),'level4':('house4','house.png','1580x830',340,4,('base','black','white')),'page':('town','town.png','2208x1024',96,6,('base','black','white','glass'))}
HERE=os.path.dirname(os.path.abspath(__file__)); GAME=os.path.dirname(HERE)
def paint(how,script,wisps):
    """Runs one of the painting scripts. how: base as it is, black or white sky, inblack or inwhite view out of the back windows, or flat green window glass"""
    sys.path.insert(0,'art'); import scene as S
    src=open(f'art/{script}.py').read()
    if how in('black','white'):
        old,n=S.wisp,[0]
        def wisp(*a,**k):
            old(*a,**k); n[0]+=1
            if n[0]%wisps==0: S.im[:]=0 if how=='black' else 255
        S.wisp=wisp
    if how=='glass': S.glass=lambda x0,y0,x1,y1,seed=0,dark=0: S.f(S.rm(x0,y0,x1,y1),'#00ff00')
    if how in('inblack','inwhite'): assert 'def beam(p' in src; src=src.replace('def beam(p',"def morning(x0,y0,x1,y1,seed,low=''): R(x0,y0,x1,y1,'%s')\ndef beam(p"%('#000000' if how=='inblack' else '#ffffff'),1)
    if script=='town': os.environ['BACK']='back.npy'
    sys.argv=[f'art/{script}.py']; m=types.ModuleType('__main__'); m.__file__=f'art/{script}.py'; sys.modules['__main__']=m; exec(compile(src,m.__file__,'exec'),m.__dict__)          # some scripts look themselves up as __main__
def relight(name,T,out_png):
    global S,im,rm,pm,em,f,R,hx,grow,ring,ln,K,X,Y,foliage,noise
    sys.path.insert(0,HERE); import scene as S
    from scene import im,rm,pm,em,f,R,hx,grow,ring,ln,K,X,Y,foliage,noise
    H,W,LX=S.H,S.W,S.LX; N=8 if name=='page' else int(name[-1]); PIC=f'{name}/{LEVELS[name][1]}'; rd=lambda p:cv2.imread(p)[...,::-1].astype(np.float32)
    base=rd(f'{T}/base/{PIC}'); blk=rd(f'{T}/black/{PIC}'); A=((rd(f'{T}/white/{PIC}')-blk)/255).mean(2); A=np.clip(A/A.max(),0,1)[...,None]          # A: how much of the sky shows
    op=A[...,0]>.985; haze=np.median(blk[op],0); C=blk-A*haze          # C: the level without its sky
    if N==1: VIEW=(rd(f'{T}/inwhite/{PIC}')-rd(f'{T}/inblack/{PIC}')).mean(2)/255
    poly=lambda *p:pm(list(p))
    def bands(B,y1=H):
        for i,(y,c) in enumerate(B):
            R(-LX,y,W,y1,c)
            if i: f(rm(-LX,y-1,W,y)&((X%4)<2),c); f(rm(-LX,y,W,y+1)&((X%4)==0),B[i-1][1])
    def streak(x,y,w,cs,seed=0,th=2):
        """a long cloud torn out by the wind, or a low bank of cloud: flat slats, thick in the middle"""
        r=random.Random(seed*97+int(x)); n=5
        for j in range(n):
            q=abs(j-2)/2.; a=x+w*(.04+.30*q*r.random()+.10*q); b=x+w*(1-.34*q*r.random()-.06*q); c=cs[min(len(cs)-1,j*len(cs)//n)]; yy=y+j*th; R(a,yy,b,yy+th,c); R(a-r.randint(4,12),yy+th//2,a,yy+th,c); R(b,yy,b+r.randint(4,16),yy+max(1,th//2),c)
    def step(v,n): return np.floor(np.clip(v,0,1)*n+.5)/n
    L=np.ones((H,W,3),np.float32); ADD=np.zeros((H,W,3),np.float32)
    def lamp(x,y,r,col,k,only=None,ry=None,n=7):
        """light that falls off in rings, like the halos already in the game"""
        d=np.sqrt(((X-x)/r)**2+((Y-y)/(ry or r))**2); v=step((1-d)**1.0*(d<1),n)*k; v=v*only if only is not None else v; L[:]+=v[...,None]*np.array(col,np.float32)
    def glow(m,c,k): ADD[m]+=hx(c)*k
    def halo(x,y,c,only,rs=((34,.07),(24,.09),(14,.12))):
        for r,k in rs: glow(em(x,y,r,r*.8)&only,c,k)
    def sat(a,s): g=(a*np.array((.3,.59,.11),np.float32)).sum(2,keepdims=True); return g+(a-g)*s
    def leafhue(a,m,k,warm=(1.42,.86,.42)):
        """turn the greens inside m toward autumn"""
        g=(a[...,1]>a[...,0]*1.03)&(a[...,1]>a[...,2]*1.08)&m; a[g]=a[g]*(1-k)+(a[g].mean(1,keepdims=True)*np.array(warm,np.float32))*k; return g
    skycl=lambda pal,cir,seed,flat:(setattr(S,'CL',pal),S.cloud(cir,seed,flat))
    rr=random.Random(5)
    # =========================================================================== 1: early morning
    if N==1:
        bands(((0,'#8d8fc0'),(14,'#b59ac0'),(28,'#dba6b2'),(40,'#f3b9a0'),(56,'#fbd2a2')))
        P1=['#b98fb4','#d39fb4','#eab0ae','#f7c6ae','#fddcb8','#fff0d0']
        skycl(P1,[(150,34,22),(186,22,28),(222,36,20)],21,60); skycl(P1,[(720,30,26),(764,14,34),(812,32,26),(850,42,18)],23,66); skycl(P1,[(1290,36,20),(1326,22,28),(1366,38,20)],33,62)
        for i,(x,y,w) in enumerate(((300,20,110),(540,42,120),(1000,18,110),(1140,46,100),(1470,22,110))): streak(x,y,w,['#fff0d0','#fddcb8','#f3b9a0','#d39fb4'],i,1)
        sky=im.copy(); out=C+A*sky; ins=rm(28,88,1644,432); L[:]=np.array((1.02,.90,.90)); L[ins]=np.array((.86,.80,.90))
        view=VIEW; V=np.clip(view/view.max(),0,1)
        WIN=((60,204,146,320),(636,272,736,320),(970,204,1020,320),(1284,204,1370,320))
        # what the windows show: the sun just over the houses
        dawn=np.zeros_like(out); im[:]=0
        for j,(x0,y0,x1,y1) in enumerate(WIN):
            h=y1-y0 if j!=1 else 116; yy=y1-h
            for t,c in ((0,'#b59ac0'),(.18,'#dba6b2'),(.34,'#f3b9a0'),(.5,'#fbd2a2'),(.64,'#ffe6ae')): R(x0,int(yy+h*t),x1,y1,c)
            sx,sy=x0+(x1-x0)*(.26 if j==0 else .62),yy+h*(.46 if j!=1 else .66)
            for r,k,c in ((30,.3,'#ffe6ae'),(21,.45,'#fff0c4'),(12,1,'#fffbe6')): S.mix(em(sx,sy,r)&rm(x0,y0,x1,y1),c,k)
        dawn=im.copy(); b=base; lum=b.mean(2); blue=(b[...,2]>b[...,0]*1.0)&(lum>118)          # the sky part of the old view, seen through the glass
        vm=V>.05; sk=vm&(blue|(lum>196)); sk=sk|(vm&(cv2.blur(sk.astype(np.float32),(3,3))>.55)); 
        for (x0,y0,x1,y1) in WIN: sk&=~rm(x0,int(y0+(y1-y0)*.60) if y1-y0>60 else y0+22,x1,y1)
        out[sk]=out[sk]*.22+dawn[sk]*.78; low=vm&~sk; out[low]=out[low]*np.array((.92,.70,.72))+np.array((26,14,16)); L[vm]=1
        # long sun: through every window, down across the room and onto the floor
        for (x0,y0,x1,y1),run in zip(WIN,(-150,120,150,130)):
            run=170; m=poly((x0,y0+8),(x1,y0+8),(x1+run+60,431),(x0+run-10,431))&ins&~vm; L[m]+=np.array((.20,.15,.02))
            m2=poly((x0+8,y0+30),(x1-10,y0+30),(x1+run+26,431),(x0+run+22,431))&ins&~vm; L[m2]+=np.array((.14,.10,.0))
            q=poly((x0+run-10,405),(x1+run+24,405),(x1+run+60,431),(x0+run+18,431)); L[q&ins]+=np.array((.34,.24,.02))
            lamp((x0+x1)/2,(y0+y1)/2,120,(1,.72,.42),.20,ins&~vm)
        lamp(567,208,90,(1,.8,.45),.34,ins)
        L[ins&(Y>=322)]+=np.array((.13,.11,.06)); L[ins]+=np.array((.05,.03,.0))
        out=out*(A+(1-A)*L); low=rm(-LX,432,W,H); out[low]*=np.array((.98,.88,.93))
    # =========================================================================== 2: bright noon
    if N==2:
        bands(((0,'#2f86cf'),(60,'#3f97d8'),(130,'#56abe0'),(205,'#74c0e8'),(280,'#98d3ee'),(340,'#bfe6f3')))
        P2=['#a9d8ee','#c6e7f4','#ddf1f7','#eff9fa','#ffffff','#ffffff']
        # the sun, high over the middle of the yard
        for r,k in ((150,.10),(108,.13),(74,.18),(48,.30)): S.mix(em(1016,34,r),'#fff6c8',k)
        f(em(1016,34,30),'#fff3b0'); f(em(1016,34,26),'#fffde8')
        skycl(P2,[(720,150,16),(748,138,22),(780,150,16)],23,166); skycl(P2,[(1300,80,18),(1332,68,24),(1366,82,18)],33,98); skycl(P2,[(2200,56,18),(2230,44,24),(2264,58,16)],21,74); skycl(P2,[(120,44,14),(144,34,18),(170,46,14)],29,58)
        sky=im.copy(); out=C+A*sky; out=sat(out,1.16); ins=rm(28,130,512,480)|rm(500,130,520,480); gh=poly((1536,214),(1784,136),(2060,240),(2060,510),(1592,510),(1536,480)); yard=~(rm(-LX,110,600,H)&(X<548))
        L[:]=np.array((1.09,1.07,1.0)); L[A[...,0]>.985]=1; h=rm(-LX,170,506,488); L[h]=np.array((.80,.86,.98)); g=rm(-LX,484,W,H); L[g]=np.array((1.14,1.12,.98)); L[rm(-LX,484,548,H)]=np.array((1.10,1.09,.98)); L[rm(-LX,484,552,506)]=(.86,.90,1.)
        # light pours in at the laundry window and on to the washers
        m=poly((506,268),(506,384),(330,488),(196,488))&rm(28,170,512,488); L[m]+=np.array((.26,.21,.06)); m=poly((506,300),(506,384),(352,488),(262,488))&rm(28,170,512,488); L[m]+=np.array((.14,.11,.0))
        # sun straight down through the glass roof: upright shafts, and shade right under things
        for x,w,k in ((1610,40,.15),(1700,64,.17),(1812,36,.15),(1900,52,.17),(1980,24,.13)): m=poly((x,180),(x+w,180),(x+w-16,506),(x-16,506))&rm(1600,170,2004,506)&(Y>158+np.abs(X-1790)*.42); L[m]+=np.array((1,.95,.62))*k
        for x0,x1,y in ((590,660,503),(732,780,503),(820,868,503),(960,1140,505),(1204,1290,505),(1400,1440,503),(1452,1502,503),(2054,2112,503),(2140,2176,503),(2302,2346,505)): m=em((x0+x1)/2+4,y+1,(x1-x0)/2+6,5); L[m&(Y>=y-3)]*=.72
        m=em(2230,512,190,14)&(Y>500); L[m]*=np.array((.70,.80,.86)); out=out*(A+(1-A)*L)
    # =========================================================================== 3: a windy afternoon
    if N==3:
        bands(((0,'#5f93a6'),(60,'#7aa9b0'),(130,'#98bcb6'),(220,'#bccdb6'),(320,'#dcd8b0'),(430,'#f0dca4'),(500,'#f6e2ac')))
        cs=['#fff8e2','#f8ecd0','#e6dcc4','#c9cdbf']
        for i,(x,y,w,t) in enumerate(((-160,24,330,4),(60,64,190,2),(210,20,360,3),(520,40,420,4),(760,12,240,2),(960,32,380,4),(1290,14,330,3),(1500,46,380,4),(1840,18,360,4),(2110,60,240,3),(-170,150,170,3),(-60,196,190,2),(-170,262,150,2),(-90,330,190,3),(-165,420,150,2))): streak(x,y,w,cs,i,t)
        sky=im.copy(); out=C+A*sky; ins=rm(320,185,2250,652)&~rm(-LX,0,320,H); outd=~ins&(A[...,0]<.9)
        soil=Y>652; tree=(cv2.imread(T+'/base/level3/front.png',-1)[...,3]>0)&(X<60); leafhue(out,(Y<566)&~ins&~tree&((X<82)|(X>2240))&(Y>470),.88,(1.55,.90,.36))          # hedges turn first
        L[:]=1; L[outd]=np.array((1.10,.99,.84)); L[soil]=np.array((1.02,.95,.86)); L[ins]=np.array((.93,.90,.88))
        U=240; up=lambda h:640-h
        for y in (up(U+130),up(140)):          # low sun through the windows on the left, far across the rooms
            b=up(U)+10 if y<up(U) else 650; r=rm(338,185 if y<up(U) else 432,868,b); m=poly((330,y-28),(330,y+38),(560,b),(330+420,b))&r; L[m]+=np.array((.26,.17,.0)); m=poly((330,y-8),(330,y+30),(560,b),(660,b))&r; L[m]+=np.array((.14,.09,.0))
        out=out*(A+(1-A)*L)
        # smoke blown flat from the chimney
        im[:]=out
        for j in range(34):
            t=j/33.; x=1302+t*360; y=9+math.sin(t*7)*5+t*16; r=6+t*13; S.mix(em(x,y,r*1.7,r*.62)&(Y<68),'#f6efe2',.42*(1-t)+.06)
        out=im.copy()
        # fallen leaves lie on the grass and along the porch
        LV=('#d9772f','#c8512c','#e8a63a','#a8482c','#f0c25a')
        for _ in range(170):
            x,y=rr.choice(((rr.randint(-LX,300),rr.randint(585,650)),(rr.randint(2250,2285),rr.randint(585,650)))); im[max(0,min(H-2,y)):y+rr.randint(1,2),x+LX:x+LX+rr.randint(2,3)]=hx(rr.choice(LV))
        out=im.copy()
    # =========================================================================== 4: a stormy night
    if N==4:
        up=lambda h:770-h
        bands(((0,'#1b2440'),(60,'#212c4b'),(130,'#293756'),(220,'#324362'),(320,'#3d506f'),(420,'#4a607e'),(480,'#587089')))
        P4=['#1a2238','#222c46','#2c3855','#3a4866','#4d5d7a','#68788f']
        [streak(x,y,w,['#1a2136','#1e273f','#26314c','#3a4763'],i+40,t) for i,(x,y,w,t) in enumerate(((-420,-6,520,12),(-60,-14,480,13),(330,-10,460,12),(700,-16,500,13),(1010,-4,420,12),(-400,50,300,8),(-190,66,260,7),(960,46,330,8),(1130,84,240,7)))]; [streak(x,y,w,['#46536f','#38445f','#2b3650','#222c45'],i,t) for i,(x,y,w,t) in enumerate(((-340,120,280,5),(-190,150,180,4),(-330,214,240,4),(-200,250,160,3),(1040,120,220,4),(1150,200,120,4),(1130,280,130,3)))]
        sky=im.copy(); out=C+A*sky; ins=rm(184,up(642)+16,1184,H)&(X>=160)&(Y<up(-24)+10); house=(X>=160)&(X<1184)&(Y>=up(642)+10)&(Y<up(-24)+10)
        amb=np.array((.42,.52,.74)); L[:]=amb; L[A[...,0]>.985]=1; L[Y>up(182)+10]=np.array((.52,.54,.68)); L[house]=np.array((.60,.60,.74))
        rooms=dict(kids=rm(184,up(618)+10,730,up(428)+10),sew=rm(800,up(618)+10,1160,up(428)+10),study=rm(184,up(404)+10,605,up(214)+10),bath=rm(675,up(404)+10,1050,up(214)+10),store=rm(184,up(190)+10,590,up(0)+10),furn=rm(610,up(190)+10,1050,up(0)+10))
        im[:]=out
        def pend(x,t,y,c,l,d,w=20):
            """a lamp on a cord. It hangs well over the furniture, flat against the back of the room"""
            R(x-1,t,x+2,y-6,K); R(x,t,x+1,y-6,'#8a6a4a'); m=poly((x-5,y-6),(x+6,y-6),(x+w+1,y+8),(x-w,y+8)); f(ring(m),K); f(m,c); f(m&(X<x-4),l); f(m&(X>x+w*.5),d); e=em(x+.5,y+8,w+.5,3.6); f(grow(e),K); f(e,'#ffe9a8'); f(em(x+.5,y+9,w*.45,2),'#fffbe6')
        def globe(x,t,y,r=10): R(x-1,t,x+2,y-r,K); e=em(x+.5,y,r); f(grow(e),K); f(e,'#ffe9a8'); f(em(x-2,y-2,r*.55),'#fffbe6'); [R(x-r+2,y+q,x+r-1,y+q+1,'#eecb84') for q in (-5,0,5)]
        LAMPS=dict(kids=(425,up(618)+4,up(586)),sew=(1000,up(618)+4,up(584)),study=(330,up(404)+4,up(372)),bath=(738,0,up(372)),store=(445,up(190)+4,up(156)),furn=(930,up(190)+4,up(160)))
        globe(*LAMPS['kids']); pend(*LAMPS['sew'],'#c96f8a','#eaa0b4','#8f4660'); pend(*LAMPS['study'],'#3f8f76','#7cc4a4','#2a6352')
        for n in('store','furn'): x,t,y=LAMPS[n]; R(x-1,t,x+2,y-6,K); R(x-3,y-9,x+4,y-4,'#59656c'); e=em(x+.5,y,5.4); f(grow(e),K); f(e,'#ffe08a'); f(em(x-.5,y-1,2.6),'#fffbe6')
        x,_,y=LAMPS['bath']; f(grow(rm(x-16,y-3,x+17,y+3)),K); R(x-16,y-3,x+17,y+3,'#fff3c4'); R(x-16,y-3,x+17,y-2,'#ffffff')
        out=im.copy(); warm=(1.0,.74,.36)
        for n,(k,r) in dict(kids=(.72,330),sew=(.76,250),study=(.74,300),bath=(.70,250),store=(.56,290),furn=(.42,240)).items(): x,_,y=LAMPS[n]; lamp(x,y+16,r,warm if n!='bath' else (.92,.86,.66),k,rooms[n],r*.86); halo(x,y+2,'#ffcf7a',rooms[n])
        lamp(708,up(40),190,(1.1,.55,.18),.62,rooms['furn'],120)          # the furnace glows
        k=130-X; v=Y+np.floor(k/3.); ws=lambda a,b,lo,hi:(k>=a)&(k<b)&(v>=up(hi))&(v<up(lo))
        litw=np.zeros((H,W),bool)
        for lo,hi in ((289,355),(498,564)): litw|=ws(62,98,lo,hi)
        opened=ws(-30,21,289,356)|ws(-30,21,498,565); L[litw]=np.array((1.02,.92,.74)); L[opened]=np.array((1.12,.92,.62)); dk=np.zeros((H,W),bool)
        for a,b in ((122,158),(182,218)):
            for lo,hi in ((289,355),(498,564)): dk|=ws(a,b,lo,hi)
        L[dk]=np.array((.44,.50,.66)); outd=~house&(Y<up(182)+12)&(A[...,0]<.9)
        side=ws(-30,230,182,642)
        for a,h in ((80,322),(80,531),(-4,322),(-4,531)): lamp(130-a,up(h)-a/3.,86,(1,.72,.34),.36,side&~litw&~opened,70)
        # warm light from the study window falls across the yard, where the cat has to go
        lamp(60,up(200),260,(1,.74,.40),.46,outd&~side,120); lamp(-60,up(270),190,(.6,.72,1.),.20,outd&~side,150)
        out=out*(A+(1-A)*L)
        # the wet roof catches the light
        im[:]=out; rf=rm(160-3*87,up(642)-77,1184,up(642)+8)&(A[...,0]<.05)&~side; r=random.Random(3)
        for _ in range(420): x,y=r.randint(-90,1170),r.randint(up(642)-74,up(642)+6); q=rm(x,y,x+r.randint(3,12),y+1)&rf; S.mix(q,'#9fb8d6',.42)
        for _ in range(30): x,y=r.randint(-LX,120),r.randint(up(182)-40,up(182)+6); q=em(x,y,r.randint(7,16),2)&outd&~side&(cv2.imread(T+'/base/level4/front.png',-1)[...,3]==0); S.mix(q,'#8fa8cc',.30)
        out=im.copy()
    # =========================================================================== 8: sunset
    if N==8:
        bands(((0,'#4a4a86'),(70,'#66548f'),(140,'#875f96'),(210,'#ab6c93'),(275,'#cd7b88'),(335,'#e88f79'),(395,'#f6a96c'),(450,'#fcc36c'),(520,'#ffd982'),(640,'#ffe6a0')))
        sx,sy=925,352
        for r,k in ((250,.10),(190,.12),(140,.16),(100,.22),(72,.35)): S.mix(em(sx,sy,r),'#ffe08a',k)
        f(em(sx,sy,50),'#ffeaa6'); f(em(sx,sy,46),'#fffbe2')
        P8=['#6f5590','#955f94','#c56f8c','#ee8f78','#fdb872','#ffe2a0']; cs=['#ffd58e','#fdb07a','#e98a80','#b26a92']
        skycl(P8[::1],[(560,60,26),(604,40,34),(650,64,28)],21,96); skycl(P8,[(1290,120,34),(1340,92,44),(1396,118,36),(1330,136,40)],29,172); skycl(P8,[(1900,200,40),(1960,160,56),(1850,236,34),(2010,220,46)],23,300); skycl(P8,[(160,96,24),(200,76,30),(240,98,24)],33,128)
        for i,(x,y,w,t) in enumerate(((700,150,260,3),(860,210,300,4),(740,268,230,4),(930,310,250,3),(1060,60,220,3),(1490,70,280,3),(1560,190,240,4),(1500,280,300,4),(320,30,200,3),(-90,190,120,3),(1700,330,300,4),(700,360,150,3),(1040,372,130,3))): streak(x,y,w,cs,i,t)
        sky=im.copy(); out=C+A*sky; inA=rm(42,262,706,948); inB=rm(1198,384,1862,710); ins=inA|inB; shop=rm(1198,724,1862,956)
        far=~ins&~shop&(A[...,0]<.9); L[:]=1; L[far]=np.array((1.06,.80,.74))
        bgm=np.abs(base-np.load(f'{T}/base/back.npy')).max(2)<1.5; ha=rm(-38,215,731,966); hb=rm(1113,336,1886,966)
        # far houses: dusky, and people are home
        bk=far&bgm&(Y<940)&~(rm(860,560,1122,940)&(base[...,1]>base[...,0]*1.02)); L[bk]=np.array((.86,.64,.72))
        for (x0,x1) in ((730,1150),(1886,2112),(-LX,20)): L[rm(x0,940,x1,H)]=np.array((.94,.74,.74))
        L[rm(-LX,966,W,H)]=np.array((.80,.66,.76)); L[ins]=np.array((.84,.72,.72)); L[shop]=np.array((.80,.66,.72))
        im[:]=out
        g=np.abs(rd(f'{T}/glass/{PIC}')-base).sum(2)>12; n,lab,st,_=cv2.connectedComponentsWithStats((g&bk).astype(np.uint8)); cols=[]
        lit=np.zeros((H,W),bool)
        for x0,x1 in ((664,724),(788,848),(912,972),(1036,1096),(1836,1896),(1942,2002),(2048,2108),(-88,-28)):
            for y0,y1 in ((530,645),(705,815),(795,900)):
                if (x0,y0) in ((788,530),(1036,705),(912,705),(1942,530),(2048,795),(-88,530)): lit|=rm(x0-4,y0,x1+4,y1)&g&bk
        im[lit]=im[lit]*.30+hx('#ffb450')*.74; out=im.copy(); L[lit]=1
        # rooms: lamplight, and the last sun coming in low and orange
        warm=(1.,.66,.32); lamp(448,740,300,warm,.46,rm(42,616,706,948),230); lamp(330,790,190,(1.1,.55,.2),.34,rm(42,616,706,948),150); lamp(330,330,380,warm,.32,rm(42,256,706,588),250); lamp(1560,440,420,warm,.36,inB,250)
        for x,y,w,b in ((706,350,150,588),(706,812,130,948),(1860,570,140,710)): 
            r=inA if x<800 else inB; m=poly((x,y-20),(x,y+70),(x-190,b),(x-330,b))&r; L[m]+=np.array((.26,.12,.0)); m=poly((x,y+6),(x,y+62),(x-206,b),(x-290,b))&r; L[m]+=np.array((.16,.08,.0))
        lamp(236,900,230,(1.,.74,.44),.42,rm(42,616,706,948),150); L[rm(42,616,706,948)]+=np.array((.06,.06,.05))
        lamp(1520,820,420,(1,.70,.36),.34,shop,170)
        # the street lamp is on
        al=rm(730,600,1150,966); lamp(885,752,250,(1,.70,.34),.50,al&far,230); halo(888,752,'#ffc766',np.ones((H,W),bool),((58,.08),(40,.10),(24,.14)))
        # walls turned to the sun glow, roofs catch pink
        for q in (rm(1144,340,1200,966),rm(713,250,760,950)): L[q&far&~bgm]=np.array((1.18,.86,.70))
        L[rm(-30,215,760,236)&far]=np.array((1.10,.84,.84)); L[rm(1140,336,1900,362)&far]=np.array((1.10,.84,.80)); L[rm(-60,252,42,950)&(X<24)&far&~bgm]=np.array((.84,.70,.84))
        L[rm(1238,450,1322,574)]=np.array((1.22,.84,.64)); L[rm(438,684,532,806)&(base[...,2]>120)]*=np.array((1.18,.86,.72))
        halo_=em(450,112,76,61)&(Y<131)&(A[...,0]>.4); out[halo_]=out[halo_]+(hx('#fff6c8')-out[halo_])*.16
        out=out*(A+(1-A)*L)
    out=np.clip(out+ADD*(1-np.clip(out,0,255)/255),0,255).astype(np.uint8); cv2.imwrite(out_png,out[...,::-1])
    cv2.imwrite(out_png.replace('.png','_light.png'),np.dstack([np.clip((A+(1-A)*L)*100+.5,0,255)[...,::-1],(A<.5)*255.]).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,9])          # 100 is plain daylight, see-through is sky
def deliver(name,png,T):
    """Puts the relit picture in the level's folder, and cuts everything that is part of it out again: front.png, near.png and the wall posts in sheet.png."""
    pic=LEVELS[name][1]; d=f'{GAME}/{name}'; new=cv2.imread(png); cv2.imwrite(f'{d}/{pic}',new); shutil.copy(png.replace('.png','_light.png'),f'{GAME}/check/light/{name}.png')          # the level check takes the light off again to look at the shapes
    for n in('front.png','near.png'):
        p=f'{T}/base/{name}/{n}'
        if name in('level3','level4'): a=cv2.imread(p,-1)[...,3]; q=np.dstack([new,a]); q[a==0]=0; cv2.imwrite(f'{d}/{n}',q)
    posts=re.search(r'const POSTS = (\[\[.*?\]\]);',open(f'{d}/game.js').read())
    if posts:
        spr=json.loads(re.search(r'const SPR = (\{.*?\});',open(f'{d}/sprites.js').read(),re.S).group(1)); left=-LEVELS[name][3]; sh=cv2.imread(f'{d}/sheet.png',-1)
        for p,x,y in json.loads(posts.group(1).replace("'",'"')): a,b,w,h=spr[p]; q=sh[b:b+h,a:a+w]; m=q[...,3]>0; q[m,:3]=new[y:y+h,x-left:x-left+w][m]
        cv2.imwrite(f'{d}/sheet.png',sh,[cv2.IMWRITE_PNG_COMPRESSION,9])
def main(names):
    first='--first-painting' in names; names=[n for n in names if n!='--first-painting']; OBJ=('level1','level2')+(() if first else ('level3','level4'))
    for n in OBJ:          # made of separate objects. level3 or level4 --first-painting: paints that level in one piece again, without any later fix to its objects
        if n in names: subprocess.run(['node','art/assemble.js',n],cwd=GAME,check=True)
    names=[n for n in names if n not in OBJ]
    if not names: return
    me=os.path.abspath(__file__)
    with tempfile.TemporaryDirectory() as T:
        def run(cwd,canvas,left,*a): subprocess.run([sys.executable,*a],cwd=cwd,check=True,stdout=subprocess.DEVNULL,env={**os.environ,'CANVAS':canvas,'LEFT':str(left),'OMP_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1'})
        def folder(n):
            d=f'{T}/{n}'; shutil.copytree(HERE,d+'/art'); os.mkdir(d+'/out')
            for l in LEVELS: shutil.copytree(f'{GAME}/{l}',f'{d}/{l}')
            return d
        first=folder('first'); run(first,'720x400',0,'art/rooms.py')
        jobs=[]
        for how in sorted({h for n in names for h in LEVELS[n][5]}):
            d=folder(how); [shutil.copy(f'{first}/{x}',d) for x in os.listdir(first) if x.endswith('.npy')]
            jobs+=[(d,LEVELS[n][2],LEVELS[n][3],me,'--paint',how,LEVELS[n][0],str(LEVELS[n][4])) for n in names if how in LEVELS[n][5]]
        with ThreadPoolExecutor(os.cpu_count() or 2) as pool: list(pool.map(lambda j:run(*j),jobs))
        for n in names: run(T,LEVELS[n][2],LEVELS[n][3],me,'--relight',n,T,f'{T}/{n}.png'); deliver(n,f'{T}/{n}.png',T); print(n)
    if 'page' in names: subprocess.run([sys.executable,me.replace('mood.py','near.py'),'page'],cwd=GAME,check=True)
if __name__=='__main__':
    a=sys.argv[1:]
    if a[:1]==['--paint']: paint(a[1],a[2],int(a[3]))
    elif a[:1]==['--relight']: relight(*a[1:])
    else:
        assert set(a)-{'--first-painting'}<=set(LEVELS) and (a!=['--first-painting']),f'levels: {list(LEVELS)}'; main(a or list(LEVELS))
