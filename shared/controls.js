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
