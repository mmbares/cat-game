/* What must stay true about "The box in the window". Change this file when the level is meant to change. The floors are at 0, 290 and 520, and the top of the drop ceiling is at 200. */
const up = h => 870 - h, ONE = 290, TWO = 520, TILES = 200, down = i => s => s.moved[i] > 0;
module.exports = {
  /* the run the demo goes through, in order: name, where to be, frames to rest there */
  route: ({ on, got }) => [
    ['bench', on(up(46), 70, 116), 4], ['newspaper', got(0), 8], ['on the stand', on(up(96), 156, 188), 0], ['long ledge', on(up(220), 200, 340), 2], ['first sill', on(up(250), -34, 34), 2], ['sill next door', on(up(300), 100, 160), 2], ['sill nearer the shop', on(up(300), 210, 270), 2], ['flower box', on(up(ONE + 6), 334, 362), 8], ['1 bump the window', down(0), 24], ['into the parlor', on(up(ONE), 440, 480), 4],
    ['snow globe', got(1), 8], ['over the sofa', on(up(ONE + 40), 700, 770), 0], ['piano stool', on(up(ONE + 40), 804, 824), 4], ['piano', on(up(ONE + 84), 880, 934), 6], ['candlestick', got(2), 10], ['down again', on(up(ONE), 940, 1030), 0], ['past the piano', on(up(ONE), 800, 850), 0], ['back over the sofa', on(up(ONE + 40), 690, 750), 0], ['past the table', on(up(ONE), 500, 560), 0], ['back to the window', on(up(ONE + 24), 384, 410), 6], ['flower box again', on(up(ONE + 6), 330, 356), 4], ['sill again', on(up(300), 210, 270), 2], ['back a sill', on(up(300), 100, 160), 2], ['first window top', on(up(350), -40, 40), 2], ['ball', got(8), 8], ['a sill higher', on(up(400), -34, 34), 2], ['next door again', on(up(450), 100, 160), 2], ['high window top', on(up(500), -40, 40), 2], ['along the tops', on(up(500), -135, -90), 0], ['further along', on(up(500), -235, -185), 0], ['far window top', on(up(500), -420, -370), 0], ['flower pot', got(9), 8], ['back again', on(up(500), -235, -185), 0], ['nearly back', on(up(500), -135, -90), 0], ['back right', on(up(500), -40, 40), 2], ['top next door', on(up(550), 90, 170), 2], ['last window top', on(up(550), 200, 280), 2], ['storeroom window', on(up(TWO + 24), 380, 414), 6],
    ['chair', on(up(TWO + 40), 480, 500), 4], ['first wobbly shelf', on(up(TWO + 82), 545, 590), 0], ['second wobbly shelf', on(up(TWO + 100), 670, 720), 0], ['packing case', on(up(TWO + 122), 804, 830), 2], ['vase', got(3), 8], ['storeroom floor', on(up(TWO), 890, 930), 2], ['back window', on(up(TWO + 24), 1140, 1176), 6],
    ['top landing', on(up(510), 1220, 1254), 4], ['lower landing', on(up(280), 1200, 1344), 6], ['lantern', got(4), 8], ['low crate', on(up(44), 1250, 1300), 4], ['repair room window', on(up(44), 1140, 1176), 6],
    ['alarm clock', got(5), 8], ['drawers', on(up(100), 984, 1016), 4], ['parts cupboard', on(up(150), 916, 962), 4], ['2 first tile', down(1), 34], ['back on the cupboard', on(up(150), 916, 962), 4], ['up into the ceiling', on(up(TILES), 852, 882), 8], ['back over the hole', on(up(TILES), 940, 980), 2], ['lunch box', got(6), 10], ['over the hole again', on(up(TILES), 854, 880), 4],
    ['3 second tile', down(2), 0], ['showroom', on(up(0), 690, 766), 20], ['trunk', on(up(42), 650, 680), 4], ['teapot', got(7), 8], ['dresser', on(up(86), 590, 630), 4], ['last wobbly shelf', on(up(124), 534, 576), 0], ['box', s => s.won, 0]],
  /* things that need room around them in real life: what, from what, and how many pixels at least. 23 pixels are about a foot */
  apart: [['street bench', 'newspaper stand', 20], ['parlor table', 'parlor sofa', 69], ['tall packing case', 'packing crate', 120], ['low crate', 'repair room window sill', 46]],
  /* ways through that must always work once everything has moved: from a spot, to a floor (its height, and the part of it) */
  ways: [
    ['shop awning to the flower box', [170, up(96)], [up(ONE + 6), 330, 370]], ['parlor window, going in', [350, up(ONE + 6)], [up(ONE), 440, 500]], ['parlor window, coming out', [500, up(ONE)], [up(ONE + 6), 330, 370]], ['stand to the long ledge', [170, up(96)], [up(220), 200, 340]], ['next door to the storeroom', [240, up(550)], [up(TWO + 24), 376, 420]],
    ['back into the storeroom from the fire escape', [1210, up(280)], [up(TWO), 1100, 1128]], ['repair room window, going in', [1220, up(0)], [up(50), 1052, 1120]], ['repair room window, going out', [1080, up(50)], [up(0), 1190, 1236]],
    ['up through the first hole', [950, up(150)], [up(TILES), 850, 886]], ['back over the hole to the lunch box', [868, up(TILES)], [up(TILES), 940, 1000]], ['under the duct', [868, up(TILES)], [up(0), 690, 768]]
  ],
  /* shortcuts that must stay closed: from a spot, to a floor, while staying inside a box (x0, y0, x1, y1) */
  never: [
    ['pavement straight up to the shop awning', [216, up(0)], [up(96), 150, 190], [200, up(700), 370, up(-4)]],
    ['storeroom floor straight over the packing case', [700, up(TWO)], [up(TWO + 122), 800, 876], [650, up(740), 890, up(TWO - 4)]], ['back up from the yard to the fire escape', [1210, up(0)], [up(280), 1184, 1350], [1184, up(740), 1460, up(-4)]],
    ['repair room floor straight up through the hole', [880, up(0)], [up(TILES), 850, 1130], [824, up(290), 915, up(-4)]], ['showroom floor straight over the back of the display window', [700, up(0)], [up(30), 424, 514], [640, up(290), 770, up(-4)]], ['showroom back up into the ceiling', [700, up(0)], [up(TILES), 750, 886], [424, up(290), 770, up(-4)]]
  ],
  jumps: { tightest: 4 }, empty: 540, detour: 20,
  picture: null,          // still in plain shapes
  stripes: { red: ['#d9695a', '#f8a58c'], cream: ['#fbf0d6', '#fffdf0'] },
  boxy: ['box', 'box0'], slopes: []
};
