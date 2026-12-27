/* Level 2, in plain shapes. It's laundry day and the windows are open. The cat gets out of the laundry room, crosses the back yard and climbs
   into the greenhouse, where a box sits on the top shelf. Nothing in there goes up that far, so the way to it is out of the low window at the
   far end, up the apple tree, and back in through the high one. It should feel like getting away with something.
   New here: open windows, in both directions. Heights are written as pixels above the indoor floor; the yard lies 20 lower, at up(-20).
   The rooms were furnished first and the route found afterwards. Every window has something under it on both sides, so none is one-way.
   Outdoors, things stand as far apart as people would put them. A front door is 154 tall, so 23 is about a foot: 2 feet of air around the air
   conditioner, 10 feet between the grill and any building, 3 feet of room to cook. The clothesline is by the laundry room, away from the smoke. */
const FLOOR = 480, up = h => FLOOR - h;
/* look says which plain shape is drawn: see blocks.js */
const P = (x0, x1, h, use, look = 'box', holds = '', kind = '') => ({ x0, x1, y: up(h), kind, use, look, holds }), W = (x0, h1, x1, h0, use, why = '') => ({ x0, y0: up(h1), x1, y1: up(h0), use, why });
const LEVEL = {
  name: 'Out the window',
  edge: 15, left: -36, w: 2488, h: 560, x0: -4, x1: 2444, top: up(264),          // nothing lets the cat get higher than top, so the roofs need no floor
  plats: [
    P(28, 500, 0, 'laundry room floor', 'floor'), P(548, 1526, -20, 'back yard grass', 'floor'), P(1574, 1986, 0, 'greenhouse floor', 'floor'), P(2034, 2416, -20, 'grass under the apple tree', 'floor'),
    // laundry room
    P(140, 190, 26, 'laundry basket', 'basket'), P(222, 326, 70, 'ironing board', 'board'), P(356, 410, 66, 'washer', 'washer'), P(412, 466, 66, 'dryer', 'washer'), P(362, 446, 140, 'shelf over the washer', 'shelf', 'folded towels'),
    P(488, 568, 98, 'laundry room window sill', 'sill'),
    // back yard: the laundry corner
    P(594, 650, 60, 'air conditioner', 'ac'), P(712, 756, 18, 'flower planter', 'planter'), { x0: 706, x1: 912, y: up(110), yEnd: up(110), sag: 12, rope: true, kind: '', use: 'clothesline', look: 'line', holds: '' }, P(822, 864, 6, 'basket of wet laundry', 'basket'),
    // the patio, then open grass, then the corner by the greenhouse
    P(962, 994, 15, 'patio chair', 'chair'), P(1008, 1092, 36, 'patio table', 'legs'), P(1106, 1138, 15, 'second patio chair', 'chair'), P(1204, 1236, 38, 'side shelf of the grill', 'none', 'a ketchup bottle'), P(1236, 1278, 68, 'grill with its lid closed', 'grill'),
    P(1408, 1440, 12, 'wooden crate', 'crate'), P(1456, 1498, 50, 'rain barrel', 'barrel'), P(1514, 1594, 84, 'near window sill of the greenhouse', 'sill'),
    // greenhouse, low down
    P(1610, 1700, 72, 'potting bench', 'bench', 'clay pots and a trowel'), P(1752, 1826, 48, 'plant stand', 'stand', 'trays of seedlings'), P(1870, 1932, 34, 'raised bed', 'bed', 'tomato plants'),
    P(1974, 2054, 70, 'low window sill of the greenhouse', 'sill'),
    // by the apple tree
    P(2078, 2128, 30, 'compost bin', 'compost'), P(2154, 2198, 8, 'bags of soil', 'bags'), P(2074, 2134, 110, 'low branch', 'branch'), P(2090, 2222, 150, 'long branch', 'branch'), P(2192, 2256, 192, 'top branch', 'branch'), P(2306, 2342, 4, 'tree stump', 'stump'),
    P(1974, 2054, 184, 'high window sill of the greenhouse', 'sill'),
    // greenhouse, up high
    P(1896, 1932, 184, 'hanging flower basket', 'hangbasket'), P(1758, 1846, 156, 'hanging shelf', 'hang', 'more trays of seedlings'), P(1622, 1710, 192, 'top shelf', 'shelf', 'a stack of empty pots')
  ],
  /* Every wall and obstacle says what it is (use) and why a real place would have it there (why). "It stops the cat" is not a reason.
     Plain walls, floors and roofs explain themselves. */
  walls: [
    W(-20, 330, 548, 310, 'house roof'), W(-20, 310, 28, -20, 'outside wall of the house'), W(500, 310, 548, 168, 'outside wall of the house'), W(500, 98, 548, -20, 'outside wall of the house'), W(-20, 0, 548, -20, 'laundry room floor'),
    W(1526, 310, 2034, 290, 'greenhouse roof'), W(1526, 290, 1574, 154, 'glass wall of the greenhouse'), W(1526, 84, 1574, -20, 'glass wall of the greenhouse'), W(1526, 0, 2034, -20, 'greenhouse floor'),
    W(1986, 290, 2034, 240, 'glass wall of the greenhouse'), W(1986, 184, 2034, 140, 'glass wall of the greenhouse'), W(1986, 70, 2034, -20, 'glass wall of the greenhouse'),
    W(2416, 290, 2470, -20, 'row of tall evergreens', 'keeps the yard private from the house behind')
  ],
  climbs: [],
  /* Things to knock off belong where they are. hung: it hangs from the clothesline and does not stand on anything. */
  knocks: [
    { kind: 'iron', x: 284, h: 70, in: 0 }, { kind: 'soap', x: 390, h: 140, in: 0 },
    { kind: 'sock', x: 830, h: 98, in: 1, hung: true }, { kind: 'pitcher', x: 1056, h: 36, in: 1 }, { kind: 'ketchup', x: 1220, h: 38, in: 1 }, { kind: 'can', x: 1424, h: 12, in: 1 },
    { kind: 'pot', x: 1670, h: 72, in: 2 }, { kind: 'pot', x: 1786, h: 156, in: 2 },
    { kind: 'ball', x: 2236, h: 192, in: 3 }, { kind: 'gnome', x: 2324, h: 4, in: 3 }
  ].map(({ h, ...k }) => ({ ...k, y: up(h) })),
  places: ['Laundry room', 'Back yard', 'Greenhouse', 'Apple tree'],
  placeAt: (x, y) => x < 524 ? 0 : x < 1550 ? 1 : x < 2010 ? 2 : 3,
  /* where R takes you: the last window the cat went through */
  spots: [{ x: 84, y: up(0), face: 1 }, { x: 510, y: up(98), face: 1 }, { x: 1550, y: up(84), face: 1 }, { x: 2010, y: up(70), face: 1 }, { x: 2010, y: up(184), face: -1 }],
  starts: [{ name: 'Laundry room', spot: 0 }, { name: 'Greenhouse', spot: 2 }, { name: 'Apple tree', spot: 3 }],
  reacts: ['the butterflies on the flower planter take off when the cat lands on it'],
  goal: [1628, up(218), 1678, up(192)], keep: { spot: 4, x: 1698 },
  /* ---- only for the plain-shapes picture ---- */
  ground: up(-20),
  houses: [{ x0: -20, x1: 548, top: 310 }, { x0: 1526, x1: 2034, top: 248, ridge: 333, glass: true }],
  openings: [{ at: 500, h1: 168, h0: 98 }, { at: 1526, h1: 154, h0: 84 }, { at: 1986, h1: 140, h0: 70 }, { at: 1986, h1: 240, h0: 184 }],
  tree: { x: 2238, h: 250 }, screen: 2416, butterflies: [[720, 48], [735, 54], [749, 47]],
  decor: [['door', 48, 112, 154, 0], ['fence', 548, 1526, 95, -20], ['fence', 2034, 2416, 95, -20], ['mat', 58, 112], ['paving', 584, 660], ['paving', 948, 1312], ['stones', 1344, 1500]],
  /* short names. A fourth value of 1 means the name is drawn with an outline, for dark or busy places */
  tags: [['laundry basket', 165, 0, 1], ['ironing board', 274, 44, 1], ['washer', 383, 4], ['dryer', 439, 4], ['shelf', 392, 124, 1], ['open window', 474, 182, 1], ['air conditioner', 622, -8, 1], ['planter', 734, -10], ['clothesline', 806, 124, 1], ['wet laundry', 843, -10, 1], ['chair', 970, -4, 1], ['patio table', 1050, 14, 1], ['chair', 1114, -4, 1], ['grill', 1257, 6, 1], ['crate', 1422, -10, 1], ['rain barrel', 1467, 8, 1], ['open window', 1502, 166, 1],
    ['greenhouse', 1766, 262, 1], ['potting bench', 1651, 46, 1], ['plant stand', 1784, 30, 1], ['raised bed', 1901, 8], ['low window', 1962, 154, 1], ['high window', 1956, 250, 1], ['compost', 2098, -10, 1], ['bags of soil', 2172, -12, 1], ['stump', 2316, -14, 1], ['branch', 2092, 88, 1], ['branch', 2146, 128, 1], ['branch', 2212, 168, 1], ['basket', 1900, 142, 1], ['hanging shelf', 1796, 138, 1], ['top shelf', 1661, 172, 1]]
};
if (typeof module !== 'undefined') module.exports = LEVEL;
