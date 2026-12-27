"""The sheet for The rainy gap: the one from Behind the walls, with the iron and the fruit bowl from other levels added.
Needs only Pillow:   python3 art/sheet7.py"""
import json, os
from PIL import Image
TOP = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def load(d):
    text = open(os.path.join(TOP, d, 'sprites.js')).read()
    return Image.open(os.path.join(TOP, d, 'sheet.png')).convert('RGBA'), json.loads(text.split('SPR = ')[1].strip().rstrip(';'))
base, at = load('blockout4'); x, y = 40, 192
add = [(n, *load(d)) for n, d in (('iron', 'testroom'), ('bowl', 'level1'))]
sheet = Image.new('RGBA', (base.width, max(base.height, y + max(s[n][3] for n, _, s in add)))); sheet.paste(base, (0, 0))
for n, im, s in add:
    l, t, w, h = s[n]; sheet.paste(im.crop((l, t, l + w, t + h)), (x, y)); at[n] = [x, y, w, h]; x += w
sheet.save(os.path.join(TOP, 'blockout7', 'sheet.png'))
open(os.path.join(TOP, 'blockout7', 'sprites.js'), 'w').write('/* Where each picture sits on sheet.png: [left, top, width, height]. Cat cells stand on the point 34, 48. */\nconst SPR = ' + json.dumps(at) + ';\n')
