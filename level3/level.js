/* Level 3. The neighbors' house, seen from the side with its front wall cut away. The cat starts in the hall. A toddler lives here,
   so there is a gate at the bottom of the stairs and another at the top, both too tall to jump, and the bedroom door is shut. The way up is around the
   outside: kitchen, dining room, over a second gate, living room, up the cat tower and out over the open top of a window, the porch, up the downspout, across the porch roof
   and in at the bedroom window. The bedroom door is shut, but the small window above it is open, so the cat goes from the wardrobe into the kid's room next door. The box is on the closet there. It should feel like sneaking through someone else's house.
   New here: climbing, on a different thing each time: the cat tower at the living room window, the downspout, a tall fig in a pot in the bedroom, and the ladder of the bunk bed.
   The cat tower has to be climbed: its perch is as high as the window ledge, 70 above the roof of the hideaway, and the cat jumps 63. The climb ends on the perch, and from there the cat walks out over the ledge.
   There is no curtain at this window, because the inside of a wall that faces away from us can't be seen, so a curtain there looks as if it hung on the back wall. The fig ends below the ceiling with nothing to stand on, so from there the cat has to leap to the wardrobe.
   The house goes on behind the rooms we see: a wide doorway leads to a music room, and the side of the house is deep enough for it. Heights are pixels above the ground floor; the upstairs floor is at U.
   The rooms were furnished first and the route found afterwards. 23 is about a foot: a door is 154 tall, a gate 78 (the extra tall kind), a step 15.
   Every window in the side wall is the same size and sits at the same height above its floor: SILL, RAIL (the middle bar) and HEAD. A closed one, one with the top half pulled down and one with
   the bottom half pushed up therefore all line up. The cat fits through half a window without squeezing, because squeezing is not taught until level 4. */
const FLOOR = 640, U = 240, TOP = 460, up = h => FLOOR - h;          // TOP is the ceiling upstairs
/* under a window the cat goes through, the wall is 18 thick where the cat is, about as wide as the cat with its paws together. Its front is drawn 30 further right (edge, for near.js) */
/* the walls, by their left side: the outside wall, living and dining room, dining room and kitchen, kitchen and hall, the far outside wall. Each is 48 wide.
   Upstairs DINE is between the bedroom and the kid's room, and MID between the kid's room and the hall */
const EARS = 26, OUT = 290, DINE = 868, MID = 1428, HALL = 1798, END = 2200, GATE = 1944, GATE2 = 922;
const SILL = 48, RAIL = 102, HEAD = 156, OVER = 158, OVERTOP = 212;          // OVER and OVERTOP: the small windows above the bedroom doors
const P = (x0, x1, h, use, look = 'none', holds = '', kind = '') => ({ x0, x1, y: up(h), kind, use, look, holds }), W = (x0, h1, x1, h0, use, why = '', edge = 1, side = 0) => ({ x0, y0: up(h1), x1, y1: up(h0), use, why, edge, side });
const LEVEL = {
  name: 'Curtain call',
  left: -170, w: 2286, h: 710, x0: -130, x1: 1980, top: up(TOP),          // nothing lets the cat get higher than top, so the roof needs no floor
  plats: [
    P(-150, 290, -20, 'side yard grass', 'floor'), P(OUT + 18, GATE + 8, 0, 'ground floor', 'floor'), P(OUT + 18, MID + 20, U, 'bedroom and kid’s room floor', 'floor'),
    // kitchen. The fridge is too tall to jump onto from anywhere but the spice shelf, so the cookie jar on it is a side trip: pedal bin, counter, shelf, and one long leap back over the bin
    P(1708, 1766, 136, 'fridge', 'fridge'), P(1656, 1676, 36, 'pedal bin', 'bin'), P(1504, 1610, 66, 'kitchen counter', 'counter', 'a sink'), P(1546, 1614, 116, 'spice shelf', 'shelf', 'jars of spices'),
    // dining room
    P(1368, 1394, 34, 'dining chair', 'chairR'), P(1208, 1346, 50, 'dining table', 'legs'), P(1160, 1186, 34, 'dining chair', 'chairL'), P(1064, 1130, 72, 'sideboard', 'doors'), P(960, 1022, 108, 'china cabinet', 'china', 'plates'), P(GATE2, GATE2 + 8, 78, 'top of the dining room gate'),
    // living room
    P(812, 846, 42, 'end table', 'legs'), P(686, 762, 35, 'sofa seat'), P(672, 686, 50, 'sofa arm'), P(762, 776, 50, 'sofa arm'), P(678, 770, 75, 'sofa back', 'sofa'),
    P(454, 488, 42, 'side table', 'legs'), P(384, 440, 126, 'bookcase', 'bookcase', 'books'), P(348, 384, 38, 'cat hideaway', 'doors'), P(OUT + 34, 384, 108, 'cat tower perch', 'legs'), P(364, 393, 150, 'bed on the cat tower', 'legs'), P(OUT, OUT + 18, RAIL + 2, 'open top half of the living room window'),
    // porch
    P(66, OUT, -2, 'porch deck', 'deck'), P(178, 262, 34, 'porch bench', 'gbench'), P(166, 250, 64, 'back of the porch bench'), P(100, 134, 16, 'planter', 'planter'), P(40, OUT, U, 'porch roof', 'proof'),
    // bedroom
    P(OUT, OUT + 18, U + SILL, 'bedroom window sill'), P(356, 396, U + 42, 'low chest of drawers', 'drawers'), P(424, 434, U + 58, 'footboard', 'footboard'), P(434, 536, U + 45, 'bed', 'bed'), P(536, 546, U + 88, 'headboard', 'headboard'),
    P(634, 662, U + 30, 'flower pot', 'planter', 'a tall fig'), P(720, 808, U + 132, 'top of the wardrobe', 'wardrobe'), P(DINE, DINE + 18, U + OVER, 'open window above the bedroom door'),
    // kid's room
    P(952, 998, U + 34, 'toy chest', 'doors'), P(1048, 1178, U + 112, 'top bunk', 'bunk'), P(1208, 1268, U + 138, 'picture book shelf', 'shelf', 'picture books'), P(1302, 1390, U + 132, 'top of the closet', 'doors')
  ],
  /* Every wall and obstacle says what it is (use) and why a real house would have it there (why). "It stops the cat" is not a reason.
     Plain walls, floors and roofs explain themselves. */
  walls: [
    // the cat is drawn about 18 taller than it is for the movement, and the front edge of a ceiling hangs 8 lower than its middle. So ceilings and the tops of openings are EARS lower than they look: its ears touch them and don't go in
    W(OUT, TOP + 20, END + 48, TOP - EARS, 'house roof'), W(OUT, TOP, OUT + 48, U + RAIL - 2 - EARS, 'outside wall'), W(OUT, U + SILL, OUT + 18, U, 'outside wall', '', 31), W(OUT, U, OUT + 48, HEAD - EARS, 'outside wall'), W(OUT, RAIL + 2, OUT + 18, 0, 'outside wall', '', 31), W(OUT, 0, OUT + 48, -20, 'outside wall'), W(END, TOP, END + 48, -20, 'outside wall'), W(OUT, 0, END + 48, -20, 'ground floor'),
    W(-150, 540, -36, -20, 'broad old spruce', 'keeps the two gardens apart; too thick to get through'), W(50, U, OUT, U - 14, 'porch roof'),
    W(DINE, TOP, DINE + 48, U + OVERTOP - EARS, 'wall between the bedroom and the kid’s room'), W(DINE, U + OVER, DINE + 18, U, 'wall between the bedroom and the kid’s room', '', 31), W(MID, TOP, MID + 48, U, 'wall between the kid’s room and the upstairs hall'), W(OUT + 48, U, MID + 48, U - 20 - EARS, 'upstairs floor'),
    W(MID + 48, TOP, END, U - 20 - EARS, 'upstairs hall', 'closed off: its doors are shut and there is a gate on the stairs'), W(GATE, U - 20, END, 78, 'staircase', 'the way up to the bedrooms, behind the gate'), W(GATE + 8, 78, END, 0, 'staircase', 'the way up to the bedrooms, behind the gate'),
    /* Most furniture stands against the wall, and the cat walks past in front of it and jumps up onto it from there. The sofa and the bed are different, because the cat sits in them:
       they are solid down to the floor, and near.png has their near halves, which go over the cat. look: 'none' makes near.js leave them alone */
    ...[[672, 50, 686, 0, 'sofa arm', 'the family sits here'], [686, 35, 762, 0, 'sofa seat', 'the family sits here'], [762, 50, 776, 0, 'sofa arm', 'the family sits here'],
      [424, U + 58, 434, U, 'footboard', 'somebody sleeps here'], [434, U + 45, 536, U, 'bed', 'somebody sleeps here'], [536, U + 88, 546, U, 'headboard', 'somebody sleeps here']].map(([x0, h1, x1, h0, use, why]) => ({ ...W(x0, h1, x1, h0, use, why, 15, 15), look: 'none' })),
    { ...W(66, -2, OUT, -20, 'porch deck', 'the floor of the porch', 1, 0), look: 'none' },
    /* open below: three doorways */
    W(DINE, U - 20, DINE + 48, 160, 'wall between the living room and the dining room'), W(MID, U - 20, MID + 48, 160, 'wall between the dining room and the kitchen'), W(HALL, U - 20, HALL + 48, 160, 'wall between the kitchen and the hall'),
    W(GATE, 78, GATE + 8, 0, 'stair gate', 'a toddler lives here', 1, 4), W(GATE2, 78, GATE2 + 8, 0, 'dining room gate', 'keeps the toddler away from the good plates', 1, 4)
  ],
  /* one with a top ends in a place to stand; one without hangs from the ceiling. wall is the way the cat faces on the downspout and the cat tower */
  climbs: [
    { x: 363, y0: up(108), y1: up(40), top: up(108), wall: -1, look: 'pipe' },
    { x: 36, y0: up(U), y1: up(-18), top: up(U), wall: 1, look: 'pipe' },
    { x: 648, y0: up(U + 152), y1: up(U + 32), look: 'ivy' },
    { x: 1076, y0: up(U + 112), y1: up(U + 2), top: up(U + 112) }, { x: 377, y0: up(150), y1: up(110), top: up(150), wall: -1, look: 'pipe' }
  ],
  /* leaves blow past outdoors, over the garden and the roof */
  weather: { kind: 'leaves', out: [[-170, 0, 320, 654], [320, 0, 2286, 172], [2250, 172, 2286, 640]] },
  /* every one of them belongs where it stands, and no two are the same */
  knocks: [
    { kind: 'cookies', x: 1748, h: 136, in: 1 }, { kind: 'mug', x: 1526, h: 66, in: 1 }, { kind: 'mill', x: 1572, h: 116, in: 1 },
    { kind: 'fruit', x: 1278, h: 50, in: 2 }, { kind: 'photo', x: 1097, h: 72, in: 2 },
    { kind: 'lamp', x: 829, h: 42, in: 3 }, { kind: 'radio', x: 471, h: 42, in: 3 }, { kind: 'vase', x: 412, h: 126, in: 3 },
    { kind: 'watering', x: 240, h: 34, in: 4 }, { kind: 'clock', x: 378, h: U + 42, in: 5 },
    { kind: 'rings', x: 975, h: U + 34, in: 6 }, { kind: 'piggy', x: 1250, h: U + 138, in: 6 }
  ].map(({ h, ...k }) => ({ ...k, y: up(h) })),
  places: ['Hall', 'Kitchen', 'Dining room', 'Living room', 'Porch', 'Bedroom', 'Kid’s room'],
  placeAt: (x, y) => { const h = FLOOR - y; return x < OUT + 9 ? 4 : h > U - 10 ? x < DINE + 24 ? 5 : 6 : x < DINE + 24 ? 3 : x < MID + 24 ? 2 : x < HALL + 24 ? 1 : 0; },
  /* where R takes you. door: a place indoors, not an open window */
  spots: [{ x: 1876, y: up(0), face: -1, door: true }, { x: MID + 24, y: up(0), face: -1, door: true }, { x: DINE + 24, y: up(0), face: -1, door: true }, { x: OUT + 9, y: up(RAIL + 2), face: -1 }, { x: OUT + 9, y: up(U + SILL), face: 1 }, { x: DINE + 9, y: up(U + OVER), face: 1 }],
  starts: [{ name: 'Hall', spot: 0 }, { name: 'Living room', spot: 2 }, { name: 'Bedroom window', spot: 4 }],
  reacts: ['the wind chimes ring when the cat jumps onto the porch bench'], chimes: [140, U - 14],
  goal: [1332, up(U + 158), 1380, up(U + 132)], keep: { spot: 5, x: 1312 }
};
if (typeof module !== 'undefined') module.exports = LEVEL;
