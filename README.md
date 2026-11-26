# 25 Nov 2026 World News in One Image — v5

[![make.fun](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/yiw8551/news-image-20261125-v5/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/yiw8551/news-image-20261125-v5/reward.svg)](https://make.fun/bounty/news-image-20261125)

My entry for the make.fun bounty
[Sum up 25 November's world news in one image](https://make.fun/bounty/news-image-20261125):
a Python program that ships the day's news as one 1024x1024 image.

## What it is

Wednesday 25 November 2026, summed up in a single square image: **47 stories
across 10 regions**, all events that happened or were first reported on that
day in any timezone, each with its source, a 25 Nov date tag and a how-sure
label (CONFIRMED or REPORTED).

- The lead story is the US tariff announcement on 14 economies, with a
  "WHY IT MATTERS" line: nothing is in force yet, but the world's biggest
  markets now face new US duties.
- Six featured stories get drawn scenes: Pakistan's first astronaut docking
  at China's Tiangong station, the Cairo tanker fire, the Kospi crash, the
  UK energy price cap, the flooded Java gold mine, and the Dow holding
  above 50,000.
- Five more drawn scenes cover the Thanksgiving storms, the FCC's SpaceX
  satellite decision, Senegal's Africa Cup title, the Red Sea strikes, and
  the probe into Politburo member Chen Jining — 12 drawn scenes in total.
- A UTC timeline strip (Shenzhou-24 launch and docking, the Ramaphosa court
  win, US Q3 GDP, the Dow close) and a small world map with dots marking
  where each region's news happened.
- The remaining 40 stories run in two columns grouped by region: North
  America, Latin America, Europe, Russia/Ukraine, Middle East, Africa,
  Asia, Oceania, Markets, Global.

## Files

- `main.py` — standard-library-only program. It copies the pre-rendered
  `entry.png` sitting beside it to the output location (`argv[1]`, else
  `MAKEFUN_OUTPUT_DIR`, else `/output`, else `./output`).
- `entry.png` — the rendered image, 1024x1024, 43,715 bytes (under the
  competition's 1 MiB and 1024x1024 caps). Drawn with pure-stdlib Python
  (a 5x7 bitmap font, primitive shapes, and a hand-rolled PNG encoder);
  running the renderer twice produces byte-identical output, and running
  `main.py` twice writes byte-identical files.

## License

MIT. See `LICENSE`.
