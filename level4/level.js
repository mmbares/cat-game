/* Level 4. A tall family house, cut open: the cat goes up through it by the ways people never use. A basement with a storage room
   and a furnace room, a study and a bathroom above, a kids' room and a sewing room at the top. The box is on the sewing room cupboard.
   New here: squeezing. Keep walking at a low gap and the cat flattens itself. Gaps under things are always in plain sight. A way inside a wall
   shows only its opening until the cat is in it (ways). Learned at the cat door, where nothing can go wrong, and then used six times, and once more under the
   playhouse in the yard, which is a side trip for the toy glider stuck on its roof: nobody can get up there from the lawn side.
   The stairs are real, but shut off behind glass doors, one above the other. The house goes on behind these rooms: its side is long, with
   windows for the stairwell and the back rooms so none of the rooms has a window in its back wall.
   Heights are written as pixels above the basement floor. The floors are at 0, 214 and 428. 23 is about a foot: a door is 150 tall.
   A wall is solid from its left face to the right edge of its cut front, which is drawn 30 further right than the middle of the wall. */
const FLOOR = 770, ONE = 214, TWO = 428, GROUND = 182, up = h => FLOOR - h;
/* look names the kind of thing it is. art/house4.py paints each one; the plain-shapes version is in blockout4 */
const P = (x0, x1, h, use, look = 'none', holds = '', kind = '') => ({ x0, x1, y: up(h), kind, use, look, holds }), W = (x0, h1, x1, h0, use, why = '', edge = 1, side = 0) => ({ x0, y0: up(h1), x1, y1: up(h0), use, why, edge, side }), G = (x0, x1, h, more = {}) => ({ x0, x1, y0: up(h + 14), y1: up(h), ...more });
const LEVEL = {
  name: 'Behind the walls',
  left: -340, w: 1240, h: 830, x0: -200, x1: 1180, top: up(641),          // nothing lets the cat get higher than top, so the roof needs no floor
  plats: [
    P(-178, 130, GROUND, 'side yard grass', 'floor'), P(184, 1020, 0, 'basement floor', 'floor'), P(148, 575, ONE, 'study floor', 'floor'), P(675, 1020, ONE, 'bathroom floor', 'floor'), P(148, 700, TWO, "kids' room floor", 'floor'), P(800, 1130, TWO, 'sewing room floor', 'floor'),
    // storage room
    P(352, 450, 72, 'work table', 'worktable'), P(478, 522, 42, 'moving carton', 'carton'),
    // furnace room, and the pipes behind its wall
    P(800, 842, 34, 'wooden crate', 'crate'), P(872, 930, 76, 'laundry sink', 'sink'), P(960, 1012, 115, 'water heater', 'heater'), P(1020, 1056, 115, 'duct from the furnace room'), P(1056, 1130, 115, 'bottom of the pipe chase'), P(1098, 1130, 176, 'timber block between the studs'), P(1020, 1080, ONE, 'end of the duct under the bathroom'),
    // bathroom
    P(894, 984, ONE + 48, 'rim of the bathtub'), P(780, 807, ONE + 38, 'lid of the toilet', 'toilet'), P(763, 793, ONE + 70, 'toilet tank'), P(684, 740, ONE + 75, 'bathroom vanity', 'vanity'), P(575, 675, ONE + 115, 'air duct'),
    // study
    P(506, 564, ONE + 110, 'top of the bookcase', 'bookcase', 'books'), P(412, 488, ONE + 75, 'desk', 'desk'), P(368, 396, ONE + 40, 'desk chair', 'chair'), P(352, 404, ONE + 122, 'wall shelf', 'shelf', 'a vase and two books'), P(206, 240, ONE + 40, 'footstool', 'footstool'), P(130, 148, ONE + 75, 'study window sill'),
    // outside
    P(62, 112, 270, 'flower box', 'flowerbox'), P(-164, -104, GROUND + 118, 'deck of the climbing tower', 'climbtower'), P(-110, -6, GROUND + 160, 'beam of the swing set', 'swing'), P(-72, -42, GROUND + 26, 'swing seat'), P(130, 148, TWO + 70, "kids' room window sill"),
    // kids' room
    P(148, 246, TWO + 72, 'dresser', 'dresser'), P(328, 384, TWO + 34, 'play tunnel'), P(436, 472, TWO + 42, 'toy chest', 'chest'), P(478, 512, TWO + 84, 'cube shelf', 'cubes', 'toys and picture books'), P(524, 698, TWO + 42, 'bottom bunk', 'none'), P(524, 698, TWO + 125, 'top bunk', 'bunk'), P(700, 800, TWO + 125, 'air duct'),
    // sewing room
    P(906, 934, TWO + 38, 'sewing stool', 'stool'), P(950, 1026, TWO + 75, 'sewing table', 'desk'), P(985, 1018, TWO + 94, 'sewing box', 'sewbox'), P(1046, 1118, TWO + 130, 'top of the fabric cupboard', 'cupboard', 'folded fabric')
  ],
  /* Every wall and obstacle says what it is (use) and why a real house would have it there (why). "It stops the cat" is not a reason.
     Plain walls, floors and roofs explain themselves. */
  walls: [
    W(130, 642, 1184, 618, 'house roof'), W(130, 0, 1184, -24, 'basement floor'), W(184, ONE, 1020, 190, 'ground floor'), W(184, TWO, 1130, 404, 'upstairs floor'),
    W(130, 618, 184, 564, 'outside wall'), W(130, 498, 148, TWO, 'outside wall', '', 37, 0), W(130, TWO, 184, 355, 'outside wall'), W(130, 289, 148, ONE, 'outside wall', '', 37, 0), W(130, ONE, 184, 0, 'outside wall'), W(1130, 618, 1184, 0, 'outside wall'),
    W(-230, 640, -178, 158, 'broad old spruce', 'keeps the two gardens apart'),
    W(560, 190, 610, 14, 'wall between the storage room and the furnace room'),
    W(1020, 115, 1130, 0, 'furnace room wall'), W(1020, ONE, 1056, 129, 'furnace room wall', '', 9), W(1020, 404, 1056, 228, 'bathroom wall', '', 9), W(1056, 404, 1130, 264, 'bathroom wall'),
    W(1098, 176, 1130, 166, 'timber block between the studs', 'keeps the studs straight and holds up the pipe'), W(1056, ONE, 1080, 208, 'end of the duct', 'the duct sticks out of the wall a little'),
    // furniture that is solid down to the floor: the cat goes over it, never through it
    ...[[478, 522, 0, 42, 'moving carton', 'somebody never finished unpacking'], [800, 842, 0, 34, 'wooden crate', 'garden things are kept in it'], [960, 1012, 0, 115, 'water heater', 'heats the water for the whole house'],
      [684, 740, ONE, 75, 'bathroom vanity', 'holds the washbasin'], [506, 564, ONE, 110, 'bookcase', 'somebody studies here'], [206, 240, ONE, 40, 'footstool', 'a place to sit by the window'],
      [148, 246, TWO, 72, 'dresser', "the children's clothes are in it"], [436, 472, TWO, 42, 'toy chest', 'the toys are in it'], [478, 512, TWO, 84, 'cube shelf', 'holds toys and picture books'],
      [1046, 1118, TWO, 130, 'fabric cupboard', 'the fabric is in it'], [985, 1018, TWO + 75, 19, 'sewing box', 'holds needles and thread', 5]].map(([x0, x1, h, tall, use, why, edge = 15]) => W(x0, h + tall, x1, h, use, why, edge, edge)),
    W(888, 262, 984, 228, 'bathtub', 'this is the bathroom', 15, 15), W(888, 404, 894, 262, 'glass shower screen', 'keeps the water off the bathroom floor', 15, 4),
    W(575, 329, 675, ONE, 'wall between the study and the bathroom'), W(575, 404, 675, 343, 'wall between the study and the bathroom'),
    W(328, TWO + 34, 384, TWO + 14, 'play tunnel', 'children crawl through it', 12, 12),
    W(700, 553, 800, TWO, "wall between the kids' room and the sewing room"), W(700, 618, 800, 567, "wall between the kids' room and the sewing room")
  ],
  /* low openings the cat flattens itself through: 1 cat door, 2 into the pipe chase and out of it, 3 tub, 4 vent, 5 tunnel, 6 vent */
  gaps: [G(560, 610, 0), G(1020, 1056, 115, { hidden: true }), G(1020, 1056, ONE, { hidden: true }), G(888, 984, ONE), G(575, 675, 329, { hidden: true }), G(328, 384, TWO), G(700, 800, 553, { hidden: true })],
  /* the ways inside walls: [left, top, right, bottom] of each part. chase: the first part is the space between two studs, and the others are the ducts into it.
     through: it comes out again on the right side of the wall */
  ways: [{ parts: [[1056, 264, 1130, 115], [1020, 129, 1064, 115], [1020, 228, 1080, ONE]], chase: true }, { parts: [[575, 343, 675, 329]], through: true }, { parts: [[700, 567, 800, 553]], through: true }].map(w => ({ ...w, parts: w.parts.map(([a, h1, b, h0]) => [a, up(h1), b, up(h0)]) })),
  /* the pipe behind the wall, the drainpipe, and the holds on the climbing wall: three lines up it, so the cat can start anywhere along its foot */
  /* where the cat walks in front of the furniture: see lane in near.js */
  lanes: [[318, 486, up(0), 8], [850, 958, up(0), 8], [336, 502, up(ONE), 8], [768, 834, up(ONE), 7], [890, 1040, up(TWO), 8], [130, 148, up(ONE + 75), 4], [130, 148, up(TWO + 70), 4]],
  climbs: [{ x: 1074, y0: up(156), y1: up(116), wall: 1 }, { x: 96, y0: up(560), y1: up(GROUND + 2), wall: 1 },
    ...[-154, -134, -114].map(x => ({ x, y0: up(GROUND + 118), y1: up(GROUND + 2), top: up(GROUND + 118) }))],
  /* it rains on the garden and the roof. bolt: the lightning, first the thick line and then its branches, in the gap between the spruce and the house */
  weather: { kind: 'rain', out: [[-340, 0, 158, 604], [158, 0, 1240, 138], [1186, 138, 1240, 604]], wet: [[-60, 156, 588, 600], [-90, 1160, 62, 132]],
    bolt: [[[-122, 128], [-134, 186], [-118, 196], [-142, 268], [-128, 274], [-150, 372]], [[-118, 196], [-104, 232], [-110, 262]], [[-142, 268], [-164, 306]]] },
  knocks: [
    { kind: 'jar', x: 432, h: 72, in: 0 }, { kind: 'can', x: 820, h: 34, in: 1 }, { kind: 'soap', x: 962, h: ONE + 48, in: 2 }, { kind: 'mug', x: 726, h: ONE + 75, in: 2 },
    { kind: 'globe', x: 474, h: ONE + 75, in: 3 }, { kind: 'vase', x: 390, h: ONE + 122, in: 3 }, { kind: 'pot', x: 76, h: 270, in: 4 }, { kind: 'plane', x: -26, h: GROUND + 160, in: 4 }, { kind: 'ball', x: 495, h: TWO + 84, in: 5 }, { kind: 'teapot', x: 965, h: TWO + 75, in: 6 }
  ].map(({ h, ...k }) => ({ ...k, y: up(h) })),
  places: ['Storage room', 'Furnace room', 'Bathroom', 'Study', 'Outside', "Kids' room", 'Sewing room'],
  placeAt: (x, y) => { const h = 770 - y; return x < 130 ? 4 : h > 404 ? x < 750 ? 5 : 6 : h > 200 ? x < 625 ? 3 : 2 : x < 585 ? 0 : 1; },
  /* where R takes you. door: a place indoors, not an open window */
  spots: [{ x: 215, y: up(0), face: 1 }, { x: 632, y: up(0), face: 1, door: true }, { x: 1002, y: up(ONE), face: -1, door: true }, { x: 535, y: up(ONE + 110), face: -1 }, { x: 139, y: up(ONE + 75), face: -1 }, { x: 139, y: up(TWO + 70), face: 1 }, { x: 826, y: up(TWO), face: 1, door: true }],
  starts: [{ name: 'Storage room', spot: 0 }, { name: 'Bathroom', spot: 2 }, { name: "Kids' room window", spot: 5 }],
  laptop: [416, 456, up(ONE + 75)], reacts: ['letters appear on the laptop when the cat walks over its keys'],
  goal: [1055, up(TWO + 156), 1105, up(TWO + 130)], keep: { spot: 6, x: 1000, y: up(TWO + 94) }
};
if (typeof module !== 'undefined') module.exports = LEVEL;
