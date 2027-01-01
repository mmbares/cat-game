#!/usr/bin/env python3
"""Choose affected playable levels for PR validation. Fail closed for unknown code changes."""
import argparse
import json
import subprocess
from pathlib import Path

LEVELS = ("level1", "level2", "level3", "level4", "level5", "level6", "level7", "page")
SHARED = ("art/", "play/", "check/", "engine", "sprites", "near.js", "game.js", "sheet.png")
DOC_SUFFIX = (".md", ".txt")

def affected(paths):
    paths = [p.strip() for p in paths if p.strip()]
    if not paths or all(p.endswith(DOC_SUFFIX) for p in paths):
        return []
    levels = set()
    for path in paths:
        root = path.split("/", 1)[0]
        if root in LEVELS:
            levels.add(root)
        elif path.startswith((".github/", "docs/")):
            if not path.endswith(DOC_SUFFIX):
                return list(LEVELS)
        elif path.startswith(SHARED) or root.startswith("blockout") or root == "testroom":
            return list(LEVELS)
        elif path not in ("AGENTS.md", "CLAUDE.md", "README.md") and not path.endswith(DOC_SUFFIX):
            return list(LEVELS)
    return sorted(levels)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", required=True)
    parser.add_argument("--head", default="HEAD")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    changed = subprocess.check_output(
        ["git", "diff", "--name-only", "--diff-filter=ACMRT", f"{args.base}...{args.head}"],
        text=True).splitlines()
    levels = affected(changed)
    data = {"changed_paths": changed, "levels": levels, "reason": "conservative affected-level selection"}
    print(json.dumps(data, indent=2))
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(data, indent=2) + "\n")

if __name__ == "__main__":
    main()
