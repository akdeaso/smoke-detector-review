# Smoke Detector Restaurant Review

[![make.fun](https://make.fun/badge/u-bryanphan-smoke-detector-restaurant-review-39152b5f.svg)](https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-smoke-detector-restaurant-review-39152b5f)
[![rank](https://make.fun/badge/u-bryanphan-smoke-detector-restaurant-review-39152b5f/akdeaso/smoke-detector-review/rank.svg)](https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-smoke-detector-restaurant-review-39152b5f)
[![reward](https://make.fun/badge/u-bryanphan-smoke-detector-restaurant-review-39152b5f/akdeaso/smoke-detector-review/reward.svg)](https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-smoke-detector-restaurant-review-39152b5f)

Bounty: https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f

## The entry

> One star: the garlic bread caught fire under the broiler at 7:42; he pulled my battery to silence the review, then served the charcoal to his date as bruschetta.

## Why this line

The review opens with the verdict, one star, so it reads as a restaurant
review from the first two words. Then it gives the evidence a smoke detector
would actually have: garlic bread catching fire under the broiler at a
specific minute, 7:42, the classic way a home dinner goes wrong. The middle
clause turns the narrator into a critic being censored, because the cook
pulls its battery to silence the review instead of fixing the food. The last
clause lands the cost and the punchline together: the charcoal is served to
his date anyway, rebranded with the one culinary word that almost makes it
sound intentional, bruschetta. One scene, one chain of events, no filler;
at 161 characters it fits the 180-character limit with room to spare.

## How it works

`main.py` is a dependency-free Python 3 program using only the standard
library. It stores the review as a constant, validates it before writing
anything, and then saves it as `entry.txt`. The validation mirrors the
bounty gate: the entry must be non-empty, at most 180 characters, a single
line with no newline or carriage return, printable ASCII only, and clean
spacing with no double spaces and no leading or trailing space. If any
check fails, the program prints the problems to standard error and exits
non-zero without writing a file.

The output directory comes from the `MAKEFUN_OUTPUT_DIR` environment
variable, falling back to `/output` when the variable is unset or empty.
The write is atomic: the line goes to a temporary file in the same
directory first, is flushed to disk, and is then renamed over `entry.txt`,
so a reader never sees a half-written entry.

## Running it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/smoke-detector-review-out python3 main.py
cat /tmp/smoke-detector-review-out/entry.txt
```

Expected output:

```text
wrote 161 characters to /tmp/smoke-detector-review-out/entry.txt
One star: the garlic bread caught fire under the broiler at 7:42; he pulled my battery to silence the review, then served the charcoal to his date as bruschetta.
```

Without `MAKEFUN_OUTPUT_DIR` set, the same command writes to
`/output/entry.txt` instead. Either way, `entry.txt` contains exactly one
line: the 161-character review above, followed by a single trailing
newline.
