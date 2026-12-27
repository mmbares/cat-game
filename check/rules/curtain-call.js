/* What must stay true about "Curtain call". Change this file when the level is meant to change. The ground floor is y 640, upstairs is y 370. */
const up = h => 640 - h, U = 270;
module.exports = {
  /* the run the demo goes through, in order: name, where to be, frames to rest there */
  route: ({ on, got, L }) => [
    ['garden bench', on(up(15), -104, -54), 4], ['back of the bench', on(up(45), -100, -52), 4], ['open window', on(up(75), -4, 12), 12], ['pot on the window sill', got(0), 8], ['mug', got(1), 6], ['armchair back', on(up(75), 232, 284), 4], ['snow globe', got(2), 10], ['piano keys', on(up(55), 518, 536), 4], ['along the keys', on(up(55), 616, 636), 4], ['vase', got(3), 8],
    ['archway', on(up(0), 716, 732), 2], ['foot of the hall curtain', on(up(0), 856, 870), 6], ['hall curtain', s => s.climb === 0, 4], ['pot on the sill', got(4), 8], ['hall curtain, up', s => s.climb >= 0 && s.y < up(120), 2], ['hall curtain box', on(up(165), 890, 938), 10],
    ['over the gate', s => s.on >= 0 && s.x > 994 && s.y < up(10), 4], ['halfway up the stairs', on(up(60), 1060, 1082), 2], ['landing', on(up(135), 1176, 1200), 4], ['stair curtain', s => s.climb === 2, 6], ['vase on the stair window sill', got(5), 8], ['stair curtain box', on(up(330), 1180, 1230), 10],
    ['first picture', on(up(326), 1106, 1130), 6], ['second picture', on(up(368), 1038, 1062), 8], ['upstairs hall', on(up(U), 954, 977), 4], ['photo', got(6), 10], ['bedroom door', on(up(U), 712, 732), 6],
    ['alarm clock', got(7), 6], ['headboard', on(up(U + 90), 570, 584), 6], ['piggy bank', got(8), 10], ['bed', on(up(U + 45), 445, 470), 4], ['footboard', on(up(U + 66), 424, 440), 8],
    ['first bedroom curtain', s => s.climb === 4, 4], ['up it', s => s.climb === 4 && s.y < up(U + 165), 6], ['second bedroom curtain', s => s.climb === 5, 4], ['up that one', s => s.climb === 5 && s.y < up(U + 180), 6], ['wardrobe', on(up(U + 160), 140, 180), 10], ['box', s => s.won, 0]],
  /* things that need room around them in real life: what, from what, and how many pixels at least. 23 pixels are about a foot */
  apart: [
    ['garden bench', 'outside wall', 20], ['side table', 'armchair arm', 46], ['armchair arm', 'low bookcase', 24], ['low bookcase', 'piano bench', 69], ['top of the piano', 'wall between the living room and the front hall', 46],
    ['nightstand', 'wall between the bedroom and the upstairs hall', 60], ['footboard', 'top of the wardrobe', 69], ['hall table', 'laundry basket', 46]
  ],
  /* ways through that must always work: from a spot, to a floor (its height, and the part of it) */
  ways: [
    ['living room window, going in', [-200, up(-20)], [up(0), 130, 210]], ['living room window, going out', [160, up(0)], [up(-20), -250, -130]],
    ['archway, living room to front hall', [600, up(0)], [up(0), 760, 860]], ['archway, front hall to living room', [800, up(0)], [up(0), 560, 690]],
    ['lower gate, by the hall curtain', [820, up(0)], [up(15), 994, 1016]], ['lower gate, back down to the hall', [1184, up(135)], [up(0), 760, 976]],
    ['upper gate, by the stair curtain and the pictures', [1184, up(135)], [up(U), 760, 976]], ['upper gate, back down by the laundry basket', [800, up(U)], [up(135), 1172, 1284]],
    ['doorway, upstairs hall to bedroom', [780, up(U)], [up(U), 560, 690]], ['doorway, bedroom to upstairs hall', [660, up(U)], [up(U), 760, 900]]
  ],
  /* shortcuts that must stay closed: from a spot, to a floor, while staying inside a box (x0, y0, x1, y1) */
  never: [
    ['over the lower gate without the curtain', [960, up(0)], [up(15), 994, 1016], [936, up(250), 1290, up(-10)]], ['stairs straight over the upper gate, without the curtain', [1005, up(255)], [up(U), 900, 982], [900, up(500), 1172, up(100)]],
    ['bedroom floor straight up to the wardrobe', [200, up(U)], [up(U + 160), 50, 184], [28, up(520), 268, up(U - 10)]],
    ['bedroom floor straight up to a curtain', [300, up(U)], [up(U + 160), 50, 184], [28, up(520), 420, up(U - 10)]]
  ],
  jumps: { tightest: 4 }, empty: 540, detour: 20,
  picture: null,                   // still in plain shapes. Put the name of the picture here once it is painted
  stripes: { red: ['#d9695a', '#f8a58c'], cream: ['#fbf0d6', '#fffdf0'] },   // the cloth that bounces from level 6 on, so no curtain or blanket here may have these stripes
  boxy: ['box', 'box0'], slopes: []
};
