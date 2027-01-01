/* Checks that the cat's paws catch an edge it only just misses: node check/paws.js. It tries every copy of engine.js on plain test ledges.
   The drawn cat reaches further than its feet, so without the catch a jump can look as if it landed and still miss. */
const fs = require('fs'), path = require('path'), root = path.join(__dirname, '..'); let bad = 0;
const say = (ok, what) => { if (!ok) bad++; console.log((ok ? 'ok    ' : 'FAIL  ') + what); };
/* a floor, and a ledge `up` higher across a gap: a solid block, or a thin shelf */
const field = (gap, up, solid, more = []) => ({ x0: -900, x1: 1500, plats: [{ x0: -600, x1: 0, y: 1000 }, { x0: gap, x1: gap + 300, y: 1000 - up }, { x0: -900, x1: 1500, y: 1400 }], walls: [...solid ? [{ x0: gap, x1: gap + 300, y0: 1000 - up, y1: 1400 }] : [], ...more], climbs: [], knocks: [], spots: [], pushes: [], gaps: [], goal: [9e3, 0, 9e3, 0] });
for (const dir of fs.readdirSync(root).filter(d => fs.existsSync(path.join(root, d, 'engine.js'))).sort()) {
  const E = require(path.join(root, dir, 'engine.js')), M = E.MOVE, out = [], at = (L, x, y, vy, k) => { const s = E.spawn(L, x, y, 1); s.vy = vy; E.step(L, s, { x: k, y: 0, jump: false }); return s; };
  const L = field(100, 0, true), T = field(100, 0, false), low = field(100, 0, true, [{ x0: 60, x1: 400, y0: 900, y1: 985 }]);
  if (at(L, 93, 1003, 30, 1).on !== 1) out.push('feet 3 too low: not caught'); if (at(T, 88, 1003, 30, 1).on !== 1) out.push('12 too far back: not caught');
  if (at(T, 88, 1003, 30, 0).on === 1) out.push('caught without steering'); if (at(T, 88, 1003, 30, -1).on === 1) out.push('caught while steering away'); if (at(T, 88, 1006, -200, 1).on === 1) out.push('caught on the way up');
  if (at(T, 80, 1003, 30, 1).on === 1) out.push('caught from too far back'); if (at(L, 93, 1012, 30, 1).on === 1) out.push('caught from too low'); if (at(low, 93, 1003, 30, 1).on === 1) out.push('squeezed under something with no room');
  /* many jumps at ledges near the limit: how many that looked as if they landed were missed? The front paws of the picture reach 24 ahead and 13 up while it rises, and 18 ahead while it falls */
  let made = 0, looked = 0; for (const solid of [true, false]) for (const up of [0, 20, 40, 56, 62]) for (let gap = 40; gap <= 170; gap += 6) { const F = field(gap, up, solid); for (let off = -40; off <= 6; off += 4) for (const hold of [6, 10, 16]) {
    const s = E.spawn(F, off, 1000, 1); s.on = 0; s.vx = M.run; let ok = false, near = false; for (let i = 0; i < 120 && !ok; i++) { E.step(F, s, { x: 1, y: 0, jump: i < hold }); ok = s.on === 1; if (s.y > 1100 || s.on === 0 && i > 2) break; const rise = s.vy < -60; if (!ok && s.on < 0 && s.x + (rise ? 24 : 18) >= gap + 4 && s.y - (rise ? 13 : -1) <= 1001 - up) near = true; } if (ok) made++; else if (near) looked++; } }
  const share = looked / (made + looked); if (share > .06) out.push('too many misses that looked like landings'); say(!out.length, `${dir}: ${out.join('; ') || `${(share * 100).toFixed(1)}% of the jumps that looked made were missed (at most 6%)`}`);
  const g = path.join(root, dir, 'game.js'), t = fs.readFileSync(g, 'utf8'); if (!/s\.vy < -60 \? 'jump' : 'fall'/.test(t) || !t.includes('off -= s.pull')) say(false, `${dir}/game.js draws the catch differently`);
}
console.log(bad ? 'FAILED' : 'PASSED'); process.exitCode = bad ? 1 : 0;
