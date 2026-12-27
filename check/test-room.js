/* Checks the test room: node check/test-room.js. It replays the demo run, tries the knocks at full speed, and plays random runs
   to make sure the cat never ends up inside something solid and is never moved up faster than a jump. */
const path = require('path'), dir = path.join(__dirname, '..', 'testroom');
const E = require(path.join(dir, 'engine.js')); global.FLOOR = 480; const L = require(path.join(dir, 'level.js')), DEMO = require(path.join(dir, 'demo.js'));
let bad = 0; const say = (ok, what) => { if (!ok) bad++; console.log((ok ? 'ok    ' : 'FAIL  ') + what); };
const start = i => { const p = L.spots[L.starts[i].spot]; return E.spawn(L, p.x, p.y, p.face); }, right = { x: 1, y: 0, jump: false };
{ const s = start(0); for (const t of DEMO.split(' ')) { const c = t.charCodeAt(0) - 48, q = c % 9; for (let n = +t.slice(1); n--;) E.step(L, s, { x: Math.floor(q / 3) - 1, y: q % 3 - 1, jump: c >= 9 }); } say(s.won && s.moved.every(Boolean) && s.off.every(Boolean), 'the demo run knocks everything and reaches the box'); }
for (const [i, x, h] of [[1, 330, 80], [5, 2440, 250]]) { const s = E.spawn(L, x, 480 - h, 1); if (i === 1) s.moved[0] = 999; let low = 0; for (let n = 0; n < 65; n++) { E.step(L, s, right); low = Math.max(low, s.y - (480 - h)); } say(s.moved[i] && low === 0 && s.x > (i === 1 ? 430 : 2570), `running flat out, the cat crosses board ${i} without dropping`); }
{ let seed = 7, up = 0, inside = 0; const r = () => (seed = (seed * 1103515245 + 12345) & 0x7fffffff) / 0x7fffffff;
  for (let n = 0; n < 3000; n++) { const s = start(n % 4); let k = right, left = 0; for (let t = 0; t < 900 && !s.won; t++) { if (left-- <= 0) { left = 3 + Math.floor(r() * 25); k = { x: r() < .65 ? 1 : r() < .7 ? -1 : 0, y: r() < .1 ? -1 : 0, jump: r() < .5 }; } const y = s.y, c = s.climb, f = s.flat; E.step(L, s, k); if (c < 0 && s.climb < 0 && !f && !s.flat) up = Math.max(up, y - s.y); if (E.inside(L, s.x, s.y, s)) inside++; } }
  say(!inside, 'never inside anything solid, in 3,000 random runs'); say(up <= 6, `never lifted more than 6 pixels in a frame (${up})`); }
console.log(bad ? 'FAILED' : 'PASSED'); process.exitCode = bad ? 1 : 0;
