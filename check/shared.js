// Is every level's copy of the shared code the same as the one in shared/? Then tries a small shared fix on a throwaway copy of the code:
// it has to reach every level that should get it, and nothing else may change. Runs with the touch check: node check/touch.js
const assert = require('node:assert/strict'), fs = require('node:fs'), os = require('node:os'), path = require('node:path');
const { SHARED, FIRST, NEW_MOVES, look, write } = require('../shared/sync.js'), root = path.join(__dirname, '..');
const found = look(root), said = [...found.wrong, ...found.stale.map(q => `different from shared/${q.from}: ${q.old.map(c => c.name).join(', ')}. Change the code in shared, then run: node shared/sync.js --write`)];
assert(!said.length, '\n' + said.join('\n'));

const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'shared-'));
try {
  const levels = fs.readdirSync(root).filter(d => fs.existsSync(path.join(root, d, 'level.js')));
  for (const d of ['shared', ...levels]) { fs.mkdirSync(path.join(tmp, d)); for (const f of fs.readdirSync(path.join(root, d))) if (f.endsWith('.js')) fs.copyFileSync(path.join(root, d, f), path.join(tmp, d, f)); }
  const all = () => Object.fromEntries(['shared', ...levels].flatMap(d => fs.readdirSync(path.join(tmp, d)).map(f => [`${d}/${f}`, fs.readFileSync(path.join(tmp, d, f), 'utf8')])));
  const edit = (f, a, b) => { const p = path.join(tmp, f), t = fs.readFileSync(p, 'utf8'); assert(t.includes(a), `${f}: ${a}`); fs.writeFileSync(p, t.replace(a, () => b)); };
  const fix = '/* a small fix */ ';
  for (const [from, at] of [['engine-first.js', 'const MOVE ='], ['engine-new-moves.js', 'const MOVE ='], ['near.js', 'const NEAR ='], ['controls.js', 'const touch ='], ['weather.js', 'const ']]) {
    const q = SHARED.find(q => q.from === from), to = q.levels.filter(d => levels.includes(d)).map(d => `${d}/${q.to}`).sort(), before = all(); assert(to.length, from);
    edit(`shared/${from}`, at, fix + at);
    assert.deepEqual(look(tmp).stale.flatMap(q => q.old.map(c => c.name)).sort(), to, `${from}: an old copy goes unnoticed`);
    assert.deepEqual(write(tmp).changed.sort(), to, from);
    const after = all();
    for (const f in before) assert.equal(after[f], to.includes(f) || f === `shared/${from}` ? before[f].replace(at, () => fix + at) : before[f], `${from}: ${f} is not what it should be`);
    assert.deepEqual(look(tmp), { wrong: [], stale: [] });
  }
  // a change made in only one level is found, and not overwritten by accident
  edit('level1/engine.js', 'run: 180', 'run: 181');
  assert.deepEqual(look(tmp).stale.map(q => q.old.map(c => c.name)), [['level1/engine.js']]);
  assert.equal(write(tmp).kept.length, 1); assert(all()['level1/engine.js'].includes('run: 181'));
  assert.deepEqual(write(tmp, true).changed, ['level1/engine.js']); assert(all()['level1/engine.js'].includes('run: 180'));
  // a level nobody listed, and a game.js without the comments around its shared part
  fs.mkdirSync(path.join(tmp, 'level99')); fs.writeFileSync(path.join(tmp, 'level99/level.js'), ''); assert.match(look(tmp).wrong.join(), /level99 is not in the lists/); fs.rmSync(path.join(tmp, 'level99'), { recursive: true });
  edit('page/game.js', '/* ---------- sound', '/* sound'); assert.match(look(tmp).wrong.join(), /page\/game\.js has lost/); assert.equal(write(tmp, true).changed.length, 0);
} finally { fs.rmSync(tmp, { recursive: true, force: true }); }
// the new moves stay out of the levels that don't teach them
for (const [list, has] of [[FIRST, false], [NEW_MOVES, true]]) for (const d of list) if (fs.existsSync(path.join(root, d, 'engine.js'))) assert.equal('kickOut' in require(path.join(root, d, 'engine.js')).MOVE, has, `${d} has the wrong engine`);
console.log('PASS every copy of the shared code is the same, and a fix in shared/ reaches every copy');
