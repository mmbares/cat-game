/* Draws the pigeons on the roof. They move, so they can't be part of the painted pictures.
   Same viewing direction as the paintings: depth runs up and to the left, 3 across for every 1 up. Every edge stays on whole pixels. */
const THINGS = (() => {
  const K = '#16222c';
  let g; const R = Math.round;
  const rect = (x, y, w, h, c) => { g.fillStyle = c; g.fillRect(R(x), R(y), w, h); };
  const line = (x0, y0, x1, y1, c = K, w = 1) => { g.fillStyle = c; const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0)) || 1; for (let i = 0; i <= n; i++) g.fillRect(R(x0 + (x1 - x0) * i / n), R(y0 + (y1 - y0) * i / n), w, w); };
  /* four corners, filled row by row so the edges stay sharp */
  const quad = (p, c, edge = K) => { p = p.map(q => q.map(R)); const ys = p.map(q => q[1]); g.fillStyle = c; for (let y = Math.min(...ys); y <= Math.max(...ys); y++) { const xs = []; p.forEach((a, i) => { const b = p[(i + 1) % 4]; if (a[1] === b[1]) { if (a[1] === y) xs.push(a[0], b[0]); } else if ((y - a[1]) * (y - b[1]) <= 0) xs.push(a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1])); }); if (xs.length) { const x = R(Math.min(...xs)); g.fillRect(x, y, R(Math.max(...xs)) - x + 1, 1); } } if (edge) p.forEach((a, i) => line(...a, ...p[(i + 1) % 4], edge)); };
  const ell = (cx, cy, a, b, c) => { g.fillStyle = c; for (let y = -Math.floor(b); y <= Math.floor(b); y++) { const w = R(a * Math.sqrt(1 - (y / (b + .3)) ** 2)); g.fillRect(R(cx - w), R(cy + y), w * 2, 1); } };
  /* a pigeon on the roof. x and y: between its feet. up: how many frames it has been flying */
  const pigeon = (c, x, y, d, up, T) => {
    g = c; const A = '#7f93a6', B = '#b4c4cf', D = '#5a6c80', q = (a, b, w, h, col) => rect(d > 0 ? x + a : x - a - w, y + b, w, h, col);
    if (up) {
      const f = T % 8 < 4; ell(x, y - 7, 8, 5, K); q(-14, -8, 7, 4, K); ell(x + 8 * d, y - 9, 4, 4, K); q(11, -10, 3, 3, K); ell(x, y - 7, 7, 4, A); q(-13, -7, 6, 2, D); ell(x + 8 * d, y - 9, 3, 3, A); q(10, -9, 3, 1, '#eab06c'); q(8, -11, 1, 1, K); q(4, -7, 3, 2, '#5fa39f');
      quad([[x - 5, y - 8], [x + 5, y - 8], [x + 2 - 3 * d, y + (f ? -20 : 4)], [x - 5 - 3 * d, y + (f ? -19 : 3)]], B); line(x - 3, y - 8, x - 2 - 3 * d, y + (f ? -17 : 1), D); return;
    }
    const nod = T % 150 < 14 ? 1 : 0; ell(x, y - 5, 7, 5, K); q(-12, -8, 7, 6, K); ell(x + (5 + nod) * d, y - 10 + nod, 4, 4, K); q(8 + nod, -11 + nod, 3, 3, K);
    ell(x, y - 5, 6, 4, A); q(-11, -6, 6, 2, D); q(-9, -4, 4, 1, D); q(-4, -6, 6, 2, B); q(-5, -4, 6, 1, D); ell(x + (5 + nod) * d, y - 10 + nod, 3, 3, A); q(3 + nod, -13 + nod, 3, 1, B); q(2, -8, 4, 2, '#5fa39f'); q(6 + nod, -11 + nod, 1, 1, K); q(8 + nod, -10 + nod, 2, 1, '#eab06c'); q(-2, -1, 1, 2, '#d8705f'); q(2, -1, 1, 2, '#d8705f');
  };
  return { pigeon };
})();
