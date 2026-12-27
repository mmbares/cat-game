"""Living room behind the yellow door. Same tools, colors and light as the street, 640x360."""
from scene import *
import scene as S
WD=dict(m='#9b6a4a',l='#c08a60',h='#e0ae7c',d='#6f4836',x='#4a302a')
OPT=dict(hats=True,pot=True,ladder=True); SKIP=set()
def box3(x0,y0,x1,y1,c,l,d,o=True):          # plain block: light top and left, dark right and foot
    if (x0,y0,x1,y1) in SKIP: return
    m=rm(x0,y0,x1,y1)
    if o: f(ring(m),K)
    f(m,c); R(x0,y0,x1,y0+1,l); R(x0,y0,x0+1,y1,l); R(x1-2,y0+1,x1,y1,d); R(x0,y1-1,x1,y1,d)
def grain(x0,y0,x1,y1,n,c=(WD['d'],WD['l']),seed=0,vert=False):
    r=random.Random(seed)
    for _ in range(n):
        a=r.randint(x0,max(x0,x1-3)); b=r.randint(y0,max(y0,y1-2)); k=r.choice(c)
        if vert: R(a,b,a+1,min(y1,b+r.randint(3,9)),k)
        else: R(a,b,min(x1,a+r.randint(3,10)),b+1,k)
def shell():
    im[:]=hx('#a9c1b3')
    # paper: two quiet stripes and a small sprig
    W1=rm(0,28,640,214); f(W1&((X//16)%2==0),'#a3bcae'); r=random.Random(3)
    for j,y in enumerate(range(40,212,22)):
        for x in range(8+(16 if j%2 else 0),640,32):
            for a,b in ((0,-3),(0,-2),(-1,-1),(1,-1),(0,0),(-2,1),(2,1),(0,1),(0,2),(-3,0),(3,0)): R(x+a,y+b,x+a+1,y+b+1,'#bfd3c4')
            R(x,y,x+1,y+1,'#8fab9e')
    # timber ceiling and cream cornice
    R(0,0,640,20,'#5b4034')
    for y in (6,13): R(0,y,640,y+1,'#48312a')
    for x in range(-14,640,58): box3(x,4,x+18,21,'#8a604a','#b98a66','#553a30'); grain(x+3,7,x+14,18,3,('#6f4836','#a87a5a'),x)
    m=rm(0,21,640,29); f(ring(m),K); f(m,'#efe2c4'); R(0,21,640,22,'#fffdf0'); R(0,25,640,26,'#cdbd9e'); R(0,28,640,29,'#b09f84'); mul(rm(0,30,640,37),(.70,.70,.80))
    # teal panelling
    R(0,212,640,296,'#1f5560'); R(0,211,640,212,K); R(0,212,640,218,'#357f85'); R(0,212,640,213,'#7cc4b8'); R(0,217,640,218,'#184753'); R(0,218,640,221,'#184450')
    for x in range(5,640,40): m=rm(x,226,x+31,279); f(m,'#1b4b57'); R(x,226,x+31,227,'#0f2f3a'); R(x,226,x+1,279,'#0f2f3a'); R(x,278,x+31,279,'#3c8a8d'); R(x+30,226,x+31,279,'#3c8a8d'); n=rm(x+5,231,x+26,274); f(n,'#235f69'); R(x+5,231,x+26,232,'#3f8d90'); R(x+5,231,x+6,274,'#3f8d90')
    R(0,285,640,286,K); R(0,286,640,296,'#1b4b57'); R(0,286,640,287,'#4b9a98')
    # floorboards, wider toward the viewer
    Y0=[296,302,310,320,332,346,360]
    for a,b in zip(Y0,Y0[1:]):
        x=-80-r.randint(0,60)
        while x<680:
            w=r.randint(70,130); c=r.choice(('#a5734f','#99694a','#ad7c57','#905f44')); s=(b-a)*1.5; m=pm([(x+s,a),(x+w+s,a),(x+w-s,b),(x-s,b)])&rm(0,a,640,b); f(m,c); f(m&(Y==a),'#c4926a')
            for _ in range(w//16): q=r.randint(x,x+w-8); yy=r.randint(a+1,max(a+1,b-2)); f(rm(q,yy,q+r.randint(4,16),yy+1)&m,r.choice(('#855740','#b88862')))
            f(ln(x+w+s,a,x+w-s,b)&rm(0,a,640,b),'#5c3b2e'); x+=w
        R(0,b-1,640,b,'#6a4534')
    R(0,295,640,296,K); mul(rm(0,296,640,301),(.62,.60,.70))
def front_door():
    # same door as outside, seen from the hall side, with the round window above it
    m=rm(18,134,100,296); f(ring(m),K); f(m,'#f1e6cb'); R(18,134,20,296,'#fffdf0'); R(97,134,100,296,'#bfae93'); R(24,140,94,296,'#cdbd9e'); drop(m,6,0,.4,rm(100,140,110,286))
    box3(13,126,105,134,'#f1e6cb','#fffdf0','#bfae93'); drop(rm(13,126,105,135),0,3,.4)
    D=rm(27,142,91,296); f(ring(D)&(Y<296),K); f(D,'#e0a23a'); R(27,142,29,296,'#ffd57a'); R(27,142,91,143,'#ffd57a'); R(88,142,91,296,'#a86f28'); grain(30,144,87,294,26,('#d1942f','#ebb14b'),5,True)
    for a in (34,62):
        for y0,y1 in ((150,212),(228,284)):
            m=rm(a,y0,a+22,y1); f(m,'#c98a2f'); R(a,y0,a+22,y0+1,'#8d5a22'); R(a,y0,a+1,y1,'#8d5a22'); R(a,y1-1,a+22,y1,'#ffd57a'); R(a+21,y0,a+22,y1,'#ffd57a'); n=rm(a+4,y0+4,a+18,y1-4); f(n,'#d99b38'); R(a+4,y0+4,a+18,y0+5,'#f3be5c')
        glass(a+1,151,a+21,184,a); R(a,184,a+22,186,'#ffd57a')
    box3(49,216,69,223,'#d9b25a','#fff1c0','#8d6b2f'); R(52,219,66,220,'#5c4420')                       # letterbox
    e=em(83,221,3.6); f(grow(e),K); f(e,'#ffd27a'); f(em(82,220,1.4),'#fffbe6'); box3(80,206,87,212,'#c4cfcc','#ffffff','#7d9094')
    e=em(59,78,20); f(grow(e,2),K); f(grow(e),'#f1e6cb'); f(em(59,78,18.6),'#cdbd9e'); q=em(59,78,17); m0=im.copy(); im[:]=hx('#66a5c5')
    for y,c in ((61,'#5890b4'),(70,'#66a5c5'),(80,'#93cbd9'),(88,'#b3dce2')): R(0,y,640,y+20,c)
    for x,y,a in ((50,86,8),(60,82,9),(70,87,8)): f(em(x,y,a,a*.7),'#e2f0e6'); f(em(x-1,y-2,a-2,a*.5),'#fffdf0')
    g=im.copy(); im[:]=m0; im[q]=g[q]; R(58,61,60,95,'#f1e6cb'); R(42,77,76,79,'#f1e6cb'); R(60,61,61,95,'#bfae93'); f(q&((X-Y)>-24)&((X-Y)<-20),'#d2eaea')
    # mat with a paw
    m=pm([(24,303),(104,303),(98,314),(16,314)]); f(ring(m),K); f(m,'#8f7a58'); f(m&((X+Y)%3==0),'#a38d68'); f(edge(m),'#5f7a78'); f(em(60,310.4,5.4,2.4),'#4a3a30')
    for x,y in ((53,307.4),(57.4,305.8),(62.6,305.8),(67,307.4)): f(em(x,y,1.9,1.2),'#4a3a30')
def coats():
    for x0,y0,x1,y1 in ((112,88,136,118),(144,78,168,104)): box3(x0,y0,x1,y1,WD['m'],WD['h'],WD['d']); drop(rm(x0,y0,x1,y1),3,4,.36); R(x0+3,y0+3,x1-3,y1-3,'#f6ead0')
    R(116,92,132,114,'#93cbd9'); R(116,105,132,114,'#4f82a8'); f(pm([(118,105),(130,105),(127,109),(121,109)]),'#c9604f'); f(pm([(124,94),(124,104),(130,104)]),'#fffdf0'); f(pm([(123,96),(123,104),(118,104)]),'#f6ead0'); R(116,110,132,111,'#7fb0cb')
    f(em(156,95,4.4,3.6),'#8d5637'); [f(em(a,b,1.6,1.8),'#8d5637') for a,b in ((150.6,90),(154,87.4),(158,87.4),(161.6,90))]
    box3(108,150,166,155,WD['m'],WD['h'],WD['d']); drop(rm(108,150,166,156),0,3,.4); box3(110,161,164,167,WD['m'],WD['l'],WD['d'])
    for x in (118,136,154): R(x-1,166,x+2,171,'#ffd27a'); R(x-1,169,x+2,171,'#a5762e')
    # hats and a striped hatbox
    if OPT['hats']: m=em(122,149,12,2.6)|(em(122,146,7,6.4)&(Y<149)); m&=(Y<150); f(ring(m)&(Y<150),K); f(m,'#e6c178'); f(m&(X<119),'#fbe3a6'); f(m&(X>128),'#b98d4c'); f(m&(Y==146),'#c2504a')
    if OPT['hats']: m=rm(140,134,161,150); f(ring(m),K); f(m,'#f6ead0'); [R(x,137,x+3,150,'#5f8fb0') for x in range(142,160,6)]; R(140,134,161,138,'#5f8fb0'); R(140,134,161,135,'#a3c9db'); R(158,138,161,150,'#b9ab90')
    # raincoat, scarf, bag
    m=pm([(118,170),(126,176),(131,196),(128,198),(127,230),(107,230),(108,198),(105,196),(110,176)]); f(ring(m),K); f(m,'#4f82a8'); f(m&(X<111),'#7fb0cb'); f(m&(X>124),'#35607f'); f(ln(118,176,117,229),'#2c506b'); f(ln(112,206,115,206),'#2c506b'); f(ln(121,206,124,206),'#2c506b')
    for y in (184,196,208,220): R(119,y,121,y+1,'#ffe3a0')
    f(pm([(113,172),(118,169),(123,172),(118,180)]),'#7fb0cb')
    m=pm([(132,170),(140,170),(141,214),(133,216)]); f(ring(m),K); f(m,'#6f9f74')      # plain: red and cream stripes are kept for cloth that bounces
    for y in range(174,214,9): f(m&(Y>=y)&(Y<y+1),'#5a8560')
    f(m&(X>138),'#476f50') ; [R(x,215,x+1,219,'#6f9f74') for x in range(133,141,2)]
    m=rm(146,184,164,207); f(ln(148,184,153,170),K); f(ln(161,184,156,170),K); f(ring(m),K); f(m,'#efe2c4'); R(146,184,147,207,'#fffdf0'); R(161,184,164,207,'#c4b394'); f(em(154,196,5,2.8),'#2f7f80'); f(pm([(150,196),(145.6,192.6),(145.6,199.4)]),'#2f7f80'); R(156,195,157,196,'#efe2c4')
    # bench with boots under it
    mul(rm(104,300,176,305),(.62,.60,.70)); 
    for x in (107,160): box3(x,262,x+6,302,WD['m'],WD['l'],WD['d'])
    mul(rm(113,264,160,296),(.55,.55,.68))
    for x,c in ((118,('#e8b23f','#ffe08a','#a8762a')),(128,('#e8b23f','#ffe08a','#a8762a'))): m=pm([(x,278),(x+7,278),(x+7,292),(x+11,295),(x+11,300),(x,300)]); f(ring(m),K); f(m,c[0]); f(m&(X<x+2),c[1]); f(m&(Y>297),c[2]); R(x,280,x+7,281,c[2])
    m=pm([(143,293),(149,292),(157,297),(157,301),(143,301)]); f(ring(m),K); f(m,'#c9604f'); f(m&(Y>298),'#f6ead0')
    box3(103,254,170,262,WD['l'],'#f0c594',WD['d']); grain(106,256,166,260,8,(WD['m'],'#d9a878'),4); drop(rm(103,254,170,263),0,4,.45)
FL=['#fff3c4','#ffd45e','#f79a3b','#d8552f']
def flames(k):
    G=rm(208,238,242,266); f(G,'#3a1c1c'); f(G&(Y>250),'#5e2620'); r=random.Random(40+k)
    for c,h,w in ((3,24,5.2),(2,19,4.4),(1,13,3.4),(0,7,2.2)):
        for i,x in enumerate((212,219,225,231,238)): hh=h*(.72+.28*math.sin(i*2.1+k*1.7))*(1 if i in (1,2,3) else .7); f(pm([(x-w,266),(x-w*.8,266-hh*.45),(x+math.sin(k*1.3+i)*2.2,266-hh),(x+w*.8,266-hh*.4),(x+w,266)])&G,FL[c])
    for x,y in ((213,262),(224,260),(232,262)): m=pm([(x-6,y),(x+7,y-1),(x+7,y+4),(x-6,y+4)])&G; f(m,'#5a3628'); f(m&(Y<y+1),'#f79a3b')
    f(ln(225,238,225,266),K); f(ln(208,250,242,250),K)
def stove():
    bricks(184,30,266,296,LIT,17); f(rm(183,30,184,296),K); f(rm(266,30,267,296),K); m=rm(267,30,272,296); f(m,'#7d5049'); [R(267,y,272,y+1,'#4b2a27') for y in range(34,296,5)]; f(rm(272,30,273,296),K); mul(rm(273,30,282,296),(.66,.66,.78)); mul(rm(184,30,272,37),(.62,.60,.72))
    # solemn fish in a gold frame
    m=rm(199,54,251,102); f(ring(m),K); f(m,'#d9a441'); R(199,54,251,56,'#ffe08a'); R(199,54,201,102,'#ffe08a'); R(249,56,251,102,'#96692a'); R(201,100,251,102,'#96692a'); drop(grow(m),4,5,.45,rm(184,30,266,140)); C=rm(204,59,246,97); f(C,'#24505a'); f(C&(noise(9,7,31,2)>.1),'#2d6069'); f(ring(C)&m,'#7a5524')
    b=em(227,78,14,8.4); t=pm([(214,78),(206,70),(206,86)]); f(ring(b|t)&C,'#143038'); f(b|t,'#e8745c'); f(b&(Y<74),'#ffa98a'); f(b&(Y>82),'#b04a48'); f(ln(231,72,232,84)&b,'#b04a48'); f(em(235,76,2.2),'#fffbe6'); R(235,76,237,78,K); f(ln(232,72,238,74),K); f(ln(236,82,239,81),K); f(pm([(217,88),(223,85),(223,91)])|pm([(229,85),(229,91),(223,88)]),'#ffd27a'); R(222,87,224,89,'#a5762e')
    # mantel: a ledge over the hot stove
    box3(176,128,280,137,WD['m'],WD['h'],WD['d']); grain(180,130,274,135,14,(WD['d'],WD['l']),8); drop(rm(176,128,280,138),0,6,.45,rm(184,138,272,150))
    for x in (188,256): m=pm([(x,138),(x+7,138),(x+5,147),(x+2,147)]); f(ring(m),K); f(m,WD['m']); f(m&(X<x+2),WD['l'])
    e=em(196,119,8.4); m=e|rm(189,124,204,128); f(ring(m)&(Y<128),K); f(m,'#8d5637'); f(m&(X<193),'#c08a56'); f(em(196,119,6.2),'#fdf3dc'); f(ln(196,119,196,115),K); f(ln(196,119,199,120),K)
    for x,h in ((214,13),(221,9)): R(x-2,126,x+3,128,'#ffd27a'); f(ring(rm(x-1,128-h,x+2,126)),K); R(x-1,128-h,x+2,126,'#fdf3dc'); R(x+1,128-h,x+2,126,'#cdbd9e'); f(em(x+.5,128-h-3,1.5,2.6),'#ffb84d'); R(x,128-h-3,x+1,128-h-1,'#fffbe6')
    box3(232,113,247,128,'#c4cfcc','#ffffff','#7d9094'); R(234,115,245,126,'#93cbd9'); f(pm([(234,126),(239,119),(245,126)]),'#5e9350'); R(241,117,243,119,'#fffbe6')
    m=pm([(256,119),(269,119),(267,128),(258,128)]); f(ring(m),K); f(m,'#c4694c'); f(m&(X<259),'#e89672'); f(m&(X>265),'#8a4640')
    foliage([(262,115,7),(268,118,5),(256,117,4)],.12,33); vine([(269,119),(276,126),(277,140),(274,152)],3); vine([(256,119),(252,126),(253,136)],5)
    # stone hearth
    m=pm([(182,296),(282,296),(276,304),(174,304)]); f(m,'#b4c1bf'); f(ring(m)&(Y>=296),K); [f(ln(x+6,296,x,304)&m,'#7d9094') for x in (200,228,254)]; f(m&(Y<298),'#8b9da2'); slabs(174,304,277,310,26,seed=44)
    # flue into the chimney, then the stove itself
    P=('#2b4257','#4d6d84','#1a2a39'); e=em(225,163,11,9); f(grow(e),K); f(e,P[1]); f(em(226,164,9,7),P[2]); m=rm(219,162,232,218); f(ring(m)&(Y>162),K); f(m,P[0]); R(221,162,223,218,'#6d8fa6'); R(219,162,221,218,P[1]); R(229,162,232,218,P[2]); f(em(225.5,163,6.5,4),P[0]); f(ring(rm(217,190,234,194)),K); R(217,190,234,194,P[1]); R(217,193,234,194,P[2])
    for x in (202,243): m=pm([(x,286),(x+6,286),(x+4,298),(x+1,298)]); f(ring(m),K); f(m,P[0])
    B=rm(199,223,251,288); f(ring(B),K); f(B,P[0]); R(199,223,201,288,P[1]); R(247,223,251,288,P[2]); box3(194,216,256,223,P[1],'#8fb1bb',P[2]); D=rm(204,233,246,272); f(ring(D),P[2]); f(D,P[0]); f(edge(D),P[1]); f(ring(rm(208,238,242,266)),K); flames(0); R(247,248,250,258,'#ffd27a'); R(247,248,248,258,'#fff1c0')
    m=rm(208,276,242,284); f(ring(m),P[2]); f(m,P[1]); R(222,279,229,281,'#ffd27a'); [R(x,227,x+4,228,P[2]) for x in range(206,244,8)]
    # red kettle on top
    m=em(206,210,7,6)&(Y<216); f(ring(m)&(Y<216),K); f(m,'#d9534a'); f(m&(X<203),'#f58a72'); f(m&(X>210),'#96333a'); f(ln(199,210,195,206),K); f(ln(199,209,196,205),'#d9534a'); R(204,202,208,204,K); f(em(206,204,6,5)&~em(206,205,4.4,3.8)&(Y<204),K)
    # glow, in clean steps
    for a,b,k in ((58,34,.10),(40,24,.14)): mix(em(225,262,a,b)&~rm(193,215,257,299)&(X>=184)&(X<266)&(Y>222)&(Y<296),'#ffb45a',k); mix(em(225,300,a*1.15,b*.32)&(Y>=296),'#ffb45a',k)
    # log basket
    m=pm([(150+4,280),(176+4,280),(173+4,306),(153+4,306)]); f(ring(m),K)
    for x,y in ((159,277),(167,275),(174,278),(163,272),(171,270)): e=em(x,y,4.4); f(grow(e),K); f(e,'#e0ae7c'); f(em(x,y,2.6),'#c08a60'); R(x,y,x+1,y+1,'#8d5637')
    f(m,'#b98a52'); f(m&(((X//3)+(Y//3))%2==0),'#94683c'); f(m&(Y<283),'#d9ac6c'); f(m&(X>172),'#7c5432')
def vine(P,seed=1):
    r=random.Random(seed); 
    for (a,b),(c,d) in zip(P,P[1:]): f(ln(a,b,c,d),'#2f5f45')
    pts=[]
    for (a,b),(c,d) in zip(P,P[1:]):
        n=max(1,int(math.hypot(c-a,d-b)//3.4)); pts+=[(a+(c-a)*i/n,b+(d-b)*i/n) for i in range(n)]
    pts.append(P[-1])
    for i,(x,y) in enumerate(pts):
        s_=1 if i%2 else -1; x=int(round(x+s_*2)); y=int(round(y)); m=np.zeros((H,W),bool)
        for a,b in ((0,0),(1,0),(-1,0),(0,1),(0,-1),(s_,1),(s_*2,0)): m[max(0,min(H-1,y+b)),max(0,min(W-1,x+a))]=True
        f(ring(m)&(np.roll(m,1,0)|np.roll(m,1,1)),'#1b4540'); f(m,r.choice(('#5e9350','#8dba5c','#8dba5c','#3a7350'))); R(x-(s_<0),y-1,x+1-(s_<0),y,'#d3e88f')
RED=dict(c='#b5473f',l='#d9695a',h='#f0907a',d='#8a3337',x='#5e2329')
def rug():
    cx,cy,rx,ry=258,327,132,16.5; e=em(cx,cy,rx,ry); mul(em(cx+3,cy+2,rx,ry)&~e,(.60,.58,.68)); t=np.arctan2((Y+.5-cy)*rx/ry,X+.5-cx); d=np.sqrt(((X+.5-cx)/rx)**2+((Y+.5-cy)/ry)**2)
    f(e,'#ead9b4'); f(e&(np.floor(t*46/math.pi)%2==0)&(d>.965),'#c9b58c')
    for a,c in ((.95,'#2b4a5e'),(.84,'#c9604f'),(.66,'#f0dfba'),(.60,'#2f7f80'),(.30,'#f0dfba'),(.24,'#c9604f')): f(d<a,c)
    f((d<.93)&(d>.86)&(np.floor(t*30/math.pi)%2==0),'#6fa3b8'); f((d<.80)&(d>.70)&(np.floor(t*18/math.pi)%3==0),'#f0dfba'); f((d<.52)&(d>.38)&(np.floor(t*12/math.pi)%2==0),'#54bdb0'); f(e&(Y<cy-ry*.80),'#fff3d6')
def armchair():
    c,l,h,d,x=(RED[k] for k in 'clhdx'); mul(pm([(276,304),(352,304),(366,311),(284,311)]),(.55,.53,.64))
    for a in (280,342): box3(a,298,a+5,306,WD['m'],WD['l'],WD['d'])
    B=fillsm([(288,270),(285,232),(288,220),(298,213),(312,211),(326,213),(337,220),(340,232),(337,270)]); f(ring(B),K); f(B,c); f(B&(X<294),l); f(B&(X<289),h); f(B&(X>331),d); f(B&(Y<215),l); f(shrink(B,3)&(Y<219)&(X<318),h)
    I=fillsm([(294,268),(293,234),(297,224),(312,220),(328,224),(332,234),(331,268)]); f(I,'#bf4f45'); f(ring(I)&B,d); f(I&(X<299),l); f(I&(X>326),'#9c3b3c'); f(I&(Y<225)&(X<316),l)
    for px_,py in ((304,232),(320,232),(312,242),(304,252),(320,252)):
        R(px_,py,px_+2,py+2,x); R(px_-1,py-1,px_+1,py,l)
        for q in (1,2,3,4): R(px_-q-1,py+q+1,px_-q,py+q+2,d); R(px_+q+2,py+q+1,px_+q+3,py+q+2,d)
    S_=rm(291,262,335,276); f(ring(S_),K); f(S_,c); R(291,262,335,264,h); R(291,264,335,266,l); R(331,264,335,276,d); R(291,273,335,276,d)
    F=rm(290,276,336,300); f(ring(F)&(Y>276),K); f(F,'#a8413d'); R(290,276,336,278,x); R(290,278,292,300,l); R(333,278,336,300,d); R(290,297,336,300,d); f(ln(313,279,313,297),d)
    for a,w in ((274,0),(334,1)):
        A=rm(a+1,254,a+17,300)|em(a+9,254,9.6,7.4); f(ring(A),K); f(A,c if not w else '#a8413d'); f(A&(X<a+4),l if not w else c); f(A&(X>a+13),d); e=em(a+9,254,6.6,5); f(e,l if not w else c); f(em(a+8,253,3.6,2.6),h if not w else l); f(ring(e)&A,d); f(A&(Y>297),d)
    # knitted throw over the left arm, and a cushion
    m=pm([(272,250),(276,246),(288,246),(292,250),(292,280),(271,280)]); f(ring(m),K); f(m,'#efe2c4')
    for y in range(252,280,7): f(m&(Y>=y)&(Y<y+3),'#3f8f97')
    f(m&((X+Y//2)%4==0)&(Y>249),'#d2c19d'); f(m&(X<274),'#fffdf0'); f(m&(X>288),'#b9a983'); [R(q,280,q+1,284,'#efe2c4') for q in range(272,292,3)]
    if CUSHION[0]: cushion()
CUSHION=[True]
def cushion():
    m=fillsm([(306,262),(304,246),(312,242),(328,243),(331,247),(329,262)]); f(ring(m),K); f(m,'#e8b23f'); f(m&(X<310),'#ffd97a'); f(m&(X>324),'#b47f28'); f(m&(Y<246),'#ffd97a'); f(em(317,253,5,2.7),'#fdf3dc'); f(pm([(313,253),(308.6,250),(308.6,256)]),'#fdf3dc'); R(319,252,320,253,K)
def fillsm(P):
    from cat import smooth; return pm(smooth(P,10))
def floor_lamp(x=363):
    mul(pm([(x-8,306),(x+10,306),(x+24,310),(x+4,310)]),(.62,.60,.70)); e=em(x+1,305,9,3); f(grow(e),K); f(e,'#2b4257'); f(e&(Y<304),'#4d6d84'); m=rm(x-1,190,x+3,304); f(ring(m)&(Y<303),K); f(m,'#a5762e'); R(x-1,190,x,304,'#ffd27a'); R(x+2,190,x+3,304,'#6e4c1f')
    for a,b,k in ((58,46,.10),(40,30,.13)): mix(em(x+1,184,a,b)&(Y>37)&(Y<211),'#fff0b8',k)
    m=pm([(x-11,162),(x+13,162),(x+20,190),(x-18,190)]); f(ring(m),K); f(m,'#f0c178'); f(em(x+1,180,13,14)&m,'#ffe3a0'); f(em(x+1,182,7,9)&m,'#fff6d2'); f(m&(X+.5<x-9-(Y-162)*.25),'#d99a4e'); f(m&(X>x+10+(Y-162)*.25),'#c98440'); f(m&(Y<164),'#fbe3b0'); f(m&(Y>187),'#c98440')
    for q in (-6,1,8): f(ln(x+1+q*.8,163,x+1+q*1.4,189)&m,'#e3ac62')
WX0,WX1,WY0,WY1=398,482,78,206
def view():
    """Across the road: paler and flatter than the street itself."""
    G=rm(WX0,WY0,WX1,WY1); keep=im.copy()
    for y,c in ((WY0-2,'#7fb7d2'),(100,'#93c6da'),(124,'#aad6e0'),(146,'#c3e2e5')): R(WX0,y,WX1,y+60,c)
    for a,b,r_ in ((414,122,11),(426,113,13),(441,120,12),(452,127,9),(404,128,8)): f(em(a,b,r_,r_*.86)&(Y<131),'#d8ecea')
    for a,b,r_ in ((412,119,8),(424,110,10),(439,117,9)): f(em(a,b,r_,r_*.8)&(Y<129),'#fbf6df')
    # terrace opposite
    for x0,x1,y0,c,l,d,roof in ((394,424,138,'#c08a7a','#d3a392','#9a6d66','#6d8797'),(424,452,130,'#e6d3ac','#f3e6c8','#c2ab86','#8a6d66'),(452,488,142,'#8fb0b4','#aac8c8','#6f9197','#6d8797')):
        R(x0,y0,x1,212,c); R(x0,y0,x0+1,212,l); R(x1-2,y0,x1,212,d); f(pm([(x0-1,y0),(x0+4,y0-10),(x1-4,y0-10),(x1+1,y0)]),roof); R(x0-1,y0-1,x1+1,y0+1,l)
        for x in range(x0+5,x1-6,11):
            for y in (y0+8,y0+27): R(x-1,y-1,x+6,y+11,l); R(x,y,x+5,y+10,'#6f9db0'); R(x,y,x+5,y+3,'#8fbac6')
        R(x0,y0+44,x1,212,d); R(x0,y0+44,x1,y0+46,l)
    for a in (404,436,470): R(a,118 if a!=436 else 112,a+6,132,'#b07f73'); R(a-1,117 if a!=436 else 111,a+7,119 if a!=436 else 113,'#d3a392')
    foliage([(470,160,12),(480,170,11),(462,172,9)],.10,19,lo=2,hi=6); im[G]=im[G]*.86+hx('#cfe6ea')*.14
    q=im.copy(); im[:]=keep; im[G]=q[G]
def window():
    box3(WX0-14,60,WX1+14,68,'#f1e6cb','#fffdf0','#bfae93'); m=rm(WX0-9,68,WX1+9,WY1+8); f(ring(m)&(Y>=68),K); f(m,'#f1e6cb'); R(WX0-9,68,WX0-7,WY1+8,'#fffdf0'); R(WX1+7,68,WX1+9,WY1+8,'#bfae93'); f(ring(rm(WX0,WY0,WX1,WY1)),K); view(); drop(rm(WX0-14,60,WX1+14,69),0,3,.4)
    # window box with the same flowers as outside
    m=rm(WX0+4,196,WX1-4,WY1); f(m,'#a9583f'); f(ring(m)&rm(WX0,WY0,WX1,WY1),K); foliage([(408,195,8),(422,191,10),(438,194,9),(454,190,10),(470,194,9)],.11,95); r=random.Random(8); Q=im.copy()
    for x,y in ((406,190),(413,185),(421,189),(430,185),(438,190),(446,184),(454,188),(463,185),(471,190),(426,195),(458,195)): f(em(x,y,3,2.7),r.choice(('#fff3d3','#ffd75e','#f6a8b6'))); R(x-1,y-1,x+1,y+1,'#e08d3c')
    f(ring(rm(WX0,WY0,WX1,WY1)),K)
    # sash bars and reflections
    G=rm(WX0,WY0,WX1,WY1)
    for a,w,k in ((26,9,.20),(40,3,.30),(86,14,.16),(106,3,.26)): u=(X-WX0)+(Y-WY0)*.7; mix(G&(u>a)&(u<a+w)&(Y<186),'#f4fdfb',k)
    f(ring(rm(WX0,126,WX1,131))&G,K); R(WX0,126,WX1,131,'#f1e6cb'); R(WX0,126,WX1,127,'#fffdf0'); R(WX0,130,WX1,131,'#bfae93'); f(ring(rm(438,WY0,442,125))&G,K); R(438,WY0,442,125,'#f1e6cb'); R(441,WY0,442,125,'#bfae93'); box3(434,121,446,126,'#ffd27a','#fff1c0','#a5762e')
    # window seat
    mul(rm(374,300,512,305),(.62,.60,.70)); m=rm(380,238,500,300); f(ring(m),K); f(m,'#2f7f80'); R(380,238,382,300,'#5bb3a8'); R(497,238,500,300,'#1a5059'); R(380,238,500,243,'#1a5059')
    for x in (386,443): box3(x,248,x+51,290,'#27696e','#5bb3a8','#184753'); n=rm(x+4,252,x+47,286); f(n,'#2f7f80'); f(ring(n),'#1a5059'); e=em(x+25.5,262,2.6); f(grow(e),K); f(e,'#ffd27a')
    m=rm(376,228,504,238); f(ring(m),K); f(m,'#f1e2c0')
    for x in range(378,504,12): R(x,228,x+6,238,'#d9695a')
    R(376,228,504,230,'#fff6dc'); [R(x,228,x+6,230,'#f0907a') for x in range(378,504,12)]; mul(rm(376,235,504,238),(.74,.70,.78)); f(rm(376,228,377,238),'#fff6dc')
def curtain(x0,x1,seed,marks=False):
    r=random.Random(seed); P=[(x0,58),(x1,58),(x1,150),(x1+1,234),(x0-1,234),(x0,150)]; m=pm(P); f(ring(m),K); f(m,'#4f82a8'); w=x1-x0
    for i in range(int(w//5)+1): x=x0+i*5; f(m&(X==x),'#8fbdd4'); f(m&(X==x+1),'#6a9dc0'); f(m&(X==x+3),'#3f6f93'); f(m&(X==x+4),'#2f587a')
    f(m&(Y<61),'#2f587a'); R(x0-1,228,x1+1,230,'#f0c178'); R(x0-1,231,x1+1,232,'#f0c178'); drop(m,4,0,.4,rm(x1,40,x1+5,211))
    if marks:
        for x,y in ((x0+3,176),(x0+9,150),(x0+4,122),(x0+10,204)):
            for q in range(3): f(ln(x+q*3,y,x+q*3-2,y+9)&m,'#d7e8ee'); f(ln(x+q*3+1,y+1,x+q*3-1,y+9)&m,'#24465f')
def drapes():
    curtain(378,397,4); curtain(484,506,5,True); m=rm(368,53,516,57); f(ring(m),K); f(m,WD['m']); R(368,53,516,54,WD['h']); 
    for x in (366,518): e=em(x,55,4); f(grow(e),K); f(e,'#ffd27a'); f(em(x-1,54,1.6),'#fffbe6')
    for x in list(range(380,398,6))+list(range(486,506,6)): R(x,51,x+2,60,'#ffd27a')
def pillow():
    m=fillsm([(386,229),(383,212),(389,207),(405,208),(409,213),(407,229)]); f(ring(m),K); f(m,'#4f82a8'); f(m&(X<389),'#8fbdd4'); f(m&(Y<211),'#8fbdd4'); f(m&(X>403),'#35607f'); [f(em(a,b,1.3),'#f6ead0') for a,b in ((391,214),(398,218),(391,222),(399,225))]
def hanging_plant(x=322):
    f(ln(x,29,x,44),K); f(ln(x,44,x-9,62),'#d9c49a'); f(ln(x,44,x+9,62),'#d9c49a'); m=pm([(x-10,62),(x+11,62),(x+8,76),(x-7,76)]); f(ring(m),K); f(m,'#f1e6cb'); f(m&(X<x-5),'#fffdf0'); f(m&(X>x+5),'#bfae93'); f(m&(Y>67)&(Y<71),'#3f8f97')
    vine([(x-11,62),(x-15,74),(x-13,88),(x-15,100)],11); vine([(x+11,62),(x+16,72),(x+14,84)],12); vine([(x+4,64),(x+6,80),(x+4,92)],13); foliage([(x,57,10),(x-10,61,7),(x+11,61,7)],.12,64)
def nook():
    """The corner by the window: a shelf of books over a fish tank on its cabinet."""
    N=rm(508,160,640,296)
    # shelf of books
    box3(546,198,618,203,WD['m'],WD['h'],WD['d']); drop(rm(546,198,618,204),0,4,.4); r=random.Random(9); x=549
    while x<608:
        w=r.choice((4,5,6,5)); h=r.randint(15,24); c,l,d=r.choice((('#c9604f','#f0907a','#8a3337'),('#3f8f97','#7cc4b8','#235f69'),('#e8b23f','#ffe08a','#a8762a'),('#4f82a8','#8fbdd4','#2f587a'),('#efe2c4','#fffdf0','#b9a983'),('#6f8f5a','#a3c07a','#475f42')))
        if r.random()<.14 and x<600: x+=3
        m=rm(x,198-h,x+w,198); f(ring(m)&(Y<198),K); f(m,c); R(x,198-h,x+1,198,l); R(x+w-1,198-h,x+w,198,d); R(x+1,198-h+4,x+w-1,198-h+5,l); R(x+1,193,x+w-1,194,d); x+=w+1
    # aquarium on a cabinet
    mul(rm(546,302,626,306),(.62,.60,.70)); box3(546,262,618,302,WD['m'],WD['h'],WD['d']); drop(rm(546,262,618,263),0,3,.35)
    for a in (550,584): n=rm(a,268,a+30,297); f(n,'#8a5c42'); f(ring(n),WD['x']); R(a,268,a+30,269,WD['l']); R(a,268,a+1,297,WD['l']); grain(a+3,271,a+28,295,5,(WD['d'],WD['l']),a); e=em(a+(26 if a==550 else 4),281,1.8); f(e,'#ffd27a')
    tank(0); m=rm(549,216,615,221); f(ring(m),K); f(m,'#2b4257'); R(549,216,615,217,'#6d8fa6'); m=rm(549,258,615,262); f(ring(m)&(Y<262),K); f(m,'#2b4257'); R(549,258,615,259,'#6d8fa6'); R(551,221,552,258,'#bfe6e8'); R(612,221,613,258,'#3f8f97')
    for a,b,k in ((50,36,.10),(38,28,.12)): mix(em(582,240,a,b)&N&~rm(548,215,616,263)&~rm(545,170,640,204),'#7fe0dc',k)
def loft():
    # nook under the loft, in shade
    N=rm(508,160,640,296); mul(N,(.74,.75,.86)); mul(rm(508,160,640,174),(.74,.74,.84))
    nook()
    # post, brace and floor of the loft
    box3(508,162,518,304,WD['m'],WD['h'],WD['d']); grain(510,166,516,300,16,(WD['d'],WD['l']),6,True); m=pm([(518,190),(518,180),(534,162),(544,162)]); f(ring(m)&(Y>=162)&(X>=518),K); f(m,WD['m']); f(m&(np.roll(~m,1,0)),WD['h'])
    for x in range(550,640,26): box3(x,160,x+10,167,WD['d'],WD['m'],WD['x'])
    box3(500,146,642,160,WD['m'],WD['h'],WD['d']); R(500,147,640,148,WD['l']); grain(503,150,638,157,22,(WD['d'],WD['l']),7); drop(rm(500,146,640,161),0,5,.45,rm(518,161,640,170)); mul(rm(500,160,508,164),(.7,.7,.8))
    # ladder
    for y in (range(152,300,17) if OPT['ladder'] else ()): box3(520,y,540,y+4,WD['l'],'#f0c594',WD['d'])
    for x in ((516,538) if OPT['ladder'] else ()): box3(x,126,x+5,306,WD['l'],'#f0c594',WD['d']); grain(x+1,130,x+4,302,10,(WD['d'],'#d9a878'),x,True)
    # up top: trunk, books, trailing plant, bulbs
    box3(614,120,642,146,'#7d5748','#b98a66','#553a30'); R(614,128,640,130,'#ffd27a'); R(626,127,632,134,'#ffd27a'); R(626,133,632,134,'#a5762e'); 
    for y,c,l in ((115,'#3f8f97','#7cc4b8'),(110,'#e8b23f','#ffe08a')): m=rm(618,y,639,y+5); f(ring(m)&(Y<120),K); f(m,c); R(618,y,639,y+1,l); R(636,y+1,640,y+4,'#fdf3dc')
    if OPT['pot']: m=pm([(501,136),(515,136),(513,146),(503,146)]); f(ring(m),K); f(m,'#4f82a8'); f(m&(X<504),'#8fbdd4'); f(m&(X>511),'#2f587a'); vine([(503,138),(498,146),(499,162),(496,178),(498,192)],21); vine([(512,138),(513,150),(511,164)],22); foliage([(508,131,8),(501,134,5),(515,134,5)],.12,37)
    pts=[(534,42),(570,41),(606,42),(642,40)]
    for (a,b),(c,d) in zip(pts,pts[1:]):
        for x in range(a,c): t=(x-a)/(c-a); y=b+(d-b)*t+11*(1-(2*t-1)**2); R(x,int(y),x+1,int(y)+1,'#3a4a50')
        for t in (.12,.37,.63,.88): x=a+(c-a)*t; y=b+(d-b)*t+11*(1-(2*t-1)**2); mix(em(x,y+4,7,7)&(Y>29),'#ffe9a8',.28); f(em(x,y+4,2.6,3)|rm(x-1,y,x+1,y+2),K); f(em(x,y+4,1.8,2.2),'#ffd27a'); R(x-1,y+3,x,y+4,'#fffbe6')
    for x in (534,570,606): R(x-1,40,x+2,44,'#ffd27a')
FISH=[(('#f79a3b','#ffd27a','#c9604f'),566,232,1,18,0.),(('#efe2c4','#fffdf0','#b9a983'),594,241,-1,15,2.2),(('#d9695a','#f8a58c','#96333a'),578,249,1,22,4.1)]
def tank(p):
    G=rm(551,221,613,258); 
    for y,c in ((221,'#8fdcd8'),(224,'#4fb3ba'),(233,'#3a9aa8'),(243,'#2d8196'),(251,'#266f87')): R(551,y,613,258,c)
    for a in (558,574,592,606): m=pm([(a,221),(a+5,221),(a-2,258),(a-9,258)])&G; mix(m,'#d2f5ee',.16)
    f(G&(Y>253+noise(6,3,55,1)*3),'#d9b27a'); f(G&(Y>254)&(noise(3,2,56,1)>.08),'#f0d3a0'); 
    for x,h,c in ((556,20,'#5e9350'),(560,13,'#8dba5c'),(604,24,'#3a7350'),(608,15,'#8dba5c'),(600,10,'#5e9350')):
        for q in range(h): xx=x+math.sin(q*.55+x+p*.7)*1.6; R(xx,255-q,xx+1+(q%4<2),256-q,c)
    m=(em(585,255,7,6)&(Y<256)&G); f(ring(m)&G&(Y<256),'#1d4f63'); f(m,'#8b9da2'); f(m&(X<583),'#c4cfcc'); f(em(586,255,2.6,3)&G&(Y<256),'#24404c')
    for (c,l,d),x,y,s,w,ph in FISH:
        u=p*2*math.pi/24+ph; cx=x+math.cos(u)*w*.55; s=-1 if math.sin(u)>0 else 1; cy=y+math.sin(u*2)*1.6; b=em(cx,cy,4.8,2.9); t=pm([(cx-s*3.6,cy),(cx-s*8,cy-2.8),(cx-s*8,cy+2.8)]); f(ring(b|t)&G,'#1d4f63'); f((b|t)&G,c); f(b&(Y+.5<cy-.6),l); f(b&(Y>cy+1),d); R(int(cx+s*2.4),int(cy)-1,int(cx+s*2.4)+1,int(cy),K)
    for i,(x,ph) in enumerate(((590,0),(592,9),(589,17))): y=252-((p+ph)%24)*1.25; R(x+(p+ph)%4//2,y,x+(p+ph)%4//2+2,y+2,'#d2f5ee')
def sunbeam():
    a=pm([(WX0,WY0+46),(WX1,WY0+46),(436,352),(336,352)]); mix(a&(Y<228),'#fff3c4',0.0)
    F=rm(0,296,640,360)
    for P in ([(392,304),(428,304),(412,322),(374,322)],[(434,304),(470,304),(456,322),(418,322)],[(371,325),(453,325),(436,346),(350,346)]): m=pm(P)&F; im[m]=np.minimum(255,im[m]*np.array((1.30,1.24,1.06),np.float32)+np.array((14,10,0),np.float32))
def bits():
    # food bowl and a ball of yarn
    mul(em(474,325,13,2.4),(.62,.60,.70)); m=pm([(462,314),(486,314),(482,324),(466,324)]); f(ring(m),K); f(m,'#4f82a8'); f(m&(X<467),'#8fbdd4'); f(m&(X>480),'#2f587a'); f(em(474,314,11.6,2.6),'#8d5637'); f(ring(em(474,314,11.6,2.6))&(Y<314),K); [f(em(a,b,1.6),'#c08a60') for a,b in ((468,313),(473,312.4),(478,313.4),(482,313.6))]; f(em(474,319,3.4,1.9),'#f6ead0'); f(pm([(471,319),(467.6,317),(467.6,321)]),'#f6ead0')
    mul(em(541,327,9,2),(.62,.60,.70)); e=em(538,321,6.6); f(grow(e),K); f(e,'#54bdb0'); f(em(536,319,3),'#a9e6d8'); 
    for a in (-3,0,3): f(ln(538+a-3,316,538+a+3,326)&e,'#2f7f80')
    for i in range(26): x=546+i; y=325+math.sin(i*.5)*1.4; R(x,y,x+1,y+1,'#54bdb0')
def halo():
    for r_,a in ((40,.14),(30,.18),(21,.22)): mix(em(577,122,r_,r_*.86)&(Y<146)&(Y>30),'#fff6c8',a)
def room():
    shell(); rug(); front_door(); coats(); stove(); hanging_plant(); window(); drapes(); pillow(); floor_lamp(); armchair(); loft(); sunbeam(); bits(); halo()
def vacuum_sprite(up=0):
    """Low robot vacuum with a bad attitude, facing left."""
    im[:]=(255,0,255); x,y=40,60
    m=pm([(x,y-3),(x+2,y-8),(x+8,y-11),(x+28,y-11),(x+34,y-8),(x+36,y-3),(x+34,y),(x+2,y)]); f(ring(m),K); f(m,'#4d6d84'); f(m&(Y<y-8),'#8fb1bb'); f(m&(Y>=y-4),'#2b4257'); R(x+1,y-6,x+36,y-3,'#d8433b'); f(m&(Y==y-6),'#ff8a6b'); f(m&(Y==y-4),'#9c2a2c'); R(x+1,y-3,x+36,y-2,'#1a2a39'); f(m&(X>x+30)&(Y>y-9)&(Y<y-4),'#35505f')
    R(x+16,y-13,x+24,y-11,'#2b4257'); f(ring(rm(x+16,y-13,x+24,y-11))&(Y<y-11),K); R(x+19,y-13,x+21,y-12,'#ff5a4a' if up else '#c23b36')
    for a,b in ((x+4,y-8),(x+11,y-8)): R(a,b,a+4,b+3,'#ff5a4a'); R(a+1,b+1,a+2,b+2,'#ffd9a0')
    R(x+3,y-9,x+6,y-8,K); R(x+5,y-8,x+8,y-7,K); R(x+12,y-9,x+15,y-8,K); R(x+10,y-8,x+13,y-7,K)
    for a in (x+7,x+27): f(em(a,y,3,1.8)&(Y>=y-1),K)
    for q in range(4): R(x-3+q%2,y-1+(q-1)//2,x+1,y+(q-1)//2,'#d9c49a') if q in (1,3) else None
    a=im[y-16:y+3,x-5:x+40].astype(np.uint8); o=np.zeros(a.shape[:2]+(4,),np.uint8); m=~((a[...,0]==255)&(a[...,1]==0)&(a[...,2]==255)); o[m,:3]=a[m]; o[m,3]=255; return o
if __name__=='__main__':
    import cat as C
    V=[vacuum_sprite(0),vacuum_sprite(1)]; np.save('vac.npy',np.array(V)); room(); base=im.copy(); np.save('indoor.npy',np.clip(im,0,255).astype(np.uint8))
    fl=[]; 
    for k in range(6): im[:]=base; flames(k); fl.append(np.clip(im[236:268,206:244],0,255).astype(np.uint8))
    tk=[]
    for p in range(24): im[:]=base; tank(p); tk.append(np.clip(im[220:259,550:614],0,255).astype(np.uint8))
    np.savez('indoor_fx.npz',fl=np.array(fl),tk=np.array(tk)); im[:]=base
    paste(C.rgba(C.box(False)),549,148); paste(V[1],180,322); paste(C.rgba(C.jump()),350,262); save('t_in.png',3)
