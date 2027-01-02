/* What must stay true about "The brick loft", the new layout for level 4. Change this file when the level is meant to change. The lower floor is y 648, upstairs is y 434. */
const up = h => 862 - h, ONE = 214, TWO = 428;
module.exports = {
  /* the run the demo goes through, in order: name, where to be, frames to rest there */
  route: ({ on, got }) => [
    ['office chair', on(up(ONE + 40), 302, 326), 4], ['desk', on(up(ONE + 75), 380, 410), 6], ['shelf over the desk', on(up(ONE + 122), 380, 406), 4], ['globe', got(0), 8], ['foot of the low vent', on(up(ONE), 440, 462), 4], ['through the low vent', on(up(ONE), 598, 612), 6],
    ['rim of the bathtub', on(up(ONE + 48), 640, 700), 4], ['soap', got(1), 6], ['mug', got(2), 6], ['lower shelf', on(up(ONE + 102), 800, 846), 4], ['upper shelf', on(up(ONE + 134), 820, 856), 6], ['in the high vent', on(up(ONE + 148), 900, 940), 0], ['cabinet over the fridge', on(up(ONE + 140), 996, 1018), 4], ['jar', got(3), 6],
    ['teapot', got(4), 6], ['kitchen floor', on(up(ONE), 1200, 1222), 4], ['leather chair', on(up(ONE + 36), 1326, 1356), 4], ['vase', got(5), 8], ['foot of the third curtain', on(up(ONE), 1446, 1460), 6], ['on the curtain', s => s.climb === 2, 4], ['up the curtain', s => s.climb === 2 && s.y < up(TWO + 92), 6], ['on the curtain rod', on(up(ONE + 336), 1440, 1480), 6], ['toy mouse', got(9), 10], ['along the rod', on(up(ONE + 336), 1214, 1226), 4], ['bedroom loft', on(up(TWO), 1140, 1188), 8],
    ['bed', on(up(TWO + 42), 1020, 1070), 6], ['side table', on(up(TWO + 40), 948, 970), 4], ['bottom shelf', on(up(TWO + 40), 860, 892), 4], ['middle shelf', on(up(TWO + 80), 840, 878), 4], ['globe on the shelf', got(6), 6], ['high shelf', on(up(TWO + 122), 830, 862), 8], ['over the box', on(up(TWO + 160), 690, 730), 0], ['top of the shelf wall', on(up(TWO + 160), 500, 570), 6], ['upper cubby', on(up(TWO + 120), 430, 458), 4], ['open cubby', on(up(TWO + 80), 394, 422), 4], ['nightstand', on(up(TWO + 40), 390, 418), 4], ['glass of water', got(7), 8],
    ['shoe bench', on(up(TWO + 30), 196, 228), 4], ['shelf by the door', on(up(TWO + 72), 196, 224), 4], ['plant by the door', got(8), 8], ['over the bed', on(up(TWO + 40), 470, 520), 4], ['past the bed', on(up(TWO), 550, 578), 4], ['through the last vent', on(up(TWO), 678, 696), 4], ['box', s => s.won, 0]],
  /* things that need room around them in real life: what, from what, and how many pixels at least. 23 pixels are about a foot */
  apart: [['rim of the bathtub', 'bathroom vanity', 15], ['bathroom vanity', 'lid of the toilet', 15], ['cabinet over the fridge', 'kitchen island', 20], ['leather chair', 'coffee table', 20], ['coffee table', 'seat of the sofa', 20]],
  /* ways through that must always work: from a spot, to a floor (its height, and the part of it) */
  ways: [
    ['low vent, office to bathroom', [440, up(ONE)], [up(ONE), 598, 618]], ['low vent, bathroom to office', [606, up(ONE)], [up(ONE), 420, 470]],
    ['high vent, bathroom to kitchen', [838, up(ONE + 134)], [up(ONE + 140), 986, 1036]], ['kitchen floor back up to the vent', [1180, up(ONE)], [up(ONE + 140), 986, 1036]], ['high vent, kitchen to bathroom', [1006, up(ONE + 140)], [up(ONE + 102), 798, 850]],
    ['up the curtain to the loft', [1262, up(ONE)], [up(TWO), 1130, 1198]], ['from the sofa up the last curtain to the rod', [1520, up(ONE + 36)], [up(ONE + 336), 1500, 1574]], ['along the rod to the loft', [1540, up(ONE + 336)], [up(TWO), 1130, 1198]], ['down from the loft', [1180, up(TWO)], [up(ONE), 1210, 1300]],
    ['high vent, bedroom to the shelf wall', [844, up(TWO + 122)], [up(TWO + 160), 500, 590]], ['high vent, shelf wall to bedroom', [560, up(TWO + 160)], [up(TWO + 122), 826, 868]],
    ['loft floor up the ladder shelf to the vent', [880, up(TWO)], [up(TWO + 160), 700, 800]],
    ['guest room floor up the shelves to the vent', [400, up(TWO)], [up(TWO + 160), 500, 590]],
    ["last vent, guest room to closet", [560, up(TWO)], [up(TWO), 676, 700]], ["last vent, closet to guest room", [688, up(TWO)], [up(TWO), 546, 590]]
  ],
  /* shortcuts that must stay closed: from a spot, to a floor, while staying inside a box (x0, y0, x1, y1) */
  never: [
    ['bathroom floor straight up to the high vent', [606, up(ONE)], [up(ONE + 148), 866, 976], [590, up(404), 675, up(ONE - 2)]],
    ['kitchen to the loft without the curtain', [1160, up(ONE)], [up(TWO), 812, 1198], [976, up(618), 1225, up(ONE - 2)]]
  ],
  /* jumps off the curtain that have to work from most heights */
  easy: [['from the curtain to the loft', 0, -1, s => s.on >= 0 && s.y === up(TWO), .4], ['from the second curtain to the first', 1, -1, s => s.climb === 0, .3]],
  jumps: { tightest: 4 }, empty: 540, detour: 20,
  picture: null,
  stripes: { red: ['#d9695a', '#f8a58c'], cream: ['#fbf0d6', '#fffdf0'] },   // the cloth that bounces from level 6 on, so no curtain or bedding here may have these stripes
  boxy: ['box', 'box0']
};
