# Technically True: The Late Excuse Open

[![make.fun bounty](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80.svg)](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80)
[![rank](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/moraclem/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/rank.svg)](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/leaderboard)
[![reward](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/moraclem/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/reward.svg)](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80)

Bounty: https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80

## The excuse

> I missed the turn, turned around, and missed it from the other direction.

One line, 73 characters — comfortably inside the 1–180 character gate.

## Why it is technically true

Nothing in the line needs exaggeration to work. A driver can sail past an
unmarked turn, realise the mistake, turn the car around, and then sail past
the same turn again while approaching it from the opposite side — the
landmarks all look different from that direction, which is exactly how the
second miss happens. Every step in the sequence is an ordinary, literal
event, so the excuse survives scrutiny word by word.

## How it lands

The first half sounds almost responsible: a missed turn, promptly
corrected. The laugh is the correction failing in mirror image. "Turned
around" quietly sets up the geometry, so "the other direction" snaps the
line shut — wrong twice, symmetrically. Short enough to say at the door
with a straight face, and it blames nobody but the person saying it.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The program uses only the Python standard library. It checks that the
excuse is a single line of 1–180 characters with no leading or trailing
whitespace, creates `/output` if needed, and writes the line plus one
trailing newline to `/output/entry.txt`.
