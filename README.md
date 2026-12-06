# Saturday 5 December 2026: 32 dated, sourced stories, 6 continents, 13 drawn scenes, map, date check

[![news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/akbare12/news05-v2-b465/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/akbare12/news05-v2-b465/reward.svg)](https://make.fun/bounty/news-image-20261205)

A 1024x1024 news poster for Saturday 5 December 2026: a hero trio (the
execution of Nidal Hasan at 19:17 UTC, the end of the Reko Diq siege, and
the overnight strikes on Ukraine), ten further cards, and an ALSO panel
numbering stories 14 to 32, for 32 dated, sourced stories across
6 continents. Thirteen scenes are drawn in code, a world map carries pins
for stories 1-13, a KPI strip summarises the day's key numbers, and a
date check lists the 4 December items deliberately left out.

`gen.py` renders `entry.png` at build time with Pillow. `main.py` uses
only the Python standard library and copies `entry.png` into
`MAKEFUN_OUTPUT_DIR` (and into its `out/` subfolder as a fallback).
