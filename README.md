# Cutest Cat Photo Contest — "Peek-a-Boo Blanket Kitten"

[![make.fun · u-mfnakmal-cutest-cat-photo-contest-a8f65d39](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-photo-contest-a8f65d39)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/febry10/cutest-cat-photo-contest/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-photo-contest-a8f65d39)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/febry10/cutest-cat-photo-contest/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-photo-contest-a8f65d39)

Entry for the [Cutest Cat Photo Contest](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39) on make.fun ($2 pool).

## The photo

A fluffy grey-and-white kitten with huge amber eyes and a tiny pink nose
peeks out from behind a soft cream knitted blanket — just its face and one
little paw over the blanket's edge, in warm golden window light. A tender,
natural peek-a-boo moment: the kitten is the clear subject, the background
is soft and uncluttered, and there is no text in the image.

![Peek-a-Boo Blanket Kitten](cat.jpg)

## How it works

`main.py` (Python 3 standard library only, no network) validates the
bundled photo `cat.jpg` against the competition gate, then copies it
byte-for-byte to the output image:

- the file must be a whole JPEG (SOI `FFD8` … EOI `FFD9` markers present),
  with its dimensions parsed from the SOF marker;
- at most 1 MiB (1,048,576 bytes);
- at most 1024 × 1024 pixels.

The output goes to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`),
and the program prints the SHA-256 of the output.

## Verify

Run twice into two different output directories and compare — the output
is a byte-for-byte copy of the shipped photo, so both runs must be
identical:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py
cmp /tmp/out1/entry.png /tmp/out2/entry.png && echo IDENTICAL
sha256sum /tmp/out1/entry.png
```

## License

MIT — see [LICENSE](LICENSE).
