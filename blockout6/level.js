/* Level 6, in plain shapes. An antique shop after closing, in a narrow building of three floors, cut open. The box glows behind the glass of the display
   window from the first moment, but the shop is locked. So the cat goes up the front over the awnings, through the china storeroom at the top, down
   the fire escape at the back, in at the repair room, and over the wall between the two rooms through the space above the drop ceiling.
   New here: striped cloth bounces, and wobbly shelves full of china fall a moment after the cat steps on them. Both are met first where a miss costs nothing.
   Next door stand two old brick buildings, and every sill, window top and corner stone on them holds the cat up to the third floor: it zigzags up between the two to the storeroom.
   A side trip: the middle window is shut, but it rattles. Bump it and it swings open on a dark parlor with two things to knock off.
   Heights are written as pixels above the street. The floors are at 0, 290 and 520. 23 is about a foot: a door is 150 tall.
   A wall is solid from its left face to the right edge of its cut front, which is drawn 30 further right than the middle of the wall. */
const FLOOR = 870, ONE = 290, TWO = 520, up = h => FLOOR - h;
/* the drop ceiling: its tiles are TILES above the ground floor. The cat's ears reach 26 higher than its body, so what is over its head is solid that much lower than it is drawn */
const TILES = 200, EARS = 26;
/* every window to be climbed through is as high above its floor as the others: sill and top */
const SILL = 24, HEAD = 118;
/* look says which plain shape is drawn: see blocks.js. after, until, before: see live() in engine.js */
const P = (x0, x1, h, use, look = 'none', more = {}) => ({ x0, x1, y: up(h), kind: '', use, look, holds: '', ...more }), W = (x0, h1, x1, h0, use, why = '', edge = 1, side = 0, more = {}) => ({ x0, y0: up(h1), x1, y1: up(h0), use, why, edge, side, ...more });
/* striped cloth from its low front edge up to the wall: rope and no sag make a straight slope */
const awning = (x0, x1, low, high, use) => P(x0, x1, low, use, 'awning', { kind: 'bounce', rope: true, sag: 0, yEnd: up(high) });
/* a shelf that falls: it shakes for half a second under the cat, falls to the floor below it, and is back two seconds later */
const wobbly = (x0, x1, h, floor) => P(x0, x1, floor + h, 'wobbly shelf', 'shelf', { kind: 'loose', holds: 'plates and cups', land: up(floor) });
/* what is solid down to the floor: the cat goes over it, never through it. In front of tables, chairs, cupboards and the like it walks past, and jumps up from there */
const SOLID = [
  [1240, 1310, 0, 44, 'low crate', 'old furniture was delivered in it', 'crate'], [1310, 1380, 0, 92, 'stack of crates', 'old furniture was delivered in them', 'crate'], [1380, 1460, 0, 140, 'tall stack of crates', 'old furniture was delivered in them', 'crate'],
  [644, 686, 0, 42, 'travel trunk for sale', 'it is for sale', 'trunk'],
  [424, 514, 0, 30, 'floor of the display window', 'the best pieces stand on it', 'platform'],
  [690, 776, ONE, 40, 'parlor sofa', 'the owner sits here in the evening', 'sofa'], 
  [600, 646, TWO, 40, 'packing crate', 'china is packed in it', 'crate'], [800, 876, TWO, 122, 'tall packing case', 'a grandfather clock came in it', 'crate'], [1056, 1100, TWO, 40, 'packing crate', 'china is packed in it', 'crate']
];
/* the two buildings next door. Their mouldings are platforms: the long ledge over the shops, every sill, every window top and every corner stone.
   The second building sits half a step higher than the first, so the way up zigzags between them. Windows line up within each building */
const BACK = { cornice: 220, edge: [-608, 62, 370], old: { cx: [-510, -400, -210, -110, 0], sills: [250, 400, 550] }, next: { cx: [130, 240], sills: [300, 450, 600] }, corners: [-600, -300], tall: 100, high: 620 };
const mouldings = () => [
  P(BACK.edge[0], BACK.edge[2], BACK.cornice, 'long ledge over the shops'),
  ...[BACK.old, BACK.next].flatMap(b => b.cx.flatMap(x => b.sills.flatMap(h => [P(x - 38, x + 38, h, 'sill of a window next door'), P(x - 46, x + 46, h + BACK.tall, 'top of a window next door')]))),
  ...BACK.corners.flatMap(x => Array.from({ length: 20 }, (_, i) => P(x, x + (i % 2 ? 30 : 22), BACK.cornice + 23 + 22 * i, 'corner stone')))
].filter(p => p.y > up(BACK.high));   // nothing higher holds the cat: from there it would get onto the roofs
const hole1 = [888, 932], hole2 = [702, 750], duct = [758, 850];
const LEVEL = {
  name: 'The box in the window',
  left: -760, w: 1580, h: 930, x0: -640, x1: 1490, top: up(690),
  plats: [
    P(-608, 370, 0, 'pavement', 'floor'), P(424, 770, 0, 'showroom floor', 'floor'), P(824, 1130, 0, 'repair room floor', 'floor'), P(1184, 1460, 0, 'back yard ground', 'floor'), P(424, 1130, ONE, 'parlor floor', 'floor'), P(424, 1130, TWO, 'storeroom floor', 'floor'),
    ...SOLID.map(([x0, x1, h, tall, use, , look]) => P(x0, x1, h + tall, use, look)),
    ...mouldings(),
    // up the front
    P(56, 126, 46, 'street bench', 'bench'), P(150, 190, 96, 'newspaper stand', 'stand'), awning(240, 370, 146, 238, 'shop awning'), P(330, 370, ONE + 6, 'flower box', 'flowerbox'), P(370, 424, ONE + SILL, 'parlor window sill', 'sill'), P(370, 424, TWO + SILL, 'storeroom window sill', 'sill'),
    // the secret parlor
    P(544, 604, ONE + 46, 'parlor table', 'table'), P(800, 828, ONE + 40, 'piano stool', 'table'), P(850, 940, ONE + 84, 'upright piano', 'piano'), P(1042, 1104, ONE + 140, 'parlor bookcase', 'books', { holds: 'books' }), wobbly(964, 1020, 112, ONE),
    // the china storeroom
    P(476, 504, TWO + 40, 'old chair', 'chair'), wobbly(536, 596, 82, TWO), wobbly(660, 726, 100, TWO), wobbly(964, 1024, 84, TWO), P(1130, 1184, TWO + SILL, 'back window sill', 'sill'),
    // down the back
    P(1184, 1262, 510, 'top landing of the fire escape', 'landing'), P(1184, 1350, 280, 'lower landing of the fire escape', 'landing'), P(1130, 1184, 44, 'repair room window sill', 'sill'), P(1030, 1120, 50, 'work bench', 'table'), P(978, 1022, 100, 'chest of tool drawers', 'drawers'), P(916, 972, 150, 'parts cupboard', 'cupboard', { holds: 'clock parts' }),
    // on top of the drop ceiling
    P(hole2[1], hole1[0], TILES, 'top of the drop ceiling'), P(hole1[1], 1130, TILES, 'top of the drop ceiling'), P(...hole2, TILES, 'second loose ceiling tile', 'none', { until: 2, wait: 12 }), P(...hole1, TILES, 'loose ceiling tile', 'none', { before: 1 }),
    // the showroom
    P(586, 636, 86, 'dresser for sale', 'drawers'), wobbly(530, 580, 124, 0), P(514, 522, 118, 'back of the display window')
  ],
  walls: [
    W(-720, 700, -608, 0, 'broad old spruce', 'it closes the end of the street', 10, 10), W(1460, 756, 1514, 0, 'wall of the house behind'), W(-720, 0, 1514, -24, 'ground'), W(370, 754, 1184, 730 - EARS, 'shop roof'),
    // front wall, from the top: over the storeroom window, between the windows, under the parlor window, the glass, and under it
    W(370, 754, 424, TWO + HEAD - EARS, 'outside wall'), W(370, TWO + SILL, 424, ONE + HEAD - EARS, 'outside wall'), W(370, ONE + SILL, 424, 130, 'outside wall'), W(370, 130, 424, 26, 'glass of the display window', 'people look in at what is for sale', 0, 24, { look: 'none' }), W(370, 26, 424, 0, 'outside wall'),
    W(1130, 754, 1184, TWO + HEAD - EARS, 'outside wall'), W(1130, TWO + SILL, 1184, 130 - EARS, 'outside wall'), W(1130, 44, 1184, 0, 'outside wall'),
    W(424, TWO, 1130, TWO - 24 - EARS, 'storeroom floor'), W(424, ONE, 1130, ONE - 24 - 18, 'parlor floor'),
    // the drop ceiling, the wall under it, and what hangs in the space on top of it
    ...[[424, hole2[0]], [hole2[1], hole1[0]], [hole1[1], 1130]].map(([a, b]) => W(a, TILES, b, TILES - 24, 'drop ceiling', '', 0, 0, { look: 'none' })), W(...[hole1[0], TILES, hole1[1], TILES - 24], 'loose ceiling tile', 'the damp has bent its frame', 0, 0, { look: 'none', before: 1 }), W(hole2[0], TILES, hole2[1], TILES - 24, 'second loose ceiling tile', 'the damp has bent its frame', 0, 0, { look: 'none', until: 2, wait: 12 }),
    W(770, TILES - 24, 824, 0, 'wall between the showroom and the repair room'), W(duct[0], ONE - 24, duct[1], TILES + 14, 'air duct', 'it brings warm air to both rooms', 0, 0, { look: 'none' }), W(424, ONE - 24, hole2[0], TILES, 'fan of the air duct and its casing', 'it blows the air through the duct', 0, 0, { look: 'none' }),
    W(330, ONE + 6, 370, ONE - 14, 'flower box', 'the owner grows geraniums', 0, 0, { look: 'none' }), W(514, 118, 522, 0, 'back of the display window', 'it hides the shop from the street', 15, 15),
    W(374, ONE + HEAD, 382, ONE + SILL, 'parlor window', 'it is shut for the night, but its catch is worn', 0, 0, { look: 'none', until: 0, wait: 14 }),
    ...SOLID.map(([x0, x1, h, tall, use, why]) => W(x0, h + tall, x1, h, use, why, 15, 15))
  ],
  /* things to knock into place. side: a side trip, so the way to the box does not need it. body: left, right and height of the part the cat can touch. lands: after how many drawn frames, and where */
  pushes: [
    { side: true, x: 378, y: up(ONE + SILL), use: 'parlor window', look: 'swing', top: up(ONE + HEAD), body: [374, 382, HEAD - SILL], dir: 1, rate: 1, lands: [14, 470, up(ONE + HEAD)] },
    { x: 910, y: up(TILES - 24), use: 'loose ceiling tile', look: 'tile', span: hole1, turn: -1, floor: up(0), to: 858, body: [...hole1, 24], under: 12, rate: 1, lands: [30, 858, up(0)] },
    { x: 726, y: up(TILES - 4), use: 'second loose ceiling tile', look: 'tile', span: hole2, turn: 1, wait: 12, floor: up(0), to: 722, body: [708, 744, 10], soft: true, rate: 1, lands: [42, 722, up(0)] }
  ],
  climbs: [{ x: 1266, y0: up(510), y1: up(282), top: up(510) }],
  gaps: [{ x0: duct[0], x1: duct[1], y0: up(TILES + 14), y1: up(TILES), hidden: true }],
  /* what is covered until the cat gets to it, as [left, top, right, bottom] of its front: the parlor until its window is open, the space over the drop ceiling whenever the cat is not in it */
  parlor: { lid: [424, up(TWO - 24) + 10, 1160, up(ONE) + 10], opens: 0 }, space: { lid: [424, up(ONE - 24) + 10, 1160, up(TILES - 6) + 10], room: [hole2[0], up(ONE - 24), 1130, up(TILES)] },
  ways: [],
  /* where the cat walks in front of the furniture: see lane in near.js */
  lanes: [[44, 202, up(0), 8], [904, 1126, up(0), 8], [574, 644, up(0), 8], [530, 620, up(ONE), 8], [788, 952, up(ONE), 8], [1030, 1116, up(ONE), 8], [464, 516, up(TWO), 8]],
  /* from: that many of the pushes have happened before the cat can get there */
  knocks: [
    { kind: 'paper', x: 170, h: 96, in: 0 }, { kind: 'globe', x: 582, h: ONE + 46, in: 1 }, { kind: 'candle', x: 1086, h: ONE + 140, in: 1 }, { kind: 'vase', x: 838, h: TWO + 122, in: 2 }, { kind: 'lantern', x: 1428, h: 140, in: 3 },
    { kind: 'clock', x: 1074, h: 50, in: 4 }, { kind: 'lunch', x: 1000, h: TILES, in: 5, from: 2 }, { kind: 'teapot', x: 612, h: 86, in: 6 }, { kind: 'ball', x: -110, h: 350, in: 0 }, { kind: 'pot', x: -400, h: 500, in: 0 }
  ].map(({ h, ...k }) => ({ ...k, y: up(h) })),
  places: ['Street', 'Secret parlor', 'China storeroom', 'Back yard', 'Repair room', 'Above the ceiling', 'Showroom'],
  placeAt: (x, y) => { const h = FLOOR - y; return x < 397 ? 0 : x > 1157 ? 3 : h > TWO - 40 ? 2 : h > ONE - 30 ? 1 : h >= TILES - 4 ? 5 : x < 797 ? 6 : 4; },
  /* where R takes you. door: a place indoors, not an open window */
  spots: [{ x: 216, y: up(0), face: 1 }, { x: 350, y: up(ONE + 6), face: 1, door: true }, { x: 397, y: up(TWO + SILL), face: 1 }, { x: 916, y: up(TWO), face: 1, door: true }, { x: 1157, y: up(TWO + SILL), face: 1 }, { x: 1204, y: up(280), face: 1, door: true }, { x: 1157, y: up(44), face: -1 }, { x: 868, y: up(TILES), face: -1, door: true }, { x: 720, y: up(0), face: -1, door: true }, { x: 20, y: up(220), face: 1 }],
  /* moved: what is already down when somebody starts there */
  starts: [{ name: 'Street', spot: 0 }, { name: 'Long ledge', spot: 9 }, { name: 'China storeroom', spot: 2 }, { name: 'Repair room window', spot: 6 }],
  pigeons: [[1330, 280, -1], [1236, 510, 1]], cuckoo: { x: 676, h: 118, room: 6 }, reacts: ['the pigeons on the fire escape fly off when the cat comes near', 'the cuckoo pops out of its clock when the cat drops into the showroom'],
  goal: [444, up(56), 494, up(30)], keep: { spot: 0, x: 216, y: up(0) },
  back: BACK,
  /* ---- only for the plain-shapes picture ---- */
  /* short names. A fourth value of 1 means the name is drawn with an outline, for dark or busy places. A fifth is the thing it names, so that the name goes once that has moved. A sixth is a thing that has to move before the name shows */
  tags: [['bench', 90, 16, 1], ['newspapers', 166, 60, 1], ['awning, bounces', 300, 254, 1], ['loose window', 330, ONE + 128, 1, 0], ['spruce', -680, 150, 1], ['every ledge next door holds the cat', -190, 196, 1],
    ['chair', 492, TWO + 60, 1], ['wobbly shelf', 566, TWO + 122, 1], ['wobbly shelf', 694, TWO + 140, 1], ['wobbly shelf', 994, TWO + 124, 1], ['packing case', 838, TWO + 56], ['stairs', 940, TWO + 158, 1],
    ['table', 574, ONE + 14, 1, undefined, 0], ['sofa', 732, ONE + 14, 0, undefined, 0], ['piano', 896, ONE + 40, 0, undefined, 0], ['wobbly shelf', 990, ONE + 152, 1, undefined, 0], ['bookcase', 1074, ONE + 66, 0, undefined, 0], ['stairs', 650, ONE + 158, 1, undefined, 0],
    ['fire escape', 1300, 400, 1], ['crates', 1420, 60], ['work bench', 1078, 16, 1], ['drawers', 1000, 44], ['parts cupboard', 944, 90, 1], ['stairs', 864, 158, 1], ['loose tile', 910, 166, 1, 1], ['trunk', 666, 12], ['dresser', 612, 34], ['wobbly shelf', 556, 164, 1]]
};
if (typeof module !== 'undefined') module.exports = LEVEL;
