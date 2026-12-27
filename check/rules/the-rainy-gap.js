/* What must stay true about "The rainy gap". Change this file when the level is meant to change. The pavement is y 950, the kitchen y 750, the bedroom y 550, the roof y 324 and the living room y 350. */
const up = h => 950 - h, ONE = 200, TWO = 400, THREE = 600;
module.exports = {
  /* the run the demo goes through, in order: name, where to be, frames to rest there */
  route: ({ on, got, L }) => [
    ['can', got(0), 8], ['pot', got(1), 8], ['flower shop window', on(up(42), 470, 498), 8], ['between the buildings', on(up(0), 522, 562), 14], ['up the first gap', on(up(ONE + 42), 596, 624), 10],
    ['teapot', got(2), 8], ['kitchen floor', on(up(ONE), 800, 870), 4], ['bowl', got(3), 8], ['kitchen window', on(up(ONE + 42), 1050, 1076), 12],
    ['rain cover', on(up(122), 1130, 1154), 8], ['ground', on(up(0), 1098, 1146), 4], ['laundry window', on(up(42), 1168, 1202), 6], ['washers', on(up(58), 1350, 1384), 4], ['iron', got(7), 10], ['back to the laundry window', on(up(42), 1168, 1202), 4], ['rain cover again', on(up(122), 1130, 1154), 4], ['kitchen window again', on(up(ONE + 42), 1050, 1076), 6],
    ['up the second gap', on(up(TWO + 42), 1046, 1076), 10], ['mug', got(4), 8], ['bed', on(up(TWO + 30), 830, 890), 6], ['globe', got(5), 8], ['bedroom window', on(up(TWO + 42), 592, 620), 8], ['up the first gap again', on(up(626), 590, 660), 10],
    ['crate', on(up(654), 798, 826), 6], ['chimney', on(up(666), 926, 954), 6], ['fire escape', on(up(THREE), 1098, 1146), 8], ['living room window', on(up(THREE + 42), 1168, 1202), 8], ['vase', got(8), 8], ['box', s => s.won, 0]],
  /* things that need room around them in real life: what, from what, and how many pixels at least. 23 pixels are about a foot */
  apart: [['fridge', 'kitchen table', 69], ['kitchen table', 'low cupboard', 16], ['bed', 'low bookcase', 46], ['tall dryer', 'two washing machines', 4], ['air vent', 'chimney', 100]],
  /* ways through that must always work: from a spot, to a floor (its height, and the part of it) */
  ways: [
    ['flower shop window, going out', [360, up(0)], [up(0), 515, 573]], ['flower shop window, coming back', [540, up(0)], [up(0), 200, 400]],
    ['first gap, from the ground to the kitchen', [540, up(0)], [up(242), 580, 634]], ['first gap, from the kitchen to the ground', [607, up(242)], [up(0), 515, 573]],
    ['second gap, from the kitchen to the bedroom', [1059, up(242)], [up(442), 1032, 1086]], ['second gap, from the bedroom to the kitchen', [1059, up(442)], [up(242), 1032, 1086]],
    ['second gap, from the ground to the kitchen', [1122, up(0)], [up(242), 1032, 1086]], ['laundry window, going in', [1122, up(0)], [up(0), 1230, 1400]], ['laundry window, going out', [1260, up(42)], [up(0), 1093, 1151]],
    ['bedroom window to the fire escape', [607, up(442)], [up(430), 515, 573]], ['fire escape back to the bedroom', [540, up(430)], [up(442), 580, 634]], ['first gap, from the fire escape to the roof', [540, up(430)], [up(626), 580, 690]],
    ['roof to the living room', [1040, up(626)], [up(600), 1230, 1330]], ['living room back to the roof', [1185, up(642)], [up(626), 960, 1080]]
  ],
  /* shortcuts that must stay closed: from a spot, to a floor, while staying inside a box (x0, y0, x1, y1) */
  never: [
    ['up the first gap past the fire escape', [540, up(0)], [up(430), 508, 580], [508, up(626), 640, up(-5)]], ['up the first gap into the bedroom', [540, up(0)], [up(442), 580, 634], [508, up(626), 640, up(-5)]],
    ['up the second gap past the fire escape', [1059, up(242)], [up(600), 1086, 1158], [1026, up(780), 1220, up(-5)]], ['from the second gap onto the roof', [1059, up(442)], [up(626), 960, 1086], [1026, up(780), 1220, up(-5)]],
    ['up onto the roof on the right', [1122, up(600)], [up(826), 1158, 1730], [960, 0, 1730, up(590)]]
  ],
  /* wall kicks have to work for somebody who isn't exact: from a spot, to a floor, which side to jump to first (1 is right), and the share of sloppy tries that must make it without touching the ground again */
  kicks: [['first gap, the first time', [540, up(0)], [up(242), 580, 634], 1, .8], ['second gap', [1059, up(242)], [up(442), 1032, 1086], 1, .6], ['first gap, up to the roof', [540, up(430)], [up(626), 580, 700], -1, .6], ['back up from the laundry room', [1140, up(122)], [up(242), 1032, 1086], -1, .7]],
  jumps: { tightest: 4 }, empty: 540, detour: 20,
  picture: 'house.png',
  stripes: { red: ['#d9695a', '#f8a58c'], cream: ['#fbf0d6', '#fffdf0'] },
  boxy: ['box', 'box0'],
  slopes: []
};
