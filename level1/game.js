/* Draws the level, reads the controls and keeps score. The movement itself lives in engine.js. */
{
const $ = id => document.getElementById(id), L = LEVEL, calm = matchMedia('(prefers-reduced-motion: reduce)').matches, coarse = matchMedia('(pointer:coarse)').matches;
const behind = document.createElement('canvas'), view = document.createElement('canvas'), v = view.getContext('2d'), cv = $('game'), g = cv.getContext('2d');
const pics = {}, clamp = (a, lo, hi) => Math.max(lo, Math.min(hi, a)), R = Math.round;
let VW = 640, VH = 360, T = 0, mode = 'demo', place = -1, begin = 0, s, cam = { x: 0, y: 0 }, bits = [], fade = 0, after = null, wonT = 0, batT = 0, drops = [], mess = [], stride = 0, still = 0, squash = [], swing = 0, script = [], clock = 0, slow = false, solid = false, loud = false, key = { x: 0, y: 0, jump: false };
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
function put(i, off) { NEAR.reset(); const p = L.spots[i]; s = spawn(L, p.x, p.y, p.face); s.spot = i; if (off) s.off = off.slice(); still = 0; bits = []; squash = []; batT = 0; fit(true); place = -1; show(); }
const load = () => { script = DEMO.split(' ').map(t => [t.charCodeAt(0) - 48, +t.slice(1)]); };
const next = () => { while (script.length && script[0][1] <= 0) script.shift(); if (!script.length) return { x: 0, y: 0, jump: false }; script[0][1]--; const c = script[0][0], q = c % 9; return { x: Math.floor(q / 3) - 1, y: q % 3 - 1, jump: c >= 9 }; };
function wipe(fn) { fade = 1; after = fn; }
function clean() { toast = [0, 0]; wonT = 0; fade = 0; after = null; drops = []; mess = []; }
function start(i) { mode = 'play'; begin = i; clock = 0; clean(); put(L.starts[i].spot); $('over').hidden = $('hint').hidden = true; look(); cv.focus({ preventScroll: true }); }
function demo() { mode = 'demo'; clean(); load(); put(0); $('over').hidden = true; $('hint').hidden = false; $('hint').textContent = 'Demo run. ' + (coarse ? 'Tap' : 'Click') + ' to play'; }
function again() { if (fade || wonT || mode !== 'play') return; const o = s.off, i = Math.max(0, s.spot); wipe(() => put(i, o)); }
/* after the box: hop back out and look for what is still standing */
function keep() { const o = s.off; mode = 'play'; wonT = 0; put(1, o); s.x = L.goal[2] + 40; s.y = L.goal[3]; s.face = 1; fit(true); $('over').hidden = true; look(); cv.focus({ preventScroll: true }); }
function look() { const r = $('stage').getBoundingClientRect(); if (r.top < 0 || r.top > innerHeight * .4) $('stage').scrollIntoView({ block: 'start', behavior: calm ? 'auto' : 'smooth' }); }
const puff = (x, y, n = 5) => { for (let i = 0; i < n; i++) bits.push({ x: x + (Math.random() - .5) * 16, y: y - 1, vx: (i % 2 ? 1 : -1) * (15 + Math.random() * 50), vy: -Math.random() * 30, t: 0, n: 12 + Math.random() * 9, c: i % 2 ? '#fff6dc' : '#d8cdb4', r: 3.2 }); };
const ringOf = (x, y, c) => { for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2; bits.push({ x, y, vx: Math.cos(a) * 80, vy: Math.sin(a) * 80, t: 0, n: 22, c, r: 3, soft: 1 }); } };
function events(e) {
  if (e & EV.jump) { puff(s.x, s.y); beep(300, 520, .1); } if (e & EV.land) { puff(s.x, s.y, 4); beep(150, 90, .06, 'sine', .08); }
  if (e & EV.bounce) { puff(s.x, s.y, 6); beep(200, 760, .18); const i = L.plats.findIndex(p => p.kind === 'bounce' && s.x + 8 > p.x0 && s.x - 8 < p.x1 && Math.abs(p.y - s.y) < 14); if (i >= 0) squash = [i, 12]; }
  if (e & EV.grab) beep(240, 300, .06); if (e & EV.knock) knock(s.hit);
  if (e & EV.won) { wonT = 1; [523, 659, 784, 1047].forEach((f, i) => beep(f, f, .16, 'triangle', .07, i * .1)); ringOf(L.goal[0] + 24, L.goal[1], '#ffe6a3'); if (mode === 'play') { mode = 'won'; finish(); } }
}
/* ---------- the toaster: up comes the toast when the cat lands beside it, and it only does it again once the cat has been away ---------- */
const BESIDE = L.plats.findIndex(p => p.holds === 'a toaster'); let toast = [0, 0];
function ding() { const [t, n] = toast; if (!n && s.on === BESIDE) { toast = [1, 1]; beep(1400, 1500, .22, 'sine', .07); beep(2100, 2200, .3, 'sine', .04, .05); } else if (t && t < 60) toast[0]++; else if (n && s.on !== BESIDE && toast[1]++ > 240) toast = [0, 0]; }
/* the slices are cut off at the slot, so they come up out of the toaster */
function drawToaster(X, Y) { const x = X(L.toaster), y = Y(L.plats[BESIDE].y) + 1, t = toast[0], up = !t ? 4 : t < 34 && !calm ? Math.max(8, R(28 * Math.sin(t / 34 * Math.PI))) : 8, q = SPR.toaster, r = SPR.toast, k = calm || !t || t > 12 ? 0 : t % 4 < 2 ? 1 : 0; v.fillStyle="rgba(52,29,27,.35)";v.fillRect(x-10,y+1,34,2);v.drawImage(pics.sheet, q[0], q[1], q[2], q[3], x - 20 + k, y - q[3] + 2, q[2], q[3]); for (const dx of [-3, 9]) { const h = Math.min(up, r[3] - 1); v.drawImage(pics.sheet, r[0], r[1], r[2], h, x + dx + k - 9, y - 21 - up, r[2], h); } }
/* ---------- knock-offs ---------- */
const CRUMBS = {
  mug: ['#477caa','#fac769','#fff3cf'], plate: ['#315582','#cc354e','#fff3cf'],
  teapot: ['#477caa','#ed5760','#fffbed'], vase: ['#4bc6ae','#9be6c3','#cc354e'],
  clock: ['#b12f34','#fff3cf','#fac769'], pot: ['#d86235','#83a843','#842d32'],
  bowl: ['#376795','#fff3cf','#eeb45e'], jar: ['#8ad3b8','#edaa54','#70412d']
};
// The same fragment travels through the air, bounces, and comes to rest.
// Each pattern is anchored on its lowest row, including on narrow stools.
const fragments = {
  chip: ['..2','210','10.'], rim:['2222.','01112','..001'],
  wedge:['2....','1222.','01112','.001.'], handle:['.222.','21012','10.10','..10.'],
  petal:['.22.','2111','.10.'], leaf:['...2','..21','.210','10..'],
  gear:['..1..','.212.','21.11','.110.','..0..'],
  cookie:['.222.','21211','11101','10111','.000.'],
  spoon:['...22','...21','..1..','.1...','0....'],
  soil:['..1..','.1101','10000'], sliver:['..2.','.21.','2100']
};
const scatter = {
  mug:['handle','wedge','rim'],plate:['rim','wedge','rim'],
  bowl:['spoon','rim','wedge'],teapot:['handle','rim','wedge'],
  clock:['gear','wedge','gear'],vase:['petal','leaf','wedge'],
  jar:['cookie','sliver','cookie'],pot:['leaf','soil','petal']
};
const materials = {
  gear:['#71472c','#d5953b','#ffdf83'],cookie:['#7b4229','#e99440','#ffd98b'],
  leaf:['#204436','#59883d','#b1c85d'],petal:['#812139','#d83e52','#ff9990'],
  soil:['#573228','#956239','#d08c4f'],spoon:['#445368','#99babc','#f9ecca'],
  sliver:['#24646b','#76c6b8','#e9fff3']
};
function breakApart(q){
  const base=L.plats.find(p=>p.y===q.floor&&q.to>=p.x0&&q.to<=p.x1);
  const lo=Math.max(q.to-14,base?base.x0+3:q.to-14);
  const hi=Math.min(q.to+14,base?base.x1-3:q.to+14);
  for(let i=0;i<7;i++){
    const type=i%2?scatter[q.k][(i-1)/2]:i===4?'rim':'chip';
    const palette=materials[type]||['#5f4141',CRUMBS[q.k][i%3],'#fff2c6'];
    const x=clamp(q.to,lo,hi),target=lo+(hi-lo)*(i+.35+Math.random()*.3)/7;
    const frames=calm?0:11+Math.floor(Math.random()*10);
    const b={x,y:q.floor,flip:i%2,pattern:fragments[type],palette,
      floor:q.floor,frames,vx:(target-x)/(frames+2),vy:-.083*frames,t:0};
    if(calm)b.x=target;
    mess.push(b);
  }
}
function moveFragments(){
  for(const m of mess){
    if(!m.frames)continue;
    m.t++;m.x+=m.vx;m.y+=m.vy;m.vy+=.166;
    if(m.t>=m.frames){
      m.y=m.floor;
      if(m.frames>6){m.frames=5;m.vx*=.4;m.vy=-.33;m.t=0}
      else m.frames=0;
    }
  }
}
function drawFragments(X,Y){
  for(const m of mess){
    const x=X(R(m.x)),y=Y(R(m.y)),a=m.pattern,w=a[0].length;
    if(x<-6||x>VW+6)continue;
    v.fillStyle='rgba(50,26,34,.37)';v.fillRect(x-2,Y(m.floor)+1,w+1,1);
    const flip=m.frames&&m.t%8<4?!m.flip:m.flip;
    for(let j=0;j<a.length;j++)for(let i=0;i<w;i++){
      if(a[j][i]==='.')continue;
      v.fillStyle=m.palette[+a[j][i]];
      v.fillRect(x+(flip?w-1-i:i)-(w>>1),y+j-a.length+1,1,1);
    }
  }
}
function knock(i) { const t = L.knocks[i], g = tumble(L, t, Math.sign(t.x - s.x) || s.face); drops.push({ k: t.kind, x: t.x, y: t.y, top: t.y, d: g.d, edge: g.edge, to: g.to, floor: g.floor, vy: -70, r: 0, t: 0 }); if (s.on >= 0) batT = 14; beep(520, 340, .07, 'square', .03); show(true); }
function fallen() {
  for (const q of drops) {
    /* first it slides to the edge, rattling, and then it tips over and falls. q.r is how far it has turned */
    q.t++; const over = q.d * (q.x - q.edge) >= 0, left = Math.abs(q.to - q.x); q.x = left < .8 ? q.to : q.x + Math.sign(q.to - q.x) * Math.max(.8, Math.min(3.4, left * .16)); q.vy = Math.min(420, q.vy + 15); q.y += q.vy / 60;
    if (!over) { if (q.y >= q.top) { q.y = q.top; q.vy = 0; } q.r = q.d * Math.abs(Math.sin(q.t * .5)) * .13; if (q.t % 7 === 1) beep(240, 200, .03, 'square', .015); continue; }
    q.r += q.d * .07;
    if (q.y >= q.floor) { q.done = 1; breakApart(q); beep(1900, 700, .05, 'square', .035); beep(2600, 1100, .09, 'triangle', .05, .04); beep(1500, 500, .08, 'square', .02, .07); } }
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
  T++; for (const b of bits) { b.t++; b.x += b.vx / 60; b.y += b.vy / 60; b.vy += b.soft ? 0 : 4; b.vx *= .95; } bits = bits.filter(b => b.t < b.n); if (squash[1] > 0) squash[1]--; if (batT > 0) batT--; moveFragments(); fallen(); ding();
  if (after) { if ((fade += .075) >= 2) { const f = after; after = null; fade = 1; f(); } return; } if (fade > 0) fade = Math.max(0, fade - .075);
  if (wonT) { wonT++; if (mode === 'demo' && wonT > 170) wipe(demo); return follow(); }
  const k = mode === 'demo' ? next() : buttons(); if (mode === 'play') clock++; const x0 = s.x; step(L, s, k); off -= s.pull; key = k; stride += Math.abs(s.x - x0); still = s.on >= 0 && Math.abs(s.vx) < 20 && !k.x ? still + 1 : 0;
  events(s.ev); if (L.placeAt(s.x, s.y) !== place) show(); follow();
}
function target() { return [clamp(s.x - VW / 2 + s.face * 40, L.left, L.w - VW), clamp(s.y - 18 - VH * .56, 0, L.h - VH)]; }
function follow() { const [x, y] = target(); cam.x += (x - cam.x) * .06; cam.y += (y - cam.y) * (s.vy > 250 ? .16 : .075); $('clock').textContent = time(mode === 'demo' ? 0 : clock / 60); }
/* ---------- drawing ---------- */
const spr = (n, x, y) => { const r = SPR[n]; v.drawImage(pics.sheet, r[0], r[1], r[2], r[3], R(x), R(y), r[2], r[3]); };
function span() { const p = L.plats[s.on]; if (!p) return null; const q = L.plats.filter(q => !q.rope && q.y === p.y && s.x + 8 > q.x0 && s.x - 8 < q.x1); return p.rope || !q.length ? null : [Math.min(...q.map(a => a.x0)), Math.max(...q.map(a => a.x1))]; }
function name() { if (s.climb >= 0) return 'climb' + (Math.abs(s.vy) > 10 ? Math.floor(s.y / 12) & 1 : 0); if (s.on < 0) return s.vy < -60 ? 'jump' : 'fall'; if (batT) return 'bat'; if (Math.abs(s.vx) > 24) return 'run' + Math.floor(stride / 11) % 6; const w = span(); if (key.y < 0) return 'look'; if (w && w[1] - w[0] < 20 || L.plats[s.on].rope) return 'perch' + [0, 1, 0, 2][Math.floor(T / 14) % 4]; return still < 6 ? 'perch0' : still > 40 && T % 210 < 8 ? 'blink' : 'sit' + (Math.floor(T / 34) & 1); }
let off = 0;
/* the sawn end of the wall over the doorway goes over the cat, so it really passes through */

function thing(k, x, y, r = 0, rest) { const q = SPR[k]; v.save(); if (rest && r) y -= (Math.abs(Math.sin(r)) * (q[2] - 4) + Math.abs(Math.cos(r)) * q[3] - q[3]) / 2; v.translate(R(x), R(y)); if (r) { v.translate(0, -q[3] / 2); v.rotate(r); v.translate(0, q[3] / 2); } v.drawImage(pics.sheet, q[0], q[1], q[2], q[3], -(q[2] >> 1), -q[3] + 1, q[2], q[3]); v.restore(); }
// Bake reflected window light into the prop cells once, leaving cat poses intact.
function lightProps() {
  const sheet = document.createElement('canvas'), c = sheet.getContext('2d');
  sheet.width = pics.sheet.width; sheet.height = pics.sheet.height;
  c.drawImage(pics.sheet, 0, 0);
  c.globalCompositeOperation = 'source-atop';
  for (const k of new Set([...L.knocks.map(o => o.kind), 'box', 'box0', 'box1', 'box2', 'toaster'])) {
    const [x,y,w,h] = SPR[k], g = c.createLinearGradient(x,y,x+w,y+h);
    g.addColorStop(0,'#fff3ac66'); g.addColorStop(.42,'#ffc9630a');
    g.addColorStop(.65,'#78412d24'); g.addColorStop(1,'#19253688');
    c.fillStyle = g; c.fillRect(x,y,w,h);
  }
  pics.sheet = sheet;
}
function morning(X,Y) {
  const x = X(565), y = Y(199);
  if (x > -80 && x < VW+80) {
    const halo = v.createRadialGradient(x,y,5,x,y,76);
    halo.addColorStop(0,'#fff3a8ee'); halo.addColorStop(.52,'#ffcf6660'); halo.addColorStop(1,'#ffba4000');
    v.fillStyle = halo; v.fillRect(x-76,y-76,152,152);
  }
  if (calm) return;
  // Individual flecks of dust in the shafts of sunlight.
  const { windows, head, sill, rail, run } = L.daylight;
  for (const [a,b] of windows) {
    if (X(a)>VW || X(b)<-180) continue;
    for (let i=0;i<18;i++) {
      const sx=a+12+i*37%(b-a-24), sy=head+13+i*29%(sill-head-26);
      if (Math.abs(sx-(a+b)/2)<4 || Math.abs(sy-rail)<4) continue;
      const h=(i*47+T*.09)%116, t=T*.012+i*13.72;
      v.fillStyle="rgba(255,242,184,"+((.28+.26*Math.sin(t))*Math.sin(Math.PI*h/116))+")";
      v.fillRect(X(R(sx+h*run+3*Math.sin(t))),Y(R(sy+h)),1,1);
    }
  }
}
function draw() {
  const cx = R(cam.x), cy = R(cam.y), X = x => x - cx, Y = y => y - cy; v.fillStyle = '#14212b'; v.fillRect(0, 0, VW, VH); v.drawImage(pics['home.png'], cx - L.left, cy, VW, VH, 0, 0, VW, VH); morning(X,Y); drawToaster(X, Y);
  const bx = L.goal[0] - 18, by = L.goal[3] - 56;
  // The box rests on the cabinet. Light shines up through the opening.
  v.save();v.fillStyle='rgba(55,27,24,.48)';v.beginPath();
  v.ellipse(X(bx+44),Y(by+57),27,3,0,0,2*Math.PI);v.fill();
  const gx=X(bx+42),gy=Y(by+27);
  { const won = wonT > 0, wob = won && wonT < 16 && !calm ? (wonT % 4 < 2 ? 1 : -1) : 0; spr(won ? wonT < 16 ? 'box' : wonT < 26 ? 'box2' : wonT % 130 > 112 ? 'box1' : 'box0' : 'box', X(bx) + wob, Y(by)); if(!won){
    const light=v.createRadialGradient(gx,gy,1,gx,gy,26);
    light.addColorStop(0,"#fff8b8e0");light.addColorStop(.52,"#ffcb5850");light.addColorStop(1,"#ffb74700");
    v.translate(gx,gy);v.scale(1,.64);v.fillStyle=light;v.fillRect(-27,-27,54,54);
  } v.restore(); if (!won) for (const [i, [x, y]] of [[-2, 12], [86, 14], [40, -8], [4, 46]].map(q => [q[0] + bx, q[1] + by]).entries()) { const p = (T / 9 + i * 7) % 24; if (p < 5) { const n = [1, 2, 3, 2, 1][Math.floor(p)]; v.fillStyle = '#fffbe0'; v.fillRect(X(x - n), Y(y), n * 2 + 1, 1); v.fillRect(X(x), Y(y - n), 1, n * 2 + 1); } } }
  drawFragments(X,Y);
  /* things teeter when the cat comes near */
  L.knocks.forEach((t,i)=>{
    if(s.off[i])return;
    const x=X(t.x), y=Y(t.y), [, ,w,h]=SPR[t.kind];
    const near=Math.abs(t.x-s.x)<64 && Math.abs(t.y-s.y)<40;
    // Contact shadow belongs to the standing object and leaves with it.
    v.fillStyle='rgba(37,21,33,.42)';
    v.beginPath();v.ellipse(x+2,y+1,Math.ceil(w*.37),1.5,0,0,Math.PI*2);v.fill();
    thing(t.kind,x,y,near&&!calm?Math.sin(T/3.2)*.09:0);
    const phase=(T+i*53)%210;
    if(phase<15){
      const n=[1,2,2,1,0][Math.floor(phase/3)];
      const a=x+Math.round(w*.29),b=y-Math.round(h*.78);
      v.fillStyle='#fffdf0';v.fillRect(a-n,b,n*2+1,1);v.fillRect(a,b-n,1,n*2+1);
    }
  });
  if (squash[1] > 0) { const p = L.plats[squash[0]]; v.fillStyle = `rgba(255,253,240,${squash[1] / 30})`; v.beginPath(); v.ellipse(X(s.x), Y(p.y + 3), 26 - squash[1], 4, 0, 0, 7); v.fill(); }
  /* everything behind the cat, kept so that near.js can put back what the cat must not be drawn over */
  if (behind.width !== VW || behind.height !== VH) { behind.width = VW; behind.height = VH; } behind.getContext('2d').drawImage(view, 0, 0);
  if (!wonT) { const n = name(), r = SPR[n]; let to = 0, room = 99; if (s.on >= 0) { const w = span(); if (w) { room = Math.max(0, w[1] + 4 - s.x); const m = Math.min(8, (w[1] - w[0]) / 2); to = clamp(s.x, w[0] + m, w[1] - m) - s.x; } } off += (to - off) * .4; const by = NEAR.shift(L, s, n, room, T), low = NEAR.lane(L, s, T), cl = s.climb >= 0; v.save(); v.translate(R(X(s.x + (cl ? -s.face * 9 : off) + by)), R(Y(s.y + low))); if (s.face < 0) v.scale(-1, 1); v.drawImage(pics.sheet, r[0], r[1], r[2], r[3], -34, -48, r[2], r[3]); v.restore(); }
  if (!wonT) NEAR.cover(L, s, (x, y, w, h) => { const a = Math.max(0, X(x)), b = Math.max(0, Y(y)), c = Math.min(VW, X(x) + w), d = Math.min(VH, Y(y) + h); if (c > a && d > b) v.drawImage(behind, a, b, c - a, d - b, a, b, c - a, d - b); });
  // The arch trim belongs to the painted foreground.
  v.drawImage(pics['home.png'], 549, 218, 15, 42, X(513), Y(218), 15, 42);
  if (!NEAR.inFront()) v.drawImage(pics['near.png'], cx - L.left, cy, VW, VH, 0, 0, VW, VH);          // the near arms and posts of the furniture the cat sits in
  for (const q of drops) thing(q.k, X(q.x), Y(q.y), q.r, true);
  for(const b of bits){
    const r=Math.max(1,R(b.r*(1-b.t/b.n*.7))),x=R(X(b.x)),y=R(Y(b.y));
    v.globalAlpha=(1-b.t/b.n)*(b.soft ? .95 : .52);v.fillStyle=b.c;
    if(b.soft){v.fillRect(x-r,y,2*r+1,1);v.fillRect(x,y-r,1,2*r+1)}
    else{v.fillRect(x-1,y,r,1);if(r>1)v.fillRect(x,y-1,1,1)}
  }
  v.globalAlpha=1;
  if (solid) { v.fillStyle = 'rgba(12,24,30,.5)'; v.fillRect(0, 0, VW, VH); v.fillStyle = 'rgba(185,140,240,.55)'; L.walls.forEach(w => v.fillRect(X(w.x0), Y(w.y0), w.x1 - w.x0, w.y1 - w.y0)); L.plats.forEach((p, i) => { v.fillStyle = p.kind === 'bounce' ? '#ee6f9d' : p.kind === 'loose' ? '#ffd98c' : '#fffdf0'; if (s.fall[i] < 0) return; if (p.rope) for (let x = p.x0; x < p.x1; x += 3) v.fillRect(X(x), Y(topOf(p, x)), 2, 3); else v.fillRect(X(p.x0), Y(p.y), p.x1 - p.x0, 3); }); v.fillStyle = '#7fc4ea'; L.climbs.forEach(c => v.fillRect(X(c.x - 2), Y(c.y0), 5, c.y1 - c.y0)); v.fillStyle = '#fdc274'; v.fillRect(X(s.x - 8), Y(s.y - 2), 16, 3); }
  if (fade > 0) { const q = after ? fade - 1 : fade, rad = Math.hypot(VW, VH) * .62 * (1 - clamp(q, 0, 1)); if (calm) { v.fillStyle = `rgba(20,33,43,${clamp(q, 0, 1)})`; v.fillRect(0, 0, VW, VH); } else { v.fillStyle = '#14212b'; v.beginPath(); v.rect(0, 0, VW, VH); v.arc(clamp(X(s.x), 0, VW), clamp(Y(s.y - 18), 0, VH), Math.max(0, rad), 0, Math.PI * 2, true); v.fill(); } }
  g.drawImage(view, 0, 0, VW, VH, 0, 0, cv.width, cv.height);
}
function fit(snap) { const w = cv.parentElement.clientWidth, tall = w < 560 && innerHeight > innerWidth; VW = tall ? 380 : 640; VH = 360; const k = clamp(Math.ceil(w * (devicePixelRatio || 1) / VW), 1, 4); if (cv.width !== VW * k || view.width !== VW) { view.width = VW; view.height = VH; cv.width = VW * k; cv.height = VH * k; cv.style.aspectRatio = `${VW} / ${VH}`; } g.imageSmoothingEnabled = v.imageSmoothingEnabled = false; if (s && snap !== false) { const [x, y] = target(); cam.x = x; cam.y = y; } }
const toggle = (id, fn) => $(id).addEventListener('click', e => { const on = e.currentTarget.getAttribute('aria-pressed') !== 'true'; e.currentTarget.setAttribute('aria-pressed', on); fn(on); if (mode === 'play') cv.focus({ preventScroll: true }); });
$('play').addEventListener('click', () => start(0)); $('again').addEventListener('click', () => start(0)); $('keep').addEventListener('click', keep); for (const id of ['back', 't-back']) $(id).addEventListener('click', () => { again(); cv.focus({ preventScroll: true }); }); $('watch').addEventListener('click', () => { demo(); look(); }); $('hint').addEventListener('click', () => start(0)); cv.addEventListener('pointerdown', () => { cv.focus({ preventScroll: true }); if (mode === 'demo') start(0); });
document.querySelectorAll('#parts button').forEach((b, i) => b.addEventListener('click', () => start(i))); toggle('slow', on => slow = on); toggle('solid', on => { solid = on; look(); }); toggle('sound', on => { loud = on; if (on) beep(520, 780, .1); }); $('full').addEventListener('click', () => { try { document.fullscreenElement ? document.exitFullscreen() : $('stage').requestFullscreen().catch(() => {}); } catch (e) {} });
addEventListener('resize', () => fit()); document.addEventListener('fullscreenchange', () => fit());
let last = 0, acc = 0; function tick(now) { controller(); const dt = Math.min(.1, (now - last) / 1000); last = now; acc += dt * (slow ? .7 : 1); let n = 0; while (acc >= 1 / 60 && n < 7) { update(); acc -= 1 / 60; n++; } if (n === 7) acc = 0; draw(); requestAnimationFrame(tick); }
let left = 3; const go = () => { if (--left) return; lightProps(); $('wait').hidden = true; const boot = d => { if (d && d.mode === 'play') { start(d.begin); clock = d.clock; put(d.spot, d.off); } else { demo(); if (calm) script = []; } requestAnimationFrame(t => { last = t; tick(t); }); }; const hot = window.claude && window.claude.hot; if (hot && hot.snapshot) hot.snapshot(() => ({ mode, begin, spot: Math.max(0, s.spot), clock, off: s.off })); hot && hot.ready ? hot.ready(boot) : boot(hot && hot.data); };
for (const n of ['sheet', 'home.png', 'near.png']) { const i = pics[n] = new Image(); i.onload = go; i.onerror = () => { $('wait').textContent = 'A picture did not load. Reload the page to try again.'; }; i.src = n === 'sheet' ? 'sheet.png' : n; }
window.__game = { get s() { return s; }, get mode() { return mode; }, get place() { return place; }, get drops() { return drops; }, get toast() { return toast; }, get cam() { return cam; }, start, demo, step: n => { for (let i = 0; i < n; i++) update(); draw(); }, view, press };
}
