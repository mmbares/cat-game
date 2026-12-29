/* Level 1. The first floor of an ordinary house: a living room, an archway, and one open room with a dining table at one end
   and a kitchen at the other, with a breakfast bar between them. The cat wakes up in its basket and sees the box on top of a china cupboard. The
   way up is over the breakfast bar, along the counters to the far end of the kitchen, and back along the tops. It should feel cosy and curious.
   New here: jumping, short and long. Heights are written as pixels above the floor: up(34) is a couch seat.
   No run of cupboards is longer than three doors. Where one stops there is something lower, never a hole: a miss up there costs one hop, not the
   whole way round again. Things along one wall stand side by side, never one behind another, and the fridge has room to open. */
const FLOOR = 420, up = h => FLOOR - h;
/* form is how a thing is built (box, legs, shelf, hang); only the plain-shapes version of the level reads it */
const P = (x0, x1, h, use, form = 'box', holds = '', kind = '') => ({ x0, x1, y: up(h), kind, use, form, holds }), W = (x0, h1, x1, h0, use, why = '', edge = 1) => ({ x0, y0: up(h1), x1, y1: up(h0), use, why, edge });
const LEVEL = {
  name: 'Breakfast time',
  left: -36, w: 1660, h: 480, x0: -4, x1: 1640,
  indoors: [28, up(310), 1596, up(0)],                  // the cat never gets outside this box
  plats: [
    P(28, 830, 0, 'living room and dining room floor', 'floor'), P(878, 1596, 0, 'kitchen floor', 'floor'),
    // living room
    P(172, 228, 18, 'low footstool'), P(326, 418, 34, 'couch seat'), P(308, 326, 44, 'couch arm'), P(418, 436, 44, 'couch arm'), P(304, 424, 66, 'couch back', 'none'), P(352, 404, 110, 'wall shelf', 'shelf', 'books'), P(250, 302, 146, 'wall shelf', 'shelf', 'a photo'),
    // dining end, through the archway
    P(562, 592, 40, 'dining chair', 'legs'), P(600, 702, 72, 'dining table', 'legs'), P(738, 830, 66, 'buffet', 'box', 'a fruit bowl'), P(830, 878, 84, 'breakfast bar'),
    // kitchen end, going right under the cupboards, past the sink
    P(878, 978, 78, 'kitchen counter', 'box', 'a sink and a bottle of soap'), P(984, 1014, 40, 'stool', 'legs'), P(1020, 1096, 78, 'stove'), P(1100, 1134, 44, 'trash can'), P(1138, 1250, 78, 'kitchen counter', 'box', 'a toaster'),
    P(1306, 1410, 70, 'breakfast table', 'legs'), P(1424, 1452, 40, 'chair', 'legs'),
    // up the far side
    P(1436, 1482, 108, 'wall shelf', 'shelf', 'spice jars'), P(1526, 1586, 148, 'fridge'),
    P(1430, 1478, 186, 'hanging pan rack', 'hang', 'pans'), P(1270, 1376, 196, 'hanging drying rack', 'hang', 'dish towels'),
    // back along the tops, up and down
    P(1104, 1216, 196, 'top of a kitchen cupboard', 'none'), P(1028, 1104, 168, 'top of the range hood', 'none'), P(950, 1028, 160, 'herb shelf across the window', 'shelf', 'pots of herbs'), P(862, 950, 196, 'top of a kitchen cupboard', 'none'),
    P(752, 850, 196, 'top of a china cupboard', 'none'), P(612, 752, 168, 'plate shelf over the window', 'shelf', 'plates standing up'), P(528, 612, 196, 'top of a china cupboard', 'none')
  ],
  /* The last number is how far the front is drawn past the right side: 1 for the walls of the house, about 9 for furniture. near.js uses it. */
  /* Every wall and obstacle says what it is (use) and why a real house would have it there (why). "It stops the cat" is not a reason.
     Plain walls, floors and roofs explain themselves. */
  walls: [
    W(-20, 330, 1644, 310, 'ceiling'), W(-20, 310, 28, 0, 'outside wall'), W(1596, 310, 1644, 0, 'outside wall'), W(-20, 0, 1644, -20, 'ground'),
    W(480, 310, 528, 160, 'wall between the living room and the dining room'),                        // open below: an archway
    W(830, 84, 878, 0, 'breakfast bar', 'the raised end of the counter, where people eat perched on stools', 9),
    W(172, 18, 228, 0, 'low footstool', 'somewhere to put your feet up', 10), W(308, 34, 436, 0, 'couch', 'somewhere to sit', 9), W(308, 44, 326, 34, 'couch arm', 'part of the couch', 10), W(418, 44, 436, 34, 'couch arm', 'part of the couch', 10),
    W(528, 196, 612, 134, 'china cupboard', 'the good plates', 8), W(752, 196, 850, 134, 'china cupboard', 'the good glasses, above the buffet', 8),
    W(862, 196, 950, 134, 'kitchen cupboard', 'everyday plates and mugs', 8), W(1104, 196, 1216, 134, 'kitchen cupboard', 'cereal and cans', 8), W(1028, 168, 1104, 134, 'range hood', 'takes the steam from the stove below', 11)
  ],
  /* where the cat walks in front of the furniture: see lane in near.js */
  lanes: [[28, 830, up(0), 4], [878, 1596, up(0), 4]],
  climbs: [],
  /* Things to knock off belong where they are: a plate in a row of plates, a mug by the sink, cookies out of reach on top of the cupboards. */
  knocks: [
    { kind: 'clock', x: 378, h: 110, in: 0 }, { kind: 'vase', x: 276, h: 146, in: 0 },
    { kind: 'mug', x: 660, h: 72, in: 1 }, { kind: 'plate', x: 676, h: 168, in: 1 },
    { kind: 'mug', x: 902, h: 78, in: 2 }, { kind: 'teapot', x: 1060, h: 78, in: 2 }, { kind: 'bowl', x: 1362, h: 70, in: 2 }, { kind: 'pot', x: 1564, h: 148, in: 2 }, { kind: 'jar', x: 922, h: 196, in: 2 }
  ].map(({ h, ...k }) => ({ ...k, y: up(h) })),
  places: ['Living room', 'Dining room', 'Kitchen'],
  placeAt: (x, y) => x >= 832 ? 2 : x >= 504 ? 1 : 0,
  /* where R takes you. door: a place indoors, not one of the open windows that level 2 teaches */
  spots: [{ x: 84, y: up(0), face: 1 }, { x: 854, y: up(84), face: 1, door: true }],
  starts: [{ name: 'Living room', spot: 0 }, { name: 'Kitchen', spot: 1 }],
  reacts: ['the toast pops up when the cat lands on the counter beside the toaster'],
  goal: [540, up(222), 590, up(196)],
  // Jamb coordinates in world space. Art and dust use the same openings.
  daylight: {head: 189, sill: 326, rail: 258, run: 1.03, windows: [[50,160],[620,744],[958,1036],[1274,1384]]},
  toaster: 1224
};
if (typeof module !== 'undefined') module.exports = LEVEL;
