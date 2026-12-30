"""Synthetic regression tests for the art review tools; no game or private art."""
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from PIL import Image

def load(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

review = load("art-review")
scope = load("art-scope")

class ArtWorkflowTests(unittest.TestCase):
    def test_scope(self):
        before = Image.new("RGBA", (3, 2), (1, 2, 3, 255))
        after = before.copy()
        after.putpixel((1, 0), (5, 2, 3, 255))
        allowed = Image.new("L", before.size, 0)
        allowed.putpixel((1, 0), 255)
        result = scope.compare(before, after, allowed)
        self.assertEqual(result["changed_pixels"], 1)
        self.assertEqual(result["outside_pixels"], 0)
        after.putpixel((2, 1), (1, 2, 3, 0))
        result = scope.compare(before, after, allowed)
        self.assertEqual(result["outside_pixels"], 1)
        self.assertEqual(result["outside_bounds"], (2, 1, 3, 2))
        with self.assertRaises(ValueError):
            scope.compare(before, after, Image.new("L", (1, 1)))

    def test_record(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            evidence = root / "evidence.txt"
            evidence.write_text("Synthetic review fixture")
            path = root / "review.json"
            record = {
                "level": "synthetic", "baseline_ref": "fixture", "change": "test",
                "artifacts": {"evidence.txt": hashlib.sha256(evidence.read_bytes()).hexdigest()},
                "criteria": {k: {"status": "pass", "note": "fixture", "evidence": ["evidence.txt"]}
                             for k in review.REQUIRED},
            }
            def write():
                path.write_text(json.dumps(record))
            write()
            self.assertEqual(review.check(path), [])
            record["criteria"]["lighting"]["status"] = "blocked"
            write()
            self.assertTrue(any("lighting: blocked" in e for e in review.check(path)))
            record["criteria"]["lighting"]["status"] = "pass"
            record["criteria"]["lighting"]["evidence"] = ["../outside.txt"]
            write()
            self.assertTrue(any("outside review directory" in e for e in review.check(path)))
            record["criteria"]["lighting"]["evidence"] = ["evidence.txt"]
            write()
            evidence.write_text("changed after review")
            self.assertTrue(any("reviewed artifact changed" in e for e in review.check(path)))

if __name__ == "__main__":
    unittest.main()
