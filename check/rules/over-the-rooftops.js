/* What must stay true about "Over the rooftops". Change this file when the level is meant to change; check.js itself fits any level. */
module.exports = {
  /* the run the demo goes through, in order: name, where to be, frames to rest there */
  route: ({ on, got, L }) => [['bench mug',got(0),8],['footstool',on(910,282,316),4],['chair seat',on(877,336,376),4],['chair back',on(828,336,372),4],['shelf vase',got(1),10],['mantel clock',got(2),16],['floor',on(936,240,600),2],['low window',on(886,716,744),14],
 ['crate',on(904,802,906),2],['second crate',on(848,790,838),4],['top crate',on(792,792,832),4],['pipe',s=>s.climb===0,4],['pipe top',s=>s.climb===0&&s.y<=646,2],['AC pot',got(10),12],['pipe again',s=>s.climb===0,2],['pipe top',s=>s.climb===0&&s.y<=646,2],['lamp',on(700,849,863),12],['bird house',on(690,948,972),12],['awning, kitchen window',on(610,1130,1200),12],
 ['counter teapot',got(4),6],['kitchen shelf mug',got(5),8],['fridge vase',got(6),10],['pan rack',on(492,1612,1652),6],['dresser',on(480,1682,1760),6],['rope',s=>s.climb===1,2],['roof B',on(356,1750,1824),14],
 ['parasol, tank pot',got(12),12],['line',s=>s.on>=0&&L.plats[s.on].rope,4],['bedroom ledge',on(426,730,770),8],['bedroom sill',on(426,660,676),6],['past the hole',on(576,420,548),2],['bed, shelf globe',got(7),12],['bookcase clock',got(8),10],['wardrobe vase',got(9),8],['rope 2',s=>s.climb===3,2],['roof A',on(232,186,250),12],['small chimney',on(186,304,348),8],['box',s=>s.won,0]],
  /* ways through that must always work: from a spot, to a floor (its height, and the part of it) */
  ways: [
    ['living room window, going out', [600, 936], [886, 716, 744]], ['living room window, coming back in', [770, 956], [936, 300, 660]],
    ['kitchen alley window, going in', [1150, 610], [610, 1212, 1390]], ['kitchen alley window, going out', [1260, 698], [610, 1130, 1160]],
    ['kitchen far window, going out', [1780, 698], [642, 1890, 1960]], ['kitchen far window, coming back in', [1930, 642], [698, 1560, 1830]],
    ['kitchen skylight, going up', [1740, 480], [356, 1750, 1880]], ['kitchen skylight, dropping in', [1780, 356], [698, 1460, 1830]],
    ['bedroom window, coming in', [752, 426], [576, 420, 548]], ['bedroom window, going out', [500, 576], [426, 730, 776]],
    ['bedroom skylight, going up', [120, 360], [232, 186, 260]], ['bedroom skylight, dropping in', [204, 232], [360, 102, 192]],
    ['hole in the bedroom floor, dropping down', [500, 576], [759, 540, 680]], ['far right pavement, back up by the fish stall', [1920, 956], [642, 1830, 1970]]
  ],
  /* shortcuts that must stay closed: from a spot, to a floor, while staying inside a box (x0, y0, x1, y1) */
  never: [
    ['living room floor straight up to the loft', [100, 936], [759, 540, 690], [-96, 610, 684, 1024]],
    ['alley through the fish shop to the far right', [1100, 956], [956, 1893, 2096], [730, 690, 2112, 1024]], ['far right through the fish shop to the alley', [1920, 956], [956, 737, 1143], [730, 690, 2112, 1024]],
    ['alley straight up to the bedroom window', [734, 886], [426, 722, 776], [722, 0, 1149, 1024]],
    ['kitchen roof straight to the top roof', [1760, 356], [232, 600, 740], [731, -50, 1900, 700]]
  ],
  /* limits */
  jumps: { tightest: 4 },          // on the main route, how many sixtieths of a second you have to press jump
  empty: 540,                      // longest stretch of floor with nothing to do, in pixels (3 seconds of running)
  detour: 20,                      // longest time in seconds to get back to where you fell from
  picture: 'town.png',
  stripes: { red: ['#d9695a', '#f8a58c'], cream: ['#fbf0d6', '#fffdf0'] },   // the cloth that bounces, and nothing else, has these stripes
  boxy: ['box', 'box0', 'plank'],  // moving things on sheet.png that must lean like the houses do
  /* places in the picture that slope the other way on purpose: the lantern, washing line, hammock cloth, and joins that only look sloped */
  slopes: [[830, 700, 885, 800], [760, 330, 1160, 500], [1530, 280, 1640, 330], [560, 575, 700, 600], [780, 840, 960, 980]]
};
