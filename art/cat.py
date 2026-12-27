"""Generic street cat. Original sprites, built on a pixel grid. Light comes from the upper left."""
import numpy as np, cv2, math
from matplotlib.path import Path
hx=lambda s:np.array([int(s[i:i+2],16) for i in (1,3,5)],np.uint8)
BASE=dict(k='#141c28',W='#fffdf3',w='#f1e9df',v='#c6ccdc',y='#929cb8',p='#f3a69b',q='#c8706f',b='#f9ab97',n='#e0696e',e='#18202c',g='#ffffff',m='#4d3440',r='#2f9c95',R='#1c6d70',t='#8fe0cf',Y='#ffd75e',Z='#c98a2c',
 **{'1':'#f6cf9b','2':'#e0a86b','3':'#bd7f4b','4':'#8d5637','5':'#5c3829','6':'#fbe6bf'})
COAT=dict(ginger=dict(h='#ffe2a6',l='#fdc274',o='#f09c4b',s='#cd7237',x='#8f4a30',d='#d87a36',E='#fdc274'),
 gray=dict(h='#e4ecf0',l='#bccad4',o='#93a5b5',s='#6a7d90',x='#435264',d='#647789',E='#bccad4'),
 tuxedo=dict(h='#8496aa',l='#56687c',o='#3a4858',s='#28323f',x='#19212c',d='#303d4c',E='#d6e07a'),
 cream=dict(h='#fffbe9',l='#fbeccb',o='#ecd2a4',s='#c9a57c',x='#87674f',d='#d8b483',E='#fbeccb'))
def grid(w,h): return np.full((h,w),'.',dtype='<U1')
def smooth(P,n=10,closed=True):
    P=np.array(P,float); N=len(P); o=[]
    for i in range(N if closed else N-1):
        a,b,c,d=(P[(i+j)%N] if closed else P[min(max(i+j,0),N-1)] for j in (-1,0,1,2))
        for t in np.linspace(0,1,n,endpoint=False): o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not closed: o.append(P[-1])
    return np.array(o)
def fill(g,P,sm=True):
    h,w=g.shape; Q=smooth(P) if sm else np.array(P,float); Y,X=np.mgrid[0:h,0:w]
    return Path(Q).contains_points(np.c_[X.ravel()+.5,Y.ravel()+.5]).reshape(h,w)
def stroke(g,P,r0,r1=None,sm=True):   # tapered limb or tail along a path
    h,w=g.shape; Q=smooth(P,14,False) if sm else np.array(P,float); r1=r0 if r1 is None else r1; Y,X=np.mgrid[0:h,0:w]; m=np.zeros((h,w),bool)
    for i,(x,y) in enumerate(Q): r=r0+(r1-r0)*i/max(1,len(Q)-1); m|=(X+.5-x)**2+(Y+.5-y)**2<=r*r
    return m
def tone(m,R=5.,L=(-.55,-.83)):       # rounded-form light value, -1 to 1
    u=4; p=8; M=cv2.copyMakeBorder(cv2.resize(m.astype(np.uint8),None,fx=u,fy=u,interpolation=cv2.INTER_NEAREST),p*u,p*u,p*u,p*u,cv2.BORDER_CONSTANT)
    d=cv2.distanceTransform(M,cv2.DIST_L2,5)/u; h=R*np.sqrt(np.clip(1-(1-np.clip(d/R,0,1))**2,0,1)); h=cv2.GaussianBlur(h,(0,0),1.1*u)
    gx=cv2.Sobel(h,cv2.CV_64F,1,0,ksize=3)/8*u; gy=cv2.Sobel(h,cv2.CV_64F,0,1,ksize=3)/8*u; n=np.sqrt(gx**2+gy**2+.55); t=-(gx*L[0]+gy*L[1])/n
    t=cv2.resize(t[p*u:-p*u,p*u:-p*u],(m.shape[1],m.shape[0]),interpolation=cv2.INTER_AREA); return t
def paint(g,m,keys='hlos',cuts=(.62,.18,-.38),R=5.,bias=0,line='x'):
    """Shade one body part in clean bands. A soft inner line separates it from what lies behind."""
    if line:
        e=cv2.dilate(m.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_CROSS,(3,3)))>0; e&=~m&(g!='.'); g[e]=line
    t=tone(m,R)+bias; o=np.full(m.shape,keys[-1],dtype='<U1')
    for k,c in list(zip(keys[:-1],cuts))[::-1]: o[t>c]=k
    g[m]=o[m]
def outline(g,ch='k'):
    for _ in range(2):      # drop single-pixel bumps on the silhouette
        m=np.pad((g!='.').astype(int),1); n=m[:-2,1:-1]+m[2:,1:-1]+m[1:-1,:-2]+m[1:-1,2:]; g[(g!='.')&(g!='k')&(n<=1)]='.'
    m=((g!='.')&(g!=ch)).astype(np.uint8); e=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_CROSS,(3,3)))>0; g[e&(g=='.')]=ch
def dots(g,s,ch,only=None):
    for x,y in s:
        if 0<=y<g.shape[0] and 0<=x<g.shape[1] and (only is None or g[y,x] in only): g[y,x]=ch
def stamp(g,rows,x,y,flip=False):
    for j,r in enumerate(rows):
        r=r[::-1] if flip else r
        for i,c in enumerate(r):
            if c!=' ' and c!='.' and 0<=y+j<g.shape[0] and 0<=x+i<g.shape[1]: g[y+j,x+i]=c
def rgba(g,coat='ginger'):
    C={**BASE,**COAT[coat]}; o=np.zeros(g.shape+(4,),np.uint8)
    for c in np.unique(g):
        if c!='.': m=g==c; o[m,:3]=hx(C[c]); o[m,3]=255
    return o
# head: shell first, then the white blaze and the face, which can slide sideways to look left or right
SHELL="""
....kk...........kk.....
...kllk.........kook....
...klplk.......kopsk....
..klpplk.......koppsk...
..klpqllkkkkkkkoopqsk...
..klqlhlllllooooooqsk...
.klhhhhllllloooooossk...
.klhhhhlllllooooooossk..
.klhhhllllllooooooossk..
.klhhlllllllooooooosssk.
kllhlllllllloooooooossk.
klllllllllloooooooosssk.
kllllllllllooooooooossk.
klllllllllooooooooosssk.
.kllllllllooooooooossk..
.klllllllooooooooossk...
..kllllloooooooosssk....
...kklllooooooosskk.....
.....kkkkkkkkkkkk.......
""".strip('\n').split('\n')
IRIS=[False]
LOOK=[0]
BLAZE={8:(0,0),9:(0,1),10:(-1,1),11:(-1,2),12:(-2,2),13:(-4,4),14:(-6,6),15:(-8,8),16:(-9,9),17:(-9,9)}
def head(g,x,y,dx=0,blink=0,mood='calm',stripes=True):
    iris=IRIS[0]
    t=grid(24,19); stamp(t,SHELL,0,0); c=11+dx
    if stripes:
        dots(t,[(c,5),(c+1,5),(c,6),(c+1,6),(c+1,7),(c,7)],'d'); dots(t,[(c-4,5),(c-4,6),(c-3,7),(c+5,5),(c+5,6),(c+4,7)],'d'); dots(t,[(2,11),(3,11),(2,13),(20,12),(19,12),(20,14)],'d','lhos')
    for r,(a,b) in BLAZE.items():
        for i in range(c+a,c+b+2):
            if 0<=i<24 and t[r,i] not in 'k.': t[r,i]='W'
    for r in (15,16,17):
        for i in range(24):
            if t[r,i]=='W': t[r,i]={15:'W',16:'Ww'[i>c+5],17:'wv'[i>c+4]}[r]
    for r in (13,14,15):
        w=[i for i in range(24) if t[r,i]=='W']
        if w: t[r,w[-1]]='w' if r<15 else 'v'
    L,R=c-6,c+6
    if blink: dots(t,[(L-1,11),(L,12),(L+1,12),(L+2,11),(R-1,11),(R,12),(R+1,12),(R+2,11)],'e')
    else:
        u=LOOK[0]
        for X in (L,R): dots(t,[(X+u,10-u),(X+1+u,10-u),(X+u,11-u),(X+1+u,11-u),(X+u,12-u),(X+1+u,12-u)],'e'); dots(t,[(X+u,10-u)],'g')
        if iris:
            for X in (L,R): dots(t,[(X-1,10),(X-1,11),(X-1,12),(X,12),(X,11),(X+2,10),(X+2,11)],'E'); dots(t,[(X,10)],'g'); dots(t,[(X+1,10),(X+1,11),(X+1,12)],'e')
        if mood=='focus': dots(t,[(L-1,9),(L,9),(L+1,10),(R+2,9),(R+1,9)],'s')
    dots(t,[(L-2,13),(L-1,13),(L-2,14),(L-1,14),(R+2,13),(R+3,13),(R+2,14),(R+3,14)],'b','hlosWwvd')
    dots(t,[(c,12),(c+1,12)],'n')
    if mood=='open': dots(t,[(c,13),(c+1,13),(c-1,14),(c+2,14)],'m'); dots(t,[(c,14),(c+1,14)],'q'); dots(t,[(c,15),(c+1,15)],'m')
    else: dots(t,[(c,13),(c+1,13),(c-1,14),(c-2,13),(c+2,14),(c+3,13)],'m')
    stamp(g,[''.join(r) for r in t],x,y)
def sit(tail=0,blink=0):
    g=grid(42,40); Y=np.mgrid[0:40,0:42][0]
    T=[[(13,34),(7.6,35),(4.4,31.4),(5,27),(3.4,23)],[(13,34),(7.6,35),(4.2,31.6),(4,27.4),(6,23.6)]][tail%2]
    m=stroke(g,T,2.2,1.9); paint(g,m,'hlos',(.45,-.05,-.5),R=2.2); paint(g,m&(Y<26.4),'WWwv',(.5,.0,-.45),R=2.2,line=None)
    body=fill(g,[(16,18),(27,17.4),(30,23),(29.6,31),(28,37),(12,37),(8.6,33.8),(10.6,25.6)]); paint(g,body,'hlos',(.6,.1,-.36),R=7)
    bib=fill(g,[(19.6,17),(29.4,17),(30.6,23),(29.4,30),(25,31),(20.6,26)]); paint(g,bib&body,'WWwv',(.6,.0,-.42),R=5,line=None)
    for x0,far in ((25.4,1),(20.6,0)):       # front legs, far one first
        leg=fill(g,[(x0+.4,25),(x0+4.4,25),(x0+4.6,37),(x0,37)],False); up=g[24].copy(); paint(g,leg,'wwvv' if far else 'WWwv',(.4,-.1,-.5),R=2.6,line='v'); g[24]=up; g[25:27][leg[25:27]]='w' if far else 'W'
    ha=fill(g,[(8.8,32),(11.6,27),(16.6,27),(19.8,31.6),(19.8,36.6),(10.6,36.6)]); ha[37:]=False; paint(g,ha,'hlos',(.5,.05,-.42),R=5)
    pw=fill(g,[(14,34),(19.6,33.6),(21,35.4),(20.6,37.4),(13.4,37.4)]); pw[37:]=False; paint(g,pw,'WWwv',(.5,.1,-.4),R=2.4,line='s'); g[37:]='.'
    dots(g,[(22,36),(24,36),(27,36),(16,36),(18,36)],'y','Wwv'); dots(g,[(11,24),(12,24),(12,25),(10,28),(11,28),(12,29),(13,33),(12,32)],'d','hlos')
    top=g[17:20]; top[np.isin(top,['W'])]='v'; top[np.isin(top,['w'])]='v'; top[np.isin(top,['h','l','o'])]='s'
    g[20][np.isin(g[20],['W'])]='w'
    g[37:]='.'; head(g,11,0,0,blink); outline(g); return g
def limb(g,P,far=0,r0=2.5,r1=2.1,paw=3.4,coat=True):
    """Leg with a white sock. Far legs sit in shade."""
    m=stroke(g,P,r0,r1); Q=smooth(P,14,False); ex,ey=Q[-1]; Y,X=np.mgrid[0:g.shape[0],0:g.shape[1]]
    paint(g,m,'osss' if far else 'hlos',(.55,.05,-.42),R=2.6,line='x')
    pw=m&((X+.5-ex)**2+(Y+.5-ey)**2<=paw**2); paint(g,pw,'wvvy' if far else 'WWwv',(.5,.05,-.45),R=2.4,line=None)
def side(rump,mid,chest,hd,near,far,tail,dx=2,blink=0,mood='calm',W=64,H=44,rr=(5.6,6.2),tipk=.72,headfirst=False):
    """Side view, facing right. near/far = (hind leg, front leg) paths."""
    g=grid(W,H); Y,X=np.mgrid[0:H,0:W]
    for P in far: limb(g,P,1)
    m=stroke(g,tail,2.1,1.8); paint(g,m,'hlos',(.45,-.05,-.5),R=2.2); Q=smooth(tail,14,False); k=int(len(Q)*tipk); tp=np.zeros_like(m)
    for x,y in Q[k:]: tp|=(X+.5-x)**2+(Y+.5-y)**2<=2.3**2
    paint(g,m&tp,'WWwv',(.5,.0,-.45),R=2.2,line=None)
    b=stroke(g,[rump,mid,chest],*rr); paint(g,b,'hlos',(.6,.12,-.36),R=6)
    lo=stroke(g,[(rump[0]+3,rump[1]+6.6),(mid[0],mid[1]+7),(chest[0]+2,chest[1]+5)],3.2,5.2); paint(g,b&lo,'WWwv',(.6,-.05,-.4),R=6,line=None)
    C=smooth([rump,mid,chest],14,False)          # tabby bars across the back
    for f in (.20,.40,.60):
        i=int(len(C)*f); x,y=C[i]; t=C[i+1]-C[i-1]; t=t/np.hypot(*t); up=np.array((t[1],-t[0]))
        for r in np.arange(1.4,5.2,.45): v=np.array((x,y))+up*r+t*(r-3)*.45; dots(g,[(int(v[0]),int(v[1]))],'d','hlo')
    for P in near: limb(g,P,0)
    head(g,int(hd[0]),int(hd[1]),dx,blink,mood); outline(g); return g
def run(i):
    o=11; p=lambda *a:[(x+o,y) for x,y in a]; q=lambda x,y:(x+o,y)
    F=[ # rump, mid, chest, head, near(hind,front), far(hind,front), tail
     (q(12,26),q(18.5,22.4),q(26,23),(23+o,3),[p((13,28),(20,31),(19,37)),p((27,27),(32,30),(36,32))],[p((13,28),(17,32),(23.4,37)),p((26,27),(30,29),(32,34.4))],p((9,24),(3,22),(-2,24),(-5,21))),
     (q(12,25),q(19.5,23.2),q(28,23),(25+o,4),[p((12,28),(8,32),(6,37)),p((29,27),(35,30),(41,32))],[p((12,28),(6,31),(1.6,36)),p((28,27),(33,31),(36,35))],p((9,23),(3,20),(-2,21),(-6,18))),
     (q(12,24),q(20,23.6),q(29,24),(26+o,5),[p((12,27),(6,30),(1,32)),p((30,28),(36,32),(41,35))],[p((12,27),(7,31),(4,35)),p((29,28),(34,32),(36,37))],p((9,22),(3,19),(-2,20),(-6,18))),
     (q(13,23),q(20,23.5),q(28,26),(25+o,7),[p((12,26),(7,29),(3,29)),p((29,30),(33,33),(35,37.4))],[p((12,26),(8,30),(6,33)),p((28,30),(30,33),(30,37.4))],p((10,21),(5,16),(0,16),(-4,19))),
     (q(14,24),q(20,21.4),q(27,26),(24+o,7),[p((14,27),(12,31),(15,34.6)),p((28,30),(27,34),(25,37.4))],[p((14,27),(16,31),(20,34)),p((27,30),(24,33),(20,37))],p((11,22),(6,17),(1,17),(-3,20))),
     (q(14,25.5),q(20,21),q(26.4,24),(23+o,5),[p((14,28),(17,31),(21.5,33.6)),p((27,28),(28,31),(25,34.6))],[p((14,28),(19,30),(25,32)),p((27,28),(31,31),(30,35))],p((10,24),(5,20),(0,21),(-4,18)))]
    r,m,c,h,n,f,t=F[i%6]; return side(r,m,c,h,n,f,t)
def jump():
    return side((19,31),(24.4,26),(31.4,22),(28,1),[[(19,34),(14,37),(10,41)],[(34,25),(42,23.6),(50.6,21)]],[[(19,34),(17,38),(15,42.4)],[(33,26),(41,27),(48,26.4)]],[(16,30),(10,29),(6,33),(7,38)],H=46)
def fall():
    return side((18,22),(23.6,22),(30,25),(28,5),[[(18,25),(14,28),(12,32)],[(31,29),(36,33),(39,37)]],[[(18,25),(17,30),(17,34)],[(30,29),(33,34),(33.6,38.6)]],[(15,20),(11,14),(7,10),(9,5)],mood='open')
def climb(k=0):
    a,b=[(31,41),(37,44.6),(44,42)],[(34,25),(41,21.6),(45.6,16)]; p,q=[(30,41),(37,48),(44,49)],[(34,26),(41,26),(46,24)]
    if k: a,b,p,q=[(31,41),(37,47.4),(44,48)],[(34,26),(41,26),(46,23.4)],[(30,40),(37,43.6),(44,41)],[(34,24),(41,20),(45.4,14.6)]
    return side((29,39),(29.4,31),(31,24),(20,1+k),[a,b],[p,q],[(26,43),(21,48),(16,47),(12,51-3*k)],W=54,H=56,rr=(6,6))
def perch(k=0,look=0):
    """All four paws on one tiny spot, back arched, tail out for balance."""
    LOOK[0]=look; T=[[(17,24),(11,20),(8,13),(11,7)],[(17,24),(10,21),(6,15),(6,8)],[(17,24),(11,22),(5,18),(3,11)]][k%3]
    g=side((20,25.4),(26.4,21),(33,25),(27+(k==2),3+(k==1)),[[(20,28),(20.6,33),(25,38.4)],[(33,29),(31.4,34),(28.6,38.4)]],[[(20,28),(23,33),(26.6,38)],[(33,29),(29.6,33),(30.4,38)]],T,H=46,rr=(5.8,6.2)); LOOK[0]=0; return g
def bat():
    """Three paws down, one out: the thing on the shelf had it coming."""
    LOOK[0]=0; return side((20,27),(26,24),(32.6,23.6),(26,2),[[(19,30),(23,34),(20,38.4)],[(34,26),(41,26.4),(48,24.6)]],[[(20,30),(26,34),(25,38.4)],[(32,29),(32.6,34),(32.4,38.4)]],[(17,25),(11,21),(8,14),(11,8)],H=46,rr=(5.8,6.2),mood='focus')
def crouch(look=1):
    """Loaded and looking up at the next spot."""
    LOOK[0]=look; g=side((22,29),(28,26.4),(35,28.6),(31,8),[[(21,31),(26,35),(22,38.4)],[(36,32),(38,35.6),(39,38.4)]],[[(21,31),(28,34),(26,38.4)],[(35,32),(35,35.6),(35.4,38.4)]],[(18,28),(12,30),(7,28),(4,31)],H=46,rr=(5.8,6.2)); LOOK[0]=0; return g
def loaf(blink=1):
    g=grid(46,29); Y,X=np.mgrid[0:29,0:46]
    b=fill(g,[(4.4,27.6),(3,21),(7,13.4),(16,10),(27,11),(36,15),(39.6,20.6),(39.4,26),(36,28.6),(22,28.6)]); b[28:]=False; paint(g,b,'hlos',(.6,.12,-.34),R=9)
    bib=fill(g,[(20,18),(38,18),(41,23),(39,28.6),(24,28.8),(19,25)]); paint(g,bib&b,'WWwv',(.55,.0,-.4),R=5,line=None)
    for x,y in ((10,13),(15,11.4),(6,18)): dots(g,[(x,int(y)),(x,int(y)+1),(x+1,int(y)+2),(x+1,int(y)+3),(x+2,int(y)+4)],'d','hlos')
    dots(g,[(31,24),(32,25),(32,26),(32,27)],'v','Wwv'); dots(g,[(38,26),(38,27)],'y','Wwv')
    t=stroke(g,[(6,24.6),(12,26),(19,25.6),(26,25)],2.3,2.0); t[28:]=False; paint(g,t,'hlos',(.45,-.05,-.5),R=2.2,line='x'); paint(g,t&(X>21),'WWwv',(.5,0,-.45),R=2.2,line=None)
    head(g,17,3,1,blink); outline(g); return g
def poly(g,P,c): m=fill(g,P,False); g[m]=c; return m
def ring(g,m,c):
    e=cv2.dilate(m.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_CROSS,(3,3)))>0; g[e&~m]=c
def box(cat=True,blink=0,sink=0):
    """The goal: an open cardboard box with a paw print."""
    g=grid(56,50)
    m=poly(g,[(12,24),(45,24),(41,19),(16,19)],'5')                         # dark inside
    m=poly(g,[(15,19.2),(42,19.2),(44,13.4),(18,13.4)],'3'); poly(g,[(18,13.4),(44,13.4),(43.8,14.6),(17.6,14.6)],'2'); ring(g,m,'k')   # back flap
    if cat: head(g,17,4+sink,1,blink); g[22][16:42][np.isin(g[22][16:42],['W','w'])]='v'
    f=poly(g,[(11,24),(40,24),(40,48),(11,48)],'2'); r=poly(g,[(40,24),(46,21),(46,45),(40,48)],'3'); ring(g,f|r,'k')
    poly(g,[(11,24),(40,24),(40,26),(11,26)],'1'); poly(g,[(11,24),(13,24),(13,48),(11,48)],'1'); poly(g,[(11,46),(40,46),(40,48),(11,48)],'3'); poly(g,[(38,26),(40,26),(40,48),(38,48)],'3'); poly(g,[(40,45),(46,42),(46,45),(40,48)],'4')
    g[24:48,40]='4'
    poly(g,[(23,24),(28,24),(28,33),(23,33)],'6'); poly(g,[(27,24),(28,24),(28,33),(27,33)],'1'); dots(g,[(23,32),(25,32),(27,32)],'2')   # tape
    for x,y in ((17,36),(21.4,33.4),(26.6,33.4),(31,36)): g[fill(g,[(x,y),(x+2.4,y),(x+3.4,y+1.6),(x+2.4,y+4),(x,y+4),(x-1,y+1.6)],False)]='4'
    g[fill(g,[(20,43),(22.6,39.4),(25,38.4),(27.4,39.4),(30,43),(28.6,45.6),(25,44.8),(21.4,45.6)])]='4'
    l=poly(g,[(11.5,24),(2,20),(6,12.6),(15.4,19.4)],'2'); poly(g,[(2,20),(6,12.6),(7.6,13.8),(3.6,20.7)],'1'); poly(g,[(11.5,24),(2,20),(2.6,18.9),(12,22.8)],'3'); ring(g,l,'k')
    q=poly(g,[(41.6,24),(46,20.6),(54,13),(55,20),(47,25)],'3'); poly(g,[(52.6,14.4),(54,13),(55,20),(53.6,20.8)],'2'); ring(g,q,'k')
    if cat and sink<1:
        for x in (17,32):
            p=fill(g,[(x,21.6),(x+3,20.4),(x+6,21.6),(x+6.4,25),(x+3,26.6),(x-.4,25)]); paint(g,p,'WWwv',(.5,0,-.4),R=2.6,line='k'); dots(g,[(x+2,25),(x+4,25)],'y')
    outline(g); return g
def show(gs,name,S=14,bg='#9fb4b8',coat='ginger'):
    ims=[]
    for g in gs:
        a=rgba(g,coat); b=np.full(a.shape[:2]+(3,),hx(bg),np.uint8); m=a[...,3]>0; b[m]=a[m][:,:3]; ims.append(b)
    h=max(i.shape[0] for i in ims); ims=[np.vstack([np.full((h-i.shape[0],i.shape[1],3),hx(bg),np.uint8),i]) for i in ims]
    cv2.imwrite(name,cv2.resize(np.hstack(ims)[...,::-1],None,fx=S,fy=S,interpolation=cv2.INTER_NEAREST))
if __name__=='__main__':
    show([sit(0),sit(1,1),loaf(),box()],'t_a.png',9); show([run(i) for i in range(3)],'t_r1.png',9); show([run(i) for i in range(3,6)],'t_r2.png',9); show([jump(),fall(),climb()],'t_j.png',9)
    a=[cv2.imread(f) for f in ('t_a.png','t_r1.png','t_r2.png','t_j.png')]; w=max(i.shape[1] for i in a); cv2.imwrite('t_all.png',np.vstack([cv2.copyMakeBorder(i,0,0,0,w-i.shape[1],cv2.BORDER_CONSTANT,value=(184,180,159)) for i in a]))
    # private check only: the cat pasted on the user's reference at its own pixel size
    ref=cv2.imread('/mnt/user-data/uploads/292ed6c8-image.jpg')[...,::-1].copy()
    def put(g,x,y):
        a=rgba(g); h,w=a.shape[:2]; m=a[...,3]>0; ref[y-h:y,x:x+w][m]=a[m][:,:3]
    put(run(1),255,486); put(sit(),70,478); put(jump(),300,400)
    cv2.imwrite('t_ref.png',cv2.resize(ref[330:530,30:430][...,::-1],None,fx=4,fy=4,interpolation=cv2.INTER_NEAREST))
