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
    im = Image.new('RGBA', (32, 18)); d = ImageDraw.Draw(im); K = '#16222c'
    d.polygon([(2, 1), (7, 1), (11, 9), (4, 10)], '#4f8fa8', K); d.polygon([(4, 9), (26, 8), (31, 11), (27, 14), (6, 13)], '#e8cf9a', K); d.line([(7, 10), (25, 9)], '#fbeec8'); d.polygon([(27, 9), (30, 11), (27, 13)], '#4f8fa8')
    d.polygon([(9, 8), (15, 7), (23, 14), (17, 17), (14, 16)], '#f3e2b4', K); d.line([(12, 9), (18, 14)], '#fffdf0'); return im
G.append(('plane', plane()))
W = 720; big = Image.new('RGBA', (W, 900)); x = y = r = 0; pos = {}
for n, im in G:
    w, h = im.size
    if x + w > W: x = 0; y += r; r = 0
    big.paste(im, (x, y)); pos[n] = [x, y, w, h]; x += w; r = max(r, h)
big.crop((0, 0, W, y + r)).save('blockout4/sheet.png'); open('blockout4/sprites.js', 'w').write('/* Where each picture sits on sheet.png: [left, top, width, height]. Cat cells stand on the point 34, 48. */\nconst SPR = ' + json.dumps(pos) + ';\n')
