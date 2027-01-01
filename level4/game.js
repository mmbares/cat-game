/* Reads the controls, keeps score and draws the cat. The movement lives in engine.js, the pictures are painted by art/house4.py: house.png behind the cat, front.png and near.png over it. */
{
const $ = id => document.getElementById(id), L = LEVEL, calm = matchMedia('(prefers-reduced-motion: reduce)').matches, coarse = matchMedia('(pointer:coarse)').matches;
const behind = document.createElement('canvas'), view = document.createElement('canvas'), v = view.getContext('2d'), cv = $('game'), g = cv.getContext('2d');
const pics = {}, clamp = (a, lo, hi) => Math.max(lo, Math.min(hi, a)), R = Math.round;
let VW = 640, VH = 360, T = 0, mode = 'demo', place = -1, begin = 0, s, cam = { x: 0, y: 0 }, bits = [], fade = 0, after = null, wonT = 0, batT = 0, drops = [], mess = [], stride = 0, still = 0, squash = [], script = [], clock = 0, slow = false, loud = false, key = { x: 0, y: 0, jump: false };
/* ---------- controls: arrows and one button ---------- */
const held = { l: 0, r: 0, u: 0, d: 0, jump: 0 }; let tapped = 0, lastX = 1;
const KEYS = { ArrowLeft: 'l', KeyA: 'l', ArrowRight: 'r', KeyD: 'r', ArrowUp: 'u', KeyW: 'u', ArrowDown: 'd', KeyS: 'd', Space: 'jump' };
const press = (k, on) => { held[k] = on ? 1 : 0; if (on) { if (k === 'l') lastX = -1; if (k === 'r') lastX = 1; if (k === 'jump') tapped = 1; } };
addEventListener('keydown', e => { if (e.ctrlKey || e.metaKey || e.altKey) return; const k = KEYS[e.code]; if (!k || (k === 'jump' && e.target.closest && e.target.closest('button'))) { if (e.code === 'KeyR' && mode === 'play') again(); return; } e.preventDefault(); if (!e.repeat) { if (mode !== 'play') start(0); press(k, true); } });
addEventListener('keyup', e => { const k = KEYS[e.code]; if (k) press(k, false); }); addEventListener('blur', () => { for (const k in held) held[k] = 0; });
const touch = { x: 0, y: 0, jump: false };
function buttons() { const k = { x: (held.l && held.r ? lastX : held.r - held.l) || touch.x || pad.x, y: held.d - held.u || touch.y || pad.y, jump: !!(held.jump || touch.jump || pad.jump || tapped) }; tapped = 0; return k; }
{ const d = $('dpad'), knob = $('knob'), b = $('t-jump'); let direction = null, jump = null;
  const aim = e => { const r = d.getBoundingClientRect(), x = e.clientX - r.left - r.width / 2, y = e.clientY - r.top - r.height / 2, far = Math.hypot(x, y); touch.x = touch.y = 0; if (far > r.width * .08) { const a = R(Math.atan2(y, x) / (Math.PI / 4)); touch.x = Math.abs(a) <= 1 ? 1 : Math.abs(a) >= 3 ? -1 : 0; touch.y = a < 0 && a > -4 ? -1 : a > 0 && a < 4 ? 1 : 0; } const m = Math.min(1, r.width * .23 / (far || 1)); knob.style.transform = `translate(${x * m}px,${y * m}px)`; };
  const capture = (el, e) => { try { el.setPointerCapture(e.pointerId); } catch (_) {} };
  const endDirection = e => { if (e.pointerId !== direction) return; direction = null; touch.x = touch.y = 0; knob.style.transform = ''; };
  const endJump = e => { if (e.pointerId !== jump) return; jump = null; touch.jump = false; b.classList.remove('on'); };
  d.addEventListener('pointerdown', e => { e.preventDefault(); if (direction !== null || mode === 'won') return; direction = e.pointerId; capture(d, e); if (mode !== 'play') start(0); aim(e); });
  d.addEventListener('pointermove', e => { if (e.pointerId === direction) aim(e); });
  b.addEventListener('pointerdown', e => { e.preventDefault(); if (jump !== null || mode === 'won') return; jump = e.pointerId; capture(b, e); if (mode !== 'play') start(0); touch.jump = true; tapped = 1; b.classList.add('on'); });
  for (const n of ['pointerup', 'pointercancel', 'lostpointercapture']) { d.addEventListener(n, endDirection); b.addEventListener(n, endJump); }
  // Also handle release outside the controls if capture is unavailable.
  for (const n of ['pointerup', 'pointercancel']) { addEventListener(n, endDirection); addEventListener(n, endJump); }
  const reset = () => { const a = direction, j = jump; endDirection({pointerId:a}); endJump({pointerId:j}); tapped = 0; };
  addEventListener('blur', reset); addEventListener('pagehide', reset); addEventListener('resize', reset);
  document.addEventListener('visibilitychange', () => { if (document.hidden) reset(); });
}
/* ---------- game controller: stick or D-pad to move, A, B or X to jump, Y or View to go back to the last window ---------- */
const pad = { x: 0, y: 0, jump: false, was: [], side: 0, mute: true };          // mute: a button that is already down when the level starts is not a jump
function controller() {
  let p = null; for (const w of [window, parent]) try { p = p || [...w.navigator.getGamepads()].find(q => q && q.connected && q.buttons.length > 3) || null; } catch (e) {}          // some pages may not read controllers
  if (!p) { pad.x = pad.y = pad.side = 0; pad.jump = false; pad.was = []; return; }
  const b = p.buttons.map(q => q.pressed || q.value > .5), hit = i => b[i] && !pad.was[i], ax = p.axes[0] || 0, ay = p.axes[1] || 0, down = b[0] || b[1] || b[2];
  const x = b[14] ? -1 : b[15] ? 1 : Math.abs(ax) > .4 ? Math.sign(ax) : 0, y = b[12] ? -1 : b[13] ? 1 : Math.abs(ay) > .6 && Math.abs(ay) > Math.abs(ax) * .7 ? Math.sign(ay) : 0, turn = x && x !== pad.side ? x : 0;
  if (!down) pad.mute = false; pad.x = x; pad.y = y; pad.jump = false;
  if (!$('over').hidden) {          /* the level is done: pick a button */
    const o = [...$('over').querySelectorAll('button')].filter(q => !q.hidden), i = Math.max(0, o.indexOf(document.activeElement)); if (turn) o[clamp(i + turn, 0, o.length - 1)].focus({ preventScroll: true }); if (hit(0) || hit(9)) { pad.mute = true; o[i].click(); }
  } else if (mode === 'demo') { if (hit(0) || hit(1) || hit(2) || hit(9)) { pad.mute = true; start(0); } }
  else if (mode === 'play') { if (hit(3) || hit(8)) again(); if (hit(9) && window.padMenu) window.padMenu(); if (!pad.mute) { pad.jump = !!down; if (hit(0) || hit(1) || hit(2)) tapped = 1; } }
  pad.side = x; pad.was = b;
}
/* ---------- sound, off until asked for ---------- */
let ac = null; function beep(f0, f1, len, type = 'triangle', vol = .07, wait = 0) { if (!loud || mode === 'demo') return; try { ac = ac || new AudioContext(); const t = ac.currentTime + wait, o = ac.createOscillator(), a = ac.createGain(); o.type = type; o.frequency.setValueAtTime(f0, t); o.frequency.exponentialRampToValueAtTime(Math.max(30, f1), t + len); a.gain.setValueAtTime(vol, t); a.gain.exponentialRampToValueAtTime(.0008, t + len); o.connect(a).connect(ac.destination); o.start(t); o.stop(t + len); } catch (e) {} }
/* ---------- flow ---------- */
function put(i, off, moved) { NEAR.reset(); const p = L.spots[i]; s = spawn(L, p.x, p.y, p.face); s.spot = i; if (off) s.off = off.slice(); if (moved) s.moved = moved.slice(); open.fill(0); still = 0; bits = []; squash = []; batT = 0; typed = ''; fit(true); place = -1; show(); }
const load = () => { script = DEMO.split(' ').map(t => [t.charCodeAt(0) - 48, +t.slice(1)]); };
const next = () => { while (script.length && script[0][1] <= 0) script.shift(); if (!script.length) return { x: 0, y: 0, jump: false }; script[0][1]--; const c = script[0][0], q = c % 9; return { x: Math.floor(q / 3) - 1, y: q % 3 - 1, jump: c >= 9 }; };
function wipe(fn) { fade = 1; after = fn; }
function clean() { wonT = 0; fade = 0; after = null; drops = []; mess = []; lies = []; }
function start(i) { mode = 'play'; begin = i; clock = 0; clean(); put(L.starts[i].spot); $('over').hidden = $('hint').hidden = true; look(); cv.focus({ preventScroll: true }); }
function demo() { mode = 'demo'; clean(); load(); put(0); $('over').hidden = true; $('hint').hidden = false; $('hint').textContent = 'Demo run. ' + (coarse ? 'Tap' : 'Click') + ' to play'; }
function again() { if (fade || wonT || mode !== 'play') return; const o = s.off, m = s.moved, i = Math.max(0, s.spot); wipe(() => put(i, o, m)); }
/* after the box: hop back out and look for what is still standing */
function keep() { const o = s.off, m = s.moved; mode = 'play'; wonT = 0; put(L.keep.spot, o, m); s.x = L.keep.x; s.y = L.keep.y; s.face = 1; fit(true); $('over').hidden = true; look(); cv.focus({ preventScroll: true }); }
function look() { const r = $('stage').getBoundingClientRect(); if (r.top < 0 || r.top > innerHeight * .4) $('stage').scrollIntoView({ block: 'start', behavior: calm ? 'auto' : 'smooth' }); }
const puff = (x, y, n = 5) => { for (let i = 0; i < n; i++) bits.push({ x: x + (Math.random() - .5) * 16, y: y - 1, vx: (i % 2 ? 1 : -1) * (15 + Math.random() * 50), vy: -Math.random() * 30, t: 0, n: 12 + Math.random() * 9, c: i % 2 ? '#fff6dc' : '#d8cdb4', r: 3.2 }); };
const ringOf = (x, y, c) => { for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2; bits.push({ x, y, vx: Math.cos(a) * 80, vy: Math.sin(a) * 80, t: 0, n: 22, c, r: 3, soft: 1 }); } };
function events(e) {
  if (e & EV.jump) { puff(s.x, s.y); beep(300, 520, .1); } if (e & EV.land) { puff(s.x, s.y, 4); beep(150, 90, .06, 'sine', .08); }
  if (e & EV.bounce) { puff(s.x, s.y, 6); beep(200, 760, .18); const i = L.plats.findIndex(p => p.kind === 'bounce' && s.x + 8 > p.x0 && s.x - 8 < p.x1 && Math.abs(p.y - s.y) < 14); if (i >= 0) squash = [i, 12]; }
  if (e & EV.squeeze) beep(420, 260, .08, 'sine', .06);
  if (e & EV.grab) beep(240, 300, .06); if (e & EV.knock) knock(s.hit);
  if (e & EV.won) { wonT = 1; [523, 659, 784, 1047].forEach((f, i) => beep(f, f, .16, 'triangle', .07, i * .1)); ringOf(L.goal[0] + 24, L.goal[1], '#ffe6a3'); if (mode === 'play') { mode = 'won'; finish(); } }
}
/* ---------- knock-offs ---------- */
const CRUMBS = { jar: ['#cfe8ea', '#d9a066', '#fffdf0'], mug: ['#4f82a8', '#8fbdd4', '#fbf0d6'], vase: ['#54bdb0', '#a9e6d8', '#f6a8b6'], globe: ['#a9d6de', '#fffdf0', '#d9695a'], teapot: ['#f0bc4e', '#ffdc86', '#fbf0d6'], pot: ['#c4694c', '#5e9350', '#7a4f35'] };
/* these do not break. They drop, bounce a little and stay where they land (the toy glider sails down slowly): [how bouncy, how far it ends up turned] */
const WHOLE = { soap: [.25, 1.57], can: [.3, 1.2], ball: [.68, 6], plane: [.12, .3] }; let lies = [];
function knock(i) { const t = L.knocks[i], g = tumble(L, t, Math.sign(t.x - s.x) || s.face); drops.push({ k: t.kind, x: t.x, y: t.y + (t.hung ? SPR[t.kind][3] - 6 : 0), top: t.y + (t.hung ? SPR[t.kind][3] - 6 : 0), d: g.d, edge: g.edge, to: g.to, floor: g.floor, vy: -70, r: 0, t: 0 }); if (s.on >= 0) batT = 14; beep(520, 340, .07, 'square', .03); show(true); }
function fallen() {
  for (const q of drops) {
    /* first it slides to the edge, rattling, and then it tips over and falls. q.r is how far it has turned */
    q.t++; const over = q.d * (q.x - q.edge) >= 0, left = Math.abs(q.to - q.x); q.x = left < .8 ? q.to : q.x + Math.sign(q.to - q.x) * Math.max(.8, Math.min(3.4, left * .16)); q.vy = Math.min(q.k === 'plane' ? 110 : 420, q.vy + 15); q.y += q.vy / 60;
    if (!over) { if (q.y >= q.top) { q.y = q.top; q.vy = 0; } q.r = q.d * Math.abs(Math.sin(q.t * .5)) * .13; if (q.t % 7 === 1) beep(240, 200, .03, 'square', .015); continue; }
    const [up, turn] = WHOLE[q.k] || [0, 0]; if (turn) { const to = turn < 3 ? turn * q.d : q.d * turn, f = Math.min(1, Math.max(0, (q.y - q.top) / Math.max(20, q.floor - q.top - 14))); q.r = up && q.hit ? to : to * f; } else q.r += q.d * .07;
    if (q.y >= q.floor && WHOLE[q.k]) { q.y = q.floor; q.hit = 1; if (up && q.vy > 90) { q.vy *= -up; beep(420, 260, .06, 'triangle', .05); } else { q.done = 1; lies.push({ k: q.k, x: q.x, y: q.floor, r: q.r }); beep(200, 120, .06, 'sine', .06); } }
    else if (q.y >= q.floor) { q.done = 1; const c = CRUMBS[q.k]; for (let i = 0; i < 12; i++) bits.push({ x: q.x + (Math.random() - .5) * 10, y: q.floor - 3, vx: (Math.random() - .5) * 170, vy: -40 - Math.random() * 110, t: 0, n: 20 + Math.random() * 14, c: c[i % 3], r: 4 }); for (let i = 0; i < 6; i++) mess.push([R(q.x - 13 + i * 5 + Math.random() * 3), q.floor - (i % 2), c[i % 3], 2 + i % 3]); beep(1900, 700, .05, 'square', .035); beep(2600, 1100, .09, 'triangle', .05, .04); beep(1500, 500, .08, 'square', .02, .07); } }
  drops = drops.filter(q => !q.done);
}
const count = () => L.places.map((_, p) => [L.knocks.filter((k, i) => k.in === p && s.off[i]).length, L.knocks.filter(k => k.in === p).length]);
const time = t => `${Math.floor(t / 60)}:${String(Math.floor(t % 60)).padStart(2, '0')}.${Math.floor(t * 10 % 10)}`;
function finish() {
  const c = count(), n = s.off.filter(Boolean).length, all = L.knocks.length, left = c.map(([a, b], p) => b - a ? `${L.places[p].toLowerCase()} ${b - a}` : '').filter(Boolean).join(', ');
  $('done').textContent = `${time(clock / 60)}, ${n} of ${all} knocked off.`; $('left').textContent = left ? `Still standing: ${left}.` : 'Nothing left standing.'; $('keep').hidden = !left;
  setTimeout(() => { if (mode === 'won') { $('over').hidden = false; (left ? $('keep') : $('again')).focus({ preventScroll: true }); } }, calm ? 300 : 1500);
}
function show(hit) { const p = L.placeAt(s.x, s.y), c = count(); if (p !== place || hit) { place = p; $('where').textContent = (mode === 'demo' ? 'Demo: ' : '') + L.places[p]; $('here').textContent = `${c[p][0]} of ${c[p][1]}`; $('all').textContent = `${s.off.filter(Boolean).length} of ${L.knocks.length}`; } document.querySelectorAll('#parts button').forEach((b, i) => b.setAttribute('aria-pressed', mode === 'play' && begin === i)); }
function update() {
  T++; for (const b of bits) { b.t++; b.x += b.vx / 60; b.y += b.vy / 60; b.vy += b.soft ? 0 : 4; b.vx *= .95; } bits = bits.filter(b => b.t < b.n); if (squash[1] > 0) squash[1]--; if (batT > 0) batT--; fallen();
  if (after) { if ((fade += .075) >= 2) { const f = after; after = null; fade = 1; f(); } return; } if (fade > 0) fade = Math.max(0, fade - .075);
  if (wonT) { wonT++; if (mode === 'demo' && wonT > 170) wipe(demo); return follow(); }
  const k = mode === 'demo' ? next() : buttons(); if (mode === 'play') clock++; const x0 = s.x; step(L, s, k); off -= s.pull; reveal(); keys(); key = k; stride += Math.abs(s.x - x0); still = s.on >= 0 && Math.abs(s.vx) < 20 && !k.x ? still + 1 : 0;
  events(s.ev); if (L.placeAt(s.x, s.y) !== place) show(); follow();
}
function target() { return [clamp(s.x - VW / 2 + s.face * 40, L.left, L.w - VW), clamp(s.y - 18 - VH * .56, 0, L.h - VH)]; }
function follow() { const [x, y] = target(); cam.x += (x - cam.x) * .06; cam.y += (y - cam.y) * (s.vy > 250 ? .16 : .075); $('clock').textContent = time(mode === 'demo' ? 0 : clock / 60); }
/* ---------- drawing ---------- */
const spr = (n, x, y) => { const r = SPR[n]; v.drawImage(pics.sheet, r[0], r[1], r[2], r[3], R(x), R(y), r[2], r[3]); };
function span() { const p = L.plats[s.on]; if (!p) return null; const q = L.plats.filter(q => live(q, s) && !q.rope && q.y === p.y && s.x + 8 > q.x0 && s.x - 8 < q.x1); return p.rope || !q.length ? null : [Math.min(...q.map(a => a.x0)), Math.max(...q.map(a => a.x1))]; }
const clings = () => s.on < 0 && !s.flat && s.climb < 0 && s.wlate === MOVE.kickLate && s.vy > 20 && key.x === s.wside;
/* the opening of a vent is low, so a cat that comes out on the right side stays flat in the picture until all of it is out */
const inMouth = () => L.ways.some((w, i) => { const [, , x, y] = w.parts[0]; return w.through && open[i] > 0 && s.x > x && s.x < x + 32 && Math.abs(s.y - y) < 24; });
function name() { if (s.flat || inMouth()) return 'flat' + (Math.abs(s.vx) > 15 ? Math.floor(stride / 9) % 4 : 0); if (clings()) return 'climb0'; if (s.climb >= 0) return 'climb' + (Math.abs(s.vy) > 10 ? Math.floor(s.y / 12) & 1 : 0); if (s.on < 0) return s.vy < -60 ? 'jump' : 'fall'; if (batT) return 'bat'; if (Math.abs(s.vx) > 24) return 'run' + Math.floor(stride / 11) % 6; const w = span(); if (key.y < 0) return 'look'; if (w && w[1] - w[0] < 20 || L.plats[s.on].rope) return 'perch' + [0, 1, 0, 2][Math.floor(T / 14) % 4]; return still < 6 ? 'perch0' : still > 40 && T % 210 < 8 ? 'blink' : 'sit' + (Math.floor(T / 34) & 1); }
let off = 0;
/* how far each way inside a wall has opened up. It shows itself as the cat squeezes in, and closes once all of the cat is out again */
const open = L.ways.map(() => 0), within = (w, m) => w.parts.some(([x0, y0, x1, y1]) => s.x + m > x0 && s.x - m < x1 && s.y > y0 && s.y <= y1 + 1);
function reveal() { L.ways.forEach((w, i) => { const inIt = within(w, 0) || open[i] > 0 && within(w, 26); open[i] = clamp(open[i] + (inIt ? .1 : -.06), 0, 1); }); }
/* the cat is drawn over the front of the house only while it is in a way that has opened up. In the cat door the wall hides it */
const wayOf = m => L.ways.find((w, i) => open[i] > 0 && within(w, m)), tucked = () => !!wayOf(34);
/* half out of a way: the part of the cat that is still in there shows only inside it. Between the studs no tail or paw sticks out through the wall either */
function halfOut(X, Y) { const at = wayOf(0), w = at || wayOf(34); if (!w) return; if (at) { if (at.chase) { v.beginPath(); for (const [x0, y0, x1, y1] of at.parts.slice(1)) v.rect(X(x0), Y(y0), x1 - x0, y1 + 3 - y0); const [x0, y0, x1, y1] = WAYS.sides(at); v.rect(X(x0), Y(y0), x1 - x0, y1 - y0); v.clip(); } return; } const a = Math.min(...w.parts.map(p => p[0])), b = Math.max(...w.parts.map(p => p[2])); v.beginPath(); if (s.x < a) v.rect(0, 0, X(a), VH); else v.rect(X(b), 0, VW, VH); for (const [x0, y0, x1, y1] of w.parts) v.rect(X(x0), Y(y0), x1 - x0, y1 + 3 - y0); v.clip(); }
/* ---------- the laptop: walking on its keys types something ---------- */
let typed = '', from = 0; function keys() { const [a, b, y] = L.laptop; if (s.on < 0 || s.y !== y || s.x < a || s.x > b || Math.abs(s.x - from) < 5) return; from = s.x; typed = (typed + 'hjkgfyuvbnm;'[(s.x * 7 + typed.length * 5) % 12]).slice(-15); beep(1500, 1100, .02, 'square', .02); }
/* five letters to a line, too small to read */
function drawTyped(X, Y) { const [a, , y] = L.laptop; for (let i = 0; i < typed.length; i++) { const c = typed.charCodeAt(i), x = R(X(a + 2 + (i % 5) * 5)), q = R(Y(y - 26 + Math.floor(i / 5) * 6)); v.fillStyle = '#22505c'; for (let k = 0; k < 9; k++) if ((c * 37 >> k) & 1 || k === 4) v.fillRect(x + k % 3, q + Math.floor(k / 3), 1, 1); } }
function thing(k, x, y, r = 0, rest) { const q = SPR[k]; v.save(); if (rest && r) y -= (Math.abs(Math.sin(r)) * (q[2] - 4) + Math.abs(Math.cos(r)) * q[3] - q[3]) / 2; v.translate(R(x), R(y)); if (r) { v.translate(0, -q[3] / 2); v.rotate(r); v.translate(0, q[3] / 2); } v.drawImage(pics.sheet, q[0], q[1], q[2], q[3], -(q[2] >> 1), -q[3] + 1, q[2], q[3]); v.restore(); }
function draw() {
  const cx = R(cam.x), cy = R(cam.y), X = x => x - cx, Y = y => y - cy; v.fillStyle = '#14212b'; v.fillRect(0, 0, VW, VH); v.drawImage(pics.house, cx - L.left, cy, VW, VH, 0, 0, VW, VH); WEATHER.far(v, L, X, Y, T, calm); drawTyped(X, Y);
  const bx = L.goal[0] - 18, by = L.goal[3] - 56;
  { const f = calm ? .5 : .5 + Math.sin(T / 30) * .12; for (const [r, a] of [[56, .12], [42, .16], [30, .2]]) { v.fillStyle = `rgba(255,230,163,${a * f * 2})`; v.beginPath(); v.ellipse(X(bx + 42), Y(by + 36), r, r * .72, 0, 0, 7); v.fill(); } }
  { const won = wonT > 0, wob = won && wonT < 16 && !calm ? (wonT % 4 < 2 ? 1 : -1) : 0; spr(won ? wonT < 16 ? 'box' : wonT < 26 ? 'box2' : wonT % 130 > 112 ? 'box1' : 'box0' : 'box', X(bx) + wob, Y(by)); if (!won) for (const [i, [x, y]] of [[-2, 12], [86, 14], [40, -8], [4, 46]].map(q => [q[0] + bx, q[1] + by]).entries()) { const p = (T / 9 + i * 7) % 24; if (p < 5) { const n = [1, 2, 3, 2, 1][Math.floor(p)]; v.fillStyle = '#fffbe0'; v.fillRect(X(x - n), Y(y), n * 2 + 1, 1); v.fillRect(X(x), Y(y - n), 1, n * 2 + 1); } } }
  for (const m of mess) { v.fillStyle = '#16222c'; v.fillRect(X(m[0] - 1), Y(m[1] - m[3] - 1), m[3] + 2, m[3] + 2); v.fillStyle = m[2]; v.fillRect(X(m[0]), Y(m[1] - m[3]), m[3], m[3]); }
  for (const q of lies) thing(q.k, X(q.x), Y(q.y), q.r, true);
  /* things teeter when the cat comes near */
  L.knocks.forEach((t, i) => { if (s.off[i]) return; const near = Math.abs(t.x - s.x) < 64 && Math.abs(t.y - s.y) < 40; thing(t.kind, X(t.x), Y(t.y + (t.hung ? SPR[t.kind][3] - 6 : 0)), near && !calm ? Math.sin(T / 3.2) * .09 : 0); const p = (T + i * 53) % 210; if (p < 15) { const n = [1, 2, 2, 1, 0][Math.floor(p / 3)], a = X(t.x + 6), b = Y(t.y - 13); v.fillStyle = '#fffdf0'; v.fillRect(a - n, b, n * 2 + 1, 1); v.fillRect(a, b - n, 1, n * 2 + 1); } });
  if (squash[1] > 0) { const p = L.plats[squash[0]]; v.fillStyle = `rgba(255,253,240,${squash[1] / 30})`; v.beginPath(); v.ellipse(X(s.x), Y(p.y + 3), 26 - squash[1], 4, 0, 0, 7); v.fill(); }
  /* everything behind the cat, kept so that near.js can put back what the cat must not be drawn over */
  if (behind.width !== VW || behind.height !== VH) { behind.width = VW; behind.height = VH; } behind.getContext('2d').drawImage(view, 0, 0);
  const deep = tucked(), cat = () => { const n = name(), r = SPR[n]; let to = 0, room = 99; if (s.on >= 0) { const w = span(); if (w) { room = Math.max(0, w[1] + 4 - s.x); const m = Math.min(8, (w[1] - w[0]) / 2); to = clamp(s.x, w[0] + m, w[1] - m) - s.x; } } off += (to - off) * .4; const by = NEAR.shift(L, s, n, room, T, off), low = NEAR.lane(L, s, T), cl = s.climb >= 0, hug = clings(); v.save(); if (deep) halfOut(X, Y); v.translate(R(X(s.x + (cl ? -s.face * 9 : hug ? -s.wside * 5 : off) + by)), R(Y(s.y + (hug ? 6 : 0) + low))); if (s.face < 0) v.scale(-1, 1); v.drawImage(pics.sheet, r[0], r[1], r[2], r[3], -34, -48, r[2], r[3]); v.restore(); };
  if (!wonT && !deep) { cat(); NEAR.cover(L, s, (x, y, w, h) => { const a = Math.max(0, X(x)), b = Math.max(0, Y(y)), c = Math.min(VW, X(x) + w), d = Math.min(VH, Y(y) + h); if (c > a && d > b) v.drawImage(behind, a, b, c - a, d - b, a, b, c - a, d - b); }); }
  for (const q of drops) thing(q.k, X(q.x), Y(q.y), q.r, true);
  v.drawImage(pics.front, cx - L.left, cy, VW, VH, 0, 0, VW, VH);          // the near halves of walls and the cut edges of the house go over the cat
  L.ways.forEach((w, i) => { if (open[i] > 0) { v.save(); v.translate(-cx, -cy); WAYS.draw(v, w, open[i]); v.restore(); } }); if (!wonT && deep) cat(); L.ways.forEach((w, i) => { if (open[i] > 0) { v.save(); v.translate(-cx, -cy); WAYS.frame(v, w, open[i]); v.restore(); } });
  v.drawImage(pics.near, cx - L.left, cy, VW, VH, 0, 0, VW, VH);           // the near side of the furniture goes over the cat in any case, also while it crawls
  for (const b of bits) { const r = Math.max(1, R(b.r * (1 - b.t / b.n * .7))); v.fillStyle = b.c; v.fillRect(R(X(b.x) - r / 2), R(Y(b.y) - r / 2), r, r); }
  WEATHER.near(v, L, X, Y, T, calm, VW, VH, cx, cy);
  if (fade > 0) { const q = after ? fade - 1 : fade, rad = Math.hypot(VW, VH) * .62 * (1 - clamp(q, 0, 1)); if (calm) { v.fillStyle = `rgba(20,33,43,${clamp(q, 0, 1)})`; v.fillRect(0, 0, VW, VH); } else { v.fillStyle = '#14212b'; v.beginPath(); v.rect(0, 0, VW, VH); v.arc(clamp(X(s.x), 0, VW), clamp(Y(s.y - 18), 0, VH), Math.max(0, rad), 0, Math.PI * 2, true); v.fill(); } }
  g.drawImage(view, 0, 0, VW, VH, 0, 0, cv.width, cv.height);
}
function fit(snap) { const w = cv.parentElement.clientWidth, tall = w < 560 && innerHeight > innerWidth; VW = tall ? 380 : 640; VH = 360; const k = clamp(Math.ceil(w * (devicePixelRatio || 1) / VW), 1, 4); if (cv.width !== VW * k || view.width !== VW) { view.width = VW; view.height = VH; cv.width = VW * k; cv.height = VH * k; cv.style.aspectRatio = `${VW} / ${VH}`; } g.imageSmoothingEnabled = v.imageSmoothingEnabled = false; if (s && snap !== false) { const [x, y] = target(); cam.x = x; cam.y = y; } }
const toggle = (id, fn) => $(id).addEventListener('click', e => { const on = e.currentTarget.getAttribute('aria-pressed') !== 'true'; e.currentTarget.setAttribute('aria-pressed', on); fn(on); if (mode === 'play') cv.focus({ preventScroll: true }); });
$('play').addEventListener('click', () => start(0)); $('again').addEventListener('click', () => start(0)); $('keep').addEventListener('click', keep); for (const id of ['back', 't-back']) $(id).addEventListener('click', () => { again(); cv.focus({ preventScroll: true }); }); $('watch').addEventListener('click', () => { demo(); look(); }); $('hint').addEventListener('click', () => start(0)); cv.addEventListener('pointerdown', () => { cv.focus({ preventScroll: true }); if (mode === 'demo') start(0); });
document.querySelectorAll('#parts button').forEach((b, i) => b.addEventListener('click', () => start(i))); toggle('slow', on => slow = on); toggle('sound', on => { loud = on; if (on) beep(520, 780, .1); }); $('full').addEventListener('click', () => { try { document.fullscreenElement ? document.exitFullscreen() : $('stage').requestFullscreen().catch(() => {}); } catch (e) {} });
addEventListener('resize', () => fit()); document.addEventListener('fullscreenchange', () => fit());
let last = 0, acc = 0; function tick(now) { controller(); const dt = Math.min(.1, (now - last) / 1000); last = now; acc += dt * (slow ? .7 : 1); let n = 0; while (acc >= 1 / 60 && n < 7) { update(); acc -= 1 / 60; n++; } if (n === 7) acc = 0; draw(); requestAnimationFrame(tick); }
let left = 4; const go = () => { if (--left) return; $('wait').hidden = true; const boot = d => { if (d && d.mode === 'play') { start(d.begin); clock = d.clock; put(d.spot, d.off, d.moved); } else { demo(); if (calm) script = []; } requestAnimationFrame(t => { last = t; tick(t); }); }; const hot = window.claude && window.claude.hot; if (hot && hot.snapshot) hot.snapshot(() => ({ mode, begin, spot: Math.max(0, s.spot), clock, off: s.off, moved: s.moved })); hot && hot.ready ? hot.ready(boot) : boot(hot && hot.data); };
for (const n of ['sheet', 'house', 'front', 'near']) { const i = pics[n] = new Image(); i.onload = go; i.onerror = () => { $('wait').textContent = 'A picture did not load. Reload the page to try again.'; }; i.src = n + '.png'; }
window.__game = { get s() { return s; }, get mode() { return mode; }, get place() { return place; }, get drops() { return drops; }, get typed() { return typed; }, get open() { return open; }, pics, get cam() { return cam; }, start, demo, step: n => { for (let i = 0; i < n; i++) update(); draw(); }, view, press };
}
