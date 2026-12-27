import numpy as np,cv2,json
from PIL import Image
import cat as C
from base import *
CW,CH,AX,AY=72,64,34,48; G=[]
def put(n,g,ox,oy): a=C.rgba(g); c=np.zeros((CH,CW,4),np.uint8); h,w=a.shape[:2]; x,y=AX-ox,AY-oy; h=min(h,CH-y); w=min(w,CW-x); c[y:y+h,x:x+w]=a[:h,:w]; G.append((n,c))
for i in range(6): put(f'run{i}',C.run(i),31,40)
put('jump',C.jump(),26,43); put('fall',C.fall(),24,40); [put(f'climb{i}',C.climb(i),30,46) for i in (0,1)]
for n,g in (('sit0',C.sit(0)),('sit1',C.sit(1)),('blink',C.sit(0,1))): put(n,g,21,38)
[put(f'perch{i}',C.perch(i),27,40) for i in range(3)]; put('look',C.crouch(1),30,40); put('bat',C.bat(),27,40)
XT=[]
KEY=(255,0,255)
def box(cat=False,blink=0,sink=0):
    """The goal: an open cardboard box, seen like everything else (depth runs up and to the left, 3 across for 1 up).
    Drawn where it stands in the level: front 444 to 474, bottom at 137, on top of the big chimney."""
    x0,x1,y0,y1,r=444,474,111,137,6; c,l,s_,d,x=('#e0a86b','#f6cf9b','#bd7f4b','#8d5637','#4a2c22'); d_=y0-Y; T=(d_>=0)&(d_<=r)&(X>=x0-3*d_)&(X<x1-3*d_); u=x0-1-X; v=Y+np.floor(u/3.); L=(u>=0)&(u<3*r)&(v>=y0)&(v<y1); F=rm(x0,y0,x1,y1)
    def flap(P,col,hi,lo,edge):
        m=pm(P); f(ring(m),K); f(m,col); f(m&np.roll(~m,1,0),hi); f(m&np.roll(~m,-1,0),lo); f(m&np.roll(~m,1,1)&~np.roll(~m,1,0),edge); return m
    flap([(x0-18,y0-r+1),(x1-18,y0-r+1),(x1-22,y0-r-10),(x0-22,y0-r-10)],'#cf965c','#f0c48c',s_,'#e6b67e')            # back flap: we see its inside
    f(ring(T),K); f(T,'#7a4a30'); f(T&(X>=x1-18),'#5c3829'); f(T&(d_>=r-1),x); f(T&(X<x1-18)&(d_<3),'#69402b')                                 # inside: back wall and right wall
    flap([(x1,y0+1),(x1-18,y0-r+1),(x1-5,y0-r-4),(x1+13,y0-3)],'#d79d62','#f0c48c',s_,'#e6b67e')                        # right flap, open and tilted up; the cat is in front of it
    if cat:
        g=C.grid(56,50); C.head(g,17,4+sink,1,blink); C.outline(g); a=C.rgba(g); ox,oy=424,87; hide=L|F|(ring(L|F)&(Y>=y0-r)); 
        for j in range(50):
            for i in range(56):
                if a[j,i,3] and not hide[oy+j,ox+i]: im[oy+j,ox+i]=a[j,i,:3]
    f(ring(L|F)&(Y>=y0-r+1)&((v>=y0)|(X>=x0)),K); f(L,s_); f(L&(u<1),'#d79d62'); f(L&(v>=y1-3),'#99623a'); f(L&(u>=3*r-2),'#aa7040'); f(L&(v<y0+2),'#cf965c')
    f(F,c); R(x0,y0,x0+2,y1,l); R(x1-2,y0,x1,y1,s_); R(x0,y1-3,x1,y1,s_); f(rm(x0+2,y1-4,x1-2,y1-3),'#d0975b')
    m=rm(456,y0,462,132)&~(rm(456,131,457,132)|rm(459,131,460,132)|rm(461,131,462,132)); f(m,'#f6dcae'); R(461,y0,462,131,'#e6bd84')                # parcel tape
    q=pm([(x0-9,y0+4),(x0-27,y0-2),(x0-27,y0+3),(x0-7,y0+9)])&L; f(q,'#99623a'); flap([(x0,y0+1),(x0-18,y0-r+1),(x0-28,y0-r+5),(x0-10,y0+5)],'#e6b278','#fbdcae',s_,'#f6cf9b')      # left flap folded out over the side
    m=flap([(x0,y0),(x1,y0),(x1+6,y0+8),(x0+6,y0+8)],'#edbd82','#fff0cf',s_,l); f(m&(np.abs(X-456-(Y-y0)*.75)<1),'#d79d62'); f(rm(x0+6,y0+9,x1,y0+12)&F&~ring(m),'#b9824e')   # front flap folded down toward us
    if cat and sink<1:
        g=C.grid(56,50)
        for q in (18,33): p=C.fill(g,[(q,21.6),(q+3,20.4),(q+6,21.6),(q+6.4,25),(q+3,26.6),(q-.4,25)]); C.paint(g,p,'WWwv',(.5,0,-.4),R=2.6,line='k'); C.dots(g,[(q+2,25),(q+4,25)],'y')
        C.outline(g); a=C.rgba(g); m=a[...,3]>0; q=im[89:139,430:486]; q[m]=a[m][:,:3]
def boxcell(n,*k):
    im[:]=KEY; box(*k); a=im[78:142,408:492]; m=~((a==KEY).all(-1)); q=np.zeros((64,84,4),np.uint8); q[m,:3]=np.clip(a[m],0,255); q[m,3]=255; XT.append((n,q))
boxcell('box'); boxcell('box0',True,0,0); boxcell('box1',True,1,0); boxcell('box2',True,0,8)
def draw(n,fn,x0=80,y0=60,x1=140,y1=120):
    im[:]=KEY; fn(); a=im[y0:y1,x0:x1]; m=~((a==KEY).all(-1)); ys,xs=np.where(m); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]; m=m[ys.min():ys.max()+1,xs.min():xs.max()+1]; b=np.zeros(a.shape[:2]+(4,),np.uint8); b[m,:3]=np.clip(a[m],0,255); b[m,3]=255; XT.append((n,b))
def plank(): q=pm([(103,108),(133,104),(134,109),(104,113)]); e=pm([(103,108),(133,104),(127,102),(97,106)]); f(ring(q|e),K); f(e,'#e2b180'); f(q,'#a8734f'); f(ln(103,108,133,104)&q,'#f6d3a0'); f(rm(107,106,109,108)|rm(130,103,132,105),'#e8eeea')
def part(m,c,l,d,lx=2,dx=3):
    f(ring(m),K); f(m,c); f(m&~np.roll(m,lx,1),l); f(m&~np.roll(m,-dx,1),d)
def mug():
    h=em(119,101,5,5)&~em(119,101,2.4,2.4); f(ring(h),K); f(h,'#7fb0cb'); m=rm(102,93,117,109)&~(rm(102,108,103,109)|rm(116,108,117,109)); part(m,'#4f82a8','#8fbdd4','#35607f'); R(103,99,116,102,'#fbf0d6'); f(em(109.5,93,7,1.8),'#fffdf0'); f(em(109.5,93.4,5.4,1.1),'#7a4f35')
def vase():
    f(ln(109,86,104,76),'#3a7350'); f(ln(110,86,115,78),'#3a7350'); f(ln(109,87,110,72),'#5e9350')
    for x,y,c in ((104,75,'#f6a8b6'),(116,77,'#ffd75e'),(110,71,'#f6a8b6')): e=em(x,y,3.4); f(grow(e),K); f(e,c); f(em(x,y,1.2),'#e08d3c' if c!='#ffd75e' else '#fffbe6')
    m=pm([(105,86),(115,86),(114,90),(119,97),(118,104),(114,109),(106,109),(102,104),(101,97),(106,90)]); part(m,'#54bdb0','#a9e6d8','#2f7f80'); f(m&(Y>95)&(Y<99),'#fbf0d6'); f(m&(Y==97)&((X//2)%2==0),'#d9695a'); R(105,86,115,88,'#e2f6f0')
def globe():
    e=em(110,97,9); f(grow(e),K); f(e,'#a9d6de'); f(e&(Y>101),'#fffdf0'); m=rm(107,96,114,102); f(m,'#d9695a'); f(pm([(105,96),(110.5,91),(116,96)]),'#8a3337'); R(109,98,111,102,'#ffe3a0'); [R(x,y,x+1,y+1,'#fffdf0') for x,y in ((104,95),(106,91),(113,90),(116,94),(103,99),(117,98))]; f(em(106,93,1.8),'#e9fbfb'); m=pm([(103,104),(117,104),(119,110),(101,110)]); part(m,'#9b6a4a','#e0ae7c','#6f4836'); R(103,104,117,105,'#e8b95c')
def clock():
    for x in (103,117): e=em(x,92,4); f(grow(e),K); f(e,'#e8b95c'); f(em(x-1,91,1.4),'#fff1c0')
    R(109,87,111,92,K); f(ln(104,109,102,111),K); f(ln(116,109,118,111),K); e=em(110,101,9); f(grow(e),K); f(e,'#d9695a'); f(em(108.6,99.6,7.4),'#f0907a'); f(em(110,101,6.4),'#fffdf0'); R(110,96,111,102,K); R(110,101,114,102,K); [R(a,b,a+1,b+1,'#8d6b45') for a,b in ((110,95),(110,106),(104,101),(115,101))]
def teapot():
    h=em(98,100,6,6)&~em(98,100,3.4,3.4); f(ring(h),K); f(h,'#f0bc4e'); s=pm([(118,103),(124,93),(129,92),(127,96),(121,107)]); f(ring(s),K); f(s,'#e0a23a'); e=em(110,101,11,8.6)&(Y<110); f(ring(e),K); f(e,'#f0bc4e'); f(em(107,97.6,7,4.4)&e,'#ffdc86'); f(e&(X>116),'#c98a35'); R(104,109,116,110,'#c98a35'); f(em(110,93,6,2),'#ffdc86'); q=em(110,89.6,2.3); f(grow(q),K); f(q,'#d9695a'); [f(em(x,102,1.8),'#fbf0d6') for x in (104,110,116)]
def scales():
    e=em(110,86,13,3.2); m=e|rm(97,84,123,86); f(ring(m),K); f(m,'#e8b95c'); f(em(110,85,11,2),'#ffe08a'); f(em(110,85.6,9,1.3),'#c98f35'); R(108,89,112,93,K); R(109,88,111,94,'#c98f35')
    m=pm([(102,93),(118,93),(121,110),(99,110)]); part(m,'#3f8f97','#7cc4b8','#235f69'); d=em(110,101,6.2); f(grow(d),'#1c4a50'); f(d,'#fffdf0'); [f(rm(a,b,a+1,b+1),'#8d6b45') for a,b in ((110,96),(105,101),(114,101),(107,97),(113,97))]; f(ln(110,101,113,98),'#d9695a'); R(109,100,111,102,K); R(100,108,120,110,'#235f69')
def pot():
    f(ln(110,96,110,82),'#3a7350'); f(ln(110,96,103,87),'#3a7350'); f(ln(110,96,117,86),'#3a7350'); foliage([(110,93,6),(105,94,4),(115,94,4)],.16,11)
    for x,y,c in ((110,80,'#e8564f'),(102,86,'#ffd75e'),(118,85,'#e8564f')): e=em(x,y,3.8); f(grow(e),K); f(e,c); f(em(x-1,y-1,1.4),'#ffc0a0' if c!='#ffd75e' else '#fffbe6')
    m=pm([(102,99),(118,99),(116,112),(104,112)]); part(m,'#c4694c','#e89672','#8a4640'); m=rm(100,96,120,101); part(m,'#d98062','#f3b08e','#8a4640')
import props as PR
draw('plank',plank)
def muted(fn): fn(); m=~((im==KEY).all(-1)); g=(im[m]@np.array((.299,.587,.114),np.float32))[:,None]; q=(im[m]-g)*.88+g; im[m]=np.clip((q-118)*.84+118,0,255)*.95+S.hx('#77789a')*.05
draw('bk',lambda:muted(lambda:PR.books(102,110,((4,12,'red'),(4,14,'cream')),(12,'teal')))); draw('pic',lambda:muted(lambda:PR.photo(104,110,10,12)))
for n,fn in dict(mug=mug,vase=vase,globe=globe,clock=clock,teapot=teapot,pot=pot,scales=scales).items(): draw(n,fn)
# ---- the bird from the birdhouse. Every frame is a 36 x 34 cell and faces right; its feet are at 18, 28.
BL=('#4a93c4','#8cc6e6','#2f6694'); OR=('#f09c4b','#ffc887'); 
def bird(pose):
    c,g=118,108; fly=pose.startswith('fly'); up=dict(sit=0,look=0,tweet=0,duck=1.4,alarm=-1).get(pose,-4)
    if fly:
        t=pm([(c-5,g-9),(c-14,g-8),(c-14,g-5),(c-5,g-5)]); b=em(c-.5,g-7.5,7,4.2); hd=em(c+6,g-10,4,3.8)
    else: t=pm([(c-3,g-7+up),(c-12,g-3+up*.5),(c-11,g+0),(c-2,g-3)]); b=em(c,g-6.2+up*.4,6,5.2-up*.3); hd=em(c+(2.6 if pose!='look' else 1),g-12.4+up,4.7,4.4)
    hx_,hy=(c+6,g-10) if fly else (c+(2.6 if pose!='look' else 1),g-12.4+up); sd=-1 if pose=='look' else 1
    far=near_=None
    if pose=='fly0': far=pm([(c+1,g-10),(c+7,g-22),(c-3,g-17),(c-5,g-10)]); near_=pm([(c+3,g-9),(c-1,g-25),(c-9,g-22),(c-8,g-15),(c-5,g-8)])
    if pose=='fly1': far=pm([(c+2,g-10),(c+4,g-17),(c-6,g-14),(c-4,g-9)]); near_=pm([(c+3,g-9),(c-7,g-16),(c-16,g-15),(c-11,g-10),(c-4,g-6)])
    if pose=='fly2': near_=pm([(c+3,g-9),(c-2,g+3),(c-10,g+4),(c-9,g-2),(c-5,g-8)])
    if pose=='alarm': far=pm([(c+3,g-9),(c+13,g-18),(c+11,g-9),(c+5,g-5)]); near_=pm([(c-3,g-9),(c-14,g-18),(c-13,g-9),(c-5,g-4)])
    bk=pm([(hx_+sd*3.6,hy-1.4),(hx_+sd*8,hy+(.4 if pose not in('tweet','alarm') else -1.4)),(hx_+sd*3.6,hy+1.8)]); lo=pm([(hx_+sd*3.4,hy+.6),(hx_+sd*7,hy+3),(hx_+sd*3,hy+2.6)]) if pose in ('tweet','alarm') else None
    m=t|b|hd|bk
    for q in (far,near_,lo): m=m|q if q is not None else m
    f(ring(m),K); 
    if far is not None: f(far,BL[2]); 
    f(t,BL[2]); f(b|hd,BL[0]); br=(em(c+2.6,g-5+up*.4,4.4,4.6)&b) if not fly else (em(c+3,g-6,5,3.2)&b); f(br,OR[0]); f(br&(Y<g-7+(-1 if fly else 0)),OR[1]); f(b&(Y>=g-3+(-2 if fly else 0)),'#fdf3dc'); f(em(hx_+sd*1.6,hy+2.4,2.6,1.5)&hd,OR[0]); f(hd&(Y<hy-1.8),BL[1])
    if not fly and near_ is None: w=pm([(c-5,g-10+up*.4),(c+1,g-9+up*.4),(c-1,g-4),(c-8,g-2)])&(b|t); f(w,BL[2]); f(w&(Y<g-8),BL[0]); f(ln(c-5,g-6,c-1,g-5)&w,BL[1])
    if near_ is not None: f(ring(near_)&(b|hd|t),BL[2]); f(near_,BL[0]); f(near_&np.roll(~near_,1,0),BL[1]); e_=near_&(np.roll(~near_,-2,0)|np.roll(~near_,2,1)); f(e_,BL[2])
    f(bk,'#ffd27a'); f(lo,'#d98a3c') if lo is not None else None
    ex,ey=int(round(hx_+sd*1.2-.5)),int(round(hy-1)); R(ex-(sd<0),ey-(pose=='alarm'),ex+2-(sd<0),ey+2,K); R(ex+(sd>0),ey-(pose=='alarm'),ex+(sd>0)+1,ey+1-(pose=='alarm'),'#ffffff')
    if pose=='alarm': f(ring(rm(ex,ey-1,ex+2,ey+2))&hd,'#ffffff')
    if not fly: [R(q,g-1,q+1,g+1,'#c9703c') for q in (c-1,c+2)]
def cell(n,fn):
    im[:]=KEY; fn(); a=im[80:114,100:136]; m=~((a==KEY).all(-1)); q=np.zeros((34,36,4),np.uint8); q[m,:3]=np.clip(a[m],0,255); q[m,3]=255; XT.append((n,q))
for n in ('sit','look','tweet','duck','alarm','fly0','fly1','fly2'): cell('bird_'+n,lambda:bird(n))
fx=np.load(__file__.replace('sheet.py','indoor3_fx.npz')); op=lambda a:np.dstack([a,np.full(a.shape[:2],255,np.uint8)])
for i in range(6): XT.append((f'fire{i}',op(fx['fl'][i])))
for i in range(12): XT.append((f'tank{i}',op(fx['tk'][i*2])))
ps=np.load('posts.npz'); [XT.append((k,ps[k])) for k in ps.files if not k.endswith('_at')]
W_=CW*10; big=np.zeros((900,W_,4),np.uint8); x=y=r=0; pos={}
for n,a in G+XT:
    h,w=a.shape[:2]
    if x+w>W_: x=0; y+=r; r=0
    big[y:y+h,x:x+w]=a; pos[n]=[x,y,w,h]; x+=w; r=max(r,h)
big=big[:y+r]; Image.fromarray(big).save('page/sheet.png'); open('page/sprites.js','w').write('/* Where each picture sits on sheet.png: [left, top, width, height]. Cat cells stand on the point 34, 48. */\nconst SPR = '+json.dumps(pos)+';\n')
v=np.full(big.shape[:2]+(3,),(150,175,178),np.uint8); m=big[...,3]>0; v[m]=big[m][:,:3]; a=pos['plank'][1]; b=pos['bat']; z=np.zeros((64*4,72*4*2+500,3),np.uint8)+120; q=cv2.resize(v[b[1]:b[1]+64,b[0]:b[0]+72],None,fx=4,fy=4,interpolation=cv2.INTER_NEAREST); z[:,:288]=q; X0=300
for n in ('mug','vase','globe','clock','teapot','pot'): p=pos[n]; q=cv2.resize(v[p[1]:p[1]+p[3],p[0]:p[0]+p[2]],None,fx=4,fy=4,interpolation=cv2.INTER_NEAREST); z[250-q.shape[0]:250,X0:X0+q.shape[1]]=q; X0+=q.shape[1]+12
cv2.imwrite('out/items.png',z[...,::-1])
