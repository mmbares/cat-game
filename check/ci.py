"""What GitHub runs for a pull request, and the short report at the end. The workflow is .github/workflows/play.yml.

    python check/ci.py plan --base origin/main      what would run for the changes since main, and why
    python check/ci.py run NAME -- command ...      runs a check and keeps its result for the report
    python check/ci.py report --plan plan.json      one table. A planned check without a result counts as failed

Without --base everything runs, as it does on main before the game is published. A file the plan does not know runs everything too."""
import argparse, ast, json, os, re, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS = Path('out/results')
SHARED = ['check/check.js', 'check/guide.js', 'check/browser.py', 'check/ci.py', 'requirements.txt', 'play/build.py', '.github/workflows/play.yml']
NO_GAME = ('docs/', 'art/', '.github/ISSUE_TEMPLATE/', '.github/workflows/art.yml', 'check/art.py', 'check/look.py', 'check/solve.js')          # never packed into the game. check/art.py follows art/ with its own rules


def packed(root=ROOT):
    """the folders in the finished game, read from play/build.py, so a new level can't be forgotten here"""
    for n in ast.parse((root / 'play/build.py').read_text()).body:
        if isinstance(n, ast.Assign) and any(getattr(t, 'id', '') == 'LEVELS' for t in n.targets):
            return [row[0] for row in ast.literal_eval(n.value)]
    raise SystemExit('play/build.py has no LEVELS')


def rules(root=ROOT):
    """which folder each file in check/rules belongs to. Plain shapes and finished levels share one"""
    out = {}
    for f in sorted(root.glob('*/level.js')):
        m = re.search(r"^  name: (['\"])(.*?)\1", f.read_text(), re.M)
        if m: out.setdefault(re.sub('[^a-z0-9]+', '-', m[2].lower()), []).append(f.parent.name)
    return out


def plan(paths, levels, named, folders):
    """paths: changed files, or None for everything. Returns the folders to check, whether to test the packed game, and why"""
    unfinished = [f for f in folders if re.fullmatch(r'blockout\d*', f) and 'level' + (f[8:] or '1') not in levels]
    if paths is None: return dict(levels=levels, game=True, why=['everything, because this is not a pull request'], skipped=[])
    todo, why, skipped, game = set(), [], [], False
    for p in paths:
        top = p.split('/')[0]; name = p.split('/')[-1]; was = set(todo); light = re.fullmatch(r'check/light/(\w+)\.png', p); rule = re.fullmatch(r'check/rules/(.+)\.js', p)
        if p in SHARED or name in ('engine.js', 'near.js'): todo |= set(levels) | set(unfinished if name not in ('engine.js', 'near.js') else []) | ({top} & set(unfinished)); game = True; what = 'all levels: shared'
        elif p.endswith('.md') or p.startswith(NO_GAME) or p == '.gitignore' or re.fullmatch(r'check/test_\w+\.py', p): what = 'no level'
        elif light and light[1] in levels: todo.add(light[1]); what = light[1]
        elif rule and named.get(rule[1]): todo |= {f for f in named[rule[1]] if f in levels or f in unfinished}; what = 'the level it is for'
        elif top in levels: todo.add(top); game = True; what = top
        elif top in unfinished: todo.add(top); what = top
        elif re.fullmatch(r'blockout\d*', top): skipped.append(p); what = 'nothing: old plain shapes of a finished level'
        elif p.startswith('play/') or p in ('check/menu.py', 'check/mobile.py'): game = True; what = 'the packed game'
        elif p in ('check/touch.js', 'check/paws.js'): what = 'the quick checks, which always run'
        elif p == 'check/test-room.js': todo.add('testroom'); what = 'testroom'
        else: todo |= set(levels) | set(unfinished); game = True; what = 'all levels: unknown file'
        why.append(f'{p}: {what}')
    return dict(levels=[f for f in levels + unfinished if f in todo], game=game, why=why, skipped=skipped)


def planned(p):
    """the name of every result the report needs"""
    return ['quick'] + [f'{k} {f}' for f in p['levels'] for k in (['level'] if f == 'testroom' else ['level', 'browser'])] + (['menu', 'phones chromium', 'phones webkit'] if p['game'] else [])


def run(name, command):
    RESULTS.mkdir(parents=True, exist_ok=True); t = time.time()
    q = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors='replace'); lines = []
    for line in q.stdout: lines.append(line.rstrip()); print(line, end='', flush=True)
    code = q.wait(); notes = [s.strip() for s in lines if re.match(r'\s*(FAIL|LOOK)\s', s)]
    if code and not any(n.startswith('FAIL') for n in notes): notes += lines[-12:]          # it crashed, so the end of its output says why
    (RESULTS / (name.replace(' ', '-') + '.json')).write_text(json.dumps(dict(name=name, command=' '.join(command), code=code, seconds=round(time.time() - t), notes=notes)))
    return code if code >= 0 else 1


def report(p, results):
    """Markdown, and whether everything passed"""
    got = {r['name']: r for r in results}; rows, more, good = [], [], True
    for name in planned(p):
        r = got.get(name); ok = bool(r) and r['code'] == 0; good &= ok
        look = [n for n in (r or {}).get('notes', []) if n.startswith('LOOK')]
        rows.append(f"| {name} | {'passed' if ok else 'FAILED' if r else 'NO RESULT, counts as failed'} | {len(look) or ''} | {r['seconds'] if r else ''} |")
        if r and r['notes']: more += [f"**{name}** (`{r['command']}`)", '```', *(n[:400] for n in r['notes'][:20]), '```']
    head = ['## ' + ('Checks passed' if good else 'Checks FAILED'), '', '| Check | Result | To look at | Seconds |', '|---|---|---|---|', *rows, '']
    if more: head += ['### What failed or needs a look', *more, '']
    if p['skipped']: head += ['Not checked, because a finished level has replaced these plain shapes: ' + ', '.join(p['skipped']), '']
    return '\n'.join(head + ['<details><summary>Why these checks</summary>', '', *(f'- {w}' for w in p['why']), '', '</details>', '', 'This does not judge how the art looks.', '']), good


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); s = a.add_subparsers(dest='mode', required=True)
    q = s.add_parser('plan'); q.add_argument('--base'); q.add_argument('--out', type=Path)
    q = s.add_parser('run'); q.add_argument('name'); q.add_argument('command', nargs=argparse.REMAINDER)
    q = s.add_parser('report'); q.add_argument('--plan', type=Path, required=True)
    o = a.parse_args(); os.chdir(ROOT)
    if o.mode == 'plan':
        # both sides of a rename and deleted files count too
        paths = subprocess.check_output(['git', 'diff', '--no-renames', '--name-only', '-z', f'{o.base}...HEAD'], text=True).split('\0')[:-1] if o.base else None
        p = plan(paths, packed(), rules(), sorted(f.parent.name for f in ROOT.glob('*/level.js'))); text = json.dumps(p); print(json.dumps(p, indent=1))
        if o.out: o.out.parent.mkdir(parents=True, exist_ok=True); o.out.write_text(text)
        if os.environ.get('GITHUB_OUTPUT'):
            with open(os.environ['GITHUB_OUTPUT'], 'a') as f: f.write(f"levels={json.dumps(p['levels'])}\ngame={json.dumps(p['game'])}\n")
        return 0
    if o.mode == 'run': return run(o.name, o.command[1:] if o.command[:1] == ['--'] else o.command)
    text, good = report(json.loads(o.plan.read_text()), [json.loads(f.read_text()) for f in sorted(RESULTS.glob('*.json'))]); print(text)
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'], 'a') as f: f.write(text)
    return 0 if good else 1


if __name__ == '__main__': sys.exit(main())
