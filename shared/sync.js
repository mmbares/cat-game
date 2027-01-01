/* Keeps every level's copy of the shared code the same as the one in this folder. Needs only Node:
     node shared/sync.js            looks for copies that differ, and changes nothing. GitHub does this on every pull request (check/shared.js)
     node shared/sync.js --write    copies the files here into every level. It stops if somebody changed a level's own copy, so that no work is lost
     node shared/sync.js --write --force    overwrites those too
   The levels keep their own copies so that each page opens with a double-click. Change the code here, never in a level. */
const fs = require('fs'), path = require('path');
/* Which levels have which engine. A new level needs a line here. A level in the list that isn't built yet does no harm. */
const FIRST = ['level1', 'level2', 'level3', 'page', 'blockout', 'blockout2', 'blockout3'];
const NEW_MOVES = ['level4', 'level5', 'level6', 'level7', 'blockout4', 'blockout5', 'blockout6', 'blockout7', 'testroom'];
const ALL = [...FIRST, ...NEW_MOVES];
/* from: the file here. to: what it is called in a level. part: only the part of that file between these two comments. */
const SHARED = [
  { from: 'engine-first.js', to: 'engine.js', levels: FIRST },
  { from: 'engine-new-moves.js', to: 'engine.js', levels: NEW_MOVES },
  { from: 'near.js', to: 'near.js', levels: ALL },
  { from: 'controls.js', to: 'game.js', part: ['/* ---------- controls', '/* ---------- sound'], levels: ALL },
  { from: 'weather.js', to: 'weather.js', levels: ['level3', 'level4', 'level7', 'blockout7'] },
];
const read = f => fs.existsSync(f) ? fs.readFileSync(f, 'utf8') : null;
/* where the shared code is in a level's file: [start, end], or null */
function find(text, part) {
  if (!part) return [0, text.length];
  const a = text.indexOf(part[0]), b = text.indexOf(part[1]); return a < 0 || b < a || text.indexOf(part[0], a + 1) > 0 || text.indexOf(part[1], b + 1) > 0 ? null : [a, b];
}
/* looks at every copy. Returns what is wrong in words, and for each shared file the copies that differ */
function look(root) {
  const wrong = [], stale = [];
  const built = fs.readdirSync(root).filter(d => fs.existsSync(path.join(root, d, 'level.js')));
  for (const d of built) if (!ALL.includes(d)) wrong.push(`${d} is not in the lists in shared/sync.js. Add it to the list of the engine it uses`);
  for (const q of SHARED) {
    const right = read(path.join(root, 'shared', q.from)); if (right === null) { wrong.push(`shared/${q.from} is missing`); continue; }
    if (q.part && !(right.startsWith(q.part[0]) && !right.includes(q.part[1]))) { wrong.push(`shared/${q.from} has to start with "${q.part[0]}" and must not contain "${q.part[1]}"`); continue; }
    const copies = [];
    for (const d of q.levels.filter(d => built.includes(d))) {
      const name = `${d}/${q.to}`, file = path.join(root, name), text = read(file), at = text === null ? null : find(text, q.part);
      if (!at) { wrong.push(text === null ? `${name} is missing. Copy shared/${q.from} there` : `${name} has lost one of the comments around its shared part: "${q.part[0]}" and "${q.part[1]}"`); continue; }
      copies.push({ name, file, text, at, now: text.slice(...at) });
    }
    /* A level with a file of this name that the list leaves out would never get a fix */
    for (const d of built) if (!q.part && !SHARED.some(o => o.to === q.to && o.levels.includes(d)) && ALL.includes(d) && fs.existsSync(path.join(root, d, q.to))) wrong.push(`${d}/${q.to} is not in the list for shared/${q.from}`);
    const old = copies.filter(c => c.now !== right);
    /* After a change here all copies are out of date in the same way. If they also differ from each other, somebody changed one of them */
    if (old.length) stale.push({ from: q.from, right, old, edited: new Set(copies.map(c => c.now)).size > 1 });
  }
  return { wrong, stale };
}
function write(root, force = false) {
  const { wrong, stale } = look(root), changed = [], kept = stale.filter(q => q.edited && !force);
  if (wrong.length || kept.length) return { wrong, kept, changed };
  for (const q of stale) for (const c of q.old) { fs.writeFileSync(c.file, c.text.slice(0, c.at[0]) + q.right + c.text.slice(c.at[1])); changed.push(c.name); }
  return { wrong, kept, changed };
}
if (require.main === module) {
  const root = path.join(__dirname, '..'), args = process.argv.slice(2), odd = args.filter(a => !['--write', '--force'].includes(a)); let bad = 0;
  const say = t => { bad = 1; console.log('FAIL  ' + t); };
  if (odd.length || args.includes('--force') && !args.includes('--write')) say('use: node shared/sync.js [--write [--force]]');
  else if (args.includes('--write')) {
    const r = write(root, args.includes('--force')); r.wrong.forEach(say);
    for (const q of r.kept) say(`the copies of shared/${q.from} differ from each other, so one was changed by hand: ${q.old.map(c => c.name).join(', ')}. Move any change worth keeping into shared/${q.from}, then run this again with --force`);
    if (!bad) console.log(r.changed.length ? 'Updated ' + r.changed.join(', ') : 'Every copy was already up to date'); else console.log('Nothing was changed');
  } else {
    const r = look(root); r.wrong.forEach(say);
    for (const q of r.stale) say(`different from shared/${q.from}: ${q.old.map(c => c.name).join(', ')}. Change the code in shared, then run: node shared/sync.js --write`);
    if (!bad) console.log('ok    every copy of the shared code is the same as the one in shared/');
  }
  process.exitCode = bad;
}
module.exports = { SHARED, FIRST, NEW_MOVES, look, write };
