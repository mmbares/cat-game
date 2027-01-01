"""Moving things for level 3 while it is still in plain shapes: the cat, the box and the old knock-offs from blockout/sheet.png, plus the ones only this house has.
It writes to blockout3, so copy sheet.png and sprites.js from there to level3. The snow globe and the metronome are only in blockout3 now.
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
def mill():
    """A turned wooden pepper mill with a steel knob."""
    im, d = new(15, 34); d.rectangle((5, 0, 9, 4), '#c4d0d2', K); d.point([(6, 1), (6, 2)], '#ffffff')
    d.ellipse((2, 4, 12, 13), '#c98f5a', K); d.line((4, 7, 4, 10), '#f6d3a0'); d.line((5, 6, 5, 7), '#f6d3a0'); d.line((10, 7, 10, 10), '#96603c')
    d.rectangle((3, 13, 11, 15), '#c4d0d2', K); d.line((4, 14, 6, 14), '#ffffff')
    d.polygon([(3, 16), (11, 16), (10, 21), (13, 28), (13, 33), (1, 33), (1, 28), (4, 21)], '#c98f5a', K); d.line([(5, 17), (5, 21), (3, 28)], '#f6d3a0'); d.line((2, 28, 2, 32), '#f6d3a0'); d.line([(9, 17), (9, 21), (11, 27)], '#96603c'); d.line((12, 28, 12, 32), '#96603c'); d.line((2, 29, 12, 29), '#96603c'); return im
def fruit():
    """A blue bowl of fruit: an orange, a green apple and a banana."""
    im, d = new(34, 27); d.ellipse((3, 5, 14, 16), '#f09c4b', K); d.rectangle((6, 8, 7, 9), '#ffc887'); d.point((9, 7), '#3a7350')
    d.polygon([(28, 2), (31, 3), (32, 9), (29, 15), (22, 17), (20, 14), (26, 10), (28, 6)], '#ffd75e', K); d.line([(29, 5), (29, 9), (26, 13)], '#fffbe6'); d.rectangle((28, 1, 30, 3), '#7a4f35', K)
    d.ellipse((11, 3, 23, 15), '#8fbf56', K); d.rectangle((14, 6, 15, 8), '#d3ec9a'); d.line((20, 8, 20, 11), '#5e9350'); d.line([(17, 4), (17, 1), (18, 0)], K); d.polygon([(19, 2), (23, 0), (22, 3)], '#5e9350', K)
    d.polygon([(1, 13), (32, 13), (30, 19), (24, 24), (9, 24), (3, 19)], '#4f82a8', K); d.line((2, 14, 31, 14), '#8fbdd4'); d.line([(4, 17), (5, 19), (9, 22)], '#8fbdd4'); d.line([(29, 17), (28, 19), (23, 23)], '#35607f'); d.line((8, 18, 26, 18), '#fbf0d6'); d.rectangle((10, 23, 23, 26), '#35607f', K); return im
def lamp():
    """A small table lamp with a pleated yellow shade and a round green foot."""
    im, d = new(26, 37); d.rectangle((11, 15, 14, 22), '#e8b95c', K); d.ellipse((6, 19, 19, 33), '#3f8f76', K); d.line((8, 24, 8, 28), '#a9e6d8'); d.line((9, 22, 9, 25), '#a9e6d8'); d.line((17, 24, 17, 29), '#2a6352'); d.line((16, 28, 16, 31), '#2a6352'); d.rectangle((6, 32, 19, 36), '#a5714c', K); d.line((7, 33, 18, 33), '#e6b67e')
    d.polygon([(7, 1), (18, 1), (25, 17), (0, 17)], '#f0bc4e', K); d.polygon([(8, 2), (11, 2), (7, 16), (2, 16)], '#ffdc86'); d.polygon([(16, 2), (17, 2), (23, 16), (19, 16)], '#c98a35'); d.line((12, 3, 11, 15), '#c98a35'); d.line((1, 16, 24, 16), '#a5714c'); d.rectangle((11, 0, 14, 1), K); return im
def radio():
    """An old wooden radio with a round dial, a cloth grille and its aerial up."""
    im, d = new(32, 33); d.line((25, 11, 29, 1), K, 3); d.line((25, 11, 29, 1), '#c4d0d2'); d.rectangle((28, 0, 30, 2), K)
    d.rectangle((1, 10, 30, 30), '#a5714c', K); d.line((2, 11, 29, 11), '#e6b67e'); d.line((2, 11, 2, 29), '#e6b67e'); d.line((29, 12, 29, 29), '#6f4836'); d.line((3, 29, 29, 29), '#6f4836'); d.rectangle((3, 30, 7, 32), K); d.rectangle((24, 30, 28, 32), K)
    d.rectangle((4, 13, 17, 27), '#dcc08a', K); [d.line((x, 14, x, 26), '#8d6b45') for x in range(6, 17, 2)]
    d.ellipse((19, 13, 28, 22), '#fffdf0', K); d.line((23, 18, 26, 15), '#c8512c'); d.point([(21, 17), (24, 15)], '#8d6b45'); d.rectangle((19, 24, 22, 27), '#e8b95c', K); d.rectangle((25, 24, 28, 27), '#e8b95c', K); return im
def watering():
    """A yellow watering can, its spout to the left. No wider than 28, or the corner of the house hides part of it where it lands."""
    im, d = new(28, 28); d.arc((11, 0, 26, 18), 180, 360, K); d.arc((12, 1, 25, 17), 180, 360, '#e0a23a'); d.arc((13, 2, 24, 16), 180, 360, K)
    d.polygon([(4, 8), (7, 7), (13, 18), (13, 24), (11, 24)], '#f0bc4e', K); d.line((6, 9, 11, 19), '#ffe9a8'); d.polygon([(0, 9), (7, 3), (9, 6), (2, 12)], '#e0a23a', K); d.line((2, 9, 6, 5), '#fffbe6')
    d.polygon([(12, 10), (25, 10), (27, 27), (10, 27)], '#f0bc4e', K); d.line((14, 12, 12, 25), '#ffe9a8'); d.line((15, 12, 13, 25), '#ffe9a8'); d.line((24, 12, 25, 25), '#b8782c'); d.line((23, 12, 24, 25), '#b8782c'); d.line((12, 21, 25, 21), '#b8782c'); d.line((12, 20, 25, 20), '#ffe9a8'); d.line((13, 11, 24, 11), '#b8782c'); return im
def rings():
    """A toddler's stacking toy: five rings on a peg, the biggest at the bottom."""
    im, d = new(28, 33); d.ellipse((10, 0, 17, 7), '#ffd75e', K); d.rectangle((12, 2, 13, 3), '#fffbe6')
    for i, (c, l, e) in enumerate((('#8a6cb4', '#c0a6e0', '#5f4788'), ('#4a93c4', '#8cc6e6', '#2f6694'), ('#5e9350', '#a5cf7c', '#3a7350'), ('#f09c4b', '#ffc887', '#b8692c'))):
        w = 8 + i * 2; y = 7 + i * 5; d.rounded_rectangle((13 - w + 1, y, 14 + w - 1, y + 5), 2, c, K); d.line((13 - w + 4, y + 1, 12, y + 1), l); d.line((13 - w + 3, y + 2, 13 - w + 3, y + 3), l); d.line((15, y + 4, 14 + w - 4, y + 4), e)
    d.rectangle((1, 27, 26, 32), '#c08a56', K); d.line((2, 28, 25, 28), '#e6b67e'); return im
G += [('photo', photo()), ('piggy', piggy()), ('metronome', metronome()), ('cookies', cookies()),
      ('mill', mill()), ('fruit', fruit()), ('lamp', lamp()), ('radio', radio()), ('watering', watering()), ('rings', rings())]
W = 720; big = Image.new('RGBA', (W, 900)); x = y = r = 0; pos = {}
for n, im in G:
    w, h = im.size
    if x + w > W: x = 0; y += r; r = 0
    big.paste(im, (x, y)); pos[n] = [x, y, w, h]; x += w; r = max(r, h)
big.crop((0, 0, W, y + r)).save('blockout3/sheet.png'); open('blockout3/sprites.js', 'w').write('/* Where each picture sits on sheet.png: [left, top, width, height]. Cat cells stand on the point 34, 48. */\nconst SPR = ' + json.dumps(pos) + ';\n')
