/* Level 1, in plain shapes. The first floor of an ordinary house: a living room, an archway, and one open room with a dining table at one end
   and a kitchen at the other, with a breakfast bar between them. The cat wakes up in its basket and sees the box on top of a china cupboard. The
   way up is over the breakfast bar, along the counters to the far end of the kitchen, and back along the tops. It should feel cosy and curious.
   New here: jumping, short and long. Heights are written as pixels above the floor: up(38) is a couch seat.
   No run of cupboards is longer than three doors. Where one stops there is something lower, never a hole: a miss up there costs one hop, not the
   whole way round again. Things along one wall stand side by side, never one behind another, and the fridge has room to open. */
const FLOOR = 420, up = h => FLOOR - h;
/* form says how the plain shape is drawn: box stands on the floor, legs is a top on legs, shelf hangs on the wall, hang hangs from the ceiling */
const P = (x0, x1, h, use, form = 'box', holds = '', kind = '') => ({ x0, x1, y: up(h), kind, use, form, holds }), W = (x0, h1, x1, h0, use, why = '') => ({ x0, y0: up(h1), x1, y1: up(h0), use, why });
const LEVEL = {
  name: 'Breakfast time',
  edge: 15, left: -36, w: 1660, h: 480, x0: -4, x1: 1640,
  indoors: [28, up(310), 1596, up(0)],                  // the cat never gets outside this box
  plats: [
    P(28, 830, 0, 'living room and dining room floor', 'floor'), P(878, 1596, 0, 'kitchen floor', 'floor'),
    // living room
    P(172, 228, 18, 'toy box'), P(308, 418, 38, 'couch seat'), P(418, 436, 56, 'couch arm'), P(318, 408, 72, 'couch back', 'none'), P(352, 404, 110, 'wall shelf', 'shelf', 'books'), P(250, 302, 146, 'wall shelf', 'shelf', 'a photo'),
    // dining end, through the archway
    P(562, 592, 40, 'dining chair', 'legs'), P(600, 702, 72, 'dining table', 'legs'), P(738, 830, 66, 'buffet', 'box', 'a fruit bowl'), P(830, 878, 84, 'breakfast bar'),
    // kitchen end, going right under the cupboards, past the sink
    P(878, 978, 78, 'kitchen counter', 'box', 'a sink and a bottle of soap'), P(984, 1014, 40, 'stool', 'legs'), P(1020, 1096, 78, 'stove'), P(1100, 1134, 44, 'trash can'), P(1138, 1250, 78, 'kitchen counter', 'box', 'a toaster'),
    P(1306, 1410, 70, 'breakfast table', 'legs'), P(1416, 1444, 40, 'chair', 'legs'),
    // up the far side
    P(1436, 1482, 108, 'wall shelf', 'shelf', 'spice jars'), P(1526, 1586, 148, 'fridge'),
    P(1430, 1478, 186, 'hanging pan rack', 'hang', 'pans'), P(1270, 1376, 196, 'hanging drying rack', 'hang', 'dish towels'),
    // back along the tops, up and down
    P(1104, 1216, 196, 'top of a kitchen cupboard', 'none'), P(1028, 1104, 168, 'top of the range hood', 'none'), P(950, 1028, 160, 'herb shelf across the window', 'shelf', 'pots of herbs'), P(862, 950, 196, 'top of a kitchen cupboard', 'none'),
    P(752, 850, 196, 'top of a china cupboard', 'none'), P(612, 752, 168, 'plate shelf over the window', 'shelf', 'plates standing up'), P(528, 612, 196, 'top of a china cupboard', 'none')
  ],
  /* Every wall and obstacle says what it is (use) and why a real house would have it there (why). "It stops the cat" is not a reason.
     Plain walls, floors and roofs explain themselves. */
  walls: [
    W(-20, 330, 1644, 310, 'ceiling'), W(-20, 310, 28, 0, 'outside wall'), W(1596, 310, 1644, 0, 'outside wall'), W(-20, 0, 1644, -20, 'ground'),
    W(480, 310, 528, 160, 'wall between the living room and the dining room'),                        // open below: an archway
    W(830, 84, 878, 0, 'breakfast bar', 'the raised end of the counter, where people eat perched on stools'),
    W(172, 18, 228, 0, 'toy box', 'toys are kept in it, by the window where they get played with'), W(308, 38, 436, 0, 'couch', 'somewhere to sit'), W(418, 56, 436, 38, 'couch arm', 'part of the couch'),
    W(528, 196, 612, 134, 'china cupboard', 'the good plates'), W(752, 196, 850, 134, 'china cupboard', 'the good glasses, above the buffet'),
    W(862, 196, 950, 134, 'kitchen cupboard', 'everyday plates and mugs'), W(1104, 196, 1216, 134, 'kitchen cupboard', 'cereal and cans'), W(1028, 168, 1104, 134, 'range hood', 'takes the steam from the stove below')
  ],
  climbs: [],
  knocks: [
    { kind: 'clock', x: 378, h: 110, in: 0 }, { kind: 'vase', x: 276, h: 146, in: 0 },
    { kind: 'mug', x: 660, h: 72, in: 1 }, { kind: 'globe', x: 676, h: 168, in: 1 },
    { kind: 'mug', x: 902, h: 78, in: 2 }, { kind: 'teapot', x: 1060, h: 78, in: 2 }, { kind: 'mug', x: 1362, h: 70, in: 2 }, { kind: 'pot', x: 1564, h: 148, in: 2 }, { kind: 'vase', x: 922, h: 196, in: 2 }
  ].map(({ h, ...k }) => ({ ...k, y: up(h) })),
  places: ['Living room', 'Dining room', 'Kitchen'],
  placeAt: (x, y) => x >= 832 ? 2 : x >= 504 ? 1 : 0,
  /* where R takes you. door: a place indoors, not one of the open windows that level 2 teaches */
  spots: [{ x: 84, y: up(0), face: 1 }, { x: 854, y: up(84), face: 1, door: true }],
  starts: [{ name: 'Living room', spot: 0 }, { name: 'Kitchen', spot: 1 }],
  reacts: ['the toast pops up when the cat lands on the counter beside the toaster'],
  goal: [540, up(222), 590, up(196)],
  /* ---- only for the plain-shapes picture ---- */
  /* short names. A fourth value of 1 means the name sits on the dark wall, not on the object */
  tags: [['toy box', 202, 0], ['couch', 362, 0], ['shelf', 378, 90, 1], ['shelf', 276, 128, 1], ['archway', 440, 172, 1], ['chair', 577, 12, 1], ['dining table', 652, 44, 1], ['buffet', 784, 12], ['bar', 854, 30], ['china cupboard', 570, 143], ['china cupboard', 801, 143], ['plate shelf', 682, 152, 1],
    ['counter', 928, 14], ['herb shelf', 989, 142, 1], ['stool', 999, 8, 1], ['stove', 1060, 50], ['trash can', 1117, 14], ['counter', 1194, 18], ['breakfast table', 1358, 40, 1], ['chair', 1430, 6, 1], ['shelf', 1459, 90, 1], ['fridge', 1556, 80], ['pan rack', 1454, 162, 1], ['drying rack', 1323, 170, 1], ['kitchen cupboard', 1160, 143], ['kitchen cupboard', 906, 143], ['range hood', 1066, 144]],
  /* walls that stand between the rooms, how tall they are, and the openings in them */
  between: [{ x: 480, h: 310, wall: true }], openings: [{ at: 480, h1: 160, h0: 0 }],
  /* cupboard doors: x from and to, height from and to, how many, and whether they are glass */
  doors: [[528, 612, 134, 196, 2, 1], [752, 850, 134, 196, 2, 1], [862, 950, 134, 196, 2], [1104, 1216, 134, 196, 3], [738, 830, 0, 66, 2], [878, 978, 0, 78, 2], [1138, 1250, 0, 78, 3], [1020, 1096, 0, 78, 1, 1]], fridge: 1526, sink: [938, 972], toaster: 1224,
  decor: [['basket', 50, 118, 12, 0], ['front door', 60, 124, 154, 0], ['window', 172, 262, 236, 176], ['window', 1300, 1402, 180, 92], ['window', 648, 760, 152, 90], ['bright window', 974, 1050, 194, 94], ['bowl', 1356, 1380, 8, 0]]
};
if (typeof module !== 'undefined') module.exports = LEVEL;
