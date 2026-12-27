"""The playable cats, all drawn from real ones: Wonton, a Persian, Charlie, a gray tabby and white, and Biscuit, an orange tabby with a flat face and short fur.
They reuse every pose in cat.py, at the same height and with the feet in the same places. Matt chose the designs, so keep the pictures the same when changing this file.
Run:  python3 art/cats.py [folder]   draws each cat's poses into that folder (out/cats by default).
From other code:  use('wonton'), then call the poses, and colour them with paint_rgba()."""
import os, sys
import numpy as np, cv2
import cat as C
from cat import grid, fill, stroke, tone, paint, dots, smooth, BASE, COAT, hx

# Colours. hlos: main fur, light to dark. ABCD: dark fur (crown, back, tail, boots). Wwvy: pale fur. x: inner lines, d: stripes, E and Z: eyes, n: nose, p: inside the ears, m and q: mouth
WONTON_FACE = dict(h='#8c7c67', l='#695c4d', o='#4e453c', s='#3b342f', x='#1b181a', d='#252021', A='#483e38', B='#342d2a', C='#292423', D='#201c1d',
                   W='#bfae91', w='#96866f', v='#6a5f51', y='#4c443b', E='#d07a34', Z='#8c431f', n='#9a5b52', p='#c09a80', q='#8d6458', m='#211b1d')
WONTON_BODY = dict(WONTON_FACE, h='#93816b', l='#77695a', o='#5f5447', s='#463d36', d='#332b28', W='#b3a287', w='#93846e', v='#73675a', y='#574e44')
CHARLIE = dict(h='#b9b8ba', l='#97969b', o='#787880', s='#5b5c67', x='#363842', d='#54555f', A='#8b8a90', B='#6b6b74', C='#53545e', D='#40414b',
               W='#fffdf3', w='#f1e9df', v='#c6ccdc', y='#929cb8', E='#a9c95f', Z='#6f9440', n='#ec8f8d', p='#e8b0a4', q='#bd8580', m='#4d3f47')
BISCUIT = dict(h='#f3b36c', l='#e08a41', o='#c4682c', s='#934720', x='#44231a', d='#8a3f1c', A='#dc8038', B='#bd6028', C='#97471f', D='#72351b',
               W='#f8cd92', w='#e9a660', v='#c97f42', y='#9f5c30', E='#d6a23e', Z='#94692a', n='#dd7f6c', p='#efb9a0', q='#a8584c', m='#44231c')
P = 4       # spare pixels on every side of cat.py's grid, for the fur
moved = lambda *a: [(x + P, y + P) for x, y in a]
mesh = lambda g: np.mgrid[0:g.shape[0], 0:g.shape[1]]
def edge(g):
    """The dark outline. Unlike cat.py's it leaves the tips of the fur alone."""
    m = (g != '.') & (g != 'k'); g[(cv2.dilate(m.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))) > 0) & (g == '.')] = 'k'
def nearest(g, Q):
    """For every pixel, which point of the path Q is closest."""
    Y, X = mesh(g); return ((X[..., None] + .5 - Q[:, 0]) ** 2 + (Y[..., None] + .5 - Q[:, 1]) ** 2).argmin(-1)
def length(Q): return np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]
def spine(g, rump, mid, chest):
    """For every pixel: how far along the body it is (0 rump, 1 chest), and how far above the middle of the body."""
    Y, X = mesh(g); S = smooth([rump, mid, chest], 14, False); i = nearest(g, S); t = np.gradient(S, axis=0); t /= np.hypot(*t.T)[:, None] + 1e-9
    return i / (len(S) - 1), (X + .5 - S[i, 0]) * t[i, 1] - (Y + .5 - S[i, 1]) * t[i, 0]

# ---- Wonton: long fur
def tufts(m, size=2, step=5, lean=(-.45, .7)):
    """Add pointed locks around the edge of a shape. They lean back and down, the way long fur hangs."""
    o = m.copy(); h, w = m.shape; pts = max(cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len)[:, 0].astype(float); n = len(pts)
    for i in range(0, n, step):
        p = pts[i]; t = pts[(i + 2) % n] - pts[i - 2]; q = np.array((t[1], -t[0])); q = q / (np.hypot(*q) + 1e-6)
        if m[int(np.clip(p[1] + q[1] * 2, 0, h - 1)), int(np.clip(p[0] + q[0] * 2, 0, w - 1))]: q = -q
        tip = p + q * size * .8 + np.array(lean) * size * .8; t = t / (np.hypot(*t) + 1e-6); o |= fill(o, [p + t * 1.8 + .5, tip + .5, p - t * 1.8 + .5], False)
    return o
def locks(g, m, seed, ch, only, n):
    """A few short strands inside the fur, so a big shape does not look smooth."""
    r = np.random.RandomState(seed); ys, xs = np.where(m)
    for i in r.permutation(len(xs))[:n]: x, y = xs[i], ys[i]; dots(g, [(x, y), (x - 1, y + 1), (x - 1, y + 2)], ch, only)
def fur(g, m, seed, n):
    """Ticked fur: short light and dark strands."""
    locks(g, m, seed, 'd', 'hloA', n); locks(g, m, seed + 1, 'l', 'osBCD', n); locks(g, m, seed + 2, 's', 'hlo', n // 2)
def stripes(g, m, along, up):
    """Thin stripes that curve with the ribs and break up toward the belly. along runs down the body in pixels, up is the height above its middle."""
    q = m & ((along + np.abs(up) * .35 + .6 * np.sin(up * 1.3)) % 5 < 1.5) & (up > -5.5) & ~((up < -1) & ((along * 3 + up * 2) % 7 < 2)); g[q & np.isin(g, list('hlos'))] = 'd'; g[q & np.isin(g, list('AB'))] = 'D'; locks(g, m, 61, 'h', 'los', 5)
def plume(g, path, ringed=None):
    """The tail: fullest past the middle, narrowing at the tip, with faint rings."""
    a, b = 3.4, 4.4; Q = smooth(path, 14, False); n = len(Q); m = np.any([stroke(g, [q, q], a + (b - a) * min(1, i / n / .6) - max(0, i / n - .72) * b * 1.5, sm=False) for i, q in enumerate(Q)], 0)
    m = tufts(m, 2, 7, (-.3, .5)); paint(g, m, 'ABCD', (.5, .05, -.45), R=a); locks(g, m, 5, 'o', 'ABC', 5)
    Q = smooth(ringed or path, 14, False); s = length(Q); D = s[nearest(g, Q)]; g[m & (D % 4.6 > 2.8) & (D > 2) & (D < s[-1] - 3)] = 's'
def wonton_limb(g, path, far=0):
    m = stroke(g, path, 3.4, 2.8); e = smooth(path, 14, False)[-1]; Y, X = mesh(g); D = np.hypot(X + .5 - e[0], Y + .5 - e[1])
    paint(g, m, 'osss' if far else 'loos', (.6, .1, -.45), R=3.2, line='d'); g[m & (D > 5) & (D % 3.6 < 1.4)] = 'C'; paint(g, m & (D <= 4.2), 'CCDD' if far else 'ABCD', (.5, .05, -.45), R=2.8, line=None)
# the head is a map of the left half: D dark crown, M main fur, P pale cheeks, I inside the ear
HEAD = """
............kkkk
.........kkkDDDD
..kk...kkDDDDDDD
..kIkkkDDDDDDDDD
..kIIDDDDDDDDDDD
...kIDDMDDMMDDDD
...kPMMDDMMDDMDD
..kPPMMMDMMDDMDD
..kPPMMMDMMMDMMD
.kPPMMMMMMMMDMMD
.kPPMMMMMMMMMMDD
.kPPMMMMMMMMMMMM
kPPPMMMMMMMMMMMM
kPPPMMMMMMMMMMMM
kPPPPMMMMMMMMMMM
kPPPPPMMMMMMMMMM
kPPPPPPMMMMMMMMM
.kPPPPPPPPMMMMMM
.kPPPPPPPPPPPPPP
..kkPPPPPPPPPPPP
....kkPPkPPPPPPP
......kk.kPPkPPP
..........kk.kkk
""".strip('\n').split('\n')
# loose hairs around the face: (row, length) down the left and right cheeks, then how far from the middle under the chin. The two sides differ on purpose
LEFT, RIGHT, CHIN = ((9, 1), (12, 2), (15, 1), (17, 2)), ((8, 1), (11, 1), (14, 2), (17, 1)), (-9, -3, 6)
def fuzz(Z):
    """Grow the loose hairs out of the cheeks and chin, and draw the outline again around them. Gives the map and where the hairs are."""
    m = (Z != '.') & (Z != 'k'); new = np.zeros_like(m)
    for sd, T in ((-1, LEFT), (1, RIGHT)):
        for row, n in T:
            xs = np.where(m[row])[0]; x = xs.min() if sd < 0 else xs.max()
            for i in range(1, n + 1):
                new[row + i * i // 4, x + sd * i] = True
                if i < n: new[row - 1, x + sd * i] = True          # thicker at the root
    for d in CHIN: x = Z.shape[1] // 2 + d; new[np.where(m[:, x])[0].max() + 1, x] = True
    new &= ~m; full = m | new; Z = Z.copy(); Z[Z == 'k'] = '.'; Z[new] = 'P'; Z[(cv2.dilate(full.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))) > 0) & ~full] = 'k'; return Z, new
def shade(t, m, keys, T, cuts):
    o = np.full(m.shape, keys[-1], dtype='<U1')
    for k, c in list(zip(keys[:-1], cuts))[::-1]: o[T > c] = k
    t[m] = o[m]
def wonton_head(g, x, y, dx=0, blink=0, mood='calm', stripes=True):
    """A round dome over heavy cheeks: tiny ears out at the corners, eyes low and far apart, and the nose level between them."""
    Z = np.pad(np.array([list(r + r[::-1]) for r in HEAD]), ((0, 5), (5, 5)), constant_values='.'); h, w = Z.shape; t = grid(w, h); c = w // 2 - 1 + dx
    if dx:          # turn the forehead stripes and the dome with the face
        q = Z.copy()
        for r in range(4, 13):
            for i in range(13, w - 13): q[r, i] = Z[r, i - dx] if Z[r, i - dx] in 'DM' else Z[r, i]
        Z = q
    Z, hair = fuzz(Z); T = tone(Z != '.', 10.)
    shade(t, Z == 'M', 'hlos', T, (.62, .05, -.5)); shade(t, Z == 'P', 'Wwwv', T, (.62, .12, -.42)); shade(t, Z == 'D', 'ABCD', T, (.72, .35, -.45)); t[Z == 'I'] = 'p'; t[Z == 'k'] = 'k'
    both = lambda Q, k, only='hlosWwvABCD': dots(t, [(c - a, b) for a, b in Q] + [(c + a + 1, b) for a, b in Q], k, only)         # the same on both sides of the nose
    both([(9, 11), (10, 11), (11, 11), (9, 13), (10, 13), (11, 14), (12, 14), (9, 15), (10, 16), (11, 17), (12, 17)], 'd')        # cheek stripes, running back from the eyes
    both([(a, b) for b, n in ((13, 3), (14, 4), (15, 4)) for a in range(n)], 'h'); both([(3, 14), (3, 15), (4, 15), (2, 16), (3, 16)], 'd')      # short muzzle with dark smudges beside the mouth
    both([(0, 16), (1, 16), (0, 17), (1, 17), (2, 17)], 'W'); both([(0, 18), (1, 18)], 'w')           # pale chin
    both([(4, 13), (5, 14), (6, 14)], 'd')                                                            # dark line from the eye to the mouth
    for sd, Q in ((-1, LEFT), (1, RIGHT)):      # strands running in from the edge, so the cheeks look brushed and not smooth
        for row, n in Q:
            xs = np.where((Z[row] != '.') & (Z[row] != 'k') & ~hair[row])[0]; x0 = xs.min() if sd < 0 else xs.max()
            dots(t, [(x0, row), (x0 - sd, row - 1)], 'v' if sd < 0 else 'y', 'Wwv'); dots(t, [(x0 - sd * a, row + 1) for a in range(1 + n)], 'W' if sd < 0 else 'w', 'wvy')
    u = min(1, C.LOOK[0])
    for sd in (-1, 1):
        X = c - 7 if sd < 0 else c + 6
        if blink: dots(t, [(X - 1, 12), (X, 13), (X + 1, 13), (X + 2, 13), (X + 3, 12)], 'e'); continue
        t[11:13, X:X + 3] = 'E'; t[13, X:X + 3] = 'Z'
        dots(t, [(X + a, 10) for a in range(-1, 4)] + [(X - 1, 11), (X + 3, 11)] + [(X - 1 if sd > 0 else X + 3, 12), (X + (0 if sd > 0 else 2), 13)], 'x')
        dots(t, [(X + 1, 11), (X + 1, 12 - u)], 'e'); dots(t, [(X, 11)], 'g')
        if mood == 'focus': dots(t, [(X + a, 11) for a in range(3)], 'x')
    both([(0, 10), (1, 10), (1, 11), (0, 13), (0, 11), (1, 12)], 'x'); both([(0, 12)], 'n')
    if mood == 'open': both([(0, 14), (1, 15), (1, 16), (0, 17)], 'm'); both([(0, 15), (0, 16)], 'q')
    else: both([(0, 14), (1, 15), (2, 15)], 'm')
    x += 12 - w // 2; H, W = g.shape; body = g != '.'
    for j in range(h):
        for i in range(w):
            if t[j, i] == '.' or not (0 <= y + j < H and 0 <= x + i < W): continue
            k = t[j, i]
            if k == 'k' and j > 13 and body[y + j, x + i]: k = 's' if (i + j) % 5 else 'v'          # the cheeks run into the ruff: no hard line there
            g[y + j, x + i] = k
def with_head(g, *a):
    """Move everything drawn so far onto the body's own colours, then add the head and the outline."""
    for k in np.unique(g):
        if k not in '.k': g[g == k] = chr(ord(k) + 256)
    wonton_head(g, *a); edge(g); return g
def wonton_side(rump, mid, chest, hd, near, far, tl, dx=2, blink=0, mood='calm', W=64, H=44, rr=(5.6, 6.2)):
    """Legs go in first and the long coat hangs over them, so they look short."""
    g = grid(W + 2 * P, H + 2 * P); rump, mid, chest = moved(rump, mid, chest)
    for q in far: wonton_limb(g, moved(*q), 1)
    plume(g, moved(*tl))
    for q in near: wonton_limb(g, moved(*q))
    al, up = spine(g, rump, mid, chest); b = tufts(stroke(g, [rump, mid, chest], rr[0] + 1.7, rr[1] + 1.7)); paint(g, b, 'loos', (.55, .1, -.4), R=8, line='d')
    paint(g, b & (up > 3.6 + np.sin(al * 21) * 1.1), 'ABCD', (.75, .3, -.35), R=8, line=None); fur(g, b, 31, 5); stripes(g, b, al * 22, up)         # dark along the spine
    q = tufts(stroke(g, [(chest[0] - 2, chest[1] - 2), (chest[0] + 2, chest[1] + 1)], 6.4, 6.2), lean=(-.2, .9)); paint(g, q, 'wwvy', (.7, .15, -.4), R=7, line=None); fur(g, q, 41, 6)      # ruff
    return with_head(g, int(hd[0]) + P, int(hd[1]) + P + 1, dx, blink, mood)
def wonton_sit(tl=0, blink=0):
    g = grid(42 + 2 * P, 40 + 2 * P); base = 37 + P; Y, X = mesh(g); x_, y_ = X - P, Y - P
    plume(g, moved((15, 33), (8, 33.6), *(((2.2, 31.6), (.4, 27.8)) if tl % 2 else ((2.6, 31), (1.4, 26.6)))), moved((15, 33), (8, 33.6), (2.4, 31.3), (.8, 27))); g[base:] = '.'
    b = tufts(fill(g, moved((15, 15), (27, 15), (31.4, 22), (31.4, 30), (30.4, 37), (9, 37), (5.9, 32), (8.3, 24)))); b[base:] = False; paint(g, b, 'loos', (.55, .1, -.4), R=9, line='d')
    paint(g, b & (x_ < 10.68 + 1.6 * np.sin(y_ * 1.1)), 'ABCD', (.8, .4, -.3), R=9, line=None); fur(g, b & (x_ < 22), 32, 5); stripes(g, b & (x_ < 21), y_ * 1. + 2, 13. - x_)
    for a, far in ((25.4, 1), (20.2, 0)):         # short front legs
        l = fill(g, moved((a, 28), (a + 5, 28), (a + 5.4, 37), (a - .4, 37)), False); paint(g, l, 'osss' if far else 'loos', (.4, -.1, -.5), R=3, line='d'); paint(g, l & (Y >= base - 3), 'BCDD' if far else 'ABCD', (.4, -.05, -.5), R=2.6, line=None)
    w = fill(g, moved((13, 34.6), (18, 34), (20, 35.6), (19.6, 37.4), (12.4, 37.4))); w[base:] = False; paint(g, w, 'ABCD', (.35, -.2, -.7), R=2.4, line='d')         # hind paw
    q = tufts(fill(g, moved((15, 17), (31, 17), (32.4, 23), (30, 29.6), (25, 32), (19, 29.6), (15.4, 24))), step=4, lean=(-.1, .9)); q[base:] = False; paint(g, q, 'wwvy', (.6, .05, -.45), R=7, line='s'); fur(g, q, 42, 9)      # ruff
    g[base:] = '.'; return with_head(g, 11 + P, 1 + P, 0, blink)
def wonton_loaf(blink=1):
    g = grid(46 + 2 * P, 29 + 2 * P); base = 28 + P; Y, X = mesh(g); f = .1
    b = tufts(fill(g, moved((2.6 - f, 28), (1.4 - f, 21), (6, 12.6 - f), (16, 8.6 - f), (28, 10), (38, 15), (41, 21), (39, 28)))); b[base:] = False; paint(g, b, 'loos', (.5, .05, -.45), R=10)
    paint(g, b & (Y - P < 15 + 1.6 * np.sin(X * .9)), 'ABCD', (.8, .4, -.3), R=10, line=None); fur(g, b, 33, 6); stripes(g, b, X * 1., 18. - Y)
    q = tufts(fill(g, moved((14, 16), (41, 16), (42, 22), (38, 28.8), (18, 28.8), (13.4, 24))), step=4, lean=(0, .8)); q[base:] = False; q &= ~(X - Y > 12) | (Y - P < 24); paint(g, q, 'wwvy', (.5, -.1, -.6), R=8, line='s'); fur(g, q, 43, 9)
    w = fill(g, moved((22, 26.6), (26, 25), (31, 26), (31, 29), (22, 29))); w[base:] = False; paint(g, w, 'ABCD', (.3, -.2, -.7), R=2.4, line='d')
    plume(g, moved((3.6, 24), (9, 25.4), (13, 25.6))); g[base:] = '.'; return with_head(g, 17 + P, 2 + P, 1, blink)

# ---- Charlie: short fur, cat.py's own head shape
def charlie_head(g, x, y, dx=0, blink=0, mood='calm', stripes=True):
    t = grid(24, 19); C.stamp(t, C.SHELL, 0, 0); c = 11 + dx
    # white wedge: a point on the forehead, widening past the eyes to take in the whole muzzle and chin
    for r, a in {6: 0, 7: 0, 8: 1, 9: 1, 10: 2, 11: 3, 12: 7, 13: 8, 14: 9, 15: 12, 16: 12, 17: 12}.items():
        for i in range(max(0, c - a), min(24, c + a + 2)):
            if t[r, i] not in 'k.': t[r, i] = 'v' if r == 17 and i > c + 4 else 'w' if r == 17 or i > c + 8 else 'W'
    dots(t, [(c - 3, 5), (c - 3, 6), (c - 2, 7), (c + 4, 5), (c + 4, 6), (c + 3, 7), (c, 5), (c + 1, 5), (2, 11), (3, 11), (21, 11), (20, 11)], 'd', 'hlos')
    u = C.LOOK[0]
    for X in (c - 6, c + 5):
        if blink: dots(t, [(X - 1, 11), (X, 12), (X + 1, 12), (X + 2, 11)], 'e'); continue
        t[10:12, X:X + 3] = 'E'; t[12, X:X + 3] = 'Z'; dots(t, [(X + a, 9) for a in range(3)] + [(X - 1 if X < c else X + 3, 10)], 'x')
        dots(t, [(X + 1, 10), (X + 1, 11 - (u > 0))] + ([] if u else [(X + 1, 12)]), 'e'); dots(t, [(X, 10)], 'g')
        if mood == 'focus': dots(t, [(X + a, 10) for a in range(3)], 'x'); dots(t, [(X, 11)], 'g')
    dots(t, [(c, 12), (c + 1, 12)], 'n')
    if mood == 'open': dots(t, [(c, 13), (c + 1, 13), (c - 1, 14), (c + 2, 14), (c, 15), (c + 1, 15)], 'm'); dots(t, [(c, 14), (c + 1, 14)], 'q')
    else: dots(t, [(c, 13), (c + 1, 13), (c - 1, 14), (c + 2, 14), (c - 2, 13), (c + 3, 13)], 'm')
    C.stamp(g, [''.join(r) for r in t], x, y)
def charlie_limb(g, path, far=0, front=False):
    """Front legs are white all the way up, with a gray patch on the near shoulder. Hind legs have a white sock."""
    m = stroke(g, path, 2.5, 2.1); Q = smooth(path, 14, False); e = Q[-1]; Y, X = mesh(g); paint(g, m, 'osss' if far else 'hlos', (.55, .05, -.42), R=2.6)
    paint(g, m if front else m & ((X + .5 - e[0]) ** 2 + (Y + .5 - e[1]) ** 2 <= 6.2 ** 2), 'wvvy' if far else 'WWwv', (.5, .05, -.45), R=2.4, line=None)
    if front and not far: x, y = Q[int(len(Q) * .22)]; paint(g, m & (((X + .5 - x) / 3) ** 2 + ((Y + .5 - y) / 2.3) ** 2 <= 1), 'lloo', (.5, .05, -.45), R=2.4, line=None)
def charlie_tail(g, path):
    m = stroke(g, path, 2.1, 2.); Q = smooth(path, 14, False); s = length(Q); D = s[nearest(g, Q)]; paint(g, m, 'hlos', (.45, -.05, -.5), R=2.2)
    g[m & (D % 4 < 1.2) & (D > 4)] = 'd'; paint(g, m & (D > s[-1] - 2.6), 'BCDD', (.45, -.05, -.5), R=2.2, line=None)
def charlie_side(rump, mid, chest, hd, near, far, tl, dx=2, blink=0, mood='calm', W=64, H=44, rr=(5.6, 6.2)):
    g = grid(W + 2 * P, H + 2 * P); rump, mid, chest = moved(rump, mid, chest)
    for i, q in enumerate(far): charlie_limb(g, moved(*q), 1, i == 1)
    charlie_tail(g, moved(*tl)); al, up = spine(g, rump, mid, chest); b = stroke(g, [rump, mid, chest], *rr); paint(g, b, 'hlos', (.6, .12, -.36), R=6)
    white = b & ((up < -2.2 + al * 1.6) | (al > .93)); paint(g, white, 'WWwv', (.6, -.05, -.4), R=6, line=None); g[b & ~white & (up > .6) & (np.abs((al * 6 + up * .1) % 1 - .5) < .12) & (al < .85)] = 'd'
    for i, q in enumerate(near): charlie_limb(g, moved(*q), 0, i == 1)
    charlie_head(g, int(hd[0]) + P, int(hd[1]) + P, dx, blink, mood); C.outline(g); return g
def charlie_sit(tl=0, blink=0):
    g = grid(42 + 2 * P, 40 + 2 * P); base = 37 + P; Y, X = mesh(g); x_, y_ = X - P, Y - P; bars = (y_ + x_ // 3) % 4 < 1
    charlie_tail(g, moved((13, 34), (7.6, 35), *(((4.2, 31.6), (4, 27.4), (6, 23.6)) if tl % 2 else ((4.4, 31.4), (5, 27), (3.4, 23))))); g[base:] = '.'
    body = fill(g, moved((16, 18), (27, 17.4), (30, 23), (29.6, 31), (28, 37), (12, 37), (8.6, 33.8), (10.6, 25.6))); paint(g, body, 'hlos', (.6, .1, -.36), R=7)
    bib = fill(g, moved((18, 17), (29.4, 17), (30.6, 23), (29.4, 30), (25, 31), (18.4, 27))); paint(g, bib & body, 'WWwv', (.6, .0, -.42), R=5, line=None); g[body & ~bib & (x_ < 19) & bars & (y_ > 20) & (y_ < 31)] = 'd'
    for a, far in ((25.4, 1), (20.6, 0)):       # front legs, far one first
        l = fill(g, moved((a + .4, 25), (a + 4.4, 25), (a + 4.6, 37), (a, 37)), False); r = 24 + P; keep = g[r].copy(); paint(g, l, 'wwvv' if far else 'WWwv', (.4, -.1, -.5), R=2.6, line='v'); g[r] = keep; g[r + 1:r + 3][l[r + 1:r + 3]] = 'w' if far else 'W'
    paint(g, ((X + .5 - P - 21.2) / 2.3) ** 2 + ((Y + .5 - P - 24.6) / 3.2) ** 2 <= 1, 'lloo', (.5, .05, -.45), R=2.4, line=None)         # shoulder patch
    ha = fill(g, moved((8.8, 32), (11.6, 27), (16.6, 27), (19.8, 31.6), (19.8, 36.6), (10.6, 36.6))); ha[base:] = False; paint(g, ha, 'hlos', (.5, .05, -.42), R=5); g[ha & bars & (x_ < 16) & (y_ < 34)] = 'd'
    w = fill(g, moved((13, 34), (19.6, 33.2), (21, 35.4), (20.6, 37.4), (12.4, 37.4))); w[base:] = False; paint(g, w, 'WWwv', (.5, .1, -.4), R=2.4, line='s'); g[base:] = '.'
    dots(g, moved((22, 36), (24, 36), (27, 36), (16, 36), (18, 36)), 'y', 'Wwv'); s = g[17 + P:20 + P]; s[np.isin(s, ['W', 'w'])] = 'v'; s[np.isin(s, ['h', 'l', 'o'])] = 's'        # toes, and the shadow under the chin
    charlie_head(g, 11 + P, P, 0, blink); C.outline(g); return g
def charlie_loaf(blink=1):
    g = grid(46 + 2 * P, 29 + 2 * P); Y, X = mesh(g); x_, y_ = X - P, Y - P; base = 28 + P
    b = fill(g, moved((4.4, 27.6), (3, 21), (7, 13.4), (16, 10), (27, 11), (36, 15), (39.6, 20.6), (39.4, 26), (36, 28.6), (22, 28.6))); b[base:] = False; paint(g, b, 'hlos', (.6, .12, -.34), R=9); g[b & ((x_ + y_ // 4) % 5 < 1) & (y_ < 21) & (y_ > 10) & (x_ > 4)] = 'd'
    q = fill(g, moved((18, 18), (38, 18), (41, 23), (39, 28.6), (24, 28.8), (17, 25))); paint(g, q & b, 'WWwv', (.55, .0, -.4), R=5, line=None); dots(g, moved((31, 24), (32, 25), (32, 26), (32, 27)), 'v', 'Wwv')
    charlie_tail(g, moved((6, 24.6), (12, 26), (19, 25.6), (25, 25))); g[base:] = '.'; charlie_head(g, 17 + P, 3 + P, 1, blink); C.outline(g); return g

# ---- Biscuit: a bold tabby, with a flat face like Wonton's on a narrower head, and a sturdy, short-haired body
# the left half of the head: M main fur, P pale cheeks, I inside the ear, O back of the ear
BISCUIT_HEAD = """
..kOOk.......
..kOOOk......
..kOOOk......
..kOIOOkkkkkk
..kIIIOOMMMMM
.kOIIOOOMMMMM
.kOOOOOMMMMMM
.kMMMMMMMMMMM
.kMMMMMMMMMMM
.kMMMMMMMMMMM
kMMMMMMMMMMMM
kMMMMMMMMMMMM
kMMMMMMMMMMMM
kMMMMMMMMMMMM
kPMMMMMMMMMMM
kPPMMMMMMMMMM
kPPPMMMMMMMMM
.kPPPPPMMMMMM
..kPPPPPPPPMM
...kkPPPPPPPP
.....kkPPPPPP
.......kkkkkk
""".strip('\n').split('\n')
def biscuit_head(g, x, y, dx=0, blink=0, mood='calm', stripes=True):
    Z = np.pad(np.array([list(r + r[::-1]) for r in BISCUIT_HEAD]), ((0, 1), (1, 1)), constant_values='.'); h, w = Z.shape; t = grid(w, h); c = w // 2 - 1 + dx; T = tone(Z != '.', 10.)
    shade(t, Z == 'M', 'hlos', T, (.6, .0, -.6)); shade(t, Z == 'P', 'Wwwv', T, (.62, .12, -.42)); shade(t, Z == 'O', 'ABCD', T, (.7, .2, -.4)); t[Z == 'I'] = 'p'; t[Z == 'k'] = 'k'
    both = lambda Q, k, only='hlosWwvyABCD': dots(t, [(c - a, b) for a, b in Q] + [(c + a + 1, b) for a, b in Q], k, only)         # the same on both sides of the nose
    both([(0, 4), (0, 5), (0, 6), (2, 5), (2, 6), (3, 7), (3, 8), (5, 4), (5, 5), (6, 6), (6, 7), (1, 4), (3, 5), (3, 6), (6, 5), (9, 7), (9, 8)], 'd')       # stripes, running down into the frown
    for row in (12, 15):        # and two on each cheek
        xs = np.where((Z[row] != '.') & (Z[row] != 'k'))[0]; dots(t, [(q, row) for a in (1, 2, 3) for q in (xs.min() + a, xs.max() - a)], 'd', 'hlosWwvyABCD')
    both([(a, b) for b, n in ((14, 4), (15, 5), (16, 4)) for a in range(n)], 'w'); both([(1, 14), (2, 14), (3, 14), (0, 18), (1, 18), (0, 19)], 'W')         # short muzzle and chin
    both([(0, 9), (1, 9), (0, 10), (1, 10), (2, 11), (2, 12), (2, 13), (3, 13), (4, 14)], 's')       # dark smudge above and beside the nose
    for sd in (-1, 1):
        X = c - 6 if sd < 0 else c + 5; near = X + 3 if sd < 0 else X - 1; far = X - 1 if sd < 0 else X + 3        # near and far: the pixels beside the eye, seen from the nose
        if blink: dots(t, [(X - 1, 12), (X, 13), (X + 1, 13), (X + 2, 13), (X + 3, 12)], 'x'); continue
        t[11:13, X:X + 3] = 'E'; t[13, X:X + 3] = 'Z'; dots(t, [(X + a, 10) for a in range(3)] + [(near, 11), (far, 11), (far, 12), (near + sd, 13)], 'x'); dots(t, [(X + 1, 11), (X + 1, 12)], 'e'); dots(t, [(X, 11)], 'g')        # a heavy lid
        if mood == 'focus': dots(t, [(X + a, 11) for a in range(3)], 'x')
    both([(0, 11), (1, 11)], 'x'); both([(0, 12), (1, 12), (0, 13)], 'n')
    if mood == 'open': both([(0, 14), (1, 15), (1, 16), (0, 17)], 'm'); both([(0, 15), (0, 16)], 'q')
    else: both([(0, 14), (0, 15), (1, 16), (2, 16), (3, 17)], 'm')         # the mouth turns down
    x += 12 - w // 2; H, W = g.shape; body = g != '.'
    for j in range(h):
        for i in range(w):
            if t[j, i] != '.' and 0 <= y + j < H and 0 <= x + i < W: g[y + j, x + i] = 's' if t[j, i] == 'k' and j > 16 and body[y + j, x + i] else t[j, i]
def bars(g, m, D, step, wide, lo=0, hi=1e9, ch='d'): g[m & (D % step < wide) & (D > lo) & (D < hi)] = ch
def biscuit_limb(g, path, far=0):
    m = stroke(g, path, 3.3, 2.7); e = smooth(path, 14, False)[-1]; Y, X = mesh(g); D = np.hypot(X + .5 - e[0], Y + .5 - e[1])
    paint(g, m, 'osss' if far else 'hlos', (.6, .1, -.45), R=3.2); bars(g, m, D, 3.6, 1.1, 5, ch='s' if far else 'd'); paint(g, m & (D <= 3.6), 'vvyy' if far else 'Wwvy', (.5, .05, -.45), R=2.8, line=None)
def biscuit_tail(g, path):
    Q = smooth(path, 14, False); m = stroke(g, path, 2.7, 3.); s = length(Q); D = s[nearest(g, Q)]; paint(g, m, 'hlos', (.5, .05, -.45), R=2.8)
    bars(g, m, D, 4.4, 1.5, 2, s[-1] - 3); paint(g, m & (D > s[-1] - 2.4), 'ABCD', (.5, .05, -.45), R=2.8, line=None)
def biscuit_side(rump, mid, chest, hd, near, far, tl, dx=2, blink=0, mood='calm', W=64, H=44, rr=(5.6, 6.2)):
    g = grid(W + 2 * P, H + 2 * P); rump, mid, chest = moved(rump, mid, chest)
    for q in far: biscuit_limb(g, moved(*q), 1)
    biscuit_tail(g, moved(*tl)); al, up = spine(g, rump, mid, chest); b = stroke(g, [rump, mid, chest], rr[0] + 1.3, rr[1] + 1.2); paint(g, b, 'hlos', (.6, .12, -.4), R=7)
    paint(g, b & (up > 3.4 + np.sin(al * 17) * .8), 'ABCD', (.7, .2, -.35), R=7, line=None); paint(g, b & (up < -4.2), 'Wwvy', (.6, -.05, -.5), R=7, line=None)        # darker back, paler belly
    bars(g, b & (up > -2.5) & (al < .85), al * 22 + np.abs(up) * .3, 5.2, 1.3); locks(g, b, 31, 'h', 'lo', 5); locks(g, b, 32, 's', 'lo', 3)
    for q in near: biscuit_limb(g, moved(*q))
    q = stroke(g, [(chest[0], chest[1] - 2), (chest[0] + 2, chest[1] + 1)], 5.6, 5.4); paint(g, q, 'hlos', (.7, .1, -.45), R=6, line=None); locks(g, q, 41, 'W', 'hlo', 4)       # thick neck
    biscuit_head(g, int(hd[0]) + P, int(hd[1]) + P + 1, dx, blink, mood); edge(g); return g
def biscuit_sit(tl=0, blink=0):
    g = grid(42 + 2 * P, 40 + 2 * P); base = 37 + P; Y, X = mesh(g); x_, y_ = X - P, Y - P; slant = y_ + (x_ // 3) * 1.
    biscuit_tail(g, moved((14, 34), (8, 34.2), *(((3.4, 31.8), (2.4, 27.6)) if tl % 2 else ((3.6, 31.2), (3.4, 26.6))))); g[base:] = '.'
    b = fill(g, moved((15, 16), (27, 16), (30.6, 22), (30.6, 30), (29.6, 37), (9.6, 37), (6.8, 32), (9, 24.4))); b[base:] = False; paint(g, b, 'hlos', (.6, .1, -.4), R=8)
    paint(g, b & (x_ < 10.6 + 1.2 * np.sin(y_ * 1.1)), 'ABCD', (.8, .3, -.3), R=8, line=None); bars(g, b & (x_ < 17) & (y_ > 19) & (y_ < 26), slant, 4, 1.); locks(g, b & (x_ < 20), 32, 'h', 'lo', 4)
    paint(g, fill(g, moved((16, 17), (30, 17), (31, 23), (29, 29), (25, 31), (19, 29), (16, 24))), 'Wwvy', (.75, .15, -.5), R=7, line=None)        # chest
    for a, far in ((25, 1), (20, 0)):       # front legs, far one first
        l = fill(g, moved((a, 27), (a + 5, 27), (a + 5.4, 37), (a - .4, 37)), False); keep = g[26 + P:28 + P].copy(); paint(g, l, 'osss' if far else 'hlos', (.4, -.1, -.5), R=3)
        bars(g, l & (y_ > 28) & (y_ < 34), y_, 3, 1.)
        paint(g, l & (Y >= base - 3), 'wvyy' if far else 'Wwvy', (.4, -.05, -.5), R=2.6, line=None); g[26 + P:28 + P] = keep
    ha = fill(g, moved((8.6, 33), (11.4, 28), (16.4, 28), (19.4, 32), (19.4, 37), (10, 37))); ha[base:] = False; paint(g, ha, 'hlos', (.6, .1, -.42), R=5); bars(g, ha & (x_ < 16) & (y_ < 34), slant, 4, 1.)
    w = fill(g, moved((13, 34.4), (18.6, 33.8), (20.4, 35.6), (20, 37.4), (12.4, 37.4))); w[base:] = False; paint(g, w, 'Wwvy', (.45, 0, -.5), R=2.4, line='s')
    dots(g, moved((22, 36), (24, 36), (27, 36), (29, 36), (16, 36), (18, 36)), 'y', 'Wwv'); s = g[18 + P:22 + P]; s[np.isin(s, ['W', 'w'])] = 'v'; g[base:] = '.'       # toes, and the shadow under the chin
    biscuit_head(g, 11 + P, 1 + P, 0, blink); edge(g); return g
def biscuit_loaf(blink=1):
    g = grid(46 + 2 * P, 29 + 2 * P); base = 28 + P; Y, X = mesh(g); x_, y_ = X - P, Y - P
    b = fill(g, moved((3.4, 28), (2.2, 21), (6.4, 12.6), (16, 8.8), (28, 10), (37, 15), (40, 21), (38.6, 28))); b[base:] = False; paint(g, b, 'hlos', (.55, .1, -.4), R=9)
    paint(g, b & (y_ < 14.6 + 1.2 * np.sin(x_ * .9)), 'ABCD', (.8, .35, -.3), R=9, line=None); bars(g, b & (y_ < 21) & (y_ > 9), x_ + y_ // 4, 5, 1.2)
    q = fill(g, moved((17, 17), (40, 17), (41, 23), (38, 28.8), (20, 28.8), (16, 24))); q[base:] = False; paint(g, q, 'Wwvy', (.7, .0, -.5), R=7, line=None)
    for a in (24, 32): w = fill(g, moved((a, 26.4), (a + 2, 25), (a + 6, 25), (a + 7, 27), (a + 7, 29), (a, 29))); w[base:] = False; paint(g, w, 'Wwvy', (.4, 0, -.6), R=2.6, line='s')
    biscuit_tail(g, moved((4.6, 24.6), (10, 25.8), (17, 25.8))); g[base:] = '.'; biscuit_head(g, 17 + P, 3 + P, 1, blink); edge(g); return g

# ---- choosing a cat
CATS = dict(wonton=dict(face=WONTON_FACE, body=WONTON_BODY, side=wonton_side, head=wonton_head, sit=wonton_sit, loaf=wonton_loaf),
            charlie=dict(face=CHARLIE, body=CHARLIE, side=charlie_side, head=charlie_head, sit=charlie_sit, loaf=charlie_loaf),
            biscuit=dict(face=BISCUIT, body=BISCUIT, side=biscuit_side, head=biscuit_head, sit=biscuit_sit, loaf=biscuit_loaf))
GINGER = {n: getattr(C, n) for n in ('side', 'head', 'sit', 'loaf')}; K = CATS['wonton']
def use(which):
    """Make every pose in cat.py draw this cat. use(None) goes back to the ginger one."""
    global K
    if which: K = CATS[which]
    for n in GINGER: setattr(C, n, K[n] if which else GINGER[n])
def paint_rgba(g):
    """Colour a pose. The poses from here have P spare pixels on every side of cat.py's grid."""
    c = {**BASE, **K['face']}; b = {**BASE, **K['body']}; o = np.zeros(g.shape + (4,), np.uint8)
    for k in np.unique(g):
        if k != '.': m = g == k; o[m, :3] = hx(c[k] if ord(k) < 256 else b[chr(ord(k) - 256)]); o[m, 3] = 255
    return o
# every pose, and the point in cat.py's grid that stands on the ground (the same numbers as sheet.py)
POSES = {**{f'run{i}': (lambda i=i: C.run(i), 31, 40) for i in range(6)}, 'jump': (lambda: C.jump(), 26, 43), 'fall': (lambda: C.fall(), 24, 40), 'climb0': (lambda: C.climb(0), 30, 46), 'climb1': (lambda: C.climb(1), 30, 46),
         'sit0': (lambda: C.sit(0), 21, 38), 'sit1': (lambda: C.sit(1), 21, 38), 'blink': (lambda: C.sit(0, 1), 21, 38), **{f'perch{i}': (lambda i=i: C.perch(i), 27, 40) for i in range(3)}, 'look': (lambda: C.crouch(1), 30, 40), 'bat': (lambda: C.bat(), 27, 40)}
def cell(pose):
    """One pose in the 72 x 64 cell the game uses, standing on 34, 48."""
    f, ox, oy = POSES[pose]; a = paint_rgba(f()); o = np.zeros((64, 72, 4), np.uint8); x, y = 34 - ox - P, 48 - oy - P
    ys, xs = np.where(a[..., 3] > 0); q = (ys + y >= 0) & (ys + y < 64) & (xs + x >= 0) & (xs + x < 72)
    if not q.all(): print('  cut off:', pose, int((~q).sum()), 'pixels')
    o[ys[q] + y, xs[q] + x] = a[ys[q], xs[q]]; return o
if __name__ == '__main__':
    from PIL import Image
    out = sys.argv[1] if len(sys.argv) > 1 else 'out/cats'; os.makedirs(out, exist_ok=True)
    for n in CATS: use(n); Image.fromarray(np.hstack([cell(p) for p in POSES])).save(f'{out}/{n}.png')
