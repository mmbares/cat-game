/* Draws the test room in plain shapes, straight from its data. Things the cat can knock are drawn every frame, because they move.
   Same viewing direction as the finished art: depth runs up and to the left, 3 across for every 1 up. The cat walks halfway back. */
const BLOCKS = (() => {
  const K = '#16222c', C = { room: '#4d7366', deep: '#446759', floor: '#86a19b', earth: '#17333c', top: '#f3f2df', face: '#a8bdb1', side: '#7a958d', rope: '#d9b27a', ropeD: '#a67c48', ropeL: '#f3d9a4', card: '#cfa070', cardD: '#a87848', cardT: '#eccb9c', dark: '#22383c' };
  let g; const use = c => { g = c; };
  const rect = (x0, y0, x1, y1, c) => { g.fillStyle = c; g.fillRect(x0, y0, x1 - x0, y1 - y0); };
  const line = (x0, y0, x1, y1, c = K, w = 1) => { g.fillStyle = c; const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0)) || 1; for (let i = 0; i <= n; i++) g.fillRect(Math.round(x0 + (x1 - x0) * i / n), Math.round(y0 + (y1 - y0) * i / n), w, w); };
  /* four corners, filled row by row so the edges stay sharp */
  const quad = (p, c, edge = true) => { p = p.map(q => q.map(Math.round)); const ys = p.map(q => q[1]); g.fillStyle = c; for (let y = Math.min(...ys); y <= Math.max(...ys); y++) { const xs = []; p.forEach((a, i) => { const b = p[(i + 1) % 4]; if (a[1] === b[1]) { if (a[1] === y) xs.push(a[0], b[0]); } else if ((y - a[1]) * (y - b[1]) <= 0) xs.push(a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1])); }); if (xs.length) { const x = Math.round(Math.min(...xs)); g.fillRect(x, y, Math.round(Math.max(...xs)) - x + 1, 1); } } if (edge) p.forEach((a, i) => line(...a, ...p[(i + 1) % 4])); };
  /* a plain box: y0 is the top the cat stands on, d how deep it is */
  const box = (x0, y0, x1, y1, d = 30, c = C.face, s = C.side, t = C.top) => { const b = Math.round(d / 6), a = b * 3; quad([[x0 - a, y0 - b], [x0 + a, y0 + b], [x0 + a, y1 + b], [x0 - a, y1 - b]], s); quad([[x0 + a, y0 + b], [x1 + a, y0 + b], [x1 + a, y1 + b], [x0 + a, y1 + b]], c); quad([[x0 - a, y0 - b], [x1 - a, y0 - b], [x1 + a, y0 + b], [x0 + a, y0 + b]], t); };
  /* scratching-post rope: the one look that means the cat can kick off it. Seen from the front and on the slanting side */
  const wound = (x0, y0, x1, y1, lean) => { for (let x = x0; x < x1; x++) { const o = lean ? Math.round((x - x0) / 3) : 0; for (let y = y0; y < y1; y++) { const r = (y + (lean ? 0 : x % 6 < 3 ? 1 : 0)) % 6; rect(x, y + o, x + 1, y + o + 1, r === 5 ? C.ropeD : r === 0 ? C.ropeL : C.rope); } } for (let y = y0 + 26; y < y1 - 14; y += 58) for (let q = 0; q < 3; q++) line(x0 + 4 + q * 4, y + (lean ? 2 : 0), x0 + 1 + q * 4, y + 9 + (lean ? 2 : 0), '#fff6dc'); };
  const parcel = (x, y, w = 36, h = 30) => { box(x, y, x + w, y + h, 24, C.card, C.cardD, C.cardT); const m = x + w / 2 + 12; rect(m - 3, y + 5, m + 3, y + h + 4, '#e9d3ae'); quad([[m - 27, y - 4], [m - 21, y - 4], [m + 3, y + 4], [m - 3, y + 4]], '#fff3d6', false); };
  /* the same parcel turned by a round the point px, py: for things that lean, tip and fall */
  const tilted = (x, y, w, h, a, px, py) => { if (Math.abs(a) < .012) return parcel(Math.round(x), Math.round(y), w, h); const c = Math.cos(a), s = Math.sin(a), at = (u, v) => [px + (u - px) * c - (v - py) * s, py + (u - px) * s + (v - py) * c], q = (p, f, e) => quad(p.map(z => at(...z)), f, e), X = x + w, Y = y + h, m = x + w / 2 + 12;
    q([[x - 12, y - 4], [x + 12, y + 4], [x + 12, Y + 4], [x - 12, Y - 4]], C.cardD); q([[x + 12, y + 4], [X + 12, y + 4], [X + 12, Y + 4], [x + 12, Y + 4]], C.card); q([[x - 12, y - 4], [X - 12, y - 4], [X + 12, y + 4], [x + 12, y + 4]], C.cardT);
    q([[m - 3, y + 5], [m + 2, y + 5], [m + 2, Y + 3], [m - 3, Y + 3]], '#e9d3ae', false); q([[m - 27, y - 4], [m - 21, y - 4], [m + 3, y + 4], [m - 3, y + 4]], '#fff3d6', false); };
  const legs = (p, base, d = 26) => { const a = Math.round(d / 6) * 3; for (const x of [p.x0 - a + 2, p.x1 - a - 5]) { rect(x, p.y + 4, x + 4, base - 5, C.side); for (const e of [x, x + 4]) line(e, p.y + 4, e, base - 5); } for (const x of [p.x0 + a, p.x1 + a - 5]) { rect(x, p.y + 6, x + 5, base + 4, C.face); for (const e of [x, x + 5]) line(e, p.y + 6, e, base + 4); line(x, base + 4, x + 5, base + 4); } box(p.x0, p.y, p.x1, p.y + 7, d); };
  function paint(L) {
    const cv = document.createElement('canvas'), F = FLOOR; cv.width = L.w; cv.height = L.h; use(cv.getContext('2d'));
    rect(0, 0, L.w, L.h, C.room); for (const [a, b] of [[944, 1580], [2216, L.w]]) rect(a, 0, b, F - 10, C.deep); rect(0, F - 22, L.w, F - 10, 'rgba(255,255,255,.1)');
    rect(0, F - 10, L.w, F + 10, C.floor); for (let x = -20; x < L.w; x += 46) line(x, F - 10, x + 60, F + 10, '#7b9690'); line(0, F - 10, L.w, F - 10); rect(0, F + 10, L.w, L.h, C.earth); line(0, F + 10, L.w, F + 10);
    /* right to left, so nearer edges cover what is beside them */
    const all = [...L.walls.filter(w => w.look !== 'none' && !/end|duct/.test(w.use)).map(w => ({ ...w, wall: 1 })), ...L.plats.filter(p => !/none|floor/.test(p.look) && !L.walls.some(w => w.x0 === p.x0 && w.y0 === p.y)).map(p => ({ ...p }))].sort((a, b) => b.x0 - a.x0);
    /* the wall with the vent: solid all the way back, with a dark tunnel through it */
    { const o = L.walls.find(w => /over the duct/.test(w.use)), u = L.walls.find(w => /under the duct/.test(w.use)), y = o.y1; box(u.x0, u.y0, u.x1, u.y1, 30); quad([[o.x0 - 15, y - 5], [o.x0 + 15, y + 5], [o.x0 + 15, u.y0 + 5], [o.x0 - 15, u.y0 - 5]], C.dark); rect(o.x0 + 16, y + 5, o.x1 + 15, u.y0 + 5, C.dark); line(o.x0 + 15, u.y0 + 5, o.x1 + 15, u.y0 + 5); line(o.x1 + 15, y, o.x1 + 15, u.y0 + 5); box(o.x0, o.y0 - 10, o.x1, o.y1, 30); }
    for (const p of all) {
      if (!p.wall) { if (p.look === 'stool') legs(p, F); else if (p.look === 'ledge') box(p.x0, p.y, p.x1, p.y + 8, 24); else parcel(p.x0, p.y, p.x1 - p.x0, F - p.y); continue; }
      const slot = L.gaps.find(q => q.x0 === p.x0 && q.y0 === p.y1), hang = p.y0 <= 0, y0 = hang ? -20 : p.y0;
      if (slot) { quad([[p.x0 - 15, p.y1 - 5], [p.x0 + 15, p.y1 + 5], [p.x0 + 15, slot.y1 + 5], [p.x0 - 15, slot.y1 - 5]], C.dark, false); rect(p.x0 + 15, p.y1 + 5, p.x1 + 15, slot.y1 + 5, C.dark); }
      box(p.x0, y0, p.x1, p.y1);
      if (p.kick) { const s0 = y0 + 6, all = p.kick === true; if (p.kick !== 1) wound(p.x0 - 14, s0 - 5, p.x0 + 15, p.y1 - 5, true); if (p.kick !== -1) wound(p.x0 + 16, s0 + 4, p.x1 + 15, p.y1 + 5); }
      if (slot && p.x1 - p.x0 > 40) for (const x of [p.x0 + 16, p.x1 + 9]) { rect(x, p.y1 + 5, x + 6, slot.y1 + 5, C.face); line(x, p.y1 + 5, x, slot.y1 + 5); line(x + 6, p.y1 + 5, x + 6, slot.y1 + 5); }
      if (p.use === 'door with a cat flap') { for (const [a, b] of [[430, 300], [260, 130]]) line(p.x0 + 19, up(a), p.x0 + 19, up(b), '#7f998f'); quad([[p.x0 - 14, p.y1 - 5], [p.x0 + 14, p.y1 + 5], [p.x0 + 14, p.y1 + 9], [p.x0 - 14, p.y1 - 1]], '#d9695a'); }
      if (/cupboard|bookcase|shelf|wardrobe/.test(p.use)) { const n = Math.max(1, Math.round((p.y1 - p.y0) / 62)), h = (p.y1 - p.y0 - 8) / n, two = p.x1 - p.x0 > 90 ? 2 : 1, w = (p.x1 - p.x0 - 8) / two; for (let i = 0; i < n; i++) for (let j = 0; j < two; j++) { const x = Math.round(p.x0 + 20 + j * w), y = Math.round(p.y0 + 10 + i * h); for (const q of [[x, y, x + w - 3, y], [x, y + h - 5, x + w - 3, y + h - 5], [x, y, x, y + h - 5], [x + w - 3, y, x + w - 3, y + h - 5]]) line(...q.map(Math.round), '#7f998f'); } }
    }
    return cv;
  }
  /* the things the cat can knock, at t frames since it hit them. 0: not yet. n: a wobble, when it was batted from the side it can't fall to */
  const ease = u => u * u, clip = u => Math.max(0, Math.min(1, u)), mix = (a, b, u) => a + (b - a) * u;
  const THING = {
    /* a box that sticks out over the edge. It tips off, drops and settles */
    box: (p, t, n) => { const u = clip(t / 9), d = ease(clip((t - 6) / 18)), hop = t > 24 && t < 32 ? Math.round(Math.sin((t - 24) / 8 * Math.PI) * 3) : 0, lean = t ? mix(-.1, -.45, clip(t / 12)) * (1 - clip((t - 14) / 10)) : -.1 + n * .06, x = mix(p.x - 17, p.to - 17, u), y = p.y - 38 + d * (FLOOR - p.y) - hop; tilted(x, y, 34, 38, lean, t < 6 ? 304 : x + 17, t < 6 ? p.y : y + 30); },
    /* a long board that stands on its end and tips over to the right */
    board: (p, t, n) => { const u = clip(t / 26), over = t > 26 && t < 40 ? Math.abs(Math.sin((t - 26) / 14 * Math.PI)) * .03 : 0, a = mix(.07, Math.PI / 2, ease(u)) - over + n * .035, dx = Math.sin(a) * p.len, dy = -Math.cos(a) * p.len, x = p.base, y = p.y, th = 6; const tx = Math.cos(a) * th, ty = Math.sin(a) * th;
      const f = [12, 4], b = [-12, -4], B = [x, y], E = [x + dx, y + dy], at = (q, o, k = 0) => [q[0] + o[0] - tx * k, q[1] + o[1] - ty * k];
      quad([at(B, b), at(E, b), at(E, f), at(B, f)], a < .6 ? C.cardD : C.cardT); const Q = [at(B, f), at(E, f), [E[0] + f[0] - tx * (a < .6 ? 1 : 0) + (a < .6 ? 0 : 0), E[1] + f[1] + (a < .6 ? 0 : th)], [B[0] + f[0] - tx * (a < .6 ? 1 : 0), B[1] + f[1] + (a < .6 ? 0 : th)]]; quad(Q, C.card); },
    /* three parcels in a crooked stack. The bottom one is shoved a little way. The two on top stay together: they slide on, tip over its edge and drop down beside it */
    parcels: (p, t, n) => { const y = p.y, slow = u => 1 - (1 - u) ** 2, low = mix(684, 702, slow(clip(t / 7))), x = mix(686, 742, clip(t / 11)), d = ease(clip((t - 10) / 10)), hop = t > 20 && t < 27 ? Math.round(Math.sin((t - 20) / 7 * Math.PI) * 2) : 0, a = t ? .07 * Math.sin(clip((t - 5) / 15) * Math.PI) : .035 + n * .035, top = mix(5, 0, clip(t / 20)), base = y - 30 + d * 30 - hop;
      const pair = () => { const px = x + 36, py = base; tilted(x, base - 30, 36, 30, a, px, py); tilted(x + top, base - 60, 36, 30, a * 1.25, px, py); }, one = () => parcel(Math.round(low), y - 30); if (t < 11) { one(); pair(); } else { pair(); one(); } },
    /* a rolled-up rug that unrolls down the side of the wardrobe */
    rug: (p, t, n) => { const e = 900, y = p.y, u = clip((t - 10) / 24), end = mix(y, FLOOR - 4, u), r = Math.round(mix(9, 3, u)); if (t) { quad([[e - 38, y - 4], [e - 2, y - 4], [e + 15, y + 4], [e - 14, y + 4]], '#5f83a6'); const x0 = e - 6, x1 = e + 17; rect(x0, y - 2, x1, end, '#5f83a6'); for (let q = y + 8; q < end - 2; q += 14) { rect(x0, q, x1, q + 3, '#f3ead2'); rect(x0, q + 5, x1, q + 6, '#3f5f80'); } line(x0, y - 2, x0, end); line(x1, y - 2, x1, end); line(x0, end, x1, end); }
      if (t < 34) { const m = t ? mix(p.x, e + 6, clip(t / 10)) : p.x + n * 1.6; if (!t) quad([[m - 2, y - 5], [e - 6, y - 5], [e + 12, y + 3], [m + 14, y + 3]], '#5f83a6'); const yy = t > 10 ? end : y - 8; for (let k = 0; k <= 14; k++) { const x = m - 9 + k * 1.3, q = yy - 4 + k * .5; g.fillStyle = K; g.beginPath(); g.arc(Math.round(x), Math.round(q), r + 1, 0, 7); g.fill(); } for (let k = 0; k <= 14; k++) { const x = m - 9 + k * 1.3, q = yy - 4 + k * .5; g.fillStyle = k === 14 ? '#dfe6ea' : k % 7 === 2 ? '#f3ead2' : '#5f83a6'; g.beginPath(); g.arc(Math.round(x), Math.round(q), r, 0, 7); g.fill(); } if (r > 5) { const cx = Math.round(m + 9.2), cy = Math.round(yy + 3); g.strokeStyle = '#5f83a6'; g.lineWidth = 1.6; g.beginPath(); for (let k = 0; k <= 40; k++) { const w = k / 40 * Math.PI * 5, q = 1 + (r - 2) * k / 40; g[k ? 'lineTo' : 'moveTo'](cx + Math.cos(w) * q, cy + Math.sin(w) * q); } g.stroke(); } } },
    /* a vent cover that only leans against its hole: it falls flat on the floor */
    cover: (p, t, n) => { const u = clip(t / 16), a = mix(.12, Math.PI / 2, ease(u)) + n * .05, skew = (1 - u) * 4, h = 46, x = p.base, y = p.y, dx = -Math.sin(a) * h, dy = -Math.cos(a) * h; const b = [-13, -4], f = [13, 5], q = [[x + b[0], y + b[1]], [x + f[0], y + f[1]], [x + f[0] + dx, y + f[1] + dy + skew], [x + b[0] + dx, y + b[1] + dy - skew]]; quad(q, '#c3d6cc'); for (const k of [.2, .4, .6, .8]) line(...[mix(q[0][0], q[3][0], k) + 4, mix(q[0][1], q[3][1], k) + 1, mix(q[1][0], q[2][0], k) - 4, mix(q[1][1], q[2][1], k) - 1].map(Math.round), '#4f6b6c', 2); }
  };
  const thing = (c, p, t, n) => { use(c); THING[p.look](p, t, n); };
  return { paint, thing, K };
})();
