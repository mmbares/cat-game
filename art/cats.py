"""Eight cats to choose from, based on two real ones: four Persians and four gray tabby-and-whites.
They reuse every pose in cat.py, at the same size and with the feet in the same places.
Run:  python3 art/cats.py [folder]   draws each cat's poses into that folder (out/cats by default).
From other code:  use('persian1'), then call the poses, and colour them with paint_rgba()."""
import os, sys
import numpy as np, cv2
import cat as C
from cat import grid, fill, stroke, tone, paint, dots, smooth, BASE, COAT, hx

# Colours. hlos: main fur, light to dark. ABCD: dark fur (crown, back, tail, boots). WwvY: pale fur. x: inner lines, d: stripes, E and Z: eyes
PALE = dict(W='#fffdf3', w='#f1e9df', v='#c6ccdc', y='#929cb8')
PERSIAN = dict(h='#d3bf9c', l='#a99474', o='#7f6d58', s='#5b4e44', x='#2b2627', d='#3a3231', A='#85725d', B='#625344', C='#4a3f38', D='#352e2d',
               W='#f0e3c8', w='#d6c4a4', v='#a99679', y='#75675a', E='#e58a36', Z='#a34d20', n='#a8665c', p='#cfa78e', q='#a07a68', m='#2b2122')
SMOKY = dict(PERSIAN, h='#b4b7bf', l='#878b97', o='#636774', s='#474b58', x='#1f222b', d='#2a2d37', A='#646876', B='#474a57', C='#343743', D='#262933',
             W='#e9eaee', w='#c3c6d0', v='#9094a3', y='#646979')
GOLDEN = dict(PERSIAN, h='#ecc88f', l='#c79a62', o='#9b7148', s='#6f4f38', x='#33231f', d='#472f28', A='#8d6545', B='#684733', C='#4d352b', D='#392824',
              W='#fdecc8', w='#ecd0a0', v='#c09a6c', y='#85664b')
GRAY = dict(PALE, h='#b9b8ba', l='#97969b', o='#787880', s='#5b5c67', x='#363842', d='#54555f', A='#8b8a90', B='#6b6b74', C='#53545e', D='#40414b',
            E='#a9c95f', Z='#6f9440', n='#ec8f8d', p='#e8b0a4', q='#bd8580', m='#4d3f47')
BLUE = dict(GRAY, h='#c3cedb', l='#9aa9bb', o='#78889c', s='#596a7f', x='#343f51', d='#66768a', A='#8696a9', B='#66778c', C='#516075', D='#3f4c5f')
DARK = dict(GRAY, h='#b3b0ad', l='#8f8c8b', o='#706e70', s='#525158', x='#2b2b33', d='#35353d', A='#7a787a', B='#58575d', C='#424249', D='#303038')

# fluff: how far tufts stick out. fat: added to the body. tail: its thickness, start and end.
CATS = dict(
 persian1=dict(kind='persian', name='True to the photos', coat=PERSIAN, fluff=2, fat=.7, tail=(3.0, 3.6), stripes=True),
 persian2=dict(kind='persian', name='Maximum fluff', coat=dict(PERSIAN, h='#e0cfae', l='#b9a583', o='#8d7a62'), fluff=3, fat=2.3, tail=(4.2, 5.6), stripes=False, ruff=True),
 persian3=dict(kind='persian', name='Smoky', coat=SMOKY, fluff=2, fat=.9, tail=(3.0, 3.8), stripes=False, dark=True),
 persian4=dict(kind='persian', name='Golden, big eyes', coat=GOLDEN, fluff=1, fat=.8, tail=(3.2, 3.8), stripes=True, big=True),
 gray1=dict(kind='gray', name='True to the photos', coat=GRAY, fat=0, tail=(2.1, 2.0), stripes=1, rings=True, patch=True),
 gray2=dict(kind='gray', name='Clean and simple', coat=BLUE, fat=.2, tail=(2.2, 2.1), stripes=0, rings=False, patch=False, big=True),
 gray3=dict(kind='gray', name='Bold tabby', coat=DARK, fat=.1, tail=(2.3, 2.3), stripes=2, rings=True, patch=True),
 gray4=dict(kind='gray', name='Round and sleepy', coat=dict(GRAY, h='#d6c8b6', l='#b3a290', o='#91816f', s='#6e6157', x='#3a322f', d='#6a5c52', A='#998875', B='#77685a', C='#5c5047', D='#463d38'), fat=1.5, tail=(2.7, 2.5), stripes=1, rings=True, patch=True, lids=True),
)
K = CATS['persian1']

# ---- fur
def tufts(m, size, step=6, lean=(-.45, .7), keep=None):
    """Add pointed locks around the edge of a shape. They lean back and down, the way long fur hangs."""
    if not size: return m
    o = m.copy(); h, w = m.shape; pts = max(cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len)[:, 0].astype(float); n = len(pts)
    for i in range(0, n, step):
        p = pts[i]; t = pts[(i + 2) % n] - pts[i - 2]; q = np.array((t[1], -t[0])); q = q / (np.hypot(*q) + 1e-6)
        if m[int(np.clip(p[1] + q[1] * 2, 0, h - 1)), int(np.clip(p[0] + q[0] * 2, 0, w - 1))]: q = -q
        tip = p + q * size * .8 + np.array(lean) * size * .8; t = t / (np.hypot(*t) + 1e-6)
        if keep and not keep(*tip): continue
        o |= fill(o, [p + t * 1.8 + .5, tip + .5, p - t * 1.8 + .5], False)
    return o
def edge(g, ch='k'):
    """The dark outline. Unlike cat.py's it leaves the tips of the fur alone."""
    m = (g != '.') & (g != ch); g[(cv2.dilate(m.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))) > 0) & (g == '.')] = ch
def finish(g): edge(g) if K['kind'] == 'persian' else C.outline(g)
def locks(g, m, seed, ch, only, n=16):
    """A few short strands inside the fur, so a big shape does not look smooth."""
    r = np.random.RandomState(seed); ys, xs = np.where(m)
    for i in r.permutation(len(xs))[:n]: x, y = xs[i], ys[i]; dots(g, [(x, y), (x - 1, y + 1), (x - 1, y + 2)], ch, only)

# ---- heads. The map is the left half: D dark crown, M main fur, P pale ruff, I inside the ear
FLAT = """
...kk.........
..kIMk...kkkkk
..kIIMkkkDDDDD
..kIIMMMDDDDDD
..kPIMMMDDDDDD
..kPMMMMDDDDDD
..kPMMMMDMDDMD
.kPPMMMMDMDDMD
.kPPMMMMMDMDMD
kPPPMMMMMMMDMD
kPPPMMMMMMMMMM
.kPPPMMMMMMMMM
kPPPPMMMMMMMMM
kPPPPPMMMMMMMM
.kPPPPPMMMMPPP
kPPPPPPPPPPPPP
.kkPPPPPPPPPPP
..kPPPPPPPPPPP
...kkPPkPPPPPP
.....kk.kkPPkP
..........kk.k
""".strip("\n").split('\n')
RUFF = """
.....kk.........
....kIMk...kkkkk
....kIIMkkkDDDDD
....kIIMMMDDDDDD
...kPPIMMMDDDDDD
...kPPMMMMDDDDDD
.kkPPPMMMMDMDDMD
..kPPPMMMMDMDDMD
.kPPPPMMMMMDMDMD
kPPPPPMMMMMMMDMD
.kPPPPMMMMMMMMMM
.kPPPPPMMMMMMMMM
kPPPPPPMMMMMMMMM
.kPPPPPPMMMMMMMM
.kPPPPPPPMMMMPPP
kPPPPPPPPPPPPPPP
.kkPPPPPPPPPPPPP
..kPPPPPPPPPPPPP
.kPPPPPPPPPPPPPP
..kkPPkPPPPPPPPP
....kk.kPPPkPPPP
........kkk.kkPP
..............kk
""".strip("\n").split('\n')
def shade(t, m, keys, T, cuts=(.42, .05, -.42)):
    o = np.full(m.shape, keys[-1], dtype='<U1')
    for k, c in list(zip(keys[:-1], cuts))[::-1]: o[T > c] = k
    t[m] = o[m]
def persian_head(g, x, y, dx=0, blink=0, mood='calm', stripes=True):
    M = RUFF if K.get('ruff') else FLAT; Z = np.array([list(r + r[::-1]) for r in M]); h, w = Z.shape; t = grid(w, h); T = tone(Z != '.', 9.); c = w // 2 - 1 + dx; big = bool(K.get('big'))
    shade(t, Z == 'M', 'hlos', T, (.5, .0, -.5)); shade(t, Z == 'P', 'WWwv', T, (.5, .05, -.5)); shade(t, Z == 'D', 'ABCD', T, (.55, .1, -.45)); t[Z == 'I'] = 'p'; t[Z == 'k'] = 'k'
    if K.get('dark'): shade(t, (Z == 'M') & (np.mgrid[0:h, 0:w][0] < 13), 'ABCD', T, (.5, -.05, -.6))
    if not K.get('dark'): dots(t, [(c - 1, 6), (c - 1, 7), (c + 2, 6), (c + 2, 7), (c - 1, 5), (c + 2, 5)], 'h', 'lABCDos')
    # flat face: the nose sits between the eyes, with a dark bar over it and a short pale muzzle right below
    for r, a in ((12, 3), (13, 5), (14, 6), (15, 6), (16, 5)):
        for i in range(c - a, c + a + 2):
            if t[r, i] not in 'k.': t[r, i] = 'w' if i > c + a - 1 or r == 16 else 'W'
    L, R = c - 6, c + 5; u = min(1, C.LOOK[0])
    for X, side_ in ((L, -1), (R, 1)):
        if blink: dots(t, [(X - 1, 11), (X, 12), (X + 1, 12), (X + 2, 11)], 'e'); continue
        w_ = 4 if big else 3; X0 = X - (big and side_ < 0); top = 9 if big else 10     # round copper eyes under a heavy dark lid
        for a in range(w_):
            for b in range(4 if big else 3): t[top + b, X0 + a] = 'Z' if b == (3 if big else 2) else 'E'
        dots(t, [(X0 + a, top - 1) for a in range(w_)] + [(X0 - 1 if side_ < 0 else X0 + w_, top)], 'x')
        px = X0 + 1; dots(t, [(px + a, top + b - u * (b > 0)) for a in range(w_ - 2) for b in range(3 if big else 2)] + ([(px, top + 2)] if not big and not u else []), 'e'); dots(t, [(X0 + (1 if big else 0), top)], 'g')
        if mood == 'focus': dots(t, [(X0 + a, top) for a in range(w_)], 'x')
    dots(t, [(c, 9), (c + 1, 9), (c - 1, 10), (c + 2, 10)], 'x'); dots(t, [(c, 10), (c + 1, 10)], 'n'); dots(t, [(c, 11), (c + 1, 11)], 'x')
    if mood == 'open': dots(t, [(c, 12), (c + 1, 12), (c - 1, 13), (c + 2, 13), (c - 1, 14), (c + 2, 14), (c, 15), (c + 1, 15)], 'm'); dots(t, [(c, 13), (c + 1, 13), (c, 14), (c + 1, 14)], 'q')
    else: dots(t, [(c, 12), (c + 1, 12), (c - 1, 13), (c + 2, 13), (c - 2, 14), (c + 3, 14)], 'm')
    if K['stripes']: dots(t, [(3, 11), (4, 12), (5, 12), (w - 4, 11), (w - 5, 12), (w - 6, 12)], 's', 'lhoWwv')
    C.stamp(g, [''.join(r) for r in t], x + 12 - w // 2, y)
def gray_head(g, x, y, dx=0, blink=0, mood='calm', stripes=True):
    up = K.get('ears', 0); S = [list(r) for r in C.SHELL]; S = S[:3] + [S[3]] * up + S[3:]; h = len(S); t = grid(24, h); C.stamp(t, [''.join(r) for r in S], 0, 0); c = 11 + dx; big = bool(K.get('big'))
    Y = lambda r: r + up
    # white wedge: a point on the forehead, widening past the eyes to take in the whole muzzle and chin
    for r, (a, b) in {6: (0, 0), 7: (0, 0), 8: (-1, 1), 9: (-1, 1), 10: (-2, 2), 11: (-3, 3), 12: (-7, 7), 13: (-8, 8), 14: (-9, 9), 15: (-12, 12), 16: (-12, 12), 17: (-12, 12)}.items():
        for i in range(max(0, c + a), min(24, c + b + 2)):
            if t[Y(r), i] not in 'k.': t[Y(r), i] = 'v' if r == 17 and i > c + 4 else 'w' if r == 17 or i > c + 8 else 'W'
    if K['stripes']: dots(t, [(c - 3, Y(5)), (c - 3, Y(6)), (c - 2, Y(7)), (c + 4, Y(5)), (c + 4, Y(6)), (c + 3, Y(7)), (c, Y(5)), (c + 1, Y(5))], 'd', 'hlos'); dots(t, [(2, Y(11)), (3, Y(11)), (21, Y(11)), (20, Y(11))], 'd', 'hlos')
    if K['stripes'] == 2: dots(t, [(c - 6, Y(5)), (c - 6, Y(6)), (c - 5, Y(7)), (c + 7, Y(5)), (c + 7, Y(6)), (c + 6, Y(7)), (2, Y(9)), (3, Y(9)), (21, Y(9)), (20, Y(9)), (3, Y(13)), (2, Y(13))], 'd', 'hlos')
    L, R = c - 6, c + 5; u = C.LOOK[0]
    for X in (L, R):
        if blink: dots(t, [(X - 1, Y(11)), (X, Y(12)), (X + 1, Y(12)), (X + 2, Y(11))], 'e'); continue
        top = Y(10)
        rows = 4 if big else 3
        if big: top -= 1
        for a in range(3):
            for b in range(rows): t[top + b, X + a] = 'Z' if b == rows - 1 else 'E'
        if not K.get('lids'): dots(t, [(X + a, top - 1) for a in range(3)], 'x')
        dots(t, [(X - 1 if X < c else X + 3, top)], 'x')
        dots(t, [(X + 1, top + b - (u > 0 and b > 0)) for b in range(rows - 1)] + ([(X + 1, top + 2)] if not u else []), 'e'); dots(t, [(X, top)], 'g')
        if K.get('lids') or mood == 'focus': dots(t, [(X + a, top) for a in range(3)], 'x'); dots(t, [(X, top + 1)], 'g')
    dots(t, [(c, Y(12)), (c + 1, Y(12))], 'n')
    if mood == 'open': dots(t, [(c, Y(13)), (c + 1, Y(13)), (c - 1, Y(14)), (c + 2, Y(14)), (c, Y(15)), (c + 1, Y(15))], 'm'); dots(t, [(c, Y(14)), (c + 1, Y(14))], 'q')
    else: dots(t, [(c, Y(13)), (c + 1, Y(13)), (c - 1, Y(14)), (c + 2, Y(14)), (c - 2, Y(13)), (c + 3, Y(13))], 'm')
    C.stamp(g, [''.join(r) for r in t], x, y - up)
def head(*a, **k): (persian_head if K['kind'] == 'persian' else gray_head)(*a, **k)

# ---- bodies
def limb(g, P, far=0, front=False):
    fur = K['kind'] == 'persian'; r0, r1 = (3.4, 2.8) if fur else (2.5 + K['fat'] * .3, 2.1 + K['fat'] * .2); m = stroke(g, P, r0, r1); Q = smooth(P, 14, False); e = Q[-1]; Y, X = np.mgrid[0:g.shape[0], 0:g.shape[1]]
    if fur:
        paint(g, m, 'osss' if far else 'loos', (.6, .1, -.45), R=3.2, line='d'); b = m & ((X + .5 - e[0]) ** 2 + (Y + .5 - e[1]) ** 2 <= 4.2 ** 2); paint(g, b, 'CCDD' if far else 'ABCD', (.5, .05, -.45), R=2.8, line=None); return
    paint(g, m, 'osss' if far else 'hlos', (.55, .05, -.42), R=2.6); r = 40 if front else 6.2
    paint(g, m & ((X + .5 - e[0]) ** 2 + (Y + .5 - e[1]) ** 2 <= r * r), 'wvvy' if far else 'WWwv', (.5, .05, -.45), R=2.4, line=None)
    if front and not far and K['patch']: x, y = Q[int(len(Q) * .22)]; p = m & (((X + .5 - x) / 3) ** 2 + ((Y + .5 - y) / 2.3) ** 2 <= 1); paint(g, p, 'lloo' if K['stripes'] < 2 else 'ooss', (.5, .05, -.45), R=2.4, line=None)
def tail(g, P, line='x'):
    a, b = K['tail']; m = stroke(g, P, a, b); Q = smooth(P, 14, False); Y, X = np.mgrid[0:g.shape[0], 0:g.shape[1]]
    if K['kind'] == 'persian':
        m = tufts(m, min(2, K['fluff']), 7, (-.3, .5)); paint(g, m, 'ABCD', (.5, .05, -.45), R=a); k = Q[int(len(Q) * .55)]
        if not K.get('dark'): locks(g, m, 5, 'o', 'ABC', 5)
        return m
    paint(g, m, 'hlos', (.45, -.05, -.5), R=2.2, line=line)
    if K['rings']:
        s = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; i = ((X[..., None] + .5 - Q[:, 0]) ** 2 + (Y[..., None] + .5 - Q[:, 1]) ** 2).argmin(-1); D = s[i]; g[m & (D % 4 < (1.6 if K['stripes'] == 2 else 1.2)) & (D > 4)] = 'd'; tip = m & (D > s[-1] - 2.6); paint(g, tip, 'BCDD', (.45, -.05, -.5), R=2.2, line=None)
    return m
def side(rump, mid, chest, hd, near, far, tl, dx=2, blink=0, mood='calm', W=64, H=44, rr=(5.6, 6.2), **_):
    pad = 4; mv = lambda P: [(x + pad, y + pad) for x, y in P]; g = grid(W + 2 * pad, H + 2 * pad); rump, mid, chest = mv((rump, mid, chest)); near = [mv(P) for P in near]; far = [mv(P) for P in far]; tl = mv(tl); fur = K['kind'] == 'persian'; f = K['fat']; Y, X = np.mgrid[0:g.shape[0], 0:g.shape[1]]
    for i, P in enumerate(far): limb(g, P, 1, i == 1)
    tail(g, tl); S = smooth([rump, mid, chest], 14, False); b = stroke(g, [rump, mid, chest], rr[0] + f, rr[1] + f)
    i = ((X[..., None] + .5 - S[:, 0]) ** 2 + (Y[..., None] + .5 - S[:, 1]) ** 2).argmin(-1); tv = np.gradient(S, axis=0); tv /= np.hypot(*tv.T)[:, None] + 1e-9; up = (X + .5 - S[i, 0]) * tv[i, 1] - (Y + .5 - S[i, 1]) * tv[i, 0]; al = i / (len(S) - 1)   # up: height above the middle of the body, al: 0 at the rump, 1 at the chest
    if fur:
        b = tufts(b, K['fluff']); paint(g, b, 'hlos', (.6, .12, -.36), R=7); paint(g, b & (up > (.6 if not K.get('dark') else -2) + np.sin(al * 16) * .7), 'ABCD', (.6, .2, -.3), R=7, line=None)
        locks(g, b & (up < 0), 8, 's', 'hlo', 5)
        if K['stripes']: g[b & (up > -3) & (up < 3) & (np.abs((al * 5 + up * .12) % 1 - .5) < .13) & (al < .8)] = 'd'
    else:
        paint(g, b, 'hlos', (.6, .12, -.36), R=6); lo = b & ((up < -2.2 + al * 1.6) | (al > .93)); paint(g, lo, 'WWwv', (.6, -.05, -.4), R=6, line=None)
        if K['stripes']: st = b & ~lo & (up > (.6 if K['stripes'] == 1 else -2)) & (np.abs((al * 6 + up * .1) % 1 - .5) < (.12 if K['stripes'] == 1 else .19)) & (al < .85); g[st] = 'd'
    limb(g, near[0])
    limb(g, near[1], 0, True)
    if fur:         # the ruff hangs from the neck over the shoulder
        r = 6.4 + (1.2 if K.get('ruff') else 0); q = tufts(stroke(g, [(chest[0] - 1, chest[1] - 2), (chest[0] + 2, chest[1] + 1)], r - .6, r - 1), K['fluff'], 5, (-.2, .9)); paint(g, q, 'WWwv' if not K.get('dark') else 'Wwvy', (.7, .15, -.35), R=6, line='s'); locks(g, q, 4, 'v', 'Ww', 5)
    head(g, int(hd[0]) + pad, int(hd[1]) + pad, dx, blink, mood); finish(g); return g
def ground(g, y): g[y:] = '.'
def sit(tl=0, blink=0):
    P = 4; g = grid(42 + 2 * P, 40 + 2 * P); fur = K['kind'] == 'persian'; o = lambda *a: [(x + P, y + P) for x, y in a]; f = K['fat']; base = 37 + P
    T = [o((13, 34), (7.6, 35), (4.4, 31.4), (5, 27), (3.4, 23)), o((13, 34), (7.6, 35), (4.2, 31.6), (4, 27.4), (6, 23.6))][tl % 2]
    if fur: T = [o((14, 33.4), (7, 33), (2.6, 29.6), (3, 25.4)), o((14, 33.4), (7, 33), (2.4, 30), (1.8, 26))][tl % 2]
    m = tail(g, T); ground(g, base)
    B = o((16, 18), (27, 17.4), (30, 23), (29.6, 31), (28, 37), (12, 37), (8.6 - f, 33.8), (10.6 - f, 25.6)); body = fill(g, B)
    if fur:
        body = tufts(body, K['fluff'], 6); ground(g, base); body[base:] = False; paint(g, body, 'hlos', (.6, .1, -.36), R=8); Y, X = np.mgrid[0:g.shape[0], 0:g.shape[1]]
        paint(g, body & (X - P < 15.5 + 1.2 * np.sin(Y * .9)) & (Y - P < 31), 'ABCD', (.6, .1, -.4), R=8, line=None); locks(g, body, 6, 'o', 'AB', 5)
        if K['stripes']: dots(g, [(a + P, b + P) for a, b in ((11, 25), (12, 25), (13, 26), (10, 29), (11, 29), (12, 30), (13, 30))], 'd', 'ABhlo')
        for x0, fr in ((24.6, 1), (19.4, 0)):
            leg = fill(g, o((x0, 26), (x0 + 5.4, 26), (x0 + 5.6, 37), (x0 - .4, 37)), False); paint(g, leg, 'losS'.replace('S', 's') if fr else 'hlos', (.4, -.1, -.5), R=3); bt = leg & (Y >= base - 4); paint(g, bt, 'BCDD' if fr else 'ABCD', (.4, -.05, -.5), R=2.6, line=None)
        bib = tufts(fill(g, o((18, 17), (30, 17), (31.4, 22), (29.4, 28), (24.6, 30.6), (19.4, 27.6))), min(2, K['fluff']), 5, (-.1, .9)); paint(g, bib, 'WWwv' if not K.get('dark') else 'Wwvy', (.6, .0, -.42), R=6, line='s'); locks(g, bib, 4, 'v', 'Ww', 6)
        ha = tufts(fill(g, o((8.4 - f, 33), (11, 28), (16, 27.6), (19.6, 32), (20, 37), (9.6, 37))), 1, 7); ha[base:] = False; paint(g, ha, 'hloo', (.62, .15, -.42), R=5, line='d'); locks(g, ha, 9, 's', 'lo', 4)
        pw = fill(g, o((13.6, 34.4), (19.8, 34), (21.4, 35.6), (20.8, 37.4), (13, 37.4))); pw[base:] = False; paint(g, pw, 'ABCD', (.35, -.2, -.7), R=2.4, line='s'); ground(g, base)
    else:
        paint(g, body, 'hlos', (.6, .1, -.36), R=7); Y, X = np.mgrid[0:g.shape[0], 0:g.shape[1]]
        bib = fill(g, o((18, 17), (29.4, 17), (30.6, 23), (29.4, 30), (25, 31), (18.4, 27))); paint(g, bib & body, 'WWwv', (.6, .0, -.42), R=5, line=None)
        if K['stripes']:
            w = 1 if K['stripes'] == 1 else 2; g[body & ~bib & ((X + Y * 0 + (Y * .0)).astype(int) < 19 + P) & ((Y - P + (X - P) // 3) % 4 < w) & (Y - P > 20) & (Y - P < 31)] = 'd'
        for x0, fr in ((25.4, 1), (20.6, 0)):
            leg = fill(g, o((x0 + .4, 25), (x0 + 4.4, 25), (x0 + 4.6, 37), (x0, 37)), False); a = 24 + P; keep = g[a].copy(); paint(g, leg, 'wwvv' if fr else 'WWwv', (.4, -.1, -.5), R=2.6, line='v'); g[a] = keep; g[a + 1:a + 3][leg[a + 1:a + 3]] = 'w' if fr else 'W'
        if K['patch']: p = (((X + .5 - P - 21.2) / 2.3) ** 2 + ((Y + .5 - P - 24.6) / 3.2) ** 2 <= 1); paint(g, p, 'lloo' if K['stripes'] < 2 else 'ooss', (.5, .05, -.45), R=2.4, line=None)
        ha = fill(g, o((8.8, 32), (11.6, 27), (16.6, 27), (19.8, 31.6), (19.8, 36.6), (10.6, 36.6))); ha[base:] = False; paint(g, ha, 'hlos', (.5, .05, -.42), R=5)
        if K['stripes']: g[ha & ((Y - P + (X - P) // 3) % 4 < (1 if K['stripes'] == 1 else 2)) & (X - P < 16) & (Y - P < 34)] = 'd'
        pw = fill(g, o((13, 34), (19.6, 33.2), (21, 35.4), (20.6, 37.4), (12.4, 37.4))); pw[base:] = False; paint(g, pw, 'WWwv', (.5, .1, -.4), R=2.4, line='s'); ground(g, base)
        dots(g, [(a + P, b + P) for a, b in ((22, 36), (24, 36), (27, 36), (16, 36), (18, 36))], 'y', 'Wwv')
        s = g[17 + P:20 + P]; s[np.isin(s, ['W', 'w'])] = 'v'; s[np.isin(s, ['h', 'l', 'o'])] = 's'
    head(g, 11 + P, P, 0, blink); finish(g); return g
def loaf(blink=1):
    P = 4; g = grid(46 + 2 * P, 29 + 2 * P); fur = K['kind'] == 'persian'; o = lambda *a: [(x + P, y + P) for x, y in a]; Y, X = np.mgrid[0:g.shape[0], 0:g.shape[1]]; base = 28 + P; f = K['fat']
    b = fill(g, o((4.4 - f, 27.6), (3 - f, 21), (7, 13.4 - f), (16, 10 - f), (27, 11), (36, 15), (39.6, 20.6), (39.4, 26), (36, 28.6), (22, 28.6)))
    if fur:
        b = tufts(b, K['fluff']); b[base:] = False; paint(g, b, 'hlos', (.6, .12, -.34), R=9); paint(g, b & (Y - P < 18 + 1.3 * np.sin(X * .8)), 'ABCD', (.6, .12, -.34), R=9, line=None); locks(g, b, 3, 'o', 'AB', 9)
        q = tufts(fill(g, o((17, 17), (40, 17), (42, 23), (39, 28.6), (24, 28.8), (17, 25))), min(2, K['fluff']), 5, (0, .7)); q &= ~((X - P > 39) & (Y - P > 26)); q[base:] = False; paint(g, q, 'WWwv' if not K.get('dark') else 'Wwvy', (.5, -.1, -.6), R=6, line='s'); locks(g, q, 4, 'v', 'Ww', 8)
        b[20 + P:, :8 + P] = False; g[20 + P:, :8 + P] = '.'; tail(g, o((5, 23.6), (12, 25), (18, 25), (22, 24.6)))
    else:
        b[base:] = False; paint(g, b, 'hlos', (.6, .12, -.34), R=9)
        if K['stripes']: g[b & ((X - P + (Y - P) // 4) % 5 < K['stripes']) & (Y - P < 21) & (Y - P > 10) & (X - P > 4)] = 'd'
        q = fill(g, o((18, 18), (38, 18), (41, 23), (39, 28.6), (24, 28.8), (17, 25))); paint(g, q & b, 'WWwv', (.55, .0, -.4), R=5, line=None); dots(g, o((31, 24), (32, 25), (32, 26), (32, 27)), 'v', 'Wwv'); tail(g, o((6, 24.6), (12, 26), (19, 25.6), (25, 25)))
    ground(g, base); head(g, 17 + P, 3 + P, 1, blink); finish(g); return g

# ---- choosing a cat
_old = {n: getattr(C, n) for n in ('side', 'head', 'sit', 'loaf')}
def use(which):
    """Make every pose in cat.py draw this cat. use(None) goes back to the ginger one."""
    global K
    if which is None: [setattr(C, n, f) for n, f in _old.items()]; return
    K = CATS[which]; C.side, C.head, C.sit, C.loaf = side, head, sit, loaf
def paint_rgba(g):
    """Colour a pose. The poses from here have 4 spare pixels on every side of cat.py's grid, for the fur."""
    c = {**BASE, **COAT['gray'], **K['coat']}; o = np.zeros(g.shape + (4,), np.uint8)
    for k in np.unique(g):
        if k != '.': m = g == k; o[m, :3] = hx(c[k]); o[m, 3] = 255
    return o
# every pose, and the point in cat.py's grid that stands on the ground (the same numbers as sheet.py)
POSES = {**{f'run{i}': (lambda i=i: C.run(i), 31, 40) for i in range(6)}, 'jump': (lambda: C.jump(), 26, 43), 'fall': (lambda: C.fall(), 24, 40), 'climb0': (lambda: C.climb(0), 30, 46), 'climb1': (lambda: C.climb(1), 30, 46),
         'sit0': (lambda: C.sit(0), 21, 38), 'sit1': (lambda: C.sit(1), 21, 38), 'blink': (lambda: C.sit(0, 1), 21, 38), **{f'perch{i}': (lambda i=i: C.perch(i), 27, 40) for i in range(3)}, 'look': (lambda: C.crouch(1), 30, 40), 'bat': (lambda: C.bat(), 27, 40)}
def cell(pose):
    """One pose in the 72 x 64 cell the game uses, standing on 34, 48."""
    f, ox, oy = POSES[pose]; a = paint_rgba(f()); o = np.zeros((64, 72, 4), np.uint8); x, y = 34 - ox - 4, 48 - oy - 4
    ys, xs = np.where(a[..., 3] > 0); q = (ys + y >= 0) & (ys + y < 64) & (xs + x >= 0) & (xs + x < 72)
    if not q.all(): print('  cut off:', pose, int((~q).sum()), 'pixels')
    o[ys[q] + y, xs[q] + x] = a[ys[q], xs[q]]; return o
if __name__ == '__main__':
    from PIL import Image
    out = sys.argv[1] if len(sys.argv) > 1 else 'out/cats'; os.makedirs(out, exist_ok=True)
    for n in CATS: use(n); Image.fromarray(np.hstack([cell(p) for p in POSES])).save(f'{out}/{n}.png')
