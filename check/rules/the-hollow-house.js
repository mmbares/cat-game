/* What must stay true about "The hollow house". Change this file when the level is meant to change. The floors are at 0, 230 and 460. */
const up = h => 830 - h, ONE = 230, TWO = 460, down = i => s => s.moved[i] > 0;
module.exports = {
  /* the run the demo goes through, in order: name, where to be, frames to rest there */
  route: ({ on, got }) => [
    ['lumber', on(up(46), 300, 380), 2], ['tape measure', got(0), 8], ['back to the start', on(up(0), 530, 620), 4], ['paint on the sawhorses', got(1), 8], ['piano', on(up(92), 880, 990), 4], ['crate of tiles', on(up(42), 1082, 1114), 8], ['1 ladder', down(0), 30], ['up the ladder', on(up(ONE), 1138, 1154), 4],
    ['bucket across the hole', got(2), 10], ['drill', got(3), 10], ['tool chest', on(up(ONE + 42), 890, 908), 8], ['2 plank', down(1), 30], ['scaffold', on(up(ONE + 42), 680, 720), 2], ['hard hat on the scaffold', got(4), 8], ['first floor, left', on(up(ONE), 470, 498), 2],
    ['paint roller', got(5), 8], ['under the tool box', on(up(ONE), 290, 340), 4], ['3 tool box', down(2), 30], ['onto the tool box', on(up(ONE + 42), 270, 298), 4], ['stack of tiles', on(up(ONE + 84), 216, 256), 4], ['crate of nails', on(up(ONE + 44), 170, 194), 6], ['4 second ladder', down(3), 30], ['up to the top floor', on(up(TWO), 160, 196), 4],
    ['level on the clock', got(6), 8], ['top floor', on(up(TWO), 380, 415), 4], ['5 loose plank', down(4), 30], ['upper deck', on(up(TWO), 640, 690), 4], ['6 long ladder', down(5), 30], ['over the long ladder', on(up(TWO), 890, 920), 4], ['dresser', on(up(TWO + 46), 945, 990), 4], ['pink paint', got(7), 8], ['paint table', on(up(TWO + 48), 1100, 1142), 8], ['7 dust sheet', down(6), 30], ['box', s => s.won, 0]],
  /* things that need room around them in real life: what, from what, and how many pixels at least. 23 pixels are about a foot */
  apart: [['sawhorse table', 'covered armchair', 46], ['covered piano', 'crate of tiles', 69], ['covered sofa', 'stack of floor tiles', 69], ['covered dresser', 'paint table', 69]],
  /* ways through that must always work once everything is down: from a spot, to a floor (its height, and the part of it) */
  ways: [
    ['first ladder, going up', [1100, up(42)], [up(ONE), 1050, 1150]], ['plank, to the scaffold', [900, up(ONE + 42)], [up(ONE + 42), 600, 700]], ['plank, back again', [620, up(ONE + 42)], [up(ONE + 42), 890, 910]], ['scaffold to the first floor', [610, up(ONE + 42)], [up(ONE), 466, 500]], ['first floor back to the scaffold', [480, up(ONE)], [up(ONE + 42), 590, 700]],
    ['second ladder, going up', [178, up(ONE + 44)], [up(TWO), 150, 200]], ['loose plank', [400, up(TWO)], [up(TWO), 610, 720]], ['long ladder', [640, up(TWO)], [up(TWO), 890, 930]], ['up the dust sheet', [1160, up(TWO)], [up(TWO + 132), 1180, 1206]]
  ],
  never: [], jumps: { tightest: 4 }, empty: 540, detour: 20,
  picture: 'house.png',
  stripes: { red: ['#d9695a', '#f8a58c'], cream: ['#fbf0d6', '#fffdf0'] },   // the cloth that bounces from level 6 on, so no dust sheet here may have these stripes
  boxy: ['box', 'box0'],
  /* dark slivers between the crooked boards on the side windows, and a gleam on the dark glass of the clock */
  slopes: [[0, 200, 60, 800], [336, 335, 360, 375]]
};
