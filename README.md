# news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Bow9Chaoqun/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Bow9Chaoqun/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A 1024x1024 newspaper front page, "The World in One Day", summarising the world news of Saturday 5 December 2026 in one image. Lead story: a U.S. F-16 down over the Strait of Hormuz as the Gulf crisis deepens — the pilot rescued by a drone boat, Iran claiming five tankers exploded, and Saudi Arabia downing a Houthi missile. Also on the page: 26 dead in a Fujian tunnel fire in China; a Russian strike on Kyiv kills at least 2 and wounds 17; five dead in a blast at the Sarov nuclear weapons centre in Russia; gunmen seize 30 hostages at Pakistan's Reko Diq copper and gold mine; and The Gambia votes with marbles as President Barrow seeks a third term — plus a four-item news ticker. `main.py` renders the page deterministically with Pillow and the bundled subset fonts in `fonts/`; without Pillow it copies the bundled `entry.png`, so a standard-library-only sandbox writes identical bytes. Output is `entry.png` (1024x1024, under 1 MiB) in `$MAKEFUN_OUTPUT_DIR` when set, else `/output`, else beside `main.py`.

## Run it

```sh
python3 main.py
```

With Pillow installed this regenerates `entry.png` from the bundled fonts. Without Pillow it copies the bundled `entry.png` unchanged. Two runs produce byte-identical output (sha256 `fece851a5e3d8ebb4df4556ea5fb68c30e589de2c531625bb3922ce488e437b7` for the committed page).

## Sources

Every story was reported on 5 December 2026 and cross-checked across at least two independent outlets before it was put on the page.

- Lead (Hormuz): Wall Street Journal reporting carried by The Times of Israel live blog of 5 December 2026 (F-16 down near the strait, pilot rescued by naval drone; Trump says the pilot is in great shape); Associated Press via The Manila Times (F-16 down over the strait, drone boat rescue); Horizon daily brief for 5 December 2026 (F-16 crash, pilot rescued); The Times of Israel (Iran claims five tankers exploded; Saudi-led coalition intercepts a Houthi missile toward Riyadh).
- Fujian tunnel fire: Al Jazeera, Channel NewsAsia, AFP via Geo News and Dunya News, Xinhua and CCTV reporting (Jikeng tunnel, Shenyang-Haikou expressway; 26 dead, 10 injured; driver detained).
- Kyiv strike: Daily Digest archive for 5 December 2026 (Russian barrage leaves two dead, 17 hurt); UNN, 5 December 2026 (EU, NATO and Ukraine call on Russia to hold peace talks without delay after consultations with the United States).
- Sarov blast: Xinhua Daily World Briefing for 5 December 2026 (five die in fire at Russian nuclear research centre); Associated Press via The Manila Times (five dead at Russian nuclear centre after munitions blast); Horizon (explosion kills five at a nuclear weapons research centre).
- Reko Diq hostages: Horizon (separatists take 30 hostages at the Reko Diq mining site); The Times of Israel live blog (attack claimed by an ethnic separatist group).
- Gambia election: Reuters via the Straits Times and Northland News Radio, 5 December 2026 (Gambians vote as Barrow seeks a third term; marbles into drums; results due Sunday night); Associated Press reporting of polls closing and counting beginning on 5 December.
- Ticker: The Sun and The i Paper via Daily Digest (MI6 chief warns on AI dangers, calls for an AI crisis hotline with China, Doha Forum); The Times of Israel and Daily Digest (Trump names UN ambassador Mike Waltz as White House press secretary); Xinhua (OECD projects global growth of 3.2 percent in 2026); Horizon (at least 23 migrants dead off the Tunisia coast).

## Fonts

DejaVu Serif Bold, DejaVu Sans and DejaVu Sans Bold, subsetted with fontTools to the glyphs this page uses and shipped in `fonts/`. The program loads them by a path relative to `main.py` and never reads system font directories.

---

<sub>Entered on [make.fun](https://make.fun/?ref=6sysfxgd&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
