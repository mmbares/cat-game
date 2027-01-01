"""Tries check/ci.py and check/art.py on made-up changes: python check/test_tools.py. Needs Git, Node and Pillow. No game art is used."""
import shutil, subprocess, sys, tempfile, unittest, unittest.mock
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import art, ci

LEVELS = ['level1', 'level3', 'page', 'testroom']
FOLDERS = ['blockout', 'blockout3', 'blockout6', *LEVELS]
NAMED = {'curtain-call': ['blockout3', 'level3'], 'the-box-in-the-window': ['blockout6']}
DONE = 'Art-change: small\nLooked at: kitchen, cat on top\nSame fault elsewhere: none found'
REVIEWED = 'Art-change: redesign\nLooked at: kitchen\nSame fault elsewhere: none\nApproved reference: main, Matt in the thread\nStyle: same grain\nPerspective: 3:1\nLighting: same sun\nJoins: whole'


class Plan(unittest.TestCase):
    def plan(self, *paths): return ci.plan(list(paths), LEVELS, NAMED, FOLDERS)

    def test_one_level(self):
        for p in ('level3/house.png', 'level3/level.js', 'check/light/level3.png', 'check/rules/curtain-call.js'): self.assertEqual(self.plan(p)['levels'], ['level3'], p)
        self.assertTrue(self.plan('level3/house.png')['game']); self.assertEqual(self.plan('blockout6/level.js')['levels'], ['blockout6'])

    def test_everything(self):
        for p in ('check/check.js', 'play/build.py', 'requirements.txt', 'something/new.js', '.github/workflows/play.yml', 'check/ci.py'): q = self.plan(p); self.assertEqual(q['levels'], LEVELS + ['blockout6'], p); self.assertTrue(q['game'], p)
        self.assertEqual(self.plan('level1/engine.js')['levels'], LEVELS); self.assertEqual(ci.plan(None, LEVELS, NAMED, FOLDERS)['levels'], LEVELS)

    def test_nothing(self):
        for p in ('README.md', 'docs/level-design.md', 'art/README.md', 'art/objects/level3/fridge.png'): q = self.plan(p); self.assertEqual((q['levels'], q['game']), ([], False), p)
        self.assertEqual(self.plan('blockout3/level.js')['skipped'], ['blockout3/level.js']); self.assertTrue(self.plan('play/cats/wonton.png')['game'])

    def test_real_levels(self):
        for f in ci.packed(): self.assertTrue((ci.ROOT / f / 'level.js').exists(), f)
        self.assertLessEqual(set(ci.packed()), {f for v in ci.rules().values() for f in v})

    def test_report(self):
        p = self.plan('level3/house.png'); good = [dict(name=n, command='x', code=0, seconds=1, notes=[]) for n in ci.planned(p)]
        self.assertEqual(ci.planned(p), ['quick', 'level level3', 'browser level3', 'menu', 'phones chromium', 'phones webkit']); self.assertTrue(ci.report(p, good)[1])
        text, ok = ci.report(p, good[:-1]); self.assertFalse(ok); self.assertIn('NO RESULT', text)
        text, ok = ci.report(p, [{**good[0], 'code': 1, 'notes': ['FAIL paws']}, *good[1:]]); self.assertFalse(ok); self.assertIn('FAIL paws', text)


class Art(unittest.TestCase):
    """a level with one object, and drawing code that only copies it"""
    def setUp(s):
        s.dir = Path(tempfile.mkdtemp()); s.addCleanup(shutil.rmtree, s.dir, True); s.git('init', '-q'); s.git('config', 'user.email', 'test@example.invalid'); s.git('config', 'user.name', 'Test')
        s.put('level3/level.js', "  name: 'Curtain call'"); s.put('art/objects/level3/layout.json', '[{"name": "fridge", "x": 0, "y": 0}]'); s.put('art/assemble.js', "require('fs').copyFileSync('art/objects/level3/fridge.png', 'level3/house.png')")
        im = Image.new('RGBA', (20, 20)); im.paste((9, 9, 9, 255), (5, 5, 15, 15)); s.pic('art/objects/level3/fridge.png', im); s.pic('level3/house.png', im); s.pic('art/objects/level3/room.png', Image.new('RGBA', (20, 20), 'white')); s.pic('level3/sheet.png', im); s.commit(); s.base = s.git('rev-parse', 'HEAD')

    def git(s, *a): return subprocess.run(['git', *a], cwd=s.dir, check=True, capture_output=True, text=True).stdout.strip()
    def put(s, p, text): f = s.dir / p; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(text)
    def pic(s, p, im): f = s.dir / p; f.parent.mkdir(parents=True, exist_ok=True); im.save(f)
    def commit(s): s.git('add', '-A'); s.git('commit', '-qm', 'x')
    def dot(s, *files, at=(6, 6), color=(200, 0, 0, 255)):
        for p in files: im = Image.open(s.dir / p).convert('RGBA'); im.putpixel(at, color); im.save(s.dir / p)
    def fails(s, text):
        s.commit(); c = art.Check(s.base, 'HEAD', text, s.dir); good = c.run(); bad = [f'{w} {n}' for k, w, n in c.rows if k == 'FAIL']; s.rows = c.rows; s.assertEqual(good, not bad); return bad
    BOTH = ('art/objects/level3/fridge.png', 'level3/house.png')

    def test_small_fix(s): s.dot(*s.BOTH); s.assertEqual(s.fails(DONE), [])
    def test_says_nothing(s): s.dot(*s.BOTH); bad = s.fails(''); s.assertTrue(any('how big' in b for b in bad)); s.assertTrue(any('Looked at' in b for b in bad))
    def test_template_notes_do_not_count(s): s.dot(*s.BOTH); s.assertIn('Looked at', s.fails(DONE.replace('kitchen, cat on top', '<!-- where -->'))[0])
    def test_unfinished_words(s): s.dot(*s.BOTH); s.assertIn('Looked at', s.fails(DONE.replace('kitchen, cat on top', 'blocked, no browser'))[0])
    def test_rectangle(s):
        s.dot(*s.BOTH); s.assertIn('outside', s.fails(DONE + '\nArt-scope: level3 10 10 14 14')[0]); s.assertEqual(s.fails2(DONE + '\nArt-scope: level3 5 5 8 8'), [])
        s.assertIn('make sense', s.fails2(DONE + '\nArt-scope: level3 a bit')[0])
    def fails2(s, text): c = art.Check(s.base, 'HEAD', text, s.dir); c.run(); return [f'{w} {n}' for k, w, n in c.rows if k == 'FAIL']
    def test_outside_the_object(s): s.dot(*s.BOTH); s.dot('level3/house.png', at=(0, 0)); bad = s.fails(DONE); s.assertTrue(any('outside' in b for b in bad)); s.assertTrue(any('drawing code makes' in b for b in bad))
    def test_see_through_pixels_count(s): s.pic('level3/near.png', Image.new('RGBA', (20, 20))); s.commit(); s.base = s.git('rev-parse', 'HEAD'); s.dot('level3/near.png', at=(0, 0), color=(0, 0, 0, 1)); s.assertTrue(any('nothing says' in b for b in s.fails(DONE)))
    def test_forgot_to_assemble(s): s.dot(s.BOTH[0]); s.assertTrue(any('drawing code makes' in b for b in s.fails(DONE)))
    def test_old_difference_is_not_blamed(s):
        s.dot('level3/house.png', at=(12, 12)); s.commit(); s.base = s.git('rev-parse', 'HEAD'); s.dot(*s.BOTH); s.assertEqual(s.fails(DONE), []); s.assertTrue(any(k == 'LOOK' and 'before this change' in w + n for k, w, n in s.rows))
    def test_drawing_code_crashes(s): s.dot(*s.BOTH); s.put('art/assemble.js', 'throw 1'); s.assertTrue(any('runs' in b for b in s.fails(REVIEWED)))
    def test_layout(s):
        s.dot(*s.BOTH); s.put('level3/level.js', "  name: 'Curtain call' // moved"); s.assertIn('Layout-approved', s.fails(DONE)[0]); s.assertEqual(s.fails2(DONE + '\nLayout-approved: Matt, in the thread'), [])
    def test_too_big_for_small(s):
        s.dot(*s.BOTH); bad = s.fails(DONE + '\nArt-scope: level3 whole'); s.assertTrue(any('small' in b for b in bad)); s.assertEqual(s.fails2(REVIEWED + '\nArt-scope: level3 whole'), [])
        s.assertTrue(any('Lighting' in b for b in s.fails2(REVIEWED.replace('Lighting: same sun', 'Lighting:'))))
    def test_sprites(s): s.dot('level3/sheet.png'); s.assertTrue(any('nothing says' in b for b in s.fails(REVIEWED))); s.assertEqual(s.fails2(REVIEWED + '\nArt-scope: level3/sheet.png 5 5 8 8\nSprites made with: python art/sheet3.py'), [])
    def test_room(s): s.dot('art/objects/level3/room.png', at=(1, 1)); s.assertTrue(any('room.png' in b for b in s.fails(DONE))); s.assertEqual(s.fails2(DONE + '\nArt-scope: level3 0 0 3 3'), [])
    def test_deleted_and_new(s): (s.dir / 'level3/house.png').unlink(); s.pic('level3/front.png', Image.new('RGBA', (20, 20))); bad = s.fails(REVIEWED); s.assertTrue(any('deleted' in b for b in bad)); s.assertTrue(any('is new' in b for b in bad))
    def test_pictures(s):
        s.dot(*s.BOTH); s.commit(); c = art.Check(s.base, 'HEAD', DONE, s.dir); c.run(); made = c.pictures(s.dir / 'out'); s.assertEqual([p.name for p in made], ['level3-house.jpg']); im = Image.open(made[0]); s.assertEqual(im.size[0], 1080); s.assertGreater(im.size[1], im.size[0])
    def test_no_art_without_pillow(s):
        s.put('level3/game.js', 'x'); s.commit()
        with unittest.mock.patch.dict(sys.modules, {'PIL': None}): c = art.Check(s.base, 'HEAD', '', s.dir); s.assertTrue(c.run()); s.assertEqual(c.rows, [])
    def test_only_documents(s): s.put('README.md', 'x'); s.assertEqual(s.fails(''), []); s.assertEqual(s.rows, [])


if __name__ == '__main__': unittest.main()
