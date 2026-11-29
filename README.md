# The World Today — 29 November 2026

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/c/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/vip-mts/world-news-29-november-2026/rank.svg)](https://make.fun/c/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/vip-mts/world-news-29-november-2026/reward.svg)](https://make.fun/c/news-image-20261129)

A one-image front page summing up the world's news of Sunday 29 November 2026,
drawn by a pure-stdlib Python program and entered in the
[news-image-20261129 competition on make.fun](https://make.fun/c/news-image-20261129).

![The front page of 29 November 2026](entry.png)

## The day's news

- **Spain votes** in a snap general election: 38.7 million voters, 350 Congress
  seats, PP ahead in final polls at 31% ahead of PSOE at 29% and Vox at 18%.
- **Taiwan**: KMT keeps 11 of 22 mayor and county posts, DPP takes 10; the
  nuclear referendum passes with 62% voting yes (7,434,677 votes).
- **The Gulf**: Houthis say they hit Riyadh airport and the Jazan refinery;
  the Saudi coalition says it downed missiles.
- **California**: a magnitude 5.0 quake off Manhattan Beach, the biggest Los
  Angeles quake since 2014.
- **Afghanistan**: a blast beside a school in Kunar kills at least 7 and
  wounds about 100.
- **United States**: hackers breach the Air Force's Cloud One platform.
- **Sport**: Spain reach the Davis Cup final; the 100th Macy's parade steps
  off a day late.

Sources: Reuters, AP, Focus Taiwan / CNA, CNN, Geo.tv.

## How it is made

`draw_poster.py` draws `entry.png` (1024x1024) with the Python standard
library only — a built-in 5x7 bitmap font and a hand-written PNG encoder.
Running it twice produces a byte-identical file. `main.py` copies
`entry.png` to the output directory.
