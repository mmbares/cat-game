"""Charlie (final design) and the designs for Wonton, a Persian, that are still being chosen between. Both are real cats.
They reuse every pose in cat.py, at the same height and with the feet in the same places.
Run:  python3 art/cats.py [folder]   draws each cat's poses into that folder (out/cats by default).
From other code:  use('charlie'), then call the poses, and colour them with paint_rgba()."""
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

# Wonton, second try. Fur close to the photos: ticked brown all over, a near-black crown and back, pale fur only at the cheeks and chin
WONTON = dict(h='#b8a88d', l='#93846d', o='#716453', s='#53493f', x='#262123', d='#352e2b', A='#5c5047', B='#3f3733', C='#312b2b', D='#262224',
              W='#e8dcc4', w='#c6b69a', v='#908170', y='#675c50', E='#d07a34', Z='#8c431f', n='#9a5b52', p='#c09a80', q='#8d6458', m='#211b1d', i='#f4ead6')
DEEP = dict(WONTON, h='#8c7c67', l='#695c4d', o='#4e453c', s='#3b342f', x='#1b181a', d='#252021', A='#483e38', B='#342d2a', C='#292423', D='#201c1d', W='#bfae91', w='#96866f', v='#6a5f51', y='#4c443b')
BOX = dict(WONTON, h='#c4a87c', l='#9c8058', o='#776046', s='#574636', x='#241d18', d='#33291f', A='#6b5740', B='#4e3f31', C='#392e28', D='#292220', W='#e3cda3', w='#bda27a', v='#937a59', y='#6a5743')
WINDOW = dict(WONTON, h='#a5a29f', l='#7d7a79', o='#5b595b', s='#434246', x='#1d1d22', d='#29292e', A='#56555a', B='#404045', C='#302f35', D='#242429', W='#dedbd6', w='#aeaaa6', v='#7f7c7c', y='#57555a', E='#c47a3c', p='#9f8a80')
SOFA = dict(WONTON, h='#c8975a', l='#a37240', o='#7c532f', s='#593a26', x='#251a18', d='#382620', A='#6d4a30', B='#4f3527', C='#3a2822', D='#2a1f1e', W='#e6bf85', w='#bf9058', v='#93683f', y='#67482f', E='#dd8434')

# fluff: how far tufts stick out. fat: added to the body. tail: its thickness, start and end.
CATS = dict(
 persian1=dict(kind='persian', name='True to the photos', coat=PERSIAN, fluff=2, fat=.7, tail=(3.0, 3.6), stripes=True),
 persian2=dict(kind='persian', name='Maximum fluff', coat=dict(PERSIAN, h='#e0cfae', l='#b9a583', o='#8d7a62'), fluff=3, fat=2.3, tail=(4.2, 5.6), stripes=False, ruff=True),
 persian3=dict(kind='persian', name='Smoky', coat=SMOKY, fluff=2, fat=.9, tail=(3.0, 3.8), stripes=False, dark=True),
 persian4=dict(kind='persian', name='Golden, big eyes', coat=GOLDEN, fluff=1, fat=.8, tail=(3.2, 3.8), stripes=True, big=True),
 wonton5=dict(kind='persian', new='chair', name='Chair', coat=WONTON, fluff=2, fat=1.6, tail=(3.4, 4.4), stripes=True),
 wonton6=dict(kind='persian', new='box', name='Box', coat=BOX, fluff=2, fat=1.8, tail=(3.4, 4.2), stripes=True, wide=True, whiskers=True),
 wonton7=dict(kind='persian', new='window', name='Window', coat=WINDOW, fluff=2, fat=2.0, tail=(3.8, 4.8), stripes=True, rim=True),
 wonton8=dict(kind='persian', new='sofa', name='Sofa', coat=SOFA, fluff=3, fat=2.2, tail=(4.0, 5.0), stripes=True, skirt=True, whiskers=True),
 # like 5, with other face shapes and patterns. pattern: how the body is marked. off: how far up the face sits on a shorter head
 wonton9=dict(kind='persian', new='chair', name='Moon face', coat=WONTON, fluff=2, fat=1.6, tail=(3.4, 4.4), stripes=True, head='MOON', pattern='saddle'),
 wonton10=dict(kind='persian', new='chair', name='Big jowls', coat=WONTON, fluff=2, fat=1.8, tail=(3.4, 4.4), stripes=True, head='JOWLS', pattern='bars'),
 wonton11=dict(kind='persian', new='chair', name='Wide and flat', coat=WONTON, fluff=2, fat=1.9, tail=(3.6, 4.6), stripes=False, head='WIDE', pattern='patches', off=-3),
 wonton12=dict(kind='persian', new='chair', name='Shaggy', coat=WONTON, fluff=3, fat=2.0, tail=(4.0, 5.2), stripes=False, head='SHAGGY', pattern='ticked'),
 # one face between Moon face and Big jowls, in darker fur, with each of the four patterns
 wonton13=dict(kind='persian', new='chair', name='Dark back', coat=DEEP, fluff=2, fat=1.7, tail=(3.4, 4.4), stripes=True, head='BACK', pattern='saddle'),
 wonton14=dict(kind='persian', new='chair', name='Striped', coat=DEEP, fluff=2, fat=1.7, tail=(3.4, 4.4), stripes=True, head='STRIPED', pattern='bars'),
 wonton15=dict(kind='persian', new='chair', name='Masked', coat=DEEP, fluff=2, fat=1.7, tail=(3.4, 4.4), stripes=False, head='MASKED', pattern='patches'),
 wonton16=dict(kind='persian', new='chair', name='Streaked', coat=DEEP, fluff=2, fat=1.7, tail=(3.4, 4.4), stripes=False, head='STREAKED', pattern='ticked'),
 # Striped again with a hairier edge to the face. fuzz: how hairy, see FUZZ
 wonton17=dict(kind='persian', new='chair', name='Light fuzz', coat=DEEP, fluff=2, fat=1.7, tail=(3.4, 4.4), stripes=True, head='STRIPED', pattern='bars', reach=4.6, fuzz=1),
 wonton18=dict(kind='persian', new='chair', name='Medium fuzz', coat=DEEP, fluff=2, fat=1.7, tail=(3.4, 4.4), stripes=True, head='STRIPED', pattern='bars', reach=4.6, fuzz=2),
 wonton19=dict(kind='persian', new='chair', name='Full fuzz', coat=DEEP, fluff=2, fat=1.7, tail=(3.4, 4.4), stripes=True, head='STRIPED', pattern='bars', reach=4.6, fuzz=3),
 # 17's face exactly, with other coats on the body. body: colours for everything but the head. coatp: the body's pattern, where pattern stays the face's
 wonton20=dict(kind='persian', new='chair', name='Soft stripes', coat=DEEP, body=dict(DEEP, h='#93816b', l='#77695a', o='#5f5447', s='#463d36', d='#332b28', W='#b3a287', w='#93846e', v='#73675a', y='#574e44'), fluff=2, fat=1.7, tail=(3.4, 4.4), stripes=True, head='STRIPED', pattern='bars', coatp='soft', fuzz=1),
 wonton21=dict(kind='persian', new='chair', name='Dark to light', coat=DEEP, body=dict(DEEP, h='#a5927a', l='#887863', o='#6b5e4f', s='#4d433a', d='#332c29', W='#c2b195', w='#a29178', v='#7f7160', y='#5f5549'), fluff=2, fat=1.7, tail=(3.4, 4.4), stripes=True, head='STRIPED', pattern='bars', coatp='shaded', fuzz=1),
 wonton22=dict(kind='persian', new='chair', name='Nearly black', coat=DEEP, body=dict(DEEP, h='#5f5548', l='#4a423a', o='#38322e', s='#2b2725', d='#1c191a', A='#3a3330', B='#2c2726', C='#232021', D='#1b191b', W='#8f806b', w='#6d6153', v='#4f473f', y='#3a3430'), fluff=2, fat=1.7, tail=(3.4, 4.4), stripes=True, head='STRIPED', pattern='bars', coatp='black', fuzz=1),
 wonton23=dict(kind='persian', new='chair', name='Dark legs and tail', coat=DEEP, body=dict(DEEP, h='#a18a6c', l='#86725a', o='#6d5d4b', s='#54483c', d='#3d342e', A='#3f3632', B='#2d2726', C='#242021', D='#1c1a1b', W='#b9a483', w='#9b886d', v='#7b6c59', y='#5e5346'), fluff=2, fat=1.7, tail=(3.4, 4.4), stripes=True, head='STRIPED', pattern='bars', coatp='points', fuzz=1),
 charlie=dict(kind='gray', name='Charlie', coat=GRAY, fat=0, tail=(2.1, 2.0), stripes=1, rings=True, patch=True),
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
BROAD = """
..........kkkkk
.kk....kkkDDDDD
.kIkkkkDDDDDDDD
.kIIDDDDDDDDDDD
..kIIDMDDDDDDDD
..kPIMMDMDDMDDM
..kPMMMDMDDMDDM
.kPPMMMMDMDDMDM
.kPPMMMMDMDDMDM
kPPMMMMMMDMMDMD
kPPMMMMMMMMMMDD
kPPPMMMMMMMMMMD
kPPPMMMMMMMMMMM
kPPPPMMMMMMMMMM
.kPPPMMMMMMMMMM
kPPPPPMMMMMMMMM
kPPPPPPMMMMMMMM
.kPPPPPPPMMMMMM
..kPPPPPPPPPPPP
..kkPPkPPPPPPPP
....kk.kPPkPPPP
........kk.kkPP
.............kk
""".strip('\n').split('\n')
HEADS = dict(MOON="""
...........kkkk
........kkkDDDD
......kkDDDDDDD
.kkk.kDDDDDDDDD
.kIIkDDDDDDDDDD
..kIIDMMDDMMDDD
..kIDMMMDDMMDDD
..kPMMMMDDMMMDD
.kPPMMMMMDDMMDD
.kPPMMMMMDDMMDD
kPPMMMMMMMMMMDD
kPPMMMMMMMMMMMM
kPPPMMMMMMMMMMM
kPPPMMMMMMMMMMM
kPPPPMMMMMMMMMM
kPPPPPMMMMMMMMM
.kPPPPPMMMMMMMM
.kPPPPPPPMMMMMM
..kPPPPPPPPPPPP
...kkPPPPPPPPPP
.....kkPPPPPPPP
.......kkkPPPPP
..........kkkkk
""", JOWLS="""
...........kkkkk
...kk...kkkDDDDD
...kIkkkDDDDDDDD
...kIIDDDDDDDDDD
....kIDMDDMDDMDD
....kPMMDDMDDMDD
....kPMMMDMMDMDD
...kPPMMMDMMDMMD
...kPMMMMMDMDMMD
..kPPMMMMMMMDMDD
..kPMMMMMMMMMMDD
.kPPMMMMMMMMMMMD
.kPPPMMMMMMMMMMM
kPPPPMMMMMMMMMMM
kPPPPPMMMMMMMMMM
kPPPPPPMMMMMMMMM
kPPPPPPPMMMMMMMM
kPPPPPPPPPMMMMMM
.kPPPPPPPPPPPPPP
.kkPPPkPPPPPPPPP
...kkk.kPPPkPPPP
........kkk.kkPP
..............kk
""", WIDE="""
..........kkkkkk
.kkk..kkkkDDDDDD
.kIIkkDDDDDDDDDD
..kIIDDDDDDDDDDD
..kIDDMMDDDMMDDD
.kPPMMMMMDDMMDDD
.kPPMMMMMMDMMMDD
kPPMMMDDDDDMMMDD
kPPMMDDDDDDDDDDD
kPPPMDDDDDDDDDDD
kPPPMMDDDDDDDDDD
.kPPPMMDDDDDDDDD
kPPPPPMMDDDMMMMM
kPPPPPPMMMMMMMMM
kPPPPPPPPMMMMMMM
.kPPPPPPPPPPPPPP
.kkPPkPPPPPPPPPP
...kk.kPPPkPPPPP
.......kkk.kPPPP
............kkkk
""", SHAGGY="""
...........kkkkk
.k......kkkDDDDD
.kk..kkkDDDDDDDD
.kIkkDDDDDDDDDDD
..kIIDMDDMDDMDDD
..kPIMMDDMDDMDDD
..kPPMMDMMDMMDDM
kkPPMMMDMMDMMDMM
.kPPMMMMMMDMMDMD
..kPPMMMMMMMMMDD
kkPPPMMMMMMMMMDD
.kPPPMMMMMMMMMMD
..kPPPMMMMMMMMMM
kkPPPPMMMMMMMMMM
.kPPPPPMMMMMMMMM
..kPPPPPMMMMMMMM
.kPPPPPPPMMMMMMM
kkPPPPPPPPPMMMMM
..kPPkPPPPPPPPPP
..kkk.kPPPPPPPPP
......kPPkPPPkPP
.......kk.kkk.kP
...............k
""")
HEADS = {k: v.strip('\n').split('\n') for k, v in HEADS.items()}
def blend(rows):
    """The head between Moon face and Big jowls: a round dome over heavy cheeks. rows fills in the forehead, and the eyes if it goes that far."""
    left = '...kI ...kP ..kPP ..kPP .kPPM .kPPM .kPPM kPPPM kPPPM kPPPP kPPPP'.split(); rows = rows.split(); rows += ['MMMMMMMMMMM', 'MMMMMMMMMMM', 'MMMMMMMMMMM', 'MMMMMMMMMMM', 'PMMMMMMMMMM'][len(rows) - 6:]
    return ['............kkkk', '.........kkkDDDD', '..kk...kkDDDDDDD', '..kIkkkDDDDDDDDD', '..kIIDDDDDDDDDDD'] + [a + b for a, b in zip(left, rows)] + ['kPPPPPPMMMMMMMMM', '.kPPPPPPPPMMMMMM', '.kPPPPPPPPPPPPPP', '..kkPPPPPPPPPPPP', '....kkPPkPPPPPPP', '......kk.kPPkPPP', '..........kk.kkk']
HEADS.update(BACK=blend('DDMMDDMMDDD MMMMDDMMMDD MMMMDDMMMDD MMMMMDDMMDD MMMMMDDMMDD MMMMMMMMMDD'), STRIPED=blend('DDMDDMMDDDD MMDDMMDDMDD MMMDMMDDMDD MMMDMMMDMMD MMMMMMMDMMD MMMMMMMMMDD'),
             MASKED=blend('DDMMDDDMMDD MMMMMDDMMDD MMMMMDDMMDD MMMMMMDMMDD MMMMDDDMMDD MMDDDDDDDDD MDDDDDDDDDD DDDDDDDDDDD DDDDDDDDDDD MDDDDDDDDDD PMMDDDMMMMM'), STREAKED=blend('DMDDMDDMDDD MDMDDMDDMDD MDMMDMMDMDD MMMMDMMDMMD MMMMMMMDMMD MMMMMMMMMDD'))
def wide_map(M):   # one more pixel of cheek on each side, from the eyes down
    return [('.' + a if i < 9 or i > 18 else a[0] + a[1] + a[1:] if a[0] == '.' else 'kP' + a[1:]) for i, a in enumerate(M)]
# loose hairs around the face: (row, length) down the left and right cheeks, then (distance from the middle, length) under the chin. The two sides differ on purpose
FUZZ = {1: (((9, 1), (12, 2), (15, 1), (17, 2)), ((8, 1), (11, 1), (14, 2), (17, 1)), ((-9, 1), (-3, 1), (6, 1))),
        2: (((7, 1), (9, 2), (11, 1), (13, 3), (15, 2), (17, 2)), ((8, 2), (10, 1), (12, 2), (14, 3), (16, 1), (18, 2)), ((-10, 2), (-6, 1), (-2, 1), (4, 1), (8, 2))),
        3: (((6, 2), (8, 2), (10, 3), (12, 2), (14, 4), (16, 3), (18, 3)), ((7, 2), (9, 3), (11, 2), (13, 3), (15, 4), (17, 2), (19, 2)), ((-11, 2), (-8, 2), (-4, 2), (0, 1), (5, 2), (9, 2)))}
def fuzz(Z, level, pad=5):
    """Grow locks of fur out of the cheeks and chin, curving down, and draw the outline again around them. Gives the map and where the locks are."""
    h, w = Z.shape; m = (Z != '.') & (Z != 'k'); L, R, B = FUZZ[level]; new = np.zeros_like(m); mid = w // 2
    for side_, T in ((-1, L), (1, R)):
        for row, n in T:
            xs = np.where(m[row])[0]; x = xs.min() if side_ < 0 else xs.max()
            for i in range(1, n + 1):
                y = row + (i * i) // 4
                if y < h: new[y, x + side_ * i] = True
                if i < n and y > 0: new[y - 1, x + side_ * i] = True          # thicker at the root
    for d, n in B:
        x = mid + d; y = np.where(m[:, x])[0].max()
        for i in range(1, n + 1):
            if y + i < h: new[y + i, x + (i > 1) * (1 if d > 0 else -1)] = True
    new &= ~m; full = m | new; Z = Z.copy(); Z[Z == 'k'] = '.'; Z[new] = 'P'
    e = (cv2.dilate(full.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))) > 0) & ~full; Z[e] = 'k'; return Z, new
def wonton_head(g, x, y, dx=0, blink=0, mood='calm', stripes=True):
    """Broad and flat: a dark dome, tiny ears out at the corners, eyes low and far apart with the nose level between them, heavy cheeks."""
    off = K.get('off', 0); y -= off if off > -3 else -2; M = HEADS[K['head']] if K.get('head') else wide_map(BROAD) if K.get('wide') else BROAD; Z = np.array([list(r + r[::-1]) for r in M]); pad = 5 if K.get('fuzz') else 0; Z = np.pad(Z, ((0, pad), (pad, pad)), constant_values='.'); h, w = Z.shape; t = grid(w, h); c = w // 2 - 1 + dx; hair = None
    if dx:          # turn the forehead stripes and the dome with the face
        q = Z.copy()
        for r in range(4, 13 + off):
            for i in range(8 + pad, w - 8 - pad): q[r, i] = Z[r, i - dx] if Z[r, i - dx] in 'DM' else Z[r, i]
        Z = q
    if pad: Z, hair = fuzz(Z, K['fuzz'])
    T = tone(Z != '.', 10.)
    shade(t, Z == 'M', 'hlos', T, (.62, .05, -.5)); shade(t, Z == 'P', 'WWwv' if K.get('rim') else 'Wwwv', T, (.62, .12, -.42)); shade(t, Z == 'D', 'ABCD', T, (.72, .35, -.45)); t[Z == 'I'] = 'p'; t[Z == 'k'] = 'k'
    if K.get('rim'): shade(t, (Z == 'M') & (np.abs(np.mgrid[0:h, 0:w][1] - c - .5) < 9), 'loss', T, (.62, .05, -.5))
    d = lambda P, k, only='hlosWwvABCD': dots(t, [(c + a, b + off) for a, b in P], k, only)
    both = lambda P: [(-a, b) for a, b in P] + [(a + 1, b) for a, b in P]
    if K.get('pattern') == 'bars': d(both([(9, 11), (10, 11), (11, 11), (9, 13), (10, 13), (11, 14), (12, 14), (9, 15), (10, 16), (11, 17), (12, 17)]), 'd')
    elif K.get('pattern') != 'ticked': d(both([(9, 12), (10, 12), (10, 14), (11, 15), (9, 14)]), 's')                                  # cheek stripes, running back from the eyes
    d(both([(a, b) for b, n in ((13, 3), (14, 4), (15, 4)) for a in range(n)]), 'h'); d(both([(3, 14), (3, 15), (4, 15), (2, 16), (3, 16)]), 'd')      # short muzzle with dark smudges beside the mouth
    d(both([(0, 16), (1, 16), (0, 17), (1, 17), (2, 17)]), 'W'); d(both([(0, 18), (1, 18)]), 'w')     # pale chin
    d(both([(4, 13), (5, 14), (6, 14)]), 'd')                                                        # dark line from the eye to the mouth
    if pad:         # strands running in from the edge, so the cheeks look brushed and not smooth
        L_, R_, _ = FUZZ[K['fuzz']]
        for sd, Q in ((-1, L_), (1, R_)):
            for row, n in Q:
                xs = np.where((Z[row] != '.') & (Z[row] != 'k') & ~hair[row])[0]; x0 = xs.min() if sd < 0 else xs.max()
                dots(t, [(x0 - sd * a, row - 1 + (a < 1)) for a in range(0, 1 + K['fuzz'])], 'v' if sd < 0 else 'y', 'Wwv'); dots(t, [(x0 - sd * a, row + 1) for a in range(0, 1 + n)], 'W' if sd < 0 else 'w', 'wvy')
    u = min(1, C.LOOK[0])
    for sd in (-1, 1):
        X = c - 7 if sd < 0 else c + 6
        if blink: dots(t, [(X - 1, 12 + off), (X, 13 + off), (X + 1, 13 + off), (X + 2, 13 + off), (X + 3, 12 + off)], 'e'); continue
        for a in range(3): t[11 + off, X + a] = 'E'; t[12 + off, X + a] = 'E'; t[13 + off, X + a] = 'Z'
        dots(t, [(X + a, 10 + off) for a in range(-1, 4)] + [(X - 1, 11 + off), (X + 3, 11 + off)] + [(X - 1 if sd > 0 else X + 3, 12 + off), (X + (0 if sd > 0 else 2), 13 + off)], 'x')
        dots(t, [(X + 1, 11 + off), (X + 1, 12 + off - u)], 'e'); dots(t, [(X, 11 + off)], 'g')
        if mood == 'focus': dots(t, [(X + a, 11 + off) for a in range(3)], 'x')
    d(both([(0, 10), (1, 10), (1, 11), (0, 13)]), 'x'); d(both([(0, 11), (1, 12)]), 'x'); d(both([(0, 12)]), 'n')
    if mood == 'open': d(both([(0, 14), (1, 15), (1, 16), (0, 17)]), 'm'); d(both([(0, 15), (0, 16)]), 'q')
    else: d(both([(0, 14), (1, 15), (2, 15)]), 'm')
    x += 12 - w // 2; H, W_ = g.shape
    body = g != '.'
    for j in range(h):
        for i in range(w):
            if t[j, i] == '.' or not (0 <= y + j < H and 0 <= x + i < W_): continue
            k = t[j, i]
            if k == 'k' and j > 13 + off and body[y + j, x + i]: k = 's' if (i + j) % 5 else 'v'          # the cheeks run into the ruff: no hard line there
            g[y + j, x + i] = k
    return [(x + c + a, y + b + off, x + c + e, y + f + off) for a, b, e, f in ((-7, 16, -17, 17), (-6, 18, -15, 21), (8, 16, 18, 17), (7, 18, 16, 21))]
def whiskers(g, L):
    for a, b, c, d in L if K.get('whiskers') and L else []:
        n = abs(c - a)
        for i in range(n + 1):
            x, y = int(round(a + (c - a) * i / n)), int(round(b + (d - b) * (i / n) ** 1.5))
            if 0 <= y < g.shape[0] and 0 <= x < g.shape[1] and (g[y, x] != '.' or i < n): g[y, x] = 'i'
def fur(g, m, seed, n, up=None):
    """Ticked fur: short light and dark strands that follow the way the coat hangs."""
    locks(g, m, seed, 'd', 'hloABWwv'[:4], n); locks(g, m, seed + 1, 'l', 'osBCD', n); locks(g, m, seed + 2, 's', 'hlo', n // 2)
def bodyp(): return K.get('coatp') or K.get('pattern')
def recolour(g):
    """Move everything drawn so far onto the body's own colours, before the head goes on."""
    if K.get('body'):
        for k in np.unique(g):
            if k not in '.k': g[g == k] = chr(ord(k) + 256)
def mark(g, m, along, up, only='hlosABCWwv'):
    """The coat's pattern on one part. along runs head to tail in pixels, up is the height above the middle of the part."""
    p = bodyp()
    if p == 'soft':             # thin stripes that curve with the ribs and break up toward the belly
        q = m & ((along + np.abs(up) * .35 + .6 * np.sin(up * 1.3)) % 5 < 1.5) & (up > -5.5) & ~((up < -1) & ((along * 3 + up * 2) % 7 < 2)); g[q & np.isin(g, list('hlos'))] = 'd'; g[q & np.isin(g, list('AB'))] = 'D'; locks(g, m, 61, 'h', 'los', 5)
    if p == 'shaded': e = 1.1 * np.sin(along * 1.7); g[m & (up > .4 + e) & np.isin(g, list('hlo'))] = 's'; g[m & (up < -3 + e) & np.isin(g, list('os'))] = 'l'; locks(g, m & (up < 1), 62, 'h', 'los', 10); locks(g, m, 63, 'd', 'los', 6)
    if p == 'black': locks(g, m, 64, 'h', 'losABCD', 5); locks(g, m, 65, 'l', 'osBCD', 9)
    if p == 'points': locks(g, m, 66, 's', 'hlo', 12); locks(g, m, 67, 'h', 'los', 8)
    if p == 'bars': q = m & ((along + up * .5) % 6 < 2.1) & np.isin(g, list(only)); g[q] = 'D'
    if p == 'patches': q = m & (np.sin(along * .62 + .6) + np.sin(up * .8 + along * .25) > .75) & np.isin(g, list('hlos')); g[q] = np.where((along + up)[q] % 5 < 2.5, 'B', 'C')
    if p == 'ticked': locks(g, m, 51, 'l', 'osABCD', 14); locks(g, m, 52, 'h', 'losABC', 7); locks(g, m, 53, 'C', 'hlosAB', 9)
def rings(g, m, P):
    if bodyp() == 'soft': pass
    elif bodyp() != 'bars': return
    Q = smooth(P, 14, False); a = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; Y, X = np.mgrid[0:g.shape[0], 0:g.shape[1]]; i = ((X[..., None] + .5 - Q[:, 0]) ** 2 + (Y[..., None] + .5 - Q[:, 1]) ** 2).argmin(-1); g[m & (a[i] % 4.6 > 2.8) & (a[i] > 2) & (a[i] < a[-1] - 3)] = 'l' if bodyp() == 'bars' else 's'
SADDLE = dict(soft=3.6, shaded=2.4, black=-2.5, points=9, saddle=-1.4, ticked=5, patches=3.2, bars=3)     # how far down the dark back reaches
def wonton_side(g, near, far, tl, rump, mid, chest, hd, rr, dx, blink, mood):
    """Legs go in first and the long coat hangs over them, so they look short."""
    f = K['fat']; Y, X = np.mgrid[0:g.shape[0], 0:g.shape[1]]
    for P in far: limb(g, P, 1)
    m = tail(g, tl); rings(g, m, tl); fur(g, m, 21, 0 if bodyp() in ('bars', 'soft') else 6)
    for P in near: limb(g, P)
    S = smooth([rump, mid, chest], 14, False); i = ((X[..., None] + .5 - S[:, 0]) ** 2 + (Y[..., None] + .5 - S[:, 1]) ** 2).argmin(-1); tv = np.gradient(S, axis=0); tv /= np.hypot(*tv.T)[:, None] + 1e-9
    up = (X + .5 - S[i, 0]) * tv[i, 1] - (Y + .5 - S[i, 1]) * tv[i, 0]; al = i / (len(S) - 1); b = stroke(g, [rump, mid, chest], rr[0] + f, rr[1] + f)
    if K.get('skirt'): b |= stroke(g, [(rump[0] + 1, rump[1] + 3), (mid[0], mid[1] + 4), (chest[0], chest[1] + 3)], rr[0] + 1, rr[1] + 1)
    b = tufts(b, K['fluff'], 5); paint(g, b, 'loos', (.55, .1, -.4), R=8, line='d'); paint(g, b & (up > K.get('reach', SADDLE.get(bodyp(), 1.6)) + np.sin(al * 21) * 1.1), 'ABCD', (.75, .3, -.35), R=8, line=None); fur(g, b, 31, 5 if bodyp() in ('bars', 'soft') else 15); mark(g, b, al * 22, up)
    r = 7.2; q = tufts(stroke(g, [(chest[0] - 2, chest[1] - 2), (chest[0] + 2, chest[1] + 1)], r - .8, r - 1), K['fluff'], 5, (-.2, .9)); paint(g, q, 'Wwvy' if K.get('rim') else 'wwvy', (.7, .15, -.4), R=7, line=None); fur(g, q, 41, 6)
    recolour(g); z = wonton_head(g, int(hd[0]), int(hd[1]) + 1, dx, blink, mood); edge(g); whiskers(g, z); return g
def wonton_sit(tl, blink):
    P = 4; g = grid(42 + 2 * P, 40 + 2 * P); o = lambda *a: [(x + P, y + P) for x, y in a]; base = 37 + P; Y, X = np.mgrid[0:g.shape[0], 0:g.shape[1]]; x_, y_ = X - P, Y - P; f = K['fat'] - 1.6
    m = tail(g, o((15, 33), (8, 33.6), (2.6, 31), (1.4, 26.6)) if tl % 2 == 0 else o((15, 33), (8, 33.6), (2.2, 31.6), (.4, 27.8))); rings(g, m, o((15, 33), (8, 33.6), (2.4, 31.3), (.8, 27))); fur(g, m, 21, 0 if bodyp() in ('bars', 'soft') else 7); ground(g, base)
    b = tufts(fill(g, o((15, 15), (27, 15), (31.4, 22), (31.4, 30), (30.4, 37), (9, 37), (6 - f, 32), (8.4 - f, 24))), K['fluff'], 5); b[base:] = False; paint(g, b, 'loos', (.55, .1, -.4), R=9, line='d')
    paint(g, b & (x_ < 13 - (0 if not K.get('pattern') else K.get('reach', SADDLE[bodyp()]) * 1.2 - 2) + 1.6 * np.sin(y_ * 1.1)), 'ABCD', (.8, .4, -.3), R=9, line=None); fur(g, b & (x_ < 22), 32, 5 if bodyp() in ('bars', 'soft') else 16); mark(g, b & (x_ < 21), y_ * 1. + 2, 13. - x_)
    for a, fr in ((25.4, 1), (20.2, 0)):         # short front legs
        l = fill(g, o((a, 28), (a + 5, 28), (a + 5.4, 37), (a - .4, 37)), False); paint(g, l, 'osss' if fr else 'loos', (.4, -.1, -.5), R=3, line='d'); paint(g, l & (Y >= base - 3), 'BCDD' if fr else 'ABCD', (.4, -.05, -.5), R=2.6, line=None)
    w = fill(g, o((13, 34.6), (18, 34), (20, 35.6), (19.6, 37.4), (12.4, 37.4))); w[base:] = False; paint(g, w, 'ABCD', (.35, -.2, -.7), R=2.4, line='d')
    q = tufts(fill(g, o((15, 17), (31, 17), (32.4, 23), (30, 29.6), (25, 32), (19, 29.6), (15.4, 24))), K['fluff'], 4, (-.1, .9)); q[base:] = False; paint(g, q, 'Wwvy' if K.get('rim') else 'wwvy', (.6, .05, -.45), R=7, line='s'); fur(g, q, 42, 9)
    ground(g, base); recolour(g); z = wonton_head(g, 11 + P, 1 + P, 0, blink); edge(g); whiskers(g, z); return g
def wonton_loaf(blink):
    P = 4; g = grid(46 + 2 * P, 29 + 2 * P); o = lambda *a: [(x + P, y + P) for x, y in a]; base = 28 + P; Y, X = np.mgrid[0:g.shape[0], 0:g.shape[1]]; f = K['fat'] - 1.6
    b = tufts(fill(g, o((2.6 - f, 28), (1.4 - f, 21), (6, 12.6 - f), (16, 8.6 - f), (28, 10), (38, 15), (41, 21), (39, 28))), K['fluff'], 5); b[base:] = False; paint(g, b, 'loos', (.5, .05, -.45), R=10)
    paint(g, b & (Y - P < 17 - (0 if not K.get('pattern') else K.get('reach', SADDLE[bodyp()]) - 1.6) + 1.6 * np.sin(X * .9)), 'ABCD', (.8, .4, -.3), R=10, line=None); fur(g, b, 33, 6 if bodyp() in ('bars', 'soft') else 22); mark(g, b, X * 1., 18. - Y)
    q = tufts(fill(g, o((14, 16), (41, 16), (42, 22), (38, 28.8), (18, 28.8), (13.4, 24))), 2, 4, (0, .8)); q[base:] = False; q &= ~(X - Y > 12) | (Y - P < 24); paint(g, q, 'Wwvy' if K.get('rim') else 'wwvy', (.5, -.1, -.6), R=8, line='s'); fur(g, q, 43, 9)
    w = fill(g, o((22, 26.6), (26, 25), (31, 26), (31, 29), (22, 29))); w[base:] = False; paint(g, w, 'ABCD', (.3, -.2, -.7), R=2.4, line='d')
    m = tail(g, o((3.6, 24), (9, 25.4), (13, 25.6))); rings(g, m, o((3.6, 24), (9, 25.4), (13, 25.6))); fur(g, m, 22, 0 if bodyp() in ('bars', 'soft') else 5); ground(g, base); recolour(g); z = wonton_head(g, 17 + P, 2 + P, 1, blink); edge(g); whiskers(g, z); return g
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
def head(*a, **k): (wonton_head if K.get('new') else persian_head if K['kind'] == 'persian' else gray_head)(*a, **k)

# ---- bodies
def limb(g, P, far=0, front=False):
    fur = K['kind'] == 'persian'; r0, r1 = (3.4, 2.8) if fur else (2.5 + K['fat'] * .3, 2.1 + K['fat'] * .2); m = stroke(g, P, r0, r1); Q = smooth(P, 14, False); e = Q[-1]; Y, X = np.mgrid[0:g.shape[0], 0:g.shape[1]]
    if fur:
        paint(g, m, 'osss' if far else 'loos', (.6, .1, -.45), R=3.2, line='d')
        if bodyp() == 'points': paint(g, m, 'BCDD' if far else 'ABCD', (.6, .1, -.45), R=3.2, line='d')
        if bodyp() in ('bars', 'soft'): s_ = np.hypot(X + .5 - e[0], Y + .5 - e[1]); g[m & (s_ > 5) & (s_ % 3.6 < 1.4)] = 'C'
        b = m & ((X + .5 - e[0]) ** 2 + (Y + .5 - e[1]) ** 2 <= 4.2 ** 2); paint(g, b, 'CCDD' if far else 'ABCD', (.5, .05, -.45), R=2.8, line=None); return
    paint(g, m, 'osss' if far else 'hlos', (.55, .05, -.42), R=2.6); r = 40 if front else 6.2
    paint(g, m & ((X + .5 - e[0]) ** 2 + (Y + .5 - e[1]) ** 2 <= r * r), 'wvvy' if far else 'WWwv', (.5, .05, -.45), R=2.4, line=None)
    if front and not far and K['patch']: x, y = Q[int(len(Q) * .22)]; p = m & (((X + .5 - x) / 3) ** 2 + ((Y + .5 - y) / 2.3) ** 2 <= 1); paint(g, p, 'lloo' if K['stripes'] < 2 else 'ooss', (.5, .05, -.45), R=2.4, line=None)
def tail(g, P, line='x'):
    a, b = K['tail']; m = stroke(g, P, a, b); Q = smooth(P, 14, False)
    if K.get('new'): n = len(Q); m = np.any([stroke(g, [q, q], a + (b - a) * min(1, i / n / .6) - max(0, i / n - .72) * b * 1.5, sm=False) for i, q in enumerate(Q)], 0)      # a plume: fullest past the middle, narrowing at the tip
    Y, X = np.mgrid[0:g.shape[0], 0:g.shape[1]]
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
    if K.get('new'): return wonton_side(g, near, far, tl, rump, mid, chest, (hd[0] + pad, hd[1] + pad), rr, dx, blink, mood)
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
    if K.get('new'): return wonton_sit(tl, blink)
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
    if K.get('new'): return wonton_loaf(blink)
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
    b = {**c, **K.get('body', {})}
    for k in np.unique(g):
        if k != '.': m = g == k; o[m, :3] = hx(c[k] if ord(k) < 256 else b[chr(ord(k) - 256)]); o[m, 3] = 255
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
