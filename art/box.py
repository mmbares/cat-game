"""The cardboard box at the end of every level, empty or with the cat in it. Used by sheet.py and catsheet.py. Needs CANVAS=640x360."""
import numpy as np
import cat as C
from base import *
KEY=(255,0,255)
def box(cat=False,blink=0,sink=0,paws='WWwv'):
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
        for q in (18,33): p=C.fill(g,[(q,21.6),(q+3,20.4),(q+6,21.6),(q+6.4,25),(q+3,26.6),(q-.4,25)]); C.paint(g,p,paws,(.5,0,-.4),R=2.6,line='k'); C.dots(g,[(q+2,25),(q+4,25)],'y')
        C.outline(g); a=C.rgba(g); m=a[...,3]>0; q=im[89:139,430:486]; q[m]=a[m][:,:3]
def boxcell(*k):
    im[:]=KEY; box(*k); a=im[78:142,408:492]; m=~((a==KEY).all(-1)); q=np.zeros((64,84,4),np.uint8); q[m,:3]=np.clip(a[m],0,255); q[m,3]=255; return q
