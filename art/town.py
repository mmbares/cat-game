"""Everything outside, at the size of the rooms: a front door is 154 tall. Street level is y=960."""
import os, sys
from base import *
import indoor as N
from indoor import box3, WD
W,H,LX=S.W,S.H,S.LX; MX=lambda x:W-2*LX-x
import facade as FC, props as PR
GY=960; A0,A1,B0,B1=24,730,1180,1886      # near corners of the four outside walls
HA,HB=(136,206),(1698,1768)          # skylights: only in roofs. Never between rooms
RED=S.LIT; CREAM=dict(mort='#8d6f55',b=['#edd4a9','#e4c899','#f3deb8','#dfc190','#e8cda0'],hi=1.05)
def sky():
    B=[(0,'#4d83ab'),(110,'#5890b4'),(230,'#66a5c5'),(370,'#78b9cd'),(510,'#93cbd9'),(660,'#b3dce2'),(800,'#cbe8e8')]
    for i,(y,c) in enumerate(B):
        R(0,y,W,H,c)
        if i: f(rm(0,y-1,W,y)&((X%4)<2),c); f(rm(0,y,W,y+1)&((X%4)==0),B[i-1][1])
    S.cloud([(860,300,60),(920,250,72),(990,290,62),(800,350,50),(1050,350,52),(930,340,74)],11,420)
    S.cloud([(1290,120,34),(1340,92,44),(1396,118,36),(1330,136,40)],29,172); S.cloud([(560,60,26),(604,40,34),(650,64,28)],21,96); S.cloud([(1900,200,40),(1960,160,56),(1850,236,34),(2010,220,46)],23,300); S.cloud([(160,96,24),(200,76,30),(240,98,24)],33,128)
    for x,y,w in ((740,120,70),(1080,60,60),(1560,90,80),(1700,190,60),(320,40,60),(1500,220,50)): S.wisp(x,y,w)
def tower(x0,y0,x1,c,win=None,seed=0,cap=0): S.tower(x0,y0-640,x1,*c,win,seed,cap)
def skyline():
    A=('#93bccb','#a8cdd7','#83adbf'); B=('#769fb4','#8fb7c6','#648da4'); origin(0,640); R0=S.R
    for x0,y0,x1,w,s in ((716,404,776,(6,9,12,18),1),(800,360,850,None,2),(980,380,1040,(6,8,12,16),3),(1060,410,1110,(6,9,12,18),4),(1180,300,1240,(6,9,12,18),5),(1390,280,1450,(6,8,12,16),6),(1470,318,1530,None,7),(1700,300,1760,(6,9,12,18),8),(1810,380,1880,(6,9,12,18),9),(1930,350,1990,(6,8,12,16),10),(2040,410,2104,(6,9,12,18),17)): tower(x0,y0,x1,A,w,s)
    for x0,y0,x1,w,s in ((750,440,830,(8,10,14,20),11),(880,430,960,(8,10,14,20),12),(1130,330,1190,(8,10,14,20),13),(1250,326,1330,(8,10,14,20),14),(1560,330,1640,(8,10,14,20),15),(1860,430,1950,(8,10,14,20),16)): tower(x0,y0,x1,B,w,s,1)
    S.antenna(1500,318-640,34,'#7fa9bb'); S.antenna(825,360-640,34,'#7fa9bb'); origin(0,0)
def window(x,y,w,h,seed,sh=None,fr=None):
    if sh: S.shutter(x-w//2+4,y-3,y+h+3,w//2-8,sh); S.shutter(x+w+5,y-3,y+h+3,w//2-8,sh)
    kw=dict(lint=False,sill=False); 
    if fr: kw['fr']=fr
    m=rm(x-4,y-4,x+w+4,y+h+4); f(ring(m),K); f(m,'#f0c9a0'); R(x-4,y-4,x+w+4,y-3,'#fbe6c4'); S.sash(x,y,x+w,y+h,seed,**kw); flush(x-8,y+h+6,x+w+8,y+h+14,40,seed=seed)
def door(x,y,w=64,h=154,c=('#e0a23a','#ffd57a','#a86f28','#c98a2f')):
    m=rm(x-9,y-8,x+w+9,y+h); f(ring(m)&(Y<y+h),K); f(m,'#f1e6cb'); R(x-9,y-8,x-7,y+h,'#fffdf0'); R(x+w+6,y-8,x+w+9,y+h,'#bfae93'); D=rm(x,y,x+w,y+h); f(ring(D)&(Y<y+h),K); f(D,c[0]); R(x,y,x+2,y+h,c[1]); R(x+w-3,y,x+w,y+h,c[2])
    for a in (x+7,x+35):
        for p,q in ((y+8,y+70),(y+86,y+142)): m=rm(a,p,a+22,q); f(m,c[3]); R(a,p,a+22,p+1,c[2]); R(a,q-1,a+22,q,c[1])
        S.glass(a+1,y+9,a+21,y+42,a)
    e=em(x+w-8,y+79,3.6); f(grow(e),K); f(e,'#ffd27a')
def far_house(x0,x1,top,c,l,d,seed,sh,rows,cols,dr=None):
    M=rm(x0,top,x1,944); f(ring(M)&(Y<944),K); n=noise(40,22,seed,3); f(M,c); f(M&(n>.2),l); f(M&(n<-.22),d); flush(x0-6,top-8,x1+6,top+8,50,c='#8b9da2',seed=seed); f(rm(x0-6,top-9,x1+6,top-8),K); S.mul(rm(x0,top+8,x1,top+16),(.72,.72,.82))
    for j,y in enumerate(rows):
        for i,x in enumerate(cols): window(x,y,60,112,seed+i+j*5,sh)
        flush(x0,y+146,x1,y+154,46,c='#8b9da2',seed=seed+j)
    if dr: door(dr,790,c=('#3f7f80','#6fb5ab','#24504f','#2f6667'))
def fence(x0,x1):
    r=random.Random(12); C=[('#8a614e','#a87a60','#664539'),('#7d5748','#99705a','#5c3e35'),('#946a54','#b48667','#6e4b3d')]; R(x0,820,x1,944,'#33262a'); x=x0
    while x<x1:
        w=r.choice((19,21,23)); t=812+r.choice((0,0,2,4,-2)); c,l,d=r.choice(C); m=pm([(x,t+8),(x+5,t),(x+w-6,t),(x+w-1,t+8),(x+w-1,944),(x,944)])&rm(x0,780,x1,944); f(ring(m)&rm(x0,780,x1,944),K); f(m,c); f(m&(X<x+2),l); f(m&(X>=x+w-4),d); f(m&(Y<t+2),l)
        for _ in range(9): q=r.randint(t+14,925); a=x+r.randint(3,w-6); f(rm(a,q,a+1,q+r.randint(8,24))&m,r.choice((d,d,l)))
        if r.random()<.4: q=r.randint(t+26,915); f(em(x+w/2,q,3.4,2.8)&m,d); f(em(x+w/2,q,1.4,1.2)&m,K)
        for q in (t+24,920): R(x+w//2-1,q,x+w//2+1,q+2,'#c4cfcc')
        x+=w
    origin(50,0)          # the fish shop's poster, clear of the birdhouse
    m=pm([(1000,846),(1044,844),(1046,902),(1002,904)]); f(ring(m),'#4a3430'); f(m,'#f5e6c4'); f(em(1023,870,12,7),'#3f7f93'); f(pm([(1012,870),(1003,862),(1003,878)]),'#3f7f93'); R(1008,886,1038,888,'#8d6b45'); R(1011,892,1034,894,'#8d6b45'); R(1006,851,1040,855,'#c2504a'); origin(0,0)
def shop():
    """Fish shop front under the kitchen, true to size: the door matches the living room's."""
    origin(0,4); b0,b1=B0,B1; S.bricks(b0,720,b1,946,RED,3); F=rm(b0+26,728,b1-26,946); f(ring(F),K); f(F,'#1f5560'); R(b0+26,728,b1-26,731,'#4b8f95'); R(b0+26,728,b0+30,946,'#357780')
    m=rm(b0+40,734,b1-40,764); f(ring(m),'#123340'); f(m,'#183f4c'); R(b0+40,734,b1-40,736,'#2c6673')
    k=im.copy(); S.whole(); im[0:20,0:90]=(1,2,3); S.text('FRESH FISH',4,4,'#ffe9b8','#8d6b45'); t=im[0:20,0:90].copy(); im[:]=k; origin(0,4); big=cv2.resize(t,None,fx=3,fy=3,interpolation=cv2.INTER_NEAREST); q=(np.abs(big-np.array((1,2,3),np.float32)).sum(-1)>1); ys,xs=np.where(q); x0=(b0+b1)//2-(xs.min()+xs.max())//2; im[ys+743-ys.min(),xs+x0+S.LX]=big[ys,xs]
    def fish(x,y,c,l,d,s=1,k_=2.3):
        b=em(x,y,8*k_,3.3*k_); t=pm([(x-s*7*k_,y),(x-s*12*k_,y-3.4*k_),(x-s*12*k_,y+3.6*k_)]); f(ring(b|t),'#24505f'); f(b|t,c); f(b&(Y+.5<y-1.4),l); f(b&(Y>y+2.6),d); f(em(x+s*10,y-1.6,1.3),K)
    for x,s_ in ((b0+190,1),(b1-190,-1)): fish(x,749,'#ffd27a','#fff1c0','#e0a24a',s_,1.5)
    for x0,x1,sd in ((b0+52,b0+300,41),(b0+400,b1-52,43)):
        S.glass(x0,806,x1,904,sd); f(ring(rm(x0,806,x1,904)),'#0f2d38'); ice=rm(x0,872,x1,904)&(Y>876+noise(10,6,sd,1)*9); f(ice,'#cfe9ee'); f(ice&(noise(8,6,sd+1,1)>.06),'#f4fdfb'); f(ice&(noise(8,6,sd+2,1)<-.18),'#9cc9d6')
        for i,x in enumerate(range(x0+40,x1-20,58)): fish(x,879+(i%2)*3,*((('#e8745c','#ffa98a','#b04a48') if i%2 else ('#8fb4c4','#d7eaf0','#5a8399'))),1 if i%3 else -1)
        for x in range(x0+30,x1-10,66): R(x,806,x+2,820,K); m=pm([(x-11,828),(x-4,819),(x+6,819),(x+13,828)]); f(m,'#e2b659'); R(x-9,827,x+11,829,'#fff3c4'); S.mix(pm([(x-10,829),(x+12,829),(x+32,874),(x-30,874)]),'#ffe9a8',.15)
        R(x0,904,x1,908,'#4b8f95')
        for x in range(x0,x1-30,50): m=rm(x+4,914,x+46,936); f(m,'#184753'); f(ring(m),'#123340'); R(x+4,936,x+46,938,'#357780')
    door(b0+318,794,c=('#2f7f80','#5bb3a8','#1a5059','#27696e'))
    S.mul(rm(b0+26,764,b1-26,812),(.62,.64,.74)); slant_awning(b0+8,b1-34,764,798,b=('#3aa59d','#62bdb1','#24777a')); origin(0,0)
def slant_awning(x0,x1,y0,y1,a=('#2f9a93','#54bdb0','#1c6a6d'),b=('#fbf0d6','#fffdf0','#cbbfae'),w=24,run=20):
    """Shop awning coming out toward us. Nearer means further right, so both ends lean the same way as the houses."""
    h=y1-y0; k=(Y-y0)*run/float(h); u=X-x0-k; n=int(round((x1-x0)/float(w))); w=(x1-x0)/float(n); M=(Y>=y0)&(Y<y1)&(u>=0)&(u<x1-x0); G=pm([(x0,y0),(x0+run,y1),(x0,y1-7)]); f(ring(G),K); f(G,'#1c4a50'); f(ring(M),K)
    for i in range(n):
        c=a if i%2==0 else b; q=M&(u>=i*w)&(u<(i+1)*w); f(q,c[0]); f(q&(Y<y0+3),c[1]); f(q&(u<i*w+2),c[1]); f(q&(u>=(i+1)*w-2),c[2]); p,r_=x0+run+i*w,x0+run+(i+1)*w; s=pm([(p,y1),(r_,y1),(r_,y1+4),(r_-2.5,y1+7),(p+2.5,y1+7),(p,y1+4)]); f(ring(s)&(Y>=y1),K); f(s,c[2]); f(s&(Y<y1+4),c[0])
    R(x0+run,y1,x1+run,y1+1,'#173c42'); R(x0,y0,x1,y0+1,'#eafff2')
def section(x0,y0,x1,y1,kind):
    """A wall cut through: brick or stone, with a plaster lining on the room side."""
    m=rm(x0,y0,x1,y1); f(ring(m),K)
    if kind=='red': S.bricks(x0,y0,x1,y1,dict(RED,b=['#c96f55','#c2664c','#d58062','#b85c46']),x0+y0,None,12,7)
    else:
        r=random.Random(x0+y0); f(m,'#c9ccc0')
        for j,y in enumerate(range(int(y0),int(y1),15)): c=r.choice(('#d9ddd0','#cfd4c8','#c2c9c0')); q=rm(x0,y,x1,min(y1,y+14)); f(q,c); R(x0,y,x1,y+1,'#eef0e4'); R(x0,min(y1,y+14),x1,min(y1,y+15),'#7d8c8d'); a=x0+(6 if j%2 else 12); R(a,y,a+1,min(y1,y+14),'#9aa7a6')
    R(x0,y0,x0+1,y1,'#f3e9d2'); R(x1-2,y0,x1,y1,'#8f8577')
def floor_slab(x0,x1,y0,y1,kind='wood'):
    m=rm(x0,y0,x1,y1); f(ring(m),K); f(m,'#8a5c42'); R(x0,y0,x1,y0+3,'#d9a878'); R(x0,y0+3,x1,y0+5,'#5a4038'); f(m&(Y>y0+5),'#cdb894'); f(m&(Y>y0+5)&((X+Y)%5==0),'#b39c78'); R(x0,y1-4,x1,y1,'#efe2c4'); R(x0,y1-5,x1,y1-4,'#8f7f66')
def open_window(x0,x1,yt,yb,out,inner=14,reach=26,cloth='#4f82a8'):
    """A sash window seen from the side, pushed up. The cat runs straight through under it."""
    w=x1-x0; cx=(x0+x1)//2
    m=rm(x0-3,yt-7,x1+3,yt); f(ring(m),K); f(m,'#efe2c4'); R(x0-3,yt-7,x1+3,yt-6,'#fffdf0'); R(x0-3,yt-2,x1+3,yt,'#b09f84')
    m=rm(cx-3,yt-62,cx+3,yt+5); f(ring(m),K); f(m,'#8fd0dc'); R(cx-3,yt-62,cx-2,yt+5,'#e2f6f6'); [ (R(cx-3,a,cx+3,a+4,'#fff1d6'),R(cx-3,a+3,cx+3,a+4,'#bfae93')) for a in (yt-62,yt-32,yt+1)]
    a,b=(x0-inner,x1+reach) if out>0 else (x0-reach,x1+inner); place(lambda:shelf(a,b,yb+3,7,5,*STONE,skew=0,seed=x0,step=30),0,6,.4)
def roof(x0,x1,y,holes=()):
    m=rm(x0,y,x1,y+24); shelf(x0,x1,y+3,8,6,*STONE,skew=0,seed=x0,step=44); M=rm(x0+10,y+11,x1-10,y+24); f(ring(M)&(Y>=y+11),K); S.slates(M,x0+4,y+11,x1,y+24,4)
    for a,b in holes: m=rm(a,y-3,b,y+24); f(m,'#6fa9c4'); f(rm(a-1,y-4,a,y+24)|rm(b,y-4,b+1,y+24),K)
def chimney(x0,x1,y,foot,pots=0,seed=1):
    S.bricks(x0+5,y+10,x1-5,foot,RED,seed); f(ring(rm(x0+5,y+10,x1-5,foot))&(Y<foot),K); S.mul(rm(x1-18,y+10,x1-5,foot),(.70,.68,.80)); shelf(x0,x1,y+3,9,6,*STONE,skew=0,seed=seed,step=30)
def pots(y,xs,h=24):
    """Clay pots along the back of a chimney top, so it can only be a chimney. The cat walks in front of them. y is where it stands."""
    for x in xs:
        for a,b,c,d in ((x-7,y-h,x+7,y-1),(x-9,y-h-4,x+9,y-h+1),(x-9,y-4,x+9,y-1)): f(ring(rm(a,b,c,d)),K)
        for a,b,c,d in ((x-7,y-h,x+7,y-1),(x-9,y-h-4,x+9,y-h+1),(x-9,y-4,x+9,y-1)): R(a,b,c,d,'#c4694c'); R(a,b,a+3,d,'#e89672'); R(c-4,b,c,d,'#8a4640')
        R(x-9,y-h-4,x+9,y-h-3,'#f3b08c'); R(x-7,y-h+1,x+7,y-h+3,'#7d3d38'); R(x-6,y-h-4,x+6,y-h-2,'#3a2226')
def library():
    """Little free library: a book cabinet shaped like a small house, on a post. The cat stands on the ridge of its roof (782 to 836, 849 up)."""
    a,b,e,y1=800,852,872,923; WL=('#3f8f97','#7cc4b8','#235f69'); RF=('#b9544a','#dd8070','#8a3b38')
    # post, standing in a planter box
    m=rm(813,y1,823,950); f(ring(m),K); f(m,'#9b6a4a'); R(813,y1,816,950,'#c08a60'); R(821,y1,823,950,'#6f4836')
    F,T,E,v,dep=FC.blockL(800,840,948,962,5,'#a9583f','#5a3a2c','#7f3f34','#e08d66','#b8694c'); f(F&(Y>=958),'#7a3f36'); f(E&(v>=958),'#5c2c28'); foliage([(797,943,6),(806,942,7),(815,943,6),(824,942,7),(833,943,6)],.12,83)
    for x,y,c in ((796,939,'#fff3d3'),(804,937,'#f6a8b6'),(812,941,'#ffd75e'),(826,938,'#fff3d3'),(834,940,'#f6a8b6'),(820,943,'#ffd75e')): f(em(x,y,2.8,2.5),c); R(x-1,y-1,x+1,y+1,'#e08d3c')
    R(800,948,840,950,'#e08d66'); R(800,947,840,948,K)
    # left wall with its gable: planks running back, in shade
    side_=pm([(a,y1),(a,e),(a-18,851),(a-36,e-12),(a-36,y1-12)]); f(ring(side_),K); f(side_,WL[2]); v=Y+np.floor((a-1-X)/3.); f(side_&(v%8==0),'#1a4a53'); f(side_&(v>=y1-4),'#1a4a53'); f(side_&(X>=a-1),WL[0])
    F=rm(a,e-6,b,y1); f(ring(F),K); f(F,WL[0]); R(a,e,a+2,y1,WL[1]); R(b-2,e,b,y1,WL[2]); R(a,y1-4,b,y1,WL[2]); S.mul(rm(a,e,b,e+6),(.68,.68,.76))
    # glass door, white frame, two full shelves
    m=rm(a+6,e+6,b-6,y1-6); f(ring(m),K); f(m,'#f6ead0'); R(a+6,e+6,b-6,e+7,'#fffdf3'); R(a+6,e+6,a+7,y1-6,'#fffdf3'); R(b-7,e+6,b-6,y1-6,'#bfae93'); G=rm(a+9,e+9,b-9,y1-8); f(ring(G),'#4a302a'); f(G,'#3d2824')
    q0=e+25; q1=y1-8
    for q,row in ((q0,((4,14,'gold'),(3,12,'cream'),(5,15,'red'),(4,13,'blue'),(3,15,'green'),(5,12,'gold'),(4,14,'cream'))),(q1,((5,14,'blue'),(3,12,'red'),(4,15,'cream'),(4,13,'gold'),(5,14,'green'),(3,11,'red')))):
        x=a+10
        for w,h,c in row: k=PR.BK[c]; h=min(h,q-(e+10 if q==q0 else q0+3)); R(x,q-h,x+w,q,k[0]); R(x,q-h,x+1,q,k[1]); R(x+1,q-h+3,x+w,q-h+4,k[2]); x+=w; R(x,q-h+1,x+1,q,'#3d2824'); x+=0
    R(a+9,q0,b-9,q0+2,'#e2b180'); c=PR.BK['teal']; m=pm([(b-14,q1),(b-10,q1),(b-13,q1-13),(b-17,q1-12)])&G; f(m,c[1])
    for k,w in ((0,4),(7,2)): S.mix(G&(X+(Y-e)*.6>=a+30+k)&(X+(Y-e)*.6<a+30+k+w),'#e8f6f6',.30)
    m=rm(b-8,e+22,b-6,e+28); f(ring(m),K); f(m,'#ffd27a')
    # roof: the front slope comes down toward us from the ridge, in rows of shingles
    r0,r1,e0,e1,yr,ye=a-22,b-14,a-1,b+7,852,877; M=pm([(r0,yr),(r1,yr),(e1,ye),(e0,ye)]); f(ring(M|rm(e0,ye,e1,ye+4)),K); f(M,RF[0]); s=(Y+.5-yr)/float(ye-yr); u=X-r0-s*(e0-r0)
    row=np.floor(s*4).astype(int); f(M&(np.mod(s*4,1)<.17),RF[2]); f(M&(np.mod(s*4,1)>=.17)&(np.mod(s*4,1)<.40),RF[1]); f(M&(np.mod(u+(row%2)*5,10)<1),RF[2]); R(e0,ye,e1,ye+4,'#f6ead0'); R(e0,ye,e1,ye+1,'#fffdf3'); R(e0,ye+3,e1,ye+4,'#bfae93')
    # white boards along the gable, front half and back half
    for A_,B_ in (((r0,yr),(e0,ye)),((r0,yr),(a-42,862))): m=pm([(A_[0],A_[1]-1),(B_[0],B_[1]-1),(B_[0],B_[1]+4),(A_[0],A_[1]+4)]); f(ring(m)&~M,K); f(m&~M,'#d9ccae'); f(m&~M&np.roll(~m,1,0),'#fffdf3')
    m=rm(r0-2,850,r1+2,854); f(ring(m),K); f(m,'#e2b180'); R(r0-2,850,r1+2,851,'#fbdcb0'); R(r0-2,853,r1+2,854,'#a8734f')
    # the name plate under the box
    k_=im.copy(); S.whole(); im[0:20,0:90]=(1,2,3); S.text('BOOKS',4,4,'#fffdf3','#6f4836'); w_=im[0:20,0:90].copy(); im[:]=k_; q=np.abs(w_-np.array((1,2,3),np.float32)).sum(-1)>1; ys,xs=np.where(q); origin(0,0); w,h=xs.max()-xs.min()+1,ys.max()-ys.min()+1; x0,y0=818-w//2,y1+3
    m=rm(x0-4,y0-3,x0+w+4,y0+h+3); f(ring(m),K); f(m,'#8a5c42'); R(x0-4,y0-3,x0+w+4,y0-2,'#c08a60'); im[ys+y0-ys.min(),xs+x0-xs.min()+S.LX]=w_[ys,xs]
def bench():
    """Park bench beside the library, to sit and read on. The cat uses the seat (921 to 997, 922 up) and the top of the back (913 to 981, 888 up); it is drawn 71 further left and moved."""
    I=('#2b4257','#4d6d84','#1a2a39'); W3=('#c98f58','#e6b67e','#97643e'); x0,x1=865,941
    def bar(x,a,b,w=4): R(x-1,a-1,x+w+1,b+1,K); R(x,a,x+w,b,I[0]); R(x,a,x+1,b,I[1])
    def slat(a,b,y,h): m=rm(a,y,b,y+h); f(ring(m),K); f(m,W3[0]); R(a,y,b,y+1,W3[1]); R(a,y+h-1,b,y+h,W3[2]); [R(q,y+3,q+9,y+4,'#ad7646') for q in range(a+7,b-10,23)]
    S.mul(pm([(x0-26,952),(x1-22,952),(x1+6,962),(x0+4,962)]),(.70,.72,.80))
    for x in (x0-24,x1-34): bar(x,888,953)
    slat(x0-28,x1-28,889,8); slat(x0-28,x1-28,900,8)
    F,T,E,v,dep=FC.blockL(x0,x1,927,932,10,W3[0],W3[1],W3[2],'#f6d3a0','#c08a56'); f(F&(Y>=931),W3[2]); f(T&((dep==4)|(dep==7)),'#8f6040')
    for x in (x0+3,x1-8): bar(x,933,961); m=pm([(x-26,904),(x+4,914),(x+4,918),(x-26,908)]); f(ring(m),K); f(m,I[0]); f(m&np.roll(~m,1,0),I[1]); bar(x,915,926)
def trash_can():
    """The household's metal trash can, lid on. The cat stands on the lid (1025 to 1057, 904 up; it is drawn 125 further left and moved)."""
    x0,x1,y0,y1=903,931,912,962; cx=(x0+x1)/2.; k=(X-x0)/float(x1-x0); body=rm(x0,y0,x1,y1-3)|(em(cx,y1-3,(x1-x0)/2.,3.4)&(Y>=y1-3)); f(ring(body),K); f(body,'#9fb0b6')
    for a_,b_,c in ((0,.10,'#7d9097'),(.16,.34,'#dfe8e6'),(.34,.46,'#bccace'),(.72,.88,'#7d9097'),(.88,1.01,'#5f7378')): f(body&(k>=a_)&(k<b_),c)
    for y in (y0+13,y0+31): S.mul(body&(Y>=y)&(Y<y+2),(.76,.76,.82)); S.mix(body&(Y==y+2),'#ffffff',.35)
    for s_,x in ((-1,x0),(1,x1)): q=rm(min(x,x+s_*4),y0+17,max(x,x+s_*4),y0+27); f(ring(q)&~body,K); f(q&~body,'#7d9097')
    lid=em(cx,909,18,5)|rm(int(cx)-18,909,int(cx)+18,912)|(em(cx,912,18,3.4)&(Y>=912)); f(ring(lid),K); f(lid,'#8fa1a7'); f(em(cx,908.4,16.6,4),'#c9d5d6'); f(em(cx-4,907.6,9,2),'#eef4f2'); q=rm(int(cx)-5,902,int(cx)+5,906); f(ring(q),K); f(q,'#7d9097'); R(int(cx)-5,902,int(cx)+5,903,'#dfe8e6')
def drainpipe(x,y0,y1):
    c=('#5f8696','#a9cfd8','#35505e'); f(ring(rm(x-4,y0,x+4,y1)),K); R(x-4,y0,x+4,y1,c[0]); R(x-3,y0,x-1,y1,c[1]); R(x+2,y0,x+4,y1,c[2])
    for y in range(y0+16,y1-8,46): f(ring(rm(x-6,y,x+6,y+6)),K); R(x-6,y,x+6,y+6,c[0]); R(x-6,y,x+6,y+1,c[1])
    for y in range(y0+32,y1-12,46): [f(ln(x-4+q*4,y,x-7+q*4,y+8),'#f3f7f4') for q in range(3)]
    m=rm(x-9,y0-9,x+7,y0); f(ring(m),K); f(m,c[0]); R(x-9,y0-9,x+7,y0-7,c[1])
def aircon():
    x0,y0,x1,y1=702,595,752,634; m=rm(x0,y0,x1,y1); f(ring(m),K); f(m,'#a9b9bd'); R(x0,y1-5,x1,y1,'#64787f'); e=em(722,614,15); f(grow(e),K); f(e,'#5b7079'); f(e&~em(722,614,11),'#7d9094'); f(em(722,614,3),'#c4cfcc'); [R(710,q,735,q+1,'#41535a') for q in range(602,628,4)]; [R(740,q,748,q+1,'#5f7378') for q in (602,607,612,617,622)]
    shelf(x0,x1,595,4,6,'#dfe8e6','#f4f8f4','#a9b9bd','#5f7378',skew=4); f(pm([(702,634),(740,634),(702,650)])&~pm([(702,637),(731,637),(702,646)]),K)
def pipe():
    drainpipe(738,644,762); c=('#5f8696','#a9cfd8','#35505e'); px=738; m=pm([(px-4,760),(px+4,760),(px+9,768),(px+4,773),(px-4,765)]); f(ring(m),K); f(m,c[0]); f(ln(px-2,761,px+3,769)&m,c[1]); f(em(px+7,770.5,2.4,2),'#22343e')
def lamp(x=826,top=700):
    """Old street lamp, close to the fence. The cat stands on its cap."""
    P_=('#2b4257','#4d6d84','#1a2a39'); 
    for a,b,c,d in ((x-13,GY-38,x+14,GY-14),(x-9,GY-78,x+10,GY-38),(x-4,top+82,x+5,GY-78)): f(ring(rm(a,b,c,d)),K); R(a,b,c,d,P_[0]); R(a+2,b,a+4,d,P_[1]); R(c-3,b,c,d,P_[2]); R(a,b,c,b+2,'#7c9db0')
    for y in (top+120,856): R(x-6,y,x+7,y+5,P_[1]); R(x-6,y+4,x+7,y+5,P_[2])
    m=rm(x-22,top+88,x+23,top+92); f(ring(m),K); f(m,P_[0]); R(x-22,top+88,x+23,top+89,'#6d8fa6'); [ (f(grow(em(q+.5,top+90,4.4)),K),f(em(q+.5,top+90,4.4),'#c98f35'),f(em(q-.5,top+88.6,1.5),'#ffe08a')) for q in (x-22,x+22)]
    g=pm([(x-18,top+30),(x+19,top+30),(x+11,top+74),(x-10,top+74)]); f(ring(rm(x-8,top+74,x+9,top+82)),K); R(x-8,top+74,x+9,top+82,P_[0]); f(ring(g),K); f(g,'#c98a55'); f(em(x+.5,top+52,12,16)&g,'#eab06c'); f(em(x+.5,top+50,7,10),'#ffe3a0'); f(em(x+.5,top+49,3,5),'#fffbe6'); f(g&(X<x-10+(Y-top-30)*.18),'#e9c48f'); f(g&(X>x+12-(Y-top-30)*.18),'#8a5a42'); [f(ln(q,top+30,q,top+74)&g,P_[0]) for q in (x-6,x+6)]
    t=pm([(x-24,top+30),(x-12,top+12),(x+13,top+12),(x+25,top+30)]); f(ring(t),K); f(t,P_[0]); f(t&(X<x-4),P_[1]); R(x-24,top+27,x+25,top+30,'#9fbccb')
    m=rm(x-7,top+1,x+8,top+12); f(ring(m),K); f(m,P_[0]); R(x-7,top+1,x+8,top+3,'#a9c4d0'); R(x-7,top+3,x-3,top+12,P_[1])
def birdhouse():
    """Wooden birdhouse built onto the top of the fence. The cat stands on the flat ridge board (971 to 995, 738 up; it is drawn 25 further left and 48 higher, then moved); the bird lives on the porch."""
    c,r=969,6; W3=('#c98f58','#e6b67e','#97643e'); RD=('#b9544a','#dd8070','#8a3b38'); x=960
    # it stands on a beam laid across the top of the fence (764 here). Two uprights and knee braces carry the beam
    for z in (c-25,c+17):
        m=rm(z,765,z+8,812); f(ring(m),K); f(m,'#9b6a4a'); R(z,765,z+2,812,'#c08a60'); R(z+6,765,z+8,812,'#6f4836'); [ (f(em(z+4,q,1.8),K),f(em(z+4,q,1),'#c4cfcc')) for q in (780,804)]
    for s_,z in ((1,c-17),(-1,c+17)): m=pm([(z,792),(z,784),(z+s_*11,768),(z+s_*17,768)]); f(ring(m)&(Y>=768),K); f(m&(Y>=768),'#8a5c42'); f(m&np.roll(~m,1,1)&(Y>=768),'#b98a66')
    FC.blockL(c-31,c+33,761,768,8,'#a8734f','#d9a878','#6f4836','#ecc090','#b98058')
    y0,y1,e0=697,719,30; slope=lambda X_,V_:V_-(y0+(np.abs(X_+.5-c)-11)*(y1-y0)/(e0-11.))      # how far below the roof line
    # left side, in shade, planks running back
    u=c-22-1-X; v=Y+np.floor(u/3.); E=(u>=0)&(u<3*r)&(v>=712)&(v<760); f(ring(E)&(X<c-22),K); f(E,'#8f6040'); f(E&(v%8==0),'#6f4830'); f(E&(u<1),'#b98254'); f(E&(v>=757),'#6f4830')
    # front: planks up into the gable
    F=(X>=c-22)&(X<c+22)&(Y<760)&(slope(X,Y)>0)&(Y>=y0); f(ring(F)&(Y>=712),K); f(F,W3[0])
    for i,q in enumerate(range(c-22,c+22,9)): m=F&(X>=q)&(X<q+9); f(m,('#c98f58','#c2874f','#d09861','#c58b54','#cc935c')[i%5]); f(m&(X==q),'#8f6040'); f(m&(X==q+1),W3[1]); [f(m&(X==q+4+(i+k)%3)&(Y>=z)&(Y<z+7),'#ad7646') for k,z in enumerate((714+i*3,742-i*2))]
    f(F&(Y>=757),W3[2]); f(F&(X>=c+20),W3[2]); f(F&(slope(X,Y)<9),'#8f6040')                                   # shade under the eaves
    # round doorway with a pale wooden ring
    h=(c-8,729); f(em(*h,8.6),K); f(em(*h,7.6),'#ecc090'); f(em(*h,6.2),'#7d5139'); f(em(*h,5.4),'#2b1d20'); f(em(h[0]+1.4,h[1]+1.6,3.6),'#1d1418')
    # little porch the bird sits on
    S.mul(rm(c-18,750,c+20,754)&F,(.70,.66,.70)); shelf(c-15,c+23,746,4,4,'#ecc090','#fbdcb0','#b98058','#6a4431',skew=0)
    # roof: the left slope runs back with shingles, then the front edge boards
    for d in range(r,-1,-1):
        q=(X+3*d>=c-e0)&(X+3*d<c-10)&(np.abs(slope(X+3*d,Y+d))<=1.0 if d else np.zeros_like(F)); f(q,RD[0])
    k=np.zeros_like(F); 
    for d in np.linspace(0,r,40): k|=pm([(c-11-3*d,y0-d),(c-e0-3*d,y1-d),(c-e0-3*d,y1-d+2),(c-11-3*d,y0-d+3)])
    f(ring(k),K); f(k,RD[0]); w=slope(X+0,Y)                       # rows of shingles follow the slope
    z=np.floor(((Y-y0)-(X-(c-11))/3.)/ (4/3.)).astype(int); g=((X-(c-11))/-3.+(Y-y0)*0)
    # position on the slope: a = how far down it, b = how far back
    A=(3*(Y+.5-y0)-(X+.5-(c-11)))/(3*(y1-y0)/19.+1.)/19.; B=((c-11)-(X+.5)-A*19.)/18.
    row=np.floor(A*5).astype(int); f(k&(np.mod(A*5,1)<.20),RD[2]); f(k&(np.mod(A*5,1)>=.20)&(np.mod(A*5,1)<.42),RD[1]); f(k&(np.abs(np.mod(B*3+(row%2)*.5,1)-.5)<.055),RD[2]); f(k&(A>.97),RD[2])
    for s_ in (-1,1):
        m=pm([(c+s_*10,y0-1),(c+s_*e0,y1),(c+s_*e0,y1+6),(c+s_*10,y0+6)]); f(ring(m),K); f(m,'#ecc090' if s_<0 else '#d9a878'); q=slope(X,Y); f(m&(q<1.6),'#fbdcb0'); f(m&(q>4.6),'#b07a50')
    m=pm([(c-10,y0-1),(c+10,y0-1),(c+10,y0+7),(c-10,y0+7)]); f(m,'#e2b180'); f(rm(c-10,y0+6,c+10,y0+7),'#b07a50')
    shelf(c-12,c+12,693,4,6,'#e2b180','#f6d3a0','#a8734f','#6a4431',skew=0)
def fish(x,y,c,l,d,s=1,k=1.):
    b=em(x,y,8*k,3.3*k); t=pm([(x-s*7*k,y),(x-s*12*k,y-3.4*k),(x-s*12*k,y+3.6*k)]); f(ring(b|t),K); f(b|t,c); f(b&(Y+.5<y-.8*k),l); f(b&(Y>y+1.2*k),d); f(em(x+s*4.6*k,y-.6*k,.9),K)
def fish_sign():
    """The shop's hanging sign, on an iron arm fixed to the outside of the wall. The cat stands on the arm (1888 to 1941, 800 up)."""
    for x in (1908,1940): f(ring(rm(x,806,x+2,814)),K); R(x,806,x+2,814,'#c4cfcc')
    F,T,E,v,dep=FC.blockL(1901,1949,814,842,3,'#24606b','#4b8f95','#184753','#7cc4b8'); f(ring(rm(1904,817,1946,839)),'#f0c178'); f(F&~rm(1903,816,1947,840),'#2f7780'); fish(1926,828,'#ffd27a','#fff1c0','#e0a24a',1,1.65)
    shelf(1893,1947,802,5,4,'#6d8fa6','#a9c4d0','#4d6d84','#2b4257',skew=0); e=em(1949,804,3); f(grow(e),K); f(e,'#e8b95c')
def fish_boxes():
    """Blue plastic boxes the fish comes in: the way up from the pavement."""
    def one(x0,x1,y,h,seed):
        q=12; F,T,E,v,dep=FC.blockL(x0+q,x1+q,y+4,y+4+h,8,'#5b93bb','#2f5f80','#3a6c91','#a9d3e6','#6fa3c6'); a,b,t=x0+q,x1+q,y+4
        f(T&(dep==1),'#c3e2ee'); inn=(dep>1)&(dep<8)&(X>=a+3-3*dep+2)&(X<b-3-3*dep-1); f(T,'#7fb4d2'); f(inn&T,'#dff1f4'); n=noise(5,3,seed,1); f(inn&T&(n>.05),'#f8ffff'); f(inn&T&(n<-.2),'#a9d6de')          # crushed ice on top
        R(a,t+5,b,t+6,'#3a6c91'); R(a,t,b,t+1,'#c3e2ee'); [ (f(ring(rm(q_,t+14,q_+9,t+18)),'#3a6c91'),R(q_,t+14,q_+9,t+18,'#24465f')) for q_ in range(a+6,b-12,14)]; R(a,t+h-9,b,t+h-5,'#e9f4f2'); R(a,t+h-5,b,t+h-4,'#3a6c91'); R(a,t+1,a+2,t+h,'#8dbcd8'); R(b-2,t+1,b,t+h,'#3f7299')
        k=(a-1-X); f(E&(v>=t+h-9)&(v<t+h-5),'#b4cbd0'); f(E&(v>=t+14)&(v<t+18)&(np.mod(k,12)>=3)&(np.mod(k,12)<10),'#1d3a50'); f(E&(v==t+5),'#2a516e')
    one(1948,1996,904,52,3); one(1952,1990,852,48,8)
def stall():
    """Fish stall at the end of the street. Its striped roof throws the cat back up to the flowerpot ledge."""
    P_=('#9b6a4a','#c08a60','#6f4836')
    def post(x,y0,y1,c=P_): f(ring(rm(x,y0,x+5,y1)),K); R(x,y0,x+5,y1,c[0]); R(x,y0,x+1,y1,c[1]); R(x+4,y0,x+5,y1,c[2])
    post(2000,768,951,('#7d5139','#94664a','#553729')); post(2066,768,951,('#7d5139','#94664a','#553729'))
    S.mul(pm([(2030,960),(2106,960),(2112,964),(2112,972),(2046,972)]),(.70,.72,.80))
    F,T,E,v,dep=FC.blockL(2032,2100,911,960,10,'#2f8a88','#e2b180','#1d5d61','#f6d3a0','#c98f5c'); [f(F&(X==x),'#1f6a6c') for x in range(2041,2100,9)]; [f(F&(X==x+1),'#4aa7a1') for x in range(2041,2100,9)]; R(2032,911,2100,917,'#c98f58'); R(2032,911,2100,912,'#f6d3a0'); R(2032,916,2100,917,'#8a5c42'); R(2032,956,2100,960,'#1d5d61'); f(E&(v<917),'#a8734f'); f(E&(v==911),'#d9a878'); f(E&(v>=956),'#143f45'); [f(E&(np.mod(2031-X,9)==8),'#174d52')]
    [f(T&(np.abs(X-x+3*(dep-1))<=1),'#c89460') for x in range(2046,2100,18)]
    m=rm(2045,924,2087,948); f(ring(m),K); f(m,'#fbf0d6'); R(2045,946,2087,948,'#cbbfae'); fish(2067,934,'#e8745c','#ffa98a','#b04a48',1,1.5)
    # a tray of ice and fish along the back of the counter
    t=pm([(2004,902),(2042,902),(2039,893),(2001,893)]); f(ring(t),K); f(t,'#eafafa'); f(t&(noise(5,3,4,1)>.08),'#ffffff'); f(t&(noise(5,3,9,1)<-.15),'#b9dfe6'); fish(2014,894,'#8fb4c4','#d7eaf0','#5a8399',1,.95); fish(2032,896,'#e8745c','#ffa98a','#b04a48',-1,.95); m=rm(2004,900,2042,905); f(ring(m),K); f(m,'#8fb1bb'); R(2004,900,2042,901,'#d7eaf0')
    post(2033,772,960); post(2095,772,960); [f(pm([(a,790),(a+s_*13,775),(a+s_*17,775),(a,795)]),'#6f4836') for a,s_ in ((2038,1),(2095,-1))]
    FC.flipped(lambda:FC.canopy(MX(2106)-6,758,80,10,False))
def side_awning(): FC.flipped(lambda:FC.canopy(FC.MX(B0),736))
def hammock():
    y=lambda x:298+10*(1-((x-1511)/43.)**2)
    def frame(dx,dy,sh):
        n=im.copy()
        for a,b in ((1468,1462),(1554,1560)): m=pm([(a-3+dx,300+dy),(a+3+dx,300+dy),(b+4+dx,356+dy),(b-4+dx,356+dy)]); f(ring(m),K); f(m,WD['m']); f(m&(X<a-1+dx),WD['h']); S.mul(m,(sh,sh,sh))
        f(ring(rm(1462+dx,350+dy,1560+dx,355+dy)),K); R(1462+dx,350+dy,1560+dx,355+dy,WD['m']); R(1462+dx,350+dy,1560+dx,352+dy,WD['h']); S.mul(rm(1462+dx,350+dy,1560+dx,355+dy),(sh,sh,sh))
    frame(-9,-3,.72)
    for d in range(6,-7,-1):       # striped cloth, far edge first
        dx,dy=-1.5*d,-d/2.; T=(X>=1468+dx)&(X<1554+dx)&(Y>=np.round(y(X-dx)-4+dy))&(Y<np.round(y(X-dx)+(10 if d==-6 else 0)+dy))
        if d in (6,-6): f(ring(T),K)
        for i in range(1468,1554,12): c=CORAL[((i-1468)//12)%2]; q=T&(X>=i+dx)&(X<i+12+dx); f(q,c[1] if d>-6 else c[0]); f(q&(d==-6)&(Y>y(X-dx)+6+dy),c[2])
    frame(9,3,1)
def coop():
    """Pigeon loft on the kitchen roof. The cat stands on top between 1350 and 1420."""
    x0,x1,y0,y1=1372,1430,216,361; F,T,E,v,dep=FC.blockL(x0,x1,y0,y1,9,'#8a614e','#8a614e','#5c3e35'); [f(F&(X==x),'#6e4b3d') for x in range(x0+8,x1,9)]; [f(E&(X==x),'#46302a') for x in range(x0-26,x0-3,6)]; R(x0,y0,x0+2,y1,'#b48667'); f(E&(X==x0-1),'#a87a60')
    for y in (232,270,308):
        for x in (x0+7,x0+33): q=rm(x,y+8,x+18,y+28)|em(x+9,y+9,9); f(ring(q),K); f(q,'#3a2a2c'); f(q&(X<x+4)&(Y>y+8),'#5a4038'); R(x-2,y+28,x+20,y+31,'#e2b180')
    S.pigeon(x0+16,260,1); S.pigeon(x0+43,298,-1)
    F,T,E,v,dep=FC.blockL(1365,1435,211,219,10,'#6d8d97','#a9c4c9','#4b6873','#d8e8e6','#8fb0b8'); [f(F&(X==x),'#4f6d78') for x in range(1379,1435,14)]; [f(T&(np.abs(X-x+3*(dep-1))<=1),'#8fb0b8') for x in range(1379,1435,14)]; f(E&(v>=217),'#3a525c'); f(F&(Y>=217),'#4f6d78'); S.mul(rm(x0,219,x1,223),(.7,.68,.76))
def line():
    y=lambda x:410-60*(x-768)/378.+28*(1-((x-957)/189.)**2)
    m=rm(1146,300,1154,355); f(ring(m),K); f(m,'#8a604a'); R(1146,300,1148,355,'#b48667'); m=rm(766,402,771,425); f(ring(m),K); f(m,'#4d6d84'); R(766,402,768,425,'#7c9db0'); e=em(768.5,401,3.6); f(grow(e),K); f(e,'#e8b95c')
    def cloth(x,w,h,c,l,d,st=None,dots=None):
        m=pm([(x,y(x)+1),(x+w,y(x+w)+1),(x+w-1,y(x+w)+h),(x+w*.5,y(x+w/2)+h+3),(x+1,y(x)+h)]); f(ring(m),K); f(m,c); f(m&(X<x+4),l); f(m&(X>x+w-6),d); [f(m&(np.abs(X-x-w*k_-(Y-y(x))*.03)<.6)&(Y>y(x)+q_),d) for k_,q_ in ((.32,16),(.62,30))]
        if st: [f(m&(Y>=y(x+w/2)+q)&(Y<y(x+w/2)+q+7),st) for q in range(14,h-4,17)]
        for q in (x+6,x+w-9): R(q-1,y(q)-6,q+4,y(q)+9,K); R(q,y(q)-5,q+3,y(q)+8,'#f0c178')
    cloth(792,58,84,'#d88aa0','#f3b4bf','#a85f7c'); cloth(860,66,76,'#f3efe4','#fffdf3','#c6ccdc','#6fa9c4'); cloth(938,44,58,'#4f82a8','#7fb0cb','#35607f'); cloth(992,60,82,'#f0bc4e','#ffdc86','#c98a35'); cloth(1066,46,64,'#6f9f74','#a9cf9c','#476f50')
    for x in range(768,1148): R(x,y(x)-1,x+1,y(x)+3,K)
    for x in range(768,1148): R(x,y(x),x+1,y(x)+2,'#fff6dc')
def balcony(x0,x1,y):
    shelf(x0,x1,y+3,8,6,*STONE,skew=0,seed=9,step=26); [f(pm([(a,y+11),(a+9,y+11),(a,y+24)]),'#2b4257') for a in (1798,)]
    f(ln(1798,y+40,x1-10,y+11),K); f(ln(1798,y+41,x1-10,y+12),'#5d7f8f')
def planter(x0,x1,y,seed):
    m=rm(x0,y-22,x1,y); f(ring(m),K); f(m,'#a9583f'); R(x0,y-22,x1,y-19,'#e08d66'); R(x0,y-5,x1,y,'#7a3f36'); F,T,E,v,dep=FC.blockL(x0,x1,y-22,y,6,'#a9583f','#6b3a2e','#7f3f34','#e08d66','#b8694c'); f(F&(Y>=y-5),'#7a3f36'); foliage([(x-7,y-34,13) for x in range(x0+8,x1+4,14)],.10,seed); r=random.Random(seed)
    for _ in range((x1-x0)//6): x=r.randint(x0+3,x1-4); q=y-r.randint(28,44); f(em(x,q,3,2.7),r.choice(('#fff3d3','#ffd75e','#f6a8b6'))); R(x-1,q-1,x+1,q+1,'#e08d3c')
def SH(a,b,front,ceil,rise,kind,drop):
    """A skylight or floor opening, with the light that falls through it."""
    below=im[ceil+3:ceil+9,a-12+LX:a-4+LX].mean((0,1)); S.mix(pm([(a+2,ceil),(b-1,ceil),(b+14,ceil+drop),(a-16,ceil+drop)]),'#fff6cf' if kind=='roof' else '#ffe9b0',.24 if kind=='roof' else .13)
    FC.flipped(lambda:FC.shaft(FC.MX(b),FC.MX(a),front,ceil,rise,kind,below,5 if kind=='roof' else 3))
FLAT=np.zeros((H,W),bool)
def behind(fn,x):
    """Something fixed to the outside of a right-hand wall: only the part past the cut edge can be seen."""
    k=im.copy(); fn(); q=rm(-LX,0,x,H); im[q]=k[q]
def sun(xi,sill,floor,x_from):
    """Daylight coming in by a right-hand window and landing on the floor, slanted like the floor is."""
    h=floor-sill; a,b=xi-int((h+58)*1.05)-26,xi-int(h*1.05)-16; b_=pm([(xi-20,sill-66),(xi-6,sill-3),(b,floor-6),(a-30,floor-6)])&rm(xi-420,sill-80,xi,floor); S.mix(b_,'#ffe6a0',.13); d=floor-Y; u=X+3*d; S.mix((d>3)&(d<=17)&(u>=max(a,x_from))&(u<b),'#fff0b8',.34)
def main():
    S.whole(); sky(); origin(0,0); skyline()
    sh=('#c9a24e','#e6c77c','#8d6c2e'); old=(S.slabs,S.drop); S.slabs=flush; S.drop=lambda *a,**k:None
    far_house(560,1190,500,'#8fb0ba','#9dbcc4','#82a3ae',14,sh,(540,),(664,788,912,1036)); [window(x,712,60,96,60+x,sh) for x in (664,788,912,1036)]
    far_house(-150,60,520,'#cbb98f','#d8c8a2','#b9a67c',23,('#7d9a72','#a9c19a','#566f4e'),(570,),(-88,)); window(-88,800,60,96,9,('#7d9a72','#a9c19a','#566f4e')); foliage([(-96,900,34),(-70,926,22),(-108,850,30)],.07,61)
    far_house(1770,2130,560,'#c98f7c','#d6a08b','#b87d6c',31,('#557fa3','#86aec6','#365877'),(604,),(1836,1942,2048),1944); window(2048,800,60,96,7,('#557fa3','#86aec6','#365877'))
    foliage([(1010,640,56),(1060,690,56),(966,700,56),(1020,740,62),(1084,750,44),(936,760,44)],.055,51); fence(620,1122); foliage([(780,938,15),(1100,936,18),(1000,940,14)],.10,52,0,6); foliage([(2088,900,34),(2108,860,40),(2062,926,22)],.07,53)
    S.whole(640); S.ground(); origin(0,0); im[978:H]=im[966:H-12].copy(); im[966:978]=np.roll(im[954:966],-36,1); im[940:]=im[940:,::-1].copy(); shop()      # paving joints lean the same way too
    # behind the roofs: soft extras
    PL=lambda:(planter(1206,1296,354,5),planter(1440,1486,354,6),planter(1836,1884,354,8),planter(590,670,230,9),S.antenna(672,230,70,'#3f5a66')); S.slabs,S.drop=old
    road=rm(-LX,988,W,H); Q.push(~road,'#8b9fa6',Hn.P[0]*1.02,Hn.P[1]); Q.push(road,'#5f7682',.75,.92,tint=0); pv=rm(700,942,W,992)|rm(-LX,942,20,992)|rm(-LX,966,W,992); im[pv]=np.minimum(255,im[pv]*1.06+4); OUT=im[:,::-1].copy()       # what the right-hand windows look out on
    if os.environ.get('BACK'): np.save(os.environ['BACK'],np.clip(im,0,255))          # mood.py wants to know what is behind the houses
    # rooms, then the cut walls and floors round them
    for n,(x,y,h) in dict(r_living=(42,616,334),r_bedroom=(42,256,332),r_kitchen=(1198,378,332)).items(): a=np.load(n+'.npy').astype(np.float32); im[y:y+h,x+LX:x+670+LX]=a[:h]
    floor_slab(A0,A1,588,616)
    floor_slab(B0,B1,710,724); m=rm(16,964,A1+8,976)
    FC.flipped(lambda:FC.wall(MX(A0),247,964,'stone',(1.0,.99,.96),[],plinth=True,lit=True))
    FC.flipped(lambda:FC.inner(MX(A1-18),247,964,'stone',[('postA',426,85,8,'blue',1,588,118,510),('postB',886,32,8,None,1,948,108,0)],plinth=True,out=OUT))
    shelf(A0-6,A1+6,952,14,4,*STONE,skew=0,seed=2,step=52); FC.flipped(lambda:FC.foot(MX(A0),True))
    sun(712,434,588,250); sun(712,894,948,0)
    FC.flipped(lambda:FC.wall(MX(B0),371,964,'brick',(.95,.92,.92),[('postC',610,20,10,'green',0,710)],course=(710,724),lit=True,cutto=722))
    FC.flipped(lambda:FC.inner(MX(B1-18),371,964,'brick',[('postD',642,125,8,'green',1,710,126,0)],cutto=722,out=OUT)); sun(1868,650,710,0)
    im[:]=im[:,::-1].copy(); dm=FC.sidedoor(MX(B0)); Q.push(dm,'#7d6a62',.80,.88,.7,.05); im[:]=im[:,::-1].copy()
    # brick piers of the shop front, crisp like the walls they join, and the stone foot all the way round
    for x0,x1 in ((B0,B0+25),(B1-25,B1)): S.bricks(x0,722,x1,952,dict(S.LIT,b=['#c96f55','#c2664c','#d58062','#b85c46','#cc7a5c','#b4553f'],mort='#8a5a4c'),3,rm(x0,724,x1,952),14,7)
    f(rm(B1,723,B1+1,952)|rm(B0,723,B1,724)|rm(B0+25,724,B0+26,952)|rm(B1-26,724,B1-25,952),K); R(B0,724,B1,725,'#f0a184')
    shelf(B0-6,B1+6,952,14,4,*STONE,skew=0,seed=5,step=52); FC.flipped(lambda:FC.foot(MX(B0),True)); shelf(B0+308,B0+392,955,11,5,*STONE,skew=0,seed=1); None
    FC.roof(16,750,232); FC.roof(1172,1906,356)      # the eaves on the right cover the wall below
    for (a_,b_),fr,ce,hh in ((HA,240,285,75),(HB,364,407,73)): SH(a_,b_,fr,ce,8,'roof',hh)
    Q_=im.copy(); PL(); m=np.abs(im-Q_).sum(-1)>0; Q.push(m,'#8b9fa6',Hn.P[0]*1.02,Hn.P[1])
    for x,y in ((179,232),(1741,356)):
        sisal(x,y-2,y+100); e=em(x+.5,y-5,4.6)&~em(x+.5,y-5,2.2); f(ring(e),K); f(e,'#e8b95c'); f(e&(Y<y-7),'#fff1c0')
    all_=rm(0,0,W,GY)
    add=lambda fn,sx=5,sy=5,a=.42,only=all_: place(fn,sx,sy,a,only)
    deck=rm(-44,220,750,240)|rm(1112,344,1906,364); FC.flipped(lambda:(FC.lid(MX(HA[1]),240),FC.lid(MX(HB[1]),364))); add(lambda:FC.flipped(lambda:FC.chimney(MX(352),MX(262),186,232,8,4)),7,2,.4,deck); add(lambda:pots(186,(272,292)),3,2,.4); add(lambda:FC.flipped(lambda:FC.chimney(MX(500),MX(400),134,232,10,6)),9,2,.4,deck); add(lambda:pots(134,(404,424)),3,2,.4); sh_=lambda dx,fn:(lambda:(origin(dx,0),fn(),origin(0,0))); behind(lambda:FC.aircon(731,592),731); add(pipe,0,0,0); lamp(885); add(library,5,3,.45); add(sh_(125,trash_can),5,3,.45); add(sh_(71,bench),4,2,.4); PR.soft(lambda:PR.pegs(737,429),'#8b9fa6',.84,.92,3,1); PR.soft(lambda:(PR.rail(1876,1946,635),PR.herbs(1893,1931,630)),'#8b9fa6',.80,.90,3,2,.3); add(lambda:(origin(25,48),birdhouse(),origin(0,0)),4,2); add(side_awning,0,8); behind(fish_sign,1887); add(stall,4,2,.4); add(fish_boxes,6,3,.45); add(sh_(60,hammock),5,2,.4,deck); add(coop,7,2,.4,deck); line()
    S.mul(pm([(474,138),(456,132),(463,132),(481,138)]),(.72,.72,.80))      # shadow of the box on the chimney top
    for r_,a_ in ((74,.14),(56,.18),(40,.22)): S.mix(em(450,112,r_,r_*.8)&(Y<131),'#fff6c8',a_)
main(); a=np.clip(im,0,255).astype(np.uint8); np.save('town.npy',a); cv2.imwrite('page/town.png',a[...,::-1]); print(a.shape)
ps={}; AT=[]
for k,m in FC.POSTS.items():
    ys,xs=np.where(m); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; ps[k]=np.dstack([a[y0:y1,x0:x1],m[y0:y1,x0:x1].astype(np.uint8)*255]); x0-=LX; ps[k+'_at']=np.array([x0,y0]); AT.append([k,int(x0),int(y0)])
np.savez('posts.npz',**ps)
import re; g=open('page/game.js').read(); g=re.sub(r"const POSTS = \[\[.*?\]\];",'const POSTS = ['+', '.join("['%s', %d, %d]"%tuple(q) for q in AT)+'];',g); open('page/game.js','w').write(g); print(AT)
