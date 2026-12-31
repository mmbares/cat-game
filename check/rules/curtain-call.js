/* What must stay true about "Curtain call". Change this file when the level is meant to change. The ground floor is y 640, upstairs is y 400. */
const up = h => 640 - h, U = 240;
module.exports = {
  /* the run the demo goes through, in order: name, where to be, frames to rest there */
  route: ({ on, got }) => [
    ['doorway, hall to kitchen', on(up(0), 1810, 1832), 2], ['pedal bin', on(up(36), 1656, 1676), 4], ['counter', on(up(66), 1570, 1610), 4], ['plant on the spice shelf', got(2), 8], ['right end of the spice shelf', on(up(116), 1600, 1614), 4], ['fridge', on(up(136), 1708, 1766), 4], ['cookie jar', got(0), 8], ['pedal bin again', on(up(36), 1656, 1676), 4], ['counter again', on(up(66), 1570, 1610), 4], ['mug by the sink', got(1), 6],
    ['doorway, kitchen to dining room', on(up(0), 1440, 1460), 4], ['dining chair', on(up(34), 1368, 1394), 4], ['plant on the table', got(3), 8], ['along the table', on(up(50), 1208, 1230), 4], ['photo', got(4), 8], ['sideboard', on(up(72), 1064, 1090), 4], ['china cabinet', on(up(108), 960, 990), 10],
    ['over the gate', on(up(0), 800, 905), 6], ['snow globe', got(5), 6], ['sofa', on(up(75), 690, 760), 6],
    ['metronome', got(6), 8], ['cat hideaway', on(up(38), 350, 380), 4], ['cat tower', s => s.climb === 0, 4], ['its perch', on(up(108), 350, 384), 4], ['vase', got(7), 8], ['open top half of the window', on(up(104), 296, 330), 12], ['outer edge of it', on(up(104), 270, 284), 8],
    ['back of the bench', on(up(64), 200, 250), 6], ['plant on the bench', got(8), 6], ['bench', on(up(34), 178, 215), 4], ['planter', on(up(16), 100, 134), 6], ['downspout', s => s.climb === 1, 4], ['up it', s => s.climb === 1 && s.y < up(150), 4], ['porch roof', on(up(U), 40, 70), 10],
    ['across the porch roof', on(up(U), 210, 250), 6], ['bedroom window', on(up(U + 48), 296, 330), 12], ['piggy bank', got(9), 8], ['bed', on(up(U + 45), 470, 500), 6], ['headboard', on(up(U + 88), 534, 546), 6],
    ['blanket ladder', s => s.climb === 2, 4], ['up it', s => s.climb === 2 && s.y < up(U + 146), 6], ['ivy', s => s.climb === 3, 4], ['up that', s => s.climb === 3 && s.y < up(U + 146), 6], ['wardrobe', on(up(U + 132), 750, 800), 8],
    ['window above the door', on(up(U + 158), 880, 905), 12], ['second alarm clock', got(10), 8], ['bunk bed ladder', s => s.climb === 4, 4], ['up it', s => s.climb === 4 && s.y < up(U + 60), 4], ['top bunk', on(up(U + 112), 1140, 1178), 8], ['second snow globe', got(11), 8], ['box', s => s.won, 0]],
  /* things that need room around them in real life: what, from what, and how many pixels at least. 23 pixels are about a foot */
  apart: [
    ['kitchen counter', 'pedal bin', 38], ['pedal bin', 'fridge', 20], ['kitchen counter', 'wall between the dining room and the kitchen', 20], ['fridge', 'wall between the kitchen and the hall', 20], ['dining chair', 'wall between the dining room and the kitchen', 30], ['dining chair', 'sideboard', 28], ['sideboard', 'china cabinet', 38], ['china cabinet', 'dining room gate', 28],
    ['end table', 'wall between the living room and the dining room', 20], ['footboard', 'low chest of drawers', 16], ['headboard', 'top of the wardrobe', 69], ['top of the wardrobe', 'wall between the bedroom and the kid’s room', 60], ['porch bench', 'planter', 38],
    ['toy chest', 'top bunk', 46], ['top of the closet', 'wall between the kid’s room and the upstairs hall', 36]
  ],
  /* ways through that must always work: from a spot, to a floor (its height, and the part of it) */
  ways: [
    ['doorway, hall to kitchen', [1876, up(0)], [up(0), 1660, 1780]], ['doorway, kitchen to hall', [1735, up(0)], [up(0), 1860, 1910]],
    ['doorway, kitchen to dining room', [1500, up(0)], [up(0), 1340, 1410]], ['doorway, dining room to kitchen', [1400, up(0)], [up(0), 1490, 1560]],
    ['over the dining room gate', [991, up(108)], [up(0), 780, 850]],
    ['living room window, going out', [412, up(126)], [up(-2), 80, 280]], ['living room window, going out from the perch', [366, up(108)], [up(-2), 80, 280]], ['living room window, going in', [150, up(-2)], [up(0), 345, 380]],
    ['bedroom window, going in', [160, up(U)], [up(U), 345, 420]], ['bedroom window, going out', [348, up(U)], [up(U), 60, 260]],
    ['window above the door, to the kid’s room', [756, up(U + 132)], [up(U), 925, 1040]]
  ],
  /* jumps off something the cat climbs that have to work from most heights, held for a short or a long time, with up held or not: which climb, which way, where it has to get, and the least share that must work */
  easy: [
    ['out of the window from the upper post of the cat tower', 5, -1, s => s.x < 300, .7], ['from the blanket ladder to the ivy', 2, 1, s => s.climb === 3, .3], ['from the ivy to the wardrobe', 3, 1, s => s.on >= 0 && s.y === up(U + 132), .7]
  ],
  /* The cat can't come up through anything from below, except these. They stand against the wall, and the cat jumps up in front of them and lands on top */
  behind: ['fridge', 'pedal bin', 'kitchen counter', 'spice shelf', 'dining chair', 'dining table', 'sideboard', 'china cabinet', 'end table', 'side table', 'sofa back', 'bookcase', 'cat hideaway', 'cat tower perch', 'bed on the cat tower', 'porch bench', 'back of the porch bench', 'planter',
    'low chest of drawers', 'planter on the wall', 'top of the wardrobe', 'toy chest', 'picture book shelf', 'top of the closet'],
  /* shortcuts that must stay closed: from a spot, to a floor, while staying inside a box (x0, y0, x1, y1) */
  never: [
    ['kitchen floor, bin or counter straight up to the fridge', [1690, up(0)], [up(136), 1708, 1766], [1500, up(110), 1840, up(-10)]],
    ['over the dining room gate without the china cabinet', [1277, up(50)], [up(0), 780, 905], [780, up(106), 1420, up(-10)]],
    ['up the bookcase without the cat tower', [645, up(0)], [up(126), 384, 440], [392, up(230), 700, up(-10)]], ['up to the porch roof without the downspout', [150, up(-2)], [up(U), 40, 290], [60, up(400), 285, up(-30)]],
    ['bedroom floor straight up to the wardrobe', [830, up(U)], [up(U + 132), 712, 800], [662, up(460), 860, up(U - 10)]],
    ['kid’s room floor straight up to the closet', [1290, up(U)], [up(U + 132), 1302, 1390], [1182, up(460), 1425, up(U - 10)]]
  ],
  jumps: { tightest: 4 }, empty: 540, detour: 20,
  picture: 'house.png',
  stripes: { red: ['#d9695a', '#f8a58c'], cream: ['#fbf0d6', '#fffdf0'] },   // the cloth that bounces from level 6 on, so no curtain or blanket here may have these stripes
  boxy: ['box', 'box0'],
  /* places in the picture that slope the other way without being an edge that leans: the round door of the cat hideaway, rows of books, the bowls in the china cabinet, the needles of the spruce, the soil */
  slopes: [[352, 612, 382, 640], [385, 510, 445, 640], [965, 535, 1022, 580], [-170, 70, -10, 670], [-170, 665, 2286, 710]]
};
