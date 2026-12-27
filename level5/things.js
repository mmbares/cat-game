/* Draws what the cat can knock into place, and the pigeons. They move, so they can't be part of the painted pictures.
   Same viewing direction as the paintings: depth runs up and to the left, 3 across for every 1 up. Every edge stays on whole pixels. */
const THINGS = (() => {
  const K = '#16222c', PINE = ['#a9784c', '#deb077', '#f0cc94', '#ffe9bd'], CLOTH = ['#a8968f', '#c4b3a4', '#dccdb6', '#efe2c8', '#fbf3dc', '#fffdf0'], TEAL = ['#2c6472', '#3f8796', '#69b0b4', '#a9dbd2'];
  let g; const R = Math.round, clip = u => Math.max(0, Math.min(1, u)), mix = (a, b, u) => a + (b - a) * u, ease = u => u * u;
  const rect = (x, y, w, h, c) => { g.fillStyle = c; g.fillRect(R(x), R(y), w, h); };
  const line = (x0, y0, x1, y1, c = K, w = 1) => { g.fillStyle = c; const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0)) || 1; for (let i = 0; i <= n; i++) g.fillRect(R(x0 + (x1 - x0) * i / n), R(y0 + (y1 - y0) * i / n), w, w); };
  /* four corners, filled row by row so the edges stay sharp */
  const quad = (p, c, edge = K) => { p = p.map(q => q.map(R)); const ys = p.map(q => q[1]); g.fillStyle = c; for (let y = Math.min(...ys); y <= Math.max(...ys); y++) { const xs = []; p.forEach((a, i) => { const b = p[(i + 1) % 4]; if (a[1] === b[1]) { if (a[1] === y) xs.push(a[0], b[0]); } else if ((y - a[1]) * (y - b[1]) <= 0) xs.push(a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1])); }); if (xs.length) { const x = R(Math.min(...xs)); g.fillRect(x, y, R(Math.max(...xs)) - x + 1, 1); } } if (edge) p.forEach((a, i) => line(...a, ...p[(i + 1) % 4], edge)); };
  const ell = (cx, cy, a, b, c) => { g.fillStyle = c; for (let y = -Math.floor(b); y <= Math.floor(b); y++) { const w = R(a * Math.sqrt(1 - (y / (b + .3)) ** 2)); g.fillRect(R(cx - w), R(cy + y), w * 2, 1); } };
  /* a ladder from the side it is climbed on: two rails, one nearer than the other, and rungs between them. lean: how far its top is to the side */
  const rails = (x, y1, y0, lean) => {
    for (let y = y1 - 14; y > y0 + 6; y -= 17) { const q = R(lean * (y1 - y) / (y1 - y0)); line(x - 13 + q, y - 5, x + 13 + q, y + 4, K, 4); line(x - 13 + q, y - 4, x + 13 + q, y + 5, PINE[1], 2); line(x - 13 + q, y - 4, x + 13 + q, y + 5, PINE[3]); }
    for (const z of [-15, 15]) { const at = (o, y) => [x + z + o + lean * (y1 - y) / (y1 - y0), y + z / 3]; quad([at(-2, y0), at(3, y0), at(3, y1), at(-2, y1)], z < 0 ? PINE[0] : PINE[1]); line(...at(-1, y0 + 1), ...at(-1, y1 - 1), z < 0 ? PINE[1] : PINE[3]); if (z > 0) line(...at(2, y0 + 1), ...at(2, y1 - 1), PINE[0]); for (let y = y1 - 14; y > y0 + 6; y -= 17) rect(...at(0, y), 1, 2, K); rect(...at(-1, y1 - 3), 4, 3, '#4b4a52'); }
  };
  /* a board on its end, tipping over around its foot. rungs: it is a ladder */
  const tip = (p, t, n, rungs) => {
    const u = clip(t / 26), over = t > 26 && t < 40 ? Math.abs(Math.sin((t - 26) / 14 * Math.PI)) * .03 : 0, d = p.dir, a = mix(.05, Math.PI / 2, ease(u)) - over + n * .03, flat = a > .6, len = p.len, dx = Math.sin(a) * len * d, dy = -Math.cos(a) * len, th = 6, z = 13;
    /* k: how far along it, o: how far toward us, m: how far through its thickness */
    const at = (k, o, m = 0) => [p.base + dx * k + o - Math.cos(a) * th * m * d, p.y + dy * k + o / 3 + Math.sin(a) * th * m];
    if (!rungs) {
      quad([at(0, -z), at(1, -z), at(1, z), at(0, z)], flat ? PINE[2] : PINE[1]);
      /* the grain, a crack at one end, and old nail holes */
      for (const [o, k0, k1, c] of [[-9, .06, .34, 1], [-9, .5, .9, 3], [-5, .22, .62, 1], [-2, .7, .96, 1], [1, .04, .3, 3], [3, .4, .8, 1], [7, .12, .5, 1], [8, .62, .92, 3]]) line(...at(k0, o), ...at(k1, o), PINE[flat ? c : Math.max(0, c - 1)]);
      for (const k of [.05, .95]) for (const o of [-7, 6]) rect(...at(k, o), 1, 1, '#6f4836');
      quad([at(0, z), at(1, z), at(1, z, 1), at(0, z, 1)], flat ? PINE[1] : PINE[2]); line(...at(.01, z, .2), ...at(.99, z, .2), PINE[3]); if (flat) line(...at(.01, z, .8), ...at(.99, z, .8), PINE[0]); return;
    }
    const m = R(len / 17); for (let i = 1; i < m; i++) { const q = at(i / m, -z, .4), r = at(i / m, z, .4); line(q[0] - 1, q[1] - 1, r[0] - 1, r[1] - 1, K, 4); line(...q, ...r, PINE[1], 2); line(...q, ...r, PINE[3]); }
    for (const o of [-z, z]) { quad([at(0, o), at(1, o), at(1, o, .8), at(0, o, .8)], o < 0 ? PINE[0] : PINE[1]); line(...at(.01, o, .2), ...at(.99, o, .2), o < 0 ? PINE[1] : PINE[3]); if (o > 0) line(...at(.01, o, .6), ...at(.99, o, .6), PINE[0]); }
  };
  /* cloth: how light it is at one place along its width */
  const fold = q => { const w = Math.sin(q * .62 + 1) * .9 + Math.sin(q * .27) * .7; return Math.max(1, Math.min(5, R(3.3 + w))); };
  const THING = {
    ladder: (p, t, n) => { const u = ease(clip(t / 16)), hop = t > 16 && t < 26 ? R(Math.sin((t - 16) / 10 * Math.PI) * 4) : 0, y = R(mix(p.y, p.to, u)) - hop; rails(p.x, y, y - p.tall, t ? 0 : R(3 + n * 3)); },
    board: (p, t, n) => tip(p, t, n), rungs: (p, t, n) => tip(p, t, n, true),
    /* a tool box that sticks out over the edge. It tips off, drops and settles */
    box: (p, t, n) => {
      const u = clip(t / 9), d = ease(clip((t - 6) / 18)), hop = t > 24 && t < 32 ? R(Math.sin((t - 24) / 8 * Math.PI) * 3) : 0, a = t ? mix(.1, .45, clip(t / 12)) * (1 - clip((t - 14) / 10)) : .1 + n * .06, x = mix(p.x - 17, p.to - 17, u), y = p.y - 38 + d * (p.floor - p.y) - hop;
      const px = t < 6 ? p.edge : x + 17, py = t < 6 ? p.y : y + 30, C = Math.cos(a), S = Math.sin(a), at = (q, r) => [px + (q - px) * C - (r - py) * S, py + (q - px) * S + (r - py) * C], q = (l, f, e) => quad(l.map(z => at(...z)), f, e), X = x + 34, Y = y + 38, ln = (a0, b0, a1, b1, c, w) => line(...at(a0, b0), ...at(a1, b1), c, w);
      q([[x - 12, y - 4], [x + 12, y + 4], [x + 12, Y + 4], [x - 12, Y - 4]], TEAL[0]); q([[x + 12, y + 4], [X + 12, y + 4], [X + 12, Y + 4], [x + 12, Y + 4]], TEAL[1]); q([[x - 12, y - 4], [X - 12, y - 4], [X + 12, y + 4], [x + 12, y + 4]], TEAL[2]);
      ln(x + 13, y + 5, X + 11, y + 5, TEAL[3]); ln(x + 13, y + 16, X + 11, y + 16, K); ln(x + 13, y + 17, X + 11, y + 17, TEAL[2]); ln(x - 11, y + 8, x + 11, y + 16, K); ln(x + 13, Y + 2, X + 11, Y + 2, TEAL[0], 2); ln(X + 10, y + 6, X + 10, Y + 2, TEAL[0], 2);
      ln(x + 2, y - 1, X - 2, y - 1, K, 3); ln(x + 3, y - 1, X - 3, y - 1, '#e8a24a'); ln(x + 3, y, X - 3, y, '#a86a2c');                                      // the handle, folded down on the lid
      for (const o of [18, 34]) { q([[x + o, y + 13], [x + o + 6, y + 13], [x + o + 6, y + 21], [x + o, y + 21]], '#ffd27a'); ln(x + o + 1, y + 14, x + o + 5, y + 14, '#fff3c4'); } q([[x + 21, y + 24], [x + 36, y + 24], [x + 36, y + 32], [x + 21, y + 32]], '#f1e2c0', TEAL[0]); ln(x + 24, y + 27, x + 33, y + 27, '#8f7a6c'); ln(x + 24, y + 29, x + 30, y + 29, '#8f7a6c');
    },
    /* a dust sheet, folded up on the edge of the wardrobe with one end hanging over. It slides off and hangs down the side */
    sheet: (p, t, n) => {
      const e = p.x, y = p.y, end = R(mix(y + 18, p.foot, ease(clip(t / 34)))), sway = t > 30 && t < 60 ? Math.sin((t - 30) / 5) * (60 - t) / 15 : n * 1.5, h = R(mix(13, 0, clip(t / 30)));
      /* what is still folded: a few soft layers on the edge of the top */
      if (h > 2) {
        const N = Math.ceil(h / 4.5), at = i => [e + 3 + [0, 2, 1][i], e + 31 - [0, 3, 1][i], y - i * 4.5 - .5]; quad([[e - 9, y - h - 3], [e + 18, y - h - 3], [e + 40, y - h + 4], [e + 14, y - h + 4]], CLOTH[5]);
        for (const grow of [1, 0]) for (let i = 0; i < N; i++) { const [x0, x1, b] = at(i); for (let z = -11 - grow; z <= 11 + grow; z++) rect(x0 + z - grow, b + z / 3 - 4 - grow, 3, 4 + grow * 2, grow ? K : z % 5 ? CLOTH[2] : CLOTH[1]); for (const [q, c] of [[0, 5], [1, 4], [2, 3], [3, 1]]) rect(x0 + 11 + (q % 3 ? 0 : 1) - grow, b + 4 - 4 + q - grow, x1 - x0 - (q % 3 ? 0 : 2) + grow * 2, 1 + grow * 2, grow ? K : CLOTH[c]); if (!grow) rect(x0 + 12, b + 2, 1, 1, CLOTH[4]); }
        const [x0, x1, b] = at(N - 1); quad([[x0 - 10, b - 8], [x1 - 11, b - 8], [x1 + 10, b - 1], [x0 + 11, b - 1]], CLOTH[5], null); line(x0 - 11, b - 9, x1 - 11, b - 9); line(x1 - 11, b - 8, x1 + 11, b - 1); line(x0 - 1, b - 4, x1 - 4, b - 4, CLOTH[3]);
      }
      const wave = z => R(Math.sin(z * .55 + 2) * 1.6), hang = (z, c, a, b) => { const x = e + z; g.fillStyle = c; for (let r = a; r < b; r += 6) g.fillRect(R(x + sway * clip((r - y) / Math.max(20, end - y))), r + R(z / 3), 1, Math.min(6, b - r)); };
      /* over the edge, and down the side of the wardrobe */
      const lap = R(mix(8, 26, clip(t / 30))); for (let z = -14; z <= 14; z++) rect(e + z - 1, y - 2 + R(z / 3), lap + 2, 3, K); for (let z = -13; z <= 13; z++) rect(e + z, y - 1 + R(z / 3), lap, 2, z % 7 ? CLOTH[5] : CLOTH[4]);
      for (let z = -14; z <= 14; z++) hang(z, K, y - 2, end + wave(z) + 2); for (let z = -13; z <= 13; z++) { const b = end + wave(z), f = fold(z + 20); hang(z, CLOTH[f], y - 1, b); hang(z, CLOTH[Math.max(0, f - 1)], b - 5, b); if (f === 1) hang(z, CLOTH[0], y + 12, b); }
    }
  };
  const thing = (c, p, t, n) => { g = c; THING[p.look](p, t, n); };
  /* a pigeon on a window sill. x and y: between its feet. up: how many frames it has been flying */
  const pigeon = (c, x, y, d, up, T) => {
    g = c; const A = '#7f93a6', B = '#b4c4cf', D = '#5a6c80', q = (a, b, w, h, col) => rect(d > 0 ? x + a : x - a - w, y + b, w, h, col);
    if (up) {
      const f = T % 8 < 4; ell(x, y - 7, 8, 5, K); q(-14, -8, 7, 4, K); ell(x + 8 * d, y - 9, 4, 4, K); q(11, -10, 3, 3, K); ell(x, y - 7, 7, 4, A); q(-13, -7, 6, 2, D); ell(x + 8 * d, y - 9, 3, 3, A); q(10, -9, 3, 1, '#eab06c'); q(8, -11, 1, 1, K); q(4, -7, 3, 2, '#5fa39f');
      quad([[x - 5, y - 8], [x + 5, y - 8], [x + 2 - 3 * d, y + (f ? -20 : 4)], [x - 5 - 3 * d, y + (f ? -19 : 3)]], B); line(x - 3, y - 8, x - 2 - 3 * d, y + (f ? -17 : 1), D); return;
    }
    const nod = T % 150 < 14 ? 1 : 0; ell(x, y - 5, 7, 5, K); q(-12, -8, 7, 6, K); ell(x + (5 + nod) * d, y - 10 + nod, 4, 4, K); q(8 + nod, -11 + nod, 3, 3, K);
    ell(x, y - 5, 6, 4, A); q(-11, -6, 6, 2, D); q(-9, -4, 4, 1, D); q(-4, -6, 6, 2, B); q(-5, -4, 6, 1, D); ell(x + (5 + nod) * d, y - 10 + nod, 3, 3, A); q(3 + nod, -13 + nod, 3, 1, B); q(2, -8, 4, 2, '#5fa39f'); q(6 + nod, -11 + nod, 1, 1, K); q(8 + nod, -10 + nod, 2, 1, '#eab06c'); q(-2, -1, 1, 2, '#d8705f'); q(2, -1, 1, 2, '#d8705f');
  };
  /* dust that hangs in the light. It drifts slowly, and stands still if somebody has asked for less motion */
  const MOTES = Array.from({ length: 90 }, (_, i) => { const r = k => { const q = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return q - Math.floor(q); }; return [r(1), r(2), r(3), r(4)]; });
  const dust = (c, x0, y0, x1, y1, T) => { const w = x1 - x0, h = y1 - y0; for (const [a, b, d, e] of MOTES) { const x = x0 + (a * w + Math.sin(T / (140 + d * 120) + e * 6) * 16 + T * .02 * (d - .5) + w * 9) % w, y = y0 + (b * h + T * (.03 + e * .05)) % h, k = .5 + .5 * Math.sin(T / (50 + e * 60) + d * 6); c.fillStyle = `rgba(255,240,190,${(.18 + .5 * k).toFixed(2)})`; c.fillRect(R(x), R(y), d > .82 ? 2 : 1, d > .82 ? 2 : 1); } };
  return { thing, pigeon, dust };
})();
