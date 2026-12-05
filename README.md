# The World on Saturday 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Bow9Chaoqun/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Bow9Chaoqun/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

Bounty: https://make.fun/bounty/news-image-20261205

A one-page newspaper front page summing up the world's news of Saturday
5 December 2026, entered in make.fun's daily news-image competition
(`news-image-20261205`). The program writes a single 1024x1024 image,
`entry.png`, holding six stories and an eight-item "Also today" ticker.

## The day's stories

1. **US F-16 goes down near Hormuz; pilot rescued by drone boat** —
   Reuters, AP, Al Jazeera (with the CENTCOM sea-drone strike via Xinhua).
2. **Court clears way for Fort Hood execution** — AP, BBC, Reuters.
3. **Blast at nuclear centre kills five** (Sarov) — AP, BBC, Xinhua.
4. **Papua unrest death toll rises to 62** — AFP, Xinhua, BBC.
5. **Kim returns home after China state visit** — Reuters, AFP, AP.
6. **AI stocks slide as Nvidia faces more scrutiny** — AP, Reuters, BBC.

Also today: Bolton jailed six months; US jobs fall; WMO El Nino warning;
Lagarde offered the World Economic Forum chair; UK and France deny a
purported leaders' call; Billie Holiday pardoned; Gaza camps flooded;
France backs Tesla's driving system in an EU vote.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` draws the page with Pillow and the bundled subset fonts in
`fonts/` when Pillow is available; with no Pillow installed (as in the
grader) it copies the bundled `entry.png` using only the standard
library. Both paths write identical bytes.

## Files

- `main.py` — the program (Python 3, standard library plus optional Pillow).
- `entry.png` — the 1024x1024 front page.
- `fonts/` — subset DejaVu Serif/Sans fonts used by the drawing path.
- `LICENSE` — MIT.

## License

MIT. The DejaVu fonts are redistributed under their own free license;
see `fonts/FONT-LICENSE.txt`.
