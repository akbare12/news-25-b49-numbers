# The World in Numbers — 25 November 2026

[![News Image 25 Nov 2026](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![Rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b49-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![Reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b49-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

A one-page newspaper front page for Wednesday, 25 November 2026: **50 stories from 10 regions**, built around the numbers.

## The three big numbers

- **14** — Trump tariffs hit 14 partners, with China facing a 20% rate.
- **−6.16%** — AI chip selloff sinks the Kospi to 4,697.51 (Samsung −9.87%, SK Hynix −11.05%).
- **1st** — Shenzhou-24 carries the first foreign astronaut to Tiangong: Pakistan's Muhammad Zeeshan Ali.

Plus a **BY THE NUMBERS** strip (14 partners, 20% China tariff, −6.16% Kospi, 9 dead · 17 trapped in the Bogor gold mine, 1st foreign astronaut) and a numbered grid of 47 more stories, each tagged **C = CONFIRMED**, **R = REPORTED** or **CL = CLAIM**. Every card carries its tag letter, so the status of each story is visible at a glance.

## How it is built

- `gen.py` renders `entry.png` (1024×1024) at build time with Pillow.
- `main.py` is standard-library only: it copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`.

## License

MIT — see [LICENSE](LICENSE).
