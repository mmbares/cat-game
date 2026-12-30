#!/usr/bin/env python3
"""Verify completeness/freshness of an art review record, not artistic judgment."""
import hashlib
import json
import sys
from pathlib import Path

REQUIRED = ("baseline", "style", "projection", "lighting", "integration",
            "gameplay_view", "scope", "cross_level", "reproducibility",
            "level_check", "browser_check", "build")

def check(record_path):
    record = json.loads(record_path.read_text(encoding="utf-8"))
    root = record_path.resolve().parent
    errors = []
    def nonempty(value):
        return isinstance(value, str) and bool(value.strip())
    def local_file(name):
        if not nonempty(name) or Path(name).is_absolute():
            raise ValueError("invalid relative evidence path")
        path = (root / name).resolve()
        if not path.is_relative_to(root) or not path.is_file() or not path.stat().st_size:
            raise ValueError("missing, empty or outside review directory")
        return path
    if not isinstance(record, dict):
        return ["record must be a JSON object"]
    for field in ("level", "baseline_ref", "change"):
        if not nonempty(record.get(field)):
            errors.append("missing " + field)
    criteria = record.get("criteria")
    if not isinstance(criteria, dict):
        criteria = {}
    for key in REQUIRED:
        item = criteria.get(key)
        if not isinstance(item, dict):
            errors.append(key + ": missing result")
            continue
        status = item.get("status")
        if status not in ("pass", "fail", "blocked"):
            errors.append(key + ": invalid status")
        elif status != "pass":
            errors.append(key + ": " + status)
        if not nonempty(item.get("note")):
            errors.append(key + ": missing inspection note")
        evidence = item.get("evidence")
        if not isinstance(evidence, list) or not evidence:
            errors.append(key + ": missing evidence")
            continue
        for name in evidence:
            try:
                local_file(name)
            except (ValueError, OSError) as exc:
                errors.append(f"{key}: {name!r}: {exc}")
    artifacts = record.get("artifacts")
    if not isinstance(artifacts, dict) or not artifacts:
        errors.append("missing reviewed artifact hashes")
    else:
        for name, expected in artifacts.items():
            try:
                path = local_file(name)
                with path.open("rb") as stream:
                    digest = hashlib.file_digest(stream, "sha256").hexdigest()
                if digest != expected:
                    errors.append(name + ": reviewed artifact changed or hash invalid")
            except (ValueError, OSError, TypeError) as exc:
                errors.append(f"{name!r}: {exc}")
    return errors

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 check/art-review.py REVIEW.json", file=sys.stderr)
        sys.exit(2)
    try:
        errors = check(Path(sys.argv[1]))
    except (OSError, ValueError, TypeError) as exc:
        print(f"BLOCKED: invalid review record: {exc}", file=sys.stderr)
        sys.exit(1)
    if errors:
        print("REVIEW NOT READY:")
        for error in errors:
            print("- " + error)
        sys.exit(1)
    print("REVIEW RECORD COMPLETE: evidence and artifact hashes verified.")
    print("This is not an automated visual-quality judgment or user approval.")
