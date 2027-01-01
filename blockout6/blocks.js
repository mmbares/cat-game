/* Draws a level in plain shapes, straight from its data, so a new level can be played before anything is painted. This version knows an antique shop at
   dusk, cut open: awnings, a drop ceiling, a fire escape, shelves of china. Same viewing direction as the finished art: depth runs up and to the left,
   3 across for every 1 up. The cat walks halfway back, so paint() makes several pictures: flat goes behind the cat, front has the cut edges of the house,
   which go over it, and lids covers the two places that stay hidden until the cat gets there. Things that move are drawn every frame. */
const BLOCKS = (() => {
  const K = '#16222c', CUT = '#4a3448', WOOD = '#b97f50', PALE = '#d9b27c', STEEL = '#7f8d9c', BRICK = '#9c6457', STONE = '#8d8798', DARK = '#2b2440', RED = '#d9695a', CREAM = '#fbf0d6', GLASS = 'rgba(160,214,232,.28)';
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
  /* something flat with bands across it: drawer fronts, crate boards */
  const bands = (p, b, n, c) => { for (let i = 1; i < n; i++) { const y = Math.round(p.y + 6 + (b - p.y - 6) * i / n); face(p.x0 + 1, y, p.x1 - 1, y + 1, c, 30, null); } };
  const LOOK = {
    crate: (p, b) => { box(p.x0, p.y, p.x1, b, '#b9824f'); bands(p, b, Math.max(2, Math.round((b - p.y) / 15)), '#7a5a40'); },
    trunk: (p, b) => { box(p.x0, p.y, p.x1, b, '#8c5b6a'); face(p.x0 + 2, p.y + 13, p.x1 - 2, p.y + 15, '#5d3a49', 30, null); face(p.x0 + 17, p.y + 10, p.x0 + 25, p.y + 19, '#ffd98c'); },
    platform: (p, b) => box(p.x0, p.y, p.x1, b, '#6c4f7a', 60),
    bench: (p, b) => { legs(p, b, '#6f8f7a'); }, table: (p, b) => legs(p, b), chair: (p, b) => { legs(p, b); quad([[p.x0 - 15, p.y - 44], [p.x1 - 15, p.y - 44], [p.x1 - 15, p.y - 6], [p.x0 - 15, p.y - 6]], tone(WOOD, -.2)); },
    stand: (p, b) => { legs(p, b, '#5f8fc0'); const y = Math.round((p.y + b) / 2); box(p.x0 + 2, y, p.x1 - 2, y + 5, '#5f8fc0'); for (const h of [p.y + 6, y + 5]) face(p.x0 + 5, h + 6, p.x1 - 7, h + 24, '#e9e2cf'); },
    drawers: (p, b) => { box(p.x0, p.y, p.x1, b, '#a8744a'); const n = Math.round((b - p.y) / 24); bands(p, b, n, '#6b452e'); for (let i = 0; i < n; i++) { const y = Math.round(p.y + 6 + (b - p.y - 6) * (i + .5) / n); face((p.x0 + p.x1) / 2 - 4, y - 1, (p.x0 + p.x1) / 2 + 4, y + 2, '#ffd98c', 30, null); } },
    cupboard: (p, b) => { box(p.x0, p.y, p.x1, b, '#7d8f78'); const m = (p.x0 + p.x1) / 2; face(p.x0 + 5, p.y + 12, m - 2, b - 6, '#93a68c'); face(m + 2, p.y + 12, p.x1 - 5, b - 6, '#93a68c'); face(m - 6, p.y + 70, m - 4, p.y + 78, '#ffd98c', 30, null); face(m + 4, p.y + 70, m + 6, p.y + 78, '#ffd98c', 30, null); },
    books: (p, b) => { box(p.x0, p.y, p.x1, b, '#8a5a3c'); for (let y = p.y + 10, r = 0; y < b - 18; y += 32, r++) { face(p.x0 + 5, y, p.x1 - 5, y + 25, DARK); for (let x = p.x0 + 7, i = r; x < p.x1 - 14; x += 7, i++) face(x, y + 5 + (i * 5) % 7, x + 6, y + 25, ['#c96a5c', '#5f8fc0', '#d9b27c', '#6fa287'][i % 4], 30, null); } },
    piano: (p, b) => { box(p.x0, p.y, p.x1, b, '#5d3f3a'); box(p.x0 + 9, p.y + 38, p.x1 + 9, p.y + 46, '#5d3f3a', 18); face(p.x0 + 14, p.y + 37, p.x1 + 2, p.y + 41, '#fffdf0'); for (let x = p.x0 + 20; x < p.x1; x += 9) face(x, p.y + 37, x + 3, p.y + 39, K, 30, null); },
    sofa: (p, b) => { quad([[p.x0 - 15, p.y - 34], [p.x1 - 15, p.y - 34], [p.x1 - 15, p.y], [p.x0 - 15, p.y]], '#4f7d86'); box(p.x0, p.y, p.x1, b, '#6ba0a8'); face(p.x0 + 4, p.y + 14, p.x1 - 4, p.y + 15, '#3f6871', 30, null); },
    flowerbox: p => { box(p.x0, p.y + 5, p.x1, p.y + 20, '#a8604a', 44); for (let i = 0; i < 9; i++) ell(p.x0 - 14 + i * 7 - (i % 2) * 4, p.y + 1 - (i % 3) * 2, 5, 4, '#5f9a68', null); for (let i = 0; i < 6; i++) ell(p.x0 - 12 + i * 9, p.y - 4 + (i % 2) * 5, 2, 2, i % 2 ? '#e98aa6' : '#f0bc4e', null); },
    lamp: p => { const x = 226, y = p.y; pane(x - 3, y + 14, x + 4, up(0) - 4, '#3f5560'); pane(x - 9, up(0) - 14, x + 10, up(0) - 3, '#3f5560'); pane(x - 3, y + 10, p.x0 + 18, y + 15, '#3f5560'); box(p.x0, y, p.x1, y + 7, '#3f5560', 18); quad([[p.x0 + 5, y + 8], [p.x1 - 3, y + 8], [p.x1 - 8, y + 24], [p.x0 + 10, y + 24]], '#ffe9a8'); },
    landing: p => { for (const z of [-18]) { for (let x = p.x0 + 6; x < p.x1 - 4; x += 22) line(x + z, p.y - 34 + z / 3, x + z, p.y + z / 3, tone(STEEL, -.25), 2); pane(p.x0 + z, p.y - 36 + z / 3, p.x1 + z - 4, p.y - 33 + z / 3, STEEL); } box(p.x0, p.y, p.x1, p.y + 6, STEEL, 44); for (let x = p.x0 + 12; x < p.x1; x += 12) line(x - 20, p.y - 6, x + 20, p.y + 6, tone(STEEL, -.1)); },
    sill: p => { const x = p.x0 < 700 ? p.x0 : p.x1 - 54; box(x - 3, p.y, x + 27, p.y + 5, '#e9dcc4', 60); },          // as deep as the wall. The cat stands on 18 of it, on the outside
    awning: p => { const z0 = -66, z1 = 26, n = Math.round((z1 - z0) / 11.5), at = (x, y, z) => [x + z, y + z / 3]; for (let i = 0; i < n; i++) { const a = z0 + (z1 - z0) * i / n, b = z0 + (z1 - z0) * (i + 1) / n, c = i % 2 ? CREAM : RED; quad([at(p.x1, p.yEnd, a), at(p.x1, p.yEnd, b), at(p.x0, p.y, b), at(p.x0, p.y, a)], c, null); quad([at(p.x0, p.y, a), at(p.x0, p.y, b), at(p.x0, p.y + 11, b), at(p.x0, p.y + 11, a)], tone(c, -.14), null); }
      line(...at(p.x1, p.yEnd, z0), ...at(p.x0, p.y, z0)); line(...at(p.x1, p.yEnd, z1), ...at(p.x0, p.y, z1)); line(...at(p.x1, p.yEnd, z0), ...at(p.x1, p.yEnd, z1)); line(...at(p.x0, p.y, z0), ...at(p.x0, p.y, z1)); line(...at(p.x0, p.y + 11, z0), ...at(p.x0, p.y + 11, z1)); for (const z of [z0, z1]) line(...at(p.x0, p.y, z), ...at(p.x0, p.y + 11, z)); }
  };
  const layer = L => { const cv = document.createElement('canvas'); cv.width = L.w - L.left; cv.height = L.h; g = cv.getContext('2d'); ox = L.left; return cv; };
  /* a wall seen from its side, at x, from height y0 to y1, reaching from k0 to k1 in depth */
  const side = (x, y0, y1, c, k0 = -30, k1 = 30, e = K) => quad([[x + k0, y0 + k0 / 3], [x + k1, y0 + k1 / 3], [x + k1, y1 + k1 / 3], [x + k0, y1 + k0 / 3]], c, e);
  const bricks = (x0, y0, x1, y1, c) => { for (let y = y0 + 9, i = 0; y < y1; y += 9, i++) { rect(x0, y, x1, y + 1, c); for (let x = x0 + (i % 2) * 11; x < x1; x += 22) rect(x, y - 9, x + 1, y, c); } };
  /* a shut door on the back wall: the stairs are behind it */
  const door = (x, h, c) => { const y = up(h) - 10; pane(x - 34, y - 150, x + 26, y, CREAM); pane(x - 28, y - 144, x + 20, y, c); pane(x - 21, y - 136, x + 13, y - 82, tone(c, .2)); pane(x - 21, y - 72, x + 13, y - 10, tone(c, .2)); ell(x + 14, y - 74, 2, 2, '#ffd98c'); };
  const frame = (x0, h1, x1, h0, c) => { pane(x0, up(h1) - 10, x1, up(h0) - 10, '#d9b27c'); pane(x0 + 4, up(h1) - 6, x1 - 4, up(h0) - 14, c); };
  const CEIL = TILES - 6;          // the underside of the drop ceiling
  function paint(L) {
    const flat = layer(L), T = up(754), F = up(0), X = 370, deep = 78, R1 = 1130, B0 = 394, B1 = 1100;
    /* the blue hour, and the roofs across the square */
    ['#1d2a56', '#26356a', '#35437c', '#4d5290', '#6d649c', '#9478a0', '#c08d9c', '#e3a68f'].forEach((c, i) => rect(L.left, i * 105, L.w, i * 105 + 106, c)); for (let i = 0; i < 40; i++) rect(L.left + (i * 397) % 1780, (i * 173) % 330, L.left + (i * 397) % 1780 + 2, (i * 173) % 330 + 2, '#dfe6ff');
    for (let x = L.left, i = 0; x < L.w; i++) { const w = 56 + (i * 37) % 50, h = 120 + (i * 53) % 90; rect(x, F - h, x + w, F, i % 2 ? '#4b4a78' : '#403f6c'); for (let y = F - h + 14; y < F - 60; y += 26) for (let q = x + 10; q < x + w - 12; q += 18) if ((q * 7 + y * 3) % 5 === 0) rect(q, y, q + 7, y + 11, '#f0c078'); x += w; }
    { /* the two buildings next door, with their shops along the bottom. A bright top edge holds the cat */
      const B = L.back, [a, m, z] = B.edge, C = B.trim, lit = (x0, x1, h) => rect(x0, up(h), x1, up(h) + 3, '#fff6dc');
      const front = (x0, x1, h1, c, c2) => { rect(x0, up(h1), x1, F - 42, c); bricks(x0, up(h1), x1, up(C), c2); line(x0, up(h1), x0, F - 42, K, 2); pane(x0 - 4, up(h1 + 14), x1 + 4, up(h1), '#a89890'); };
      front(a, m, B.old.roof, '#84403c', '#6a3233'); front(m, z + 30, B.next.roof, '#966a4a', '#7a5240');
      for (const [bld, lamps] of [[B.old, '-256,400 104,250'], [B.next, '240,450']]) for (const x of bld.cx) for (const h of bld.sills) { pane(x - 33, up(h + B.tall - 13), x + 33, up(h), STONE); pane(x - 28, up(h + B.tall - 18), x + 28, up(h + 5), lamps.includes(x + ',' + h) ? '#e8b86e' : '#34426a'); line(x, up(h + B.tall - 18), x, up(h + 5)); line(x - 28, up(h + 44), x + 28, up(h + 44));
        pane(x - 38, up(h), x + 38, up(h - 6), '#a89890'); lit(x - 38, x + 38, h); pane(x - 46, up(h + B.tall), x + 46, up(h + B.tall - 14), '#cbb9a8'); lit(x - 46, x + 46, h + B.tall); }
      for (let i = 0, h = C + 4; h < B.old.roof - 20; i++, h += 22) pane(B.corner, up(h + 19), B.corner + (i % 2 ? 30 : 22), up(h), '#a89890');
      ['#3e605c', '#604a36', '#3a4a70'].forEach((c, i) => { const x = a + 14 + i * 215; pane(x, up(C - 24), x + 190, F - 42, c); pane(x + 12, up(C - 70), x + 118, up(70), '#34426a'); pane(x + 134, up(142), x + 174, F - 42, '#2c2232'); pane(x + 8, up(C - 34), x + 182, up(C - 58), '#282030'); });
      pane(a, up(C), z, up(C - 10), '#8a7a80'); }
    rect(L.left, F - 42, L.w, L.h, '#6d6a86'); for (let x = L.left - 60; x < L.w; x += 46) line(x, F - 42, x + 190, F + 21, '#5d5a78'); rect(L.left, F + 21, L.w, L.h, '#3c3654');
    /* the wall of the house behind the yard */
    side(1460, up(756), F, tone(BRICK, -.3), -90, 30); for (let h = 14; h < 750; h += 14) line(1370, up(h) - 30, 1490, up(h) + 10, tone(BRICK, -.42));
    /* three floors of back wall: storeroom, parlor, and the shop and the repair room under the drop ceiling */
    const mid = 790; rect(B0, T - 10, B1, F - 10, '#59618a'); rect(B0, up(TWO - 24) - 10, B1, up(ONE) - 10, '#7a4358'); for (let x = B0 + 8; x < B1; x += 22) rect(x, up(TWO - 24) - 10, x + 7, up(ONE) - 10, '#854c62'); rect(B0, up(ONE + 44) - 10, B1, up(ONE) - 10, '#5f3548'); line(B0, up(ONE + 44) - 10, B1, up(ONE + 44) - 10, K);
    rect(B0, up(ONE - 24) - 10, B1, up(TILES) - 10, '#39344f'); rect(B0, up(TILES) - 10, mid, F - 10, '#c39a68'); rect(mid, up(TILES) - 10, B1, F - 10, '#6f8a85'); rect(B0, up(40) - 10, mid, F - 10, '#9a7450'); line(B0, up(40) - 10, mid, up(40) - 10, K);
    door(864, 0, '#8a5a3c'); door(650, ONE, '#8a5a3c'); door(940, TWO, '#7a6a58');
    /* what hangs on the walls */
    frame(720, 170, 756, 122, '#6fa287'); frame(458, 166, 508, 118, '#5f8fc0'); frame(760, ONE + 128, 812, ONE + 92, '#6fa287'); frame(520, ONE + 140, 560, ONE + 84, '#d9a06a'); frame(866, ONE + 140, 918, ONE + 104, '#5f8fc0'); pane(1060, up(130) - 10, 1092, up(78) - 10, '#a8744a'); for (const [x, y] of [[1066, 86], [1074, 96], [1082, 88]]) line(x, up(124) - 10, x, up(y) - 10, '#dfe6ea', 3);
    /* floors by depth: what you walk on */
    const ground = (x0, x1, c, k) => { quad([[x0 - 30, F - 10], [x1 - 30, F - 10], [x1 + 30, F + 10], [x0 + 30, F + 10]], c); for (let x = x0 + k; x < x1; x += k) line(x - 30, F - 10, x + 30, F + 10, tone(c, -.15)); }; ground(424, 770, '#b98a5c', 44); ground(800, R1, '#8f8a86', 38);
    side(R1, T, F, '#4a5178'); side(R1, up(TWO - 24), up(ONE), '#653649'); side(R1, up(CEIL), F, '#5c746f'); for (const [a, b] of [[TWO + SILL, TWO + HEAD], [44, 130]]) side(R1, up(b), up(a), '#6d649c', -17, 17);
    /* floor by floor from the bottom, and on each floor from right to left, so that nearer things cover what is behind them */
    const put = (h, a, b) => { for (const p of L.plats.filter(p => LOOK[p.look] && !/^(sill|awning|landing|flowerbox|lamp)$/.test(p.look) && p.x0 >= a && p.x1 <= b && p.y < up(h) && p.y > up(h + 190)).sort((p, q) => q.x0 - p.x0)) LOOK[p.look](p, up(h)); };
    put(0, 824, 1130); side(770, up(CEIL), F, '#a57f55'); put(0, 424, 770); box(514, up(118), 522, F, '#8a5a3c', 60); { const p = L.plats.find(p => p.look === 'platform'); LOOK.platform(p, F); }
    /* on top of the drop ceiling: the tiles from above, the duct on its feet and the fan */
    for (const w of L.walls.filter(w => w.use === 'drop ceiling')) { box(w.x0, up(TILES), w.x1, up(CEIL), '#cfc9bd', 60); for (let x = 414 + 48; x < w.x1 - 4; x += 48) if (x > w.x0) line(x - 30, up(TILES) - 10, x + 30, up(TILES) + 10, '#9d978c'); }
    for (const x of [duct[0] + 8, duct[1] - 12]) pane(x - 8, up(TILES + 14), x - 4, up(TILES) - 3, STEEL); { const y0 = up(ONE - 30), y1 = up(TILES + 14); box(duct[0], y0, duct[1], y1, STEEL, 44); for (let x = duct[0] + 30; x < duct[1]; x += 30) face(x, y0, x + 3, y1, tone(STEEL, -.3), 44, null); box(690, up(ONE - 36), duct[0], up(ONE - 50), STEEL, 20, 6); box(424, up(ONE - 28), hole2[0] - 6, up(TILES + 2), '#6b7a72', 54); ell(660, up(TILES + 34) + 9, 22, 22, '#33454c'); for (let a = 0; a < 6; a++) line(660, up(TILES + 34) + 9, 660 + Math.cos(a) * 20, up(TILES + 34) + 9 + Math.sin(a) * 20, STEEL, 3); }
    const slab = (h, c) => { box(424, up(h), R1, up(h - 24), c, 60); for (let x = 480; x < R1; x += 56) line(x - 30, up(h) - 10, x + 30, up(h) + 10, tone(c, .2)); }; slab(ONE, '#9a6a48'); put(ONE, 424, 1130); slab(TWO, '#8c7a68'); put(TWO, 424, 1130);
    /* the front of the building: display window, shop door, and the windows of the upper floors, all seen from the side */
    const at = (k, h) => [X - k, up(h) - k / 3], wall = (k1, h1, k0, h0, c, e) => quad([at(k1, h1), at(k0, h1), at(k0, h0), at(k1, h0)], c, e); wall(deep, 754, -30, 0, BRICK); for (let h = 12; h < 750; h += 12) line(...at(deep, h), ...at(-30, h), tone(BRICK, -.16));
    wall(deep, 176, -30, 0, '#4f7d6c'); wall(32, 130, -24, 26, '#ffd98c'); wall(28, 126, -22, 30, '#c39a68'); wall(74, 150, 40, 0, CREAM); wall(70, 144, 44, 2, '#8a5a3c'); wall(66, 134, 48, 66, '#ffd98c');
    for (const f of [ONE, TWO]) for (const k of [-16, 40]) { wall(k + 36, f + HEAD + 5, k - 4, f + SILL - 4, CREAM); wall(k + 32, f + HEAD, k, f + SILL, k > 0 ? '#39406e' : DARK); if (k > 0) line(...at(k + 32, f + 72), ...at(k, f + 72), CREAM, 2); }
    /* the square: the old spruce, then the street things from right to left */
    { const y = F, c = -464; pane(c - 14, y - 60, c + 14, y + 4, '#5a4038'); for (let t = 0, h = 26; t < 10; t++, h += 62) { const w = h < 330 ? 84 - t * 2 : 84 * (700 - h) / 400; for (let q = 0; q < 96 && h + q < 700; q++) { const r = Math.max(2, Math.round(w * (1 - q / 170) + Math.sin(q * .8 + t) * 3)); rect(c - r, y - h - q, c + r, y - h - q + 1, q < 3 ? '#1e403f' : t % 2 ? '#2f5c56' : '#356660'); } } }
    for (const k of ['awning', 'flowerbox', 'lamp']) for (const p of L.plats.filter(p => p.look === k)) if (k !== 'awning') LOOK[k](p, F); for (const p of L.plats.filter(p => p.look === 'awning')) LOOK.awning(p); put(0, -10, 330);
    /* the yard: the fire escape on its wall, its ladder, and the crates */
    for (const p of L.plats.filter(p => p.look === 'landing').sort((a, b) => b.y - a.y)) {
      const right = p.x1 === 1460, wallX = right ? 1460 : 1184, d = right ? -1 : 1;
      // Closed service windows indicate access to the landings; open shop windows keep their existing geometry.
      side(wallX, p.y - 118, p.y, CREAM, -27, 22);
      side(wallX, p.y - 112, p.y - 4, '#465a69', -22, 17);
      line(wallX-22,p.y-60-7,wallX+17,p.y-60+6,CREAM,2);
      for (const dz of [-18,18]) { line(wallX+dz,p.y+34+dz/3, wallX+d*53+dz,p.y+5+dz/3,STEEL,3); }
      LOOK.landing(p);
    }
    for (const c of L.climbs.filter(c => c.look !== 'pipe')) { for (let y = c.y0 - 26; y < c.y1 + 10; y += 15) line(c.x - 12, y - 4, c.x + 12, y + 4, STEEL, 2); for (const z of [-13, 13]) pane(c.x + z - 2, c.y0 - 34 + z / 3, c.x + z + 2, c.y1 + 4 + z / 3, STEEL); }
    put(0, 1184, 1460);
    for (const p of L.plats.filter(p => p.look === 'sill')) LOOK.sill(p, 0);
    /* what goes over the cat: the near halves of the walls it can walk up to, and the cut edges */
    const front = layer(L), near = (x, h1, h0) => { const y0 = up(h1), y1 = up(h0); g.save(); g.beginPath(); g.moveTo(x - ox, y0); g.lineTo(x + 31 - ox, y0 + 10); g.lineTo(x + 31 - ox, y1 + 10); g.lineTo(x - ox, y1); g.clip(); g.drawImage(flat, 0, 0); g.restore(); };
    near(1130, 754, TWO + HEAD); near(1130, TWO + SILL, 130); near(1130, 44, 0); near(770, CEIL, 0); near(1460, 754, 0);
    const cut = (x0, h1, x1, h0, c = CUT) => pane(x0, up(h1) + 10, x1, up(h0) + 10, c);
    cut(400, 754, 424, TWO + HEAD); cut(400, TWO + SILL - 5, 424, ONE + HEAD); cut(400, ONE + SILL - 5, 424, 130); cut(400, 26, 424, -24); cut(1160, 754, 1184, TWO + HEAD); cut(1160, TWO + SILL - 5, 1184, 130); cut(1160, 39, 1184, -24); cut(800, CEIL, 824, -24); cut(400, 0, 1184, -24); cut(400, 754, 1184, 730);
    for (const h of [ONE, TWO]) cut(424, h, 1160, h - 24, '#6b4a3a'); for (const w of L.walls.filter(w => w.use === 'drop ceiling')) cut(w.x0 + (w.x0 > 424 ? 30 : 0), TILES, w.x1 + 30, CEIL, '#e6e0d2'); cut(544, 118, 552, 0, '#6b452e'); cut(1490, 754, L.w, -24, CUT); cut(L.left, 0, 400, -24, '#57506e'); cut(1184, 0, 1490, -24, '#57506e');
    /* the glass of the display window */
    g.fillStyle = GLASS; for (let z = -30; z < 30; z++) g.fillRect(X + z - ox, Math.round(up(130) + z / 3), 1, 104); line(340, up(130) - 10, 400, up(130) + 10, CREAM); for (const [x, y] of [[352, 60], [362, 72]]) line(x, up(y + 40), x + 16, up(y + 4), 'rgba(255,255,255,.5)', 2);
    /* the roof: a low edge all round */
    quad([[314, T - 34], [1114, T - 34], [1192, T - 8], [392, T - 8]], tone(STONE, -.35)); quad([[314, T - 34], [392, T - 8], [392, T + 12], [314, T - 14]], tone(STONE, -.15)); pane(392, T - 8, 1192, T + 12, STONE); pane(960, T - 76, 1000, T - 18, BRICK); pane(956, T - 82, 1004, T - 74, STONE);
    const lids = {};
    { const [x0, y0, x1, y1] = L.parlor.lid; lids.parlor = layer(L); rect(x0, y0, x1, y1, 'rgba(22,20,44,.93)'); }
    { const [x0, y0, x1, y1] = L.space.lid; lids.space = layer(L); rect(x0, y0, x1, y1, '#e6e0d2'); line(x0, y1 - 6, x1, y1 - 6, '#a39c8f'); for (let x = x0 + 60; x < x1; x += 96) rect(x, y0 + 8, Math.min(x1, x + 60), y0 + 9, '#d3ccbc'); for (const x of [600, 870]) { pane(x, y0 + 14, x + 34, y0 + 34, '#a39c8f'); for (let y = y0 + 18; y < y0 + 32; y += 4) rect(x + 3, y, x + 32, y + 1, K); } }
    return { flat, front, lids };
  }
  const ease = u => u * u, clip = u => Math.max(0, Math.min(1, u)), mix = (a, b, u) => a + (b - a) * u;
  /* the things the cat can knock, at t frames since it hit them. 0: not yet. n: how far it is rocking */
  const THING = {
    /* a window hinged at its top, seen from the side. It rattles against its catch, and once bumped it swings in and up and stays open */
    swing: (p, t, n) => { const u = clip(t / 16), a = t ? mix(.1, 1.5, 1 - (1 - u) ** 2) + (t > 16 && t < 60 ? Math.sin((t - 16) / 5) * (60 - t) / 400 : 0) : .07 + n * .05, len = p.y - p.top - 4, at = (k, z) => [p.x + Math.sin(a) * len * k + z, p.top + 2 + Math.cos(a) * len * k + z / 3]; quad([at(0, -17), at(0, 17), at(1, 17), at(1, -17)], CREAM); quad([at(.08, -12), at(.08, 12), at(.46, 12), at(.46, -12)], '#7fa8c4'); quad([at(.54, -12), at(.54, 12), at(.92, 12), at(.92, -12)], '#7fa8c4'); },
    /* a ceiling tile. It hangs crooked in its frame, tips at one end and falls flat on the floor. wait: it gives way that many frames after the cat steps on it */
    tile: (p, t, n) => { const [a, b] = p.span, m = (a + b) / 2, q = Math.max(0, t - (p.wait || 0)), d = p.turn, y0 = up(TILES - 3), u = clip(q / 28), y = mix(y0, p.floor - 4, ease(u)), x = mix(m, p.to, u), r = t ? q ? Math.sin(u * Math.PI) * .9 * d : Math.sin(t * 1.4) * .05 + .06 * d : (.07 + n * .035) * d, w = 24, C = Math.cos(r) * w, S = Math.sin(r) * w, at = (k, z, h) => [x + k * C + z, y + k * S + z / 3 + h]; quad([at(-1, -29, -3), at(1, -29, -3), at(1, 29, -3), at(-1, 29, -3)], '#d8d2c4'); quad([at(-1, 29, -3), at(1, 29, -3), at(1, 29, 4), at(-1, 29, 4)], '#fffaf0'); }
  };
  const onto = (c, fn) => { const o = g, x = ox; g = c; ox = 0; fn(); g = o; ox = x; };
  const thing = (c, p, t, n) => onto(c, () => THING[p.look](p, t, n));
  /* a wobbly shelf with its china. f: 0 waiting, above 0 shaking for that many frames, below 0 fallen, until it is back at 0. back: how long it stays away */
  const plates = p => { const n = Math.round((p.x1 - p.x0 - 8) / 13); return Array.from({ length: n }, (_, i) => [p.x0 + 6 + (i + .5) * (p.x1 - p.x0 - 12) / n, i % 3]); };
  const china = (x, y, k) => { if (k === 1) { pane(x - 4, y - 9, x + 4, y - 1, '#9cc9dc'); pane(x + 4, y - 7, x + 7, y - 3, '#9cc9dc'); } else { ell(x, y - 8, 6, 7, k ? '#f3e6ee' : '#f7f3e4'); ell(x, y - 8, 3, 4, k ? '#d890a8' : '#7fa8d0', null); } };
  const shelf = (c, p, f, back, calm) => onto(c, () => { const q = f < 0 ? back + f : 0, gone = f < 0 && f <= -24, sh = f > 0 && !calm ? (f % 4 < 2 ? 1 : -1) : 0;
    for (const x of [p.x0 + 8, p.x1 - 10]) { line(x - 24, p.y + 2, x - 24, p.y + 16, K, 3); line(x - 24, p.y + 16, x - 8, p.y + 4, K, 2); }
    if (!gone) { g.save(); if (f < 0) g.globalAlpha = 1 + f / 24; const y = p.y + (f > 0 ? 1 : 0); box(p.x0 + sh, y, p.x1 + sh, y + 5, PALE, 36); for (const [x, k] of plates(p)) china(x - 12 - sh, y - 4, k); g.restore(); }
    if (f < 0) { const fall = p.land - p.y, y = Math.min(fall, 520 * (q / 60) ** 2 * 1.4), down = y >= fall, a = clip(2.4 - q / 32); if (a > 0) { g.save(); g.globalAlpha = Math.min(1, a); const m = (p.x0 + p.x1) / 2; for (const d of [-1, 1]) { const x = m + d * (p.x1 - p.x0) / 4, t = down ? 0 : d * Math.min(.5, q / 40), w = (p.x1 - p.x0) / 4 - 1; quad([[x - w - 12, p.y + y - w * t - 4], [x + w - 12, p.y + y + w * t - 4], [x + w + 12, p.y + y + w * t + 4], [x - w + 12, p.y + y - w * t + 4]], PALE); } if (!down) for (const [x, k] of plates(p)) china(x - 12 + (x - m) * q / 90, p.y - 8 + y, k); g.restore(); } } });
  /* a cuckoo clock on the back wall. out: how far the bird is out of its door, 0 to 1. n: the pendulum */
  const cuckoo = (c, { x, h }, out, n) => onto(c, () => { const y = up(h) - 10; line(x, y + 14, x + n * 5, y + 34, '#ffd98c'); ell(x + n * 5, y + 36, 3, 3, '#ffd98c'); quad([[x - 16, y - 18], [x, y - 30], [x, y - 30], [x + 16, y - 18]], '#5f4030'); pane(x - 12, y - 18, x + 12, y + 14, '#a8744a'); ell(x, y + 4, 7, 7, CREAM); line(x, y + 4, x, y - 1); line(x, y + 4, x + 4, y + 4); pane(x - 4, y - 15, x + 4, y - 6, DARK); if (out > 0) { const q = Math.round(out * 11); ell(x + 2 + q, y - 10, 4, 3, '#5f8fc0'); rect(x + 6 + q, y - 11, x + 10 + q, y - 9, '#f0bc4e'); } });
  /* a pigeon on a rail. up: how far it has flown, in frames */
  const pigeon = (c, x, y, d, up, T) => { const o = g, q = ox; g = c; ox = 0; if (up) { const f = T % 8 < 4; ell(x, y - 7, 7, 4, '#8f8aa8'); ell(x + 7 * d, y - 9, 3, 3, '#6f6c90'); quad([[x - 4, y - 8], [x + 4, y - 8], [x + 1, y + (f ? -18 : 2)], [x - 6, y + (f ? -18 : 2)]], '#c3bfd2'); } else { ell(x, y - 6, 7, 5, '#8f8aa8'); ell(x + 6 * d, y - 13, 3, 3, '#6f6c90'); rect(x + (d > 0 ? 9 : -11), y - 13, x + (d > 0 ? 11 : -9), y - 11, '#f0bc4e'); rect(x - 2, y - 1, x + 2, y + 1, '#d9695a'); } g = o; ox = q; };
  return { paint, thing, shelf, cuckoo, pigeon, K };
})();
