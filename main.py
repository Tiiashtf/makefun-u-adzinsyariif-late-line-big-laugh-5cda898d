#!/usr/bin/env python3
"""Late Line, Big Laugh — one short line: the funniest excuse for being late to work.

Writes the excuse deterministically to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Stdlib only, no network, no secrets.

The line (59 characters, inside the 1-140 gate):
    I got stuck behind a hearse, and it felt wrong to overtake.

Why this line: it is a straight-faced, believable excuse a boss might
actually hear; the twist lands inside the line itself (a funeral
procession you cannot decently overtake); it is fresh, not a stock
"alarm didn't go off" or "traffic was bad" retread; and it is short,
punchy, and easy to get in one read.
"""

import os
import sys

EXCUSE = "I got stuck behind a hearse, and it felt wrong to overtake."

# Gate self-check: the entry must be UTF-8 text of 1 to 140 characters,
# a single line, not only white space — refuse to write anything else.
assert 1 <= len(EXCUSE) <= 140, "excuse outside the 1-140 character gate"
assert "\n" not in EXCUSE and "\r" not in EXCUSE, "excuse must be one line"
assert EXCUSE.strip(), "excuse must not be only white space"
EXCUSE.encode("utf-8")


def _clear_contents(path):
    """Remove only the contents of path, never path itself."""
    import shutil

    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.islink(target) or not os.path.isfile(target):
            if os.path.isdir(target) and not os.path.islink(target):
                shutil.rmtree(target)
            else:
                os.unlink(target)
        else:
            os.unlink(target)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    _clear_contents(out_dir)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
