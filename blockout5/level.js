/* Level 5, in plain shapes. A tall town house in the middle of being renovated, cut open: most of its two upper floors is gone, and a scaffold
   tower stands in the hole. Furniture waits under dust sheets. The box is on a covered wardrobe at the very top.
   New here: knocking things into place. Whatever leans, falls, and always makes a way. Learned at a ladder that hangs over solid ground, where nothing
   can go wrong. The way only goes up, so nothing can be skipped, and whoever falls lands on an earlier floor and goes back up over what is already down.
   Heights are written as pixels above the ground floor. The floors are at 0, 230 and 460. 23 is about a foot: a door is 150 tall.
   A wall is solid from its left face to the right edge of its cut front, which is drawn 30 further right than the middle of the wall. */
const FLOOR = 830, ONE = 230, TWO = 460, up = h => FLOOR - h;
/* look says which plain shape is drawn: see blocks.js. after, until, before: see live() in engine.js */
const P = (x0, x1, h, use, look = 'none', more = {}) => ({ x0, x1, y: up(h), kind: '', use, look, holds: '', ...more }), W = (x0, h1, x1, h0, use, why = '', edge = 1, side = 0, more = {}) => ({ x0, y0: up(h1), x1, y1: up(h0), use, why, edge, side, ...more });
/* what is solid down to the floor: the cat goes over it, never through it */
const SOLID = [
  [108, 150, 0, 40, 'crate of door handles', 'the old handles go back on at the end', 'crate'], [230, 384, 0, 46, 'stack of lumber', 'the new floor boards', 'lumber'], [466, 508, 0, 48, 'sacks of plaster', 'the walls still need plastering', 'sacks'],
  [800, 850, 0, 46, 'covered armchair', 'the sheet keeps the dust off it', 'sheeted'], [864, 1000, 0, 92, 'covered piano', 'too heavy to carry out', 'sheeted'], [1078, 1118, 0, 42, 'crate of tiles', 'they are for the new kitchen', 'crate'],
  [946, 988, ONE, 32, 'sacks of plaster', 'the walls still need plastering', 'sacks'], [872, 916, ONE, 42, 'tool chest', 'the carpenters keep their tools in it', 'crate'],
  [400, 462, ONE, 44, 'covered sofa', 'the sheet keeps the dust off it', 'sheeted'], [212, 262, ONE, 84, 'stack of floor tiles', 'they are for the new bathroom', 'tiles'], [160, 196, ONE, 44, 'crate of nails', 'the carpenters need them', 'crate'],
  [208, 318, TWO, 44, 'covered chest of drawers', 'the sheet keeps the dust off it', 'sheeted'], [318, 352, TWO, 86, 'covered grandfather clock', 'the sheet keeps the dust off it', 'sheeted'],
  [936, 996, TWO, 46, 'covered dresser', 'the sheet keeps the dust off it', 'sheeted'], [1180, 1270, TWO, 132, 'covered wardrobe', 'too heavy to carry out', 'sheeted']
];
/* a board or a ladder that stands on its end at x and tips over to one side: until it lands it is in the way, afterwards it is a bridge */
const board = (i, x, h, len, dir, use) => ({
  plats: [P(dir > 0 ? x : x - len, dir > 0 ? x + len : x, h, use + ', tipped over', 'none', { after: i, wait: 14 }), P(x - 3, x + 3, h + len, 'end of the ' + use, 'none', { until: i, wait: 14 })],
  walls: [W(x - 3, h + len, x + 3, h, use + ' on its end', 'somebody leaned it there', 0, 0, { until: i, wait: 14, look: 'none' }), W(dir > 0 ? x : x - len, h, dir > 0 ? x + len : x, h - 7, use + ', tipped over', 'somebody leaned it there', 0, 0, { after: i, wait: 14, look: 'none' })],
  push: { x, y: up(h), use, look: use === 'long ladder' ? 'rungs' : 'board', dir, base: x, len, body: [x - 3, x + 3, len], rate: 26 / 14, lands: [26, x + dir * len, up(h)] }
});
/* a ladder hooked up out of the way, with its foot at h1. Touch its foot and it slides down to h0 and stands beside the edge of the floor above */
const TALL = 250, ladder = (i, x, h1, h0) => ({
  plat: P(x - 12, x + 12, h0 + ONE, 'top of the ladder', 'none', { after: i, wait: 16 }),
  push: { x, y: up(h1), use: 'ladder', look: 'ladder', to: up(h0), tall: TALL, body: [x - 9, x + 9, TALL], soft: true, rate: 1, lands: [16, x, up(h0)] },
  climb: { x, y0: up(h0 + ONE), y1: up(h0 + 2), top: up(h0 + ONE), after: i, wait: 16 }
});
const first = ladder(0, 1146, 112, 0), plank = board(1, 872, ONE + 42, 150, -1, 'plank'), second = ladder(3, 138, ONE + 116, ONE), loose = board(4, 434, TWO, 164, 1, 'loose plank'), long = board(5, 724, TWO, 164, 1, 'long ladder');
const LEVEL = {
  name: 'The hollow house',
  left: -230, w: 1400, h: 890, x0: 60, x1: 1300, top: up(700),
  plats: [
    P(84, 1270, 0, 'ground floor', 'floor'), P(84, 500, ONE, 'first floor', 'floor'), P(866, 1130, ONE, 'first floor', 'floor'), P(1196, 1270, ONE, 'first floor', 'floor'), P(150, 440, TWO, 'top floor', 'floor'), P(880, 1270, TWO, 'top floor', 'floor'),
    ...SOLID.map(([x0, x1, h, tall, use, , look]) => P(x0, x1, h + tall, use, look)),
    // benches: the cat jumps up in front of them and lands on top
    P(680, 742, 46, 'sawhorse table', 'trestle'), P(1034, 1096, ONE + 44, 'sawhorse table', 'trestle'), P(1080, 1146, TWO + 48, 'paint table', 'trestle'),
    P(590, 730, ONE + 42, 'lower deck of the scaffold', 'deck'), P(590, 730, TWO, 'upper deck of the scaffold', 'deck'),
    first.plat, ...plank.plats, P(248, 282, ONE + 122, 'tool box', 'none', { before: 2 }), P(266, 300, ONE + 42, 'tool box, knocked down', 'none', { after: 2, wait: 12 }), second.plat, ...loose.plats, ...long.plats
  ],
  walls: [
    W(30, 700, 84, 0, 'outside wall'), W(1270, 700, 1324, 0, 'outside wall'), W(30, 0, 1324, -24, 'ground floor'),
    W(84, ONE, 500, ONE - 24, 'first floor'), W(866, ONE, 1130, ONE - 24, 'first floor'), W(1196, ONE, 1270, ONE - 24, 'first floor'), W(150, TWO, 440, TWO - 24, 'top floor'), W(880, TWO, 1270, TWO - 24, 'top floor'),
    ...SOLID.map(([x0, x1, h, tall, use, why]) => W(x0, h + tall, x1, h, use, why, 15, 15)),
    ...plank.walls, W(248, ONE + 122, 282, ONE + 84, 'tool box', 'somebody put it down there', 0, 0, { before: 2, look: 'none' }), ...loose.walls, ...long.walls
  ],
  /* things to knock into place, in the order they come. body: left, right and height of the part the cat can touch. lands: after how many drawn frames, and where */
  pushes: [
    first.push, plank.push, { x: 265, y: up(ONE + 84), use: 'tool box', look: 'box', to: 283, floor: up(ONE), edge: 262, body: [248, 282, 38], under: 12, rate: 2, lands: [24, 283, up(ONE)] }, second.push, loose.push, long.push,
    { x: 1180, y: up(TWO + 132), use: 'dust sheet', look: 'sheet', foot: up(TWO + 18), body: [1160, 1178, 20], reach: 16, soft: true, rate: 1.4, lands: [34, 1174, up(TWO + 18)] }
  ],
  climbs: [first.climb, second.climb, { x: 1173, y0: up(TWO + 132), y1: up(TWO + 22), top: up(TWO + 132), wall: 1, after: 6, wait: 25 }],
  gaps: [], ways: [],
  /* where the cat walks in front of the furniture: see lane in near.js */
  lanes: [[664, 760, up(0), 8], [1018, 1112, up(ONE), 8], [1064, 1150, up(TWO), 8]],
  /* what the builders left lying around */
  knocks: [
    { kind: 'tape', x: 252, h: 46, in: 0 }, { kind: 'paint', x: 720, h: 46, in: 0 }, { kind: 'bucket', x: 1212, h: ONE, in: 1 }, { kind: 'drill', x: 1064, h: ONE + 44, in: 1 }, { kind: 'hat', x: 612, h: ONE + 42, in: 1 },
    { kind: 'roller', x: 440, h: ONE + 44, in: 1 }, { kind: 'level', x: 336, h: TWO + 86, in: 2 }, { kind: 'paint2', x: 1100, h: TWO + 48, in: 2 }
  ].map(({ h, ...k }) => ({ ...k, y: up(h) })),
  places: ['Ground floor', 'First floor', 'Top floor'],
  placeAt: (x, y) => { const h = FLOOR - y; return h >= TWO - 30 ? 2 : h >= ONE - 30 ? 1 : 0; },
  /* where R takes you. door: a place indoors, not an open window */
  spots: [{ x: 560, y: up(0), face: 1 }, { x: 1112, y: up(ONE), face: -1, door: true }, { x: 660, y: up(ONE + 42), face: -1, door: true }, { x: 480, y: up(ONE), face: -1, door: true }, { x: 176, y: up(TWO), face: 1, door: true }, { x: 690, y: up(TWO), face: 1, door: true }, { x: 906, y: up(TWO), face: 1, door: true }],
  /* moved: what is already down when somebody starts there */
  starts: [{ name: 'Ground floor', spot: 0 }, { name: 'First floor', spot: 1, moved: 1 }, { name: 'Top floor', spot: 4, moved: 4 }],
  pigeons: [[770, TWO + 60, 1], [792, TWO + 60, -1], [1000, ONE + 56, 1]], reacts: ['the pigeons on the window sills fly off when the cat comes near'],
  goal: [1207, up(TWO + 158), 1257, up(TWO + 132)], keep: { spot: 6, x: 1090, y: up(TWO + 48) },
  /* ---- only for the plain-shapes picture ---- */
  windows: [[164, TWO + 60, 1], [350, TWO + 60, 1], [540, TWO + 60, 1], [750, TWO + 60, 1], [964, TWO + 60, 1], [1140, TWO + 60, 1], [164, ONE + 56], [350, ONE + 56], [540, ONE + 56], [750, ONE + 56], [964, ONE + 56], [1140, ONE + 56], [164, 56], [350, 56], [964, 56], [1140, 56]],
  /* short names. A fourth value of 1 means the name is drawn with an outline, for dark or busy places. A fifth is the thing it names, so that the name goes once that has fallen */
  tags: [['ladder', 1190, 160, 1, 0], ['plank', 912, ONE + 150, 1, 1], ['tool box', 262, ONE + 132, 1, 2], ['ladder', 190, ONE + 170, 1, 3], ['loose plank', 400, TWO + 172, 1, 4], ['long ladder', 712, TWO + 172, 1, 5], ['dust sheet', 1148, TWO + 150, 1, 6],
    ['sawhorse table', 712, 14, 1], ['armchair', 822, 14], ['piano', 930, 40], ['lumber', 306, 14], ['sofa', 432, ONE + 12], ['tiles', 238, ONE + 30], ['tool chest', 890, ONE + 12], ['drawers', 262, TWO + 12], ['clock', 336, TWO + 34], ['dresser', 966, TWO + 12], ['paint table', 1112, TWO + 14, 1], ['wardrobe', 1224, TWO + 60], ['scaffold', 662, ONE + 14, 1]]
};
if (typeof module !== 'undefined') module.exports = LEVEL;
