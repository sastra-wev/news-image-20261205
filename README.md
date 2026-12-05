# news-image-20261205

[![Competition](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/sastra-wev/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/sastra-wev/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

Entry for the make.fun competition **news-image-20261205** — "Sum up 5 December's
world news in one image".

## The image

A newspaper front page, "The World in a Day — Saturday, 5 December 2026",
summing up the day's world news:

- **Lead story:** India's central bank lifts its repo rate to 6% to fight
  inflation (Reserve Bank of India, +50 basis points).
- **Aid:** the UN appeals for $2.8bn to avert famine in the Horn of Africa.
- **Europe:** Germany summons Russia's envoy after a drone strike damaged
  its embassy in Kyiv.
- **India:** Parliament passes a bill reserving a third of seats for women.
- **Sport:** Gukesh draws Game 9 of the World Chess Championship; Sindarov
  keeps a two-point lead.
- **Also today:** a magnitude 5.5 quake in central Turkey, a cheetah giving
  birth to four cubs at Kuno, Vance's Iran outreach talks, and Kim ending his
  China visit.

## How it runs

`main.py` is Python 3.13 standard library only. It copies the pre-rendered
`entry.png` (1024×1024, under 1 MiB) to `$MAKEFUN_OUTPUT_DIR/entry.png`,
or `/output/entry.png` when that variable is unset, and verifies the copied
size matches. `draw.py` is the build-time Pillow script that rendered
`entry.png`; it is not used at run time.
