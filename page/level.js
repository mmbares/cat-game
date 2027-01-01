/* One street, no loading between places. Everything is drawn at one size: a front door is 154 tall inside and out.
   plats are tops the cat can stand on and jump up through, walls are solid from every side. */
const P = (x0, x1, y, use, kind = '', holds = '') => ({ x0, x1, y, kind, use, holds }), W = (x0, y0, x1, y1, use, why = '') => ({ x0, y0, x1, y1, use, why });
const at = (ox, oy, list) => list.map(([x0, x1, y, ...rest]) => P(ox + x0, ox + x1, oy + y, ...rest));
/* the wall under a window the cat goes through is 18 thick, about as wide as the cat with its paws together. Its front is drawn 30 further right (edge, for near.js) */
const thin = w => ({ ...w, edge: 31 });
const LIVING = [42, 616], BEDROOM = [42, 256], KITCHEN = [1198, 378];       // top left corner of each room
/* One viewing direction for everything: depth runs up and to the LEFT, 3 across for every 1 up, so both sides of a building
   are parallel. A left wall shows its outside, a right wall shows its inside. The cat lives halfway back: the inside of a
   right wall drawn from 652 to 712 stops it at 682, and the cut edge of that wall (712 to 730) stops it on the street side. */
const LEVEL = {
  name: 'Over the rooftops',
  left: -96, w: 2112, h: 1024, x0: -4, x1: 2096,
  /* A floor inside a house stops at the inside face of its walls. If it ran on through, the cat could catch the hidden edge
     from outside. A roof reaches the outer face, so the cat cannot drop into the top of a wall. check/check.js tests both. */
  /* Every one says what it is in real life (use). A shelf also says what is kept on it (holds): nobody puts up a bare shelf.
     Things that are only there for looks are drawn softer; things to knock off are listed under knocks. */
  plats: [
    // the big floors come first: broken things land on these
    P(700, 1150, 956, 'alley pavement'), P(1886, 2112, 956, 'pavement'), P(42, 682, 936, 'living room floor'), P(42, 682, 576, 'bedroom floor'), P(-10, 132, 232, 'roof'), P(186, 730, 232, 'roof'),
    P(1168, 1838, 698, 'kitchen floor'), P(1144, 1694, 356, 'roof'), P(1748, 1886, 356, 'roof'),
    ...at(...LIVING, [
      [103, 173, 252, 'bench by the front door'], [236, 277, 294, 'footstool'], [291, 335, 261, 'armchair seat'], [291, 333, 212, 'armchair back'], [296, 338, 168, 'wall shelf', '', 'books'],
      [176, 280, 126, 'mantel shelf', '', 'candles, a photo and a plant'], [376, 509, 225, 'cabinet under the window', '', 'a radio and a few books']]),
    P(682, 700, 886, 'window sill'), P(782, 836, 849, 'roof of the little free library'), P(921, 997, 922, 'bench seat'), P(913, 981, 888, 'back of the bench'), P(1025, 1057, 904, 'trash can with its lid on'), P(878, 892, 700, 'street lamp'), P(971, 995, 738, 'birdhouse on the fence'),
    P(1049, 1154, 736, 'awning over the delivery door', 'bounce'), P(728, 768, 592, 'air conditioner'), P(1150, 1168, 610, 'window sill'),
    ...at(...KITCHEN, [
      [10, 200, 232, 'kitchen counter', '', 'wooden spoons and a loaf'], [212, 248, 270, 'stool'], [210, 251, 184, 'wall shelf', '', 'spice jars'], [286, 346, 144, 'fridge'], [410, 459, 114, 'hanging pan rack', '', 'pans'], [478, 566, 102, 'dresser', '', 'plates']]),
    P(1838, 1972, 642, 'balcony', '', 'a railing with a herb trough'),
    P(2017, 2085, 906, 'fish stall counter', '', 'fish on ice'), P(1948, 1996, 904, 'fish box'), P(1952, 1990, 852, 'fish box'), P(1888, 1941, 800, 'arm of the hanging shop sign'), P(2011, 2091, 758, 'roof of the fish stall', 'bounce'),
    P(1540, 1602, 296, 'cloth sunbed', 'bounce'), P(1350, 1420, 206, 'pigeon loft'), { x0: 768, x1: 1146, y: 410, yEnd: 350, sag: 28, rope: true, kind: '', use: 'washing line' }, P(682, 776, 426, 'ledge for the washing line', '', 'a basket of pegs'),
    ...at(...BEDROOM, [
      [579, 626, 262, 'blanket chest'], [318, 480, 266, 'bed', 'bounce'], [424, 476, 172, 'wall shelf', '', 'books and a photo'], [352, 384, 146, 'wall shelf with a missing screw', 'loose', 'books and a photo'], [214, 290, 118, 'bookcase', '', 'books'], [60, 150, 104, 'wardrobe']]),
    P(262, 352, 186, 'chimney'), P(400, 500, 134, 'chimney')
  ],
  /* Every wall and obstacle says what it is (use) and why a real house or street would have it there (why). "It stops the cat" is not a
     reason. Plain walls, floors and roofs explain themselves, and that is all there is in this level. */
  walls: [
    ...[[-20, 232, 42, 966], [682, 232, 730, 356], [682, 426, 730, 816]].map(w => W(...w, 'outside wall of the cat\'s house')), thin(W(682, 886, 700, 966, 'outside wall of the cat\'s house')), W(24, 936, 700, 966, 'living room floor'),
    W(24, 232, 132, 278, 'roof'), W(186, 232, 700, 278, 'roof'), W(24, 576, 700, 638, 'bedroom floor'),
    thin(W(1150, 610, 1168, 698, 'outside wall of the kitchen')), ...[[1150, 356, 1198, 540], [1150, 698, 1198, 722], [1838, 356, 1886, 572], [1838, 642, 1886, 722]].map(w => W(...w, 'outside wall of the kitchen')), W(1150, 698, 1886, 722, 'kitchen floor'),
    W(1150, 722, 1198, 966, 'outside wall of the fish shop'), W(1838, 722, 1886, 966, 'outside wall of the fish shop'),       // a building is solid from the roof to the street
    W(1150, 356, 1694, 400, 'roof'), W(1748, 356, 1886, 400, 'roof')
  ],
  /* where the cat walks in front of the furniture: see lane in near.js */
  lanes: [[42, 682, 936, 4], [730, 1150, 956, 10], [1886, 2112, 956, 8], [1198, 1838, 698, 4], [42, 682, 576, 4]],
  climbs: [{ x: 738, y0: 644, y1: 800, wall: -1 }, { x: 1741, y0: 356, y1: 455, top: 356 }, { x: 654, y0: 404, y1: 516 }, { x: 179, y0: 232, y1: 332, top: 232 }],
  knocks: [
    { kind: 'mug', x: 180, y: 868, in: 0 }, { kind: 'vase', x: 350, y: 784, in: 0 }, { kind: 'clock', x: 246, y: 742, in: 0 }, { kind: 'globe', x: 486, y: 841, in: 0 },
    { kind: 'teapot', x: 1350, y: 610, in: 1 }, { kind: 'mug', x: 1432, y: 562, in: 1 }, { kind: 'vase', x: 1514, y: 522, in: 1 },
    { kind: 'globe', x: 494, y: 428, in: 2 }, { kind: 'clock', x: 296, y: 374, in: 2 }, { kind: 'vase', x: 120, y: 360, in: 2 },
    { kind: 'pot', x: 754, y: 592, in: 3 }, { kind: 'pot', x: 1950, y: 642, in: 3 }, { kind: 'pot', x: 1385, y: 206, in: 3 }, { kind: 'pot', x: 60, y: 232, in: 3 }, { kind: 'scales', x: 2058, y: 906, in: 3 }
  ],
  places: ['Living room', 'Kitchen', 'Bedroom', 'Outside'],
  placeAt: (x, y) => x < 706 && y > 600 ? 0 : x < 706 && y > 240 ? 2 : x > 1174 && x < 1862 && y > 366 && y <= 700 ? 1 : 3,
  /* where R takes you: the last window or skylight the cat went through */
  spots: [{ x: 100, y: 936, face: 1 }, { x: 691, y: 886, face: 1 }, { x: 1159, y: 610, face: 1 }, { x: 1768, y: 356, face: -1 }, { x: 742, y: 426, face: -1 }, { x: 204, y: 232, face: 1 }, { x: 1896, y: 642, face: 1 }],
  starts: [{ name: 'Living room', spot: 0 }, { name: 'Kitchen', spot: 2 }, { name: 'Washing line', spot: 3 }, { name: 'Bedroom', spot: 4 }],
  /* small ways this world notices the cat, just for fun: every level has one or two */
  reacts: ['the bluebird on the birdhouse porch bolts when the cat lands on its roof'],
  goal: [426, 108, 476, 134]
};
if (typeof module !== 'undefined') module.exports = LEVEL;
