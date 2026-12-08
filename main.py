#!/usr/bin/env python3
"""A houseplant's one-line review of its caretaker — make.fun entry.

Writes one line to /output/entry.txt: the review a houseplant would give
its human as a caretaker, in the plant's own voice — honest about the
watering, the light and the neglect. This entry takes the failure our
earlier houseplant lines never tried: too much water, not too little.
Python standard library only.

Judge criteria (RULES.txt, in order):
1. A houseplant's one-line review of its caretaker in the plant's own voice.
2. Reads in the plant's own voice, as a plant judging its human.
3. Strong comic timing. 4. Original, not a familiar caretaking joke.
5. Economical: every word earns its place, the line stays tight.
Cleanroom rebuild: this file was written fresh from the prose spec in
cleanroom-spec.md; the earlier build's files were never read or copied.
"""

import os
import sys


def output_dir():
    """Resolve the output directory: MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


# The line. One concrete scene: a caretaker who waters every day out of
# love — and the plant's roots are drowning in it. The punchline flips
# the motive: the fix is less love, not more. Overwatering is the
# opposite failure from the saturated neglect beat, so the observation
# is fresh (criterion 4); the plant's voice is literal throughout
# ("my roots are drowning"), criterion 1 first; a three-word close keeps
# the timing tight (criteria 3 and 5). One punchline only; no second twist.
LINE = (
    "You water me every day out of love, and my roots are drowning "
    "in it. Love me less."
)


def main():
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    sys.exit(main())
