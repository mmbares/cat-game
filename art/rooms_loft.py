from base import *
from indoor import grain
def loft():
    """Loft floor. It runs into the right wall, so its right end follows the slope of that wall."""
    x0,x1,y=509,649,146; dep=y-Y; T=(dep>0)&(dep<=6)&(X>=x0-3*dep)&(X<x1-3*dep); u=x0-1-X; v=Y+np.floor(u/3.); E=(u>=0)&(u<18)&(v>=y)&(v<y+14); F=rm(x0,y,x1,y+14); f(ring(T|E|F)&~((X>=x1)&(Y>=y)),K); f(F,'#a8734f'); R(x0,y,x1,y+1,'#f9dcae'); R(x0,y+12,x1,y+14,'#6f4836'); grain(x0+3,y+4,x1-4,y+11,22,('#7d5139','#c99468'),7); f(T,'#e2b180')
    for x in range(x0+14,x1,23): f(T&(np.abs(X-x+3*(dep-1))<=1),'#b98350')
    f(E,'#875838'); f(E&(v==y),'#d9a878'); f(E&(v>=y+12),'#553829')
