"""Furniture as real shapes. Describe a thing once, in three dimensions, and this works out what is in front of what.
x runs to the right along the front, d runs back into the room (0 is the front), h is the height above the floor, all in pixels.
Everything is seen the same way as the rest of the game: depth runs up and to the left, 3 across for 1 up.
A shape is a function (x, z, h) -> distance, below zero inside. z is d times DEEP, so that round things are round in depth too."""
import numpy as np, scene as S
from scene import X, Y, f, ring, hx, im
DEEP=5.
def box(x0,x1,d0,d1,h0,h1,r=1.):
    a,b,c=(x0+x1)/2.,(d0+d1)/2.*DEEP,(h0+h1)/2.; p,q,s=(x1-x0)/2.-r,max((d1-d0)/2.*DEEP-r,.1),(h1-h0)/2.-r
    def g(x,z,h): u,v,w=np.abs(x-a)-p,np.abs(z-b)-q,np.abs(h-c)-s; return np.sqrt(np.maximum(u,0)**2+np.maximum(v,0)**2+np.maximum(w,0)**2)+np.minimum(np.maximum(u,np.maximum(v,w)),0)-r
    return g
def roll(cx,ch,r,d0,d1,e=1.2):
    """A round bar that runs from front to back, like the arm of a couch."""
    a,b=(d0+d1)/2.*DEEP,(d1-d0)/2.*DEEP-e
    def g(x,z,h): u,v=np.hypot(x-cx,h-ch)-r+e,np.abs(z-a)-b; return np.sqrt(np.maximum(u,0)**2+np.maximum(v,0)**2)+np.minimum(np.maximum(u,v),0)-e
    return g
def look(parts,y0,x0,x1,top,deep,step=.08):
    """Look along the view line of every pixel until something is in the way. parts: [(name, shape)]. y0: where the floor meets the front.
    Gives masks by name, the point that was hit (x, d, h) and the way its surface faces (nx, nz, nh)."""
    H,W=X.shape; z_=(slice(max(0,int(y0-top-deep-4)),int(y0+3)),slice(int(x0-3*deep-4)+S.LX,int(x1+5)+S.LX)); px,py=X[z_]+.5,Y[z_]+.5; pid=np.full(px.shape,-1); D=np.full(px.shape,99.,np.float32)
    for d in np.arange(-.6,deep+.6,step):
        o=pid<0
        if not o.any(): break
        x,h=px[o]+3*d,y0-py[o]-d; v=np.stack([g(x,np.full(x.shape,d*DEEP),h) for _,g in parts]); k=v.argmin(0); hit=v.min(0)<0; a,b=np.where(o); pid[a[hit],b[hit]]=k[hit]; D[a[hit],b[hit]]=d
    x,h,z=px+3*D,y0-py-D,D*DEEP; N=np.zeros((3,)+px.shape); e=.7
    for k,(_,g) in enumerate(parts):
        m=pid==k
        if m.any(): q=(x[m],z[m],h[m]); n=np.stack([g(q[0]+e,q[1],q[2])-g(q[0]-e,q[1],q[2]),g(q[0],q[1]+e,q[2])-g(q[0],q[1]-e,q[2]),g(q[0],q[1],q[2]+e)-g(q[0],q[1],q[2]-e)]); N[:,m]=n/np.maximum(np.sqrt((n**2).sum(0)),1e-6)
    full=lambda a,v: (lambda o:(o.__setitem__(z_,a),o)[1])(np.full((H,W),v,np.float32))
    P=full(pid,-1); return dict(part={n:P==k for k,(n,_) in enumerate(parts)},id=P,all=P>=0,x=full(x,0),d=full(D,99),h=full(h,0),n=[full(n,0) for n in N])
def tone(v,top=4.3,front=2.45,left=.75,right=1.3,under=0.):
    """How light a surface is by the way it faces: tops catch the light, the left side is in shade."""
    a,b,c=v['n']; return top*np.maximum(c,0)**2+under*np.minimum(c,0)**2+front*b**2+left*np.minimum(a,0)**2+right*np.maximum(a,0)**2
def paint(m,t,pal):
    i=np.clip(np.floor(t+.5).astype(int),0,len(pal)-1); [f(m&(i==k),c) for k,c in enumerate(pal)]
def seams(v,c,gap=1.1):
    """A darker line where one part meets another, or where the shape steps back. It is drawn on the part behind."""
    D,P,m=v['d'],v['id'],np.zeros(X.shape,bool)
    for s,a in ((1,0),(-1,0),(1,1),(-1,1)): q=np.roll(D,s,a); m|=v['all']&(q<90)&((D-q>gap)|((np.roll(P,s,a)!=P)&(D>q+.001)))
    f(m,c); return m
