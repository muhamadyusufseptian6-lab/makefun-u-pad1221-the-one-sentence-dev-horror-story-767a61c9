#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story - make.fun bounty entry.

Writes one horror story for developers (one sentence, 187 characters)
to $MAKEFUN_OUTPUT_DIR/entry.txt. Python 3.13, standard library only,
deterministic: the same text on every run.

The line is v3 of 4 drafts, mock-judged in fresh sessions against 3
invented anchors (Friday deploy, database with no backup, production-only
bug): it beats all three, but only by margin 2 against the strongest
anchor, short of the margin-4 bar - reported honestly in the build report.
"""
import os
from pathlib import Path

ENTRY = (
    "I pushed my AWS keys to a public repo at 23:58, "
    "GitHub emailed me at 23:59, and by 00:04 a bot in another country "
    "had already locked me out and was billing me for the 40 servers it stole."
)


def main() -> None:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
