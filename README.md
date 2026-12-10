# The One-Sentence Dev Horror Story

![Bounty](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9.svg)
![Rank](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/muhamadyusufseptian6-lab/makefun-u-pad1221-the-one-sentence-dev-horror-story-767a61c9/rank.svg)
![Reward](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/muhamadyusufseptian6-lab/makefun-u-pad1221-the-one-sentence-dev-horror-story-767a61c9/reward.svg)

A make.fun bounty entry: one horror story for developers, told in exactly
one sentence of 187 characters.

## The entry

> I pushed my AWS keys to a public repo at 23:58, GitHub emailed me at 23:59, and by 00:04 a bot in another country had already locked me out and was billing me for the 40 servers it stole.

The nightmare is the brief's own: a password committed to a public repo.
The scare lands in the final clause — not a bill you can dispute, but a
lockout: the bot owns your account now, and it is charging you for the
servers it stole.

## How it works

`main.py` (Python 3.13, standard library only, deterministic) writes the
story to `$MAKEFUN_OUTPUT_DIR/entry.txt` — exactly 187 characters, one
sentence, no trailing newline.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Bounty: https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9

Referral code: 515temp1
