/* Movement. Arrows and one button: jump. Climbing, bouncing and knocking things off need no button at all.
   Positions are art pixels (640 across the screen). step() is one sixtieth of a second. */
const MOVE = { run: 180, accel: 2000, brake: 800, air: 0.65, jump: 230, boost: 60, hold: 12, gravity: 1800, peak: 80, fall: 340, late: 6, early: 7,
  bounce: 620, bounceHigh: 710, climb: 100, slide: 130, crumble: 32, back: 130, feet: 8, side: 7, tall: 22, nudge: 6, paw: 14, paws: 6,
  /* trying out: wall kicks and squeezing */ kickOut: 215, kickLock: 14, kickLate: 7, cling: 90, low: 11, crawl: 105,
  /* things that move under the cat lift it by this much a frame, never in one jump */ lift: 5 };
const EV = { jump: 1, land: 2, bounce: 4, grab: 8, spot: 16, knock: 32, won: 128, crumble: 256, push: 512, wobble: 1024, squeeze: 2048, kick: 4096, paws: 8192 };
/* Some things only exist before or after the cat has knocked something: before: 2 means until thing 2 has moved, after: 2 means once it has come to rest, until: 2 means up to that moment. */
const live = (q, s) => { const m = s && s.moved || []; return (q.after === undefined || m[q.after] >= (q.wait || 20)) && (q.before === undefined || !m[q.before]) && (q.until === undefined || (m[q.until] || 0) < (q.wait || 20)); };
const near = (v, to, by) => v < to ? Math.min(v + by, to) : Math.max(v - by, to);
/* A washing line sags, so its height depends on where the cat is. */
const topOf = (p, x) => { if (!p.rope) return p.y; const u = Math.max(0, Math.min(1, (x - p.x0) / (p.x1 - p.x0))); return Math.round(p.y + (p.yEnd - p.y) * u + p.sag * (1 - (2 * u - 1) ** 2)); };
const spawn = (L, x, y, face = 1) => ({ x, y, rx: 0, ry: 0, vx: 0, vy: 0, face, on: -1, late: 0, early: 0, hold: 0, climb: -1, free: 0, was: false, t: 0, ev: 0, won: 0, spot: -1, hit: -1, off: L.knocks.map(() => 0), fall: L.plats.map(() => 0), moved: (L.pushes || []).map(() => 0), push: -1, flat: 0, wside: 0, wlate: 0, lock: 0, bump: 0, up: 0 });
const copy = s => ({ ...s, off: s.off.slice(), fall: s.fall.slice(), moved: s.moved.slice() });
/* Walls, floors and ceilings: the wall the cat's body would be inside, if any. */
const inside = (L, x, y, s) => { const M = MOVE, tall = s && s.flat ? M.low : M.tall; for (const w of L.walls) if (live(w, s) && x + M.side > w.x0 && x - M.side < w.x1 && y > w.y0 && y - tall < w.y1) return w; return null; };
/* Is there a wall right beside the cat, on side d, that it can kick off? Those are wrapped in scratching-post rope. kick: 1 is rope on the right-hand face, -1 on the left, true on both. */
const rope = (L, s, d) => L.walls.some(w => w.kick && (w.kick === true || w.kick === -d) && live(w, s) && s.x + d * 3 + MOVE.side > w.x0 && s.x + d * 3 - MOVE.side < w.x1 && s.y - 4 > w.y0 && s.y - 14 < w.y1);
function step(L, s, k) {
  const M = MOVE, dt = 1 / 60; s.ev = 0; s.hit = -1; s.pull = 0; s.push = -1; s.bump = 0; if (s.won) return s; const was = s.y;
  const hit = k.jump && !s.was; s.was = !!k.jump; s.t++; s.early = hit ? M.early : s.early > 0 ? s.early - 1 : 0; if (s.free > 0) s.free--;
  const F = M.feet, over = (p, x) => x + F > p.x0 && x - F < p.x1;
  L.plats.forEach((p, i) => { if (p.kind !== 'loose') return; if (s.fall[i] > 0) { if (++s.fall[i] > M.crumble) s.fall[i] = -M.back; } else if (s.fall[i] < 0) s.fall[i]++; else if (s.on === i) { s.fall[i] = 1; s.ev |= EV.crumble; } });
  if (s.on >= 0) { const p = L.plats[s.on]; if (!over(p, s.x) || s.fall[s.on] < 0 || !live(p, s)) s.on = -1; else { s.y = topOf(p, s.x); s.late = M.late; } } else if (s.late > 0) s.late--;
  const grab = (r, yy) => L.climbs.findIndex(c => live(c, s) && Math.abs(c.x - s.x) < r && yy > c.y0 + 4 && yy <= c.y1);
  if (s.climb >= 0) {
    /* curtains, ropes and drainpipes: up and down with the arrows, jump to let go */
    const c = L.climbs[s.climb]; s.x = c.x; s.vx = 0; s.rx = 0; if (c.wall) s.face = c.wall; else if (k.x) s.face = k.x;
    s.vy = k.y < 0 ? -M.climb : k.y > 0 ? M.slide : 0; s.ry += s.vy * dt; const n = Math.round(s.ry); s.ry -= n; s.y += n;
    if (s.y < c.y0) { if (c.top !== undefined) { s.y = c.top; s.climb = -1; s.vy = 0; s.on = L.plats.findIndex(p => !p.rope && p.y === c.top && over(p, s.x)); s.ev |= EV.land; } else { s.y = c.y0; s.vy = 0; } }
    if (s.y > c.y1) { s.y = c.y1 + 1; s.climb = -1; s.free = 20; }
    if (s.climb >= 0 && s.early > 0) { s.early = 0; s.climb = -1; s.free = 16; s.vy = -M.jump; s.hold = M.hold; s.vx = k.x * M.run; if (k.x) s.face = k.x; s.ev |= EV.jump; }
  } else {
    /* for a moment after a wall kick the cat flies away from the wall, whatever is held */
    const kx = s.lock > 0 ? -s.wside : k.x, top = s.flat ? M.crawl : M.run; if (s.lock > 0) s.lock--; if (s.wlate > 0) s.wlate--;
    const a = s.on >= 0 ? 1 : M.air; if (Math.abs(s.vx) > top && Math.sign(s.vx) === kx) s.vx = near(s.vx, top * kx, (s.flat ? M.accel : M.brake) * a * dt); else s.vx = near(s.vx, top * kx, M.accel * a * dt);
    if (kx) s.face = kx;
    if (s.on < 0 && !s.flat) for (const d of [kx || s.face, -(kx || s.face)]) if (rope(L, s, d)) { if (d !== s.wside) s.lock = 0; s.wside = d; s.wlate = M.kickLate; break; }
    if (s.flat) s.early = 0;
    if (s.on < 0) s.vy = near(s.vy, M.fall, M.gravity * dt * (Math.abs(s.vy) < M.peak && k.jump ? .5 : 1)); else s.vy = 0;
    if (s.hold > 0) { s.hold--; if (k.jump) s.vy = Math.min(s.vy, -M.jump); else s.hold = 0; }
    if (s.early > 0 && s.late > 0) { s.early = 0; s.late = 0; s.on = -1; s.vy = -M.jump; s.vx += M.boost * k.x; s.hold = M.hold; s.ev |= EV.jump; }
    else if (s.early > 0 && s.wlate > 0 && s.on < 0) { s.early = 0; s.wlate = 0; s.vy = -M.jump; s.hold = M.hold; s.vx = -s.wside * M.kickOut; s.face = -s.wside; s.lock = M.kickLock; s.ev |= EV.kick; }
    if (s.wlate === M.kickLate && k.x === s.wside && s.vy > M.cling) s.vy = M.cling;          // claws in: a slow slide down the rope
    s.rx += s.vx * dt; let n = Math.round(s.rx); s.rx -= n;
    for (; n; n -= Math.sign(n)) { const q = s.x + Math.sign(n); let stop = q < L.x0 || q > L.x1 || !!inside(L, q, s.y, s);
      if (stop && !s.flat) { const i = (L.gaps || []).findIndex(g => live(g, s) && q + M.side > g.x0 && q - M.side < g.x1 && s.y > g.y0 - 2 && s.y <= g.y1 + 8); if (i >= 0) { const g = L.gaps[i]; s.flat = i + 1; if (inside(L, q, g.y1, s)) s.flat = 0; else { stop = false; s.y = g.y1; s.vy = 0; s.ry = 0; s.hold = 0; s.lock = 0; s.on = L.plats.findIndex(p => live(p, s) && !p.rope && p.y === g.y1 && over(p, q)); s.ev |= EV.squeeze; } } }
      if (stop) { s.bump = Math.sign(n); s.vx = 0; s.rx = 0; break; } s.x = q; }
    if (s.flat) { const f = s.flat; s.flat = 0; if (inside(L, s.x, s.y, s)) s.flat = f; }
    s.ry += s.vy * dt; n = Math.round(s.ry); s.ry -= n; const y0 = s.y;
    for (; n < 0; n++) {      /* going up: bump the ceiling, but slide round a corner that is only just in the way */
      if (!inside(L, s.x, s.y - 1, s)) { s.y--; continue; }
      let d = 0; for (let i = 1; i <= M.nudge && !d; i++) d = !inside(L, s.x + i, s.y - 1, s) ? i : !inside(L, s.x - i, s.y - 1, s) ? -i : 0;
      if (d) { s.x += d; s.y--; } else { s.vy = 0; s.hold = 0; s.ry = 0; break; }
    }
    s.y += Math.max(0, n);
    if (s.on < 0 && s.vy >= 0) {
      let best = -1, by = 1e9; L.plats.forEach((p, i) => { if (s.fall[i] < 0 || !live(p, s) || !over(p, s.x)) return; const t = topOf(p, s.x), slack = p.rope ? 6 : 0; if (y0 <= t + slack && s.y >= t && t < by) { best = i; by = t; } });
      if (best >= 0) { s.y = by; s.ry = 0; const p = L.plats[best]; if (p.kind === 'bounce') { s.vy = -(k.jump ? M.bounceHigh : M.bounce); s.early = 0; s.late = 0; s.ev |= EV.bounce; } else { s.vy = 0; s.on = best; s.late = M.late; s.lock = 0; s.wlate = 0; s.ev |= EV.land; } }
    }
    /* paws on the edge: falling, steering for a ledge and only just short of it. The picture's front paws are over it by then, so the cat gets up.
       paw: how far ahead of its middle they reach, paws: how far its feet may be below the edge. pull: how far it was moved along, which game.js spreads over a few frames */
    if (s.on < 0 && s.vy >= 0 && k.x && !s.flat && !s.lock) { let b = -1, h = M.paws + 1; L.plats.forEach((p, i) => { if (p.rope || p.kind === 'bounce' || s.fall[i] < 0 || !live(p, s)) return; const e = k.x > 0 ? p.x0 : p.x1, far = k.x * (e - s.x), up = s.y - p.y; if (up >= 0 && up < h && far >= -2 && far <= M.paw && !inside(L, s.x, p.y, s) && !inside(L, e - k.x * (F - 2), p.y, s)) { b = i; h = up; } });
      if (b >= 0) { const p = L.plats[b], x = (k.x > 0 ? p.x0 : p.x1) - k.x * (F - 2); if (k.x * (x - s.x) > 0) { s.pull = x - s.x; s.x = x; s.rx = 0; } s.y = p.y; s.ry = 0; s.vy = 0; s.on = b; s.late = M.late; s.wlate = 0; s.ev |= EV.land | EV.paws; } }
    /* the cat grabs a pipe, rope or curtain by itself when it drops beside one, or whenever up is held */
    let i = -1; if (s.on < 0) { if (s.free === 0 && s.vy >= -40 && k.y <= 0 && Math.abs(s.vx) < 90) i = grab(9, s.y); if (i < 0 && k.y < 0 && s.free === 0) i = grab(12, s.y); } else if (k.y < 0 && !k.x) i = grab(14, s.y - 2);
    if (i >= 0) { if (s.on >= 0) s.y -= 2; s.on = -1; s.climb = i; s.vy = 0; s.hold = 0; s.late = 0; s.ev |= EV.grab; }
  }
  L.knocks.forEach((t, i) => { if (!s.off[i] && Math.abs(t.x - s.x) < 19 && s.y > t.y - 20 && s.y < t.y + 14) { s.off[i] = 1; s.hit = i; s.ev |= EV.knock; } });
  /* things that make a way when the cat bats them. They are solid until they have moved (see the walls in the level), and only a real touch counts:
     walking or jumping into the side, or, for something that hangs over an edge (under), a jump that reaches it from below. soft: not solid, so any touch will do. dir: the only way they go over */
  (L.pushes || []).forEach((t, i) => { if (s.moved[i]) { if (s.moved[i] < 999) s.moved[i]++; return; }
    const [x0, x1, tall] = t.body, high = s.y - M.tall, d = s.bump, side = d && s.y > t.y - tall && high < t.y && (d > 0 ? Math.abs(x0 - s.x - M.side) <= 1 : Math.abs(s.x - M.side - x1) <= 1);
    const over = t.soft && s.x + M.side > x0 && s.x - M.side < x1 && s.y > t.y - tall && high < t.y, below = over || t.under && s.on < 0 && s.x + M.side > x0 && s.x - M.side < x1 && high >= t.y - 2 && high <= t.y + t.under; if (!side && !below) return;
    s.push = i; if (side && !below && t.dir && d !== t.dir) s.ev |= EV.wobble; else { s.moved[i] = 1; s.ev |= EV.push; } });
  /* something that lands where the cat is lifts it on top, a few pixels a frame */
  L.plats.forEach((p, i) => { if (p.after !== undefined && s.moved[p.after] === (p.wait || 20) && over(p, s.x) && s.y > p.y && s.y <= p.y + 44 && !inside(L, s.x, p.y, s)) s.up = i + 1; });
  if (s.up) { const i = s.up - 1, p = L.plats[i]; if (s.ev & EV.jump || !over(p, s.x) || s.y <= p.y || inside(L, s.x, Math.max(p.y, was - M.lift), s)) s.up = 0; else { s.y = Math.max(p.y, was - M.lift); s.ry = 0; s.vy = 0; s.hold = 0; s.late = M.late; s.on = -1; if (s.y === p.y) { s.on = i; s.up = 0; } } }
  L.spots.forEach((p, i) => { if (i !== s.spot && Math.abs(p.x - s.x) < 20 && Math.abs(p.y - s.y) < 12) { s.spot = i; s.ev |= EV.spot; } });
  const g = L.goal; if (s.x > g[0] && s.x < g[2] && s.y > g[1] && s.y <= g[3]) { s.won = 1; s.ev |= EV.won; }
  return s;
}
/* Where a thing goes when the cat knocks it: along whatever it stands on, over the edge and down to something lower.
   It goes the way it was pushed. If something solid is in the way on that side, it goes the other way. Each thing is about 28 wide.
   In the middle of a big surface with no edge within 90, it stays: fine for something that breaks, wrong for anything else. */
function tumble(L, t, push) {
  const half = 13, solid = (x, y) => L.walls.some(w => x >= w.x0 && x <= w.x1 && y > w.y0 && y < w.y1), below = x => Math.min(...L.plats.filter(p => !p.rope && x > p.x0 && x < p.x1 && p.y > t.y + 6).map(p => p.y));
  const on = t.hung ? null : L.plats.find(p => !p.rope && p.y === t.y && t.x > p.x0 && t.x < p.x1), side = d => {
    let edge = t.x, shut = false;
    if (on) for (let p = on, n = 0; p && n < 6; n++) { edge = d > 0 ? p.x1 : p.x0; p = L.plats.find(q => q !== p && !q.rope && Math.abs(q.y - t.y) <= 6 && (d > 0 ? q.x0 <= edge + 10 && q.x1 > edge : q.x1 >= edge - 10 && q.x0 < edge)); }
    for (let x = t.x; d * (edge + d * 5 - x) > 0; x += d * 2) shut = shut || solid(x, t.y - 5);
    if (L.plats.some(p => !p.rope && p.y < t.y - 6 && p.y > t.y - 60 && ['box', 'grill', 'counter', 'fridge'].includes(p.look) && edge + d * 5 > p.x0 && edge + d * 5 < p.x1)) shut = true;
    /* the nearest place past the edge where all of it fits */
    let to = 0, best = 1e9; for (let o = 3; o <= 48; o++) { const x = edge + d * o, y = below(x); if (!isFinite(y) || y !== below(x - half) || y !== below(x + half) || solid(x - half, y - 6) || solid(x + half, y - 6) || solid(x, y - 6)) continue; let clear = true; for (let v = t.y; v < y - 8; v += 4) clear = clear && !solid(x, v); if (!clear) continue; const k = Math.abs(o - half - 5) + (L.knocks.some(q => q !== t && q.y === y && Math.abs(q.x - x) < 26) ? 100 : 0);          // rather not on top of another thing
      if (k < best) { best = k; to = x; } }
    return { d, edge, to, floor: to ? below(to) : 0, ok: !shut && best < 1e9 && Math.abs(edge - t.x) <= 90 };
  };
  const a = side(push < 0 ? -1 : 1); if (a.ok) return a; const b = side(-a.d); return b.ok ? b : { ...a, edge: t.x, to: t.x + a.d * 8, floor: t.y, stays: true };
}
if (typeof module !== 'undefined') module.exports = { MOVE, EV, spawn, copy, step, topOf, inside, tumble, live, rope };
