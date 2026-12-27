/* What must stay true about "Curtain call". Change this file when the level is meant to change. The ground floor is y 640, upstairs is y 400. */
const up = h => 640 - h, U = 240;
module.exports = {
  /* the run the demo goes through, in order: name, where to be, frames to rest there */
  route: ({ on, got }) => [
    ['doorway, hall to kitchen', on(up(0), 1250, 1272), 2], ['stool', on(up(30), 1186, 1212), 4], ['alarm clock', got(0), 6], ['kitchen table', on(up(50), 1090, 1120), 4], ['counter', on(up(66), 1010, 1050), 4], ['plant on the spice shelf', got(2), 8], ['mug by the sink', got(1), 6],
    ['doorway, kitchen to living room', on(up(0), 880, 900), 4], ['snow globe', got(3), 6], ['sofa', on(up(75), 690, 760), 6],
    ['living room curtain', s => s.climb === 1, 4], ['up it', s => s.climb === 1 && s.y < up(120), 2], ['curtain box', on(up(166), 590, 622), 8], ['along the curtain box', on(up(166), 498, 512), 4], ['vase', got(5), 8], ['photo', got(4), 8],
    ['curtain again', s => s.climb === 0, 4], ['curtain box again', on(up(166), 498, 522), 4], ['bookcase', on(up(126), 384, 420), 4], ['open top of the window', on(up(112), 296, 330), 12],
    ['back of the bench', on(up(64), 200, 250), 6], ['plant on the bench', got(6), 6], ['bench', on(up(34), 178, 215), 4], ['planter', on(up(16), 100, 134), 6], ['downspout', s => s.climb === 2, 4], ['up it', s => s.climb === 2 && s.y < up(150), 4], ['porch roof', on(up(U), 40, 70), 10],
    ['across the porch roof', on(up(U), 210, 250), 6], ['bedroom window', on(up(U + 34), 296, 330), 12], ['piggy bank', got(7), 8], ['bed', on(up(U + 45), 470, 500), 6], ['headboard', on(up(U + 88), 534, 546), 6],
    ['first bedroom curtain', s => s.climb === 3, 4], ['up it', s => s.climb === 3 && s.y < up(U + 150), 6], ['second bedroom curtain', s => s.climb === 4, 4], ['up that one', s => s.climb === 4 && s.y < up(U + 144), 6], ['box', s => s.won, 0]],
  /* things that need room around them in real life: what, from what, and how many pixels at least. 23 pixels are about a foot */
  apart: [
    ['kitchen counter', 'kitchen table', 38], ['kitchen counter', 'wall between the living room and the kitchen', 20], ['kitchen stool', 'wall between the kitchen and the hall', 20], ['end table', 'wall between the living room and the kitchen', 20],
    ['sofa arm', 'curtain box over the dining room doorway', 24], ['footboard', 'low chest of drawers', 16], ['headboard', 'top of the wardrobe', 69], ['top of the wardrobe', 'wall between the bedroom and the upstairs hall', 60], ['porch bench', 'planter', 38]
  ],
  /* ways through that must always work: from a spot, to a floor (its height, and the part of it) */
  ways: [
    ['doorway, hall to kitchen', [1316, up(0)], [up(0), 1100, 1220]], ['doorway, kitchen to hall', [1200, up(0)], [up(0), 1300, 1350]],
    ['doorway, kitchen to living room', [940, up(0)], [up(0), 780, 850]], ['doorway, living room to kitchen', [840, up(0)], [up(0), 930, 1000]],
    ['living room window, going out', [412, up(126)], [up(-2), 80, 280]], ['living room window, going in', [150, up(-2)], [up(0), 345, 380]],
    ['bedroom window, going in', [160, up(U)], [up(U), 345, 420]], ['bedroom window, going out', [348, up(U)], [up(U), 60, 260]]
  ],
  /* shortcuts that must stay closed: from a spot, to a floor, while staying inside a box (x0, y0, x1, y1) */
  never: [
    ['out of the living room without a curtain', [645, up(0)], [up(112), 282, 340], [345, up(230), 480, up(-10)]], ['up to the porch roof without the downspout', [150, up(-2)], [up(U), 40, 290], [60, up(400), 285, up(-30)]],
    ['bedroom floor straight up to the wardrobe', [830, up(U)], [up(U + 132), 712, 800], [662, up(460), 860, up(U - 10)]]
  ],
  jumps: { tightest: 4 }, empty: 540, detour: 20,
  picture: null,                   // still in plain shapes. Put the name of the picture here once it is painted
  stripes: { red: ['#d9695a', '#f8a58c'], cream: ['#fbf0d6', '#fffdf0'] },   // the cloth that bounces from level 6 on, so no curtain or blanket here may have these stripes
  boxy: ['box', 'box0'], slopes: []
};
