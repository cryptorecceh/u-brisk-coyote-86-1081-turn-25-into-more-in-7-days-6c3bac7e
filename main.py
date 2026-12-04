"""Turn $25 Into More in 7 Days: One Line — one concrete 7-day money plan.

Writes exactly one line (1 to 240 characters, the competition gate) to
/output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set.
Pure Python standard library, deterministic: the same line on every run,
no input, no network, no randomness, no clock.

The plan: $15 of baking ingredients plus $10 of boxes, 100 cookies baked
Monday, sold at $1.50 each to coworkers and nearby offices by Friday
for $150; if they do not sell, the price drops to $1 at the same offices.
"""

import os
import sys

LINE = "Spend $15 on bulk flour, sugar and butter plus $10 on boxes, bake 100 cookies Monday, sell them at $1.50 each to coworkers and nearby offices by Friday for $150, and if they stall, drop to $1 and offer the rest to the same offices."

MAX_CHARS = 240


def problems(line):
    """Return a list of gate problems with `line`, or [] when it is valid."""
    found = []
    if line == "":
        found.append("empty")
    if line != line.strip():
        found.append("leading or trailing whitespace")
    if line.strip() == "":
        found.append("only whitespace")
    if len(line) < 1:
        found.append("under 1 character")
    if len(line) > MAX_CHARS:
        found.append("over 240 characters")
    if "\n" in line or "\r" in line:
        found.append("contains a line break")
    lowered = line.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        found.append("contains a link")
    return found


def write_entry(out_dir):
    """Write LINE to entry.txt inside out_dir and return the path.

    Refuses to write anything when the line fails the gate checks, so a
    bad line can never produce a file that looks like a valid entry.
    """
    bad = problems(LINE)
    if bad:
        raise ValueError("refusing to write invalid line: " + "; ".join(bad))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    # Read back and confirm the file holds exactly the validated line.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE + "\n":
        raise ValueError("read-back mismatch in " + path)
    return path


def main(argv):
    """Entry point: --check validates without writing, else writes the line."""
    if "--check" in argv:
        bad = problems(LINE)
        if bad:
            print("CHECK FAILED: " + "; ".join(bad), file=sys.stderr)
            return 1
        print("CHECK OK: %d characters" % len(LINE))
        print(LINE)
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(out_dir)
    print("wrote %s (%d characters)" % (path, len(LINE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
