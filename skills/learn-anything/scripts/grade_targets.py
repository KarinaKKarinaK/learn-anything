#!/usr/bin/env python3
"""Score needed on the remaining assessment for each grade target.

  needed = (cutoff - banked) / weight_of_remaining_assessment

Examples:
  grade_targets.py --banked 31 --weight 60 --cutoff C=50 --cutoff B=70 --cutoff A=85
  grade_targets.py --item quizzes:20:55 --item assignments:20:100 --weight 60 --cutoff B=70

--item is name:weight:score, with weight in course points and score in percent.
Standard library only. Run with --self-check to test.
"""
import argparse
import sys


def banked_points(items):
    """items: iterable of (name, weight, score_percent). Returns points out of 100."""
    return sum(weight * score / 100 for _, weight, score in items)


def needed(cutoff, banked, weight):
    """Percent needed on the remaining assessment. Can be below 0 or above 100."""
    if weight <= 0:
        raise ValueError("the remaining assessment must have a weight above 0")
    return (cutoff - banked) / weight * 100


def verdict(pct):
    if pct <= 0:
        return "already reached"
    if pct > 100:
        return "out of reach"
    if pct >= 85:
        return "hard"
    return "realistic"


def parse_item(text):
    try:
        name, weight, score = text.rsplit(":", 2)
        return name, float(weight), float(score)
    except ValueError:
        raise argparse.ArgumentTypeError(f"expected name:weight:score, got {text!r}")


def parse_cutoff(text):
    try:
        name, value = text.split("=", 1)
        return name, float(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"expected NAME=value, got {text!r}")


def self_check():
    assert abs(banked_points([("q", 20, 55), ("a", 20, 100)]) - 31) < 1e-9
    assert abs(needed(70, 31, 60) - 65) < 1e-9
    assert abs(needed(50, 59.8, 30) - (-32.6666667)) < 1e-6
    assert verdict(-5) == "already reached" and verdict(65) == "realistic"
    assert verdict(89) == "hard" and verdict(104) == "out of reach"
    try:
        needed(70, 30, 0)
    except ValueError:
        pass
    else:
        raise AssertionError("zero weight must be rejected")
    print("self-check passed")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--banked", type=float, help="points already banked, out of 100")
    ap.add_argument("--item", type=parse_item, action="append", default=[], help="name:weight:score (repeatable)")
    ap.add_argument("--weight", type=float, help="weight of the remaining assessment, in course points")
    ap.add_argument("--cutoff", type=parse_cutoff, action="append", default=[], help="NAME=overall score (repeatable)")
    ap.add_argument("--self-check", action="store_true")
    args = ap.parse_args(argv)
    if args.self_check:
        return self_check()
    if args.weight is None or not args.cutoff:
        ap.error("--weight and at least one --cutoff are required")
    if args.banked is None and not args.item:
        ap.error("give --banked or at least one --item")
    banked = (args.banked or 0) + banked_points(args.item)
    used = sum(w for _, w, _ in args.item) + args.weight
    print(f"banked: {banked:.2f} of 100   remaining assessment weight: {args.weight:g}")
    if args.item and args.banked is None and abs(used - 100) > 1e-6:
        print(f"note: item weights plus the remaining weight add to {used:g}, not 100", file=sys.stderr)
    for name, cutoff in args.cutoff:
        pct = needed(cutoff, banked, args.weight)
        print(f"{name:>6}  overall {cutoff:g}  needs {pct:6.1f}%  {verdict(pct)}")


if __name__ == "__main__":
    main()
