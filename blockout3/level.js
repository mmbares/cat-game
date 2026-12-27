/* Level 3, in plain shapes. The neighbors' house: the cat comes in from the side yard by an open window. A living room and a front hall
   below, a bedroom right above the living room. A toddler lives here,
   so there is a gate at the bottom of the stairs and another at the top. Both are too tall to jump, and the cat goes over them by the curtains.
   The box is on the wardrobe, right above the window it came in by. It should feel like sneaking through someone else's house.
   New here: climbing. A curtain under a wooden curtain box ends in a place to stand. The bedroom ones hang from the ceiling and end in nothing, so
   there the cat has to leap from one to the other. Heights are written as pixels above the ground floor; the upstairs floor is at U.
   The rooms were furnished first and the route found afterwards. 23 is about a foot: a door is 154 tall, a gate 78 (the extra tall kind), a step 15. */
const FLOOR = 640, U = 270, up = h => FLOOR - h;
/* look says which plain shape is drawn: see blocks.js */
const P = (x0, x1, h, use, look = 'none', holds = '', kind = '') => ({ x0, x1, y: up(h), kind, use, look, holds }), W = (x0, h1, x1, h0, use, why = '', edge = 1, side = 0) => ({ x0, y0: up(h1), x1, y1: up(h0), use, why, edge, side });
/* the stairs: eight steps up to the right, the landing, then eight steps back up to the left */
const FOOT = 994, TREAD = 22, STEP = 15, LAND = 135, TURN = FOOT + 8 * TREAD, EIGHT = [1, 2, 3, 4, 5, 6, 7, 8], WHY = 'the way up to the bedroom';
const LEVEL = {
  name: 'Curtain call',
  left: -330, w: 1374, h: 710, x0: -290, x1: 1320, top: up(520),          // nothing lets the cat get higher than top, so the roof needs no floor
  plats: [
    P(-300, -20, -20, 'side yard grass', 'floor'), P(-112, -46, 15, 'garden bench', 'gbench'), P(-122, -56, 45, 'back of the garden bench'), P(-36, 40, 75, 'living room window sill', 'none'),
    P(28, FOOT, 0, 'living room and front hall floor', 'floor'), P(28, FOOT, U, 'bedroom and upstairs hall floor', 'floor'), P(TURN, 1290, LAND, 'stair landing', 'floor'),
    // living room
    P(74, 114, 45, 'side table', 'legs'), P(236, 280, 35, 'armchair seat'), P(222, 236, 50, 'armchair arm'), P(280, 294, 50, 'armchair arm'), P(228, 288, 75, 'armchair back', 'armchair'),
    P(336, 452, 70, 'low bookcase', 'bookcase', 'books'),
    P(548, 602, 38, 'piano bench', 'bench'), P(514, 640, 55, 'piano keys', 'keys'), P(514, 640, 92, 'top of the piano', 'piano', 'sheet music'),
    // front hall, up to the gate
    P(877, 911, 84, 'hall window sill', 'sill'), P(846, 942, 165, 'curtain box over the hall window', 'cbox'), P(984, 992, 78, 'top of the stair gate', 'gate'),
    // stairs
    ...EIGHT.map(i => P(FOOT + (i - 1) * TREAD, FOOT + i * TREAD, i * STEP, 'stair', 'step')), ...EIGHT.map(i => P(TURN - i * TREAD, TURN - (i - 1) * TREAD, LAND + i * STEP, 'stair', 'step2')),
    P(1198, 1234, 215, 'stair window sill', 'sill'), P(1174, 1258, 330, 'curtain box over the stair window', 'cbox'), P(1104, 1132, 326, 'top of a picture frame', 'frame'), P(1036, 1064, 368, 'top of a picture frame', 'frame'),
    // upstairs hall
    P(984, 992, U + 78, 'top of the upper stair gate', 'gate'), P(908, 950, U + 26, 'laundry basket', 'basket'), P(784, 856, U + 48, 'hall table', 'legs'),
    // bedroom
    P(592, 632, U + 45, 'nightstand', 'nightstand'), P(572, 582, U + 90, 'headboard', 'headboard'), P(438, 572, U + 45, 'bed', 'bed'), P(428, 438, U + 66, 'footboard', 'footboard'), P(478, 548, U + 138, 'shelf over the bed', 'shelf', 'picture books'),
    P(50, 184, U + 160, 'top of the wardrobe', 'wardrobe')
  ],
  /* Every wall and obstacle says what it is (use) and why a real house would have it there (why). "It stops the cat" is not a reason.
     Plain walls, floors and roofs explain themselves. */
  walls: [
    W(-20, 540, 1338, 520, 'house roof'), W(-20, 520, 28, 148, 'outside wall'), W(-20, 75, 28, -20, 'outside wall'), W(1290, 520, 1338, -20, 'outside wall'), W(-20, 0, 1338, -20, 'ground floor'),
    W(-310, 540, -262, -20, 'row of tall evergreens', 'keeps the two gardens apart'),
    W(700, U - 20, 748, 160, 'wall between the living room and the front hall'), W(700, 520, 748, U + 154, 'wall between the bedroom and the upstairs hall'),          // open below: an archway and a doorway
    W(28, U, FOOT, U - 20, 'upstairs floor'),
    W(984, 78, 992, 0, 'stair gate', 'a toddler lives here', 1, 4), W(984, U + 78, 992, U, 'upper stair gate', 'a toddler sleeps upstairs', 1, 4),
    ...EIGHT.map(i => W(FOOT + (i - 1) * TREAD, i * STEP, FOOT + i * TREAD, 0, 'staircase', WHY, 15, 12)), W(TURN, LAND, 1290, 0, 'staircase', WHY, 15, 12)
  ],
  /* a curtain with a top ends in a curtain box to stand on; one without hangs from the ceiling */
  climbs: [
    { x: 863, y0: up(165), y1: up(2), top: up(165) }, { x: 925, y0: up(165), y1: up(2), top: up(165) },
    { x: 1190, y0: up(330), y1: up(LAND + 2), top: up(330) }, { x: 1242, y0: up(330), y1: up(LAND + 2), top: up(330) },
    { x: 392, y0: up(U + 205), y1: up(U + 108) }, { x: 280, y0: up(U + 205), y1: up(U + 108) }
  ],
  knocks: [
    { kind: 'pot', x: -18, h: 75, in: 0 },
    { kind: 'mug', x: 94, h: 45, in: 1 }, { kind: 'globe', x: 400, h: 70, in: 1 }, { kind: 'metronome', x: 618, h: 92, in: 1 },
    { kind: 'pot', x: 894, h: 84, in: 2 }, { kind: 'vase', x: 1216, h: 215, in: 3 }, { kind: 'photo', x: 818, h: U + 48, in: 4 },
    { kind: 'clock', x: 612, h: U + 45, in: 5 }, { kind: 'piggy', x: 500, h: U + 138, in: 5 }
  ].map(({ h, ...k }) => ({ ...k, y: up(h) })),
  places: ['Side yard', 'Living room', 'Front hall', 'Stairs', 'Upstairs hall', 'Bedroom'],
  placeAt: (x, y) => { const h = 640 - y; return x < 4 ? 0 : x < 724 ? h > 255 ? 5 : 1 : x > 992 && h > 125 ? 3 : h > 255 ? 4 : 2; },
  /* where R takes you. door: a place indoors, not an open window */
  spots: [{ x: -210, y: up(-20), face: 1 }, { x: 4, y: up(75), face: 1 }, { x: 724, y: up(0), face: 1, door: true }, { x: 1216, y: up(LAND), face: 1, door: true }, { x: 724, y: up(U), face: -1, door: true }],
  starts: [{ name: 'Side yard', spot: 0 }, { name: 'Stair landing', spot: 3 }, { name: 'Bedroom', spot: 4 }],
  reacts: ['the piano plays a note for every key the cat steps on'],
  goal: [60, up(U + 186), 110, up(U + 160)], keep: { spot: 4, x: 150 },
  /* ---- only for the plain-shapes picture ---- */
  /* short names. A fourth value of 1 means the name is drawn with an outline, for dark or busy places */
  tags: [['bench', -92, -8, 1], ['open window', -22, 162, 1], ['side table', 86, 24, 1], ['armchair', 258, 14], ['bookcase', 392, 76, 1], ['piano', 576, 70], ['archway', 700, 172, 1], ['front door', 780, 120, 1], ['curtain', 850, 100, 1], ['curtain', 922, 116, 1], ['stair gate', 958, 88, 1], ['stairs', 1118, 40],
    ['curtain', 1176, 250, 1], ['curtain', 1232, 266, 1], ['picture', 1106, 300, 1], ['picture', 1038, 342, 1], ['stair gate', 958, U + 88, 1], ['laundry', 922, U + 6, 1], ['hall table', 812, U + 24, 1], ['doorway', 700, U + 166, 1],
    ['nightstand', 602, U + 14], ['bed', 502, U + 18], ['shelf', 502, U + 119, 1], ['curtain', 380, U + 160, 1], ['curtain', 268, U + 160, 1], ['wardrobe', 118, U + 70]],
  windows: [[876, 912, 84, 154], [1198, 1234, 215, 318], [294, 378, U + 108, U + 208]],
  between: [{ x: 700, h1: U - 20, h0: 0, open: 160 }, { x: 700, h1: 520, h0: U, open: U + 154 }], opening: [148, 75], trees: [-258, 250]
};
if (typeof module !== 'undefined') module.exports = LEVEL;
