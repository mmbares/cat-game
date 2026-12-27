/* Draws a level in plain shapes, straight from its data, so a new level can be played before anything is painted. This version knows a house
   with two floors, stairs and things to climb. Same viewing direction as the finished art: depth runs up and to the left, 3 across for every 1 up.
   The cat walks halfway back, so paint() makes two pictures: flat goes behind the cat, and front has the near halves of everything solid,
   which go over it. That is what keeps the cat from showing through a wall, a gate or a stair it stands beside. */
const BLOCKS = (() => {
  const K = '#16222c', C = { sky: '#6aaaba', far: '#82bcc7', fence: '#7db4b3', slat: '#6ca3a5', grass: '#8dba8b', soil: '#4d7466', earth: '#17333c', room: '#4d7366', floor: '#86a19b', glass: '#8fc3c3', bar: '#abd6d2', slab: '#2b4750', cut: '#2b4750', out: '#456b74', inner: '#5c8388', top: '#f3f2df', face: '#a8bdb1', side: '#7a958d', back: '#93aaa0', leaf: '#6f9a78', leafD: '#557f66', lit: '#ffd98c', frame: '#eef3ea', pane: '#a9d5d3', brick: '#b58d7b', mortar: '#cfae9e', brickD: '#8f6b60', stone: '#b9c2b4', stoneD: '#99a698' };
  let g, ox;
  const rect = (x0, y0, x1, y1, c) => { g.fillStyle = c; g.fillRect(x0 - ox, y0, x1 - x0, y1 - y0); };
  const line = (x0, y0, x1, y1, c = K, w = 1) => { g.fillStyle = c; const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0)) || 1; for (let i = 0; i <= n; i++) g.fillRect(Math.round(x0 + (x1 - x0) * i / n) - ox, Math.round(y0 + (y1 - y0) * i / n), w, w); };
  const bar = (x0, y0, x1, y1, c = C.face, w = 3) => { for (const d of [[-1, 0], [1, 0], [0, -1], [0, 1]]) line(x0 + d[0], y0 + d[1], x1 + d[0], y1 + d[1], K, w); line(x0, y0, x1, y1, c, w); };
  /* four corners, filled row by row so the edges stay sharp */
  const quad = (p, c, edge = true) => { const ys = p.map(q => q[1]); g.fillStyle = c; for (let y = Math.min(...ys); y <= Math.max(...ys); y++) { const xs = []; p.forEach((a, i) => { const b = p[(i + 1) % 4]; if (a[1] === b[1]) { if (a[1] === y) xs.push(a[0], b[0]); } else if ((y - a[1]) * (y - b[1]) <= 0) xs.push(a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1])); }); if (xs.length) { const x = Math.round(Math.min(...xs)); g.fillRect(x - ox, y, Math.round(Math.max(...xs)) - x + 1, 1); } } if (edge) p.forEach((a, i) => { const b = p[(i + 1) % 4]; line(a[0], a[1], b[0], b[1]); }); };
  const ell = (cx, cy, a, b, c, edge = K) => { if (edge) ell(cx, cy, a + 1, b + 1, edge, null); g.fillStyle = c; for (let y = -Math.floor(b); y <= Math.floor(b); y++) { const w = Math.round(a * Math.sqrt(1 - (y / (b + .3)) ** 2)); g.fillRect(Math.round(cx - w) - ox, Math.round(cy + y), w * 2, 1); } };
  /* a plain box: y0 is the top the cat stands on, d how deep it is */
  const box = (x0, y0, x1, y1, d = 30, c = C.face) => { const b = Math.round(d / 6), a = b * 3; quad([[x0 - a, y0 - b], [x0 + a, y0 + b], [x0 + a, y1 + b], [x0 - a, y1 - b]], C.side); rect(x0 + a, y0 + b, x1 + a, y1 + b, c); quad([[x0 + a, y0 + b], [x1 + a, y0 + b], [x1 + a, y1 + b], [x0 + a, y1 + b]], c); quad([[x0 - a, y0 - b], [x1 - a, y0 - b], [x1 + a, y0 + b], [x0 + a, y0 + b]], C.top); };
  const soft = (x0, y0, x1, y1, a = .07) => { rect(x0, y0, x1, y1, `rgba(255,255,255,${a})`); for (const q of [[x0, y0, x1, y0], [x0, y1, x1, y1], [x0, y0, x0, y1], [x1, y0, x1, y1]]) line(...q, 'rgba(255,255,255,.2)'); };
  /* a top on four legs */
  const legs = (p, base, d = 30, thick = 7) => { const a = Math.round(d / 6) * 3; for (const x of [p.x0 - a + 2, p.x1 - a - 5]) { rect(x, p.y + 4, x + 4, base - 6, C.side); for (const e of [x, x + 4]) line(e, p.y + 4, e, base - 6); } for (const x of [p.x0 + a, p.x1 + a - 5]) { rect(x, p.y + 6, x + 5, base + 4, C.face); for (const e of [x, x + 5]) line(e, p.y + 6, e, base + 4); line(x, base + 4, x + 5, base + 4); } box(p.x0, p.y, p.x1, p.y + thick, d); };
  const pots = (xs, y, h = 9, c = '#8fa89f') => { for (const x of xs) { rect(x - 1, y - h - 1, x + 9, y + 1, K); rect(x, y - h, x + 8, y, c); rect(x - 1, y - h, x + 9, y - h + 2, '#b9cbc1'); } };
  const seedlings = (x0, x1, y) => { rect(x0, y - 3, x1, y, '#5d776f'); for (let x = x0 + 3; x < x1 - 2; x += 7) { line(x, y - 9, x, y - 4, C.leafD); rect(x - 2, y - 10, x + 3, y - 8, '#8fbb8d'); } };
  const CLOTH = '#c98f9f', FOLD = '#a96f83', HEM = '#e3b7c0', WOOD = '#94a99e';
  const LOOK = {
    legs: (p, b) => legs(p, b, 24, 6),
    gbench: (p, b) => { const a = p.x0 - 14, c = p.x1 - 12; for (const x of [a + 3, c - 6]) bar(x, p.y - 28, x, p.y + 2, C.back, 3); for (const h of [30, 18]) box(p.x0 - 10, p.y - h, p.x1 - 10, p.y - h + 8, 6, C.back); legs(p, b, 24, 5); },
    sofa: (p, b) => { box(p.x0 - 6, p.y, p.x1 + 2, b - 6, 12, C.back); box(762, up(50), 776, b, 30); box(686, up(35), 763, b, 30); line(739, up(35) + 5, 739, b - 8, C.side); box(672, up(50), 686, b, 30); },
    counter: (p, b) => { box(p.x0, p.y + 6, p.x1, b, 30); box(p.x0 - 3, p.y, p.x1 + 3, p.y + 7, 32, C.top); const x = p.x0 + 62; quad([[x - 12, p.y - 3], [x + 14, p.y - 3], [x + 24, p.y + 2], [x - 2, p.y + 2]], '#8fa89f'); bar(x - 4, p.y - 15, x - 4, p.y - 5, '#dfe7dc', 2); bar(x - 4, p.y - 15, x + 5, p.y - 12, '#dfe7dc', 2);
      rect(p.x0 + 19, p.y + 20, p.x0 + 55, b - 3, '#33505a'); rect(p.x0 + 23, p.y + 29, p.x0 + 51, b - 11, '#6d8a88'); rect(p.x0 + 23, p.y + 23, p.x0 + 51, p.y + 25, '#dfe7dc'); for (const q of [p.x0 + 61, p.x0 + 91]) { rect(q, p.y + 20, q + 26, b - 3, '#b9cbc1'); rect(q + 21, p.y + 36, q + 23, p.y + 43, '#5d776f'); } },
    wallbox: p => { box(p.x0, p.y, p.x1, p.y + 15, 16, C.brick); quad([[p.x0 - 2, p.y - 1], [p.x1 - 7, p.y - 1], [p.x1 + 2, p.y + 2], [p.x0 + 7, p.y + 2]], C.soil, false); },
    drawers: (p, b) => { box(p.x0, p.y, p.x1, b, 24); for (const y of [11, 27]) { rect(p.x0 + 16, p.y + y, p.x1 + 8, p.y + y + 12, '#b9cbc1'); rect((p.x0 + p.x1) / 2 + 7, p.y + y + 5, (p.x0 + p.x1) / 2 + 17, p.y + y + 7, '#5d776f'); } },
    planter: (p, b) => { box(p.x0, p.y, p.x1, b, 24, C.brick); quad([[p.x0 - 7, p.y - 2], [p.x1 - 9, p.y - 2], [p.x1 + 7, p.y + 3], [p.x0 + 9, p.y + 3]], C.soil, false); for (const [x, h, r] of [[4, 8, 7], [17, 11, 8], [29, 7, 6]]) { ell(p.x0 + x, p.y - h, r, r - 1, C.leafD); ell(p.x0 + x - 2, p.y - h - 2, r - 3, r - 4, C.leaf, null); } },
    deck: (p, b) => { box(p.x0, p.y, p.x1, b, 60, C.back); for (let y = -6; y < 10; y += 4) line(p.x0 + y * 3, p.y + y, p.x1 + y * 3, p.y + y, '#c9d2c4'); },
    proof: p => { box(p.x0, p.y, p.x1, p.y + 14, 60, C.out); quad([[p.x0 - 30, p.y - 10], [p.x1 - 30, p.y - 10], [p.x1 + 30, p.y + 10], [p.x0 + 30, p.y + 10]], C.inner); for (const y of [-4, 3]) line(p.x0 + y * 3 + 1, p.y + y, p.x1 + y * 3 - 1, p.y + y, '#507a80'); },
    doors: (p, b) => { box(p.x0, p.y, p.x1, b, 28); const m = (p.x0 + p.x1) / 2 + 14; for (const [a, c] of [[p.x0 + 19, m - 3], [m + 3, p.x1 + 9]]) rect(a, p.y + 13, c, b - 8, '#b9cbc1'); for (const x of [m - 9, m + 6]) rect(x, p.y + (b - p.y) / 2, x + 3, p.y + (b - p.y) / 2 + 7, '#5d776f'); },
    china: (p, b) => { box(p.x0, p.y, p.x1, b, 28); const a = p.x0 + 18, c = p.x1 + 9; rect(a, p.y + 10, c, p.y + 58, '#33505a'); for (const y of [32, 55]) { rect(a, p.y + y, c, p.y + y + 2, C.face); for (const x of [10, 26, 42]) ell(a + x, p.y + y - 7, 5, 5, '#dfe7dc'); } rect(a, p.y + 68, c, b - 4, '#b9cbc1'); rect((a + c >> 1) - 1, p.y + 68, (a + c >> 1) + 1, b - 4, C.side); },
    chairL: (p, b) => { box(p.x0, p.y - 40, p.x0 + 5, p.y, 20, C.back); legs(p, b, 24, 6); }, chairR: (p, b) => { box(p.x1 - 5, p.y - 40, p.x1, p.y, 20, C.back); legs(p, b, 24, 6); },
    /* only the two back posts, the beds and the ladder. The ladder is what the cat climbs, so it stands at x0 + 16 to x0 + 42 */
    bunk: (p, b) => { const post = (x, d) => { rect(x - 1, p.y + d / 3, x + 5, b + d / 3, K); rect(x, p.y + d / 3, x + 4, b + d / 3 - 1, WOOD); }; post(p.x0 - 13, -12); post(p.x1 - 16, -12); box(p.x0, b - 32, p.x1, b - 14, 30, '#9fc0bd'); box(p.x0, p.y, p.x1, p.y + 14, 30, WOOD); quad([[p.x0 + 4, p.y - 3], [p.x1 - 12, p.y - 3], [p.x1 + 6, p.y + 3], [p.x0 + 22, p.y + 3]], '#9fc0bd', false); post(p.x0 + 12, 15); post(p.x1 + 11, 15); post(p.x0 + 42, 15); for (let y = p.y + 24; y < b; y += 16) { rect(p.x0 + 16, y, p.x0 + 42, y + 5, K); rect(p.x0 + 16, y + 1, p.x0 + 42, y + 4, WOOD); } },
    bookcase: (p, b) => { box(p.x0, p.y, p.x1, b, 24); for (const [y0, y1] of [[10, 34], [40, 64], [70, 92], [98, 122]]) for (const [a, c] of [[p.x0 + 17, p.x1 + 7]]) { rect(a, p.y + y0, c, p.y + y1, '#33505a'); let x = a + 2, i = (a + y0) % 5; while (x < c - (y0 < 20 ? 8 : 16)) { const w = 4 + (i * 3) % 4, h = 15 + (i * 5) % 7; rect(x, p.y + y1 - h, x + w, p.y + y1, ['#7fa0a8', '#c9d8cd', '#b58d7b', '#8fb08c', '#dfe7dc'][i++ % 5]); x += w + 1; } } },
    headboard: (p, b) => box(p.x0, p.y, p.x1, b, 30, WOOD), footboard: (p, b) => box(p.x0, p.y, p.x1, b, 30, WOOD),
    bed: (p, b) => { box(p.x0, p.y + 24, p.x1, b - 8, 30, WOOD); box(p.x0, p.y, p.x1, p.y + 25, 30, '#9fc0bd'); quad([[p.x1 - 46, p.y - 5], [p.x1 - 18, p.y - 5], [p.x1 + 10, p.y + 4], [p.x1 - 18, p.y + 4]], '#fffdf0'); line(p.x1 - 62, p.y - 5, p.x1 - 32, p.y + 5, '#7f998f'); line(p.x1 - 32, p.y + 5, p.x1 - 32, p.y + 29, '#7f998f'); },
    shelf: p => { let x = p.x0 + 24; for (const [w, h, c] of [[5, 17, '#7fa0a8'], [6, 14, '#c9d8cd'], [4, 18, '#b58d7b'], [7, 15, '#8fb08c'], [5, 17, '#dfe7dc']]) { rect(x + 9, p.y - h - 3, x + w + 11, p.y - 2, K); rect(x + 10, p.y - h - 2, x + w + 10, p.y - 2, c); x += w + 1; } box(p.x0, p.y, p.x1, p.y + 5, 22); },
    wardrobe: (p, b) => { box(p.x0, p.y, p.x1, b, 30); const m = (p.x0 + p.x1) / 2 + 15; for (const [a, c] of [[p.x0 + 21, m - 3], [m + 3, p.x1 + 9]]) { rect(a, p.y + 14, c, b - 24, '#b9cbc1'); for (const q of [[a, p.y + 14, c, p.y + 14], [a, b - 24, c, b - 24], [a, p.y + 14, a, b - 24], [c, p.y + 14, c, b - 24]]) line(...q, '#7f998f'); } line(p.x0 + 15, b - 17, p.x1 + 15, b - 17, '#7f998f'); for (const x of [m - 9, m + 6]) rect(x, p.y + 78, x + 3, p.y + 84, '#5d776f'); },
  };
  /* a gate runs from the back of the stairs to the front. part 0 is its far half, 1 its near half */
  const gate = (p, b, part) => { const m = (p.x0 + p.x1) / 2, at = k => [m - 18 + k * 6, -6 + k * 2]; for (let k = part ? 3 : 0; k <= (part ? 6 : 3); k++) { const [x, d] = at(k), w = k % 6 ? 1 : 2; rect(x - w, p.y + d, x + w + 1, b + d, K); rect(x - w + 1, p.y + d, x + w, b + d, '#fffdf0'); } for (const y of [p.y, b - 7]) { const [x0, d0] = at(part ? 3 : 0), [x1, d1] = at(part ? 6 : 3); for (let k = -1; k < 5; k++) line(x0 - 1, y + d0 + k, x1 + 1, y + d1 + k, k < 0 || k > 3 ? K : '#fffdf0'); } };
  const near = (x0, y0, x1, y1) => { quad([[x0, y0 + 1], [x0 + 15, y0 + 5], [x0 + 15, y1 + 5], [x0, y1]], C.side); quad([[x0 + 15, y0 + 5], [x1 + 15, y0 + 5], [x1 + 15, y1 + 5], [x0 + 15, y1 + 5]], C.face); };
  /* things to climb that are not also a place to stand */
  const CLIMB = {
    /* a curtain drawn back to one side of the window in the side wall. It runs along that wall, so it slants like the wall does, and so does its rod */
    curtain: c => { const col = (d, y0, y1, k) => rect(c.x + 17 + d, y0 + Math.round(d / 3), c.x + 18 + d, y1 + Math.round(d / 3), k), y0 = up(HEAD + 13), y1 = c.y1 + 1; for (let d = -30; d <= 28; d++) { col(d, y0 - 5, y0, K); col(d, y0 - 4, y0 - 1, C.top); }
      for (let d = -28; d <= 3; d++) { col(d, y0, y1, K); if (d === -28 || d === 3) continue; col(d, y0, y1 - 1, [CLOTH, CLOTH, CLOTH, FOLD, FOLD, CLOTH, HEM][(d + 28) % 7]); col(d, y1 - 8, y1 - 6, HEM); } },
    /* a ladder that leans on the wall, with blankets folded over some of its rungs */
    ladder: c => { const y0 = c.y0 - 12, y1 = c.y1 - 3, side = x => { rect(x - 3, y0, x + 3, y1, K); rect(x - 2, y0 + 1, x + 2, y1 - 1, WOOD); }; for (let y = y0 + 10, i = 0; y < y1 - 8; y += 19, i++) { rect(c.x - 12, y, c.x + 12, y + 5, K); rect(c.x - 12, y + 1, c.x + 12, y + 4, WOOD); }
      side(c.x - 13); side(c.x + 13); for (const [n, h, k, f] of [[1, 34, '#7fa0a8', '#c9d8cd'], [5, 36, '#c9b27c', '#a58c63']]) { const y = y0 + 9 + n * 19; rect(c.x - 11, y - 1, c.x + 11, y + h + 1, K); rect(c.x - 10, y, c.x + 10, y + h, k); for (const q of [h - 11, h - 7]) rect(c.x - 10, y + q, c.x + 10, y + q + 2, f); for (let x = -9; x < 10; x += 4) rect(c.x + x, y + h, c.x + x + 2, y + h + 4, f); } },
    /* ivy on a trellis, growing out of a planter that is screwed to the wall */
    ivy: c => { const y0 = c.y0 - 12, y1 = c.y1 + 1, w = 15; for (const x of [-w, -w / 3, w / 3, w]) { rect(c.x + Math.round(x) - 2, y0, c.x + Math.round(x) + 2, y1, K); rect(c.x + Math.round(x) - 1, y0 + 1, c.x + Math.round(x) + 1, y1, WOOD); } for (let y = y0 + 6; y < y1 - 4; y += 15) { rect(c.x - w - 3, y - 1, c.x + w + 3, y + 3, K); rect(c.x - w - 2, y, c.x + w + 2, y + 2, WOOD); }
      for (let y = y1 - 5, i = 0; y > y0 + 8; y -= 5, i++) { const x = c.x + Math.round(Math.sin(i * .9) * 11), r = i % 3 ? 5 : 6; ell(x, y, r, r - 1, C.leafD); ell(x - 1, y - 1, r - 2, r - 3, C.leaf, null); if (i % 2) { const q = c.x + Math.round(Math.sin(i * .9 + 2.6) * 12); ell(q, y + 1, 4, 3, C.leafD); ell(q - 1, y, 2, 1, C.leaf, null); } } }
  };
  const pipe = (c, y0, y1) => { rect(c.x - 5, y0, c.x + 5, y1, K); rect(c.x - 4, y0, c.x + 4, y1, C.face); rect(c.x - 4, y0, c.x - 2, y1, C.top); for (let y = y0 + 22; y < y1 - 12; y += 52) { rect(c.x - 8, y, c.x + 8, y + 7, K); rect(c.x - 7, y + 1, c.x + 7, y + 6, C.side); } };
  const layer = L => { const cv = document.createElement('canvas'); cv.width = L.w - L.left; cv.height = L.h; g = cv.getContext('2d'); ox = L.left; return cv; };
  /* how far the house goes on behind the rooms we see: 180 to the side is 60 up. There is a music room and more back there */
  const DEEP = 180, RISE = 62, EAVE = TOP + 20;
  function paint(L) {
    const G = up(-20), F = up(0), T = up(TOP), u = up(U), FOOT = GATE + 10, TREAD = 22, STEP = 15, N = 7, TURN = FOOT + N * TREAD, LAND = 120, flat = layer(L);
    const far = G - 10 - DEEP / 3 - 6;          // where the lawn ends, behind the house
    rect(L.left, 0, L.w, L.h, C.sky); for (const [x, y, a] of [[-90, 70, 50], [60, 44, 40], [2120, 30, 50]]) ell(x, y, a, 11, C.far, null);
    for (let x = L.left; x < L.w; x += 12) { rect(x, far - 44, x + 11, far + 2, C.fence); rect(x + 11, far - 44, x + 12, far + 2, C.slat); } rect(L.left, far - 46, L.w, far - 43, C.slat);
    rect(L.left, far, L.w, G + 10, C.grass); line(L.left, far, L.w, far, C.leafD); for (let x = L.left + 7, i = 0; x < L.w; x += 9, i++) { const y = far + 5 + (i * 37) % (G - far); rect(x, y, x + 5, y + 1, C.leaf); }
    rect(L.left, G + 10, L.w, G + 24, C.soil); line(L.left, G + 10, L.w, G + 10); rect(L.left, G + 24, L.w, L.h, C.earth);
    const trees = (from, n) => { for (let i = from; i < from + n; i++) { const x = -112 - i * 37, y0 = up(250) + (i % 2) * 26; if (x < L.left - 40) break; for (let y = y0; y < G + 7; y++) { const q = y - y0, a = Math.round(Math.min(23, 2 + q * .2) + (q % 13) * .42 - 2); if (a < 1) continue; rect(x - a - 1, y, x + a + 1, y + 1, K); rect(x - a, y, x + a, y + 1, C.leafD); rect(x - a, y, x - Math.round(a * .35), y + 1, '#486f5a'); if (q % 13 < 2) rect(x - Math.round(a * .2), y, x + a - 2, y + 1, C.leaf); } } }; trees(0, 9);
    /* a piece of a wall that faces left. d0 and d1 are how far back it starts and ends: 30 is the front of the rooms, -30 their back wall, -30 - DEEP the back of the house */
    const slab = (x, d0, d1, h1, h0, c, e = true) => { const a = Math.round(d0 / 3), b = Math.round(d1 / 3); quad([[x + d0, up(h1) + a], [x + d1, up(h1) + b], [x + d1, up(h0) + b], [x + d0, up(h0) + a]], c, e); };
    /* the side of the house, all the way back, with the windows of the rooms behind */
    slab(OUT, -30 - DEEP, 30, EAVE, -20, C.out); { const e = up(EAVE), m = [OUT - DEEP / 2, e - DEEP / 6 - RISE], a = [OUT - 30 - DEEP, e - 10 - DEEP / 3], b = [OUT + 30, e + 10]; quad([a, m, b, b], C.out); }
    for (let h = 8; h < EAVE; h += 16) line(OUT - 29 - DEEP, up(h) - 10 - DEEP / 3, OUT + 29, up(h) + 10, 'rgba(255,255,255,.07)'); line(OUT - 29 - DEEP, up(-8) - 10 - DEEP / 3, OUT + 29, up(-8) + 10, '#365863');
    /* the windows in the side of the house, all the same size and height. open: 0 is shut, 1 has its top half pulled down, 2 its bottom half pushed up. The nearest one is cut through by the front of the picture */
    const sashes = (d0, d1, h, open, from = d0 - 4) => { const end = d1 < 30 ? d1 + 4 : 30, m = (d0 + d1) / 2, part = (a, b, h1, h0, c) => { a = Math.max(a, from); if (b > a) slab(OUT, a, b, h + h1, h + h0, c, false); }; part(d0 - 5, end + (d1 < 30 ? 1 : 0), HEAD + 6, SILL - 6, K); part(d0 - 4, end, HEAD + 5, SILL - 5, C.frame);
      for (const [h1, h0, lit] of [[HEAD, RAIL + 2, open === 1], [RAIL - 2, SILL, open === 2]]) { part(d0 - 1, Math.min(d1 + 1, 30), h1 + 1, h0 - 1, K); part(d0, d1, h1, h0, lit ? C.lit : C.pane); if (!lit) part(m - 1, m + 1, h1, h0, C.frame); } };
    for (const h of [0, U]) { sashes(-193, -142, h, 0); sashes(-107, -56, h, 0); sashes(-21, 30, h, h ? 2 : 1); }
    slab(OUT, -107, -79, EAVE + 36, EAVE + 2, C.frame); slab(OUT, -103, -83, EAVE + 32, EAVE + 6, C.pane);
    /* back walls and floors. a room goes from one wall to the next */
    const room = (x0, x1, h1, h0, c, end = x1 - 30) => { const a = x0 + 18, b = x1 - 30, y = up(h0); rect(a, up(h1) - 10, b, y - 10, c); rect(a, y - 116, b, y - 112, 'rgba(255,255,255,.10)'); rect(a, y - 10, a + 60, y + 10, C.floor); quad([[a, y - 10], [end, y - 10], [end + 60, y + 10], [a + 60, y + 10]], C.floor, false); line(a, y - 10, end, y - 10); };
    room(OUT, DINE, TOP, U, '#536a80'); room(DINE, MID, TOP, U, '#6b7f62'); room(OUT, DINE, U - 20, 0, C.room); room(DINE, MID, U - 20, 0, '#6d6a80'); room(MID, HALL, U - 20, 0, '#7b7f6c'); rect(HALL + 18, T - 10, END - 30, F, '#3f6d74'); rect(MID + 18, T - 10, HALL + 18, u, '#3f6d74'); rect(HALL + 18, up(U - 20) - 10, GATE - 34, u, C.slab);
    room(HALL, END, 100, 0, '#3f6d74'); room(MID, END, TOP, U, '#3f6d74', FOOT - 30); line(FOOT - 30, u - 10, FOOT + 30, u + 10);
    /* rugs */
    const rug = (x, y, a) => ell(x, y, a, 7, 'rgba(255,255,255,.14)', 'rgba(255,255,255,.2)'); rug(710, F + 2, 130); rug(480, u + 1, 90); rug(1880, F + 1, 40); rug(1268, F + 1, 130); rug(1268, u + 1, 110);
    /* doors in the back walls: the house goes on behind them */
    const door = (x, h) => { const y0 = up(h + 150) - 9, y1 = up(h) - 10; rect(x - 5, y0 - 5, x + 61, y1, K); rect(x - 4, y0 - 4, x + 60, y1, '#93aaa0'); rect(x, y0, x + 56, y1, '#5d7f80'); for (const [q, r] of [[9, 62], [76, 136]]) for (const w of [x + 8, x + 31]) { rect(w, y0 + q, w + 17, y0 + r, '#6f9091'); rect(w, y0 + q, w + 17, y0 + q + 1, '#476667'); } rect(x + 48, y0 + 72, x + 52, y0 + 76, C.lit); };
    door(1844, 0); door(1570, U); door(1740, U);
    for (const [px, h] of [[1666, U + 126], [1158, 160]]) { const y = up(h); for (const x of [px, px + 34]) { rect(x - 1, y - 1, x + 23, y + 29, K); rect(x, y, x + 22, y + 28, C.back); rect(x + 3, y + 3, x + 19, y + 25, '#dfe7dc'); ell(x + 11, y + 12, 4, 5, '#7f998f', null); rect(x + 5, y + 19, x + 17, y + 25, '#7f998f'); } }
    /* a wide doorway to the room behind. The room is duller, so it reads as further away */
    const behind = (x0, x1, h1, h0, c, inside) => { const y0 = up(h1) - 10, y1 = up(h0) - 10; rect(x0 - 5, y0 - 5, x1 + 5, y1, K); rect(x0 - 4, y0 - 4, x1 + 4, y1, '#93aaa0'); rect(x0, y0, x1, y1, c); quad([[x0 - 28, y1 - 16], [x1, y1 - 16], [x1, y1], [x0, y1]].map(([x, y]) => [Math.max(x0, x), y]), '#5f7a76', false); line(x0, y1 - 16, x1, y1 - 16, '#2b4750'); inside(y0, y1); };
    behind(514, 606, 160, 0, '#3b5a58', (y0, y1) => { rect(536, y0 + 14, 560, y0 + 40, '#2b4750'); rect(538, y0 + 16, 558, y0 + 38, '#7a958d'); rect(566, y0 + 20, 584, y0 + 40, '#2b4750'); rect(568, y0 + 22, 582, y0 + 38, '#5f7a86');          // two pictures over an upright piano
      rect(528, y1 - 62, 594, y1 - 5, '#2b4750'); rect(529, y1 - 61, 593, y1 - 6, '#5f7a76'); rect(526, y1 - 36, 596, y1 - 29, '#2b4750'); rect(528, y1 - 35, 594, y1 - 32, '#dfe7dc'); for (let x = 532; x < 592; x += 6) rect(x, y1 - 35, x + 2, y1 - 33, '#2b4750'); rect(550, y1 - 54, 572, y1 - 41, '#dfe7dc'); rect(552, y1 - 14, 574, y1 - 10, '#2b4750'); for (const x of [554, 570]) rect(x, y1 - 10, x + 2, y1 - 2, '#2b4750'); });
    { const x = 610, y = up(U + 128); rect(x - 1, y - 1, x + 29, y + 23, K); rect(x, y, x + 28, y + 22, C.back); rect(x + 3, y + 3, x + 25, y + 19, '#dfe7dc'); quad([[x + 5, y + 18], [x + 12, y + 8], [x + 13, y + 8], [x + 22, y + 18]], '#7f998f', false); }          // a picture of a hill, between the ladder and the ivy
    /* the side of each wall that faces us, with its openings lit: light is the way on */
    const lit = (x, h1, h0) => slab(x, -21, 30, h1, h0, C.lit), inner = (x, h1, h0) => slab(x, -30, 30, h1, h0, C.inner);
    sashes(-21, 30, 0, 1); sashes(-21, 30, U, 2);          // again, because the rooms cover their near edge
    for (const x of [DINE, MID]) inner(x, TOP, 0); inner(HALL, U - 20, 0); inner(END, TOP, 0); for (const x of [DINE, MID, HALL]) lit(x, 160, 0);
    /* the small windows above the bedroom doors: the first is open, the second shut */
    for (const [x, c] of [[DINE, C.lit], [MID, C.pane]]) { slab(x, -21, 30, U + OVERTOP, U + OVER, C.frame); slab(x, -18, 30, U + OVERTOP - 3, U + OVER + 2, c); }
    ell(1288, up(182), 26, 7, C.lit); rect(1287, up(210), 1289, up(188), K);
    const shut = (x, d0) => { slab(x, Math.max(d0, -20), 26, U + 154, U, C.back); for (const [a, b] of [[-12, 0], [6, 18]]) if (b > d0) for (const [h1, h0] of [[140, 82], [68, 14]]) slab(x, a, b, U + h1, U + h0, C.side); rect(x + 20, up(U + 78) + 6, x + 24, up(U + 78) + 10, C.lit); }; shut(DINE, -20); shut(MID, -20);
    /* everything the cat can stand on or climb */
    const base = p => p.x1 <= OUT ? p.look === 'deck' ? G : up(-2) : p.y < u ? u : F, back = /^(shelf|sofa|bookcase|counter)$/, all = L.plats.filter(p => LOOK[p.look]).sort((a, b) => b.x0 - a.x0), draw = p => LOOK[p.look](p, base(p));
    for (const c of L.climbs) if (CLIMB[c.look]) CLIMB[c.look](c);
    /* the porch, from back to front */
    const post = (x, d) => { const a = Math.round(d / 3); rect(x + d - 5, u + 14 + a, x + d + 5, up(-2) + a, K); rect(x + d - 4, u + 14 + a, x + d + 4, up(-2) + a, C.frame); rect(x + d - 4, u + 14 + a, x + d - 1, up(-2) + a, C.face); };
    draw(all.find(p => p.look === 'deck')); post(76, -22); post(270, -22); draw(all.find(p => p.look === 'proof'));
    for (const p of all.filter(p => back.test(p.look))) draw(p); for (const p of all.filter(p => !back.test(p.look) && !/deck|proof/.test(p.look))) draw(p);
    { const x = 1240; ell(x, up(U + 16), 11, 13, '#b58d7b'); ell(x, up(U + 36), 9, 9, '#b58d7b'); for (const d of [-7, 7]) ell(x + d, up(U + 44), 3, 3, '#b58d7b'); for (const d of [-4, 3]) rect(x + d, up(U + 38), x + d + 2, up(U + 36), K); }          // a teddy bear
    pipe(L.climbs.find(c => c.look === 'pipe'), u - 2, G + 1);
    /* the stairs behind the gate: up to a landing and back over themselves */
    const steps = i => [FOOT + (i - 1) * TREAD, up(i * STEP), FOOT + i * TREAD, F]; box(TURN, up(LAND), END, F); for (let i = N; i; i--) box(...steps(i)); for (let i = 1; i <= N; i++) box(TURN - i * TREAD, up(LAND + i * STEP), TURN - (i - 1) * TREAD, up(LAND + i * STEP) + 14, 30);
    const gates = [{ x0: GATE, x1: GATE + 8, y: up(78) }, { x0: GATE, x1: GATE + 8, y: up(U + 78) }, { x0: GATE2, x1: GATE2 + 8, y: up(78) }]; for (const p of gates) gate(p, p.y + 78, 0);
    /* thin sills, one wall thick */
    for (const [x, h] of [[OUT, RAIL + 2], [OUT, U + SILL], [DINE, U + OVER]]) box(x - 2, up(h), x + 28, up(h) + 3, 54, C.frame);
    /* the roof slopes up to its ridge, halfway to the back of the house */
    { const e = up(EAVE), a = [OUT - 8, e - DEEP / 6 - RISE], x1 = END + 48; a[0] = OUT - DEEP / 2 - 8; quad([a, [x1 - DEEP / 2 - 30, a[1]], [x1, e + 10], [OUT + 22, e + 10]], '#4a747a'); for (let k = 1; k < 7; k++) { const t = k / 7, y = Math.round(a[1] + (e + 10 - a[1]) * t); line(Math.round(a[0] + (OUT + 22 - a[0]) * t), y, Math.round(x1 - (DEEP / 2 + 30) * (1 - t)), y, '#3d636a'); }
      for (let k = 0; k < 5; k++) line(a[0] - k, a[1] + k, OUT + 22 - k, e + 10 + k, k % 4 ? C.frame : K); }
    const front = layer(L);
    /* near halves: walls first, then the stairs, the gates and the cut edges of the floors */
    const cut = (x, h1, h0, c) => { const y0 = up(h1), y1 = up(h0); quad([[x, y0], [x + 30, y0 + 10], [x + 30, y1 + 10], [x, y1]], c, false); line(x + 30, y0 + 10, x + 30, y1 + 10); rect(x + 30, y0 + 10, x + 48, y1 + 10, C.cut); line(x + 30, y0 + 10, x + 30, y1 + 10); line(x + 48, y0 + 10, x + 48, y1 + 10); }, edge = (x, h) => { line(x, up(h), x + 30, up(h) + 10); line(x + 30, up(h) + 10, x + 48, up(h) + 10); };
    trees(0, 1);          // the tree nearest the porch: the cat goes in among its branches
    cut(OUT, EAVE, -20, C.out); for (let h = 8; h < EAVE; h += 16) line(OUT + 1, up(h), OUT + 29, up(h) + 10, 'rgba(255,255,255,.07)');
    for (const [h, open] of [[0, 1], [U, 2]]) { sashes(-21, 30, h, open, 0); const [a, b] = open === 1 ? [HEAD, RAIL + 2] : [RAIL - 2, SILL], [q, r] = open === 1 ? [RAIL, SILL] : [HEAD, RAIL];
      rect(OUT + 31, up(h + q) + 10, OUT + 48, up(h + r) + 10, C.pane); for (const y of [q, r]) rect(OUT + 31, up(h + y) + 9, OUT + 48, up(h + y) + 11, C.frame); 
      /* the opening itself: nothing in front of the cat there */
      const x = OUT - ox; for (let i = 0; i < 30; i++) g.clearRect(x + i, up(h + a) + Math.round(i / 3), 1, a - b); g.clearRect(x + 30, up(h + a) + 11, 19, a - b - 1); edge(OUT, h + a); edge(OUT, h + b); }
    for (const [k, y, n] of [['proof', u + 1, 24], ['deck', up(-2) + 1, G - up(-2) + 10]]) { g.save(); g.beginPath(); g.rect(OUT - ox, y, 30, n); g.clip(); draw(all.find(p => p.look === k)); g.restore(); }          // the porch is fixed to this wall, so its near corner is in front of it
    cut(DINE, TOP, U + OVERTOP, C.inner); edge(DINE, U + OVERTOP); cut(DINE, U + OVER, U, C.inner); edge(DINE, U + OVER); cut(MID, TOP, U, C.inner); slab(MID, 0, 30, U + OVERTOP, U + OVER, C.frame, false); slab(MID, 0, 30, U + OVERTOP - 3, U + OVER + 2, C.pane, false);
    for (const x of [DINE, MID]) shut(x, 0); for (const x of [DINE, MID, HALL]) { cut(x, U - 20, 160, C.inner); edge(x, 160); } cut(END, TOP, -20, C.inner);
    near(TURN, up(LAND), END, F); for (let i = N; i; i--) near(...steps(i)); rect(END + 30, up(LAND), END + 48, G + 10, C.cut); line(END + 30, up(LAND), END + 30, G + 10);
    for (const p of gates) gate(p, p.y + 78, 1); post(76, 24);
    for (const [a, b, y0, y1] of [[OUT + 30, END + 48, up(EAVE), T], [OUT + 48, FOOT + 30, u, up(U - 20)], [OUT + 30, END + 48, F, G]]) quad([[a, y0 + 10], [b, y0 + 10], [b, y1 + 10], [a, y1 + 10]], C.slab);
    return { flat, front };
  }
  return { paint, K };
})();
