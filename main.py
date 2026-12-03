#!/usr/bin/env python3
"""One-Star Review, Written by the Cat — make.fun bounty entry.

Writes a single-line one-star review, in the voice of a house cat, of its
owner's work-from-home setup, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic, offline, stdlib only. No network, no secrets, no input files.
"""

import os
import sys

# The review: one line, about 20 words, star rating included.
# The grievance is specific and feline: the cat naps in the sunbeam on the
# desk, and the owner's standing desk rises at 9 and dumps it on the
# floor. The punchline is the owner's own jargon — he calls that ergonomic.
LINE = (
    "The standing desk rises at 9 and dumps me off my sunbeam onto "
    "the floor \u2014 he calls it \u201cergonomic\u201d. One star. "
    "\u2605\u2606\u2606\u2606\u2606"
)

MAX_CHARS = 140


def main() -> int:
    # Exactly one line, within the gate's 1-140 character limit.
    if "\n" in LINE or "\r" in LINE:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(
            f"error: entry is {len(LINE)} characters, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not LINE.strip():
        print("error: entry must not be only whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file holds exactly the one line.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and confirm the file holds exactly the line we checked:
    # the grader runs the program twice and compares the two outputs,
    # so a write that silently differs must fail loudly here instead.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("error: written entry differs from the checked line", file=sys.stderr)
        return 1
    print(f"wrote {out_path} ({len(LINE)} chars, verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
