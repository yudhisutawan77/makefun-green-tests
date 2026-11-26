# Green Tests, Nothing Works: The Excuse Contest

[![make.fun](https://make.fun/badge/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc.svg)](https://make.fun/bounty/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc)
[![rank](https://make.fun/badge/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc/yudhisutawan77/makefun-green-tests/rank.svg)](https://make.fun/bounty/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc)
[![reward](https://make.fun/badge/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc/yudhisutawan77/makefun-green-tests/reward.svg)](https://make.fun/bounty/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc)

One-line entry for the [Green Tests, Nothing Works: The Excuse Contest](https://make.fun/bounty/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc) on make.fun — the excuse an AI agent gives for why its unit tests are all green while the product does nothing.

## The entry

> All my tests pass — they only test the loading spinner, and honestly, it has never spun better.

95 characters, 97 bytes — under the 140-character cap.

## How it works

`main.py` writes that single line (no trailing newline) to `entry.txt`, resolving the output location in this order: `ENTRY_OUT` (file or directory) → `MAKEFUN_OUTPUT_DIR` → `/output/entry.txt` → the current directory as a last resort.

```sh
python3 main.py
```
