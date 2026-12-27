"""The kitchen on the fish shop's top floor. Same tools and light as the living room."""
from base import *
import indoor as N
from indoor import box3, grain, WD
def shell():
    r=random.Random(5); R(0,0,640,360,'#ecd6a2'); W1=rm(0,28,640,176); f(W1&((X//12)%2==0),'#e7cf98')
    for y in range(44,170,20):
        for x in range(10+(12 if (y//20)%2 else 0),640,24): R(x-1,y,x+2,y+1,'#f5e6bd'); R(x,y-1,x+1,y+2,'#f5e6bd')
    R(0,0,640,20,'#5b4034'); [R(0,y,640,y+1,'#48312a') for y in (6,13)]
    for x in range(-14,640,58): box3(x,4,x+18,21,'#8a604a','#b98a66','#553a30'); grain(x+3,7,x+14,18,3,('#6f4836','#a87a5a'),x)
    m=rm(0,21,640,29); f(ring(m),K); f(m,'#efe2c4'); R(0,21,640,22,'#fffdf0'); R(0,25,640,26,'#cdbd9e'); R(0,28,640,29,'#b09f84'); S.mul(rm(0,30,640,37),(.70,.70,.80))
    # white tiles, then green panelling
    R(0,176,640,232,'#dfe8dc'); R(0,175,640,176,K); R(0,176,640,180,'#7fb0a0'); R(0,176,640,177,'#b7dccb')
    for j,y in enumerate(range(181,232,13)):
        R(0,y+12,640,y+13,'#b3c4bb')
        for x in range(-6 if j%2 else 0,640,13): R(x+12,y,x+13,y+13,'#b3c4bb'); R(x,y,x+12,y+1,'#f6faf0')
    R(0,232,640,296,'#4f7a62'); R(0,231,640,232,K); R(0,232,640,235,'#8bb38f'); [R(x,236,x+1,290,'#3f6450') or R(x+1,236,x+2,290,'#62907a') for x in range(0,640,10)]; R(0,286,640,296,'#3f6450'); R(0,286,640,287,'#7ba887'); R(0,285,640,286,K)
    Y0=[296,303,312,324,340,360]
    for j,(a,b) in enumerate(zip(Y0,Y0[1:])):
        w=48
        for i in range(-4,20): q=lambda y:i*w+3*(330-y); m=pm([(q(a),a),(q(a)+w,a),(q(b)+w,b),(q(b),b)])&rm(0,a,640,b); f(m,'#e8d5b2' if (i+j)%2 else '#bf6d50'); f(m&(Y==a),'#f7ead0' if (i+j)%2 else '#d98a68')
        R(0,b-1,640,b,'#8a5a48')
    R(0,295,640,296,K); S.mul(rm(0,296,640,301),(.62,.60,.70))
def window():
    x0,x1,y0,y1=40,124,72,196; G=rm(x0,y0,x1,y1)
    for y,c in ((y0,'#7fb7d2'),(104,'#93c6da'),(136,'#aad6e0'),(166,'#c3e2e5')): R(x0,y,x1,y1,c)
    keep=im.copy(); S.cloud([(70,120,14),(88,112,17),(106,122,14)],41,134); R(40,150,84,196,'#e6d3ac'); f(pm([(38,150),(48,134),(80,134),(88,150)]),'#6d8797'); R(92,162,124,196,'#8fb0b4'); f(pm([(90,162),(98,150),(122,150),(128,162)]),'#8a6d66'); [R(a,b,a+8,b+14,'#6f9db0') for a,b in ((48,160),(66,160),(102,170))]; q=im.copy(); im[:]=keep; im[G]=q[G]*.86+hx('#cfe6ea')*.14
    m=rm(x0-6,y0-6,x1+6,y1+6)&~G; f(ring(rm(x0-6,y0-6,x1+6,y1+6)),K); f(m,'#f1e6cb'); R(x0-6,y0-6,x1+6,y0-5,'#fffdf0'); R(x1+4,y0-6,x1+6,y1+6,'#bfae93'); R(x0,y0+44,x1,y0+50,'#f1e6cb'); R(x0,y0+49,x1,y0+50,'#bfae93'); R(80,y0,84,y0+44,'#f1e6cb'); [S.mix(rm(x0,y0,x1,y0+44)&(((X-x0)+(Y-y0)*.7)>a)&(((X-x0)+(Y-y0)*.7)<a+w),'#f4fdfb',k) for a,w,k in ((20,8,.25),(34,3,.3),(72,12,.2))]
    for a,b in ((30,54),(110,134)):                 # short gingham curtains
        m=pm([(a,62),(b,62),(b-(2 if a<60 else 0),112),(a+(0 if a<60 else 2),112)]); f(ring(m),K); f(m,'#f6ead0'); f(m&((X//4)%2==0),'#eaa08c'); f(m&((Y//4)%2==0)&((X//4)%2==0),'#d9695a'); f(m&((Y//4)%2==0)&((X//4)%2==1),'#eaa08c')
    m=rm(24,58,140,62); f(ring(m),K); f(m,WD['m']); R(24,58,140,59,WD['h'])
def extras():
    # stove with a hood and a pot
    box3(352,226,420,302,'#e9e2cf','#fffdf0','#b3a78f'); box3(352,220,420,228,'#59656c','#8d9aa0','#3a444a'); m=rm(362,246,410,284); f(ring(m),K); f(m,'#2d3b43'); f(pm([(366,284),(384,246),(394,246),(376,284)]),'#4c626c'); [f(grow(em(x,236,3)),K) or f(em(x,236,3),'#d9695a') for x in (362,375,397,410)]; R(362,241,410,243,'#8d9aa0')
    m=pm([(346,150),(426,150),(410,124),(362,124)])|rm(374,29,398,126); f(ring(m),K); f(m,'#c98a55'); f(m&(X<372),'#e3b27a'); R(346,146,426,150,'#8d5637'); m=rm(368,202,404,220); f(ring(m),K); f(m,'#3f7f97'); R(368,202,404,205,'#7ab4c4'); R(366,200,406,202,'#2f5f73')
    # calendar, garlic, pendant
    m=rm(166,66,196,104); f(ring(m),K); f(m,'#fbf0d6'); R(166,66,196,76,'#d9695a'); [R(x,y,x+3,y+2,'#b3a78f') for x in range(170,194,6) for y in range(82,100,6)]; f(ln(620,29,620,60),K); [f(grow(em(616+(i%2)*8,64+i*7,4.4)),K) or f(em(616+(i%2)*8,64+i*7,4.4),'#f3e8d6') for i in range(5)]
    # table and chair, soft
    m=rm(438,254,508,262); f(ring(m),K); f(m,'#f6ead0'); f(m&((X//6)%2==0),'#d9695a'); [box3(x,262,x+5,304,WD['m'],WD['l'],WD['d']) for x in (444,496)]; f(grow(em(472,247,13,6)),K); f(em(472,247,13,6),'#4f82a8'); [f(grow(em(x,y,5)),K) or f(em(x,y,5),c) for x,y,c in ((465,241,'#e0604f'),(474,239,'#efb84a'),(481,242,'#8dba5c'))]
    # dresser shelves with plates
    for y in (150,186): 
        for x in range(562,626,16): e=em(x,y-7,6.4); f(grow(e),K); f(e,'#f3efe4'); f(em(x,y-7,4),'#8fbdd4'); f(em(x,y-7,2.6),'#f3efe4')
def counter():
    box3(14,240,196,302,'#2f7f80','#5bb3a8','#1a5059'); [ (box3(x,248,x+40,292,'#27696e','#5bb3a8','#184753'),f(grow(em(x+20,256,2.6)),K),f(em(x+20,256,2.6),'#ffd27a')) for x in (20,63,106,149)]; shelf(10,200,234,7,6,'#f1e2c0','#fffaf0','#d8c39a','#a08a66',skew=0)
def stool(): [box3(x,276,x+5,304,WD['m'],WD['l'],WD['d']) for x in (218,238)]; shelf(212,248,272,6,4,'#ec7f69','#ffc0a8','#c65a50','#8a3337',skew=1)
def shelfA(): [f(pm([(x,192),(x+5,192),(x,200)]),'#4a302a') for x in (216,240)]; shelf(210,250,186,5,4,*WOOD,skew=2,seed=4); [ (f(ring(rm(x,174,x+8,183)),K),R(x,174,x+8,183,c),R(x,174,x+8,176,'#fff3d3')) for x,c in ((214,'#8dba5c'),(238,'#e0a23a'))]
def fridge():
    m=rm(286,146,346,304)&~(rm(286,146,290,149)|rm(342,146,346,149)); f(ring(m),K); f(m,'#e8a08c'); f(m&(X<290),'#ffd0bc'); f(m&(X>339),'#b8665a'); R(286,196,346,197,K); R(286,197,346,198,'#ffd0bc'); [ (f(ring(rm(334,a,338,b)),K),R(334,a,338,b,'#e8eeea')) for a,b in ((162,186),(206,236))]; m=pm([(300,214),(318,212),(319,232),(301,234)]); f(m,'#fbf0d6'); R(304,220,314,221,'#8d9aa0'); R(304,225,312,226,'#8d9aa0'); f(em(309,214,1.8),'#4f82a8'); shelf(286,346,146,4,5,'#f6c3b2','#fff0e6','#e8a08c','#b8665a',skew=0)
def rack():
    [f(ln(a,29,b,114),K) for a,b in ((420,414),(446,454))]; shelf(410,458,116,5,4,*WOOD,skew=2,seed=8)
    for x,h,c in ((418,16,'#8d9aa0'),(434,22,'#c98a55'),(450,14,'#59656c')): R(x,121,x+1,127,K); e=em(x,127+h*.5,7); f(grow(e),K); f(e,c); f(em(x-2,125+h*.5,2.6),'#fff3d3')
def dresser():
    box3(552,108,632,302,WD['m'],WD['h'],WD['d']); [ (f(rm(558,a,626,b),'#5a4038'),R(558,b,626,b+3,WD['l'])) for a,b in ((116,150),(154,186))]
    for y in (150,186):
        for x in range(567,626,17): e=em(x,y-8,6.6); f(ring(e),K); f(e,'#f3efe4'); f(em(x,y-8,4.2),'#8fbdd4'); f(em(x,y-8,2.8),'#f3efe4')
    [ (box3(x,196,x+32,296,'#8a5c42',WD['l'],WD['x']),f(grow(em(x+(27 if x<580 else 5),246,2.4)),K),f(em(x+(27 if x<580 else 5),246,2.4),'#ffd27a')) for x in (558,594)]; shelf(548,636,104,6,5,*WOOD,skew=0,seed=3)
def roof_hatch():
    m=rm(566,0,618,29); f(ring(m),K); R(566,0,618,29,'#8fc3d6'); R(566,0,618,10,'#66a5c5'); f(em(600,18,11,5)&m,'#fbf6df'); f(em(588,21,9,4)&m,'#e2f0e6'); R(563,0,567,30,'#6f959f'); R(617,0,621,30,'#3f626e'); m=pm([(618,30),(634,58),(629,60),(613,33)]); f(ring(m),K); f(m,'#8fb1bb'); S.mix(pm([(567,29),(617,29),(632,104),(552,104)])&rm(0,30,640,104),'#fff6cf',.22)
