# The World on Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/icandoitone/makefun-news-image-20261203-01/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/icandoitone/makefun-news-image-20261203-01/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entry for the make.fun contest **news-image-20261203** — "Sum up 3 December's
world news in one image".

## The image

A newspaper front page that sums up Thursday 3 December 2026 in one picture:

- **Lead story — KIM IN BEIJING.** North Korean leader Kim Jong Un arrived in
  Beijing by armoured train for his first state visit to China in fifteen
  years, greeted by President Xi Jinping at the Great Hall of the People.
- **224 DEAD OFF MAURITANIA.** An overcrowded migrant boat carrying 395 people
  from Senegal to Spain's Canary Islands capsized off Nouadhibou, Mauritania;
  only 171 survived.
- **BUFFETT DIES AT 96.** Warren Buffett, the "Oracle of Omaha" who built
  Berkshire Hathaway over six decades, died peacefully; tributes poured in
  from around the world.
- **KYIV HIT, 24 KILLED.** Russian strikes across Ukraine killed 24 people and
  damaged the German embassy in Kyiv.
- **CALIFORNIA FLOODS.** A powerful winter storm brought life-threatening flash
  floods to Southern California, with a state of emergency in Los Angeles.
- **Ticker — EPSTEIN FILES BILL HEADS TO TRUMP.** The US Senate passed the bill
  forcing the release of more Epstein files, sending it to the President's desk.

## How it works

`main.py` (Python 3.13, standard library only) copies the bundled image
`entry.png` to `<output dir>/entry.png` — the output directory is
`MAKEFUN_OUTPUT_DIR` when set, otherwise `/output`. The program runs with no
network and writes the same bytes on every run. Before copying it checks the
image is a valid PNG within the competition limits (at most 1 MiB and
1024×1024 pixels).

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png (1024×1024, 427,954 bytes)
```

## License

MIT — see `LICENSE`.
