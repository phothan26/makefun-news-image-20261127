# makefun-news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/phothan26/makefun-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/phothan26/makefun-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

One image summing up Friday 27 November 2026 in six stories, chosen to dodge the day's most-covered headlines (Kuwait, Gaza, Thanksgiving, Black Friday, Ukraine, the EU budget, Hormuz, Ebola, New Zealand's hung parliament): ESA confirms BepiColombo is safe in Mercury orbit after a software glitch cut its thruster burn to 28 of 37 minutes, leaving it in a wider orbit than planned; satellite data in Science Advances shows Lagos sinking 5mm a year and Alexandria 6mm, putting 7 million people and $180bn of assets at flood risk by 2050; a Mombasa court convicts cult leader Paul Mackenzie of the manslaughter of 123 followers who fasted to death in Shakahola forest, on top of a 200-year sentence for murdering 191, mostly children; the Global Canopy Atlas assembles 3,458 airborne laser surveys across 56 countries into the largest 3D map of the world's forests ever made; Seoul repatriates six North Korean fishermen found adrift near Ulleung Island, while a seventh chooses to stay; and Arsenal part ways with head coach Renée Slegers by mutual consent, 18 months after she won the Women's Champions League.

The image is a navy broadsheet front page, drawn flat with PIL: a dark lead panel for BepiColombo, three text cards with small illustrations, and two wide illustrated cards. It ships as `entry.png.b64` (the PNG base64-encoded so it travels as plain text); `main.ts` decodes it, checks the PNG signature and IHDR dimensions (1024×1024), writes `/output/entry.png`, then verifies the copy byte for byte.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=t7e39kme&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
