"""The front page: a window seat at dusk, with the neighborhood outside. Run:  CANVAS=640x360 python3 art/menu.py
Writes to play/menu: room.png, on.png (the two drawers when chosen), a light-*.png for every level, which the page puts over the room once that level is finished, and the sleeping cats.
Where each of them goes is in where.json, in the pixels of the 640 x 360 picture. The words on the drawers are text on the page, not in the picture."""
import io, json, os
from PIL import Image, ImageDraw, ImageFont
from base import *
import facade as FC, props as PR, cat as C, cats as Z
W, H = S.W, S.H; OUT = 'play/menu'; os.makedirs(OUT, exist_ok=True); WHERE = {}
WX0, WX1, WY0, WY1 = 128, 512, 62, 224          # the glass
DRAWERS = ((116, 268, 320, 307), (332, 268, 536, 307))
BEDS = dict(wonton=(206, 243), charlie=(318, 242), biscuit=(428, 243))          # where each cat sleeps
EVENING = ['#2f3468', '#46427c', '#66508a', '#8d5f90', '#b8708c', '#df8c80', '#f3b07a']
# level folder, left, foot, width, height, wall, roof, pitched roof. level2 is the greenhouse, see glasshouse()
HOUSES = [('level1', 150, 192, 34, 14, '#d8cdb6', '#8b96a0', 0), ('level3', 240, 200, 30, 22, '#9fb07a', '#a8543f', 1), ('level4', 290, 196, 24, 32, '#6d86a6', '#3d4f70', 1),
          ('level5', 338, 203, 30, 30, '#b8604a', '#8b7a6c', 0), ('level6', 386, 198, 26, 24, '#8a6a98', '#6d7a80', 0), ('level7', 424, 205, 13, 30, '#a5574a', '#7d7a82', 0),
          ('level7', 446, 206, 13, 34, '#8f5a58', '#7d7a82', 0), ('page', 474, 204, 30, 26, '#a99bb0', '#c9bfc4', 0)]
PLACES = ['level1', 'level2', 'level3', 'level4', 'level5', 'level6', 'level7', 'page']
def shift(m, dx, dy):
    o = np.zeros_like(m); h, w = m.shape
    o[max(0, dy):h + min(0, dy), max(0, dx):w + min(0, dx)] = m[max(0, -dy):h + min(0, -dy), max(0, -dx):w + min(0, -dx)]; return o
def put(a, x, y):
    h, w = a.shape[:2]; m = a[..., 3] > 127; im[y:y + h, x:x + w][m] = a[m][:, :3]
def sprite(d, n):
    x, y, w, h = json.loads(open(f'{d}/sprites.js').read().split('SPR = ')[1].split('};')[0] + '}')[n]; return np.array(Image.open(f'{d}/sheet.png').convert('RGBA'))[y:y + h, x:x + w]

# ---- outside
def hill(y, c, light, seed):
    m = (Y >= y + noise(90, 60, seed, 2) * 16) & rm(WX0, 0, WX1, 360); top = m & ~shift(m, 0, 2); f(m, c); f(top, light)
def house(x, b, w, h, wall, roof, pitched, lit):
    f(ring(rm(x, b - h, x + w, b)), K); f(rm(x, b - h, x + w, b), wall); f(rm(x - 3, b - h - 1, x, b - 1), tuple(hx(wall) * .7))
    q = pm([(x - 1, b - h), (x + w + 1, b - h), (x + w - 3, b - h - 8), (x - 4, b - h - 8)]) if pitched else rm(x - 3, b - h - 3, x + w + 1, b - h); f(ring(q), K); f(q, roof)
    for a in range(x + 3, x + w - 4, 7):
        for y in range(b - h + 3, b - 5, 8): f(rm(a, y, a + 4, y + 5), '#ffd98a' if lit else '#2d3a5a')
def glasshouse(lit):
    m = pm([(203, 193), (203, 184), (210, 178), (217, 184), (217, 193)]); f(ring(m), K); f(m, '#ffe6a6' if lit else '#7f9fae'); f(m & ((X - 203) % 4 == 3), '#e9dcc0' if lit else '#a9bcc0'); foliage([(188, 187, 7), (197, 189, 5)], .14, 4, hi=5)
def outside(lit):
    n = len(EVENING)
    for i, c in enumerate(EVENING):
        y = int(WY0 + (186 - WY0) * i / n); f(rm(WX0, y, WX1, WY1), c)
        if i: f(rm(WX0, y - 1, WX1, y) & (X % 4 < 2), c)
    for x, y, w in ((150, 84, 60), (300, 72, 70), (420, 96, 50)):
        for a, b, d, c in ((.2, .7, 0, '#f7b98a'), (0, 1, 1, '#d98a92'), (.25, .85, 3, '#8a5a8c')): R(x + w * a, y + d, x + w * b, y + d + 1, c)
    hill(166, '#4d4a72', '#6a6088', 5); hill(186, '#3f5a5a', '#5b7a66', 9); glasshouse('level2' in lit)
    for k, *h in HOUSES: house(*h, k in lit)
    foliage([(275, 204, 6), (326, 206, 6), (376, 206, 7), (505, 206, 7), (140, 200, 7)], .14, 14, hi=5)
    f((np.abs(Y - (209 + 4 * np.sin(X / 52.))) < 3) & (Y > 205), '#8a7f96'); foliage([(q, 226, 9 + (q * 7) % 4) for q in range(130, 520, 15)], .13, 21, hi=4)

# ---- the room
def wall():
    im[:] = hx('#7c5068'); f(X % 24 < 12, '#815570')
    for y in range(6, 240, 24):
        for x in range(6 + (y // 24 % 2) * 12, 640, 24): f(em(x, y, 2, 2), '#946682')
    R(0, 262, 640, 300, '#5e3c52'); R(0, 262, 640, 264, '#8d6278'); R(0, 261, 640, 262, K)
def floor():
    R(0, 300, 640, 301, K); R(0, 301, 640, 360, '#8a5940'); u = X - (Y - 300) * 3
    for k, c in enumerate(('#99694a', '#8a5940', '#a5734f', '#93624a')): f((Y > 300) & ((u // 44) % 4 == k), c)
    f((Y > 300) & (u % 44 < 3), '#5c3a2c'); f((Y > 300) & ((u // 44 * 37 + Y) % 43 == 0), '#5c3a2c'); S.mul(rm(0, 301, 640, 305), (.7, .68, .75)); S.mul(pm([(72, 318), (552, 318), (576, 326), (96, 326)]), (.62, .58, .66))
def window(lit):
    a, b, c, d = WX0 - 12, WY0 - 12, WX1 + 12, WY1 + 6; m = rm(a, b, c, d); f(ring(m), K); f(m, '#e9dcc0'); R(a, b, c, b + 2, '#fffdf0'); R(a, b, a + 2, d, '#fffdf0'); R(c - 3, b, c, d, '#bfae93'); f(rm(WX0 - 3, WY0 - 3, WX1 + 3, WY1 + 3), '#bfae93')
    glass = rm(WX0, WY0, WX1, WY1); keep = im.copy(); outside(lit); im[~glass] = keep[~glass]
    for x in (224, 416): R(x - 4, WY0, x + 5, WY1, K); R(x - 3, WY0, x + 4, WY1, '#e9dcc0'); R(x - 3, WY0, x - 2, WY1, '#fffdf0'); R(x + 3, WY0, x + 4, WY1, '#a8977c')
    for a, b in ((WX0, 220), (421, WX1)): R(a, 103, b, 108, K); R(a, 104, b, 107, '#e9dcc0')
    S.mix(glass & (np.abs(X + Y * .8 - 420) < 16) & (np.abs(X - 320) < 92), '#ffffff', .07)
def curtains():
    for x0, x1, d in ((96, 134, 1), (506, 544, -1)):
        m = np.zeros(X.shape, bool)
        for y in range(44, 232):          # gathered at the tie, and hanging open again below it
            t = (y - 44) / 188.; w = 30 * (1 - .62 * math.sin(min(1, t / .72) * math.pi / 2) ** 2 + .55 * max(0, t - .72) / .28); m |= rm(x0, y, x0 + w + 8, y + 1) if d > 0 else rm(x1 - w - 8, y, x1, y + 1)
        f(ring(m), K); f(m, '#c98a45'); u = (X - (x0 if d > 0 else x1)) * d; f(m & ((u // 5) % 2 == 0), '#dba35a'); f(m & (u % 10 == 0), '#97602f'); f(m & (Y >= 178) & (Y < 185), K); f(m & (Y >= 179) & (Y < 184), '#7c3f52')
    R(82, 37, 558, 44, K); R(82, 38, 558, 43, '#a8734f'); R(82, 38, 558, 39, '#e2b180')
    for q in (80, 560): e = em(q, 40.5, 5); f(grow(e), K); f(e, '#e8b95c'); f(em(q - 1.4, 39, 1.6), '#fff1c0')
def seat():
    F, T, E, v, d = FC.blockL(100, 552, 257, 318, 12, '#e9dcc0', '#fffdf0', '#b3a287', '#fffdf0', '#bfae93'); f(F & (Y >= 313), '#cdbd9e')
    F, T, E, v, d = FC.blockL(104, 548, 245, 256, 11, '#4f7f8a', '#7fb0b4', '#335a68', '#a9d2cf', '#64979f')
    for x in (252, 400): f((np.abs(X - x + 3 * (245 - Y)) < 2) & T, '#5f929a'); R(x, 246, x + 1, 255, '#335a68')
def drawer(x0, y0, x1, y1, on):
    m = rm(x0, y0, x1, y1); f(ring(m), K); f(m, '#ffe08a' if on else '#f6ecd4'); R(x0, y0, x1, y0 + 2, '#fffbe6'); R(x0, y1 - 2, x1, y1, '#d9a94e' if on else '#cdbd9e')
    for q in (x0 + 14, x1 - 14): e = em(q, y0 + 20, 4); f(grow(e), K); f(e, '#c98f35'); f(em(q - 1, y0 + 19, 1.4), '#ffe9a8')
def cushion(x, y, c, l, d):
    m = pm([(x - 3, y - 30), (x + 6, y - 27), (x + 16, y - 28), (x + 27, y - 27), (x + 36, y - 31), (x + 33, y - 20), (x + 33, y - 10), (x + 36, y + 1), (x + 26, y - 1), (x + 15, y), (x + 6, y - 1), (x - 3, y + 1), (x, y - 10), (x, y - 20)])
    f(ring(m), K); f(m, c); f(m & ~shift(m, 2, 3), l); f(m & ~shift(m, -3, -2), d); f(em(x + 16.5, y - 14, 2), d); [f(ln(x + 16, y - 14, x + 16 + p, y - 14 + q) & m, d) for p, q in ((-6, -3), (6, -4), (-5, 4), (6, 3))]
def bookcase():
    FC.blockL(24, 72, 150, 312, 7, '#a8734f', '#e2b180', '#6f4836', '#f6d3a0', '#8d5a40'); r = random.Random(4)
    for y in (190, 230, 270, 306):
        R(28, y - 34 if y < 306 else y - 30, 68, y, '#3d2824'); x = 30
        while x < 62:
            w, h = r.randint(4, 7), r.randint(18, 27); c, l, d = PR.BK[r.choice(list(PR.BK))]; R(x, y - h, x + w, y, c); R(x, y - h, x + 1, y, l); R(x + w - 1, y - h, x + w, y, d); R(x + 1, y - h + 4, x + w - 1, y - h + 5, l); x += w + (r.random() < .2)
        R(28, y, 68, y + 2, '#e2b180')
    g = sprite('page', 'pot'); put(g, 34, 148 - g.shape[0])
def floor_lamp():
    m = rm(592, 196, 596, 312); f(ring(m), K); f(m, '#c98f35'); R(592, 196, 593, 312, '#ffe08a'); FC.blockL(584, 606, 311, 315, 4, '#c98f35', '#ffe08a', '#8a5c22')
    m = pm([(576, 158), (612, 158), (626, 198), (562, 198)]); f(ring(m), K); f(m, '#ffdf9a'); f(m & (X < 582), '#fff3c8'); f(m & (X > 608), '#e8b266'); R(562, 195, 626, 198, '#e8b266')
def warmth():
    """Lamplight and the last of the evening. What is outside keeps its own light."""
    lamp = np.exp(-(((X - 594) / 170.) ** 2 + ((Y - 200) / 130.) ** 2)); dusk = np.exp(-(((X - 320) / 300.) ** 2 + ((Y - 240) / 110.) ** 2)); g = np.floor((.64 + .44 * np.maximum(lamp, dusk * .95)) * 26) / 26
    im[:] = np.clip(im * np.where(rm(WX0, WY0, WX1, WY1), 1., g)[..., None] * np.array([1.05, .98, .97]), 0, 255)

# ---- the title. The A is our own: the font's pointed one looks like it has an accent
A = ['..####..', '.######.', '##....##', '##....##', '##....##', '##....##', '########', '########', '##....##', '##....##', '##....##']
def word(s, y, z=44):
    from fontTools.ttLib import TTFont
    t = TTFont('play/fonts/pixelify-sans-latin-600-normal.woff2'); t.flavor = None; b = io.BytesIO(); t.save(b); b.seek(0); ft = ImageFont.truetype(b, z); x = round(320 - ft.getlength(s) / 2); m = np.zeros((H, W), bool); u = z * .0594
    for i, ch in enumerate(s):
        q = x + ft.getlength(s[:i + 1]) - ft.getlength(ch)
        if ch == 'A': m |= np.any([rm(round(q + u + c * u), round(y - (11 - r) * u), round(q + u + (c + 1) * u), round(y - (10 - r) * u)) for r, row in enumerate(A) for c, k in enumerate(row) if k == '#'], 0)
        else: p = Image.new('1', (W, H)); d = ImageDraw.Draw(p); d.fontmode = '1'; d.text((round(q), y), ch, font=ft, fill=1, anchor='ls'); m |= np.array(p)
    return m
def title():
    m = word('A cat', 104) | word('game', 140); o = grow(m, 2); f(o | shift(o, 0, 3), '#2c2450'); f(m, '#fff3d6'); f(m & ~shift(m, 0, -3), '#f0a76c')

def paint(lit=(), on=False):
    wall(); window(lit); curtains(); floor(); seat(); [drawer(*q, on) for q in DRAWERS]; cushion(114, 240, '#e8b23f', '#ffd98a', '#b07d28'); cushion(494, 240, '#c9604f', '#f0907a', '#8a3337'); title(); bookcase(); floor_lamp(); warmth(); return np.clip(im, 0, 255).astype(np.uint8)
def save(n, a, x=0, y=0): Image.fromarray(a).save(f'{OUT}/{n}.png'); WHERE[n] = [int(x), int(y), a.shape[1], a.shape[0]]
room = paint(); save('room', room); x0, y0, x1, y1 = DRAWERS[0][:2] + DRAWERS[1][2:]; save('on', paint(on=True)[y0:y1, x0:x1], x0, y0)
for k in PLACES:          # only what changes when the lights go on
    a = paint([k]); m = (a != room).any(-1); ys, xs = np.where(m); q = np.s_[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; save('light-' + k, np.dstack([a[q], m[q] * np.uint8(255)]), xs.min(), ys.min())
for k, (x, y) in BEDS.items():          # asleep, with a soft shadow on the cushion
    Z.use(k); a = Z.paint_rgba(C.loaf(1)); ys, xs = np.where(a[..., 3] > 0); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; h, w = a.shape[:2]; b = np.zeros((h + 2, w + 6, 4), np.uint8); b[h - 3:h + 1, 1:] = (22, 34, 60, 70); q = b[:h, :w]; q[a[..., 3] > 0] = a[a[..., 3] > 0]; save('sleep-' + k, b, x - w // 2, y - h + 1)
json.dump(WHERE, open(f'{OUT}/where.json', 'w')); print(WHERE)
