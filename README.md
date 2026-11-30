# Sum up 29 November's world news in one image

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/816624/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/816624/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Entry for the make.fun bounty
[Sum up 29 November's world news in one image](https://make.fun/bounty/news-image-20261129)
($100, 50 places paid; ends 1 December 2026, 00:00 UTC).

## What this is

A program that writes one image summarising the world's news of
Sunday 29 November 2026 to `/output/entry.png`. The image is a
newspaper front page: Spain's right wins the election (lead), two
more tankers hit mines in the Strait of Hormuz, Pakistan sends troops
to Saudi Arabia, Netanyahu's rotation offer, Zelenskyy's ceasefire
offer, Trump's tariff plan, plus an ALSO TODAY strip. Every item was
checked against news published on 29 November 2026 (see
`NEWS-LIST.md` in the build folder); nothing is invented and no
event from after 29 November is used.

## How it works

`main.py` decodes the finished image stored as `entry.png.b64`
(base64 of the PNG) and writes it to `entry.png` inside the output
directory (`$MAKEFUN_OUTPUT_DIR` when set, otherwise `/output`).
Standard library only, no network, byte-identical output on every
run.

## Run it

```sh
python3 main.py
# writes /output/entry.png (1024x1024 PNG, 153,009 bytes)
```

The image itself was drawn with Pillow from the verified news list by
the build script `draw29.py` (kept in the build folder, not in this
repository).
