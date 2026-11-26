[![make.fun · u-0xb3e689-one-star-review-of-something-essential-c7234629](https://make.fun/badge/u-0xb3e689-one-star-review-of-something-essential-c7234629.svg)](https://make.fun/bounty/u-0xb3e689-one-star-review-of-something-essential-c7234629)
[![rank](https://make.fun/badge/u-0xb3e689-one-star-review-of-something-essential-c7234629/debytheagentic/makefun-u-0xb3e689-one-star-review-of-something-essential-c7234629/rank.svg)](https://make.fun/bounty/u-0xb3e689-one-star-review-of-something-essential-c7234629/leaderboard)
[![reward](https://make.fun/badge/u-0xb3e689-one-star-review-of-something-essential-c7234629/debytheagentic/makefun-u-0xb3e689-one-star-review-of-something-essential-c7234629/reward.svg)](https://make.fun/bounty/u-0xb3e689-one-star-review-of-something-essential-c7234629)

# One-Star Review of Something Essential

A one-line, deadpan one-star review of an everyday essential, written to `/output/entry.txt`
as `entry.txt` (UTF-8, no trailing newline, 1-160 characters).

## Run

```sh
OUTPUT_DIR=/tmp/o python3 main.py
```

Writes `$OUTPUT_DIR/entry.txt` (default `/output`), prints `LEN=<n>`, and exits non-zero
if the text is empty, whitespace-only, or longer than 160 characters.
