"""Checks the art in a pull request against main. GitHub runs it (.github/workflows/art.yml). Commit first, then it also works here:

    python check/art.py --pr-text description.md

1. Scope: nothing changed outside what the description allows. Without an Art-scope line, only the object pictures that changed may look different.
2. Rebuild: the finished pictures are exactly what the drawing code makes, so nobody has to render twice and compare by hand.
3. Layout: level.js and the level's rules did not change along with the art, unless the description says where Matt approved that.
4. Description: the lines for this size of change are filled in. Anything missing counts as failed.

It can't tell whether the art looks right, or whether Matt approved it. The lines are explained in art/PAINTING-GUIDE.md."""
import argparse, io, json, os, re, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OBJECTS = ('level1', 'level2', 'level3', 'level4', 'level5')
REBUILD = {**{f: (['node', 'art/assemble.js', f], {}) for f in OBJECTS},
           'level7': ([sys.executable, 'art/house7.py'], dict(CANVAS='1860x1010', LEFT='60')), 'page': ([sys.executable, 'art/mood.py', 'page'], {})}
OWN = {'level7': 'art/house7.py', 'page': 'art/town.py'}          # the drawing code of one level, which a small fix may change
SMALL = .05          # a small fix changes at most this share of a picture
PARTS = 12          # a big change is shown whole, and then in at most this many parts
LOOKED = ['Looked at', 'Same fault elsewhere']
REVIEW = ['Approved reference', 'Style', 'Perspective', 'Lighting', 'Joins']
NOT_DONE = re.compile(r'(todo|tbd|blocked|fail|pending|unknown|not (yet|done|checked|inspected)|\?)', re.I)


def git(*a, cwd=ROOT): return subprocess.run(['git', *a], cwd=cwd, check=True, capture_output=True).stdout


def level_of(p):
    m = re.match(r'(?:art/objects/|check/light/)?(level\d+|page)(?:/|\.png$)', p); return m and m[1]


def to_rebuild(paths):
    """the levels whose finished pictures could come out differently, or were changed by hand"""
    out = set()
    for p in paths:
        L = level_of(p)
        if L in REBUILD and (p.startswith('art/objects/') or p.endswith('.png') or p in ('level2/game.js', 'level2/sprites.js', 'level7/level.js', 'page/level.js')) and not (p.endswith('/sheet.png') and L != 'level2' and L != 'page'): out.add(L)
        if p == 'art/assemble.js': out |= set(OBJECTS)
        if p in ('check/art.py', '.github/workflows/art.yml'): out |= set(REBUILD)          # a change to this check tries it on every level
        if re.fullmatch(r'art/[^/]+\.(py|npz)', p) and not re.match(r'art/(sheet\d*|cats?|catsheet|box)\.py', p): out |= {'level7', 'page'}
    return sorted(out)


def shipped(p): return p.endswith('.png') and (re.match(r'(level\d+|page|check/light|play)/', p) is not None)
def is_art(p): return shipped(p) or p.startswith('art/objects/')


def lines(text):
    """the "Name: value" lines of the description, without the template's hidden notes"""
    out = {}
    for s in re.sub(r'<!--.*?-->', '', text or '', flags=re.S).splitlines():
        m = re.match(r'\s*(?:[-*] )?([A-Z][A-Za-z -]{2,30}):\s*(.*?)\s*$', s)
        if m: out.setdefault(m[1].lower(), []).append(m[2].strip('` '))
    return out


def scopes(said):
    """{target: 'whole' or a list of rectangles}. The target is a level or a file"""
    out = {}
    for v in said.get('art-scope', []):
        if not v: continue
        m = re.fullmatch(r'(\S+)\s+(whole|(\d+)[ ,]+(\d+)[ ,]+(\d+)[ ,]+(\d+))', v.strip())
        if not m: raise ValueError(f'can\'t read "Art-scope: {v}". Write a level or file, then "whole" or x0 y0 x1 y1')
        if m[2] == 'whole': out[m[1]] = 'whole'
        elif out.get(m[1]) != 'whole': out.setdefault(m[1], []).append(tuple(int(m[i]) for i in range(3, 7)))
    return out


def differ(a, b):
    """a mask that is white where any channel differs, see-through parts included"""
    from PIL import ImageChops
    c = ImageChops.difference(a, b).split(); m = c[0]
    for x in c[1:]: m = ImageChops.lighter(m, x)
    return m.point(lambda v: 255 if v else 0)


def count(m): return m.histogram()[255]


class Check:
    def __init__(s, base, head, text, root=ROOT):
        s.root, s.base, s.head, s.rows, s.pics = root, git('merge-base', base, head, cwd=root).decode().strip(), head, [], []
        s.said = lines(text); s.paths = git('diff', '--no-renames', '--name-only', '-z', s.base, head, cwd=root).decode().split('\0')[:-1]

    def row(s, kind, what, note=''): s.rows.append((kind, what, note))

    def raw(s, ref, p):
        q = subprocess.run(['git', 'show', f'{ref}:{p}'], cwd=s.root, capture_output=True); return q.stdout if q.returncode == 0 else None

    def image(s, ref, p):
        from PIL import Image
        b = s.raw(ref, p); return Image.open(io.BytesIO(b)).convert('RGBA') if b is not None else None

    def objects(s, L):
        """names of the changed objects, and the part of the picture they cover, before and after"""
        from PIL import Image, ImageChops
        d = f'art/objects/{L}/'; names = {p[len(d):-4] for p in s.paths if p.startswith(d) and p.endswith('.png')} - {'room'}; room = s.image(s.base, d + 'room.png')
        if room is None: return names, None
        mask = Image.new('L', room.size); places = []
        for ref in (s.base, s.head): places.append({o['name']: (o['x'], o['y']) for o in json.loads(s.raw(ref, d + 'layout.json') or '[]')})
        names |= {n for n in {*places[0], *places[1]} if places[0].get(n) != places[1].get(n)}
        for ref, at in zip((s.base, s.head), places):
            for n in names & set(at):
                im = s.image(ref, f'{d}{n}.png')
                if im is None: continue
                one = Image.new('L', room.size); one.paste(im.getchannel('A').point(lambda v: 255 if v else 0), at[n]); mask = ImageChops.lighter(mask, one)
        return names, mask

    def scope(s, allow):
        if not any(is_art(p) for p in s.paths): return 0, set()          # Pillow is only installed when art changed
        from PIL import Image, ImageChops, ImageDraw
        share, names = 0, set()
        def rects(size, r):
            m = Image.new('L', size); d = ImageDraw.Draw(m)
            for x0, y0, x1, y1 in r:
                if not (0 <= x0 < x1 <= size[0] and 0 <= y0 < y1 <= size[1]): raise ValueError(f'the Art-scope rectangle {x0} {y0} {x1} {y1} is empty or reaches outside the picture')
                d.rectangle((x0, y0, x1 - 1, y1 - 1), fill=255)
            return m
        drawn = {}
        for p in s.paths:
            L = level_of(p)
            if L and p.startswith('art/objects/') and L not in drawn: drawn[L] = s.objects(L); names |= {f'{L}/{n}' for n in drawn[L][0]}
        for p in s.paths:
            room = p.startswith('art/objects/') and p.endswith('/room.png')
            if not (shipped(p) or room): continue
            L, sheet = level_of(p), p.endswith('/sheet.png'); a, b = s.image(s.base, p), s.image(s.head, p); mine = allow.get(p)
            for k in allow:
                if mine is None and allow[k] == 'whole' and (p.startswith(k.rstrip('/') + '/') or k == L): mine = 'whole'
            if mine is None and not sheet: mine = allow.get(L)
            if a is None or b is None or a.size != b.size:
                how = 'is new' if a is None else 'was deleted' if b is None else 'has another size'; s.row('ok' if mine == 'whole' else 'FAIL', f'{p} {how}', '' if mine == 'whole' else f'needs "Art-scope: {L or p} whole"'); share = 1; continue
            m = differ(a, b); n = count(m)
            if not n: continue
            if not sheet: share = max(share, n / (a.size[0] * a.size[1]))
            s.pics.append((p, a, b, m.getbbox()))
            if mine == 'whole': s.row('ok', f'{p}: the whole picture may change', f'{n} pixels did'); continue
            if mine: ok, by = rects(a.size, mine), 'the Art-scope rectangle'
            elif L in drawn and not room and not sheet and drawn[L][1] and drawn[L][1].size == a.size and drawn[L][0]: ok, by = drawn[L][1], 'the changed objects: ' + ', '.join(sorted(drawn[L][0]))
            elif p == 'level2/sheet.png': ok, by = s.posts(a.size), 'the window posts, which are cut out of the picture'
            else: s.row('FAIL', f'{p} changed, but nothing says what may change', f'{n} pixels did, in {m.getbbox()}. Compare that with the area you chose before painting. If it was all meant, add an Art-scope line for {p if sheet or not L else L}; otherwise fix it'); continue
            out = ImageChops.multiply(m, ImageChops.invert(ok)); k = count(out)
            s.row('FAIL' if k else 'ok', f'{p}: changes stay inside {by}', f'{k} of {n} changed pixels are outside, in {out.getbbox()}' if k else f'{n} pixels changed, in {m.getbbox()}')
        return share, names

    def posts(s, size):
        from PIL import Image, ImageDraw
        m = Image.new('L', size); d = ImageDraw.Draw(m); spr = json.loads(re.search(r'const SPR = (.*);', s.raw(s.head, 'level2/sprites.js').decode())[1])
        for n in re.findall(r"\['(\w+)'", re.search(r'const POSTS = (.*);', s.raw(s.head, 'level2/game.js').decode())[1]): x, y, w, h = spr[n]; d.rectangle((x, y, x + w - 1, y + h - 1), fill=255)
        return m

    def built(s, ref, L):
        """runs the drawing code on a clean copy of ref. {path: picture} for what came out different from the committed one"""
        from PIL import Image
        with tempfile.TemporaryDirectory() as t:
            git('worktree', 'add', '-q', '--detach', t + '/w', ref, cwd=s.root)
            try:
                cmd, env = REBUILD[L]; q = subprocess.run(cmd, cwd=t + '/w', env={**os.environ, **env}, capture_output=True, text=True, timeout=900)
                if q.returncode: raise RuntimeError((q.stderr or q.stdout).strip()[-400:])
                out = {}
                for p in git('diff', '--name-only', '-z', cwd=t + '/w').decode().split('\0')[:-1]:
                    if p.endswith('.png') and os.path.exists(f'{t}/w/{p}'): out[p] = Image.open(f'{t}/w/{p}').convert('RGBA'); out[p].load()
                return out
            finally: git('worktree', 'remove', '--force', t + '/w', cwd=s.root)

    def rebuild(s, L):
        from PIL import ImageChops
        cmd = ' '.join(f'{k}={v}' for k, v in REBUILD[L][1].items()) + ' ' + ' '.join(['python' if c == sys.executable else c for c in REBUILD[L][0]])
        try: got = s.built(s.head, L)
        except (RuntimeError, subprocess.SubprocessError, OSError) as e: return s.row('FAIL', f'{L}: the drawing code runs', str(e))
        wrong = {}
        for p, im in got.items():
            kept = s.image(s.head, p); m = differ(kept, im) if kept.size == im.size else None
            if m is None or count(m): wrong[p] = m
        if not wrong: return s.row('ok', f'{L}: the pictures are exactly what the drawing code makes', cmd.strip())
        # was it like that on main already? Only the same pixels, wrong in the same way, are excused
        try: old = s.built(s.base, L)
        except (RuntimeError, subprocess.SubprocessError, OSError): old = {}
        for p, m in wrong.items():
            a, b = s.image(s.base, p), s.image(s.head, p); fresh = m
            if m is not None and a and p in old and a.size == b.size == old[p].size == got[p].size:
                same = ImageChops.invert(ImageChops.lighter(differ(a, b), differ(old[p], got[p]))); fresh = ImageChops.multiply(m, same.point(lambda v: 255 - v))
            n = count(fresh) if fresh is not None else -1
            if n: s.row('FAIL', f'{p} is not what the drawing code makes', (f'{n} pixels, in {fresh.getbbox()}. ' if n > 0 else 'another size. ') + f'Run {cmd.strip()} and commit what it writes')
            else: s.row('LOOK', f'{p} was already different from what the drawing code makes, before this change', f'{count(m)} pixels, in {m.getbbox()}')

    def words(s, allow, share, names):
        kind = (s.said.get('art-change') or [''])[0].lower(); art = [p for p in s.paths if is_art(p)]; levels = {level_of(p) for p in art} - {None}
        if kind not in ('small', 'redesign', 'repaint'): s.row('FAIL', 'the description says how big the change is', 'add "Art-change: small", "redesign" or "repaint"'); kind = 'redesign'
        need = list(LOOKED)
        if kind == 'small':
            why = []
            if len(levels) > 1: why.append('it touches ' + ', '.join(sorted(levels)))
            if len(names) > 1: why.append(f'it changes {len(names)} objects')
            if 'whole' in allow.values(): why.append('its scope is a whole picture')
            if share > SMALL: why.append(f'it changes {share:.0%} of a picture')
            if any(p.endswith('/sheet.png') and p != 'level2/sheet.png' or p.startswith('play/') for p in art): why.append('it changes sprites or cats')
            if any(p.startswith('check/light/') and level_of(p) not in ('level1', 'level2') for p in art): why.append("it changes a level's light")
            code = [p for p in s.paths if re.fullmatch(r'art/[^/]+\.(py|js)', p) and p not in [OWN.get(L) for L in levels]]
            if code: why.append('it changes shared drawing code: ' + ', '.join(code))
            s.row('FAIL' if why else 'ok', 'this is a small fix', '; '.join(why) + '. Use "Art-change: redesign" and tell Matt it grew' if why else '')
        else: need += REVIEW
        if any(p.endswith('/sheet.png') and p != 'level2/sheet.png' or re.match(r'play/.*\.png', p) for p in art): need.append('Sprites made with'); s.row('LOOK', 'sprites are not rebuilt by this check', 'their scripts need steps by hand, so the command is asked for instead')
        moved = [p for p in s.paths if level_of(p) in levels and re.search(r'/(level|engine)\.js$', p)] + [p for p in s.paths if p.startswith('check/rules/')]
        if moved: need.append('Layout-approved'); s.row('LOOK', 'the layout changed along with the art', ', '.join(moved))
        else: s.row('ok', 'the layout did not change')
        bad = [n for n in need if not any(v and not NOT_DONE.match(v) for v in s.said.get(n.lower(), []))]
        s.row('FAIL' if bad else 'ok', 'the description says what was looked at', 'missing or not finished: ' + ', '.join(bad) if bad else '')

    def run(s):
        try: allow = scopes(s.said); share, names = s.scope(allow)
        except ValueError as e: s.row('FAIL', 'the Art-scope lines make sense', str(e)); allow, share, names = {}, 0, set()
        for L in to_rebuild(s.paths): s.rebuild(L)
        if any(is_art(p) for p in s.paths): s.words(allow, share, names)
        return not any(k == 'FAIL' for k, *_ in s.rows)

    def pictures(s, d):
        """before above after, labeled and sized for a phone. Only the game's own art. A big change is shown whole first, then in parts"""
        from PIL import Image, ImageDraw, ImageFont
        d.mkdir(parents=True, exist_ok=True); font = ImageFont.load_default(34); made = []
        mains = {level_of(p) for p, *_ in s.pics if re.search(r'/(home|yard|house|town)\.png$', p)}
        for p, a, b, (x0, y0, x1, y1) in s.pics:
            if p.startswith(('check/light/', 'art/objects/')) or (level_of(p) in mains and re.search(r'/(front|near)\.png$', p)): continue          # the same change, seen again
            x0, x1 = sorted((max(0, min(x0 - 40, (x0 + x1) // 2 - 150)), min(a.size[0], max(x1 + 40, (x0 + x1) // 2 + 150)))); y0, y1 = max(0, min(y0 - 40, (y0 + y1) // 2 - 100)), min(a.size[1], max(y1 + 40, (y0 + y1) // 2 + 100))
            w, h = x1 - x0, y1 - y0; side = 540          # a piece is at most this wide and high, so before and after fit on one screen
            while -(-w // side) * -(-h // side) > PARTS: side += 60
            nx, ny = -(-w // side), -(-h // side); boxes = [(x0, y0, x1, y1)] + [(x0 + w * i // nx, y0 + h * k // ny, x0 + w * (i + 1) // nx, y0 + h * (k + 1) // ny) for k in range(ny) for i in range(nx) if nx * ny > 1]
            for i, box in enumerate(boxes):
                part = [q.crop(box) for q in (a, b)]
                if not count(differ(*part)): continue
                W, H = part[0].size; k = 1080 / W; size = (1080, max(1, round(H * k))); im = Image.new('RGB', (1080, 2 * (size[1] + 56)), '#222'); pen = ImageDraw.Draw(im)
                for y, name, q in ((0, 'BEFORE', part[0]), (size[1] + 56, 'AFTER', part[1])):
                    pen.text((16, y + 8), name, font=font, fill='white'); q = q.resize(size, Image.NEAREST if k >= 2 else Image.LANCZOS); im.paste(q, (0, y + 56), q)
                made.append(d / (p.replace('/', '-')[:-4] + (f'-part-{i:02}' if i else '') + '.jpg')); im.save(made[-1], quality=88)
        return made


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('--base', default='origin/main'); a.add_argument('--pr-text', type=Path, help='the description of the pull request. On GitHub it is read from the event'); a.add_argument('--needs', action='store_true', help='only say which tools the check needs'); o = a.parse_args(); os.chdir(ROOT)
    event = os.environ.get('GITHUB_EVENT_PATH'); text = o.pr_text.read_text() if o.pr_text else ((json.loads(Path(event).read_text()).get('pull_request') or {}).get('body') or '') if event else ''
    c = Check(o.base, 'HEAD', text); todo = to_rebuild(c.paths)
    if o.needs:
        out = f"art={json.dumps(bool(todo or any(is_art(p) for p in c.paths)))}\npaint={json.dumps(bool({'level7', 'page'} & set(todo)))}\nshow={json.dumps(any(shipped(p) and not p.startswith('check/light/') for p in c.paths))}\n"; print(out)
        if os.environ.get('GITHUB_OUTPUT'): open(os.environ['GITHUB_OUTPUT'], 'a').write(out)
        return 0
    good = c.run(); cell = lambda t: str(t).replace('|', '/').replace('\n', ' ').replace('<', '&lt;')
    if c.rows: c.pictures(Path('out/art'))
    md = '\n'.join(['## Art check ' + ('passed' if good else 'FAILED') if c.rows else '## Art check: nothing to check, no finished art changed', '', *(['| | Check | Note |', '|---|---|---|', *(f'| {k} | {cell(w)} | {cell(n)} |' for k, w, n in c.rows), '', 'This does not judge how the art looks. That, and whether Matt approved it, still needs a person.'] if c.rows else []), ''])
    print(md)
    if os.environ.get('GITHUB_STEP_SUMMARY'): open(os.environ['GITHUB_STEP_SUMMARY'], 'a').write(md)
    return 0 if good else 1


if __name__ == '__main__': sys.exit(main())
