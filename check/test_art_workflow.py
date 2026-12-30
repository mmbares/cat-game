"""Synthetic Git checkout and actual command-capture regressions; no game/private art."""
import copy
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from PIL import Image

HERE = Path(__file__).resolve().parent
def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

review = load("art-review")
scope = load("art-scope")
ev = load("art-evidence")

class ArtWorkflowTests(unittest.TestCase):
    def test_scope(self):
        before = Image.new("RGBA", (3, 2), (1, 2, 3, 255))
        after = before.copy()
        after.putpixel((1, 0), (5, 2, 3, 255))
        allowed = Image.new("L", before.size, 0)
        allowed.putpixel((1, 0), 255)
        self.assertEqual(scope.compare(before, after, allowed)["outside_pixels"], 0)
        after.putpixel((2, 1), (1, 2, 3, 0))
        self.assertEqual(scope.compare(before, after, allowed)["outside_bounds"], (2, 1, 3, 2))
        with self.assertRaises(ValueError):
            scope.compare(before, after, Image.new("L", (1, 1)))

    def test_placeholder_record_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            p = Path(temp) / "record.json"
            p.write_text(json.dumps({"level": "level1", "baseline_ref": "not-a-real-commit",
                                    "criteria": {k: {"status": "pass", "note": "placeholder",
                                                    "evidence": ["placeholder.txt"]} for k in review.REQUIRED}}))
            self.assertTrue(review.check(p, Path(temp)))

    def test_candidate_evidence(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            repo, evidence = root / "git", root / "private"
            repo.mkdir()
            evidence.mkdir()
            def git(*args):
                return ev.git(repo, *args).decode().strip()
            def put(name, text):
                p = repo / name
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(text)
            git("init", "-q")
            git("config", "user.email", "synthetic@example.invalid")
            git("config", "user.name", "Synthetic Fixture")
            level = "levelx"
            asset = level + "/home.png"
            geometry = level + "/level.js"
            put(".gitignore", "out/\nreview-private/\n")
            put(geometry, "const geometry = 1;\n")
            Image.new("RGBA", (4, 4), (2, 3, 4, 255)).save(repo / asset)
            put("art/paint.py", "from PIL import Image\nim=Image.new('RGBA',(4,4),(2,3,4,255))\nim.putpixel((1,1),(9,3,4,255))\nim.save('levelx/home.png')\n")
            put("check/check.js", "console.log('PASSED');\n")
            put("check/browser.py", "print('PASSED')\n")
            put("play/build.py", "from pathlib import Path\nPath('out').mkdir(exist_ok=True)\nPath('out/Cat game.html').write_text('synthetic game')\n")
            git("add", ".")
            git("commit", "-qm", "Synthetic baseline")
            base = git("rev-parse", "HEAD")
            mask = Image.new("L", (4, 4), 0)
            mask.putpixel((1, 1), 255)
            mask.save(evidence / "mask.png")
            def run(filename, argv, assets=()):
                command = [sys.executable, str(HERE / "art-evidence.py"), "run", "--repo", str(repo),
                           "--base", base, "--out", str(evidence / filename)]
                for a in assets:
                    command += ["--asset", a]
                subprocess.run(command + ["--", *argv], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            for n in (1, 2):
                run(f"render-{n}.json", [sys.executable, "art/paint.py"], [asset])
            run("level.json", ["node", "check/check.js", level])
            run("browser.json", [sys.executable, "check/browser.py", level])
            run("build.json", [sys.executable, "play/build.py"], ["out/Cat game.html"])
            snapshot = ev.snapshot(repo, base, [asset, "out/Cat game.html"])
            images = {}
            for i, role in enumerate(review.IMAGE_ROLES):
                name = role + ".png"
                Image.new("RGB", (4, 4), (i, 5, 6)).save(evidence / name)
                images[role] = name
            hashes = {p.name: ev.sha(p.read_bytes()) for p in evidence.iterdir()}
            criteria = {k: {"status": "pass", "note": "Synthetic fixture", "evidence": ["after_scene.png"]}
                        for k in review.REQUIRED}
            for k, name in (("level_check", "level.json"), ("browser_check", "browser.json"), ("build", "build.json")):
                criteria[k]["evidence"] = [name]
            criteria["reproducibility"]["evidence"] = ["render-1.json", "render-2.json"]
            record = {"schema_version": 2, "level": level, "scope": "local", "change": "synthetic pixel",
                      "plan_locator": "fixture", "task_base": base,
                      "refs": {"gameplay": {"commit": base, "approval": "fixture",
                                            "geometry": {geometry: {"baseline_path": geometry}}},
                               "revision": {"commit": base, "approval": "fixture", "assets": {asset: ev.sha(ev.blob(repo, base, asset))}},
                               "style": [{"commit": base, "approval": "fixture", "path": asset,
                                          "rect": [0, 0, 4, 4], "sha256": ev.sha(ev.blob(repo, base, asset))}]},
                      "candidate": snapshot, "allowed_changes": [asset], "images": images,
                      "evidence_hashes": hashes, "criteria": criteria,
                      "pixel_scopes": {asset: {"mask": "mask.png", "plan_mask_sha256": hashes["mask.png"]}},
                      "commands": {"level_check": "level.json", "browser_check": "browser.json", "build": "build.json"},
                      "repeat_builds": [["render-1.json"], ["render-2.json"]], "look_disposition": ""}
            path = evidence / "record.json"
            def errors(r):
                path.write_text(json.dumps(r))
                return review.check(path, repo)
            self.assertEqual(errors(record), [])
            for description, mutate, expected in (
                ("fake commit", lambda r: r["refs"]["style"][0].update(commit="a"*40), "invalid or incomplete"),
                ("wrong command", lambda r: r["commands"].update(browser_check="level.json"), "wrong command"),
                ("missing build", lambda r: r["candidate"]["assets"].pop("out/Cat game.html"), "missing scene or packed-build"),
                ("blocked", lambda r: r["criteria"]["lighting"].update(status="blocked"), "lighting: blocked"),
                ("same screenshot", lambda r: r["images"].update(gameplay="after_scene.png"), "own file"),
                ("reused generation", lambda r: r.update(repeat_builds=[["render-1.json"], ["render-1.json"]]), "reused command capture"),
                ("stale mask", lambda r: r["pixel_scopes"][asset].update(plan_mask_sha256="0"*64), "mask differs"),
                ("traversal", lambda r: r["criteria"]["style"].update(evidence=["../missing"]), "invalid or incomplete"),
                ("unapproved style", lambda r: r["refs"]["style"][0].update(approval=""), "missing owner approval"),
            ):
                with self.subTest(description=description):
                    r = copy.deepcopy(record)
                    mutate(r)
                    self.assertTrue(any(expected in e for e in errors(r)), errors(r))
            put(geometry, "const geometry = 2;\n")
            self.assertTrue(any("unapproved changed path" in e for e in errors(record)), errors(record))
            self.assertTrue(any("protected geometry changed" in e for e in errors(record)), errors(record))
            put(geometry, "const geometry = 1;\n")
            with Image.open(repo / asset) as original:
                modified = original.copy()
            modified.putpixel((0, 0), (255, 0, 0, 255))
            modified.save(repo / asset)
            self.assertTrue(any("outside approved scope" in e for e in errors(record)), errors(record))
            self.assertTrue(any("candidate checkout" in e for e in errors(record)), errors(record))
            (evidence / "level.json").write_text("{}")
            self.assertTrue(any("stale evidence" in e for e in errors(record)), errors(record))

if __name__ == "__main__":
    unittest.main()
