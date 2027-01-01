/* What must stay true about "Out the window". Change this file when the level is meant to change. Floor level is y 480, the yard is y 500. */
const up = h => 480 - h;
module.exports = {
  /* the run the demo goes through, in order: name, where to be, frames to rest there */
  route: ({ on, got, L }) => [
    ['laundry basket', on(up(26), 146, 186), 6], ['iron', got(0), 8], ['dryer', on(up(66), 418, 460), 4], ['laundry window', on(up(98), 504, 514), 14], ['soap on the shelf', got(1), 10], ['laundry window again', on(up(98), 504, 514), 8],
    ['air conditioner', on(up(60), 600, 644), 4], ['sock on the line', got(2), 2], ['planter', on(up(18), 738, 770), 24], ['wet laundry', on(up(6), 826, 860), 2], ['chair', on(up(15), 972, 996), 2], ['pitcher', got(3), 6], ['second chair', on(up(15), 1112, 1138), 4], ['ketchup', got(4), 8], ['grill', on(up(68), 1240, 1274), 6],
    ['watering can', got(5), 8], ['rain barrel', on(up(50), 1460, 1494), 4], ['greenhouse window', on(up(84), 1530, 1540), 16], ['pot on the bench', got(6), 8], ['plant stand', on(up(48), 1760, 1818), 4], ['raised bed', on(up(34), 1876, 1926), 4], ['low window', on(up(38), 1990, 2000), 12],
    ['compost bin', on(up(34), 2060, 2102), 4], ['lowest gap', on(up(78), 2122, 2160), 4], ['middle gap', on(up(114), 2162, 2196), 4], ['ball on the far side', got(8), 14], ['grass', on(up(-20), 2352, 2400), 2], ['gnome', got(9), 10], ['firewood', on(up(6), 2146, 2168), 2], ['compost bin again', on(up(34), 2060, 2102), 4],
    ['lowest gap again', on(up(78), 2122, 2160), 2], ['middle gap again', on(up(114), 2162, 2196), 2], ['top gap', on(up(149), 2108, 2138), 2], ['branch by the greenhouse', on(up(158), 2050, 2072), 4], ['high window', on(up(184), 1990, 2000), 12],
    ['hanging basket', on(up(184), 1902, 1930), 4], ['pot on the hanging shelf', got(7), 6], ['hanging shelf, far end', on(up(156), 1778, 1800), 4], ['box', s => s.won, 0]],
  /* things that need room around them in real life: what, from what, and how many pixels at least. 23 pixels are about a foot */
  apart: [
    ['air conditioner', 'outside wall of the house', 46], ['air conditioner', 'flower planter', 46], ['air conditioner', 'clothesline', 46], ['grill with its lid closed', 'outside wall of the house', 230], ['grill with its lid closed', 'glass wall of the greenhouse', 230],
    ['grill with its lid closed', 'clothesline', 230], ['side shelf of the grill', 'second patio chair', 66], ['second patio chair', 'patio table', 10], ['patio chair', 'clothesline', 46], ['compost bin', 'glass wall of the greenhouse', 40], ['wooden crate', 'rain barrel', 20], ['stack of firewood', 'compost bin', 30]
  ],
  /* ways through that must always work: from a spot, to a floor (its height, and the part of it) */
  ways: [
    ['laundry window, going out', [300, up(0)], [up(-20), 560, 760]], ['laundry window, coming back in', [900, up(-20)], [up(0), 60, 480]],
    ['near greenhouse window, going in', [1330, up(-20)], [up(0), 1560, 1880]], ['near greenhouse window, going out', [1716, up(0)], [up(-20), 1300, 1510]],
    ['low greenhouse window, going out', [1766, up(0)], [up(-20), 2020, 2330]], ['low greenhouse window, coming back in', [2300, up(-20)], [up(0), 1760, 1976]],
    ['high greenhouse window, going in', [2300, up(-20)], [up(184), 1902, 1930]], ['high greenhouse window, going out', [1916, up(184)], [up(-20), 2014, 2330]]
  ],
  /* shortcuts that must stay closed: from a spot, to a floor, while staying inside a box (x0, y0, x1, y1) */
  never: [
    ['greenhouse floor straight up to the box', [1766, up(0)], [up(192), 1636, 1732], [1546, 180, 1985, 500]], ['greenhouse floor straight up to the hanging shelf', [1766, up(0)], [up(156), 1776, 1850], [1546, 180, 1985, 500]],
    ['low window straight up to the high one, without the tree', [1995, up(38)], [up(184), 1982, 2008], [1870, 180, 2040, 520]],
    ['washer straight up to the shelf over it', [400, up(66)], [up(140), 362, 446], [28, 180, 478, 490]]
  ],
  jumps: { tightest: 4 }, empty: 540, detour: 20,
  picture: 'yard.png',
  stripes: { red: ['#d9695a', '#f8a58c'], cream: ['#fbf0d6', '#fffdf0'] },
  boxy: ['box', 'box0'],           // moving things on sheet.png that must lean like the houses do
  /* places in the picture that slope the other way on purpose: the left half of the peaked greenhouse roof, seen from the front,
     and the crown of the shade tree, where dark leaves lie every which way,
     and the round ends of the firewood */
  slopes: [[1490, 130, 1800, 262], [2036, 80, 2420, 440], [2140, 490, 2196, 510]]
};
