"""Moving things for level 3 while it is still in plain shapes: the cat, the box and the old knock-offs from blockout/sheet.png, plus three new ones.
Run:  python3 art/sheet3.py   (needs only Pillow)"""
import json
from PIL import Image, ImageDraw
SRC = Image.open('blockout/sheet.png').convert('RGBA'); AT = json.loads(open('blockout/sprites.js').read().split('SPR = ')[1].strip().rstrip(';')); K = '#16222c'
KEEP = [f'run{i}' for i in range(6)] + ['jump', 'fall', 'sit0', 'sit1', 'blink', 'perch0', 'perch1', 'perch2', 'look', 'bat', 'climb0', 'climb1', 'box', 'box0', 'box1', 'box2', 'mug', 'vase', 'globe', 'clock', 'pot']
G = [(n, SRC.crop((AT[n][0], AT[n][1], AT[n][0] + AT[n][2], AT[n][1] + AT[n][3]))) for n in KEEP]
def new(w, h): im = Image.new('RGBA', (w, h)); return im, ImageDraw.Draw(im)
def photo():
    """A framed photo of two people, on its stand."""
    im, d = new(24, 29); d.rectangle((0, 0, 23, 28), K); d.rectangle((1, 1, 22, 27), '#c08a56'); d.line((1, 1, 22, 1), '#e6b67e'); d.line((1, 1, 1, 27), '#e6b67e'); d.rectangle((4, 4, 19, 24), K); d.rectangle((5, 5, 18, 23), '#cfe8ea')
    d.rectangle((5, 16, 18, 23), '#5e9350'); d.ellipse((6, 9, 10, 13), '#f3c9a4'); d.rectangle((6, 14, 10, 23), '#d9695a'); d.ellipse((13, 11, 17, 15), '#f3c9a4'); d.rectangle((13, 16, 17, 23), '#f0bc4e'); return im
def piggy():
    """A pink piggy bank with a coin slot, nose to the left."""
    im, d = new(32, 25); d.rectangle((8, 19, 12, 24), K); d.rectangle((20, 19, 24, 24), K); d.ellipse((4, 2, 28, 22), '#f6a8b6', K); d.rectangle((9, 19, 11, 23), '#d9808f'); d.rectangle((21, 19, 23, 23), '#d9808f'); d.arc((6, 4, 26, 20), 20, 130, '#d9808f')
    d.polygon([(8, 5), (9, 0), (14, 3)], '#f6a8b6', K); d.rectangle((0, 9, 5, 15), '#fbc9d1', K); d.point([(2, 11), (2, 13)], K); d.rectangle((9, 9, 10, 10), K); d.line((14, 4, 20, 4), K); d.line((13, 6, 19, 6), '#fde3e7'); d.line([(28, 11), (30, 9), (31, 11), (30, 12)], K); return im
def metronome():
    """A wooden metronome with its arm swung to one side."""
    im, d = new(24, 34); d.polygon([(8, 0), (15, 0), (22, 32), (1, 32)], '#a5714c', K); d.line((8, 2, 3, 30), '#e6b67e'); d.polygon([(9, 4), (14, 4), (17, 23), (6, 23)], '#fbf0d6', K); d.line((11, 22, 15, 3), K); d.rectangle((13, 8, 16, 11), '#e8b95c', K); d.rectangle((1, 27, 22, 32), '#6f4836', K); d.rectangle((10, 28, 13, 30), '#e8b95c'); return im
def cookies():
    """A round cookie jar with cookies painted on it and a red lid."""
    im, d = new(22, 27); d.rectangle((3, 20, 18, 26), K); d.ellipse((0, 7, 21, 26), '#e0b354', K); d.rectangle((4, 21, 17, 25), '#e0b354'); d.line((3, 26, 18, 26), K); d.line((2, 13, 2, 20), '#f8dc92'); d.line((3, 11, 3, 22), '#f8dc92'); d.line((19, 13, 19, 20), '#ad8233'); d.line((18, 11, 18, 22), '#ad8233')
    for x, y in ((6, 14), (11, 12), (10, 19), (14, 16)): d.rectangle((x, y, x + 2, y + 2), '#7a4a2c'); d.point((x + 1, y), '#a8703f')
    d.rectangle((2, 4, 19, 9), '#b8433c', K); d.line((3, 5, 18, 5), '#f0948a'); d.ellipse((8, 0, 13, 5), '#e8b95c', K); return im
G += [('photo', photo()), ('piggy', piggy()), ('metronome', metronome()), ('cookies', cookies())]
W = 720; big = Image.new('RGBA', (W, 900)); x = y = r = 0; pos = {}
for n, im in G:
    w, h = im.size
    if x + w > W: x = 0; y += r; r = 0
    big.paste(im, (x, y)); pos[n] = [x, y, w, h]; x += w; r = max(r, h)
big.crop((0, 0, W, y + r)).save('blockout3/sheet.png'); open('blockout3/sprites.js', 'w').write('/* Where each picture sits on sheet.png: [left, top, width, height]. Cat cells stand on the point 34, 48. */\nconst SPR = ' + json.dumps(pos) + ';\n')
