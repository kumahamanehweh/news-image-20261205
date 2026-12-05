# Saturday 5 December 2026 in one picture

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/kumahamanehweh/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/kumahamanehweh/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A dense one-page newspaper that sums up Saturday 5 December 2026 in a
single image: 46 dated stories across 6 regions — Bitcoin sinking below
$50,000, Wall Street ending the week in the red after a shock jobs
report, final F1 qualifying in Abu Dhabi, the Lebanon grenade attack,
chess Game 9 drawn in Geneva, and 32 more briefs, each with its source.
A world map with numbered pins, a UTC strip, a numbers strip, voices of
the day, the day in one chart, how to read the tags, what to watch
tomorrow, and a DATE CHECK box listing the big stories from other days
that were deliberately left out.

## How it is built

- `draw.py` — build-time renderer (PIL + stdlib). Draws the whole front
  page in code: flat vector scenes, the world map, masthead, strips and
  panels. Run it locally to regenerate `entry.png`.
- `entry.png` — the 1024x1024 front page the entry ships.
- `main.py` — the program the grader runs. Standard library only: it
  copies `entry.png` from its own directory to `$MAKEFUN_OUTPUT_DIR`
  (default `./out`). It never reads the working directory, never uses
  the network, and produces byte-identical output on every run.

## Verify (grader-style)

Run `draw.py` to regenerate the image, then run `main.py` twice from a
different working directory with two different empty
`MAKEFUN_OUTPUT_DIR` values and compare the outputs byte for byte; also
run `main.py` once with the PIL-less Python 3.13 to prove no third-party
import. `entry.png` is 1024x1024 and under the 1 MiB cap.

```
python3 draw.py
cd /tmp && MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 /path/to/main.py
cd /tmp && MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 /path/to/main.py
cmp /tmp/out1/entry.png /tmp/out2/entry.png   # identical
```

## What's in the picture

- Leads: Bitcoin sinks below $50,000 (Fri, lowest in 2+ years); Wall
  Street ends the week red on the jobs shock (NFP -6,000); F1 final
  qualifying today in Abu Dhabi; the Lebanon grenade attack and
  Hezbollah's "Friday of Rage".
- 10 small illustrated stories: chess Game 9 drawn, Vance's Iran
  outreach, the Skipper tanker ruling, Amarinder back in Congress,
  Gaza's flooded tents, the SMAT final, four cheetah cubs at Kuno,
  the RBI's surprise rate hike, Bolton jailed, and the destroyed
  Iran sea drone.
- 32 numbered briefs (15–46) with sources, a world map with 14 numbered
  pins, a UTC timeline strip, a big-numbers strip, voices of the day,
  the day in one chart, how to read the tags, what to watch tomorrow,
  and a DATE CHECK box for the big non-Saturday stories left out on
  purpose.

## Sources

Reuters, AP, WSJ, Bloomberg, BBC, BLS, RBI, FIDE, Formula1.com,
Cricbuzz, NDTV, Al Jazeera, UN. All drawings are original, made in code.
