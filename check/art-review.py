#!/usr/bin/env python3
"""Validate evidence against the actual candidate checkout; never judge artistic quality."""
import argparse
import importlib.util
import io
import json
from pathlib import Path
import subprocess
import sys
from PIL import Image

def load(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

ev = load("art-evidence")
scope = load("art-scope")
REQUIRED = ("baseline", "style", "projection", "lighting", "integration", "gameplay_view",
            "scope", "cross_level", "reproducibility", "level_check", "browser_check", "build")
IMAGE_ROLES = ("before_scene", "after_scene", "gameplay", "before_detail", "after_detail")
LIT_LEVELS = {"level1", "level2", "level3", "level4", "level7", "page"}

def nonempty(value):
    return isinstance(value, str) and bool(value.strip())

def check(record_path, repo):
    repo = repo.resolve()
    root = record_path.resolve().parent
    record = json.loads(record_path.read_text(encoding="utf-8"))
    errors = []
    def need(condition, note):
        if not condition:
            errors.append(note)
        return condition
    def evidence(name):
        p = ev.path_at(root, name)
        if not p.is_file() or not p.stat().st_size:
            raise ValueError("missing or empty evidence: " + name)
        if name not in record["evidence_hashes"] or ev.hash_path(root, name) != record["evidence_hashes"][name]:
            raise ValueError("unhashed or stale evidence: " + name)
        return p
    def image(name):
        p = evidence(name)
        with Image.open(p) as im:
            if im.format != "PNG":
                raise ValueError("review images must be PNG")
            im.load()
            if min(im.size) < 1:
                raise ValueError("empty image")
        return p
    def captured(name):
        data = json.loads(evidence(name).read_text(encoding="utf-8"))
        if not isinstance(data, dict) or not nonempty(data.get("capture_id")) or data.get("exit_code") != 0:
            raise ValueError("missing or unsuccessful command capture: " + name)
        if not isinstance(data.get("output"), str) or not data.get("argv"):
            raise ValueError("no command capture: " + name)
        after = data["after"]
        before = data["before"]
        if before["base"] != task_base or after["base"] != task_base:
            raise ValueError("command used another task baseline: " + name)
        return data
    def normalize(argv):
        tool = Path(argv[0]).name
        if tool.startswith("python"):
            tool = "python"
        return [tool, *argv[1:]]
    def approve(ref, label):
        if not nonempty(ref.get("approval")):
            raise ValueError("missing owner approval locator: " + label)
        return ev.valid_commit(repo, ref["commit"])
    if not isinstance(record, dict) or record.get("schema_version") != 2:
        return ["review schema_version 2 required; use docs/art-review-record.json"]
    try:
        level = record["level"]
        tier = record["scope"]
        task_base = ev.valid_commit(repo, record["task_base"])
        for k in ("level", "change", "plan_locator"):
            need(nonempty(record.get(k)), "missing " + k)
        need(tier in ("local", "region", "full"), "unknown scope")
        if not nonempty(level) or Path(level).name != level or level in (".", ".."):
            raise ValueError("level must be a single repository folder")
        refs = record["refs"]
        gameplay = approve(refs["gameplay"], "gameplay")
        revision = approve(refs["revision"], "revision")
        revision_assets = refs["revision"]["assets"]
        if not isinstance(revision_assets, dict) or not revision_assets:
            raise ValueError("revision baseline asset hashes required")
        for name, digest in revision_assets.items():
            need(ev.sha(ev.blob(repo, revision, name)) == digest, "revision blob hash mismatch: " + name)
        styles = refs["style"]
        need(isinstance(styles, list) and bool(styles), "at least one approved style reference required")
        for style in styles:
            ref = approve(style, "style")
            raw = ev.blob(repo, ref, style["path"])
            need(ev.sha(raw) == style["sha256"], "style reference blob hash mismatch")
            with Image.open(io.BytesIO(raw)) as im:
                x0, y0, x1, y1 = style["rect"]
                need(0 <= x0 < x1 <= im.width and 0 <= y0 < y1 <= im.height,
                     "style reference rectangle out of bounds")
        candidate = record["candidate"]
        current = ev.snapshot(repo, task_base, candidate["assets"])
        need(current == candidate, "candidate checkout/changed-file/asset manifest is stale")
        allowed = record["allowed_changes"]
        need(isinstance(allowed, list) and all(isinstance(x, str) for x in allowed),
             "expected changed paths must be an explicit list")
        for path in current["changes"]:
            need(path in allowed, "unapproved changed path: " + path)
        geometry = refs["gameplay"]["geometry"]
        need(level + "/level.js" in geometry, "protected level.js mapping required")
        for path, entry in geometry.items():
            baseline = ev.blob(repo, gameplay, entry["baseline_path"])
            changed = ev.hash_path(repo, path) != ev.sha(baseline)
            if changed:
                need(nonempty(entry.get("exception_approval")) and nonempty(entry.get("reason")),
                     "protected geometry changed without recorded approval: " + path)
        scene_assets = {p.relative_to(repo).as_posix() for p in (repo / level).glob("*.png")}
        if level in LIT_LEVELS:
            scene_assets.add("check/light/" + level + ".png")
        scene_assets.update(p for p, v in current["changes"].items() if p.endswith(".png") and v is not None)
        need(bool(scene_assets), "no scene assets found")
        needed = scene_assets | {"out/Cat game.html"}
        need(needed <= candidate["assets"].keys(), "missing scene or packed-build asset hashes: " +
             ", ".join(sorted(needed - candidate["assets"].keys())))
        for name in record["evidence_hashes"]:
            evidence(name)
        images = record["images"]
        for k in IMAGE_ROLES:
            image(images[k])
        need(len({images[k] for k in IMAGE_ROLES}) == len(IMAGE_ROLES),
             "each required image role needs its own file")
        need(len({record["evidence_hashes"][images[k]] for k in IMAGE_ROLES}) == len(IMAGE_ROLES),
             "required image roles cannot reuse identical image bytes")
        criteria = record["criteria"]
        for key in REQUIRED:
            item = criteria[key]
            need(item["status"] == "pass", key + ": " + str(item["status"]))
            need(nonempty(item.get("note")), key + ": missing inspection note")
            paths = item["evidence"]
            need(isinstance(paths, list) and bool(paths), key + ": missing evidence")
            for name in paths:
                evidence(name)
            if key in ("style", "projection", "lighting", "integration", "gameplay_view"):
                need(any(name in images.values() for name in paths),
                     key + ": include applicable visual comparison evidence")
        # Independently check protected pixels against the real revision blob.
        changed_png = {p for p, v in current["changes"].items() if p.endswith(".png") and v is not None}
        deleted_png = {p for p, v in current["changes"].items() if p.endswith(".png") and v is None}
        scopes = record["pixel_scopes"]
        if tier in ("local", "region"):
            for name in deleted_png:
                need(tier == "region" and nonempty(scopes.get(name, {}).get("full_asset_approval")),
                     "image deletion outside approved scope: " + name)
            for name in changed_png:
                entry = scopes.get(name)
                if not isinstance(entry, dict):
                    errors.append("missing scope for changed image: " + name)
                    continue
                if tier == "region" and nonempty(entry.get("full_asset_approval")):
                    continue
                mask_file = evidence(entry["mask"])
                need(ev.hash_path(root, entry["mask"]) == entry["plan_mask_sha256"],
                     "mask differs from recorded preflight: " + name)
                with Image.open(mask_file) as m:
                    if m.mode not in ("1", "L"):
                        raise ValueError("scope mask must be binary grayscale")
                    mask = m.convert("L")
                need(not any(mask.histogram()[1:255]), "non-binary mask: " + name)
                baseline_path = entry.get("baseline_path", name)
                need(baseline_path in revision_assets, "scope baseline asset hash missing: " + baseline_path)
                before = Image.open(io.BytesIO(ev.blob(repo, revision, baseline_path))).convert("RGBA")
                after = scope.rgba(ev.path_at(repo, name))
                result = scope.compare(before, after, mask)
                need(result["outside_pixels"] == 0, "changed pixels outside approved scope: " + name)
        # Logs must identify the exact expected commands and candidate content.
        logs = record["commands"]
        expected = {"level_check": ["node", "check/check.js", level],
                    "browser_check": ["python", "check/browser.py", level],
                    "build": ["python", "play/build.py"]}
        captures = set()
        for key, argv in expected.items():
            log = captured(logs[key])
            captures.add(log["capture_id"])
            need(normalize(log["argv"]) == argv, "wrong command for " + key)
            need(log["before"]["changes"] == current["changes"] and
                 log["after"]["changes"] == current["changes"], "command checked different candidate: " + key)
            need(logs[key] in criteria[key]["evidence"], key + ": missing corresponding command evidence")
            if key == "level_check" and "LOOK " in log["output"]:
                need(nonempty(record.get("look_disposition")), "record LOOK advisory disposition")
            if key == "build":
                need(log["after"]["assets"].get("out/Cat game.html") ==
                     candidate["assets"].get("out/Cat game.html"), "build output hash not captured or stale")
        need(len(captures) == 3, "each check needs a distinct command capture")
        repeat = record["repeat_builds"]
        if not isinstance(repeat, list) or len(repeat) != 2 or not all(repeat):
            raise ValueError("two regeneration runs required")
        sequences = []
        for run in repeat:
            sequence = []
            for name in run:
                log = captured(name)
                argv = normalize(log["argv"])
                need(len(argv) >= 2 and argv[0] in ("python", "node") and argv[1].startswith("art/"),
                     "repeat generation must capture painter command")
                need(log["capture_id"] not in captures, "reused command capture")
                captures.add(log["capture_id"])
                need(name in criteria["reproducibility"]["evidence"], "missing regeneration evidence")
                sequence.append((argv, log.get("env")))
            sequences.append(sequence)
            final = log["after"]["assets"]
            need(scene_assets <= final.keys() and all(final.get(p) == current["assets"].get(p) for p in scene_assets),
                 "regenerated asset hashes missing or differ from candidate")
        need(len(sequences) == 2 and sequences[0] == sequences[1], "regeneration command sequences differ")
    except (OSError, ValueError, TypeError, KeyError, IndexError, AttributeError, subprocess.CalledProcessError) as exc:
        errors.append("invalid or incomplete evidence: " + str(exc))
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    parser.add_argument("--repo", type=Path, default=Path("."))
    args = parser.parse_args()
    try:
        errors = check(args.record, args.repo)
    except (OSError, ValueError, TypeError) as exc:
        errors = ["invalid review record: " + str(exc)]
    if errors:
        print("REVIEW NOT READY:")
        for error in errors:
            print("- " + error)
        return 1
    print("REVIEW EVIDENCE VERIFIED against candidate checkout; visual and owner acceptance remain separate.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
