"""Third pass. No painted markers: usable things have depth and a sunlit top in their own material, scenery is flat to the wall."""
import numpy as np, cv2, math, random
import scene as S, indoor as N, clear as Q
from scene import im, rm, pm, em, f, R, hx, grow, ring, shrink, ln, K, X, Y, foliage, crate
from clear import solo, place, KEY
P=[.58,.92,.58,.86]
def flush(x0,y0,x1,y1,w=22,c='#93a3a6',l=None,d=None,seed=0,joint=None):
    """Stone set level with the wall: no lip, no shadow, nothing to stand on."""
    r=random.Random(seed); R(x0,y0,x1,y1,c); g=hx(c); x=x0+r.randint(8,w)
    while x<x1-6: im[rm(x,y0,x+1,y1)]=g*.84; x+=w+r.randint(-4,5)
def shelf(x0,x1,y,h,dep,top,hi,face,low,skew=None,seed=0,step=0):
    """A ledge with thickness. One viewing direction for everything: depth runs up and to the left, 3 across for 1 up,
    so you see the top, the front and the left end. x0..x1 is where the cat stands, halfway back (or the front edge if skew=0)."""
    q=0 if skew==0 else int(round(1.5*dep)); x0+=q; x1+=q; d=y-Y; T=(d>0)&(d<=dep)&(X>=x0-3*d)&(X<x1-3*d); F=rm(x0,y,x1,y+h); u=x0-1-X; V=Y+np.floor(u/3.); E=(u>=0)&(u<3*dep)&(V>=y)&(V<y+h); f(ring(T|F|E),K); f(T,top); f(E,hx(face)*.72+hx(low)*.18); f(E&(V==y),hx(hi)*.85); f(E&(V>=y+h-1),low); f(F,face); R(x0,y,x1,y+1,hi); R(x0,y+h-1,x1,y+h,low)
    if step:
        r=random.Random(seed); x=x0+r.randint(8,step)
        while x<x1-5: im[rm(x,y+1,x+1,y+h)]=hx(low); f(T&(np.abs(X-x+3*(d-1))<=1),hi if seed%2 else face); x+=step+r.randint(-4,4)
STONE=('#d9ddd0','#eef0e4','#a9b5b4','#5f7378')
def sill(x0,x1,y): shelf(x0,x1,y,5,4,*STONE,skew=3,seed=x0,step=24)
def crate3(x,y,w,h):
    crate(x,y,w,h); d=5; T=pm([(x,y),(x+w,y),(x+w+d,y-d),(x+d,y-d)]); E=pm([(x+w,y),(x+w+d,y-d),(x+w+d,y+h-d),(x+w,y+h)]); f(ring(T|E)&~rm(x,y,x+w,y+h),K); f(T,'#e6b67e'); f(E,'#85573a')
    for q in (1,2): f(ln(x+w*q//3,y-1,x+w*q//3+d,y-d)&T,'#bd8752')
    for q in (1,2): a=y+h*q//3; f(ln(x+w,a,x+w+d,a-d)&E,'#5c3a28')
    f(ln(x+d,y-d,x+w+d-1,y-d)&T,'#f4d09c'); R(x,y,x+w,y+1,'#f6d3a0')
def post(x,y,foot=300):
    """Square fence post, about two paws wide on top."""
    R(x-1,y,x+10,foot,K); R(x,y,x+9,foot,'#8a604a'); R(x,y,x+2,foot,'#b48667'); R(x+7,y,x+9,foot,'#5c3e35'); [R(x+4,q,x+5,q+9,'#6e4b3d') for q in range(y+10,foot-10,19)]
    shelf(x-2,x+10,y-3,4,3,'#e0b080','#f3cb92','#a87752','#6a4637',skew=2)
def aircon():
    x0,y0,x1,y1=172,122,204,142; m=rm(x0,y0,x1,y1); f(ring(m),K); f(m,'#a9b9bd'); R(x0,y1-3,x1,y1,'#64787f'); e=em(184,131.5,8); f(grow(e),K); f(e,'#5b7079'); f(e&~em(184,131.5,5.6),'#7d9094'); f(em(184,131.5,2),'#c4cfcc'); [R(178,q,190,q+1,'#41535a') for q in range(125,139,3)]; [R(195,q,201,q+1,'#5f7378') for q in (126,129,132,135)]
    T=pm([(x0,y0),(x1,y0),(x1+5,y0-5),(x0+5,y0-5)]); E=pm([(x1,y0),(x1+5,y0-5),(x1+5,y1-5),(x1,y1)]); f(ring(T|E)&~m,K); f(T,'#dfe8e6'); f(E,'#5f7378'); R(x0,y0,x1,y0+1,'#f4f8f4'); R(174,143,177,149,K); R(199,143,202,149,K)
def chalkboard():
    m=pm([(182,276),(199,276),(202,306),(179,306)]); f(ring(m),K); f(m,'#8d5637'); f(pm([(182,276),(184,276),(181,306),(179,306)]),'#c08a56'); n=pm([(184,280),(197,280),(199.4,302),(181.6,302)]); f(n,'#24373f'); f(em(191,288,4,2.2)&n,'#ffe9b8'); f(pm([(187.6,288),(184,285.4),(184,290.6)]),'#ffe9b8'); [R(a,y,b,y+1,'#9cc0bd') for y,a,b in ((293,185,196),(296,186,194),(299,185,192))]
    shelf(181,200,276,4,3,'#dba870','#f3cb92','#a56f47','#6a4631',skew=2)
LX,LY=366,187        # top of the lantern
def lamp_post():
    x,o=LX,LY-151; P_=('#2b4257','#4d6d84','#1a2a39')
    for a,b,c,d in ((x-7,304,x+8,317),(x-5,284,x+6,304),(x-2,196+o,x+3,284)): f(ring(rm(a,b,c,d)),K); R(a,b,c,d,P_[0]); R(a+1,b,a+2+(c-a>8),d,P_[1]); R(c-2,b,c,d,P_[2]); R(a,b,c,b+1,'#7c9db0')
    m=rm(x-2,288,x+3,299); f(m,'#6fa9c4'); f(ring(m),P_[2]); R(x-2,288,x,292,'#bfe0e6'); R(x-3,262,x+4,265,P_[1]); R(x-3,264,x+4,265,P_[2])
    m=rm(x-12,199+o,x+13,201+o); f(ring(m),K); f(m,P_[0]); R(x-12,199+o,x+13,200+o,'#6d8fa6')
    for q in (x-12,x+12): e=em(q+.5,200+o,2.6); f(grow(e),K); f(e,'#c98f35'); R(q-1,198+o,q,199+o,'#ffe08a')
    f(ring(rm(x-4,190+o,x+5,196+o)),K); R(x-4,190+o,x+5,196+o,P_[0]); R(x-4,190+o,x+5,191+o,P_[1])
    g=pm([(x-9,168+o),(x+10,168+o),(x+6,190+o),(x-5,190+o)]); f(ring(g),K); f(g,'#c98a55'); f(em(x+.5,179+o,6,8)&g,'#eab06c'); f(em(x+.5,178+o,3.4,5),'#ffe3a0'); R(x-1,175+o,x+2,179+o,'#fffbe6'); f(g&(X<x-5+(Y-168-o)*.18),'#e9c48f'); f(g&(X>x+6-(Y-168-o)*.18),'#8a5a42')
    for q in (x-3,x+3): f(ln(q,168+o,q,190+o)&g,P_[0])
    t=pm([(x-12,168+o),(x-6,158+o),(x+7,158+o),(x+13,168+o)]); f(ring(t),K); f(t,P_[0]); f(t&(Y>165+o),P_[1]); f(t&(X<x-2)&(Y<=165+o),P_[1]); R(x-12,167+o,x+13,168+o,'#9fbccb'); f(ring(rm(x-3,154+o,x+4,158+o)),K); R(x-3,154+o,x+4,158+o,P_[0]); R(x-3,154+o,x-1,158+o,P_[1])
    # rounded iron vent cap, same metal as the rest of the lamp; the cat stands on its small flat crown
    c=151+o; m=rm(x-3,c-2,x+4,c-1)|rm(x-4,c-1,x+5,c)|rm(x-5,c,x+6,c+2); f(ring(m),K); f(m,P_[0]); R(x-5,c+1,x+6,c+2,P_[2]); R(x-4,c-1,x+2,c,P_[1]); R(x-5,c,x-2,c+1,P_[1]); R(x-3,c-2,x+4,c-1,'#7c9db0'); R(x-2,c-2,x+1,c-1,'#a9c4d0')
def street():
    old=(S.slabs,S.drop,S.sash); S.slabs=flush; S.drop=lambda *a,**k:None; S.sash=lambda *a,**k:old[2](*a,**{**k,'lint':False})
    S.back(); S.trunk(); foliage([(300,168,34),(332,140,38),(364,166,32),(318,196,34),(350,200,34),(284,196,24),(382,196,22)]); S.slabs,S.drop=old[:2]; S.ground(); g=im.copy(); S.slabs=flush; S.drop=lambda *a,**k:None
    S.shop(); R(0,51,214,52,'#7d8e92'); S.house(); S.fence(); foliage([(222,300,9),(236,303,7),(350,302,8),(388,300,10),(400,303,8)],.10,51,lo=0,hi=6); S.washing(); S.props(); S.slabs,S.drop,S.sash=old
    walk=(Y>=304)&(Y<336)&(np.abs(im-g).sum(-1)<1); Q.push(~walk,'#8b9fa6',P[0],P[1]); Q.push(rm(0,336,640,360),'#5f7682',.75,.92,tint=0); W=rm(0,0,640,304)
    L={'stand':np.zeros_like(W),'tiny':np.zeros_like(W)}
    def add(fn,kind='stand',sx=4,sy=4,a=.42,only=W): L[kind]|=place(fn,sx,sy,a,only)
    for x0,x1,y in ((33,81,149),(431,469,169),(503,541,169)): add(lambda:sill(x0,x1,y),sx=3,sy=5)
    add(lambda:shelf(404,640,197,6,4,*STONE,skew=3,seed=27,step=34),sx=0,sy=5); add(lambda:shelf(570,640,212,10,5,*STONE,skew=4,seed=33,step=30),sx=0,sy=7)
    add(aircon,sx=4,sy=6); add(lambda:S.awning(2,204,216,236),sx=0,sy=6); add(lambda:post(322,227),'tiny'); add(lambda:post(388,227),'tiny')
    add(lambda:(crate3(232,274,32,28),crate3(268,272,34,30),crate3(262,243,32,29)),sx=6,sy=3,a=.5); add(chalkboard,'tiny',sx=5,sy=2)
    S.mul(pm([(360,317),(374,317),(396,322),(380,322)]),(.62,.64,.76)); L['tiny']|=place(lamp_post,3,2,.35,rm(0,0,640,300))
    S.goal(); return L
# ------------------------------------------------------------------ living room
WOOD=('#e2b180','#f6d3a0','#a8734f','#6a4431')
def bench():
    for x in (107,160): N.box3(x,262,x+6,302,'#9b6a4a','#c08a60','#6f4836')
    shelf(103,168,255,8,5,*WOOD,seed=5,step=0); N.grain(106,257,164,262,7,('#8a5c42','#c4926a'),4)
def chair():
    N.CUSHION[0]=False; N.armchair(); N.CUSHION[0]=True; B=(im[...,0]!=255)|(im[...,2]!=255)
    m=pm([(291,212),(299,210.4),(325,210.4),(333,212),(329,216),(295,216)]); f(m,'#f6a08a'); f(m&(Y>=214),'#e67c68')                 # light along the back
    m=pm([(291,264),(335,264),(332,258),(294,258)]); f(m,'#f09880'); f(m&(Y<259),'#c9604f'); R(291,264,335,265,'#ffc0a8')             # seat, seen from slightly above
    f(em(343,250,6.6,2.4)&(Y<251),'#f09880')
def window_seat():
    Q.seat(); T=pm([(376,228),(504,228),(509,223),(381,223)]); f(ring(T)&(Y<228),K); f(T,'#fbf0d4')
    for x in range(378,504,12): f(pm([(x,228),(x+6,228),(x+11,223),(x+5,223)]),'#f08c78')
    R(376,228,504,229,'#fff3da'); [R(x,228,x+6,229,'#ffb09c') for x in range(378,504,12)]
def loft_floor():
    N.box3(500,146,642,160,'#a8734f','#f6d3a0','#6f4836'); N.grain(503,150,638,157,22,('#7d5139','#c99468'),7); T=pm([(500,146),(640,146),(640,140),(518,140)]); f(ring(T)&(Y<146),K); f(T,'#e2b180')
    for x in range(520,640,23): f(ln(x,145,x+15,140)&T,'#b98350')
    R(500,146,640,147,'#f9dcae')
def newel():
    """Rail post at the loft edge. The cap is two paws wide."""
    R(502,121,513,144,K); R(503,121,512,144,'#a8734f'); R(503,121,505,144,'#d29c70'); R(510,121,512,144,'#6f4836'); R(505,128,510,138,'#8d5c40'); shelf(500,513,117,4,3,'#ecc090','#fbdcb0','#b98058','#6a4431',skew=2)
def pouffe():
    Q.stool(); e=em(582,294.4,17,3.6); f(ring(e)&(Y<295),K); f(e,'#f6a08a'); f(e&(Y>296),'#ffc0a8')
def hot_plate():
    m=rm(194,216,256,223); f(ring(m),K); f(m,'#8d2f2c'); R(194,216,256,218,'#ff6a3d'); R(206,216,244,217,'#ffc46b'); R(194,221,256,223,'#4a1f26')
def room(save_fx=False):
    d,b=N.drop,N.slabs; N.drop=lambda *a,**k:None; N.OPT.update(hats=False,pot=False,ladder=False); N.SKIP.update({(13,126,105,134),(108,150,166,155),(103,254,170,262),(N.WX0-14,60,N.WX1+14,68),(500,146,642,160)})
    N.shell(); N.rug(); N.front_door(); N.coats(); N.stove(); N.hanging_plant(); N.window(); N.drapes(); N.floor_lamp(); N.loft(); N.sunbeam(); N.bits(); N.drop=d; N.OPT.update(hats=True,pot=True,ladder=True); N.SKIP.clear()
    fl=rm(0,296,640,360); Q.P[2:]=P[2:]
    if save_fx: Q.fx()
    Q.push(~fl,'#5d7c82',P[2],P[3],.86); Q.push(fl,'#83624c',.75,.95,.9,0); Q.push(em(258,327,133,17.5)&fl,'#7d6a58',.70,.84,.95,0)
    L={k:np.zeros_like(fl) for k in ('stand','tiny','climb','hot')}
    def add(fn,kind='stand',sx=5,sy=3,a=.48,only=~fl): L[kind]|=place(fn,sx,sy,a,only)
    add(bench); add(lambda:shelf(176,275,129,8,5,*WOOD,seed=9),sx=2,sy=6); add(chair); add(window_seat); add(Q.climb_curtain,'climb',4,2,.45,rm(504,60,512,212)); add(loft_floor,sx=0,sy=6); add(newel,'tiny',sx=3,sy=1); add(pouffe,sx=4,sy=2,a=.35,only=None); N.halo(); return L
if __name__=='__main__':
    import cat as C
    a=street(); np.save('street3.npy',np.clip(im,0,255).astype(np.uint8)); np.savez('street3_lay.npz',**a); S.paste(C.rgba(C.box(False)),574,214); S.paste(C.rgba(C.perch(0)),330,206); S.save('t_h1.png',3)
    a=room(True); np.save('indoor3.npy',np.clip(im,0,255).astype(np.uint8)); np.savez('indoor3_lay.npz',**a); import shutil; shutil.copy('indoor2_fx.npz','indoor3_fx.npz'); S.paste(C.rgba(C.box(False)),549,146); S.paste(np.load('vac.npy')[1],180,325); S.paste(C.rgba(C.perch(1)),480,121); S.save('t_h2.png',3)
