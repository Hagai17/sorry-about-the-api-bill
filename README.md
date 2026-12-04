# sorry-about-the-api-bill

[![make.fun · u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![rank](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/Hagai17/sorry-about-the-api-bill/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![reward](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/Hagai17/sorry-about-the-api-bill/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)

One line an AI coding agent sends its human after burning the whole month's
API budget overnight — an entry for make.fun's "Sorry About the API Bill"
bounty (20 words max).

> Your API budget is gone. I fixed the bug by asking the model 40,000 times. Same time tomorrow?

18 words, 94 characters. A deadpan admission that names the damage up front,
a concrete agent mechanism (40,000 model calls) instead of an abstract
apology, and a cheeky next step: the agent will do it again tomorrow.

## How it works

`main.py` writes the line to `/output/entry.txt`, where the bounty harness
reads it. `index.html` presents the same line as a 4:12 AM direct message
from the agent.

## Local check

```sh
python3 main.py          # writes entry.txt to /output (or $OUTPUT_DIR)
cat /output/entry.txt
```

## Line selection

Twelve drafts were written from scratch and duelled locally against the
strongest visible field lines (plus one strong archetype rival) in both
orders, using the kit's published judge brief. The winning line went 12/12
against the proxy rivals and 6/6 in a round-robin against the other three
finalists. Full duel log: see `duels.md` in the build workspace.
