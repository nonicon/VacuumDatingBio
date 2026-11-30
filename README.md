# VacuumDatingBio

[![make.fun · u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b](https://make.fun/badge/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b.svg)](https://make.fun/bounty/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b)
[![rank](https://make.fun/badge/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/nonicon/VacuumDatingBio/rank.svg)](https://make.fun/bounty/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b)
[![reward](https://make.fun/badge/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/nonicon/VacuumDatingBio/reward.svg)](https://make.fun/bounty/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b)

The funniest dating-app bio a robot vacuum cleaner could post about itself —
an entry for the [Funniest Robot Vacuum Dating Bio](https://make.fun/c/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b)
competition on make.fun.

## The entry

> Let's skip the small talk. You drop the Cheez-Its, I make a frantic
> two-hour zigzag toward them, and we end up spooning in the charging dock.

## How it works

`main.py` writes that single line to `/output/entry.txt`. The program takes
an optional output path as its first argument (handy for local testing);
with no argument it writes to `/output/entry.txt`, exactly where the
competition gate reads it. Before writing, it validates the entry against
the gate: one line, non-blank, no more than 160 characters.

## Run it

```sh
python3 main.py                 # writes /output/entry.txt
python3 main.py /tmp/entry.txt  # local test run
```

## License

MIT — see [LICENSE](LICENSE).
