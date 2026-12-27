/* Level 3, in plain shapes. The neighbors' house, seen from the side with its front wall cut away. The cat starts in the hall. A toddler lives here,
   so there is a gate at the bottom of the stairs and another at the top, both too tall to jump, and the bedroom door is shut. The way up is around the
   outside: kitchen, living room, up a curtain and out over the open top of a window, the porch, up the downspout, across the porch roof and in at the bedroom window.
   The box is on the wardrobe. It should feel like sneaking through someone else's house.
   New here: climbing. The living room curtains hang from a curtain box, which is a place to stand. The bedroom ones hang from the ceiling and end in nothing,
   so there the cat has to leap from one to the other. The house goes on behind the rooms we see: the curtains hang in wide doorways to a dining room and a
   study, and the side of the house is deep enough for them. Heights are pixels above the ground floor; the upstairs floor is at U.
   The rooms were furnished first and the route found afterwards. 23 is about a foot: a door is 154 tall, a gate 78 (the extra tall kind), a step 15. */
const FLOOR = 640, U = 240, TOP = 460, up = h => FLOOR - h;          // TOP is the ceiling upstairs
/* the walls, by their left side: the outside wall, living room and kitchen, kitchen and hall, the far outside wall. Each is 48 wide */
const EARS = 26, OUT = 290, MID = 868, HALL = 1238, END = 1640, GATE = 1384;
/* look says which plain shape is drawn: see blocks.js */
const P = (x0, x1, h, use, look = 'none', holds = '', kind = '') => ({ x0, x1, y: up(h), kind, use, look, holds }), W = (x0, h1, x1, h0, use, why = '', edge = 1, side = 0) => ({ x0, y0: up(h1), x1, y1: up(h0), use, why, edge, side });
const LEVEL = {
  name: 'Curtain call',
  left: -170, w: 1726, h: 710, x0: -130, x1: 1420, top: up(TOP),          // nothing lets the cat get higher than top, so the roof needs no floor
  plats: [
    P(-150, 290, -20, 'side yard grass', 'floor'), P(OUT + 28, GATE + 8, 0, 'ground floor', 'floor'), P(OUT + 28, MID + 20, U, 'bedroom floor', 'floor'),
    // kitchen
    P(1186, 1212, 30, 'kitchen stool', 'legs'), P(1090, 1162, 50, 'kitchen table', 'legs'), P(944, 1050, 66, 'kitchen counter', 'counter', 'a sink'), P(956, 1036, 116, 'spice shelf', 'shelf', 'jars of spices'),
    // living room
    P(804, 838, 42, 'end table', 'legs'), P(686, 762, 35, 'sofa seat'), P(672, 686, 50, 'sofa arm'), P(762, 776, 50, 'sofa arm'), P(678, 770, 75, 'sofa back', 'sofa'),
    P(498, 622, 166, 'curtain box over the dining room doorway', 'cbox'), P(454, 488, 42, 'side table', 'legs'), P(384, 440, 126, 'bookcase', 'bookcase', 'books'), P(OUT - 14, OUT + 58, 112, 'open top of the living room window'),
    // porch
    P(66, OUT, -2, 'porch deck', 'deck'), P(178, 262, 34, 'porch bench', 'gbench'), P(166, 250, 64, 'back of the porch bench'), P(100, 134, 16, 'planter', 'planter'), P(40, OUT, U, 'porch roof', 'proof'),
    // bedroom
    P(OUT - 14, OUT + 58, U + 34, 'bedroom window sill'), P(356, 406, U + 42, 'low chest of drawers', 'drawers'), P(424, 434, U + 58, 'footboard', 'footboard'), P(434, 536, U + 45, 'bed', 'bed'), P(536, 546, U + 88, 'headboard', 'headboard'),
    P(712, 800, U + 132, 'top of the wardrobe', 'wardrobe')
  ],
  /* Every wall and obstacle says what it is (use) and why a real house would have it there (why). "It stops the cat" is not a reason.
     Plain walls, floors and roofs explain themselves. */
  walls: [
    // the cat is drawn about 18 taller than it is for the movement, and the front edge of a ceiling hangs 8 lower than its middle. So ceilings and the tops of openings are EARS lower than they look: its ears touch them and don't go in
    W(OUT, TOP + 20, END + 48, TOP - EARS, 'house roof'), W(OUT, TOP, OUT + 48, U + 106 - EARS, 'outside wall'), W(OUT, U + 34, OUT + 48, 178 - EARS, 'outside wall'), W(OUT, 112, OUT + 48, -20, 'outside wall'), W(END, TOP, END + 48, -20, 'outside wall'), W(OUT, 0, END + 48, -20, 'ground floor'),
    W(-150, 540, -102, -20, 'row of tall evergreens', 'keeps the two gardens apart'), W(50, U, OUT, U - 14, 'porch roof'),
    W(MID, TOP, MID + 48, U, 'wall between the bedroom and the upstairs hall'), W(OUT + 48, U, MID + 48, U - 20 - EARS, 'upstairs floor'),
    W(MID + 48, TOP, END, U - 20 - EARS, 'upstairs hall', 'closed off: its door is shut and there is a gate on the stairs'), W(GATE, U - 20, END, 78, 'staircase', 'the way up to the bedrooms, behind the gate'), W(GATE + 8, 78, END, 0, 'staircase', 'the way up to the bedrooms, behind the gate'),
    W(MID, U - 20, MID + 48, 160, 'wall between the living room and the kitchen'), W(HALL, U - 20, HALL + 48, 160, 'wall between the kitchen and the hall'),          // open below: two doorways
    W(GATE, 78, GATE + 8, 0, 'stair gate', 'a toddler lives here', 1, 4)
  ],
  /* one with a top ends in a place to stand; one without hangs from the ceiling. wall is the way the cat faces on the downspout */
  climbs: [
    { x: 514, y0: up(166), y1: up(2), top: up(166) }, { x: 606, y0: up(166), y1: up(2), top: up(166) },
    { x: 36, y0: up(U), y1: up(-16), top: up(U), wall: 1, look: 'pipe' },
    { x: 568, y0: up(U + 160), y1: up(U + 94) }, { x: 652, y0: up(U + 160), y1: up(U + 94) }
  ],
  knocks: [
    { kind: 'clock', x: 1126, h: 50, in: 1 }, { kind: 'mug', x: 966, h: 66, in: 1 }, { kind: 'pot', x: 1018, h: 116, in: 1 },
    { kind: 'globe', x: 821, h: 42, in: 2 }, { kind: 'photo', x: 471, h: 42, in: 2 }, { kind: 'vase', x: 412, h: 126, in: 2 },
    { kind: 'pot', x: 240, h: 34, in: 3 }, { kind: 'piggy', x: 384, h: U + 42, in: 4 }
  ].map(({ h, ...k }) => ({ ...k, y: up(h) })),
  places: ['Hall', 'Kitchen', 'Living room', 'Porch', 'Bedroom'],
  placeAt: (x, y) => { const h = FLOOR - y; return x < OUT + 24 ? 3 : h > U - 10 ? 4 : x < MID + 24 ? 2 : x < HALL + 24 ? 1 : 0; },
  /* where R takes you. door: a place indoors, not an open window */
  spots: [{ x: 1316, y: up(0), face: -1, door: true }, { x: MID + 24, y: up(0), face: -1, door: true }, { x: OUT + 24, y: up(112), face: -1 }, { x: OUT + 24, y: up(U + 34), face: 1 }],
  starts: [{ name: 'Hall', spot: 0 }, { name: 'Living room window', spot: 2 }, { name: 'Bedroom window', spot: 3 }],
  reacts: ['the wind chimes ring when the cat jumps onto the porch bench'], chimes: [140, U - 14],
  goal: [742, up(U + 158), 790, up(U + 132)], keep: { spot: 3, x: 722 },
  /* ---- only for the plain-shapes picture ---- */
  /* short names. A fourth value of 1 means the name is drawn with an outline, for dark or busy places */
  tags: [['gate', 1354, 88, 1], ['stairs', 1500, 34], ['stool', 1190, 8, 1], ['table', 1118, 22, 1], ['counter', 1010, 12, 1], ['spices', 990, 98, 1], ['doorway', 868, 168, 1], ['doorway', 1238, 168, 1],
    ['end table', 812, 12, 1], ['sofa', 712, 16], ['curtain', 594, 100, 1], ['curtain', 502, 100, 1], ['dining room', 548, 142, 1], ['side table', 460, 14, 1], ['bookcase', 398, 66, 1], ['open window', 292, 196, 1],
    ['bench', 208, 12, 1], ['downspout', 62, 150, 1], ['porch roof', 150, U + 10, 1], ['open window', 292, U + 124, 1],
    ['bed', 480, U + 18], ['curtain', 556, U + 130, 1], ['curtain', 640, U + 130, 1], ['study', 598, U + 146, 1], ['wardrobe', 752, U + 60], ['door, shut', 868, U + 166, 1], ['gate', 1354, U + 88, 1]]
};
if (typeof module !== 'undefined') module.exports = LEVEL;
