"""Turn $25 into more in 7 days, in a single line.

This program carries one short money plan and prints it to the file the
grader reads. The plan spends the whole $25 on baking: ingredients and
boxes, a hundred cookies baked on Monday, sold to coworkers and nearby
offices through the week. It needs nothing but the Python standard
library, and it always writes the same bytes: no network, no input, no
clock, no dice.
"""

import os
import sys

PLAN = "Spend $15 on bulk flour, sugar and butter plus $10 on boxes, bake 100 cookies Monday, sell them at $1.50 each to coworkers and nearby offices by Friday for $150, and if they stall, drop to $1 and offer the rest to the same offices."

LIMIT = 240


def flaws(text):
    """List every way `text` breaks the competition's gate, empty if fine."""
    bad = []
    if not text:
        bad.append("empty line")
    if text != text.strip():
        bad.append("stray space at an end")
    if text.strip() == "":
        bad.append("nothing but spaces")
    if len(text) < 1:
        bad.append("shorter than one character")
    if len(text) > LIMIT:
        bad.append("longer than 240 characters")
    if "\n" in text or "\r" in text:
        bad.append("more than one line")
    low = text.lower()
    if "http://" in low or "https://" in low or "www." in low:
        bad.append("holds a link")
    return bad


def save_plan(folder):
    """Store PLAN as entry.txt under `folder`, proving it round-trips."""
    problems = flaws(PLAN)
    if problems:
        raise ValueError("will not save a bad line: " + "; ".join(problems))
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as out:
        out.write(PLAN + "\n")
    os.chmod(target, 0o644)
    with open(target, "r", encoding="utf-8", newline="") as back:
        saved = back.read()
    if saved != PLAN + "\n":
        raise ValueError("saved file does not match the plan")
    return target


def run(args):
    """--check only inspects the line; otherwise the line gets written."""
    if "--check" in args:
        problems = flaws(PLAN)
        if problems:
            print("CHECK FAILED: " + "; ".join(problems), file=sys.stderr)
            return 1
        print("CHECK OK: %d characters" % len(PLAN))
        print(PLAN)
        return 0
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = save_plan(folder)
    print("wrote %s (%d characters)" % (target, len(PLAN)))
    return 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
