/* Keeps the cat from being drawn through walls and furniture. Every folder has the same copy of this file.
   The cat is 14 wide for the movement but about 55 wide in the picture, and it lives halfway back. So beside a wall two things have to happen:
   - it keeps its nose out: the picture of the cat stops where the wall is drawn, while the movement stays as it is;
   - whatever is nearer than the cat goes over it. That is the front of anything on its left, which reaches past the place where the cat stops.
   A wall in level.js can say how far its front is drawn past its right side (edge). LEVEL.edge is the usual distance, and 1 if there is none.
   0 is for a wall that isn't drawn at all. Things with look: 'none' are drawn by something else, so nothing is put back over the cat for them. */
const NEAR = (() => {
  /* how far each picture of the cat reaches in front of the point it stands on */
  const REACH = { run: 27, jump: 27, fall: 26, sit: 12, blink: 12, perch: 22, look: 23, bat: 23, climb: 18, flat: 25 };
  const past = (L, w) => w.edge !== undefined ? w.edge : L.edge || 1, edge = (L, w) => w.x1 + past(L, w), there = (w, s) => typeof live !== 'function' || live(w, s);
  const beside = (w, s) => s.y > w.y0 + 2 && s.y - 40 < w.y1 && there(w, s);
  /* a way through on the right level: the cat is in the opening, or on its way out of it, so nothing is in front of its nose */
  const blocked = (w, s) => s.y > w.y0 + 2 && s.y - 14 < w.y1 && there(w, s);
  let aside = 0, seen = 0;
  /* how far to draw the cat to the side of where it really is. most: how much room there is to the right before it would stand on air. now: the frame count, so it moves the same on a fast screen */
  function shift(L, s, n, most, now) {
    let to = 0; const MOST = s.on >= 0 ? 36 : 30, reach = REACH[n.replace(/\d/, '')] || 20;
    if (s.climb < 0 && !s.flat) for (const w of L.walls) { if (!blocked(w, s)) continue;
      if (s.face < 0 && s.x > w.x1 && s.x - w.x1 < 60) to = Math.max(to, Math.min(MOST, most, edge(L, w) - s.x + reach));
      if (s.face > 0 && s.x < w.x0 && w.x0 - s.x < 60) { const side = w.side !== undefined ? w.side : past(L, w) > 1 ? past(L, w) : 30; to = Math.min(to, Math.max(-MOST, w.x0 + side - s.x - reach)); } }
    /* it moves over quickly, and comes back much slower than the cat runs, so it never seems to stop or slip backwards */
    for (let k = Math.max(0, Math.min(60, now - seen)); k--;) aside += Math.abs(to) > Math.abs(aside) || to * aside < 0 ? (to - aside) * .5 : Math.max(-1.2, Math.min(1.2, to - aside)); 
    seen = now; return aside;
  }
  /* draws the fronts that are nearer than the cat once more. again(x, y, w, h) puts back that part of the picture, in level positions */
  function cover(L, s, again) {
    if (s.climb >= 0) return;          // it holds on to the outside of a rope or a pipe
    for (const w of L.walls) { if (s.x <= w.x1 || s.x - w.x1 > 60 || !beside(w, s) || w.look === 'none') continue; const a = past(L, w); if (!a) continue; const x0 = w.x0 - a, b = Math.round(a / 3), y1 = Math.min(w.y1 + b, s.y + 8);
      /* the top slants forward, 3 across for every 1 down */
      for (let k = 0; k < b; k++) again(x0, w.y0 + k, w.x1 + k * 3 - x0, 1); if (y1 > w.y0 + b) again(x0, w.y0 + b, w.x1 + a - x0, y1 - w.y0 - b); }
  }
  /* On the floor the cat walks in front of a table, a chair or a counter, and jumps up in front of it to land on top. So there it is drawn a few pixels
     lower than it is, with its paws just below the feet of the furniture. It eases back to the middle as it rises. Its movement does not change.
     LEVEL.lanes: [left, right, height of the floor, pixels lower] */
  let ahead = 0, at = 0;
  function lane(L, s, now) {
    let to = 0; if (s.climb < 0 && !s.flat) for (const [x0, x1, y, d] of L.lanes || []) { const up = y - s.y; if (up < 0 || up > 44 || s.on >= 0 && up) continue; to = Math.max(to, d * Math.max(0, Math.min(1, (Math.min(s.x - x0, x1 - s.x) + 16) / 16)) * (1 - up / 44)); }
    for (let k = Math.max(0, Math.min(60, now - at)); k--;) ahead += (to - ahead) * .3; at = now; return ahead;
  }
  /* true while the cat is in front of the furniture. Then the arms of a chair or the posts of a bed do not go over it */
  const inFront = () => ahead > 1.2;
  return { shift, cover, edge, lane, inFront, reset: () => { aside = 0; ahead = 0; } };
})();
if (typeof module !== 'undefined') module.exports = NEAR;
