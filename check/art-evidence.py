#!/usr/bin/env python3
"""Capture private review evidence from an actual Git checkout. No shell evaluation."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import uuid

def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], check=True, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE).stdout

def valid_commit(repo, ref):
    if not isinstance(ref, str) or not re.fullmatch(r"[0-9a-f]{40}", ref):
        raise ValueError("use a full Git commit SHA")
    actual = git(repo, "rev-parse", "--verify", ref + "^{commit}").decode().strip()
    if actual != ref:
        raise ValueError("not an exact commit")
    return ref

def path_at(repo, name):
    if not isinstance(name, str) or not name or Path(name).is_absolute() or ".." in Path(name).parts:
        raise ValueError("invalid relative path")
    p = (repo / name).resolve()
    if not p.is_relative_to(repo):
        raise ValueError("path escapes checkout")
    return p

def sha(data):
    return hashlib.sha256(data).hexdigest()

def hash_path(repo, name):
    p = path_at(repo, name)
    if not p.is_file():
        raise ValueError("missing file: " + name)
    return sha(p.read_bytes())

def blob(repo, ref, name):
    valid_commit(repo, ref)
    path_at(repo, name)
    return git(repo, "show", ref + ":" + name)

def snapshot(repo, base, assets=()):
    valid_commit(repo, base)
    changed = set(git(repo, "diff", "--no-renames", "--name-only", "-z", base, "--").decode().split("\0"))
    changed.update(git(repo, "ls-files", "--others", "--exclude-standard", "-z").decode().split("\0"))
    changed.discard("")
    return {"base": base, "head": git(repo, "rev-parse", "HEAD").decode().strip(),
            "changes": {p: hash_path(repo, p) if path_at(repo, p).is_file() else None for p in sorted(changed)},
            "assets": {p: hash_path(repo, p) for p in sorted(set(assets))}}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["snapshot", "run"])
    parser.add_argument("--repo", type=Path, default=Path("."))
    parser.add_argument("--base", required=True)
    parser.add_argument("--asset", action="append", default=[])
    parser.add_argument("--out", type=Path, required=True)
    args, command = parser.parse_known_args()
    if command[:1] == ["--"]:
        command = command[1:]
    repo = args.repo.resolve()
    # Evidence must not be part of the public checkout diff.
    dest = args.out.resolve()
    if dest.is_relative_to(repo) and dest.relative_to(repo).parts[0] not in ("out", "review-private"):
        parser.error("write evidence outside the checkout or in ignored out/ or review-private/")
    try:
        if args.mode == "snapshot":
            if command:
                parser.error("snapshot takes no command")
            result = snapshot(repo, args.base, args.asset)
            status = 0
        else:
            if not command:
                parser.error("run requires a command after --")
            before = snapshot(repo, args.base)
            proc = subprocess.run(command, cwd=repo, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                  text=True, errors="replace")
            status = proc.returncode
            try:
                after = snapshot(repo, args.base, args.asset)
            except (OSError, ValueError, subprocess.CalledProcessError) as exc:
                after = {"error": str(exc)}
            result = {"capture_id": str(uuid.uuid4()), "argv": command,
                      "env": {k: os.environ[k] for k in ("CANVAS", "LEFT", "TREE") if k in os.environ},
                      "exit_code": status, "output": proc.stdout, "before": before, "after": after}
            print(proc.stdout, end="")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        print("Evidence:", dest)
        return status if status >= 0 else 1
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        print("BLOCKED:", exc, file=sys.stderr)
        return 2

if __name__ == "__main__":
    sys.exit(main())
