#!/usr/bin/env python3
"""Draw the 28 November 2026 front page: "THE WORLD IN ONE PAGE".

One 1024x1024 newspaper-style PNG, drawn with Pillow and the DejaVu
fonts on this machine. Every story below was first reported on
Saturday 28 November 2026 (live web research this session: Reuters /
AP / AFP wires via the day's digests, oneturn.news day page, TFI
daily digest):

  Lead 1 (the Gulf): US forces disable the Palau-flagged Pacific
  Archer in the Gulf of Oman after it tried to breach the blockade
  of Iranian ports; Iran claims it shot down a US drone and hit the
  USS Abraham Lincoln -- Washington denies both.
  Lead 2 (Ukraine): Russia says its air defences downed 1,246
  Ukrainian drones overnight, a near-record claim; at least nine
  people killed in Ukraine; Kyiv proposes a Black Sea ceasefire.
  Grid (24): blast beside a school in Kunar kills 10, wounds ~110;
  Myanmar airstrikes kill ~20 at a wedding and 30 at a village
  school; Israeli strike kills two MSF guards in Gaza City; Taiwan's
  KMT holds Taipei as the ruling DPP gains seats; Spain votes Sunday
  in a snap election with the PP leading; Labor loses Victoria after
  12 years; Germany passes a record EUR 556bn budget; UK energy
  bills to rise 26% in January; biggest US bank failure in two
  years (United Fidelity); US Air Force Cloud One reportedly hacked;
  Kenyan cult leader Mackenzie convicted over 123 more deaths;
  Peruvian military helicopter crash kills eight; two migrants dead
  and 41 rescued off Gavdos, Greece; Tirana protests turn violent;
  Canada's top court largely upholds Quebec's Bill 21; EU leaders
  fail to agree the 2028-2034 budget; tribunal rejects Argentina's
  bid to halt Falklands oil drilling; Netanyahu offers Eisenkot a
  rotating premiership; Uganda starts Africa's first mRNA Ebola
  vaccine trial; OpenAI countersues Apple; Wall Street rebounds,
  S&P 500 +1.6%; Denisovan remains found in southern China; Italy
  says an Iranian-made drone killed two Italians in Kuwait; Estonia
  to close its border with Russia on 1 December.
  Ticker: Russell takes Qatar GP pole, Malinin sets a figure-skating
  world record, Brentford thrash Manchester United 4-0, WWE star
  Bronson Reed dies at 38, Macy's Thanksgiving parade held after its
  first-ever postponement, Norse Atlantic files for bankruptcy.

Tile bodies are capped at two lines at 11px; the script prints
OVERFLOW for anything that does not fit, so a bad tile is caught
before the image ships.

Run:  python3 build_image.py   (writes entry.png next to it)
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = Path(__file__).resolve().parent / "entry.png"

PAPER = (250, 246, 236)
INK = (22, 22, 26)
NAVY = (18, 38, 66)
RED = (178, 34, 34)
STEEL = (70, 90, 115)
MUTED = (90, 86, 76)
RULE = (205, 198, 184)
CARD = (255, 253, 247)
DARK = (18, 38, 66)
SEA = (16, 42, 74)
SKY = (214, 228, 238)

FONTS = Path("/usr/share/fonts/truetype/dejavu")
SERIF_B = str(FONTS / "DejaVuSerif-Bold.ttf")
SERIF_R = str(FONTS / "DejaVuSerif.ttf")
SANS_R = str(FONTS / "DejaVuSans.ttf")
SANS_B = str(FONTS / "DejaVuSans-Bold.ttf")


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, width):
    """Greedy word wrap to a pixel width."""
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def capped(d, text, fnt, width, most):
    """Wrap text, report whether it exceeds `most` lines."""
    lines = wrap(d, text, fnt, width)
    return lines, len(lines) > most


# ------------------------------------------------------------------ stories
LEAD_STORIES = [
    {
        "kicker": "THE GULF  \u00b7  BLOCKADE AT SEA",
        "headline": "US disables ship in Gulf of Oman as Iran claims denied",
        "body": ("US forces disable the Pacific Archer after it tried to "
                 "breach the Iran blockade. Tehran's claims on a drone and "
                 "the USS Abraham Lincoln are denied."),
        "art": "gulf",
    },
    {
        "kicker": "UKRAINE  \u00b7  DRONE WAR",
        "headline": "Russia says it downed 1,246 drones; Kyiv offers sea truce",
        "body": ("Moscow claims a near-record 1,246 Ukrainian drones downed "
                 "overnight; at least nine killed in Ukraine. Kyiv proposes "
                 "a Black Sea ceasefire."),
        "art": "ukraine",
    },
]

# (tag, headline, body) -- bodies trimmed to two lines at 11px.
GRID = [
    ("AFGHANISTAN", "Blast beside Afghan school",
     "10 killed, about 110 hurt in Kunar; most victims are children."),
    ("MYANMAR", "Wedding strike kills ~20",
     "Airstrike hits a wedding venue; a school strike kills 30."),
    ("GAZA", "Two MSF guards killed",
     "Israeli strike kills two MSF staff outside a Gaza City clinic."),
    ("TAIWAN", "KMT holds Taipei",
     "Opposition holds Taipei and New Taipei; ruling DPP gains seats."),
    ("SPAIN", "Spain votes Sunday",
     "Snap election: conservative PP leads polls, far-right Vox third."),
    ("AUSTRALIA", "Labor loses Victoria",
     "Coalition wins after 12 years; Jess Wilson to be premier."),
    ("GERMANY", "Record \u20ac556bn budget",
     "Bundestag passes 2027 budget, with \u20ac12bn in aid for Ukraine."),
    ("UK", "Bills to rise 26%",
     "Energy bills jump 26% in January as gas prices surge."),
    ("US", "Biggest bank failure",
     "United Fidelity shut; First Citizens takes over deposits."),
    ("US", "Air Force cloud hacked",
     "Intrusion reported at Cloud One, the Air Force cloud platform."),
    ("KENYA", "Cult leader convicted",
     "Mackenzie guilty over 123 more Shakahola starvation deaths."),
    ("PERU", "Eight die in crash",
     "Military helicopter crashes on a rescue mission in VRAEM."),
    ("GREECE", "Migrants rescued",
     "Two dead, 41 rescued off Gavdos; about 1,000 brought ashore."),
    ("ALBANIA", "Tirana protests",
     "Independence Day protests turn violent; tear gas, water cannon."),
    ("CANADA", "Quebec symbols ban",
     "Top court largely upholds Bill 21 on religious symbols."),
    ("EU", "No budget deal",
     "Leaders fail to agree the 2028\u20132034 budget; talks resume in Dec."),
    ("FALKLANDS", "Falklands drilling",
     "Tribunal rejects Argentina bid to halt Sea Lion oil project."),
    ("ISRAEL", "Rotating premiership",
     "Netanyahu offers Eisenkot first turn in a rotating premiership."),
    ("UGANDA", "Ebola vaccine trial",
     "Africa's first mRNA Ebola vaccine trial begins in Uganda."),
    ("TECH", "OpenAI countersues Apple",
     "OpenAI accuses Apple of stealing trade secrets via ex-employee."),
    ("MARKETS", "Wall Street rebounds",
     "S&P 500 gains 1.6%; Black Friday online spending hits $13.1bn."),
    ("SCIENCE", "Denisovan find",
     "Denisovan remains and unknown archaic lineage found in China."),
    ("KUWAIT", "Drone killed Italians",
     "Italy says an Iranian-made drone killed two Italians in Kuwait."),
    ("EUROPE", "Estonia closes border",
     "Estonia to shut five crossings with Russia on 1 December."),
]

TICKER = ("RUSSELL TAKES QATAR GP POLE  \u00b7  MALININ SETS SKATING "
           "WORLD RECORD  \u00b7  BRENTFORD THRASH MAN UTD 4-0  \u00b7  "
           "WWE STAR BRONSON REED DIES AT 38  \u00b7  MACY'S PARADE HELD "
           "AFTER FIRST-EVER POSTPONEMENT  \u00b7  NORSE ATLANTIC FILES "
           "FOR BANKRUPTCY")


# ---------------------------------------------------------------------- art
def art_gulf(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SEA)
    d.ellipse([x + w - 50, y + 8, x + w - 22, y + 36],
              fill=(240, 236, 210))
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(10, 28, 52))
    d.line([x, y + h - 18, x + w, y + h - 18], fill=(90, 120, 160), width=1)
    # disabled ship, listing, pale against the night sea
    d.rectangle([x + 16, y + h - 42, x + 148, y + h - 18], fill=(150, 170, 200))
    d.rectangle([x + 116, y + h - 54, x + 136, y + h - 42], fill=(170, 190, 215))
    d.rectangle([x + 22, y + h - 38, x + 58, y + h - 30], fill=(225, 232, 240))
    # warning flare bursting over the sea, no beam crossing the moon
    d.ellipse([x + 182, y + 4, x + 214, y + 36], fill=(232, 120, 40))
    d.ellipse([x + 192, y + 14, x + 204, y + 26], fill=(250, 200, 90))
    d.ellipse([x + 294, y + 30, x + 306, y + 42], fill=(250, 200, 90))
    # small escort boat on the horizon
    d.rectangle([x + 240, y + h - 30, x + 276, y + h - 20], fill=(120, 145, 180))


def art_ukraine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(26, 34, 52))
    # night sky, searchlights sweeping for drones
    for bx, by, col in [(x + 60, y + 46, (250, 200, 90)),
                        (x + 180, y + 40, (240, 236, 210)),
                        (x + 300, y + 48, (250, 200, 90))]:
        d.line([bx, y + h - 6, bx + 24, by], fill=col, width=2)
        d.ellipse([bx + 18, by - 6, bx + 30, by + 6], fill=col)
    # drone silhouettes
    for dx, dy in [(x + 90, y + 14), (x + 210, y + 10), (x + 330, y + 18)]:
        d.line([dx - 12, dy, dx + 12, dy], fill=(200, 210, 225), width=2)
        d.line([dx, dy - 5, dx, dy + 5], fill=(200, 210, 225), width=2)
    # city skyline at the bottom
    for i, bh in enumerate([14, 22, 10, 26, 18, 12, 24]):
        bx = x + 12 + i * 46
        d.rectangle([bx, y + h - 6 - bh, bx + 30, y + h - 6],
                    fill=(46, 58, 82))
        d.rectangle([bx + 10, y + h - 6 - bh + 4, bx + 20,
                     y + h - 6 - bh + 12], fill=(250, 200, 90))


# --------------------------------------------------------------------- page
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 28
    cw = W - 2 * mx  # 968

    # ---- masthead
    d.text((W // 2, 16), "THE WORLD IN ONE PAGE", font=F(SERIF_B, 56),
           fill=INK, anchor="mt")
    d.line([mx, 80, W - mx, 80], fill=INK, width=3)
    d.line([mx, 85, W - mx, 85], fill=INK, width=1)
    d.text((W // 2, 92), "SATURDAY 28 NOVEMBER 2026", font=F(SANS_B, 21),
           fill=RED, anchor="mt")
    d.text((W // 2, 120), "32 stories  \u00b7  one day  \u00b7  No. 333",
           font=F(SANS_R, 15), fill=MUTED, anchor="mt")

    # ---- leads: two cards, art strip on top
    ly, lh = 150, 220
    lw = (cw - 16) // 2
    problems = []
    for i, lead in enumerate(LEAD_STORIES):
        x0 = mx + i * (lw + 16)
        d.rectangle([x0, ly, x0 + lw, ly + lh], outline=INK, width=2,
                    fill=CARD)
        (art_gulf if lead["art"] == "gulf" else art_ukraine)(
            d, x0 + 2, ly + 2, lw - 4, 58)
        ty = ly + 68
        d.text((x0 + 12, ty), lead["kicker"], font=F(SANS_B, 13), fill=RED)
        hy = ty + 20
        for ln in wrap(d, lead["headline"], F(SERIF_B, 25), lw - 24):
            d.text((x0 + 12, hy), ln, font=F(SERIF_B, 25), fill=INK)
            hy += 30
        by = hy + 6
        for ln in wrap(d, lead["body"], F(SERIF_R, 14), lw - 24):
            d.text((x0 + 12, by), ln, font=F(SERIF_R, 14), fill=INK)
            by += 18

    # ---- grid: 4 columns x 6 rows
    gy, gh = 384, 560
    cols, rows = 4, 6
    gap = 12
    tw = (cw - (cols - 1) * gap) // cols
    th = (gh - (rows - 1) * 10) // rows
    for idx, (tag, head, body) in enumerate(GRID):
        r, c = divmod(idx, cols)
        x0 = mx + c * (tw + gap)
        y0 = gy + r * (th + 10)
        d.rectangle([x0, y0, x0 + tw, y0 + th], outline=RULE, width=1,
                    fill=CARD)
        d.text((x0 + 9, y0 + 6), tag, font=F(SANS_B, 10), fill=NAVY)
        hl, hov = capped(d, head, F(SANS_B, 14), tw - 18, 2)
        if hov:
            problems.append(("headline", head))
        hy = y0 + 21
        for ln in hl:
            d.text((x0 + 9, hy), ln, font=F(SANS_B, 14), fill=INK)
            hy += 17
        bl, bov = capped(d, body, F(SANS_R, 11), tw - 18, 2)
        if bov:
            problems.append(("body", body))
        by = hy + 2
        for ln in bl[:2]:
            d.text((x0 + 9, by), ln, font=F(SANS_R, 11), fill=(40, 40, 44))
            by += 14

    # ---- footer ticker + sources
    fy = 962
    d.rectangle([mx, fy, W - mx, fy + 38], fill=DARK)
    tl = wrap(d, TICKER, F(SANS_B, 12), cw - 20)
    if len(tl) > 2:
        problems.append(("ticker", f"{len(tl)} lines"))
    ty = fy + 5
    for ln in tl[:2]:
        d.text((W // 2, ty), ln, font=F(SANS_B, 12),
               fill=(250, 246, 236), anchor="mt")
        ty += 15
    d.text((W // 2, fy + 42),
           "Sources: Reuters  \u00b7  AP  \u00b7  AFP  \u00b7  BBC  \u2014  "
           "All stories first reported on Saturday 28 November 2026.",
           font=F(SANS_R, 11), fill=MUTED, anchor="mt")

    for kind, text in problems:
        print(f"OVERFLOW {kind}: {text[:60]}")
    img.save(OUT, "PNG")
    print(f"wrote {OUT} {img.size} tile={tw}x{th}")
    return problems


if __name__ == "__main__":
    build()
