/* The ways inside the walls: vents and the pipe chase. They are hidden until the cat is in one, and then the front of the wall fades
   (a: 0 to 1) to show it from end to end: a steel duct, seen from the side, with the copper pipe the cat climbs. */
const WAYS = (() => {
  const K = '#16222c'; let c; const rect = (x0, y0, x1, y1, col) => { c.fillStyle = col; c.fillRect(x0, y0, x1 - x0, y1 - y0); };
  function draw(ctx, w, a) {
    c = ctx; c.save(); c.globalAlpha = a;
    /* no left end: it starts behind the frame of the vent, which near.png draws over it, so the opening runs straight into the duct */
    c.beginPath(); c.rect(Math.min(...w.parts.map(p => p[0])) + 14, -1e4, 1e5, 2e4); c.clip();
    for (const [e, col] of [[5, K], [4, '#a9b9bd'], [1, '#64787f'], [0, '#1d3b45']]) for (const [x0, y0, x1, y1] of w.parts) rect(x0 - e, y0 - e, x1 + e, y1 + 3 + e, col);
    /* the far side of the duct: seams, a little light along the bottom, and shade under the top */
    for (const [x0, y0, x1, y1] of w.parts) { rect(x0 - 3, y0 - 4, x1 + 3, y0 - 3, '#dfe8e6'); if (x1 - x0 > y1 - y0) for (let q = x0 + 12; q < x1 - 6; q += 20) { rect(q, y0, q + 1, y1 + 3, '#122a33'); rect(q + 1, y0, q + 2, y1 + 3, '#34596a'); } }
    for (const [x0, y0, x1, y1] of w.parts) { rect(x0, y0, x1, y0 + 2, '#14303a'); rect(x0, y1 + 1, x1, y1 + 3, '#3d6675'); }
    if (w.pipe) { const [p, y0, y1] = w.pipe; for (const [x, k] of [[p - 14, '#152f38']]) rect(x, y0, x + 3, y1 + 3, k); rect(p - 4, y0, p + 5, y1 + 3, K); rect(p - 3, y0, p + 4, y1 + 3, '#c98a5a'); rect(p - 3, y0, p - 1, y1 + 3, '#f0c096'); rect(p + 2, y0, p + 4, y1 + 3, '#8f5a38'); for (let y = y0 + 26; y < y1; y += 40) { rect(p - 7, y - 1, p + 8, y + 6, K); rect(p - 6, y, p + 7, y + 5, '#a9b9bd'); rect(p - 6, y, p + 7, y + 1, '#f4f8f6'); rect(p - 6, y + 4, p + 7, y + 5, '#64787f'); } }
    c.restore();
  }
  return { draw };
})();
