"""Readable versions of both levels. Scenery is drawn first and pushed back; only usable things are drawn on top at full strength."""
import numpy as np, cv2, math, random
import scene as S, indoor as N
from scene import im, rm, pm, em, f, R, hx, grow, ring, shrink, K, X, Y, noise, slabs, crate, foliage
KEY=np.array((255,0,255),np.float32)
P=[.56,.88,.54,.80]      # contrast and color kept: street, then living room
def solo(fn):
    """What a drawing function covers, ignoring its shadows and glows."""
    keep=im.copy(); old={}
    for M in (S,N):
        for n in ('mul','mix','drop'):
            if hasattr(M,n): old[(M,n)]=getattr(M,n); setattr(M,n,lambda *a,**k:None)
    im[:]=KEY; fn(); m=(np.abs(im-KEY).sum(-1)>1); out=im.copy(); im[:]=keep
    for (M,n),v in old.items(): setattr(M,n,v)
    return m,out
def push(mask,tone,k,sat,edge=.80,tint=.10):
    """Soften outlines to their own color, then lower contrast and color strength toward one tone."""
    a=np.clip(im,0,255).astype(np.uint8); lum=a@np.array((.299,.587,.114)); d=(lum<46).astype(np.uint8); thick=cv2.dilate(cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),np.ones((3,3),np.uint8)); d=d&(thick==0); e=(d>0)&mask
    q=cv2.inpaint(a,d,2,cv2.INPAINT_TELEA).astype(np.float32); b=im.copy(); b[e]=q[e]*edge
    g=(b@np.array((.299,.587,.114),np.float32))[...,None]; t=float(hx(tone)@np.array((.299,.587,.114),np.float32))
    b=(b-g)*sat+t+(g-t)*k; b=b*(1-tint)+hx(tone)*tint; im[mask]=np.clip(b,0,255)[mask]      # values flattened, hue kept
def place(fn,sx=4,sy=4,a=.40,only=None):
    m,o=solo(fn); s=np.roll(m,(sy,sx),(0,1))&~m; s[:sy]=False; s[:,:sx]=False
    if only is not None: s&=only
    im[s]=im[s]*(1-a+a*np.array((.42,.46,.62),np.float32)); im[m]=o[m]; return m
def cap(x0,x1,y,inset=0):
    """The one ledge marker used everywhere: a bright cream lip with a warm line under it."""
    R(x0,y-1,x1,y,K); R(x0+inset,y,x1-inset,y+3,'#fff8dc'); R(x0,y+3,x1,y+4,'#f2c66d'); R(x0,y+4,x1,y+5,'#7a4f35')
# ------------------------------------------------------------------ street
def street():
    S.back(); S.trunk(); foliage([(300,168,34),(332,140,38),(364,166,32),(318,196,34),(350,200,34),(284,196,24),(382,196,22)]); S.ground(); g=im.copy()
    S.shop(); S.house(); S.fence(); foliage([(222,300,9),(236,303,7),(350,302,8),(388,300,10),(400,303,8)],.10,51,lo=0,hi=6); S.washing(); S.props()
    walk=(Y>=304)&(Y<336)&(np.abs(im-g).sum(-1)<1)
    push(~walk,'#8b9fa6',P[0],P[1]); push(rm(0,336,640,360),'#5f7682',.7,.9,tint=0)
    lay={}
    lay['stand']=place(lambda:(crate(268,272,34,30),crate(262,243,32,29),crate(232,274,32,28)),5,3,.5,rm(0,0,640,304))
    lay['stand']|=place(lambda:slabs(404,196,640,203,34,seed=26),0,5,.5); lay['stand']|=place(lambda:slabs(570,212,640,222,30,c='#9fb0b1',l='#eef3e6',d='#5f7378',seed=33),0,6,.5)
    S.mul(pm([(360,317),(374,317),(396,322),(380,322)]),(.62,.64,.76)); place(S.lamp,3,2,.35,rm(0,0,640,300)); lay['stand']|=rm(350,199,383,205)
    for x0,x1,y in ((262,294,243),(232,262,274),(294,302,272),(351,382,200),(404,570,196),(570,640,212)): cap(x0,x1,y)
    im[rm(404,204,570,208)]*=np.array((.62,.62,.72),np.float32); S.goal(); return lay
# ------------------------------------------------------------------ living room
def armchair():
    N.CUSHION[0]=False; N.armchair(); N.CUSHION[0]=True
def seat():
    m=rm(380,238,500,300); f(ring(m),K); f(m,'#2f8f8f'); R(380,238,382,300,'#6cc9bd'); R(497,238,500,300,'#1a5059'); R(380,238,500,243,'#1a5059')
    for x in (386,443): N.box3(x,248,x+51,290,'#2a7b7f','#6cc9bd','#184753'); n=rm(x+4,252,x+47,286); f(n,'#349292'); f(ring(n),'#1a5059'); e=em(x+25.5,262,2.6); f(grow(e),K); f(e,'#ffd27a')
    m=rm(376,228,504,238); f(ring(m),K); f(m,'#f1e2c0'); [R(x,228,x+6,238,'#e0705f') for x in range(378,504,12)]; R(376,235,504,238,'#b9574f')
def climb_curtain():      # hem stops just above the window seat
    N.curtain(484,506,5,True); im[rm(478,226,514,240)]=KEY; R(484,221,506,223,'#f0c178'); R(483,225,507,226,K)
def beam():
    N.box3(500,146,642,160,'#a8734f','#e9b985','#6f4836'); N.grain(503,150,638,157,22,('#7d5139','#c99468'),7)
def lace():      # cream cloth over the chair back: the ledge marker in its natural form
    m=pm([(291,212),(301,209),(324,209),(334,212),(333,222),(328,226),(323,222),(318,226),(313,222),(308,226),(303,222),(298,226),(293,222)]); f(ring(m)&(Y>=212),N.RED['x']); f(ring(m)&(Y<214),K); f(m,'#fff8dc'); f(m&(Y==211),'#f2c66d'); f(m&(Y>219),'#f2dcae'); [R(x,217,x+1,218,'#d9b98a') for x in range(296,332,5)]
def stool():
    m=N.fillsm([(562,308),(561,297),(568,292),(596,292),(603,297),(602,308),(594,313),(570,313)]); f(ring(m),K); f(m,'#d9695a'); f(m&(X<567),'#f0907a'); f(m&(X>597),'#a3433f')
    for q in range(566,600,5): f(m&(np.abs(X-q-((Y//2)%2))<1)&(Y>297),'#a3433f')
def fx():
    """Fire and fish, faded exactly like the scenery around them."""
    keep=im.copy(); fl=[]; tk=[]; z=rm(190,210,620,280)
    for k in range(6): im[:]=keep; N.flames(k); push(z,'#5d7c82',P[2],P[3],.86); fl.append(np.clip(im[236:268,206:244],0,255).astype(np.uint8))
    for p in range(24): im[:]=keep; N.tank(p); push(z,'#5d7c82',P[2],P[3],.86); tk.append(np.clip(im[220:259,550:614],0,255).astype(np.uint8))
    im[:]=keep; np.savez('indoor2_fx.npz',fl=np.array(fl),tk=np.array(tk))
def room(save_fx=False):
    N.shell(); N.rug(); N.front_door(); N.coats(); N.stove(); N.hanging_plant(); N.window(); N.drapes(); N.floor_lamp(); N.loft(); N.sunbeam(); N.bits()
    fl=rm(0,296,640,360)
    if save_fx: fx()
    push(~fl,'#5d7c82',P[2],P[3],.86); push(fl,'#83624c',.70,.92,.9,0); push(em(258,327,133,17.5)&fl,'#7d6a58',.62,.72,.95,0)
    lay={'stand':place(armchair,5,3,.5,~fl)}; lay['stand']|=place(seat,5,3,.5,~fl); lay['climb']=place(climb_curtain,4,2,.45,rm(504,60,512,212)); lay['stand']|=place(beam,0,6,.5)
    lay['stand']|=place(stool,5,3,.4); lace(); cap(291,335,262); cap(376,504,228); cap(500,640,146); cap(568,597,292); N.halo(); return lay
if __name__=='__main__':
    V=[N.vacuum_sprite(0),N.vacuum_sprite(1)]; np.save('vac.npy',np.array(V))
    a=street(); np.save('street2.npy',np.clip(im,0,255).astype(np.uint8)); np.savez('street2_lay.npz',**a); a=room(True); np.save('indoor2.npy',np.clip(im,0,255).astype(np.uint8)); np.savez('indoor2_lay.npz',**a)
