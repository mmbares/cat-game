/* What moves in the weather, over the finished picture. Levels 3 and 4 have the same copy of this file, and LEVEL.weather says which kind it is.
   It is drawn outdoors only (weather.out, in level positions), so rain and leaves never cross a room. Everything follows the frame count, never chance,
   so a paused game stands still. With reduced motion (calm) the drops and leaves hang still, and there is no lightning. */
const WEATHER = (() => {
  const mod = (a, n) => ((a % n) + n) % n, hash = i => mod(Math.sin(i * 127.1 + 311.7) * 43758.5453, 1);
  const LEAF = [['#d9772f', '#96501f'], ['#c8512c', '#8a371e'], ['#e8a63a', '#a37226'], ['#f0c25a', '#a8873e'], ['#a8482c', '#74301d']];
  /* one leaf in three turns, as rows of [x, y, width]; the last row is its shaded side */
  const TURN = [[[1, 0, 3], [0, 1, 5], [1, 2, 3]], [[2, 0, 2], [1, 1, 3], [0, 2, 3]], [[0, 0, 4], [1, 1, 4], [3, 2, 2]]];
  let EVERY = 900, FIRST = 420;          // a flash of lightning every 15 seconds, the first one after 7
  const since = T => mod(T - FIRST, EVERY) + (T < FIRST ? 1e4 : 0);
  function outside(v, W, X, Y) { v.beginPath(); for (const [x0, y0, x1, y1] of W.out) v.rect(X(x0), Y(y0), x1 - x0, y1 - y0); v.clip(); }
  /* far away, right after the background: the lightning */
  function far(v, L, X, Y, T, calm) {
    const W = L.weather; if (!W || !W.bolt || calm) return; const t = since(T); if (t > 34) return; const a = t < 7 ? 1 : 1 - (t - 7) / 27;
    v.save(); v.globalAlpha = a; const line = (pts, wide, c) => { v.fillStyle = c; for (let i = 1; i < pts.length; i++) { const [x0, y0] = pts[i - 1], [x1, y1] = pts[i]; for (let y = y0; y < y1; y++) v.fillRect(X(Math.round(x0 + (x1 - x0) * (y - y0) / (y1 - y0))) - (wide >> 1), Y(y), wide, 1); } };
    line(W.bolt[0], 8, 'rgba(159,180,224,.35)'); for (const b of W.bolt.slice(1)) line(b, 1, '#d6def4'); line(W.bolt[0], 3, '#fbfbe6'); v.restore();
  }
  /* near: over everything outdoors, the cat too. w and h: the size of the view, cx and cy: where it is */
  function near(v, L, X, Y, T, calm, w, h, cx, cy) {
    const W = L.weather; if (!W) return; const t = calm ? 0 : T; v.save(); outside(v, W, X, Y);
    if (W.kind === 'rain') {
      const a = w + 60, b = h + 40;
      [.28, .38, .52].forEach((k, q) => { v.fillStyle = `rgba(176,200,236,${k})`; for (let i = q; i < 260; i += 3) { const sp = 8 + hash(i) * 4, y = mod(hash(i + 500) * b + t * sp - cy, b) - 30, x = mod(hash(i + 900) * a - t * sp / 3 - cx, a) - 20, l = 3 + (i % 3); for (let j = 0; j < 3; j++) v.fillRect(Math.round(x) - j, Math.round(y) + j * l, 1, l); } });
      /* drops that burst on the ground and the roof */
      v.fillStyle = 'rgba(200,216,240,.55)'; W.wet.forEach(([x0, x1, y0, y1], n) => { for (let i = 0, m = Math.round((x1 - x0) / 11); i < m; i++) { const p = mod(t + hash(i + n * 77) * 40, 40), r = Math.floor((t + hash(i + n * 77) * 40) / 40); if (p > 7) continue; const x = X(Math.round(x0 + hash(i * 3 + r * 13 + n) * (x1 - x0))), y = Y(Math.round(y0 + hash(i * 7 + r * 5 + n) * (y1 - y0))); if (p < 3) v.fillRect(x, y - 1, 1, 2); else { v.fillRect(x - 2, y - 2, 1, 1); v.fillRect(x + 2, y - 2, 1, 1); v.fillRect(x - 1, y, 3, 1); } } });
      if (!calm && W.bolt) { const f = since(T); if (f < 30) { v.fillStyle = `rgba(190,208,246,${(.17 * (1 - f / 30)).toFixed(3)})`; v.fillRect(0, 0, w, h); } }
    }
    if (W.kind === 'leaves') {
      const a = w + 80, b = h + 60;
      for (let i = 0; i < 46; i++) { const sp = 1.5 + hash(i) * 1.3, x = Math.round(mod(hash(i + 40) * a + t * sp - cx, a) - 40), y = Math.round(mod(hash(i + 90) * b + t * (.35 + hash(i + 7) * .3) - cy, b) - 30 + Math.sin(t / 23 + i) * 7), rows = TURN[Math.floor(t / 11 + i) % 3], c = LEAF[i % 5]; rows.forEach(([p, q, n], j) => { v.fillStyle = c[j === 2 ? 1 : 0]; v.fillRect(x + p, y + q, n, 1); }); }
      /* streaks of wind */
      v.fillStyle = 'rgba(255,248,226,.38)'; if (!calm) for (let i = 0; i < 5; i++) { const p = mod(t + i * 47, 235), len = 46 + hash(i) * 50; if (p > 70) continue; const x = mod(hash(i * 5 + Math.floor((t + i * 47) / 235) * 11) * a - cx, a) + p * 5 - 120, y = mod(hash(i * 9 + Math.floor((t + i * 47) / 235) * 17) * h - cy, h); for (let j = 0; j < len; j += 4) v.fillRect(Math.round(x + j), Math.round(y + Math.sin((x + j + cx) / 19) * 2.5), 4, 1); }
    }
    v.restore();
  }
  return { far, near };
})();
