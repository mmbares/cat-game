/* Level 4, in plain shapes: a loft condo on two floors of an old brick warehouse, with other condos above, below and next door.
   The cat goes left to right along the lower floor, up one of the tall curtains in the living room, and back from right to left upstairs.
   New here: squeezing. Keep walking at a low opening and the cat flattens itself. Matt's rule: only through vents and under doors, never
   together with a climb, and a vent sits just above the baseboard or up near the ceiling. Four vents, one for each step of the idea:
   introduce (at floor level, just walk), develop (near the ceiling, climb the furniture to it), twist (it passes right over the box in the
   closet, so the cat has to go past it) and conclude (down and back, under the bed, through the last one).
   The stairs are real, but shut off behind glass doors, one above the other. There are no hatches between the floors: the living room is two
   floors high, and the bedroom is a loft that is open to it.
   Heights are pixels above the street's zero. The floors are at 214 and 428. 23 is about a foot: a door is 150 tall.
   A wall is solid from its left face to the right edge of its sawn front, which is drawn 30 further right than the middle of the wall. */
const FLOOR = 862, ONE = 214, TWO = 428, up = h => FLOOR - h;
/* look says which plain shape is drawn: see blocks.js */
const P = (x0, x1, h, use, look = 'none', holds = '', kind = '') => ({ x0, x1, y: up(h), kind, use, look, holds }), W = (x0, h1, x1, h0, use, why = '', edge = 1, side = 0) => ({ x0, y0: up(h1), x1, y1: up(h0), use, why, edge, side }), G = (x0, x1, h, more = {}) => ({ x0, x1, y0: up(h + 14), y1: up(h), ...more });
const LEVEL = {
  name: 'The brick loft',
  left: -90, w: 1680, h: 870, x0: 190, x1: 1576, top: up(617),          // the ceiling is the highest the cat can get
  plats: [
    P(190, 480, ONE, 'study floor', 'floor'), P(590, 866, ONE, 'bathroom floor', 'floor'), P(976, 1576, ONE, 'kitchen and living room floor', 'floor'),
    P(190, 590, TWO, "kids' room floor", 'floor'), P(670, 770, TWO, 'closet floor', 'floor'), P(812, 1198, TWO, 'bedroom loft floor', 'floor'),
    P(480, 590, ONE + 8, 'air vent'), P(866, 976, ONE + 148, 'air vent'), P(590, 812, TWO + 148, 'air vent'), P(590, 670, TWO + 8, 'air vent'),
    // study
    P(200, 234, ONE + 40, 'footstool', 'footstool'), P(306, 332, ONE + 40, 'desk chair', 'chair'), P(344, 424, ONE + 75, 'desk', 'desk'),
    // bathroom: everything stands or hangs against the back wall, so the cat walks in front of it and jumps up onto it
    P(612, 712, ONE + 48, 'rim of the bathtub', 'tub'), P(732, 788, ONE + 76, 'bathroom vanity', 'vanity'), P(812, 838, ONE + 38, 'lid of the toilet', 'toilet'), P(798, 850, ONE + 102, 'lower shelf', 'ledge', 'towels and a plant'), P(806, 858, ONE + 134, 'upper shelf', 'ledge', 'a plant and bottles'),
    // kitchen, under the loft: the vent comes out above the cabinet over the fridge. The cat walks in front of all of it here too
    P(986, 1036, ONE + 140, 'cabinet over the fridge', 'fridge'), P(1044, 1068, ONE + 110, 'kitchen shelf', 'kshelf', 'cups'), P(1114, 1148, ONE + 110, 'second kitchen shelf', 'kshelf', 'jars'), P(1058, 1162, ONE + 78, 'kitchen island', 'island', 'a sink and a bowl of lemons'), P(1076, 1100, ONE + 46, 'bar stool', 'stool'), P(1120, 1144, ONE + 46, 'second bar stool', 'stool'),
    // living room
    P(1318, 1366, ONE + 36, 'leather chair', 'leather'), P(1390, 1444, ONE + 34, 'coffee table', 'coffee'), P(1466, 1562, ONE + 36, 'seat of the sofa', 'sofa'),
    // the curtain rod holds a cat: hop onto it from the top of any curtain, and walk along it
    { ...P(1216, 1574, ONE + 336, 'curtain rod', 'rod'), rope: true, yEnd: up(ONE + 336), sag: 0 },
    // bedroom loft
    P(1020, 1124, TWO + 42, 'bed', 'bed'), P(896, 946, TWO + 70, 'chest of drawers', 'drawers'), P(826, 862, TWO + 112, 'top of the wardrobe', 'linen'),
    // kids' room and closet
    P(196, 242, TWO + 72, 'dresser', 'drawers'), P(284, 320, TWO + 42, 'toy chest', 'chest'), P(328, 364, TWO + 84, 'cube shelf', 'cubes', 'toys and picture books'), P(440, 588, TWO + 125, 'top bunk', 'bunk'), P(706, 750, TWO + 22, 'wooden crate', 'crate')
  ],
  /* Every wall and obstacle says what it is (use) and why a real home would have it there (why). "It stops the cat" is not a reason.
     Plain walls, floors and roofs explain themselves. */
  walls: [
    W(130, 642, 1606, 618, 'ceiling'), W(130, ONE, 1606, 190, 'lower floor'), W(190, TWO, 1198, 404, 'upstairs floor'), W(130, 642, 190, 190, 'outside wall'), W(1576, 642, 1606, 190, 'brick end wall'),
    W(480, ONE + 8, 590, ONE, 'wall between the study and the bathroom'), W(480, 404, 590, ONE + 22, 'wall between the study and the bathroom'),
    W(866, ONE + 148, 976, ONE, 'wall between the bathroom and the kitchen'), W(866, 404, 976, ONE + 162, 'wall between the bathroom and the kitchen'),
    W(590, TWO + 8, 670, TWO, "wall between the kids' room and the closet"), W(590, TWO + 148, 670, TWO + 22, "wall between the kids' room and the closet"), W(670, TWO + 148, 770, TWO + 138, 'closet ceiling'),
    W(770, TWO + 148, 812, TWO, 'wall between the closet and the bedroom'), W(590, 618, 812, TWO + 162, "wall between the kids' room and the bedroom"),
    // furniture that is solid down to the floor: the cat goes over it, never through it
    ...[[200, 234, ONE, 40, 'footstool', 'a place to sit by the window'],
      [896, 946, TWO, 70, 'chest of drawers', 'clothes are in it'], [826, 862, TWO, 112, 'wardrobe', 'clothes are in it'], [1020, 1124, TWO, 42, 'bed', 'somebody sleeps here', 20],
      [196, 242, TWO, 72, 'dresser', "the children's clothes are in it"], [284, 320, TWO, 42, 'toy chest', 'the toys are in it'], [328, 364, TWO, 84, 'cube shelf', 'holds toys and picture books'], [706, 750, TWO, 22, 'wooden crate', 'old shoes are kept in it', 14]].map(([x0, x1, h, tall, use, why, edge = 15]) => W(x0, h + tall, x1, h, use, why, edge, edge))
  ],
  /* low openings the cat flattens itself through: the four vents, in the order of the route */
  gaps: [G(480, 590, ONE + 8, { hidden: true }), G(866, 976, ONE + 148, { hidden: true }), G(590, 812, TWO + 148, { hidden: true }), G(590, 670, TWO + 8, { hidden: true })],
  /* the insides of the vents, which show themselves while the cat is in them: [left, top, right, bottom] */
  ways: [[480, 590, ONE + 8], [866, 976, ONE + 148], [590, 812, TWO + 148], [590, 670, TWO + 8]].map(([a, b, h]) => ({ parts: [[a, up(h + 14), b, up(h)]] })),
  /* where the cat walks in front of the furniture: see lane in near.js */
  lanes: [[294, 438, up(ONE), 8], [614, 850, up(ONE), 8], [992, 1166, up(ONE), 8], [1306, 1572, up(ONE), 8], [428, 589, up(TWO), 8]],
  /* all four curtains at the tall windows. They reach down to whatever stands in front of them: the floor, the leather chair, the floor and the sofa */
  climbs: [[1240, 2], [1356, 38], [1454, 2], [1546, 38]].map(([x, h]) => ({ x, y0: up(TWO + 96), y1: up(ONE + h) })),
  knocks: [
    { kind: 'globe', x: 356, h: ONE + 75, in: 0 }, { kind: 'soap', x: 698, h: ONE + 48, in: 1 }, { kind: 'mug', x: 776, h: ONE + 76, in: 1 },
    { kind: 'jar', x: 1022, h: ONE + 140, in: 2 }, { kind: 'teapot', x: 1148, h: ONE + 78, in: 2 }, { kind: 'vase', x: 1418, h: ONE + 34, in: 3 }, { kind: 'pot', x: 934, h: TWO + 70, in: 4 }, { kind: 'ball', x: 346, h: TWO + 84, in: 5 }, { kind: 'plane', x: 216, h: TWO + 72, in: 5 },
    { kind: 'mouse', x: 1505, h: ONE + 336, in: 3, hung: true }          // the cat's toy mouse: somebody threw it, and its string caught on the curtain rod
  ].map(({ h, ...k }) => ({ ...k, y: up(h) })),
  places: ['Study', 'Bathroom', 'Kitchen', 'Living room', 'Bedroom loft', "Kids' room", 'Closet'],
  placeAt: (x, y) => { const h = FLOOR - y; return h > TWO - 14 && x < 1204 ? x < 630 ? 5 : x < 790 ? h > TWO + 139 ? 5 : 6 : 4 : x < 535 ? 0 : x < 920 ? 1 : x < 1204 ? 2 : 3; },
  /* where R takes you. door: a place indoors, not an open window */
  spots: [{ x: 268, y: up(ONE), face: 1, door: true }, { x: 606, y: up(ONE), face: 1, door: true }, { x: 1004, y: up(ONE + 140), face: 1, door: true }, { x: 1262, y: up(ONE), face: -1, door: true }, { x: 1160, y: up(TWO), face: -1, door: true }, { x: 500, y: up(TWO + 125), face: -1, door: true }],
  starts: [{ name: 'Study', spot: 0 }, { name: 'Living room', spot: 3 }, { name: 'Bedroom loft', spot: 4 }],
  laptop: [374, 414, up(ONE + 75)], reacts: ['letters appear on the laptop when the cat walks over its keys'],
  goal: [706, up(TWO + 48), 750, up(TWO + 22)], keep: { spot: 5, x: 500, y: up(TWO + 125) },
  /* ---- only for the plain-shapes picture ---- */
  /* short names. A fourth value of 1 means the name is drawn with an outline, for dark or busy places */
  tags: [['footstool', 205, ONE + 16, 1], ['stairs', 266, ONE + 162, 1], ['chair', 302, ONE + 22, 1], ['desk', 384, ONE + 44, 1], ['low vent', 466, ONE + 40, 1], ['bathtub', 650, ONE + 24], ['vanity', 748, ONE + 50, 1], ['toilet', 814, ONE + 18], ['shelves', 816, ONE + 116, 1], ['high vent', 850, ONE + 176, 1],
    ['fridge', 1000, ONE + 30], ['island', 1104, ONE + 62, 1], ['stools', 1104, ONE + 24, 1], ['curtains, all four climb', 1232, ONE + 60, 1], ['toy mouse', 1488, ONE + 284, 1], ['chair', 1330, ONE + 22, 1], ['coffee table', 1402, ONE + 10, 1], ['sofa', 1500, ONE + 18],
    ['bed', 1050, TWO + 20, 1], ['drawers', 908, TWO + 30, 1], ['wardrobe', 838, TWO + 62], ['high vent', 800, TWO + 176, 1], ['stairs', 266, TWO + 162, 1], ['dresser', 206, TWO + 30, 1], ['toy chest', 290, TWO + 18, 1], ['cubes', 334, TWO + 36, 1], ['bunk bed', 500, TWO + 110, 1], ['low vent', 576, TWO + 40, 1], ['closet', 700, TWO + 120, 1]]
};
if (typeof module !== 'undefined') module.exports = LEVEL;
