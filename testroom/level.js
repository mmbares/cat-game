/* A test room for three new moves, in plain shapes: knock it into place, squeeze, and kick off walls. Not a level of the game.
   Heights are pixels above the floor. W: a solid block from h0 up to h1. P: somewhere to stand. */
const FLOOR = 480, up = h => FLOOR - h;
const P = (x0, x1, h, use, more = {}) => ({ x0, x1, y: up(h), kind: '', use, look: 'box', holds: '', ...more }), W = (x0, h1, x1, h0, use, more = {}) => ({ x0, y0: up(h1), x1, y1: up(h0), use, ...more }), G = (x0, x1, h, more = {}) => ({ x0, x1, y0: up(h + 14), y1: up(h), ...more });
const LEVEL = {
  name: 'Test room',
  edge: 15, left: 0, w: 2900, h: 560, x0: 36, x1: 2852,
  plats: [
    P(0, 2900, 0, 'floor', { look: 'floor' }),
    // 1. knock it into place
    P(300, 420, 80, 'cupboard'), P(264, 298, 38, 'cardboard box, knocked down', { after: 0, wait: 12, look: 'none' }),
    P(432, 462, 40, 'stool', { look: 'stool' }), P(412, 594, 80, 'board, tipped over', { after: 1, wait: 14, look: 'none' }), P(592, 780, 80, 'second cupboard'),
    P(702, 738, 110, 'fallen parcel', { after: 2, wait: 20, look: 'none' }), P(742, 778, 140, 'two fallen parcels', { after: 2, wait: 20, look: 'none' }), P(780, 900, 172, 'wardrobe'),
    // 2. squeeze
    P(1090, 1230, 74, 'low cabinet'), P(1284, 1316, 32, 'crate'), P(1350, 1480, 66, 'air duct', { look: 'none' }), P(1512, 1544, 32, 'crate'),
    // 3. wall kick
    P(1720, 1840, 112, 'tall shelf'), P(1990, 2120, 240, 'very tall shelf'), P(2056, 2112, 330, 'high ledge', { look: 'ledge' }),
    // 4. all three
    P(2414, 2560, 250, 'bookcase'), P(2554, 2734, 250, 'board, tipped over', { after: 5, wait: 14, look: 'none' }), P(2732, 2900, 250, 'far bookcase')
  ],
  walls: [
    W(-40, 480, 28, 0, 'end wall', { edge: 0 }), W(2872, 480, 2940, 0, 'end wall', { edge: 0 }),
    W(300, 80, 420, 0, 'cupboard'), W(592, 80, 780, 0, 'second cupboard'), W(684, 170, 720, 80, 'stack of parcels', { until: 2, wait: 20, look: 'none' }),
    W(702, 110, 738, 80, 'fallen parcel', { after: 2, wait: 20, look: 'none' }), W(742, 140, 778, 80, 'two fallen parcels', { after: 2, wait: 20, look: 'none' }),
    W(280, 118, 314, 80, 'cardboard box', { before: 0, look: 'none' }), W(410, 260, 416, 80, 'board on its end', { until: 1, wait: 14, look: 'none' }), W(2552, 428, 2558, 250, 'board on its end', { until: 5, wait: 14, look: 'none' }),
    W(412, 80, 594, 73, 'board, tipped over', { after: 1, wait: 14, look: 'none' }), W(2554, 250, 2734, 243, 'board, tipped over', { after: 5, wait: 14, look: 'none' }), W(780, 172, 900, 0, 'wardrobe'),
    W(1010, 480, 1026, 14, 'door with a cat flap'), W(1090, 74, 1230, 14, 'low cabinet'), W(1350, 480, 1480, 80, 'wall over the duct'), W(1350, 66, 1480, 0, 'wall under the duct'),
    W(1640, 480, 1660, 46, 'rope post', { kick: true }), W(1720, 112, 1840, 0, 'tall shelf', { kick: -1 }),
    W(1910, 480, 1930, 46, 'rope post', { kick: true }), W(1990, 240, 2120, 0, 'very tall shelf', { kick: -1 }), W(2176, 480, 2196, 232, 'rope post', { kick: true }),
    W(2322, 44, 2330, 0, 'loose vent cover', { before: 4, look: 'none' }), W(2330, 480, 2350, 14, 'wall with a vent', { kick: 1 }), W(2414, 250, 2560, 14, 'bookcase', { kick: -1 }), W(2732, 250, 2900, 0, 'far bookcase')
  ],
  /* low openings that a cat can flatten itself through. hidden: the way runs inside a wall, so only the opening shows until the cat is in it.
     A gap under furniture is never hidden, because anybody can see under a couch */
  gaps: [G(1010, 1026, 0), G(1090, 1230, 0), G(1350, 1480, 66, { hidden: true }), G(2330, 2350, 0, { after: 4, wait: 12, hidden: true }), G(2414, 2560, 0)],
  /* things to knock into place. body: left, right and height of the part the cat can touch. rate: how much faster than drawn it falls */
  pushes: [
    { x: 297, y: up(80), look: 'box', to: 281, body: [280, 314, 38], under: 12, rate: 2 }, { x: 408, y: up(80), look: 'board', dir: 1, base: 414, len: 180, body: [410, 416, 180], rate: 26 / 14 }, { x: 702, y: up(80), look: 'parcels', dir: 1, body: [684, 720, 90] },
    { x: 888, y: up(172), look: 'rug', dir: 1, body: [879, 897, 17], soft: true, rate: 1.4 }, { x: 2324, y: up(0), look: 'cover', dir: 1, base: 2324, body: [2322, 2330, 44], soft: true, rate: 16 / 12 }, { x: 2550, y: up(250), look: 'board', dir: 1, base: 2556, len: 178, body: [2552, 2558, 178], rate: 26 / 14 }
  ],
  climbs: [{ x: 909, y0: up(172), y1: up(2), top: up(172), wall: -1, after: 3, wait: 25 }],
  knocks: [{ kind: 'pot', x: 660, y: up(80), in: 0 }, { kind: 'can', x: 1150, y: up(74), in: 1 }, { kind: 'ball', x: 2084, y: up(330), in: 2 }, { kind: 'gnome', x: 2480, y: up(250), in: 3 }],
  places: ['Knock it into place', 'Squeeze', 'Wall kick', 'All three'],
  placeAt: x => x < 940 ? 0 : x < 1590 ? 1 : x < 2210 ? 2 : 3,
  spots: [{ x: 90, y: up(0), face: 1 }, { x: 960, y: up(0), face: 1 }, { x: 1600, y: up(0), face: 1 }, { x: 2240, y: up(0), face: 1 }],
  starts: [{ name: 'Knock it into place', spot: 0 }, { name: 'Squeeze', spot: 1 }, { name: 'Wall kick', spot: 2 }, { name: 'All three', spot: 3 }],
  /* words painted on the wall behind: text, middle, height */
  tags: [
    ['1  Knock it into place', 214, 206, 1], ['If it leans, it falls. Bump it and it makes you a way.', 214, 184], ['2  Squeeze', 1160, 206, 1], ['Just keep walking. The cat flattens itself.', 1160, 184],
    ['3  Wall kick', 1786, 206, 1], ['Rope-wrapped? Jump off it, side to side.', 1786, 184], ['One more kick, back to the left', 2064, 286], ['4  All three', 2256, 150, 1]
  ],
  goal: [2776, up(276), 2826, up(250)], keep: { spot: 3, x: 2750 }
};
if (typeof module !== 'undefined') module.exports = LEVEL;
