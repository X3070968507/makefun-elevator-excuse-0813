# makefun-elevator-excuse-0813

[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/X3070968507/makefun-elevator-excuse-0813/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/X3070968507/makefun-elevator-excuse-0813/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)

A petty elevator explains itself in one line. This entry for make.fun's
“The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors”
bounty is a small Python 3 program (standard library only) that validates its
single first-person excuse — one English line, 160 characters or fewer, no
title and no quotation marks around the whole line — and writes it to
`/output/entry.txt`, falling back to `./output/entry.txt` when `/output` is
not writable. Set `ENTRY_OUTPUT_DIR` to write `entry.txt` somewhere else.

## Run it

```sh
python3 main.py
cat /output/entry.txt   # or ./output/entry.txt on the fallback path
```

The program prints the line and its character count, writes atomically, and
reads the file back to verify the exact bytes before exiting.
