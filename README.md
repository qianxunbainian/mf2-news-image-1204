# mf2-news-image-1204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/qianxunbainian/mf2-news-image-1204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/qianxunbainian/mf2-news-image-1204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A broadsheet front page in one image that sums up the world news of Friday 4 December 2026. The lead story is the blast at Russia's Sarov nuclear arms research centre that killed five; around it, the row over the 'fake' Macron–Burnham call transcript, Kim Jong-un's state visit to Beijing, Edmundo González's return to Venezuela after two years in exile, Eisenkot closing in on forming Israel's next government, the UN warning that the strongest El Niño on record will persist, and the US economy shedding 6,000 jobs in November. The repository ships the finished page as `entry.png` (a JPEG under the cap of 1 MiB at 1024x1024); `main.py`, written in Python 3 with the standard library only, copies it byte for byte to the output directory, re-checks the gate's size limits, and verifies the copy's sha256.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=nypxb97t&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
