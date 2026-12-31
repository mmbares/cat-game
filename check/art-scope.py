#!/usr/bin/env python3
"""Check image pixel changes against an explicit allowed native-coordinate scope."""
import argparse
import json
import sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw


def rgba(path):
    with Image.open(path) as image:
        return image.convert("RGBA")


def compare(before, after, allowed):
    if before.size != after.size or allowed.size != before.size:
        raise ValueError("before, after and allowed mask must have identical dimensions")
    # Compare every rendered channel, including alpha. Avoid RGBA getbbox's
    # alpha-only default: a change in opaque RGB must also be counted.
    channels = ImageChops.difference(before, after).split()
    changed = channels[0]
    for channel in channels[1:]:
        changed = ImageChops.lighter(changed, channel)
    changed = changed.point(lambda value: 255 if value else 0)
    outside = ImageChops.multiply(changed, ImageChops.invert(allowed))
    return {
        "size": list(before.size),
        "changed_pixels": changed.histogram()[255],
        "changed_bounds": changed.getbbox(),
        "outside_pixels": outside.histogram()[255],
        "outside_bounds": outside.getbbox(),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    scope = parser.add_mutually_exclusive_group(required=True)
    scope.add_argument("--mask", type=Path, help="binary grayscale PNG, white = allowed; black = protected")
    scope.add_argument("--rect", action="append", nargs=4, type=int, metavar=("X0", "Y0", "X1", "Y1"),
                       help="allowed rectangle, right/bottom exclusive; repeat if needed")
    scope.add_argument("--identical", action="store_true", help="all pixels protected")
    args = parser.parse_args()
    try:
        before, after = rgba(args.before), rgba(args.after)
        if before.size != after.size:
            raise ValueError("image dimensions changed")
        width, height = before.size
        allowed = Image.new("L", before.size, 0)
        if args.mask:
            with Image.open(args.mask) as mask:
                if mask.mode not in ("1", "L"):
                    raise ValueError("mask must be binary grayscale (mode 1 or L)")
                allowed = mask.convert("L")
            if any(allowed.histogram()[1:255]):
                raise ValueError("mask must contain only black (0) and white (255)")
        elif args.rect:
            draw = ImageDraw.Draw(allowed)
            for x0, y0, x1, y1 in args.rect:
                if not (0 <= x0 < x1 <= width and 0 <= y0 < y1 <= height):
                    raise ValueError("allowed rectangle is empty or outside the image")
                draw.rectangle((x0, y0, x1 - 1, y1 - 1), fill=255)
        result = compare(before, after, allowed)
    except (OSError, ValueError) as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    if result["outside_pixels"]:
        print("FAIL: pixels changed outside the allowed scope.", file=sys.stderr)
        return 1
    print("PASS: all protected pixels are identical (not a visual-quality judgment).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
