# news-image-20261128 — "THE WORLD IN ONE PAGE"

[![news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/Ysf30/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard)
[![reward](https://make.fun/badge/news-image-20261128/Ysf30/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

Sum up Saturday 28 November 2026's world news in one image.

## The image

A single-page newspaper front page, 1024×1024, drawn with Pillow and
DejaVu fonts (`build_image.py` → `entry.png`):

- **Masthead:** THE WORLD IN ONE PAGE — Saturday 28 November 2026
- **Lead 1:** The Gulf blockade at sea — US forces disable the
  Pacific Archer in the Gulf of Oman after it tried to breach the
  blockade of Iranian ports; Iran's claims about a downed drone and
  a strike on the USS Abraham Lincoln are denied.
- **Lead 2:** The drone war — Russia says it downed 1,246 Ukrainian
  drones overnight, a near-record claim; at least nine killed in
  Ukraine; Kyiv proposes a Black Sea ceasefire.
- **24 more stories** in a four-column grid: the blast beside a school
  in Kunar (10 killed, ~110 hurt), Myanmar airstrikes on a wedding
  venue (~20 killed) and a village school (30 killed), the Israeli
  strike that killed two MSF guards in Gaza City, Taiwan's KMT
  holding Taipei as the ruling DPP gains seats, Spain's snap election
  on Sunday, Labor losing Victoria after 12 years, Germany's record
  €556bn budget, UK energy bills rising 26% in January, the biggest
  US bank failure in two years (United Fidelity), the reported hack of
  the US Air Force's Cloud One platform, Kenyan cult leader Mackenzie
  convicted over 123 more deaths, eight killed in a Peruvian military
  helicopter crash, two migrants dead and 41 rescued off Gavdos,
  violent protests in Tirana, Canada's top court largely upholding
  Quebec's Bill 21, EU leaders failing to agree the 2028–2034 budget,
  the tribunal rejecting Argentina's bid to halt Falklands oil
  drilling, Netanyahu offering Eisenkot a rotating premiership,
  Uganda starting Africa's first mRNA Ebola vaccine trial, OpenAI
  countersuing Apple, Wall Street rebounding (S&P 500 +1.6%),
  Denisovan remains found in southern China, Italy saying an
  Iranian-made drone killed two Italians in Kuwait, and Estonia
  closing its border with Russia on 1 December — plus a ticker of
  Russell's Qatar GP pole, Malinin's skating world record, Brentford
  thrashing Manchester United 4-0, WWE star Bronson Reed's death at
  38, the Macy's parade held after its first-ever postponement, and
  Norse Atlantic filing for bankruptcy.

## How it runs

`main.py` (Python 3.13, standard library only, no network) copies
`entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` after validating the
PNG magic bytes, the 1024×1024 dimensions and the 1 MiB size cap,
then reads the copy back and checks its SHA-256. Both runs write
byte-identical output.

## Build

```sh
python3 build_image.py        # renders entry.png (deterministic)
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

All stories were first reported on Saturday 28 November 2026
(researched live from Reuters / AP / AFP wires via the day's
digests). Sources: Reuters · AP · AFP · BBC.

## Verification

- `build_image.py` run twice: identical md5 both times
  (`7fcfcd8586c462f987ce54d871445dc2`), 142,904 bytes, 1024×1024.
- `main.py` run twice to separate output dirs: byte-identical
  copies, SHA-256 read-back check passes.
- No tile overflow reported by the build script; image inspected
  in full — masthead, date, both leads, all 24 tiles and the
  two-line ticker are legible, with no clipping.
