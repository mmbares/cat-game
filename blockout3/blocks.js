/* Draws a level in plain shapes, straight from its data, so a new level can be played before anything is painted. This version knows a house
   with two floors, stairs and curtains. Same viewing direction as the finished art: depth runs up and to the left, 3 across for every 1 up.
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
    legs: (p, b) => { legs(p, b, 24, 6); if (/hall/.test(p.use)) { box(p.x1 - 26, p.y - 7, p.x1 - 8, p.y - 1, 10, '#c9d8cd'); } },
    gbench: (p, b) => { const a = p.x0 - 14, c = p.x1 - 12; for (const x of [a + 3, c - 6]) bar(x, p.y - 28, x, p.y + 2, C.back, 3); for (const h of [30, 18]) box(p.x0 - 10, p.y - h, p.x1 - 10, p.y - h + 8, 6, C.back); legs(p, b, 24, 5); },
    armchair: (p, b) => { box(p.x0 - 6, p.y, p.x1 + 2, b - 6, 12, C.back); box(280, up(50), 294, b, 30); box(236, up(35), 281, b, 30); box(222, up(50), 236, b, 30); },
    bookcase: (p, b) => { soft(p.x0 + 14, p.y - 96, p.x1 - 34, p.y - 40, .08); box(p.x0, p.y, p.x1, b, 24); const m = (p.x0 + p.x1) / 2 + 12; for (const [y0, y1] of [[10, 34], [40, 66]]) for (const [a, c] of [[p.x0 + 17, m - 2], [m + 2, p.x1 + 7]]) { rect(a, p.y + y0, c, p.y + y1, '#33505a'); let x = a + 2, i = (a + y0) % 5; while (x < c - (y0 < 20 ? 8 : 16)) { const w = 4 + (i * 3) % 4, h = 15 + (i * 5) % 7; rect(x, p.y + y1 - h, x + w, p.y + y1, ['#7fa0a8', '#c9d8cd', '#b58d7b', '#8fb08c', '#dfe7dc'][i++ % 5]); x += w + 1; } } },
    piano: (p, b) => { box(p.x0, p.y, p.x1, b, 16, '#6d8a88'); quad([[p.x0 + 44, p.y + 12], [p.x1 - 30, p.y + 12], [p.x1 - 26, p.y + 33], [p.x0 + 48, p.y + 33]], '#fffdf0'); for (const y of [17, 22, 27]) line(p.x0 + 52, p.y + y, p.x1 - 34, p.y + y, '#b9c2b4'); },
    keys: (p, b) => { for (const x of [p.x0 + 14, p.x1 + 6]) bar(x, p.y + 12, x, b + 3, '#6d8a88', 5); box(p.x0, p.y, p.x1, p.y + 11, 30, '#6d8a88'); for (let y = -4; y <= 3; y++) rect(p.x0 + 3 + y * 3, p.y + y, p.x1 - 3 + y * 3, p.y + y + 1, '#fffdf0'); for (let i = 1; i < 15; i++) { const x = p.x0 + 3 + i * 8; line(x - 12, p.y - 4, x + 9, p.y + 3, '#9fb1a8'); if (i % 7 !== 3 && i % 7 !== 0) line(x - 12, p.y - 4, x - 3, p.y - 1, K, 3); } },
    bench: (p, b) => legs(p, b + 4, 18, 5),
    sill: p => box(p.x0 - 4, p.y, p.x1 + 4, p.y + 4, 14),
    cbox: p => box(p.x0, p.y, p.x1, p.y + 12, 22, WOOD),
    frame: p => { const y1 = p.y + 40; box(p.x0, p.y, p.x1, y1, 12, WOOD); rect(p.x0 + 10, p.y + 7, p.x1 + 3, y1 - 3, '#dfe7dc'); ell((p.x0 + p.x1) / 2 + 6, p.y + 17, 4, 5, '#7f998f', null); rect(p.x0 + 14, p.y + 24, p.x1 - 1, y1 - 3, '#7f998f'); },
    basket: (p, b) => { box(p.x0, p.y, p.x1, b, 24); for (const [dx, w, h, c] of [[-3, 16, 6, '#c9d8cd'], [11, 14, 8, '#9fc0bd'], [22, 14, 5, '#dfe7dc']]) ell(p.x0 + dx + 4, p.y - 2, w / 2, h / 2 + 1, c, '#6b8a83'); for (let y = p.y + 10; y < b - 2; y += 7) for (let x = p.x0 + 17; x < p.x1 + 6; x += 8) rect(x, y, x + 4, y + 3, C.side); },
    nightstand: (p, b) => { box(p.x0, p.y, p.x1, b, 24); for (const y of [12, 28]) { rect(p.x0 + 16, p.y + y, p.x1 + 8, p.y + y + 12, '#b9cbc1'); rect((p.x0 + p.x1) / 2 + 9, p.y + y + 5, (p.x0 + p.x1) / 2 + 15, p.y + y + 7, '#5d776f'); } },
    headboard: (p, b) => box(p.x0, p.y, p.x1, b, 30, WOOD), footboard: (p, b) => box(p.x0, p.y, p.x1, b, 30, WOOD),
    bed: (p, b) => { box(p.x0, p.y + 24, p.x1, b - 8, 30, WOOD); box(p.x0, p.y, p.x1, p.y + 25, 30, '#9fc0bd'); quad([[p.x1 - 46, p.y - 5], [p.x1 - 18, p.y - 5], [p.x1 + 10, p.y + 4], [p.x1 - 18, p.y + 4]], '#fffdf0'); line(p.x1 - 62, p.y - 5, p.x1 - 32, p.y + 5, '#7f998f'); line(p.x1 - 32, p.y + 5, p.x1 - 32, p.y + 29, '#7f998f'); },
    shelf: p => { let x = p.x0 + 24; for (const [w, h, c] of [[5, 17, '#7fa0a8'], [6, 14, '#c9d8cd'], [4, 18, '#b58d7b'], [7, 15, '#8fb08c'], [5, 17, '#dfe7dc']]) { rect(x + 9, p.y - h - 3, x + w + 11, p.y - 2, K); rect(x + 10, p.y - h - 2, x + w + 10, p.y - 2, c); x += w + 1; } box(p.x0, p.y, p.x1, p.y + 5, 22); },
    wardrobe: (p, b) => { box(p.x0, p.y, p.x1, b, 30); const m = (p.x0 + p.x1) / 2 + 15; for (const [a, c] of [[p.x0 + 21, m - 3], [m + 3, p.x1 + 9]]) { rect(a, p.y + 14, c, b - 24, '#b9cbc1'); for (const q of [[a, p.y + 14, c, p.y + 14], [a, b - 24, c, b - 24], [a, p.y + 14, a, b - 24], [c, p.y + 14, c, b - 24]]) line(...q, '#7f998f'); } line(p.x0 + 15, b - 17, p.x1 + 15, b - 17, '#7f998f'); for (const x of [m - 9, m + 6]) rect(x, p.y + 78, x + 3, p.y + 84, '#5d776f'); },
    step2: p => box(p.x0, p.y, p.x1, p.y + 14, 30)
  };
  /* a gate runs from the back of the stairs to the front. part 0 is its far half, 1 its near half */
  const gate = (p, b, part) => { const m = (p.x0 + p.x1) / 2, at = k => [m - 18 + k * 6, -6 + k * 2]; for (let k = part ? 3 : 0; k <= (part ? 6 : 3); k++) { const [x, d] = at(k), w = k % 6 ? 1 : 2; rect(x - w, p.y + d, x + w + 1, b + d, K); rect(x - w + 1, p.y + d, x + w, b + d, '#fffdf0'); } for (const y of [p.y, b - 7]) { const [x0, d0] = at(part ? 3 : 0), [x1, d1] = at(part ? 6 : 3); for (let k = -1; k < 5; k++) line(x0 - 1, y + d0 + k, x1 + 1, y + d1 + k, k < 0 || k > 3 ? K : '#fffdf0'); } };
  const near = (x0, y0, x1, y1) => { quad([[x0, y0 + 1], [x0 + 15, y0 + 5], [x0 + 15, y1 + 5], [x0, y1]], C.side); quad([[x0 + 15, y0 + 5], [x1 + 15, y0 + 5], [x1 + 15, y1 + 5], [x0 + 15, y1 + 5]], C.face); };
  const curtain = (c, L) => { const box = c.top !== undefined, y0 = box ? c.y0 + 8 : up(520) - 6, y1 = c.y1 + 1, w = 15; for (let y = y0; y <= y1; y++) { const u = (y - y0) / (y1 - y0), a = Math.round(w - 3 * Math.sin(u * 3.1) + 2 * u); rect(c.x - a - 1, y, c.x + a + 1, y + 1, K); rect(c.x - a, y, c.x + a, y + 1, CLOTH); for (const k of [-.62, -.15, .34, .75]) rect(c.x + Math.round(a * k), y, c.x + Math.round(a * k) + 2, y + 1, FOLD); rect(c.x - a, y, c.x - a + 2, y + 1, HEM); } rect(c.x - w, y1 - 5, c.x + w, y1 - 3, HEM); rect(c.x - w, y1, c.x + w, y1 + 1, K); if (!box) { rect(c.x - 20, y0 - 3, c.x + 20, y0 + 1, K); rect(c.x - 19, y0 - 2, c.x + 19, y0, C.top); } };
  const layer = L => { const cv = document.createElement('canvas'); cv.width = L.w - L.left; cv.height = L.h; g = cv.getContext('2d'); ox = L.left; return cv; };
  function paint(L) {
    const G = up(-20), F = up(0), T = up(520), u = up(U), R1 = 1290, [oh, ol] = L.opening, flat = layer(L);
    rect(L.left, 0, L.w, L.h, C.sky); for (const [x, y, a] of [[-240, 60, 60], [-180, 48, 40], [420, 40, 56], [1010, 52, 50]]) ell(x, y, a, 11, C.far, null);
    rect(L.left, G - 10, L.w, G + 10, C.grass); line(L.left, G - 10, L.w, G - 10, C.leafD); for (let x = L.left + 7; x < L.w; x += 23) rect(x, G - 6 + (x * 7 + 7000) % 13, x + 5, G - 5 + (x * 7 + 7000) % 13, C.leaf);
    rect(L.left, G + 10, L.w, G + 24, C.soil); line(L.left, G + 10, L.w, G + 10); rect(L.left, G + 24, L.w, L.h, C.earth);
    const trees = n => { const [x1, h] = L.trees; for (let x = x1 - 22, i = 0; x > L.left - 40 && i < n; x -= 37, i++) { const y0 = up(h) + (i % 2) * 26; for (let y = y0; y < G + 7; y++) { const q = y - y0, a = Math.round(Math.min(23, 2 + q * .2) + (q % 13) * .42 - 2); if (a < 1) continue; rect(x - a - 1, y, x + a + 1, y + 1, K); rect(x - a, y, x + a, y + 1, C.leafD); rect(x - a, y, x - Math.round(a * .35), y + 1, '#486f5a'); if (q % 13 < 2) rect(x - Math.round(a * .2), y, x + a - 2, y + 1, C.leaf); } } }; trees(99);
    /* back walls and floors */
    rect(-2, T - 10, 670, u - 10, '#536a80'); rect(-2, up(250) - 10, 670, F - 10, C.room); rect(718, T - 10, 1260, F - 10, '#3f6d74');
    for (const [a, b, y] of [[-2, 670, F], [718, 1260, F], [-2, 670, u], [718, FOOT - 30, u]]) { rect(a, y - 10, a + 60, y + 10, C.floor); rect(a, y - 106, b, y - 102, 'rgba(255,255,255,.10)'); quad([[a, y - 10], [b, y - 10], [b + 60, y + 10], [a + 60, y + 10]], C.floor, false); line(a, y - 10, b, y - 10); }
    rect(718, up(250) - 10, FOOT - 30, u - 10 + 20, C.slab);
    rect(718, u - 10, 778, u + 10, C.floor); quad([[718, u - 10], [FOOT - 30, u - 10], [FOOT + 30, u + 10], [778, u + 10]], C.floor, false); line(718, u - 10, FOOT - 30, u - 10); line(FOOT - 30, u - 10, FOOT + 30, u + 10);
    ell(230, F + 2, 120, 7, 'rgba(255,255,255,.14)', 'rgba(255,255,255,.2)'); ell(320, u + 1, 84, 7, 'rgba(255,255,255,.14)', 'rgba(255,255,255,.2)'); ell(796, F + 1, 42, 6, 'rgba(255,255,255,.14)', 'rgba(255,255,255,.2)');
    { const [a, b, y0, y1] = [758, 818, up(154) - 8, F - 10]; soft(a, y0, b, y1, .1); for (const [q, r] of [[8, 60], [70, 138]]) { soft(a + 9, y0 + q, a + 27, y0 + r, .06); soft(b - 27, y0 + q, b - 9, y0 + r, .06); } rect(b - 8, y0 + 74, b - 4, y0 + 78, 'rgba(255,255,255,.5)'); }
    for (const [a, b, h0, h1] of L.windows) { const q = [a - 18, up(h1) - 7, b - 14, up(h0) - 5]; rect(q[0] - 3, q[1] - 3, q[2] + 3, q[3] + 3, K); rect(q[0] - 2, q[1] - 2, q[2] + 2, q[3] + 2, C.frame); rect(...q, '#f3dca0'); rect((q[0] + q[2] >> 1) - 1, q[1], (q[0] + q[2] >> 1) + 1, q[3], C.frame); rect(q[0], (q[1] + q[3] >> 1) - 1, q[2], (q[1] + q[3] >> 1) + 1, C.frame); }
    /* the side of each wall that faces us, with its openings lit: light is the way on */
    const panel = (x, y0, y1, c) => quad([[x - 30, y0 - 10], [x + 30, y0 + 10], [x + 30, y1 + 10], [x - 30, y1 - 10]], c), lit = (x, y0, y1) => quad([[x - 21, y0 - 7], [x + 30, y0 + 10], [x + 30, y1 + 10], [x - 21, y1 - 7]], C.lit);
    panel(-20, T, G, C.out); lit(-20, up(oh), up(ol)); for (const w of L.between) { panel(w.x, up(w.h1), up(w.h0), C.inner); lit(w.x, up(w.open), up(w.h0)); } panel(R1, T, F, C.inner);
    /* everything the cat can stand on or climb. Upstairs and downstairs never overlap, so each kind only needs right to left */
    const base = p => p.x1 < -20 ? G : p.y < u && p.x0 < FOOT ? u : F, back = /^(sill|cbox|frame|shelf|armchair|bookcase|piano)$/, all = L.plats.filter(p => LOOK[p.look]).sort((a, b) => b.x0 - a.x0);
    for (const p of all.filter(p => p.look === 'sill')) LOOK.sill(p); for (const c of L.climbs) curtain(c, L);
    box(TURN, up(LAND), R1, F); for (const p of L.plats.filter(p => p.look === 'step').reverse()) box(p.x0, p.y, p.x1, F); { const x = 1130, y = up(82); quad([[x + 15, y], [x + 60, y], [x + 60, F + 1], [x + 15, F + 1]], '#b9cbc1', false); for (const q of [[x + 15, y, x + 60, y], [x + 15, y, x + 15, F + 1], [x + 60, y, x + 60, F + 1]]) line(...q, '#7f998f'); rect(x + 20, y + 40, x + 23, y + 46, '#5d776f'); }
    for (const p of all.filter(p => back.test(p.look) && p.look !== 'sill')) LOOK[p.look](p, base(p)); for (const p of all.filter(p => !back.test(p.look))) LOOK[p.look](p, base(p));
    for (const p of L.plats.filter(p => p.look === 'gate')) gate(p, base(p), 0); box(-36, up(ol), 40, up(ol) + 5, 18);
    /* the roof, seen from above, and its left end */
    quad([[-50, up(540) - 10], [10, up(540) + 10], [10, T + 10], [-50, T - 10]], '#365863');
    quad([[-50, up(540) - 10], [R1 - 12, up(540) - 10], [R1 + 48, up(540) + 10], [10, up(540) + 10]], C.inner);
    const front = layer(L);
    /* near halves: walls first, then the stairs, the gates and the cut edges of the floors */
    const post = (x, y0, y1, c) => { quad([[x, y0], [x + 30, y0 + 10], [x + 30, y1 + 10], [x, y1]], c, false); line(x + 30, y0 + 10, x + 30, y1 + 10); rect(x + 30, y0 + 10, x + 48, y1 + 10, C.cut); line(x + 30, y0 + 10, x + 30, y1 + 10); line(x + 48, y0 + 10, x + 48, y1 + 10); }, edge = (x, y) => { line(x, y, x + 30, y + 10); line(x + 30, y + 10, x + 48, y + 10); };
    trees(1);          // the tree nearest the lawn: the cat goes in among its branches
    post(-20, T, up(oh), C.out); edge(-20, up(oh)); post(-20, up(ol) + 6, G, C.out); for (const w of L.between) { post(w.x, up(w.h1), up(w.open), C.inner); edge(w.x, up(w.open)); } post(R1, T, G, C.inner);
    near(TURN, up(LAND), R1 - 0, F); for (const p of L.plats.filter(p => p.look === 'step').reverse()) near(p.x0, p.y, p.x1, F); g.drawImage(flat, 1145 - ox, up(82), 47, 83, 1145 - ox, up(82), 47, 83); rect(R1 + 30, up(LAND), R1 + 48, G + 10, C.cut); line(R1 + 30, up(LAND), R1 + 30, G + 10);
    for (const p of L.plats.filter(p => p.look === 'gate')) gate(p, base(p), 1);
    for (const [a, b, y0, y1] of [[10, R1 + 48, up(540), T], [28, FOOT + 30, u, up(U - 20)], [10, R1 + 48, F, G]]) quad([[a, y0 + 10], [b, y0 + 10], [b, y1 + 10], [a, y1 + 10]], C.slab);
    return { flat, front };
  }
  return { paint, K };
})();
