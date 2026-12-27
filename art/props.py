"""Everyday things that give a ledge its reason. They are scenery: drawn a little softer than the things the cat can use or knock off.
Every function takes the left edge and the height the thing stands on."""
from base import *
from indoor import WD
BK=dict(red=('#c9604f','#f0907a','#8a3337'),teal=('#3f8f97','#7cc4b8','#235f69'),gold=('#e8b23f','#ffe08a','#a8762a'),blue=('#4f82a8','#8fbdd4','#2f587a'),cream=('#efe2c4','#fffdf0','#b9a983'),green=('#6f8f5a','#a3c07a','#475f42'))
def soft(fn,tone,k=.80,sat=.90,sx=3,sy=2,a=.34,only=None): m=place(fn,sx,sy,a,only); Q.push(m,tone,k,sat,.72,.05); return m
def books(x,y,row,lean=None):
    for w,h,c in row: c,l,d=BK[c]; R(x-1,y-h-1,x+w+1,y,K); R(x,y-h,x+w,y,c); R(x,y-h,x+1,y,l); R(x+w-1,y-h,x+w,y,d); R(x+1,y-h+3,x+w-1,y-h+4,l); x+=w+1
    if lean: h,c=lean; c,l,d=BK[c]; m=pm([(x+4,y),(x+8,y),(x+4,y-h),(x,y-h+1)]); f(ring(m)&(Y<y),K); f(m,c); f(m&~np.roll(m,1,1),l)
def pile(x,y,row):
    for w,dx,c in row: c,l,d=BK[c]; R(x+dx-1,y-5,x+dx+w+1,y,K); R(x+dx,y-4,x+dx+w,y,c); R(x+dx,y-4,x+dx+w,y-3,l); R(x+dx+w-2,y-3,x+dx+w,y-1,'#fdf3dc'); y-=4
def photo(x,y,w=11,h=13,c='#7fb7d2',s='#6f8f5a'): m=rm(x,y-h,x+w,y); f(ring(m)&(Y<y),K); f(m,WD['m']); R(x,y-h,x+w,y-h+1,WD['h']); R(x+2,y-h+2,x+w-2,y-2,c); f(em(x+w/2.,y-2,w*.36,h*.32)&rm(x+2,y-h+2,x+w-2,y-2),s)
def jars(x,y,cs=('#d9695a','#e8b23f','#6f8f5a')):
    for c in cs: m=rm(x,y-9,x+4,y); f(ring(m)&(Y<y),K); f(m,c); R(x,y-9,x+1,y,'#fdf3dc'); R(x,y-9,x+4,y-7,'#8d6b45'); x+=5
def crock(x,y):
    for a,b,c in ((x+3,x+1,'#c08a56'),(x+6,x+7,'#a8734f'),(x+8,x+12,'#d9b27a')): f(grow(ln(a,y-10,b,y-20)),K); f(ln(a,y-10,b,y-20),c); e=em(b+.5,y-21,1.8,2.6); f(grow(e),K); f(e,c)
    m=rm(x,y-11,x+11,y); f(ring(m)&(Y<y),K); f(m,'#efe2c4'); R(x,y-11,x+2,y,'#fffdf0'); R(x+9,y-11,x+11,y,'#b9a983'); R(x,y-7,x+11,y-5,'#4f82a8')
def loaf(x,y):
    m=rm(x,y-3,x+30,y); f(ring(m)&(Y<y),K); f(m,'#c08a56'); R(x,y-3,x+30,y-2,'#e6b67e'); b=(em(x+14,y-3,10,8.5))&(Y<y-3); f(ring(b)&(Y<y-3),K); f(b,'#cf8a45'); f(b&(Y<y-9),'#ecb56c'); [f(ln(q,y-10,q+3,y-6)&b,'#fbe0ae') for q in (x+8,x+13,x+18)]
def radio(x,y):
    f(ln(x+17,y-14,x+23,y-25),K); m=rm(x,y-14,x+23,y); f(ring(m)&(Y<y),K); f(m,'#c9604f'); R(x,y-14,x+23,y-12,'#f0907a'); R(x+20,y-12,x+23,y,'#8a3337'); R(x+2,y-10,x+12,y-2,'#efe2c4'); [R(x+2,q,x+12,q+1,'#b9a983') for q in range(y-9,y-2,2)]; e=em(x+16.5,y-7,2.6); f(grow(e),'#8a3337'); f(e,'#fdf3dc'); R(x+16,y-9,x+17,y-7,K)
def suitcase(x,y):
    m=rm(x,y-15,x+28,y); f(ring(m)&(Y<y),K); f(m,'#a86a48'); R(x,y-15,x+28,y-14,'#d79a6c'); R(x,y-2,x+28,y,'#6f4430'); [R(q,y-15,q+3,y,'#e8b95c') for q in (x+5,x+20)]; R(x+11,y-9,x+17,y-6,'#ffd27a')
    for j,(c,l) in enumerate((('#6f8fb0','#a9c4dc'),('#f3efe4','#fffdf3'))): q=y-16-5*j; m=rm(x+3,q-4,x+25,q); f(ring(m)&(Y<=q),K); f(m,c); R(x+3,q-4,x+25,q-3,l); R(x+3,q-1,x+7,q,l)
def pegs(x,y):
    for i,q in enumerate((x+2,x+5,x+8,x+11)): R(q-1,y-13-(i%2)*2,q+2,y-8,K); R(q,y-12-(i%2)*2,q+1,y-8,'#f0c178')
    m=pm([(x-1,y-9),(x+16,y-9),(x+14,y),(x+1,y)]); f(ring(m)&(Y<y),K); f(m,'#c99a5c'); f(m&(((X//2)+(Y//2))%2==0),'#a67840'); f(m&(Y<y-7),'#e6c083')
def rail(x0,x1,y,h=30):
    """Low iron railing along the back of a balcony, with a trough of herbs hooked over it."""
    C=('#4d6d84','#7c9db0'); [ (R(q-1,y-h,q+3,y,K),R(q,y-h,q+2,y,C[0]),R(q,y-h,q+1,y,C[1])) for q in range(x0,x1-3,9)]; R(x0-1,y-h-1,x1+1,y-h+4,K); R(x0,y-h,x1,y-h+3,C[0]); R(x0,y-h,x1,y-h+1,C[1]); m=rm(x1-3,y-h-4,x1+1,y); f(ring(m)&(Y<y),K); f(m,C[0]); f(em(x1-.5,y-h-6,2.6),K); f(em(x1-.5,y-h-6,1.8),C[1])
def herbs(x0,x1,y,seed=5):
    m=rm(x0,y-11,x1,y); f(ring(m),K); f(m,'#a9583f'); R(x0,y-11,x1,y-9,'#e08d66'); R(x0,y-2,x1,y,'#7a3f36'); foliage([(q,y-15,6.5) for q in range(x0+4,x1-1,8)],.12,seed); r=random.Random(seed)
    for _ in range(5): q=r.randint(x0+2,x1-3); f(em(q,y-r.randint(15,21),1.6),r.choice(('#d8b4e6','#fff3d3')))
def brackets(x0,x1,y):
    """What holds the breakable shelf up. One screw has come out, so the right one hangs crooked."""
    R(x0-1,y,x0+3,y+12,K); R(x0,y,x0+2,y+11,'#8d9aa0'); f(ln(x0+1,y+9,x0+8,y+2,2),K); f(ln(x0+1,y+8,x0+7,y+2),'#8d9aa0')
    m=pm([(x1,y+1),(x1+2,y),(x1+6,y+10),(x1+4,y+11)]); f(ring(m),K); f(m,'#8d9aa0'); R(x1+1,y+1,x1+2,y+2,'#e8eeea'); f(em(x1-4,y+2,.9),'#5a5876')
