/* What must stay true about "Breakfast time". Change this file when the level is meant to change. */
module.exports = {
  /* the run the demo goes through, in order: name, where to be, frames to rest there */
  route: ({ on, got }) => [
    ['footstool', on(402, 172, 228), 6], ['floor', on(420, 240, 300), 2], ['couch seat', on(386, 334, 410), 6], ['couch back', on(354, 330, 410), 4], ['shelf clock', got(0), 8], ['shelf vase', got(1), 10], ['couch seat again', on(386, 330, 414), 2], ['couch arm', on(376, 416, 440), 2], ['dining chair', on(380, 562, 592), 2], ['table mug', got(2), 6], ['buffet', on(354, 744, 820), 4], ['breakfast bar', on(336, 836, 870), 12],
    ['counter mug', got(4), 6], ['stove teapot', got(5), 8], ['counter', on(342, 1170, 1240), 26], ['cereal bowl', got(6), 6], ['spice shelf', on(312, 1440, 1478), 4], ['fridge pot', got(7), 10], ['pan rack', on(234, 1434, 1474), 4], ['drying rack', on(224, 1280, 1366), 4],
    ['cupboard', on(224, 1130, 1210), 4], ['range hood', on(252, 1040, 1100), 2], ['herb shelf', on(260, 960, 1024), 4], ['cookie jar', got(8), 6], ['china cupboard', on(224, 780, 840), 4], ['plate', got(3), 6], ['box', s => s.won, 0]],
  ways: [
    ['archway, living room to dining room', [450, 420], [420, 540, 700]], ['archway, dining room to living room', [540, 420], [420, 440, 470]],
    ['breakfast bar, dining end to kitchen end', [780, 354], [342, 890, 950]], ['breakfast bar, kitchen end to dining end', [920, 342], [354, 740, 820]],
    ['kitchen floor, back up to the counter', [990, 420], [342, 885, 1090]], ['kitchen floor, back up to the breakfast table', [1540, 420], [350, 1310, 1406]]
  ],
  never: [
    ['living room straight up to the box', [84, 420], [224, 530, 830], [-20, 90, 829, 480]],
    ['breakfast bar or counter straight up to the tops', [854, 336], [224, 745, 1210], [700, 90, 1260, 480]], ['counter straight up to the herb shelf', [940, 342], [260, 960, 1036], [830, 90, 1260, 480]],
    ['spice shelf straight up to the pan rack', [1460, 312], [234, 1430, 1478], [1280, 90, 1510, 480]]
  ],
  jumps: { tightest: 4 }, empty: 540, detour: 20,
  picture: 'home.png',
  stripes: { red: ['#d9695a', '#f8a58c'], cream: ['#fbf0d6', '#fffdf0'] },   // the cloth that bounces from level 6 on, so nothing here may have these stripes
  boxy: ['box', 'box0'],           // moving things on sheet.png that must lean like the house does
  /* places in the picture that slope the other way on purpose */
  slopes: [],
  /* things that break where they stand, and why */
  stays: { plate: 'a cupboard stands at each end of the plate shelf' }
};
