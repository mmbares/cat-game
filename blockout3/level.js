/* Level 3, in plain shapes. The neighbors' house, seen from the side with its front wall cut away. The cat starts in the hall. A toddler lives here,
   so there is a gate at the bottom of the stairs and another at the top, both too tall to jump, and the bedroom door is shut. The way up is around the
   outside: kitchen, dining room, over a second gate, living room, up the window curtain and out over the open top of a window, the porch, up the downspout, across the porch roof
   and in at the bedroom window. The bedroom door is shut, but the small window above it is open, so the cat goes from the wardrobe into the kid's room next door. The box is on the closet there. It should feel like sneaking through someone else's house.
   New here: climbing, on a different thing each time: the curtain at the living room window, the downspout, a blanket ladder and an ivy trellis in the bedroom, and the ladder of the bunk bed.
   The window curtain is a way onto the window ledge, so climbing it to the ledge puts the cat there, and it never has to jump from the curtain through the opening.
   Curtains hang only at windows to the outside, never in a doorway or on an inside wall. The ladder and the ivy both end below the ceiling with nothing to stand on, so there the cat has to leap from one to the other.
   The house goes on behind the rooms we see: a wide doorway leads to a music room, and the side of the house is deep enough for it. Heights are pixels above the ground floor; the upstairs floor is at U.
   The rooms were furnished first and the route found afterwards. 23 is about a foot: a door is 154 tall, a gate 78 (the extra tall kind), a step 15.
   Every window in the side wall is the same size and sits at the same height above its floor: SILL, RAIL (the middle bar) and HEAD. A closed one, one with the top half pulled down and one with
   the bottom half pushed up therefore all line up. The cat fits through half a window without squeezing, because squeezing is not taught until level 4. */
const FLOOR = 640, U = 240, TOP = 460, up = h => FLOOR - h;          // TOP is the ceiling upstairs
/* the walls, by their left side: the outside wall, living and dining room, dining room and kitchen, kitchen and hall, the far outside wall. Each is 48 wide.
   Upstairs DINE is between the bedroom and the kid's room, and MID between the kid's room and the hall */
const EARS = 26, OUT = 290, DINE = 868, MID = 1428, HALL = 1798, END = 2200, GATE = 1944, GATE2 = 922;
const SILL = 48, RAIL = 102, HEAD = 156, OVER = 158, OVERTOP = 212;          // OVER and OVERTOP: the small windows above the bedroom doors
/* look says which plain shape is drawn: see blocks.js */
const P = (x0, x1, h, use, look = 'none', holds = '', kind = '') => ({ x0, x1, y: up(h), kind, use, look, holds }), W = (x0, h1, x1, h0, use, why = '', edge = 1, side = 0) => ({ x0, y0: up(h1), x1, y1: up(h0), use, why, edge, side });
const LEVEL = {
  name: 'Curtain call',
  left: -170, w: 2286, h: 710, x0: -130, x1: 1980, top: up(TOP),          // nothing lets the cat get higher than top, so the roof needs no floor
  plats: [
    P(-150, 290, -20, 'side yard grass', 'floor'), P(OUT + 28, GATE + 8, 0, 'ground floor', 'floor'), P(OUT + 28, MID + 20, U, 'bedroom and kid’s room floor', 'floor'),
    // kitchen
    P(1746, 1772, 30, 'kitchen stool', 'legs'), P(1650, 1722, 50, 'kitchen table', 'legs'), P(1504, 1610, 66, 'kitchen counter', 'counter', 'a sink'), P(1516, 1596, 116, 'spice shelf', 'shelf', 'jars of spices'),
    // dining room
    P(1368, 1394, 34, 'dining chair', 'chairR'), P(1208, 1346, 50, 'dining table', 'legs'), P(1160, 1186, 34, 'dining chair', 'chairL'), P(1064, 1130, 72, 'sideboard', 'doors'), P(960, 1022, 108, 'china cabinet', 'china', 'plates'), P(GATE2, GATE2 + 8, 78, 'top of the dining room gate'),
    // living room
    P(804, 838, 42, 'end table', 'legs'), P(686, 762, 35, 'sofa seat'), P(672, 686, 50, 'sofa arm'), P(762, 776, 50, 'sofa arm'), P(678, 770, 75, 'sofa back', 'sofa'),
    P(454, 488, 42, 'side table', 'legs'), P(384, 440, 126, 'bookcase', 'bookcase', 'books'), P(OUT - 14, OUT + 58, RAIL + 2, 'open top half of the living room window'),
    // porch
    P(66, OUT, -2, 'porch deck', 'deck'), P(178, 262, 34, 'porch bench', 'gbench'), P(166, 250, 64, 'back of the porch bench'), P(100, 134, 16, 'planter', 'planter'), P(40, OUT, U, 'porch roof', 'proof'),
    // bedroom
    P(OUT - 14, OUT + 58, U + SILL, 'bedroom window sill'), P(356, 406, U + 42, 'low chest of drawers', 'drawers'), P(424, 434, U + 58, 'footboard', 'footboard'), P(434, 536, U + 45, 'bed', 'bed'), P(536, 546, U + 88, 'headboard', 'headboard'),
    P(646, 682, U + 94, 'planter on the wall', 'wallbox', 'ivy'), P(720, 808, U + 132, 'top of the wardrobe', 'wardrobe'), P(DINE - 14, DINE + 62, U + OVER, 'open window above the bedroom door'),
    // kid's room
    P(952, 998, U + 34, 'toy chest', 'doors'), P(1048, 1178, U + 112, 'top bunk', 'bunk'), P(1208, 1268, U + 138, 'picture book shelf', 'shelf', 'picture books'), P(1302, 1390, U + 132, 'top of the closet', 'doors')
  ],
  /* Every wall and obstacle says what it is (use) and why a real house would have it there (why). "It stops the cat" is not a reason.
     Plain walls, floors and roofs explain themselves. */
  walls: [
    // the cat is drawn about 18 taller than it is for the movement, and the front edge of a ceiling hangs 8 lower than its middle. So ceilings and the tops of openings are EARS lower than they look: its ears touch them and don't go in
    W(OUT, TOP + 20, END + 48, TOP - EARS, 'house roof'), W(OUT, TOP, OUT + 48, U + RAIL - 2 - EARS, 'outside wall'), W(OUT, U + SILL, OUT + 48, HEAD - EARS, 'outside wall'), W(OUT, RAIL + 2, OUT + 48, -20, 'outside wall'), W(END, TOP, END + 48, -20, 'outside wall'), W(OUT, 0, END + 48, -20, 'ground floor'),
    W(-150, 540, -36, -20, 'broad old spruce', 'keeps the two gardens apart; too thick to get through'), W(50, U, OUT, U - 14, 'porch roof'),
    W(DINE, TOP, DINE + 48, U + OVERTOP - EARS, 'wall between the bedroom and the kid’s room'), W(DINE, U + OVER, DINE + 48, U, 'wall between the bedroom and the kid’s room'), W(MID, TOP, MID + 48, U, 'wall between the kid’s room and the upstairs hall'), W(OUT + 48, U, MID + 48, U - 20 - EARS, 'upstairs floor'),
    W(MID + 48, TOP, END, U - 20 - EARS, 'upstairs hall', 'closed off: its doors are shut and there is a gate on the stairs'), W(GATE, U - 20, END, 78, 'staircase', 'the way up to the bedrooms, behind the gate'), W(GATE + 8, 78, END, 0, 'staircase', 'the way up to the bedrooms, behind the gate'),
    /* open below: three doorways */
    W(DINE, U - 20, DINE + 48, 160, 'wall between the living room and the dining room'), W(MID, U - 20, MID + 48, 160, 'wall between the dining room and the kitchen'), W(HALL, U - 20, HALL + 48, 160, 'wall between the kitchen and the hall'),
    W(GATE, 78, GATE + 8, 0, 'stair gate', 'a toddler lives here', 1, 4), W(GATE2, 78, GATE2 + 8, 0, 'dining room gate', 'keeps the toddler away from the good plates', 1, 4)
  ],
  /* one with a top ends in a place to stand; one without hangs from the ceiling. wall is the way the cat faces on the downspout */
  climbs: [
    { x: 345, y0: up(RAIL + 2), y1: up(2), top: up(RAIL + 2), look: 'curtain' },
    { x: 36, y0: up(U), y1: up(-18), top: up(U), wall: 1, look: 'pipe' },
    { x: 584, y0: up(U + 160), y1: up(U + 2), look: 'ladder' }, { x: 664, y0: up(U + 164), y1: up(U + 95), look: 'ivy' },
    { x: 1076, y0: up(U + 112), y1: up(U + 2), top: up(U + 112) }
  ],
  knocks: [
    { kind: 'clock', x: 1686, h: 50, in: 1 }, { kind: 'mug', x: 1526, h: 66, in: 1 }, { kind: 'pot', x: 1578, h: 116, in: 1 },
    { kind: 'pot', x: 1278, h: 50, in: 2 }, { kind: 'photo', x: 1097, h: 72, in: 2 },
    { kind: 'globe', x: 821, h: 42, in: 3 }, { kind: 'metronome', x: 471, h: 42, in: 3 }, { kind: 'vase', x: 412, h: 126, in: 3 },
    { kind: 'pot', x: 240, h: 34, in: 4 }, { kind: 'piggy', x: 384, h: U + 42, in: 5 },
    { kind: 'clock', x: 975, h: U + 34, in: 6 }, { kind: 'globe', x: 1250, h: U + 138, in: 6 }
  ].map(({ h, ...k }) => ({ ...k, y: up(h) })),
  places: ['Hall', 'Kitchen', 'Dining room', 'Living room', 'Porch', 'Bedroom', 'Kid’s room'],
  placeAt: (x, y) => { const h = FLOOR - y; return x < OUT + 24 ? 4 : h > U - 10 ? x < DINE + 24 ? 5 : 6 : x < DINE + 24 ? 3 : x < MID + 24 ? 2 : x < HALL + 24 ? 1 : 0; },
  /* where R takes you. door: a place indoors, not an open window */
  spots: [{ x: 1876, y: up(0), face: -1, door: true }, { x: MID + 24, y: up(0), face: -1, door: true }, { x: DINE + 24, y: up(0), face: -1, door: true }, { x: OUT + 24, y: up(RAIL + 2), face: -1 }, { x: OUT + 24, y: up(U + SILL), face: 1 }, { x: DINE + 24, y: up(U + OVER), face: 1 }],
  starts: [{ name: 'Hall', spot: 0 }, { name: 'Living room', spot: 2 }, { name: 'Bedroom window', spot: 4 }],
  reacts: ['the wind chimes ring when the cat jumps onto the porch bench'], chimes: [140, U - 14],
  goal: [1332, up(U + 158), 1380, up(U + 132)], keep: { spot: 5, x: 1312 },
  /* ---- only for the plain-shapes picture ---- */
  /* short names. A fourth value of 1 means the name is drawn with an outline, for dark or busy places */
  tags: [['gate', 1914, 88, 1], ['stairs', 2060, 34], ['stool', 1750, 8, 1], ['table', 1678, 22, 1], ['counter', 1570, 12, 1], ['spices', 1550, 98, 1], ['doorway', HALL, 168, 1], ['doorway', MID, 168, 1], ['doorway', DINE, 168, 1],
    ['table', 1270, 22, 1], ['sideboard', 1096, 26], ['china cabinet', 990, 22], ['gate', 894, 90, 1],
    ['end table', 812, 12, 1], ['sofa', 712, 16], ['music room', 548, 146, 1], ['window curtain', 352, 20, 1], ['side table', 460, 14, 1], ['bookcase', 398, 66, 1], ['half-open window', 276, 176, 1],
    ['bench', 208, 12, 1], ['downspout', 62, 150, 1], ['porch roof', 150, U + 10, 1], ['half-open window', 276, U + 176, 1],
    ['bed', 480, U + 18], ['blanket ladder', 580, U + 186, 1], ['ivy', 662, U + 72, 1], ['wardrobe', 760, U + 60], ['door, shut', DINE, U + 60, 1],
    ['toy chest', 970, U + 6, 1], ['ladder', 1066, U + 90, 1], ['bunk bed', 1130, U + 60, 1], ['books', 1230, U + 122, 1], ['closet', 1342, U + 60], ['door, shut', MID, U + 60, 1], ['gate', 1914, U + 88, 1]]
};
if (typeof module !== 'undefined') module.exports = LEVEL;
