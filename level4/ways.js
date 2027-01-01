/* The ways inside the walls: vents, and the space between two studs behind the furnace room. They are hidden until the cat is in one, and then the front
   of the wall fades (a: 0 to 1) to show it from end to end. A vent is a steel duct, seen from the side. The space between the studs is the wall itself with
   its packing taken out, in the colors the studs have in house.png: a copper pipe comes up on the left, bends under a timber block and goes on up behind it. */
const WAYS = (() => {
  const K = '#16222c'; let c; const rect = (x0, y0, x1, y1, col) => { c.fillStyle = col; c.fillRect(x0, y0, x1 - x0, y1 - y0); };
  /* the steel ducts among the parts */
  function ducts(parts, open) {
    for (const [e, col] of [[3, K], [2, '#a9b9bd'], [0, '#1d3b45']]) for (const [x0, y0, x1, y1] of parts) rect(x0 - e, y0 - e, x1 + (open ? 0 : e), y1 + 3 + e, col);
    /* the far side of the duct: seams, a little light along the bottom, and shade under the top */
    for (const [x0, y0, x1, y1] of parts) { rect(x0 - 2, y0 - 2, x1, y0 - 1, '#dfe8e6'); for (let q = x0 + 12; q < x1 - 6; q += 20) { rect(q, y0, q + 1, y1 + 3, '#122a33'); rect(q + 1, y0, q + 2, y1 + 3, '#34596a'); } rect(x0, y0, x1, y0 + 2, '#14303a'); rect(x0, y1 + 1, x1, y1 + 3, '#3d6675'); }
  }
  /* sawn timber. tall: a stud, else a plate or a block between two studs */
  function timber(x0, y0, x1, y1, tall) {
    rect(x0 - 1, y0 - 1, x1 + 1, y1 + 1, K); rect(x0, y0, x1, y1, '#7d5d4c'); for (let y = Math.ceil(y0); y < y1; y++) for (let x = x0; x < x1; x++) if ((x + 2 * y) % 11 === 0) rect(x, y, x + 1, y + 1, '#6b4d3d');
    if (tall) { rect(x0, y0, x0 + 1, y1, '#9a7a69'); rect(x1 - 1, y0, x1, y1, '#543a2f'); } else { rect(x0, y0, x1, y0 + 1, '#b08d78'); rect(x0, y1 - 2, x1, y1, '#543a2f'); }
  }
  const copper = (x0, y0, x1, y1) => { rect(x0 - 1, y0 - 1, x1 + 1, y1 + 1, K); rect(x0, y0, x1, y1, '#c98a5a'); if (y1 - y0 > x1 - x0) { rect(x0, y0, x0 + 2, y1, '#f0c096'); rect(x1 - 2, y0, x1, y1, '#8f5a38'); } else { rect(x0, y0, x1, y0 + 2, '#f0c096'); rect(x0, y1 - 2, x1, y1, '#8f5a38'); } };
  const joint = (x, y) => { rect(x - 6, y - 1, x + 7, y + 6, K); rect(x - 5, y, x + 6, y + 5, '#dca06c'); rect(x - 5, y, x + 6, y + 1, '#ffdcb4'); rect(x - 5, y + 4, x + 6, y + 5, '#8f5a38'); };
  /* the studs stand in the same places as in the picture of the wall: left and right are the sides of the space */
  const sides = w => { const [x0, y0, , y1] = w.parts[0]; return [x0 + 8, y0 - 2, x0 + 90, y1 + 3]; };
  function chase(w) {
    const [x0, y0, x1, y1] = sides(w), P = x0 + 16, Q = x0 + 58, B = y1 - 64;      // P and Q: the two halves of the pipe. B: the top of the block
    rect(x0, y0, x1, y1, '#2a2024');
    /* the back of the plaster laths, between the studs on the far side */
    for (let y = y0 + 3, i = 0; y < y1; y += 9, i++) { rect(x0, y, x1, Math.min(y1, y + 7), i % 3 ? '#4a3835' : '#45332f'); rect(x0, y, x1, y + 1, '#5b4640'); }
    rect(x0, y0, x0 + 5, y1, 'rgba(18,16,24,.45)'); rect(x0, y0, x1, y0 + 8, 'rgba(18,16,24,.45)'); rect(x1 - 4, y0, x1, y1, 'rgba(18,16,24,.25)');
    copper(Q - 3, y0, Q + 4, B + 20); copper(P - 3, B + 18, P + 4, y1); copper(P - 3, B + 18, Q + 4, B + 25); rect(P - 2, B + 20, P + 2, B + 26, '#dca06c'); rect(Q, B + 17, Q + 3, B + 23, '#c98a5a');
    joint(P, B + 30); joint(Q, y0 + 32);
    /* light from the two rooms falls in through the ducts */
    for (const [, a, b, d] of w.parts.slice(1)) for (let k = 0; k < 4; k++) { c.fillStyle = 'rgba(255,226,170,.07)'; c.beginPath(); c.moveTo(b, a + 1); c.lineTo(b + 14 + k * 8, a - 1); c.lineTo(b + 14 + k * 8, d + 3); c.lineTo(b, d + 3); c.fill(); }
    timber(x0 + 34, B + 3, x1, B + 14);
  }
  /* what is nearer than a cat between the studs: the studs themselves, and the plates above and below */
  function frame(ctx, w, a) {
    if (!w.chase) return; c = ctx; c.save(); c.globalAlpha = a; const [x0, y0, x1, y1] = sides(w);
    timber(x0 - 10, y0 - 8, x0, w.parts[2][1] - 3, true); timber(x0 - 10, w.parts[2][3] + 6, x0, w.parts[1][1] - 3, true); timber(x1, y0 - 8, x1 + 10, y1 + 8, true); timber(x0 - 10, y0 - 8, x1 + 10, y0); timber(x0 - 10, y1, x1 + 10, y1 + 8); c.restore();
  }
  function draw(ctx, w, a) {
    c = ctx; c.save(); c.globalAlpha = a;
    /* no left end: it starts behind the frame of the vent, which near.png draws over it, so the opening runs straight into the duct */
    c.beginPath(); c.rect(Math.min(...w.parts.map(p => p[0])) + 11, -1e4, w.through ? w.parts[0][2] - w.parts[0][0] - 11 : 1e5, 2e4); c.clip();
    if (w.chase) { c.restore(); c.save(); c.globalAlpha = a; c.beginPath(); c.rect(w.parts[1][0] + 11, -1e4, 1e5, 2e4); c.clip(); chase(w); ducts(w.parts.slice(1), true); } else ducts(w.parts, w.through);
    c.restore(); frame(ctx, w, a);
  }
  return { draw, frame, sides };
})();
