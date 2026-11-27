# The World in One Page — 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/c/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/androyesfernandez/news-image-20261126-r2/rank.svg)](https://make.fun/c/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/androyesfernandez/news-image-20261126-r2/reward.svg)](https://make.fun/c/news-image-20261126)

Sum up 26 November 2026's world news in one image: a 1024×1024 broadsheet
poster with 46 stories across 8 regions and 13 illustrated scenes.

The front page leads with the Kuwait drone strike that killed two Italians,
the US tariff plan for 14 partners (chart: China up to 40%, Vietnam 35%,
Japan 15%, EU 15%), and the Thanksgiving storms that cut power to 800,000+
and postponed the Macy's parade. The grid adds Jazan, Kyiv, Cairo, the ECB,
the FCC's million-satellite approval, DR Congo Ebola, Kim Jong Un, Gaza,
Ibiza and Bangkok. A UTC timeline, six big numbers, a dotted world map with
numbered pins, a DATE CHECK box naming the stories that are *not* 26
November, and 33 one-line briefs complete the page. Every card is dated
against wire reports of 26 November 2026 (UTC).

## How it runs

`main.py` (Python 3.13, standard library only) copies the pre-rendered
`entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`).
It runs twice with byte-identical output, no network.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
