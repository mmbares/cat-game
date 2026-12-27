import numpy as np, cv2, math, random
import scene as S, clear as Q, honest as Hn
from scene import im, rm, pm, em, f, R, hx, grow, ring, shrink, ln, K, X, Y, foliage, noise, origin
from clear import place
from honest import shelf, sill, crate3, flush, STONE, WOOD
CORAL=(('#d9695a','#f8a58c','#9c3f3c'),('#fbf0d6','#fffdf0','#cbbfae'))
def sisal(x,y0,y1,knot=True):
    """Climbing rope: the same scratchy sisal as a scratching post."""
    m=rm(x-3,y0,x+4,y1); f(ring(m),K); f(m,'#d9b27a'); f(m&((X+Y)%5==0),'#a67c48'); f(m&((X+Y)%5==1),'#f3d9a4')
    for y in range(y0+16,y1-8,26): [f(ln(x-5+q*3,y,x-7+q*3,y+6),'#fff6dc') for q in range(3)]
    if knot: e=em(x+.5,y1,5.4,5); f(grow(e),K); f(e,'#d9b27a'); f(e&((X+Y)%4==0),'#a67c48'); f(em(x-1,y1-2,2,1.6),'#f3d9a4')
