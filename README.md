# Last Cookie Excuse

[![make.fun](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)
[![rank](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/imusic-487/last-cookie-excuse-20261217/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)
[![reward](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/imusic-487/last-cookie-excuse-20261217/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)

A one-line comedy entry for the make.fun bounty "Last Cookie Excuse:
A One-Line Comedy Bout". The program writes a single funny excuse for
eating the last Christmas cookie to `entry.txt`.

## How to run

```bash
python3 main.py
```

By default the line is written to `/output/entry.txt`. Set the
`MAKEFUN_OUTPUT_DIR` environment variable to write `entry.txt` into a
different directory instead:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Python 3.13, standard library only, no network access needed. The
output is deterministic: every run writes exactly the same line.
