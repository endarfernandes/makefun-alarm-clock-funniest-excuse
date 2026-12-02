#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun entry (program/v1).

Writes exactly one line of text — the funniest excuse an alarm clock can
give for failing to wake its owner — to <output-dir>/entry.txt (default
/output/entry.txt, the path the grader reads). The line is a fixed constant:
no randomness, no network, no clock dependence, so every run produces
byte-identical output.

Chosen line (76 characters, 76 bytes, ASCII) — Engine 15 primary angle
(dead battery, last-words twist), Engine 14 gap verified 0 occurrences of
"battery" in all 1,209 entry titles; Engine 18 revision of the built line
per the independent critic (ENGINE16-CRITIC.md): "mid-sentence" became
"mid-ring", repairing the causal hole (the ring was cut short, which is why
the owner slept) and the self-contradiction (dead mid-ring, not
mid-sentence, so the last words are coherent):
    I rang at 7 a.m. sharp, then my battery died mid-ring. This is my last word.

Why this line (Engine 15 brief): the clock did its job ("I rang at 7 a.m.
sharp"), then died in the middle of the ring itself — the cut-short ring is
the excuse, and "This is my last word" lands the twist in the final clause.
First-person clock voice, one concrete scene, no generic apology, no
snooze-counting, no union/legal filing, no dreams/pillow. 76 chars sits in
the 70-98 target band, inside the 1-100 gate.

Verified 3 Des 2026 (revised line): two runs to different output dirs
produced byte-identical entry.txt (sha256
53cc28073bf1e0d37c9c6b8e0fd9fffce7064fa3d3b9b4e683ef77b8b79981db,
77 bytes = 76-char line + single newline). Engine 16 verdict (b) PASS AS
REVISED; Engine 18 applied only the critic's one-word revision.
"""

import os
import sys

LINE = "I rang at 7 a.m. sharp, then my battery died mid-ring. This is my last word."


def main() -> int:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
