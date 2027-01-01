/* What must stay true about "Behind the walls". Change this file when the level is meant to change. The basement is y 770, the study y 556, the kids' room y 342. */
const up = h => 770 - h, ONE = 214, TWO = 428;
module.exports = {
  /* the run the demo goes through, in order: name, where to be, frames to rest there */
  route: ({ on, got, L }) => [
    ['carton', on(up(42), 482, 516), 4], ['jar', got(0), 8], ['foot of the cat door', on(up(0), 536, 550), 4], ['through the cat door', on(up(0), 624, 640), 4],
    ['crate', on(up(34), 804, 838), 4], ['can', got(1), 6], ['laundry sink', on(up(76), 884, 920), 4], ['water heater', on(up(115), 985, 1006), 6], ['into the pipe chase', on(up(115), 1064, 1084), 4], ['up the pipe', s => s.climb === 0 && s.y < up(150), 0], ['timber block', on(up(176), 1102, 1122), 6], ['end of the duct', on(up(ONE), 1060, 1076), 6],
    ['bathroom', on(up(ONE), 994, 1008), 8], ['soap on the tub', got(2), 8], ['under the tub', on(up(ONE), 850, 874), 6], ['toilet', on(up(ONE + 38), 783, 807), 4], ['mug', got(3), 6], ['vanity', on(up(ONE + 75), 712, 734), 4], ['wall vent', on(up(ONE + 115), 600, 640), 0], ['bookcase', on(up(ONE + 110), 515, 556), 6],
    ['globe', got(4), 6], ['desk', on(up(ONE + 75), 408, 424), 6], ['vase', got(5), 8], ['footstool', on(up(ONE + 40), 212, 236), 6], ['study window', on(up(ONE + 75), 134, 144), 8], ['flower box', got(6), 6], ['side yard', on(up(182), -20, 30), 4], ['foot of the climbing wall', on(up(182), -140, -128), 4], ['up the climbing wall', s => s.climb === 3 && s.y < up(240), 0], ['deck of the climbing tower', on(up(300), -150, -116), 8], ['beam of the swing set', on(up(342), -100, -70), 6], ['toy glider', got(7), 10], ['back on the grass', on(up(182), -30, 40), 2], ['foot of the drainpipe', on(up(182), 60, 100), 2], ['drainpipe', s => s.climb === 1, 4], ['up the drainpipe', s => s.climb === 1 && s.y < up(TWO + 90), 4], ["kids' room window", on(up(TWO + 70), 134, 144), 8],
    ['dresser', on(up(TWO + 72), 204, 242), 4], ['foot of the tunnel', on(up(TWO), 290, 314), 4], ['through the tunnel', on(up(TWO), 394, 424), 4], ['toy chest', on(up(TWO + 42), 438, 470), 4], ['ball', got(8), 8], ['top bunk', on(up(TWO + 125), 560, 640), 6], ['second wall vent', on(up(553), 730, 770), 0], ['sewing room', on(up(TWO), 830, 890), 8],
    ['stool', on(up(TWO + 38), 908, 932), 4], ['teapot', got(9), 8], ['sewing box', on(up(TWO + 94), 988, 1016), 6], ['box', s => s.won, 0]],
  /* things that need room around them in real life: what, from what, and how many pixels at least. 23 pixels are about a foot */
  apart: [
    ['work table', 'moving carton', 20], ['laundry sink', 'wooden crate', 24], ['bathtub', 'toilet tank', 69], ['desk', 'top of the bookcase', 12], ['footstool', 'desk chair', 100], ['dresser', 'play tunnel', 69], ['sewing table', 'top of the fabric cupboard', 18]
  ],
  /* ways through that must always work: from a spot, to a floor (its height, and the part of it) */
  ways: [
    ['cat door, going in', [530, up(0)], [up(0), 625, 700]], ['cat door, going back', [640, up(0)], [up(0), 480, 550]],
    ['pipe chase, going up', [900, up(0)], [up(ONE), 990, 1012]], ['pipe chase, going down', [1000, up(ONE)], [up(115), 960, 1010]],
    ['under the tub, to the left', [1002, up(ONE)], [up(ONE), 820, 870]], ['under the tub, to the right', [850, up(ONE)], [up(ONE), 992, 1012]],
    ['wall vent, bathroom to study', [736, up(ONE + 75)], [up(ONE + 110), 506, 564]], ['wall vent, study to bathroom', [535, up(ONE + 110)], [up(ONE), 690, 880]],
    ['study window, going out', [300, up(ONE)], [up(270), 62, 112]], ['study window, coming back', [-40, up(182)], [up(ONE), 260, 360]], ["kids' room window, going in", [88, up(270)], [up(TWO), 260, 330]], ["kids' room window, going out", [300, up(TWO)], [up(270), 62, 112]],
    ['climbing wall, going up', [0, up(182)], [up(300), -164, -104]], ['swing beam, back to the drainpipe', [-90, up(342)], [up(182), 60, 110]],
    ['tunnel, both ways: right', [300, up(TWO)], [up(TWO), 392, 428]], ['tunnel, both ways: left', [410, up(TWO)], [up(TWO), 260, 320]], ["wall vent, kids' room to sewing room", [660, up(553)], [up(TWO), 820, 900]]
  ],
  /* shortcuts that must stay closed: from a spot, to a floor, while staying inside a box (x0, y0, x1, y1) */
  never: [
    ['from the flower box straight to the swing beam', [66, up(270)], [up(342), -110, -6], [-102, up(420), 80, up(180)]], ['lawn and swing seat straight up to the swing beam', [0, up(182)], [up(342), -110, -6], [-102, up(420), 91, up(180)]], ['swing seat to the tower, past the climbing wall', [-57, up(208)], [up(300), -164, -104], [-107, up(420), 91, up(180)]],
    ['from the rim of the bathtub past the glass screen', [940, up(ONE + 48)], [up(ONE + 40), 770, 788], [762, up(404), 1019, up(ONE + 14)]], ['bathroom floor straight up to the vent', [860, up(ONE)], [up(ONE + 115), 575, 675], [806, up(404), 1019, up(ONE - 2)]],
    ['study floor straight up to the vent', [330, up(ONE)], [up(ONE + 110), 506, 564], [184, up(404), 411, up(ONE - 2)]], ["kids' room floor straight up to the top bunk", [300, up(TWO)], [up(TWO + 125), 524, 698], [184, up(618), 434, up(TWO - 2)]],
    ['sewing room floor straight up to the box', [850, up(TWO)], [up(TWO + 130), 1046, 1118], [800, up(618), 904, up(TWO - 2)]]
  ],
  jumps: { tightest: 4 }, empty: 540, detour: 20,
  picture: 'house.png',
  stripes: { red: ['#d9695a', '#f8a58c'], cream: ['#fbf0d6', '#fffdf0'] },   // the cloth that bounces from level 6 on, so no bedding or tunnel here may have these stripes
  boxy: ['box', 'box0'],
  /* places in the picture that slope the other way without being an edge that leans: the needles of the spruce, the soil, the speckled concrete
     under the house, and the dark insides of vents and bookcases, where a stepped row of books or a shadow looks like a slope */
  slopes: [[-340, 10, -165, 690], [-340, 675, 215, 830], [1180, 675, 1240, 830], [-340, 799, 1240, 830], [690, 200, 705, 215], [496, 270, 516, 330], [565, 425, 580, 437], [530, 455, 570, 535], [1010, 540, 1025, 650], [550, 755, 565, 768]]
};
