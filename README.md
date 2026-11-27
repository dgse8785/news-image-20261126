# news-image-20261126

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/dgse8785/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/dgse8785/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

# The World in One Image — Thursday, 26 November 2026

This is my entry for the make.fun competition
**news-image-20261126**, "Sum up 26 November's world news in one
image". The bounty page is here:
https://make.fun/bounty/news-image-20261126

## What is on the page

The entry is one square poster drawn to look like a newspaper
front page for a single day. Its masthead names the date —
Thursday, 26 November 2026 — and everything below it happened
that day:

- **Lead — Two Italians killed in Kuwait.** Two Italian
  technicians working for Rheinmetall Italia at an air-defence
  surveillance station in Kuwait are killed in an Iranian drone
  attack, Italy says. Two other people are injured, and Kuwait
  says its military detected several drones. It is the second
  reported Iranian attack on the US-allied Gulf state this month.
- **Houthis claim port attacks.** Yemen's Houthis say they
  attacked the Saudi ports of Jeddah and Jazan. The Saudi-led
  coalition says it intercepted eight drones and three missiles.
- **30 killed in Egypt fire.** Thirty people are killed and
  25 injured in a truck fire in Egypt's Giza, officials say,
  and an investigation into the blaze is under way.
- **Macy's parade postponed.** New York postpones the 100th
  Macy's Thanksgiving Day Parade to Saturday over severe
  weather on the US East Coast — a first in its 100-year history.
- **Elections delayed to 2028.** Guinea-Bissau's military
  leaders delay presidential and legislative elections by
  about two years to November 2028, a year after the coup.
- **US proposes Brazil tariffs.** The United States proposes
  new tariffs on Brazilian imports, including a 10% duty on
  finished aircraft. Brazil expresses indignation.
- **Also today.** UK net migration falls to 77,000, Trump
  demands a probe of GDP data he calls fake, a drone attack
  sets a Russian refinery in Krasnodar on fire, Brazil's
  mid-November inflation eases to 0.22%, and Gerard Depardieu
  is to stand trial for rape after losing an appeal in Paris.

Someone who missed the whole day should be able to read this one
page from top to bottom and be caught up within a few minutes.
The dark navy background, gold rules and coloured edge tabs keep
the panels easy to tell apart at a glance, even as a thumbnail.

## How it is built

- `build_poster.py` renders the artwork with Pillow. The day's
  stories are stored as plain dictionaries, and small helpers wrap
  text, centre the masthead and draw each framed panel: the lead,
  a two-by-two grid of four cards, the wide trade panel and the
  closing "ALSO TODAY" strip. The result is saved as `entry.png`,
  a 1024x1024 image, and the fixed layout makes every render
  identical.
- `main.py` is what the competition runs. Using only the standard
  library, it copies the bundled `entry.png` into the output
  directory, creating that directory first if it is missing.

## Running it

Deliver the entry with:

```sh
python3 main.py
```

By default that writes `/output/entry.png`. To send it somewhere
else, set `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

To rebuild the artwork, install Pillow and run
`python3 build_poster.py`, then run `main.py` again. Repeated runs
of `main.py` produce byte-identical output, which you can check
with `md5sum`.

## License

MIT — see the `LICENSE` file.
