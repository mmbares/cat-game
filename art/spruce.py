"""One broad old spruce: a thick tree that the cat can't move through. Tiers of drooping boughs lie like shingles from the lawn up, so no trunk and no gap shows.
In a level: import spruce, then  m = spruce.tree(cx, top, ground, wide)  paints it and returns the pixels it covers, so they can also go on the layer over the cat.
cx: middle, top: y of the tip, ground: y where the lawn is cut off at the front, wide: how far the lowest boughs reach to each side, tiers: about one for every 34 of height."""
from base import *
W,H,LX=S.W,S.H,S.LX
NEEDLES=['#0e2a2e','#14393a','#1d4c46','#2a6252','#3d7a5c','#5a9468','#85b27a','#b5cf93']; LINE='#17353a'; GRASS=('#97c267','#7fae58','#a9d076','#6f9f50')
rgb=lambda c: tuple(int(c[i:i+2],16) for i in (1,3,5))
def tree(cx,top,ground,wide=92,tiers=None,seed=4,pal=NEEDLES):
    r=random.Random(seed); bot=ground+8; tiers=tiers or max(6,round((bot-top)/34)); buf=np.zeros((H,W,3),np.uint8); al=np.zeros((H,W),np.uint8)
    def stroke(x0,y0,x1,y1,c):
        p,q=(int(round(x0+LX)),int(round(y0))),(int(round(x1+LX)),int(round(y1))); cv2.line(buf,p,q,rgb(c)); cv2.line(al,p,q,255)
    def bough(x,y,rx,ry,light,out):
        """the end of one bough: round on top in the light, needles hanging down and outward, dark beneath"""
        for d,c in ((4,0),(0,1)):
            for a,v in ((buf,rgb(pal[c])),(al,255)): cv2.ellipse(a,(int(x+LX),int(y+d)),(int(rx),int(ry)),0,0,360,v,-1)
        for u,v in sorted([(r.uniform(-1,1),r.uniform(-1,1)) for _ in range(int(rx*ry*.62))],key=lambda q:-q[1]):
            if u*u+v*v>1: continue
            c=int(max(0,min(7,light-v*2.5-u*.7+r.uniform(-.8,.8)))); l=r.uniform(4,7); g=math.pi/2-out*.75-u*.55+r.uniform(-.25,.25); a,b=x+u*rx,y+v*ry-2; stroke(a,b,a+math.cos(g)*l,b+math.sin(g)*l,pal[c])
    S.mul(em(cx+10,ground+3,wide*.98,7)&(Y>=ground-14)&(Y<ground+10),(.58,.64,.60))
    core=np.int32([(cx+LX,top+20),(cx+LX+wide*.8,bot-14),(cx+LX-wide*.8,bot-14)]); cv2.fillPoly(buf,[core],rgb(pal[0])); cv2.fillPoly(al,[core],255)
    for k in range(tiers-1,-1,-1):
        t=k/(tiers-1); y=top+16+(bot-42-top)*t**1.12; hw=5+(wide-5)*t**.72*r.uniform(.95,1.04); s=8+15*t**.6; n=max(1,int(round(hw/(s*.62))))
        if k>=tiers-3:          # extra boughs at both ends low down, so the cat can't be seen through a gap there
            e=random.Random(seed+k); [bough(cx+q*hw*.93,y+s*e.uniform(1.15,1.3),s*.95,s*.85,3.2-q,q) for q in (-1,1)]
        for a in sorted([max(-1,min(1,(q+(.5 if k%2 else 0))/n)) for q in range(-n,n+1)],key=lambda a:-abs(a)+r.uniform(-.3,.3)):
            x=cx+a*hw+r.uniform(-2,2); bough(x,y+abs(a)**1.6*s*.8+r.uniform(-.5,.42)*s,s*r.uniform(.85,1.05),s*r.uniform(.72,.9),3.7-a*1.1+r.uniform(-.4,.4),a)
    for q in range(26): a=r.uniform(-1,1); stroke(cx,top+q*.7-4,cx+a*(2+q*.28),top+q*.7+3,pal[4 if a<0 else 2])
    m=(al>0)&(Y<bot); im[m]=buf[m]; o=ring(m)&(Y<ground+6)&~m; f(o,LINE); g=np.zeros((H,W),bool); r=random.Random(3)
    for x in range(int(cx-wide),int(cx+wide),3):
        if r.random()<.65: h=r.randint(2,6); q=rm(x,ground+7-h,x+1,bot); f(q,r.choice(GRASS)); g|=q
    return m|o|g
