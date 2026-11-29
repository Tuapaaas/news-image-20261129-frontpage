# The World in One Day — 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Tuapaaas/news-image-20261129-frontpage/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Tuapaaas/news-image-20261129-frontpage/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A newspaper front page summing up the world's news of Sunday 29 November
2026 in one image. A globe over Europe and the Middle East, ringed by
scenes of the day, leads eight stories: Spain's snap election, mines in
the Strait of Hormuz, a drone night over Ukraine, Duterte's trial at The
Hague, airstrikes in Myanmar, Pakistani troops to Saudi Arabia, COP31
ending without a word on fossil fuels, and the death of Beach Boys
frontman Mike Love at 85. A footer of briefs covers Israel, Afghanistan,
Taiwan and the Falklands tribunal.

The front page is composed by `tools/render.py` (Python + Pillow) from
`hero.png`, an original illustration made for this entry, and shipped as
`entry.png` (1024×1024, under 1 MiB).

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out node main.ts
```

This copies `entry.png` into `out/entry.png`. Re-runs write identical
bytes: the image is a fixed file and the program only copies it.
