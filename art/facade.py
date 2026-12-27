"""Outside walls and windows seen at an angle. Every receding line goes 3 across for 1 up.
Everything is drawn for a wall whose outside faces right; the ones facing left are drawn flipped."""
from base import *
from indoor import WD
W,H,LX=S.W,S.H,S.LX; POSTS={}
MX=lambda x:W-2*LX-x                 # where x lands when the picture is flipped
CLOTH=dict(blue=('#4a7ca3','#9cc6da','#6a9dc0','#2f587a','#1d3a52'),green=('#3f948c','#a4dccf','#62b3a8','#256460','#173f40'))
def _local(x0,x1,y0,y1,xc):
    yy,xx=np.mgrid[y0:y1,x0:x1]; return im[y0:y1,x0+LX:x1+LX],xx,yy+(xx-xc)//3
def face(xc,v0,v1,kind,sh,seed=7,depth=60):
    """The outside wall itself: stone blocks or brick, laid along the slope."""
    x0,x1=xc,min(W-LX,xc+depth); y0,y1=max(0,v0-22),min(H,v1+1); q,xx,v=_local(x0,x1,y0,y1,xc); M=(v>=v0)&(v<v1); r=random.Random(seed); nn=noise(9,7,seed,2)[y0:y1,x0+LX:x1+LX]; sh=np.array(sh)
    if kind=='stone': pal=('#dcdfd2','#d2d7ca','#c8cec3','#d7d6c6','#cdd3cb'); h,ws,mort=16,(15,19,23),'#8f9a98'
    else: pal=('#c96f55','#c2664c','#d58062','#b85c46','#cc7a5c','#b4553f'); h,ws,mort=7,(10,),'#8a5a4c'
    for j in range(v0//h,v1//h+1):
        row=M&(v//h==j); x=x0-(r.randint(0,18) if kind=='stone' else (5 if j%2 else 0))
        while x<x1:
            w=r.choice(ws); b=row&(xx>=x)&(xx<x+w); c=np.array(hx(r.choice(pal)))*sh*r.uniform(.97,1.03); q[b]=c; q[b&(nn>.22)]=c*1.03; q[b&(nn<-.24)]=c*.95; q[b&(v%h==1)]=np.minimum(255,c*1.09); q[b&(v%h==h-1)]=c*.88
            if kind=='stone': q[b&(xx==x+1)]=np.minimum(255,c*1.05); q[b&(xx==x+w-1)]=c*.90; q[b&(xx==x)]=c*.70
            else: q[b&(xx==x)]=np.array(hx(mort))*sh
            x+=w
        q[row&(v%h==0)]=np.array(hx(mort))*sh
def cut(x0,x1,y0,y1,kind,inv=False):
    """Where the saw went through: plaster, lath, then stone or brick. The brightest part of the wall. inv: the room is on the right."""
    if y1<=y0: return
    m=rm(x0,y0,x1,y1); a,b_=(x0,x1-8) if inv else (x0+8,x1)
    if kind=='stone':
        r=random.Random(3); f(m,'#dfe2d5')
        for j,y in enumerate(range(y0-y0%16,y1,16)):
            p,b=max(y,y0),min(y+16,y1)
            if b<=p: continue
            R(a,p,b_,b,r.choice(('#e6e8dc','#dde1d5','#e2e2d4'))); R(a,max(p,min(b,y+1)),b_,max(p,min(b,y+2)),'#f8f8ee'); R(a,p,b_,min(b,y+1),'#98a4a1') if y>=y0 else None; v=a+4+(3 if j%2 else 0); R(v,max(p,y+1),v+1,b,'#b3bcb5')
    else: q0=y0-(y0-1)%7; S.bricks(a,q0,b_,y1,dict(S.LIT,b=['#dd8465','#d67a5c','#e59273','#cf7156'],mort='#a86a55'),y0,rm(a,y0,b_,y1),8,7)
    if inv: R(x1-5,y0,x1,y1,'#f1e4c6'); R(x1-1,y0,x1,y1,'#fffaf0'); R(x1-8,y0,x1-5,y1,'#7a5138'); f(rm(x1-8,y0,x1-5,y1)&((X+Y)%5==0),'#a8784f'); R(x1-5,y0,x1-4,y1,'#a08c70'); f(rm(x0-1,y0,x0,y1),K); return
    R(x0,y0,x0+5,y1,'#f1e4c6'); R(x0,y0,x0+1,y1,'#fffaf0'); R(x0+5,y0,x0+8,y1,'#7a5138'); f(rm(x0+5,y0,x0+8,y1)&((X+Y)%5==0),'#a8784f'); R(x0+4,y0,x0+5,y1,'#a08c70'); f(rm(x0-1,y0,x0,y1),K)
def window(name,xc,mid,inner,outer,cloth,run,floor,out=None,high=126,hang=0):
    """out=None: the wall is seen from outside. out=picture of the street: it is seen from the room, and the street shows through.
    From the room, inner is how far the sill reaches out over the street and outer how far it reaches into the room."""
    XI=xc-18; WA,WB=xc+5,xc+47; SILL=mid+8; TOP,OPEN=SILL-high,SILL-76; V=Y+np.floor((X-xc)/3.); band=lambda x0,x1,v0,v1:(X>=x0)&(X<x1)&(V>=v0)&(V<v1)
    # the hole: the room carries on behind it
    O=band(WA-6,WB+4,TOP-6,SILL)|rm(XI,TOP-13,xc,SILL+8); col=np.median(im[:,XI-22+LX:XI-1+LX],axis=1)
    for x in range(XI,WB+4): ys=np.where(O[:,x+LX])[0]; im[ys,x+LX]=col[ys]*(1-.10*min(1,max(0,(x-XI)/30.)))
    if out is not None: im[O]=out[O]
    C_=CLOTH[cloth] if cloth else None
    if out is None:
      top=TOP-4; t=np.clip((Y-top)/76.,0,1); left=xc+14-3*np.sin(t*3.1)+7*t**2.2; C=O&(X>=left)&(X<xc+33)&(Y<TOP+96+((X-xc-14)%6<3)); f(ring(C)&O,C_[4]); f(C,C_[0])
      for k_ in range(0,20,5): d=X-left-k_*(1-.35*t); f(C&(d>=0)&(d<1.2),C_[1]); f(C&(d>=1.2)&(d<2.4),C_[2]); f(C&(d>=3.6)&(d<4.8),C_[3])
      ty=TOP+78+(X-xc-24)*.25; tie=C&(np.abs(Y-ty)<2.6); f(grow(tie)&C,'#7a5a24'); f(tie,'#f0bc4e'); f(tie&(np.abs(Y-ty+1)<1),'#ffe08a')
    # sunlight coming in
      run_=run; run=run or 1; e=SILL+0; h=floor-SILL; far=xc-144-1.2*(h-54)*run; near_=xc-52-(h-54)*run; In=(rm(int(xc-420),e-80,XI-1,floor)|(O&(X<xc+14))); b_=pm([(xc+28,SILL-58),(xc+28,SILL-4),(near_,floor),(far,floor)])&In; S.mix(b_,'#ffe6a0',.17*(run_>0))
      fl=pm([(far+50,floor-36),(near_+42,floor-36),(near_,floor),(far,floor)])&rm(int(xc-420),floor-36,XI-1,floor); 
      if run==1 and h<70: S.mix(fl,'#fff3c4',.32)
    # far side of the opening: painted boards as deep as the wall is thick
    z1=(WB-xc)//3; r0,r1=TOP-z1,SILL-z1; J=rm(WB-18,r0,WB,r1); f(ring(J)&O,'#6b5a4c'); f(J,'#f0e2c2'); R(WB-18,r0,WB-17,r1,'#fffaf0'); R(WB-11,r0,WB-10,r1,'#a8977c'); R(WB-10,r0,WB-7,r1,'#d9c9a6'); R(WB-7,r0,WB-6,r1,'#fff8e6'); R(WB-2,r0,WB,r1,'#cbbb98')
    S.mix(J&(Y>r0+62),'#ffe9b0',.35); S.mul(rm(WB-18,OPEN-z1,WB,OPEN-z1+7),(.72,.70,.76)); S.mul(rm(WB-18,OPEN-z1+7,WB,OPEN-z1+11),(.87,.85,.88))
    # sashes: the lower one is pushed up behind the upper one
    a,b=WA,WB-10; G=band(a,b,TOP,OPEN); v=V-TOP
    for lo,hi,c in ((0,12,'#5f9fb8'),(12,24,'#74b3c8'),(24,36,'#8cc6d6'),(36,60,'#a6d6df')):
        q=G&(v>=lo)&(v<hi)
        if out is None: f(q,c)
        else: S.mix(q,c,.42)
    d=(X-a)+(Y-TOP)*.62; [f(G&(d>=p)&(d<p+w),c) for p,w,c in ((8,5,'#b9e2ea'),(15,2,'#b9e2ea'),(34,7,'#c9ebef'),(43,2,'#c9ebef'))]; S.mul(G&(v<5),(.66,.68,.78)); S.mul(G&(v>=5)&(v<8),(.84,.86,.92))
    def bar(m,hi,lo): f(ring(m)&band(a-1,b+1,TOP-1,OPEN+8),'#5a4a44'); f(m,'#f6ead0'); f(m&hi,'#fffdf3'); f(m&lo,'#c3b28f')
    mx=(a+b)//2; bar(band(mx-1,mx+2,TOP,OPEN-6),X==mx-1,X==mx+1); bar(band(a,b,TOP+(OPEN-TOP)//2-5,TOP+(OPEN-TOP)//2-2),v==(OPEN-TOP)//2-5,v==(OPEN-TOP)//2-3); bar(band(b-4,b,TOP,OPEN+6),X==b-4,X==b-1); bar(band(a,b,TOP,TOP+4),v<1,v>=3)
    o=OPEN-TOP; bar(band(a,b,OPEN-7,OPEN-1),v==o-7,v==o-2); bar(band(a,b,OPEN,OPEN+6),v==o,v>=o+4); L_=band(mx-5,mx+6,OPEN+1,OPEN+4); f(L_,'#d9a441'); f(L_&(v<o+2),'#ffe08a')
    # casing, lintel and keystone on the outside
    H_=band(xc,WB+6,TOP-7,TOP); Pp=band(WB,WB+6,TOP-7,SILL); f(ring(H_)&(X>=xc),K); f(ring(Pp)&(X>=WB-1)&(V<SILL),K); f(H_,'#e9dcc0'); f(Pp,'#e0d2b4'); f(Pp&(X==WB),'#fffaf0'); f(Pp&(X>=WB+4),'#b7a585'); f(H_&(X<WB+4),'#e9dcc0'); f(H_&(V<TOP-5),'#fffaf0'); f(H_&(V>=TOP-2)&(X<WB),'#b7a585')
    if out is None:
      T=band(xc,WB+10,TOP-24,TOP-8); f(ring(T)&(X>=xc),K); f(T,'#d9dccb'); f(T&(V<TOP-22),'#f8f8ea'); f(T&(V>=TOP-11),'#a4ada6'); [f(T&(X==x),'#98a29c') for x in (xc+13,xc+34,xc+46)]; [f(T&(X==x+1),'#eff0e2') for x in (xc+13,xc+34,xc+46)]
      ks=band(xc+18,xc+31,TOP-27,TOP-7); f(ring(ks),K); f(ks,'#e9ebdc'); f(ks&(V<TOP-25),'#fffff4'); f(ks&(X>=xc+28),'#aab2aa')
    m=rm(XI-1,TOP-24,xc,TOP-8); f(ring(m),K); f(m,'#eceee1'); R(XI-1,TOP-24,xc,TOP-22,'#fffff4'); R(XI-1,TOP-11,xc,TOP-8,'#b4bcb3'); m=rm(XI-1,TOP-7,xc,TOP); f(ring(m),K); f(m,'#f6ead0'); R(XI-1,TOP-7,xc,TOP-5,'#fffdf3'); R(XI-1,TOP-2,xc,TOP,'#c3b28f')
    if out is not None and cloth:       # rod along the wall and a curtain drawn back to the far side
        q=band(xc+3,xc+60,TOP-17,TOP-13); f(ring(q),K); f(q,WD['m']); f(q&(V<TOP-16),WD['h']); e=em(xc+4,TOP-15,3.6); f(grow(e),K); f(e,'#e8b95c'); f(em(xc+5,TOP-16,1.4),'#fff1c0')
        c0,c1=xc+48,xc+68; bot=hang or SILL+34; g=np.where(X<xc+60,TOP-13-np.floor((X-xc)/3.),TOP-33); w=np.sin((Y-TOP)/17.)*.8; C=(X>=c0+w)&(X<c1+w)&(Y>=g)&(Y<bot-((X-c0)%5<2)); S.mul(np.roll(C,(4,5),(0,1))&~C&(X>=xc+44),(.70,.70,.80)); f(ring(C)&(Y>=g),C_[4]); f(C,C_[0]); k_=np.floor(X-c0-w)%5
        f(C&(k_==0),C_[1]); f(C&(k_==1),C_[2]); f(C&(k_==4),C_[3]); f(C&(X-c0-w>=17),C_[3]); f(C&(Y>=bot-6)&(Y<bot-4),'#f0c178')
        if hang: [f(ln(c0+7+q_*4,y_,c0+10+q_*4,y_+8)&C,'#f3f7f4') for y_ in range(SILL+16,bot-14,22) for q_ in range(3)]
    # one sill slab through the wall
    XL,XR,TH=xc-inner,xc+outer,slab(inner); zs=np.floor((X-XR)/3.); dep=SILL-Y; TF=(dep>0)&(dep<=15)&(X>=XL+3*dep)&(X<XR+3*dep)&~((X<XI)&(dep>8)&(out is None)); EF=(X>=XR)&(X<XR+45)&(Y>=SILL-zs)&(Y<SILL-zs+TH); FF=rm(XL,SILL,XR,SILL+TH); A=TF|EF|FF
    S.mul(band(xc+1,WB+9,SILL+TH,SILL+TH+13),(.66,.68,.78)); S.mul(rm(XI+2,SILL+TH,xc,SILL+TH+6),(.74,.74,.80)); S.mul(rm(XL+3,SILL+TH,XI-1,SILL+TH+6) if out is None else rm(0,0,0,0),(.66,.64,.70))
    if out is not None and inner>95:
        x0,y0,x1=XI-3,SILL+TH+40,XL+8; f(grow(ln(x0,y0,x1,SILL+TH,3)),K); f(ln(x0,y0,x1,SILL+TH,3),'#4d6d84'); f(ln(x0,y0-1,x1,SILL+TH-1),'#7c9db0')
    if out is None and outer>40:      # a ledge this long needs an iron bracket under it
        for dx,dy in ((0,0),(33,-11)):
            x0,y0,x1=xc+8+dx,SILL+TH+34+dy,XR-6+dx; f(grow(ln(x0,y0,x1,SILL+TH+dy,3)),K); f(ln(x0,y0,x1,SILL+TH+dy,3),'#4d6d84'); f(ln(x0,y0-1,x1,SILL+TH+dy-1),'#7c9db0')
    f(ring(A),K); f(TF,'#eef0e2'); S.mix(TF&(X<xc+3*dep),'#fff1c4',.55); f(TF&(dep==1),'#fffff6'); f(FF,'#cdd4ca'); R(XL,SILL,XR,SILL+1,'#fbfbf0'); R(XL,SILL+TH-3,XR,SILL+TH,'#99a5a2'); J_=[x for x in range(XI+2,XR-8,24)]; [R(x,SILL+1,x+1,SILL+TH,'#98a29f') for x in J_]; [f(TF&(np.abs(X-x-3*dep)<=1),'#d3d8cb') for x in J_ if x>=xc]
    f(EF,'#a9b4b5'); f(EF&(Y==SILL-zs),'#e6eae0'); f(EF&(Y>=SILL-zs+TH-3),'#7c8a90')
    # near post: also saved on its own, because the game draws it over the cat
    m=rm(xc-4,TOP,xc,SILL); s=band(xc,WA,TOP,SILL); E=ring(m|s)&(V>=TOP)&(Y<SILL); f(E,K); f(m,'#f6ead0'); R(xc-4,TOP,xc-3,SILL,'#fffdf3'); f(s,'#cdbc98'); f(s&(X==xc),'#fffaf0'); f(s&(X==WA-1),'#9c8b6c'); f((m|s)&(V<TOP+3),'#c9b896')
    POSTS[name]=(m|s|E).copy()
def slab(inner):
    """How thick a window's sill is. A plain sill is thin and barely sticks out; a balcony or a ledge that carries something is a heavier slab."""
    return 9 if inner>70 else 6
def wall(xc,v0,v1,kind,sh,wins,plinth=False,course=None,lit=False,cutto=None):
    """One outside wall from roof to ground (or to the floor it stands on), with its cut edge and windows."""
    V=Y+np.floor((X-xc)/3.); band=lambda x0,x1,a,b:(X>=x0)&(X<x1)&(V>=a)&(V<b); F=band(xc,xc+60,v0,v1); f(ring(F),K); face(xc,v0,v1,kind,sh); f(F&(X==xc),'#f4f4e8' if kind=='stone' else '#f0a184')
    if not lit: S.mix(F&(X>xc+48),'#5d6f86',.16); S.mix(F&(X>xc+55),'#4a5a72',.18)
    S.mul(F&(V<v0+9),(.66,.68,.78)); S.mul(F&(V>=v0+9)&(V<v0+13),(.84,.85,.90)); y=v0
    if course: q=band(xc,xc+61,*course); f(ring(q)&(X>=xc),K); f(q,'#c3cac5' if not lit else '#dfe3d8'); f(q&(V<course[0]+2),'#eef0e4'); f(q&(V>=course[1]-3),'#8d9a9a'); [f(q&(X==xc+i),'#98a4a2') for i in (18,38)]
    for (n,mid,inner,outer,cloth,run,floor) in wins: cut(xc-18,xc,y,mid+8-126-24,kind); y=mid+8+slab(inner)
    cut(xc-18,xc,y,cutto or (948 if plinth else v1),kind)
    for w in wins: window(w[0],xc,*w[1:])
def inner(xc,v0,v1,kind,wins,plinth=False,cutto=None,out=None):
    """A wall on the right of a room: you see its inside face (painted with the room), so here only the cut edge and the windows."""
    y=v0
    for w in wins: cut(xc-18,xc,y,w[1]+8-w[7]-24,kind,True); y=w[1]+8+slab(w[2])
    cut(xc-18,xc,y,cutto or (948 if plinth else v1),kind,True)
    for w in wins: window(w[0],xc,*w[1:7],out=out,high=w[7],hang=w[8])
def flipped(fn):
    im[:]=im[:,::-1].copy(); n=set(POSTS); fn(); im[:]=im[:,::-1].copy()
    for k in set(POSTS)-n: POSTS[k]=POSTS[k][:,::-1].copy()
def tiles(q,u,v,w,sh):
    """One row of slates, 8 high. u runs along the edge, v runs down it, so front and sides use the same pattern."""
    i=np.floor(u/w).astype(int); k=(u-i*w); P=('#3d5c70','#456679','#355265','#4f7285','#3d5c70','#456679'); sh=np.array(sh)
    for n,c in enumerate(P): m=q&((i*7+i//3)%6==n); im[m]=np.array(hx(c))*sh
    f(q&(v==0),K); im[q&(v==1)]=np.array(hx('#7397a9'))*sh; im[q&(k==1)&(v>1)]=np.array(hx('#5d8294'))*sh; im[q&(k==0)]=np.array(hx('#1c2f3c')); im[q&(v>=6)&((k<=1)|(k>=w-2))]=np.array(hx('#1c2f3c')); im[q&(v==7)]=np.array(hx('#1c2f3c'))
def roof(x0,x1,y):
    """Flat roof with a top you can see. The cat walks along the middle of it, at height y."""
    f0=y+8; dep=f0-Y; T=(dep>0)&(dep<=20)&(X>=x0-3*dep)&(X<x1-3*dep); L_=rm(x0,f0,x1,f0+8); D=rm(x0,f0+8,x1,f0+16); u=x0-1-X; v=Y+np.floor(u/3.)-f0; q=(u>=0)&(u<60); a,b=q&(v>=0)&(v<8),q&(v>=8)&(v<16)
    f(ring(T|L_|D|a|b),K); f(T,'#cfd6cd'); n=noise(26,8,int(x0)+3,2); f(T&(n>.16),'#d9dfd4'); f(T&(n<-.2),'#c5cdc5'); f(T&(dep==1),'#f6f8ee'); f(T&(dep>=18),'#b3beba'); f(T&(dep==11),'#bac4be')
    for x in range(int(x0),int(x1)+90,46): k_=-3*(dep-1); f(T&(np.abs(X-x-k_)<=1)&(dep<11),'#bdc6c0'); f(T&(np.abs(X-x-23-k_)<=1)&(dep>11),'#bdc6c0')
    f(L_,'#c3cbc6'); R(x0,f0,x1,f0+1,'#fbfbf0'); R(x0,f0+6,x1,f0+8,'#8d9a9a'); [R(x,f0+1,x+1,f0+6,'#98a4a2') for x in range(int(x0)+30,int(x1)-8,44)]; tiles(D,X-x0,Y-f0-8,12,(1,1,1))
    f(a,'#dde1d6'); f(a&(v==0),'#fbfbf0'); f(a&(v>=6),'#9aa6a4'); f(a&(u%26==25)&(v>0)&(v<6),'#aab4b0'); tiles(b,u,v-8,9,(1.18,1.14,1.1))
def blockL(x0,x1,y0,y1,rise,front,top,side,hi=None,edge=None):
    """A box seen from the same place as everything else: flat front, its top and its LEFT side running back 3 across for 1 up."""
    dep=y0-Y; T=(dep>0)&(dep<=rise)&(X>=x0-3*dep)&(X<x1-3*dep); u=x0-1-X; V=Y+np.floor(u/3.); E=(u>=0)&(u<3*rise)&(V>=y0)&(V<y1); F=rm(x0,y0,x1,y1); f(ring(T|E|F),K); f(T,top); f(E,side); f(F,front)
    if hi: R(x0,y0,x1,y0+1,hi); f(E&(V==y0),hi if edge is None else edge)
    return F,T,E,V,dep
def block(x0,x1,y0,y1,rise,front,top,side,hi=None,edge=None):
    """A box: flat front, top and right side running back 3 across for 1 up. Returns masks for more paint."""
    dep=y0-Y; T=(dep>0)&(dep<=rise)&(X>=x0+3*dep)&(X<x1+3*dep); z=np.floor((X-x1)/3.); E=(X>=x1)&(X<x1+3*rise)&(Y+z>=y0)&(Y+z<y1); F=rm(x0,y0,x1,y1); f(ring(T|E|F),K); f(T,top); f(E,side); f(F,front)
    if hi: R(x0,y0,x1,y0+1,hi); f(E&(Y+z==y0),hi if edge is None else edge)
    return F,T,E,Y+z,dep
def chimney(x0,x1,y,foot,rise,seed):
    """x0..x1 is where the cat stands on top, halfway back."""
    k=rise//2; a,b=x0-3*k,x1-3*k; yt,yf=y+k,foot+k; bx0,bx1=a+6,b-4; q0=yt-(yt-1)%7
    f(ring(rm(bx0,yt,bx1,yf)),K); S.bricks(bx0,q0,bx1,yf,S.LIT,seed,rm(bx0,yt,bx1,yf),14,7); E=(X>=bx1)&(X<bx1+3*(rise-1))&(Y+np.floor((X-bx1)/3.)>=yt)&(Y+np.floor((X-bx1)/3.)<yf); f(ring(E)&(X>=bx1),K); face(bx1,yt,yf,'brick',(.74,.70,.80),seed,3*(rise-1)); R(bx1-1,yt,bx1,yf,'#f0a184'); f(ring(E|rm(bx0,yt,bx1,yf))&(Y<yf+1),K)
    F,T,E,v,dep=block(a,b,yt,yt+9,rise,'#c3cbc6','#dfe3d8','#96a3a6','#fbfbf0','#dfe5dc'); f(F&(Y>=yt+6),'#8d9a9a'); f(E&(v>=yt+6),'#6f7f87'); [f(F&(X==x)&(Y>yt)&(Y<yt+6),'#98a4a2') for x in range(int(a)+26,int(b)-8,30)]; [f(T&(np.abs(X-x-3*(dep-1))<=1),'#c3cbc2') for x in range(int(a)+26,int(b)-8,30)]; f(T&(dep==1),'#f8faf0')
    S.mul(rm(bx0,yt+9,bx1,yt+13),(.68,.66,.76)); z=np.floor((X-bx1)/3.); S.mul((X>=bx1)&(X<bx1+3*(rise-1))&(Y+z>=yt+9)&(Y+z<yt+13),(.72,.70,.78))
def aircon(x0,mid,w=62):
    """Bolted to the outside of the wall, over the alley. Its back half is behind the cut edge of the wall."""
    x1,y0,y1=x0+w,mid+7,mid+47; F,T,E,v,dep=blockL(x0,x1,y0,y1,14,'#b4c2c4','#e6ecea','#8fa1a7','#fbfdfa'); f(T&(dep==1),'#ffffff'); f(F&(X<x0+2),'#dbe4e3'); f(F&(X>=x1-2),'#8fa1a7'); f(F&(Y>=y1-4),'#7d9096'); cx,cy=x0+22.5,(y0+y1)/2-1
    e=((X+.5-cx)**2+(Y+.5-cy)**2)**.5; f(F&(e<=16.6),K); f(F&(e<=15.6),'#5b7079'); f(F&(e<=15.6)&(np.abs(Y-cy)%5<1.2),'#7d9094'); f(F&(e<=15.6)&(e>13.6)&(Y<cy),'#33454c'); f(F&(e<=3.6),'#c4cfcc'); [R(x0+43,q,x1-6,q+2,'#6f8389') or R(x0+43,q+2,x1-6,q+3,'#d3dddc') for q in range(y0+8,y1-8,5)]; return F|T|E
def shaft(a,b,front,ceil,rise,kind,below,curb=5):
    """An opening through a floor or roof. The near edge is cut away, so you see its lined sides and the cat passing."""
    w=dict(roof=('#8b7a69','#b3a38c','#6f6055','#fffdf3','#f3e6c8','#c9b896'),floor=('#5a3a30','#7a5140','#4a2f28','#f0c896','#d29c70','#8a5a42'))[kind]; dep=front-Y; z=np.floor((X-a)/3.); far=3*rise
    slot=rm(a,front,b,ceil); hole=(dep>0)&(dep<=rise)&(X>=a+3*dep)&(X<b+3*dep); O=slot|hole; f(ring(slot)&(Y>=front),K)
    f(slot,below); S.mul(slot&(Y<ceil-2),(.88,.88,.94))
    B=(X>=a+far)&(X<b+far)&(Y>=front-rise-curb)&(Y<ceil-rise)&(O|(Y<front-rise)|((X>=b)&(Y<front)&(X<b+3*dep)))
    L=(X>=a)&(X<a+far)&(Y+z>=front-curb)&(Y+z<ceil); f(ring(B|L)&(O|(Y<front-rise)|(Y+z<front)),K)
    base=ceil-rise; h=float(ceil-front+curb); tb=np.clip((Y-(front-rise-curb))/h,0,1); tl=np.clip((Y+z-(front-curb))/h,0,1); c0,c1=np.array(hx(w[0])),np.array(hx(w[1]))
    # lined in shade: a little lighter where daylight gets in (from above in a roof, from below in a floor)
    for m,t,c in ((B,tb,c1),(L,tl,c0)):
        t=np.floor((t if kind=='roof' else 1-t)*5)/5.; im[m]=c*(1.10-.30*t[m][:,None])
    for q in range(int(base)-11,int(front-rise-curb)+3,-11): S.mul(B&(Y==q),(.80,.78,.80))
    for q in range(int(ceil)-11,int(front-curb)+3,-11): S.mul(L&(Y+z==q),(.80,.78,.80))
    if kind=='roof': S.mix(pm([(b-6,front-rise-curb),(b+far,front-rise-curb),(a+far+26,base),(a+far+2,base)])&B,'#fff3c4',.42)
    S.mul(L&(X>=a+far-1),(.72,.70,.74)); f((X>=a+far)&(X<b)&(Y==base),K); f((X>=a)&(X<a+far)&(Y+z==ceil)&(Y<ceil),K); f((X>=a+far)&(X<b)&(Y==base-1),w[5]); f((X>=a)&(X<a+far)&(Y+z==ceil-1),w[5])
    # raised rim round the opening
    t=front-curb-Y; lt=w[3]; rim=[((t>0)&(t<=rise)&(X>=a-4+3*t)&(X<a+3*t),lt),((t>rise)&(t<=rise+2)&(X>=a-4+far)&(X<b+4+far),lt),((t>0)&(t<=rise)&(X>=b+3*t)&(X<b+4+3*t),lt),(rm(a-4,front-curb,a,front),w[4]),(rm(b,front-curb,b+4,front),w[4])]
    zr=np.floor((X-b-4)/3.); out=(X>=b+4)&(X<b+4+far)&(Y+zr>=front-curb)&(Y+zr<front); A=out.copy()
    for m,_ in rim: A|=m
    f(ring(A)&~B&~L&~(slot&(Y>front)),K); f(out,w[5]); [f(m,c) for m,c in rim]; f(rim[1][0]&(t==rise+1),w[4]); return O
def lid(a,front,rise=8,curb=5,width=70):
    """The glazed lid, hinged on the left edge of the rim and thrown open. Same frame and glass as the windows."""
    p=np.array((a-4.,front-curb)); e=np.array((3.*rise+3,-rise-1.)); u=np.array((-20.,-56.)); P=lambda s,t:p+s*e+t*u; q=lambda s0,s1,t0,t1:pm([P(s0,t0),P(s1,t0),P(s1,t1),P(s0,t1)])
    A=q(0,1,0,1); side=pm([P(0,0),P(0,0)+(-4,0),P(0,1)+(-4,0),P(0,1)]); f(ring(A|side),K); f(side,'#b7a585'); f(A,'#f6ead0'); f(A&~np.roll(A,1,1),'#fffdf3'); f(A&~np.roll(A,-1,1),'#c3b28f')
    for t0,t1 in ((.08,.47),(.55,.93)):
        G=q(.17,.86,t0,t1); f(ring(G),'#5a4a44'); f(G,'#8cc6d6'); d=(X-p[0])*1.0+(Y-p[1])*.75; f(G&(np.floor(d/7)%4==0),'#c9ebef'); f(G&(np.floor(d/7)%4==1)&(np.floor(d)%7<2),'#b9e2ea'); f(G&(Y<P(.5,t1)[1]+5),'#74b3c8')
    h=P(.5,.965); f(pm([h+(-5,1),h+(5,-2),h+(5,1),h+(-5,4)]),'#d9a441')
    # the stay that holds it open
    s0,s1=P(1,.42),p+e+np.array((21,0)); f(grow(ln(*s0,*s1)),K); f(ln(*s0,*s1),'#e8b95c')
def foot(xc,lit=False):
    """Stone foot of the wall, wrapped round the corner at the same heights as the front."""
    xp=xc+6; u=X-xp; v=Y+np.floor(u/3.); q=(u>=0)&(u<60)&(v>=952)&(v<966); d=952-Y; top=(d>0)&(d<=20)&(X>=xc+3*(d-1)+1)&(X<xp+3*d)&(X>xp-1); f(ring(q|top)&(X>=xp)&~((X<xp+2)&(Y<952)),K)
    c=('#bfc9c5','#f4f6ec','#93a09f','#94a19f') if lit else ('#94a2a4','#ccd5d0','#6d7c83','#74838a'); f(q,c[0]); f(q&(v==952),c[1]); f(q&(v>=963),c[2]); f(q&(u%27==26)&(v>952)&(v<963),c[3]); f(top,'#e3e7dc' if lit else '#d3d9d0'); S.mul((X>=xp+4)&(X<xp+78)&(v>=966)&(v<974)&(Y>940),(.72,.74,.82))
def sidedoor(xc,v0=814,v1=952):
    """The shop's delivery door, set in the angled side wall. It is shut, and drawn a little softer than the wall, so it reads as scenery."""
    u=X-xc; V=Y+np.floor(u/3.); B=lambda a,b,c,d:(u>=a)&(u<b)&(V>=c)&(V<d); A=B(7,53,v0-7,v1); D=B(12,48,v0,v1); f(ring(A)&(V<v1),K); f(A,'#d9ccae'); f(A&(u<9),'#f1e6cb'); f(A&(u>=51),'#a89878'); f(A&(V<v0-5),'#f1e6cb'); f(ring(D)&(V<v1),K); f(D,'#2f7a7c'); f(D&(u<14),'#5bb3a8'); f(D&(u>=46),'#1d5558')
    G=B(18,42,v0+8,v0+38); f(ring(G),K); f(G,'#4c7f95'); d=u+(V-v0)*.6; f(G&(d%22<5),'#7fb7c9'); f(G&(np.abs(u-30)<1),'#d9ccae'); S.mul(G&(V<v0+12),(.7,.72,.8))
    for a,b in ((v0+78,v0+126),): q=B(18,42,a,b); f(q,'#27696b'); f(q&(V<a+1),'#184a4d'); f(q&(V>=b-1),'#5bb3a8'); f(q&(u<19),'#184a4d')
    P=B(18,42,v0+48,v0+66); f(ring(P),K); f(P,'#fbf0d6'); w=P&(((u-31)/7.)**2+((V-(v0+57))/3.6)**2<=1); t=P&(u>=21)&(u<26)&(np.abs(V-(v0+57))<=(26-u)*.9); f(w|t,'#3f7f93'); e=B(15,18,v0+70,v0+74); f(ring(e),K); f(e,'#ffd27a')
    S.mul(A&(V<v0+3),(.72,.72,.80)); return A
def canopy(xw,mid,reach=104,rise=14,arms=True):
    """Striped awning on an outside wall. Its cloth runs back along the wall like everything else."""
    x0,x1,y0,y1=xw+6,xw+6+reach,mid+rise//2,mid+rise//2+12; CO=(('#d9695a','#f8a58c','#9c3f3c'),('#fbf0d6','#fffdf0','#cbbfae')); w=reach/8.; z=np.floor((X-xw)/3.); S.mul((X>=xw+1)&(X<xw+52)&(Y+z>=y1)&(Y+z<y1+16)&arms,(.66,.66,.76))
    for a,b in (((x0+4,y1+34),(x1-12,y1-2)),((x0+42,y1+20),(x1+24,y1-12))) if arms else (): f(grow(ln(*a,*b,2)),K); f(ln(*a,*b,2),'#4d6d84')
    F,T,E,v,dep=block(x0,x1,y0,y1-4,rise,CO[1][0],CO[1][0],CO[0][0]); sc=np.zeros_like(F)
    for i in range(8): a=x0+i*w; q=rm(int(round(a)),y1-4,int(round(a+w)),y1)&(((X+.5-a-w/2)/(w/2))**2+((Y+.5-(y1-4))/4.4)**2<=1); sc|=q
    k=(X-x1); so=(X>=x1)&(X<x1+3*rise)&(Y+np.floor(k/3.)>=y1-4)&(Y+np.floor(k/3.)<y1)&((((k%14)-6.5)/7.)**2+((Y+np.floor(k/3.)+.5-(y1-4))/4.4)**2<=1); f(ring(sc|so)&~(F|T|E),K)
    for i in range(8):
        c=CO[i%2]; a,b=int(round(x0+i*w)),int(round(x0+(i+1)*w)); q=(F|sc)&(X>=a)&(X<b); f(q,c[0]); f(q&(X==a),c[1]); f(q&(X==b-1),c[2]); t=T&(X-3*dep>=a)&(X-3*dep<b); f(t,c[1]); f(t&(dep>rise-3),c[0])
    c=CO[1]; f(E|so,'#e9dcc0'); f(E&(v==y0),c[1]); f(so&(Y+np.floor(k/3.)>=y1-2),c[2]); f(F&(Y==y0),'#fffdf3'); f(T&(dep==1),'#ffe9d8')
