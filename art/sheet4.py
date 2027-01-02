"""Moving things for level 4 while it is still in plain shapes: the cat with its flattened pictures, the box and the knock-offs,
all of them from testroom/sheet.png and level1/sheet.png.   Run:  python3 art/sheet4.py   (needs only Pillow)"""
import json
from PIL import Image
def sheet(d): return Image.open(f'{d}/sheet.png').convert('RGBA'), json.loads(open(f'{d}/sprites.js').read().split('SPR = ')[1].strip().rstrip(';'))
CAT = [f'run{i}' for i in range(6)] + ['jump', 'fall', 'sit0', 'sit1', 'blink', 'perch0', 'perch1', 'perch2', 'look', 'bat', 'climb0', 'climb1', 'flat0', 'flat1', 'flat2', 'flat3', 'box', 'box0', 'box1', 'box2']
G = []
for d, names in (('testroom', CAT + ['pot', 'soap', 'can', 'ball']), ('level1', ['jar', 'mug', 'globe', 'vase', 'teapot'])):
    im, at = sheet(d); G += [(n, im.crop((at[n][0], at[n][1], at[n][0] + at[n][2], at[n][1] + at[n][3]))) for n in names]
# a toy glider of balsa wood: a long body, a wing across it and a tail, with a blue nose
def plane():
    from PIL import ImageDraw
    im = Image.new('RGBA', (36, 22)); d = ImageDraw.Draw(im); K = '#16222c'; B = '#4f8fa8'
    # seen a little from above, nose to the right: far wing, tail, body, near wing, so each part lies over the one behind it
    d.polygon([(13, 1), (18, 1), (26, 10), (18, 10)], '#dcc08a', K); d.polygon([(13, 1), (18, 1), (20, 4), (15, 4)], B, K)
    d.polygon([(2, 6), (5, 6), (10, 11), (5, 11)], '#dcc08a', K); d.polygon([(2, 10), (29, 9), (34, 11), (29, 13), (3, 12)], '#f3e2b4', K); d.line([(5, 11), (27, 10)], '#fffdf0'); d.polygon([(29, 10), (32, 11), (29, 12)], B)
    d.polygon([(1, 2), (4, 2), (9, 10), (3, 10)], B, K); d.line([(3, 4), (4, 8)], '#8fc4d4')
    d.polygon([(17, 11), (26, 11), (16, 20), (10, 20)], '#f3e2b4', K); d.line([(18, 12), (12, 18)], '#fffdf0'); d.polygon([(13, 17), (19, 17), (16, 20), (10, 20)], B, K); return im
G.append(('plane', plane()))
# the cat's toy mouse of gray felt, hanging by its string from a curtain rod, nose down. Only the new layout in blockout4 uses it so far
def mouse():
    from PIL import ImageDraw
    im = Image.new('RGBA', (20, 40)); d = ImageDraw.Draw(im); K = '#16222c'; S = '#e8715f'
    d.line([(9, 1), (11, 5), (9, 10), (10, 15)], K, 4); d.line([(9, 1), (11, 5), (9, 10), (10, 15)], S, 2)
    d.polygon([(10, 13), (14, 16), (17, 22), (16, 29), (10, 38), (4, 29), (3, 22), (6, 16)], '#a9b4ba', K); d.line([(7, 18), (5, 23), (6, 28)], '#dbe3e5', 2)
    for x in (0, 12): d.ellipse((x, 22, x + 7, 29), '#a9b4ba', K); d.ellipse((x + 2, 24, x + 5, 27), '#f6a8b6')
    for x in (7, 12): d.rectangle((x, 31, x + 1, 32), K)
    d.rectangle((9, 36, 11, 38), '#f08a8f'); return im
G.append(('mouse', mouse()))
W = 720; big = Image.new('RGBA', (W, 900)); x = y = r = 0; pos = {}
for n, im in G:
    w, h = im.size
    if x + w > W: x = 0; y += r; r = 0
    big.paste(im, (x, y)); pos[n] = [x, y, w, h]; x += w; r = max(r, h)
big.crop((0, 0, W, y + r)).save('blockout4/sheet.png'); open('blockout4/sprites.js', 'w').write('/* Where each picture sits on sheet.png: [left, top, width, height]. Cat cells stand on the point 34, 48. */\nconst SPR = ' + json.dumps(pos) + ';\n')
