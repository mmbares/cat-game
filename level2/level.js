/* Level 2. It's laundry day and the windows are open. The cat gets out of the laundry room, crosses the back yard and climbs
   into the greenhouse, where a box sits on the top shelf. Nothing in there goes up that far, so the way to it is out of the low window at the
   far end, up through the leaves of the shade tree, and back in through the high one, along small perches the whole way. It should feel like getting away with something.
   New here: open windows, in both directions. Heights are written as pixels above the indoor floor; the yard lies 20 lower, at up(-20).
   The rooms were furnished first and the route found afterwards. Every window has something under it on both sides, so none is one-way.
   Outdoors, things stand as far apart as people would put them. A front door is 154 tall, so 23 is about a foot: 2 feet of air around the air
   conditioner, 10 feet between the grill and any building, 3 feet of room to cook. The clothesline is by the laundry room, away from the smoke. */
const FLOOR = 480, up = h => FLOOR - h;
/* look names the kind of thing it is; the plain-shapes version in blockout2 draws each kind from it */
const P = (x0, x1, h, use, look = 'box', holds = '', kind = '') => ({ x0, x1, y: up(h), kind, use, look, holds }), W = (x0, h1, x1, h0, use, why = '', edge = 1) => ({ x0, y0: up(h1), x1, y1: up(h0), use, why, edge });
const LEVEL = {
  name: 'Out the window',
  left: -36, w: 2552, h: 560, x0: -4, x1: 2508, top: up(264),          // nothing lets the cat get higher than top, so the roofs need no floor
  plats: [
    P(28, 500, 0, 'laundry room floor', 'floor'), P(518, 1526, -20, 'back yard grass', 'floor'), P(1544, 1986, 0, 'greenhouse floor', 'floor'), P(2004, 2483, -20, 'grass under the shade tree', 'floor'),
    // laundry room
    P(140, 190, 26, 'laundry basket', 'basket'), P(222, 326, 70, 'ironing board', 'board'), P(356, 410, 66, 'washer', 'washer'), P(412, 466, 66, 'dryer', 'washer'), P(362, 446, 140, 'shelf over the washer', 'shelf', 'folded towels'),
    P(500, 518, 98, 'laundry room window sill', 'sill'),
    // back yard: the laundry corner
    P(594, 650, 60, 'air conditioner', 'ac'), P(732, 776, 18, 'flower planter', 'planter'), { x0: 706, x1: 912, y: up(110), yEnd: up(110), sag: 12, rope: true, kind: '', use: 'clothesline', look: 'line', holds: '' }, P(822, 864, 6, 'basket of wet laundry', 'basket'),
    // the patio, then open grass, then the corner by the greenhouse
    P(962, 994, 15, 'patio chair', 'chair'), P(1008, 1092, 36, 'patio table', 'legs'), P(1106, 1138, 15, 'second patio chair', 'chair'), P(1204, 1236, 38, 'side shelf of the grill', 'none', 'a ketchup bottle and a salt shaker'), P(1236, 1278, 68, 'grill with its lid closed', 'grill'),
    P(1402, 1434, 12, 'wooden crate', 'crate'), P(1456, 1498, 50, 'rain barrel', 'barrel'), P(1526, 1544, 84, 'near window ledge of the greenhouse', 'sill'),
    // greenhouse, low down
    P(1610, 1700, 72, 'potting bench', 'bench', 'clay pots and a trowel'), P(1752, 1826, 48, 'plant stand', 'stand', 'trays of seedlings'), P(1870, 1932, 34, 'raised bed', 'bed', 'tomato plants'),
    P(1986, 2004, 38, 'low window ledge of the greenhouse', 'sill'),
    // by the shade tree
    P(2056, 2106, 34, 'compost bin', 'compost'), P(2142, 2172, 6, 'stack of firewood', 'logs'), P(2306, 2342, 4, 'tree stump', 'stump'),
    // the tree: a thick crown with small openings. Each opening has a short branch across it, and none is much wider than the cat
    P(2116, 2166, 78, 'branch in the lowest gap', 'limb'), P(2154, 2202, 114, 'branch in the middle gap', 'limb'), P(2102, 2144, 149, 'branch in the top gap', 'limb'), P(2046, 2076, 158, 'end of the branch by the greenhouse', 'limb'), P(2276, 2318, 114, 'branch on the far side', 'limb'),
    P(1986, 2004, 184, 'high window ledge of the greenhouse', 'sill'),
    // greenhouse, up high
    P(1900, 1932, 184, 'hanging flower basket', 'hangbasket'), P(1776, 1850, 156, 'hanging shelf', 'hang', 'more trays of seedlings'), P(1636, 1732, 192, 'top shelf', 'shelf', 'a stack of empty pots')
  ],
  /* Every wall and obstacle says what it is (use) and why a real place would have it there (why). "It stops the cat" is not a reason.
     Plain walls, floors and roofs explain themselves. */
  walls: [
    W(-20, 330, 548, 310, 'house roof'), W(-20, 310, 28, -20, 'outside wall of the house'), W(500, 310, 548, 168, 'outside wall of the house'), W(500, 98, 518, -20, 'outside wall of the house', '', 31), W(-20, 0, 518, -20, 'laundry room floor'),
    // the greenhouse walls are thin: the cat goes through between the near and the far edge of what is drawn
    // so their near edge is drawn 30 past them (the last number, for near.js)
    W(1526, 310, 2004, 290, 'greenhouse roof'), W(1526, 290, 1544, 154, 'glass wall of the greenhouse', '', 30), W(1526, 84, 1544, -20, 'glass wall of the greenhouse', '', 30), W(1526, 0, 2004, -20, 'greenhouse floor'),
    W(1986, 290, 2004, 240, 'glass wall of the greenhouse', '', 30), W(1986, 184, 2004, 108, 'glass wall of the greenhouse', '', 30), W(1986, 38, 2004, -20, 'glass wall of the greenhouse', '', 30),
    W(2483, 290, 2534, -20, 'back yard fence', 'goes all the way round the yard and keeps it private')
  ],
  /* where the cat walks in front of the furniture: see lane in near.js */
  lanes: [[28, 500, up(0), 4], [548, 1526, up(-20), 8], [1544, 1986, up(0), 4], [2004, 2483, up(-20), 7]],
  climbs: [],
  /* Things to knock off belong where they are. hung: it hangs from the clothesline and does not stand on anything. */
  knocks: [
    { kind: 'iron', x: 284, h: 70, in: 0 }, { kind: 'soap', x: 390, h: 140, in: 0 },
    { kind: 'sock', x: 840, h: 99, in: 1, hung: true }, { kind: 'pitcher', x: 1056, h: 36, in: 1 }, { kind: 'ketchup', x: 1220, h: 38, in: 1 }, { kind: 'can', x: 1418, h: 12, in: 1 },
    { kind: 'pot', x: 1670, h: 72, in: 2 }, { kind: 'pot', x: 1808, h: 156, in: 2 },
    { kind: 'ball', x: 2297, h: 114, in: 3 }, { kind: 'gnome', x: 2324, h: 4, in: 3 }
  ].map(({ h, ...k }) => ({ ...k, y: up(h) })),
  places: ['Laundry room', 'Back yard', 'Greenhouse', 'Shade tree'],
  placeAt: (x, y) => x < 524 ? 0 : x < 1535 ? 1 : x < 1995 ? 2 : 3,
  /* where R takes you: the last window the cat went through */
  spots: [{ x: 84, y: up(0), face: 1 }, { x: 509, y: up(98), face: 1 }, { x: 1535, y: up(84), face: 1 }, { x: 1995, y: up(38), face: 1 }, { x: 1995, y: up(184), face: -1 }],
  starts: [{ name: 'Laundry room', spot: 0 }, { name: 'Greenhouse', spot: 2 }, { name: 'Shade tree', spot: 3 }],
  reacts: ['the butterflies on the flower planter take off when the cat lands on it'],
  goal: [1644, up(218), 1694, up(192)], keep: { spot: 4, x: 1716 },
  butterflies: [[738, 46], [755, 52], [768, 45]]
};
if (typeof module !== 'undefined') module.exports = LEVEL;
