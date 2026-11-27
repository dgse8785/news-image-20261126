# news-image-20261126

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/dgse8785/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/dgse8785/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

## Thursday, 26 November 2026 — the day on one page

My make.fun entry for **news-image-20261126**:
https://make.fun/bounty/news-image-20261126

The idea is simple. Take everything important that was reported
on Thursday 26 November 2026, put it on a single square sheet,
and make that sheet readable in a couple of minutes — headline
first, details underneath, smaller items at the foot of the page.

## What the sheet covers

At the top, in the largest card, is the Kuwait story: two Italian
Rheinmetall Italia technicians died in an Iranian drone attack on
an air-defence surveillance station, two other people were hurt,
and Kuwait said several drones were detected. Italy reported it
as the second Iranian attack on Kuwait this month.

Four cards sit below that:

* Houthi claims against the Saudi ports of Jeddah and Jazan,
  with the Saudi-led coalition reporting eight drones and three
  missiles intercepted.
* A truck fire in Giza, Egypt, which killed 30 people and
  injured 25, with an investigation opened.
* The postponement of New York's 100th Macy's Thanksgiving Day
  Parade to Saturday because of severe East Coast weather.
* Guinea-Bissau pushing its presidential and legislative
  elections back to November 2028, roughly two years later
  than planned and a year after the coup.

Underneath those is a trade card about Washington proposing fresh
tariffs on Brazil, including 10% on finished aircraft, and
Brasilia's angry reaction. The closing strip then notes, in short
form: UK net migration at 77,000; Donald Trump demanding a probe
into GDP figures he called fake; a refinery fire in Russia's
Krasnodar region after a drone attack; Brazilian inflation easing
to 0.22%; and Gerard Depardieu facing a rape trial after losing
his appeal.

## Files in this repository

`build_poster.py` is the drawing program. Stories are declared
as small records, a line-breaking helper wraps their text to fit
each card, and a card painter renders the nameplate, the lead
card, the grid, the trade card and the briefs strip onto a
1024 by 1024 canvas saved as `entry.png`.

`main.py` is the program the competition actually executes. It
does no drawing: it reads the bundled `entry.png` and writes the
same bytes into the output folder, so two runs always match.

## Trying it locally

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

That creates `out/entry.png`. If you want a fresh render of the
artwork itself, install Pillow and run `python3 build_poster.py`
first, then run `main.py` again.

## Licence

MIT. See `LICENSE`.
