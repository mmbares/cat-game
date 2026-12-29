"""Draws the pictures the game swaps in when you pick a cat: every pose, the cat in the box, and the flattened crawl of the test room.
Run:  CANVAS=640x360 python3 art/catsheet.py   makes play/cats/<cat>.png for each cat in cats.py, and play/cats/where.json, which says where each picture sits.
play/build.py copies them over the ginger cat, by name."""
import json, os
import numpy as np
from PIL import Image
import cat as C, cats as T
from box import boxcell
W, H = 72, 64; AX, AY = 34, 48        # a cell, and the point in it that the cat stands on
def flat(i):
    """Crawling under something 14 pixels high: a thin body and a squashed head."""
    s = (0, 2, 4, 2)[i]; head = T.K['head']; hold = []
    T.K['head'] = lambda g, *a: None
    names = [n for n in vars(T) if n.endswith('_head') and n != 'with_head']; keep = {n: getattr(T, n) for n in names}
    for n in names: setattr(T, n, lambda g, *a, **k: None)
    g = C.side((14, 31), (24, 31), (36, 31), (0, 0), [[(14, 33), (11 + s, 35), (7 + s, 36)], [(37, 33), (41 - s, 35), (45 - s, 36)]], [[(15, 33), (15 - s, 35), (12 - s, 36)], [(36, 33), (36 + s, 35), (40 + s, 36)]], [(13, 31), (9, 32), (6, 32.5), (3.5, 32 - s * .3)], rr=(3., 3.4))
    for n in names: setattr(T, n, keep[n])
    T.K['head'] = head; body = T.paint_rgba(g)
    h = C.grid(56, 34); head(h, 16, 4, 1, 0); C.outline(h); h = T.paint_rgba(h); ys = np.where(h[..., 3].any(1))[0]; h = h[ys[0]:ys[-1] + 1]; n = len(h); rows = sorted({0, n - 1} | set(FACE[T.name])); h = h[rows]
    o = np.zeros((H, W, 4), np.uint8); a = body[:, :W]; ys = np.where(a[..., 3].any(1))[0]; bot = ys[-1] + 1
    a = a[bot - 14:bot].copy(); a[0][a[0, :, 3] > 0] = (*T.hx(T.BASE['k']), 255); o[AY + 1 - len(a):AY + 1, :a.shape[1]][a[..., 3] > 0] = a[a[..., 3] > 0]
    y = AY + 1 - len(h); q = o[y:y + len(h), 16:16 + 56]; m = h[:, :q.shape[1], 3] > 0; q[m] = h[:, :q.shape[1]][m]; return o
FACE = dict(wonton=(3, 6, 8, 10, 11, 12, 13, 14, 15, 16, 18, 20), charlie=(2, 4, 6, 8, 9, 10, 11, 12, 13, 14, 16, 17), biscuit=(3, 6, 8, 10, 11, 12, 13, 14, 15, 17, 19, 20))         # the rows of the head that stay when it is squashed
PAWS = dict(wonton='ABCD', charlie='WWwv', biscuit='Wwvy')
def sheet(n):
    T.use(n); T.name = n; C.rgba = T.paint_rgba; outline = C.outline; C.outline = T.edge if n != 'charlie' else outline
    G = [(p, T.cell(p)) for p in T.POSES] + [(f'box{i}', boxcell(True, *k, PAWS[n])) for i, k in enumerate(((0, 0), (1, 0), (0, 8)))] + [(f'flat{i}', flat(i)) for i in range(4)]; C.outline = outline
    big = np.zeros((H * 3, 84 * 9, 4), np.uint8); pos = {}
    for i, (p, a) in enumerate(G): x, y = i % 9 * 84, i // 9 * H; big[y:y + H, x:x + a.shape[1]] = a; pos[p] = [x, y, a.shape[1], H]
    os.makedirs('play/cats', exist_ok=True); Image.fromarray(big).save(f'play/cats/{n}.png'); return pos
if __name__ == '__main__':
    for n in T.CATS: pos = sheet(n)
    json.dump(pos, open('play/cats/where.json', 'w'))
    # Finish each pose after the rigs and box masks have been rasterized.
    import subprocess
    subprocess.run(["node", "art/coat.js"], check=True)
