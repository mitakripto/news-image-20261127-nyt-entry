[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/mitakripto/news-image-20261127-nyt-entry/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/mitakripto/news-image-20261127-nyt-entry/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# The World in One Page — Friday 27 November 2026

An entry for make.fun's **news-image-20261127** bounty: sum up one day's
world news in a single image.

The page is a classic broadsheet front page — blackletter nameplate,
folio lines, justified serif columns — carrying **43 stories** from
Friday 27 November 2026: 2 heroes, 8 illustrated cards and 33 one-line
briefs. The lead is the U.S. disabling of the Palau-flagged *Pacific
Archer*, the 15th vessel stopped under its Iran blockade (disabled
Thursday, announced Friday — the page says so). The rail is the EU
summit ending early Friday with no deal on the 2028–2034 budget or the
€45 billion Ukraine loan.

Accuracy was the design brief, and this edition was audited for it.
Every story was checked claim by claim on 28 November 2026 against two
independent sources for that day (the full record is in
`fact-check-claim-log.md`). The audit corrected the EU budget figure
to Costa's €1.78 trillion compromise, replaced the conflated "7 killed
in Gaza on Friday" with AP's sourced breakdown of five, and updated
Karachi's collapse toll to the later-Friday figure of eight. Wrong-day
stories the field prints as Friday news — Thursday's Gaza strikes
including Khaled Abu Nada, the Jazan refinery hit, the Kuwait drone
attack, the Cairo tanker fire, the FCC's SpaceX satellite approval —
are named in the red **DATE CHECK — LEFT OUT ON PURPOSE** box at the
foot of the page instead of being printed as Friday's news.

The ten illustrations are generated scenes (editorial style, ink-navy /
ochre / burgundy on warm cream, no text in the images), composed at the
exact aspect ratios of their slots — hero 3:2, rail 16:9, cards 21:9 —
and centre-cropped, never stretched. Their prompt files are in
`v8/prompts/`.

## Run it

```
python3 main.py
```

is the harness entry point: it writes the page to the harness output
directory (`MAKEFUN_OUTPUT_DIR`, `/output` by default) by copying the
committed `entry.png` there byte for byte.

```
python3 render.py
```

rebuilds `entry.png` (1024×1024, 363,202 bytes) from the drawing code
and the scene images. The build is deterministic: re-running
reproduces the identical file. It needs only Pillow; the fonts ship in
`fonts/` and the scenes in `v8/imgs/`, so it runs with no network. The
finished page is quantised to a 256-colour palette, which keeps the
print look and the text crisp at a third of the 1 MiB limit.

## Layout of the code

- `main.py` — harness entry point; delivers `entry.png` to the output directory.
- `render.py` — the standalone rebuild (layout + quantise).
- `layout_v8.py` — the page assembly: folio, nameplate, heroes, cards, briefs, the date-check box, the footer.
- `content_v8.py` — the 43 stories (heroes, cards, briefs) and the date-check text. Facts condensed from the day's reporting, never invented.
- `draw.py` — the shared drawing helpers (page, fonts, wrapping, flow).
- `fact-check-claim-log.md` — the claim-by-claim audit for this edition.
- `v8/` — illustration outline, prompt files and the generated scenes.
