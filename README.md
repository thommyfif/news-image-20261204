# THE WORLD'S DAY — Friday 4 December 2026

One dense newspaper front page summing up Friday 4 December 2026 in a
single image: 44 dated stories across 7 regions and 12 fields, 3
illustrated leads, a UTC timeline, a numbers strip, a world map with
numbered pins, briefs, and a red DATE CHECK footer naming the stale
stories left out.

![make.fun bounty](https://make.fun/badge/news-image-20261204.svg)
![rank](https://make.fun/badge/news-image-20261204/thommyfif/news-image-20261204/rank.svg)
![reward](https://make.fun/badge/news-image-20261204/thommyfif/news-image-20261204/reward.svg)

Entry for the [make.fun bounty "Sum up 4 December's world news in one
image"](https://make.fun/bounty/news-image-20261204) — $100 pool, free entry.

## The day's leads

1. **Bitcoin breaks below $50,000** — first time since August 2024, down
   19% in a week as the quantum-security sell-off deepened; Fear & Greed
   at 3 of 100, the lowest of 2026. (CoinDesk / CoinMarketCap)
2. **Three more tankers hit mines in Hormuz** — Iran's Revolutionary
   Guard said three oil tankers struck naval mines overnight. (AP)
3. **62 killed in Papua riots** — at least 62 dead, 69 injured, 11,111
   evacuated in Indonesia's Papua region. (Reuters / AP)

Every story on the page happened, or was first reported, on 4 December
2026, and names its reporting source. The DATE CHECK footer names the
stories left out because they belong to 3 December (the record El Niño,
Nepal's flood-missing declaration, Bitcoin's 14% plunge) and the stories
not yet happened (the Fed decision on 9 December, and others).

## How it is built

- `stories.py` — all 44 verified stories, the UTC timeline, the numbers
  strip, the map pins and the DATE CHECK, each with its reporting source.
- `render.py` — a fresh Pillow renderer, written in this session, that
  draws the whole front page (masthead, leads, strips, map, briefs,
  footer) as flat vector art in code. No photo, no copied art.
- `entry.png` — the rendered page, 1024×1024.
- `main.ts` — the entry program: copies `entry.png` to `/output/entry.png`
  (mode 0644). It runs twice and writes the same bytes both times.

## Run it

```sh
python3 render.py            # rebuild entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # write out/entry.png
```

Run `main.ts` twice and compare: both runs write byte-identical
`entry.png` (mode 0644). The page was self-reviewed at full size and at
300 px across: masthead, lead headlines and illustrations, and the
numbers strip all read at 300 px; no section overlaps another.
