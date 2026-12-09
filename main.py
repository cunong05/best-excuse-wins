#!/usr/bin/env python3
"""Best Excuse Wins — writes one sentence: the funniest excuse for missing a deadline.

Stdlib only, deterministic. Writes exactly one sentence to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).
"""

import os

# The joke: the excuse reframes missing the deadline as unilaterally granting
# the deadline itself an extension — and the deadline was never even told.
ENTRY = "I didn't miss the deadline \u2014 I just gave it a 24-hour extension and forgot to tell the deadline."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
