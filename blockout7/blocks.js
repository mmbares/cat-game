/* Draws a level in plain shapes, straight from its data, so a new level can be played before anything is painted. This version knows apartment buildings
   on a rainy evening: solid brick from roof to street, with lit windows, and only the rooms the cat visits cut open. Same viewing direction as the
   finished art: depth runs up and to the left, 3 across for every 1 up. The cat walks halfway back, so paint() makes two pictures: flat goes behind
   the cat, and front has the near halves of the walls and the fronts of the buildings, which go over it. */
const BLOCKS = (() => {
  const K = '#16222c', TRIM = '#e4dcc3', LIT = '#ffd98c', WOOD = '#a8744a', IRON = '#7f8ba8';
  let g, ox;
  const tone = (c, k) => { const n = parseInt(c.slice(1), 16), f = v => Math.round(k < 0 ? v * (1 + k) : v + (255 - v) * k); return `rgb(${f(n >> 16)},${f(n >> 8 & 255)},${f(n & 255)})`; };
  const rect = (x0, y0, x1, y1, c) => { g.fillStyle = c; g.fillRect(x0 - ox, y0, x1 - x0, y1 - y0); };
  const line = (x0, y0, x1, y1, c = K, w = 1) => { g.fillStyle = c; const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0)) || 1; for (let i = 0; i <= n; i++) g.fillRect(Math.round(x0 + (x1 - x0) * i / n) - ox, Math.round(y0 + (y1 - y0) * i / n), w, w); };
  /* four corners, filled row by row so the edges stay sharp */
  const quad = (p, c, edge = K) => { p = p.map(q => q.map(Math.round)); const ys = p.map(q => q[1]); g.fillStyle = c; for (let y = Math.min(...ys); y <= Math.max(...ys); y++) { const xs = []; p.forEach((a, i) => { const b = p[(i + 1) % 4]; if (a[1] === b[1]) { if (a[1] === y) xs.push(a[0], b[0]); } else if ((y - a[1]) * (y - b[1]) <= 0) xs.push(a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1])); }); if (xs.length) { const x = Math.round(Math.min(...xs)); g.fillRect(x - ox, y, Math.round(Math.max(...xs)) - x + 1, 1); } } if (edge) p.forEach((a, i) => line(...a, ...p[(i + 1) % 4], edge)); };
  const ell = (cx, cy, a, b, c, edge = K) => { if (edge) ell(cx, cy, a + 1, b + 1, edge, null); g.fillStyle = c; for (let y = -Math.floor(b); y <= Math.floor(b); y++) { const w = Math.round(a * Math.sqrt(1 - (y / (b + .3)) ** 2)); g.fillRect(Math.round(cx - w) - ox, Math.round(cy + y), w * 2, 1); } };
  const pane = (x0, y0, x1, y1, c, e = K) => quad([[x0, y0], [x1, y0], [x1, y1], [x0, y1]], c, e);
  /* a plain box: y0 is the top the cat stands on, d how deep it is. back moves it away from us, for things that hang on the wall behind */
  const box = (x0, y0, x1, y1, c = '#a8bdb1', d = 30, back = 0) => { const b = Math.round(d / 6), a = b * 3; x0 -= back * 3; x1 -= back * 3; y0 -= back; y1 -= back; quad([[x0 - a, y0 - b], [x0 + a, y0 + b], [x0 + a, y1 + b], [x0 - a, y1 - b]], tone(c, -.25)); pane(x0 + a, y0 + b, x1 + a, y1 + b, c); quad([[x0 - a, y0 - b], [x1 - a, y0 - b], [x1 + a, y0 + b], [x0 + a, y0 + b]], tone(c, .45)); };
  /* something flat on the front of a box */
  const face = (x0, y0, x1, y1, c, d = 30, e = K) => { const b = Math.round(d / 6), a = b * 3; pane(x0 + a, y0 + b, x1 + a, y1 + b, c, e); };
  /* a top on four legs */
  const legs = (p, base, c = WOOD, d = 30, thick = 6) => { const b = Math.round(d / 6), a = b * 3; for (const x of [p.x0 - a + 3, p.x1 - a - 7]) pane(x, p.y, x + 4, base - b, tone(c, -.35)); for (const x of [p.x0 + a, p.x1 + a - 5]) pane(x, p.y, x + 5, base + b, c); box(p.x0, p.y, p.x1, p.y + thick, c, d); };
  const books = (x0, x1, y, h = 24, d = 30) => { let i = Math.round(x0) % 5; for (let x = x0; x < x1 - 5; i++) { const w = 5 + (i * 3) % 3, t = h - 6 + (i * 5) % 6; face(x, y - t, Math.min(x + w, x1), y, ['#c0574a', '#d9b35c', '#5f98a0', '#e6dcc0', '#8a6fb0'][i % 5], d); x += w; } };
  const LOOK = {
    carton: (p, b) => { box(p.x0, p.y, p.x1, b, '#cfa069'); const m = (p.x0 + p.x1) / 2; face(m - 4, p.y + 1, m + 4, p.y + 12, '#ecd9a8', 30, null); quad([[m - 19, p.y - 5], [m - 11, p.y - 5], [m + 19, p.y + 5], [m + 11, p.y + 5]], '#f6ead0', null); },
    crate: (p, b) => { box(p.x0, p.y, p.x1, b, '#b9824f', 28); for (const y of [p.y + 11, p.y + 22]) face(p.x0 + 1, y, p.x1 - 1, y + 1, '#7a5a40', 28, null); },
    /* flowers in pots at the back of the table: the cat lands in front of them */
    flowers: (p, b) => { legs(p, b, WOOD, 30); for (const [x, c] of [[2, '#e58fa6'], [22, '#f0c25a'], [44, '#b59be0']]) { ell(p.x0 + x, p.y - 16, 9, 8, '#5f9a78', '#335c4c'); for (const [a, q] of [[-4, -19], [4, -21], [0, -14]]) ell(p.x0 + x + a, p.y + q, 2, 2, c, null); pane(p.x0 + x - 6, p.y - 9, p.x0 + x + 6, p.y - 1, '#c0714e'); } },
    table: (p, b) => legs(p, b, WOOD, 28),
    counter: (p, b) => { box(p.x0, p.y, p.x1, b, '#3f8a86', 30); const n = 3, w = (p.x1 - p.x0) / n; for (let i = 0; i < n; i++) { face(p.x0 + i * w + 4, p.y + 12, p.x0 + (i + 1) * w - 4, b - 5, '#58a39c', 30); face(p.x0 + (i + 1) * w - 11, p.y + 18, p.x0 + (i + 1) * w - 8, p.y + 27, LIT, 30, null); } },
    fridge: (p, b) => { box(p.x0, p.y, p.x1, b, '#a9cfc6', 30); face(p.x0, p.y + 38, p.x1, p.y + 39, K, 30, null); for (const y of [16, 48]) face(p.x0 + 6, p.y + y, p.x0 + 9, p.y + y + 16, '#5f7d80', 30); },
    cupboard: (p, b) => { box(p.x0, p.y, p.x1, b, '#8a5a3e', 28); const m = (p.x0 + p.x1) / 2; face(p.x0 + 4, p.y + 7, m - 1, b - 4, '#a06f4d', 28); face(m + 1, p.y + 7, p.x1 - 4, b - 4, '#a06f4d', 28); },
    bookcase: (p, b) => { box(p.x0, p.y, p.x1, b, '#8a5a3e', 26); face(p.x0 + 5, p.y + 8, p.x1 - 5, b - 4, '#4d3324', 26); books(p.x0 + 6, p.x1 - 6, b - 4, 28, 26); },
    bed: (p, b) => { const h = p.x0; box(h, p.y, p.x1, b - 5, '#5f98a0', 30); box(h + 2, p.y - 6, h + 30, p.y, '#f3f2df', 20); box(h - 8, p.y - 20, h, b, '#8a5a3e', 30); face(p.x1 - 8, b - 6, p.x1 - 2, b, '#8a5a3e', 30); },
    vent: (p, b) => { box(p.x0, p.y, p.x1, b, '#a9b1c2', 30); for (let y = p.y + 8; y < b - 4; y += 6) face(p.x0 + 6, y, p.x1 - 6, y + 2, '#5d6678', 30, null); },
    chimney: (p, b) => { for (const x of [p.x0 - 6, p.x0 + 8]) box(x, p.y - 13, x + 9, p.y - 2, '#c0714e', 10); box(p.x0, p.y, p.x1, b, '#8f5f56', 30); for (let y = p.y + 9; y < b; y += 9) face(p.x0 + 1, y, p.x1 - 1, y + 1, '#70443f', 30, null); },
    washers: (p, b) => { for (const x of [p.x0 + 48, p.x0]) { box(x, p.y, x + 48, b, '#e3e6ea', 30); face(x + 4, p.y + 5, x + 44, p.y + 13, '#aab4bd', 30, null); ell(x + 39, p.y + 40, 14, 14, '#aab4bd'); ell(x + 39, p.y + 40, 10, 10, '#48667f'); } },
    dryer: (p, b) => { box(p.x0, p.y, p.x1, b, '#d0d6da', 30); for (const y of [30, 76]) { ell((p.x0 + p.x1) / 2 + 15, p.y + y + 5, 14, 14, '#aab4bd'); ell((p.x0 + p.x1) / 2 + 15, p.y + y + 5, 10, 10, '#48667f'); } },
    sofa: (p, b) => { const c = '#c06a5a', m = (p.x0 + p.x1) / 2; box(p.x0, p.y - 24, p.x1, b, '#ad5c4d', 12, 6); box(p.x0, p.y, p.x1, b - 4, c, 26); face(p.x0, p.y + 11, p.x1, p.y + 12, K, 26, null); face(m, p.y + 1, m + 1, p.y + 11, K, 26, null); for (const x of [p.x0 + 3, p.x1 - 9]) face(x, b - 3, x + 6, b, '#5e3f2c', 26); }
  };
  /* the sides and roofs of the buildings run back from us: k is how far, from 30 nearer than the cat to DEEP behind it */
  const DEEP = 150, NIGHT = '#33456a', GLOW = ['#ffd98a', '#ffe6a6', '#f7c878'], at = (x, h, k) => [x - k, up(h) - k / 3];
  const slab = (x, h0, h1, k0, k1, c, e = K) => quad([at(x, h1, k1), at(x, h1, k0), at(x, h0, k0), at(x, h0, k1)], c, e);
  const bricks = (x0, x1, h0, h1, c) => { for (let y = up(h1) + 18, r = 0; y < up(h0) + 8; y += 8, r++) { rect(x0 + 1, y, x1 - 1, y + 1, c); for (let x = x0 + (r % 2 ? 8 : 16); x < x1 - 2; x += 16) if ((x * 7 + r * 13) % 5 < 2) rect(x, y - 7, x + 1, y, c); } };
  /* a window on a front: panes, a cross and a thin sill. on: which light, or -1 for a dark one */
  const frontWindow = (x, h, on) => { const y = up(h) + 10; rect(x - 4, y - 70, x + 50, y + 4, K); rect(x - 3, y - 69, x + 49, y + 3, TRIM); rect(x, y - 66, x + 46, y, on < 0 ? NIGHT : GLOW[on]); if (on < 0) for (let i = 0; i < 16; i++) rect(x + 28 - i, y - 60 + i, x + 32 - i, y - 59 + i, '#46598a'); if (on === 2) for (const q of [0, 34]) rect(x + q, y - 66, x + q + 12, y, '#d98f6f'); rect(x + 22, y - 66, x + 24, y, TRIM); rect(x, y - 34, x + 46, y - 32, TRIM); pane(x - 7, y + 4, x + 52, y + 9, '#cbb9a4'); };
  const sideWindow = (x, h, k, on) => { slab(x, h - 4, h + 70, k - 3, k + 33, TRIM); slab(x, h, h + 66, k, k + 30, on < 0 ? NIGHT : GLOW[on], null); const m = k + 15; line(...at(x, h + 66, m), ...at(x, h, m), TRIM, 2); line(...at(x, h + 33, k + 30), ...at(x, h + 33, k), TRIM, 2); };
  const frontDoor = (x, c) => { const y = up(0) + 10; rect(x - 8, y - 160, x + 72, y, K); rect(x - 7, y - 159, x + 71, y, TRIM); pane(x, y - 152, x + 64, y, c); pane(x + 11, y - 140, x + 53, y - 78, '#ffd98a'); rect(x + 31, y - 140, x + 33, y - 78, c); rect(x + 55, y - 70, x + 59, y - 65, LIT); pane(x - 13, y - 170, x + 77, y - 160, '#cbb9a4'); pane(x - 11, y - 5, x + 75, y + 3, '#a8adbf'); };
  const lamp = (x, y) => { rect(x, y, x + 1, y + 20, K); for (let i = 0; i < 9; i++) rect(x - 5 - i, y + 20 + i, x + 6 + i, y + 21 + i, '#f0c26a'); line(x - 14, y + 29, x + 14, y + 29); for (const [r, a] of [[60, .1], [36, .14]]) ell(x, y + 34, r, r * .7, `rgba(255,226,150,${a})`, null); };
  const door = (x, b, c) => { rect(x - 5, b - 155, x + 69, b, K); rect(x - 4, b - 154, x + 68, b, TRIM); rect(x, b - 150, x + 64, b, c); for (const [p, q] of [[138, 84], [70, 12]]) { rect(x + 9, b - p, x + 55, b - q, tone(c, -.3)); rect(x + 10, b - p + 1, x + 54, b - q - 1, tone(c, .12)); } rect(x + 57, b - 78, x + 61, b - 73, LIT); };
  const picture = (x, y, w, h, a, b) => { rect(x - 4, y - 4, x + w + 4, y + h + 4, K); rect(x - 3, y - 3, x + w + 3, y + h + 3, '#7a573f'); rect(x, y, x + w, y + h, a); rect(x, y + h * .6, x + w, y + h, b); };
  const layer = L => { const cv = document.createElement('canvas'); cv.width = L.w - L.left; cv.height = L.h; g = cv.getContext('2d'); ox = L.left; return cv; };
  /* one building, solid: its long side with windows, its front, and its flat roof seen from above. xs: where the windows on the front are. bare: no window there (on the side, x is minus how far back) */
  function building([x0, x1, H, floors], c, seed, xs, bare) {
    slab(x0, 0, H, -30, DEEP, tone(c, -.36)); for (let h = 10; h < H - 6; h += 10) line(...at(x0, h, DEEP - 1), ...at(x0, h, -29), tone(c, -.43));
    for (let f = 0; f < floors; f++) for (const [i, k] of [[0, 36], [1, 92]]) if (!bare(f, -k)) sideWindow(x0, f * 200 + 58, k, (f * 3 + i * 2 + seed) % 5 < 3 ? (f + i) % 2 : -1);
    pane(x0 + 30, up(H) + 10, x1, up(0) + 10, c); bricks(x0 + 30, x1, 0, H, tone(c, -.13)); for (let f = 1; f < floors; f++) pane(x0 + 30, up(f * 200) + 6, x1, up(f * 200) + 12, tone(c, .22));
    for (let f = 0; f < floors; f++) xs.forEach((x, i) => { if (!bare(f, x)) frontWindow(x, f * 200 + 58, (i * 5 + f * 3 + seed) % 7 > 2 ? (i + f) % 3 : -1); });
    quad([at(x0, H, DEEP), at(x1 - 30, H, DEEP), at(x1 - 30, H, -30), at(x0, H, -30)], '#566081'); for (const k of [40, 95]) line(...at(x0, H, k), ...at(x1 - 30, H, k), '#4a5373');
  }
  /* one room, cut open. l and r: the heights of the sills of its open windows */
  function room(L, { x0, x1, h, l, r }, wall, floor, things) {
    const y0 = up(h + 176) + 10, y1 = up(h) + 10, e = x1 + 30; g.save(); g.beginPath(); g.rect(x0 - ox, y0, e - x0, y1 - y0); g.clip();
    rect(x0 - 60, y0 - 40, x1 - 30, y1 - 20, wall); rect(x0 - 60, y1 - 27, x1 - 30, y1 - 21, tone(wall, .25)); quad([[x0 - 60, y1 - 20], [x1 - 30, y1 - 20], [x1 + 30, y1], [x0, y1]], floor); slab(x1, h, h + 200, -30, 30, tone(wall, -.2));
    if (r) { slab(x1, r - 4, r + 70, -30, 26, TRIM); slab(x1, r, r + 66, -30, 22, NIGHT, null); }
    things(y1 - 20); for (const p of L.plats.filter(p => LOOK[p.look] && p.y < up(h) && p.y > up(h + 176) && p.x0 >= x0 && p.x1 <= x1).sort((p, q) => q.x0 - p.x0)) LOOK[p.look](p, up(h)); g.restore();
    for (const [n, c] of [[3, K], [2, '#f2dfb8']]) { rect(x0 - n, y0 - n, e + n, y0, c); rect(x0 - n, y1, e + n, y1 + n, c); rect(x0 - n, y0, x0, y1, c); rect(e, y0, e + n, y1, c); }
    for (const [s, a, b] of [[l, x0 - 24, x0], [r, e, x1 + 54]]) if (s) { const t = up(s) + 10; rect(a, t - 67, b, t + 1, K); rect(a, t - 66, b, t, '#ffe9b8'); }          // the open windows: a gap in the cut wall
  }
  /* an iron fire escape that fills a gap: a railing at the back, a floor, and its front edge */
  function landing(a, b, h) { const l = a - 30; for (const x of [l - 24, (l + b) / 2 - 27, b - 32]) pane(x, up(h + 40) - 9, x + 3, up(h) - 9, IRON); pane(l - 26, up(h + 42) - 9, b - 28, up(h + 39) - 9, IRON); quad([at(l, h, 28), at(b, h, 28), at(b, h, -30), at(l, h, -30)], '#9aa5bf'); for (let x = l + 10; x < b; x += 10) line(...at(x, h, 27), ...at(x, h, -29), '#76829f'); pane(l + 30, up(h) + 10, b + 30, up(h) + 18, '#5b6684'); }
  /* the open window the cat uses, seen on the side of a building */
  const openSide = (x, h) => { slab(x, h - 3, h + 69, -30, 22, TRIM); slab(x, h, h + 66, -30, 19, LIT, null); };
  function streetLamp(x) { const y = up(0) - 12; for (const [r, a] of [[90, .08], [54, .12], [28, .2]]) ell(x, y - 214, r, r, `rgba(255,217,140,${a})`, null); pane(x - 2, y - 200, x + 2, y, '#26314c'); pane(x - 6, y - 8, x + 6, y, '#26314c'); quad([[x - 9, y - 222], [x + 9, y - 222], [x + 6, y - 200], [x - 6, y - 200]], '#ffe9b8'); pane(x - 11, y - 227, x + 11, y - 222, '#26314c'); }
  /* is this the left side of a building, which we can see? And is this the wall at the right end of an open room? */
  const outer = x => x === A[0] || x === B[0] || x === C[0], right = w => ROOMS.some(r => r.x1 === w.x0);
  function paint(L) {
    const flat = layer(L), y = up(0);
    /* the evening: sky, a far row of houses, a wet street */
    for (let i = 0; i < 30; i++) rect(L.left, i * 34, L.w, i * 34 + 34, tone('#2c3f68', (i - 15) / 60));
    [[-60, 330], [40, 420], [1740, 520], [1700, 300], [1650, 380]].forEach(([x, h], i) => { rect(x, up(h), x + 96, y, i % 2 ? '#2b3c60' : '#263557'); for (let q = up(h) + 16, n = 0; q < y - 40; q += 34, n++) for (let a = 12; a < 84; a += 24) if ((n * 5 + a + i * 7) % 4 === 0) rect(x + a, q, x + a + 7, q + 11, '#d9a860'); });
    rect(L.left, y - 50, L.w, y + 24, '#5a6280'); for (let x = L.left; x < L.w + 60; x += 58) line(x, y - 50, x + 222, y + 24, '#4d5573'); pane(L.left - 2, y + 24, L.w + 2, y + 30, '#8389a3'); rect(L.left, y + 31, L.w, L.h, '#333d5c');
    /* right to left, so that nearer buildings cover what is behind them */
    building(C, '#6f6d8c', 3, [1236, 1340, 1444, 1548, 1652], (f, x) => f === 0 && x !== -92 || f === 3 && x > 0);
    for (const h of [42, THREE + 42]) openSide(C[0], h);
    room(L, ROOMS[4], '#d9b48a', '#94643f', b => { door(1502, b, '#8a5f45'); lamp(1340, up(THREE + 176)); picture(1300, b - 122, 50, 36, '#9cc0c4', '#5f8f9a'); });
    room(L, ROOMS[3], '#a8bfc0', '#7d8790', b => { door(1462, b, '#8a5f45'); lamp(1330, up(176)); }); frontDoor(1640, '#6a4a4a');
    { const w = L.walls.find(w => w.use === 'rain cover'); box(w.x0, w.y0, w.x1, w.y1, '#8f9ab5', 30); } landing(B[1], C[0], THREE);
    building(B, '#806b5c', 2, [636, 740, 844, 960], (f, x) => x > 0 && (f > 0 || x === 844)); frontDoor(836, '#4a6a62'); for (const h of [ONE + 42, TWO + 42]) openSide(B[0], h);
    room(L, ROOMS[2], '#b3a3c2', '#94643f', b => { door(720, b, '#8a5f45'); lamp(856, up(TWO + 176)); picture(886, b - 118, 46, 36, '#e0b98a', '#b5705a'); });
    room(L, ROOMS[1], '#c7b089', '#94643f', b => { door(812, b, '#8a5f45'); for (const x of [700, 930]) lamp(x, up(ONE + 176)); });
    for (const p of L.plats.filter(p => LOOK[p.look] && p.y < up(626) && p.x1 < C[0]).sort((p, q) => q.x0 - p.x0)) LOOK[p.look](p, up(626)); landing(A[1], B[0], TWO + 30);
    building(A, '#8f5f56', 5, [150, 254, 358, 440], (f, x) => x > 0 && (!f || x === 440));
    box(176, up(770), 262, up(626), '#7a7f97', 30); { const s = up(626) + 5; pane(200, s - 122, 252, s, '#4d5676'); rect(242, s - 62, 246, s - 57, LIT); } box(172, up(776), 266, up(770), '#4a5270', 36);
    room(L, ROOMS[0], '#a9b7a0', '#8a6a58', b => { door(146, b, '#4a6a62'); lamp(330, up(176)); });
    { const t = up(196); pane(194, t - 6, 424, t + 18, '#3f5f5a'); g.fillStyle = '#ffe3a8'; g.font = '700 17px Figtree, system-ui, sans-serif'; g.textAlign = 'center'; g.fillText('FLOWERS', 309 - ox, t + 12); }
    streetLamp(24); for (const x of [24, 330, 760, 1340]) for (let i = 0; i < 4; i++) rect(x - 34 + i * 7, y + 35 + i * 5, x + 34 - i * 5, y + 37 + i * 5, '#8c7d72');
    /* what goes over the cat: the near halves of the outside walls and the fronts of the buildings, cut out of the same picture */
    const front = layer(L); g.save(); g.beginPath();
    for (const w of L.walls) if (/wall$|roof$|floor$/.test(w.use)) { const a = w.x0 - ox, t = w.y0, b = w.y1; if (outer(w.x0)) { g.moveTo(a, t); g.lineTo(a + 31, t + 10); g.lineTo(a + 31, b + 10); g.lineTo(a, b); g.closePath(); } const l = outer(w.x0) || right(w) ? a + 30 : a, e = w.x1 - ox + (ROOMS.some(r => r.x1 === w.x1) ? 30 : 0); if (e > l) g.rect(l, t + 10, e - l, b - t); }
    for (const [a, b, h] of [[A[1], B[0], TWO + 30], [B[1], C[0], THREE]]) g.rect(a - ox, up(h) + 10, b + 30 - a, 9);
    g.clip(); g.drawImage(flat, 0, 0); g.restore();
    for (const p of L.plats) if (/window sill/.test(p.use)) pane(outer(p.x0) ? p.x0 + 27 : p.x0 + 29, p.y + 9, p.x1 + (outer(p.x0) ? 2 : 5), p.y + 13, '#f3f2df');          // thin sills
    return { flat, front };
  }
  /* a pigeon on a window sill. up: how far it has flown, in frames */
  const pigeon = (c, x, y, d, up, T) => { const o = g, q = ox; g = c; ox = 0; if (up) { const f = T % 8 < 4; ell(x, y - 7, 7, 4, '#8f8aa8'); ell(x + 7 * d, y - 9, 3, 3, '#6f6c90'); quad([[x - 4, y - 8], [x + 4, y - 8], [x + 1, y + (f ? -18 : 2)], [x - 6, y + (f ? -18 : 2)]], '#c3bfd2'); } else { ell(x, y - 6, 7, 5, '#8f8aa8'); ell(x + 6 * d, y - 13, 3, 3, '#6f6c90'); rect(x + (d > 0 ? 9 : -11), y - 13, x + (d > 0 ? 11 : -9), y - 11, '#f0bc4e'); rect(x - 2, y - 1, x + 2, y + 1, '#d9695a'); } g = o; ox = q; };
  return { paint, pigeon, K };
})();
