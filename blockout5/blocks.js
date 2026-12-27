/* Draws a level in plain shapes, straight from its data, so a new level can be played before anything is painted. This version knows a house that is
   being renovated: broken floors, a scaffold, furniture under dust sheets. Same viewing direction as the finished art: depth runs up and to the left,
   3 across for every 1 up. The cat walks halfway back, so paint() makes two pictures: flat goes behind the cat, and front has the cut edges of the
   house and the near posts of the scaffold, which go over it. Things the cat can knock are drawn every frame by thing(), because they move. */
const BLOCKS = (() => {
  const K = '#16222c', CUT = '#4a3448', WOOD = '#c98f5a', NEW = '#e3b673', CLOTH = '#eee3d2', STEEL = '#93a0ab', BRICK = '#b9775f', DARK = '#4b2f3c';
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
  const sheeted = (p, b) => { box(p.x0, p.y, p.x1, b - 3, CLOTH); const n = Math.max(3, Math.round((p.x1 - p.x0) / 18)), w = (p.x1 - p.x0) / n; for (let i = 1; i < n; i++) line(p.x0 + 15 + i * w + (i % 2 ? 2 : -2), p.y + 12 + (i * 7) % 14, p.x0 + 15 + i * w, b, tone(CLOTH, -.22)); };
  const LOOK = {
    sheeted,
    crate: (p, b) => { box(p.x0, p.y, p.x1, b, '#b9824f'); for (let y = p.y + 13; y < b; y += 13) face(p.x0 + 1, y, p.x1 - 1, y + 1, '#7a5a40', 30, null); },
    lumber: (p, b) => { box(p.x0, p.y, p.x1, b, NEW); for (let y = p.y + 11; y < b - 3; y += 11) { line(p.x0 + 15, y + 5, p.x1 + 15, y + 5, '#8c5c38', 2); line(p.x0 - 15, y - 5, p.x0 + 15, y + 5, '#8c5c38'); } },
    sacks: (p, b) => { const n = Math.round((b - p.y) / 16); for (let i = 0; i < n; i++) { const y = b - (i + 1) * 16; box(p.x0 + (i % 2 ? 1 : 0), y, p.x1 - (i % 2 ? 0 : 1), y + 16, i % 2 ? '#d9cdb8' : '#cbbda6'); face(p.x0 + 12, y + 5, p.x1 - 12, y + 11, '#a5705e', 30, null); } },
    tiles: (p, b) => { box(p.x0, p.y, p.x1, b, '#a9b9bd'); for (let y = p.y + 7; y < b; y += 7) { line(p.x0 + 15, y + 5, p.x1 + 15, y + 5, '#6f8288'); line(p.x0 - 15, y - 5, p.x0 + 15, y + 5, '#5d7078'); } },
    trestle: (p, b) => legs(p, b)
  };
  /* a rounded or a square window in the back wall, 84 wide. The renovators have taken most of the glass out */
  const pane3 = ([x, h, round]) => { const x0 = x - 30, y1 = up(h) - 10, y0 = y1 - 120, shape = (e, c) => { for (let y = y0 - e; y < y1 + e; y++) { let w = 42 + e; if (round && y < y0 + 42) { const q = y0 + 42 - y; w = Math.sqrt(Math.max(0, (42 + e) ** 2 - q * q)); } rect(x0 + 42 - Math.round(w), y, x0 + 42 + Math.round(w), y + 1, c); } }; shape(5, K); shape(4, '#f3ead6'); shape(1, K); shape(0, '#ffd592'); pane(x0 - 7, y1, x0 + 91, y1 + 5, '#fff7e2'); };
  const layer = L => { const cv = document.createElement('canvas'); cv.width = L.w - L.left; cv.height = L.h; g = cv.getContext('2d'); ox = L.left; return cv; };
  const side = (x, y0, y1, c, k0 = -30, k1 = 30, e = K) => quad([[x + k0, y0 + k0 / 3], [x + k1, y0 + k1 / 3], [x + k1, y1 + k1 / 3], [x + k0, y1 + k0 / 3]], c, e);
  const bricks = (x0, y0, x1, y1, c) => { for (let y = y0 + 9, i = 0; y < y1; y += 9, i++) { rect(x0, y, x1, y + 1, c); for (let x = x0 + (i % 2) * 11; x < x1; x += 22) rect(x, y - 9, x + 1, y, c); } };
  function paint(L) {
    const flat = layer(L), T = up(690), F = up(0), X = 30, deep = 230, R1 = 1270, slabs = L.walls.filter(w => /^(first|top) floor$/.test(w.use)), open = w => [w.x0 > 90, w.x1 < 1260];
    /* golden hour: the sky, a low sun and the roofs across the street */
    const bands = ['#75709e', '#9a759c', '#bd7f95', '#dc9080', '#f0a872', '#f9c580', '#ffdc92']; bands.forEach((c, i) => rect(L.left, i * 118, L.w, i * 118 + 119, c)); ell(1352, 640, 30, 30, '#fff3c4', null);
    for (let x = L.left, i = 0; x < L.w; i++) { const w = 52 + (i * 37) % 50, h = 70 + (i * 53) % 46; rect(x, F - h, x + w, F, i % 2 ? '#a8788a' : '#93647e'); x += w; } rect(L.left, F - 60, L.w, L.h, '#8c7a80'); line(L.left, F - 60, L.w, F - 60, '#6d5a66'); rect(L.left, F + 34, L.w, L.h, '#5d4a58');
    /* the back wall: bare bricks, with old wallpaper left on them, and the pockets where the beams of the missing floors went */
    rect(54, T - 10, 1240, F - 10, BRICK); bricks(54, T - 10, 1240, F - 10, tone(BRICK, -.14));
    for (const [a, b, c, d, k] of [[54, 280, 640, 490, '#8fa394'], [950, 1240, 640, 490, '#c9a06a'], [54, 400, 420, 262, '#a4838f'], [930, 1240, 420, 262, '#8a9aa8'], [54, 380, 196, 10, '#d8b98a'], [1010, 1240, 196, 10, '#d8b98a']]) rect(a, up(c), b, up(d), k);
    for (const h of [ONE, TWO]) for (let x = 500; x < 850; x += 46) pane(x, up(h - 6) - 10, x + 18, up(h - 22) - 10, DARK); for (const w of L.windows) pane3(w);
    pane(590, up(ONE + 100) - 10, 690, up(ONE) - 10, '#e9d6b8'); pane(610, up(ONE + 74) - 10, 670, up(ONE) - 10, DARK);
    side(R1, T, F, tone(BRICK, -.25)); quad([[54, F - 10], [R1 - 30, F - 10], [R1 + 30, F + 10], [84, F + 10]], WOOD); for (let x = 130; x < R1; x += 58) line(x - 30, F - 10, x + 30, F + 10, tone(WOOD, -.2));
    /* the scaffold: far posts, a brace on each level, and two decks of planks */
    const D = L.plats.filter(p => p.look === 'deck'), post = (x, z, c) => pane(x + z - 2, up(TWO + 74) + z / 3, x + z + 2, F + z / 3, c); for (const x of [593, 727]) post(x, -26, tone(STEEL, -.25)); line(567, F - 9, 701, D[0].y, tone(STEEL, -.25), 3); line(701, D[0].y - 9, 567, D[1].y, tone(STEEL, -.25), 3);
    /* floor by floor from the bottom, and on each floor from right to left, so that nearer things cover what is behind them */
    const put = h => { for (const p of L.plats.filter(p => LOOK[p.look] && p.y < up(h) && p.y > up(h + 190)).sort((p, q) => q.x0 - p.x0)) LOOK[p.look](p, up(h)); };
    const slab = w => { box(w.x0, w.y0, w.x1, w.y1, WOOD, 60); const [a, b] = open(w); for (let x = w.x0 + 40; x < w.x1 - 10; x += 46) pane(x + 30, w.y0 + 14, x + 43, w.y0 + 30, NEW); for (let x = w.x0 + 58; x < w.x1; x += 58) line(x - 30, w.y0 - 10, x + 30, w.y0 + 10, tone(WOOD, .2)); if (w.x0 === 150 || w.x1 === 1130 || w.x0 === 1196) return; if (a) for (const [z, k] of [[-20, 14], [-4, 22], [14, 10]]) quad([[w.x0 + z - k, w.y0 + z / 3 - 1], [w.x0 + z, w.y0 + z / 3 - 1], [w.x0 + z + 9, w.y0 + z / 3 + 3], [w.x0 + z + 9 - k, w.y0 + z / 3 + 3]], '#a8744a'); if (b) for (const [z, k] of [[-20, 12], [-4, 24], [14, 14]]) quad([[w.x1 + z, w.y0 + z / 3 - 1], [w.x1 + z + k, w.y0 + z / 3 - 1], [w.x1 + z + 9 + k, w.y0 + z / 3 + 3], [w.x1 + z + 9, w.y0 + z / 3 + 3]], '#a8744a'); };
    put(0); for (const h of [ONE, TWO]) { for (const w of slabs.filter(w => w.y0 === up(h)).sort((a, b) => b.x0 - a.x0)) slab(w); const d = D.find(p => Math.abs(p.y - up(h)) < 50); box(d.x0, d.y, d.x1, d.y + 7, '#d8a865', 52); for (const z of [-9, 9]) line(d.x0 + z, d.y + z / 3, d.x1 + z, d.y + z / 3, '#a87849'); put(h); }
    /* the long side of the house: three more rooms deep, with its windows boarded up */
    const at = (k, h) => [X - k, up(h) - k / 3]; quad([at(deep, 704), at(-30, 704), at(-30, 0), at(deep, 0)], tone(BRICK, -.18)); for (let h = 12; h < 700; h += 12) line(...at(deep, h), ...at(-30, h), tone(BRICK, -.3));
    for (const f of [0, ONE, TWO]) for (const k of [30, 100, 170]) { quad([at(k + 40, f + 160), at(k, f + 160), at(k, f + 60), at(k + 40, f + 60)], DARK); for (const h of [74, 104, 134]) quad([at(k + 44, f + h + 16), at(k - 4, f + h + 16), at(k - 4, f + h), at(k + 44, f + h)], NEW); }
    const front = layer(L); near(1270);
    function near(x) { g.save(); g.beginPath(); g.moveTo(x - ox, T); g.lineTo(x + 31 - ox, T + 10); g.lineTo(x + 31 - ox, F + 10); g.lineTo(x - ox, F); g.clip(); g.drawImage(flat, 0, 0); g.restore(); }
    for (const w of slabs) { pane(w.x0 + 30, w.y0 + 10, w.x1 + 30, w.y1 + 10, tone(WOOD, -.3)); for (let x = w.x0 + 40; x < w.x1 - 10; x += 46) pane(x + 30, w.y0 + 14, x + 43, w.y0 + 30, NEW); }
    for (const x of [593, 727]) { post(x, 26, STEEL); pane(x + 18, F + 5, x + 34, F + 10, '#7a5a40'); } for (const d of D) { pane(d.x0 + 26, d.y + 9, d.x1 + 26, d.y + 16, '#b07c46'); }
    /* the cut edges of the walls, and what is left of the roof: a beam on each side and a few rafters */
    for (const [e, c] of [[1, K], [0, CUT]]) { rect(60 - e, T + 10 - e, 84 + e, F + 34 + e, c); rect(1300 - e, T + 10 - e, 1324 + e, F + 34 + e, c); rect(60, F + 10 - e, 1324, F + 34 + e, c); }
    for (const [a, b] of [[60, 440], [890, 1324]]) { for (let x = a + 10; x < b - 40; x += 88) quad([[x, T - 2], [x + 8, T - 2], [x - 16, T - 84], [x - 24, T - 84]], WOOD); pane(a, T - 4, b, T + 10, WOOD); }
    return { flat, front };
  }
  /* the things the cat can knock, at t frames since it hit them. 0: not yet. n: how far it is rocking */
  const ease = u => u * u, clip = u => Math.max(0, Math.min(1, u)), mix = (a, b, u) => a + (b - a) * u;
  /* a ladder from the side it is climbed on: two rails, one nearer than the other, and rungs between them. lean: how far its top is to the side */
  const rails = (x, y1, y0, lean = 0) => { for (let y = y1 - 14; y > y0 + 6; y -= 17) { const q = Math.round(lean * (y1 - y) / (y1 - y0)); line(x - 13 + q, y - 5, x + 13 + q, y + 4, K, 4); line(x - 13 + q, y - 4, x + 13 + q, y + 5, NEW, 2); } for (const z of [-15, 15]) quad([[x + z - 2 + lean, y0 + z / 3], [x + z + 3 + lean, y0 + z / 3], [x + z + 3, y1 + z / 3], [x + z - 2, y1 + z / 3]], z < 0 ? tone(NEW, -.2) : NEW); };
  /* a board on its end, tipping over around its foot. rungs: it is a ladder */
  const tip = (p, t, n, rungs) => { const u = clip(t / 26), over = t > 26 && t < 40 ? Math.abs(Math.sin((t - 26) / 14 * Math.PI)) * .03 : 0, d = p.dir, a = mix(.05, Math.PI / 2, ease(u)) - over + n * .03, flat = a > .6, len = p.len, dx = Math.sin(a) * len * d, dy = -Math.cos(a) * len, th = 6, z = 13;
    const B = [p.base, p.y], at = (k, o, m = 0) => [B[0] + dx * k + o - Math.cos(a) * th * m * d, B[1] + dy * k + o / 3 + (Math.sin(a)) * th * m];
    if (!rungs) { quad([at(0, -z), at(1, -z), at(1, z), at(0, z)], flat ? tone(NEW, .35) : NEW); quad([at(0, z), at(1, z), at(1, z, 1), at(0, z, 1)], flat ? NEW : tone(NEW, .25)); return; }
    const m = Math.round(len / 17); for (let i = 1; i < m; i++) { const q = at(i / m, -z), r = at(i / m, z); line(...q, ...r, K, 4); line(q[0] + 1, q[1] + 1, r[0] + 1, r[1] + 1, NEW, 2); } for (const o of [-z, z]) quad([at(0, o), at(1, o), at(1, o, .8), at(0, o, .8)], o < 0 ? tone(NEW, -.2) : NEW); };
  const THING = {
    ladder: (p, t, n) => { const u = ease(clip(t / 16)), hop = t > 16 && t < 26 ? Math.round(Math.sin((t - 16) / 10 * Math.PI) * 4) : 0, y = Math.round(mix(p.y, p.to, u)) - hop; rails(p.x, y, y - p.tall, t ? 0 : Math.round(3 + n * 3)); },
    board: (p, t, n) => tip(p, t, n), rungs: (p, t, n) => tip(p, t, n, true),
    /* a tool box that sticks out over the edge. It tips off, drops and settles */
    box: (p, t, n) => { const u = clip(t / 9), d = ease(clip((t - 6) / 18)), hop = t > 24 && t < 32 ? Math.round(Math.sin((t - 24) / 8 * Math.PI) * 3) : 0, a = t ? mix(.1, .45, clip(t / 12)) * (1 - clip((t - 14) / 10)) : .1 + n * .06, x = mix(p.x - 17, p.to - 17, u), y = p.y - 38 + d * (p.floor - p.y) - hop, c = '#4f8fa0';
      const px = t < 6 ? p.edge : x + 17, py = t < 6 ? p.y : y + 30, C = Math.cos(a), S = Math.sin(a), at = (q, r) => [px + (q - px) * C - (r - py) * S, py + (q - px) * S + (r - py) * C], q = (l, f, e) => quad(l.map(z => at(...z)), f, e), X = x + 34, Y = y + 38;
      q([[x - 12, y - 4], [x + 12, y + 4], [x + 12, Y + 4], [x - 12, Y - 4]], tone(c, -.25)); q([[x + 12, y + 4], [X + 12, y + 4], [X + 12, Y + 4], [x + 12, Y + 4]], c); q([[x - 12, y - 4], [X - 12, y - 4], [X + 12, y + 4], [x + 12, y + 4]], tone(c, .4)); q([[x + 12, y + 15], [X + 12, y + 15], [X + 12, y + 17], [x + 12, y + 17]], K, null); q([[x + 25, y + 12], [x + 33, y + 12], [x + 33, y + 21], [x + 25, y + 21]], '#ffd98c'); },
    /* a dust sheet, folded up on the edge of the wardrobe with one end hanging over. It slides off and hangs down the side */
    sheet: (p, t, n) => { const e = p.x, y = p.y, end = Math.round(mix(y + 16, p.foot, ease(clip(t / 34)))), sway = t > 30 && t < 60 ? Math.sin((t - 30) / 5) * (60 - t) / 15 : n * 1.5, c = tone(CLOTH, .3), h = Math.round(mix(12, 0, clip(t / 30))); if (h > 1) box(e + 4, y - h, e + 30, y, CLOTH, 24); quad([[e - 13, y - 5], [e + 14, y - 5], [e + 40, y + 4], [e + 13, y + 4]], c);
      quad([[e - 13, y - 4], [e + 13, y + 4], [e + 13 + sway, end + 4], [e - 13 + sway, end - 4]], c); for (const q of [-6, 1, 8]) line(e + q, y + 6 + q / 3, e + q + sway, end - 5 + q / 3, tone(CLOTH, -.2)); }
  };
  const thing = (c, p, t, n) => { const o = g, x = ox; g = c; ox = 0; THING[p.look](p, t, n); g = o; ox = x; };
  /* a pigeon on a window sill. up: how far it has flown, in frames */
  const pigeon = (c, x, y, d, up, T) => { const o = g, q = ox; g = c; ox = 0; if (up) { const f = T % 8 < 4; ell(x, y - 7, 7, 4, '#8f8aa8'); ell(x + 7 * d, y - 9, 3, 3, '#6f6c90'); quad([[x - 4, y - 8], [x + 4, y - 8], [x + 1, y + (f ? -18 : 2)], [x - 6, y + (f ? -18 : 2)]], '#c3bfd2'); } else { ell(x, y - 6, 7, 5, '#8f8aa8'); ell(x + 6 * d, y - 13, 3, 3, '#6f6c90'); rect(x + (d > 0 ? 9 : -11), y - 13, x + (d > 0 ? 11 : -9), y - 11, '#f0bc4e'); rect(x - 2, y - 1, x + 2, y + 1, '#d9695a'); } g = o; ox = q; };
  return { paint, thing, pigeon, K };
})();
