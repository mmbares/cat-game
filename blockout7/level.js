/* Level 7, in plain shapes. Three old apartment buildings with two narrow gaps between them, on a rainy evening. The cat starts in a flower shop and zigzags:
   up the first gap, through a kitchen, up the second gap, back through a bedroom, up the first gap again, and over the roof to the top floor on the right.
   New here: the wall kick. Next to an outside wall, press jump again and the cat kicks off to the other side. Both gaps are narrow enough to go up that way.
   Nothing can be skipped, because each gap is shut halfway up by a fire escape: at 430 in the first gap, at 600 in the second. A cat that slips lands on one of them,
   or on the ground below its last window. The laundry room, at the bottom of the second gap, is a side trip for the iron.
   Heights are written as pixels above the pavement. Every floor is 200 higher than the one below. 23 is about a foot: a door is 150 tall.
   A wall is solid from its left face to the right edge of its front, which is drawn 30 further right than the middle of the wall. */
const FLOOR = 950, up = h => FLOOR - h;
/* A, B and C are the buildings: left side, right side, height, and how many floors */
const A = [100, 508, 626, 3], B = [580, 1086, 626, 3], C = [1158, 1730, 826, 4], ONE = 200, TWO = 400, THREE = 600;
/* look says which plain shape is drawn: see blocks.js */
const P = (x0, x1, h, use, look = 'none', holds = '') => ({ x0, x1, y: up(h), kind: '', use, look, holds }), W = (x0, h1, x1, h0, use, kick = 0, why = '', edge = 1, side = 0) => ({ x0, y0: up(h1), x1, y1: up(h0), use, why, edge, side, ...(kick && { kick }) });
/* the rooms that are open to us: left and right end of the floor, its height, and the height of the sills of the windows on the left and the right */
const ROOMS = [{ x0: 154, x1: 454, h: 0, r: 42 }, { x0: 634, x1: 1032, h: ONE, l: 242, r: 242 }, { x0: 634, x1: 1032, h: TWO, l: 442, r: 442 }, { x0: 1212, x1: 1570, h: 0, l: 42 }, { x0: 1212, x1: 1610, h: THREE, l: 642 }];
const LEVEL = {
  name: 'The rainy gap',
  left: -60, w: 1800, h: 1010, x0: 110, x1: 1700, top: up(768),          // nothing lets the cat get higher than top, so the roof on the right needs no floor
  plats: [
    P(154, 454, 0, 'flower shop floor', 'floor'), P(508, 580, 0, 'ground between the buildings', 'floor'), P(1086, 1158, 0, 'ground between the buildings', 'floor'), P(634, 1032, ONE, 'kitchen floor', 'floor'), P(634, 1032, TWO, 'bedroom floor', 'floor'), P(1212, 1570, 0, 'laundry room floor', 'floor'), P(1212, 1610, THREE, 'living room floor', 'floor'),
    // the windows, and what is in the gaps
    P(454, 508, 42, 'flower shop window sill'), P(580, 634, 242, 'kitchen window sill'), P(1032, 1086, 242, 'kitchen window sill'), P(1032, 1086, 442, 'bedroom window sill'), P(580, 634, 442, 'bedroom window sill'), P(1158, 1212, 42, 'laundry room window sill'), P(1158, 1212, 642, 'living room window sill'),
    P(508, 580, TWO + 30, 'fire escape'), P(1086, 1158, THREE, 'fire escape'), P(1126, 1158, 122, 'rain cover over the laundry window'),
    // flower shop
    P(236, 304, 44, 'flower table', 'flowers'), P(334, 382, 64, 'tall flower table', 'table'), P(414, 446, 42, 'flower crate', 'crate'),
    // kitchen
    P(644, 728, ONE + 60, 'kitchen counter', 'counter', 'a teapot'), P(742, 788, ONE + 118, 'fridge', 'fridge'), P(888, 948, ONE + 44, 'kitchen table', 'table'), P(980, 1026, ONE + 42, 'low cupboard', 'cupboard'),
    // bedroom
    P(644, 700, TWO + 42, 'low bookcase', 'bookcase', 'books'), P(816, 902, TWO + 30, 'bed', 'bed'), P(808, 816, TWO + 50, 'headboard'), P(956, 1020, TWO + 42, 'low bookcase', 'bookcase', 'books'),
    // roofs
    P(262, 508, 626, 'flower shop roof'), P(580, 1086, 626, 'roof'), P(692, 746, 660, 'air vent', 'vent'), P(796, 828, 654, 'wooden crate', 'crate'), P(922, 958, 666, 'chimney', 'chimney'),
    // laundry room
    P(1234, 1274, 42, 'moving carton', 'carton'), P(1292, 1388, 58, 'two washing machines', 'washers'), P(1404, 1444, 102, 'tall dryer', 'dryer'),
    // living room
    P(1234, 1290, THREE + 42, 'low bookcase', 'bookcase', 'books'), P(1414, 1492, THREE + 32, 'sofa', 'sofa')
  ],
  /* Every wall and obstacle says what it is (use) and why a real house would have it there (why). "It stops the cat" is not a reason.
     Plain walls, floors and roofs explain themselves. kick: the cat can kick off its right face (1), its left face (-1) or both (true) */
  walls: [
    W(-60, 0, 1800, -40, 'pavement'),
    W(100, 626, 508, 176, 'flower shop wall', 1), W(100, 176, 154, 0, 'flower shop wall'), W(454, 176, 508, 108, 'flower shop wall', 1), W(454, 42, 508, 0, 'flower shop wall', 1),
    W(580, 200, 1086, 0, 'middle wall', true), W(580, 242, 634, 200, 'kitchen wall', -1), W(1032, 242, 1086, 200, 'kitchen wall', 1), W(580, 442, 634, 308, 'kitchen wall', -1), W(1032, 442, 1086, 308, 'kitchen wall', 1), W(634, 400, 1032, 376, 'bedroom floor'),
    W(580, 576, 634, 508, 'bedroom wall', -1), W(1032, 576, 1086, 508, 'bedroom wall', 1), W(580, 626, 1086, 576, 'middle roof', true),
    W(1158, 42, 1212, 0, 'laundry room wall', -1), W(1158, 642, 1212, 108, 'right wall', -1), W(1212, 600, 1730, 176, 'right wall'), W(1570, 176, 1730, 0, 'laundry room wall'), W(1158, 776, 1212, 708, 'living room wall', -1), W(1610, 776, 1730, 600, 'living room wall'), W(1158, 826, 1730, 776, 'right roof', -1),
    W(508, 430, 580, 422, 'fire escape', 0, 'the way out for the people upstairs', 0), W(1086, 600, 1158, 592, 'fire escape', 0, 'the way out for the people upstairs', 0), W(1126, 122, 1158, 114, 'rain cover', 0, 'keeps the rain out of the open laundry window', 15, 15),
    W(100, 792, 262, 626, 'stair hut', 0, 'the stairs to the roof come out in it', 15, 15),
    // furniture that is solid down to the floor: the cat goes over it, never through it
    ...[[414, 446, 0, 42, 'flower crate', 'the flowers are delivered in it'], [808, 902, TWO, 30, 'bed', 'somebody sleeps here'], [808, 816, TWO + 30, 20, 'headboard', 'part of the bed'], [692, 746, 626, 34, 'air vent', 'lets the damp air out of the bathrooms'], [796, 828, 626, 28, 'wooden crate', 'somebody grows flowers up here'],
      [922, 958, 626, 40, 'chimney', 'the stoves below need it'], [1234, 1274, 0, 42, 'moving carton', 'somebody left it here on moving day'], [1414, 1492, THREE, 32, 'sofa', 'this is the living room']].map(([x0, x1, h, tall, use, why]) => W(x0, h + tall, x1, h, use, 0, why, 15, 15))
  ],
  gaps: [], climbs: [],
  between: [[A[1], B[0]], [B[1], C[0]]],          // the two gaps
  /* where the cat walks in front of the furniture: see lane in near.js */
  lanes: [[226, 396, up(0), 8], [630, 800, up(ONE), 8], [876, 1040, up(ONE), 8], [630, 712, up(TWO), 8], [944, 1036, up(TWO), 8], [1280, 1456, up(0), 8], [1212, 1302, up(THREE), 8]],
  knocks: [
    { kind: 'can', x: 284, h: 44, in: 0 }, { kind: 'pot', x: 358, h: 64, in: 0 }, { kind: 'teapot', x: 706, h: ONE + 60, in: 1 }, { kind: 'bowl', x: 918, h: ONE + 44, in: 1 }, { kind: 'mug', x: 975, h: TWO + 42, in: 2 }, { kind: 'globe', x: 682, h: TWO + 42, in: 2 },
    { kind: 'pot', x: 812, h: 654, in: 3 }, { kind: 'iron', x: 1426, h: 102, in: 4 }, { kind: 'vase', x: 1270, h: THREE + 42, in: 5 }
  ].map(({ h, ...k }) => ({ ...k, y: up(h) })),
  places: ['Flower shop', 'Kitchen', 'Bedroom', 'Outside', 'Laundry room', 'Living room'],
  placeAt: (x, y) => { const h = 950 - y; return x < 481 && h < 176 ? 0 : x > 607 && x < 1059 && h >= 200 && h < 600 ? h < 400 ? 1 : 2 : x > 1185 ? h < 176 ? 4 : 5 : 3; },
  /* where R takes you. door: a place on a roof, not an open window */
  spots: [{ x: 196, h: 0, face: 1 }, { x: 481, h: 42, face: 1 }, { x: 607, h: 242, face: 1 }, { x: 1059, h: 242, face: 1 }, { x: 1059, h: 442, face: -1 }, { x: 607, h: 442, face: -1 }, { x: 640, h: 626, face: 1, door: true }, { x: 1185, h: 42, face: 1 }, { x: 1185, h: 642, face: 1 }].map(({ h, ...s }) => ({ ...s, y: up(h) })),
  starts: [{ name: 'Flower shop', spot: 0 }, { name: 'Second gap', spot: 3 }, { name: 'Bedroom window', spot: 5 }],
  pigeons: [[858, 626], [886, 626], [1010, 626]], reacts: ['the pigeons on the roof fly off when the cat comes near'],
  goal: [1330, up(THREE + 26), 1380, up(THREE)], keep: { spot: 8, x: 1254, y: up(THREE + 42) },
  /* the rain falls outdoors only: everywhere but the open rooms. wet: where drops burst, as [left, right, top, bottom] */
  weather: { kind: 'rain', out: [], wet: [[-60, 1800, up(-18), up(-52)], [270, 470, up(650), up(622)], [560, 1050, up(650), up(622)], [505, 580, up(6), up(-6)], [1092, 1165, up(6), up(-6)], [508, 590, up(434), up(426)], [1086, 1176, up(604), up(596)]] },
  /* ---- only for the plain-shapes picture ---- */
  /* short names. A fourth value of 1 means the name is drawn with an outline, for dark or busy places */
  tags: [['flower table', 262, 14, 1], ['table', 350, 30, 1], ['crate', 424, 14, 1], ['open window', 470, 118, 1], ['fire escape', 540, TWO + 42, 1], ['open window', 606, 320, 1], ['counter', 684, ONE + 24, 1], ['fridge', 762, ONE + 128, 1], ['table', 914, ONE + 16, 1], ['cupboard', 998, ONE + 14, 1], ['open window', 1054, 320, 1],
    ['bookcase', 670, TWO + 52, 1], ['bed', 856, TWO + 12, 1], ['bookcase', 988, TWO + 52, 1], ['open window', 1054, 520, 1], ['open window', 606, 520, 1], ['stair hut', 216, 676, 1], ['air vent', 716, 668, 1], ['chimney', 942, 704, 1], ['fire escape', 1128, THREE - 24, 1], ['rain cover', 1140, 132, 1],
    ['carton', 1250, 14, 1], ['washers', 1340, 66, 1], ['dryer', 1424, 60, 1], ['bookcase', 1262, THREE + 90, 1], ['sofa', 1452, THREE + 12, 1], ['open window', 1200, 720, 1]]
};
/* everything but the rooms: strips above, below and between them. A room is seen from 10 below its floor to 166 above it, and up to 30 past its right end */
{ const R = ROOMS.map(r => [r.x0, up(r.h + 176) + 10, r.x1 + 30, up(r.h) + 10]), cuts = [...new Set([0, LEVEL.h, ...R.flatMap(r => [r[1], r[3]])])].sort((a, b) => a - b);
  for (let i = 1; i < cuts.length; i++) { const [y0, y1] = [cuts[i - 1], cuts[i]]; let x = LEVEL.left; for (const r of R.filter(r => r[1] < y1 && r[3] > y0).sort((a, b) => a[0] - b[0])) { LEVEL.weather.out.push([x, y0, r[0], y1]); x = r[2]; } LEVEL.weather.out.push([x, y0, LEVEL.w, y1]); } }
if (typeof module !== 'undefined') module.exports = LEVEL;
