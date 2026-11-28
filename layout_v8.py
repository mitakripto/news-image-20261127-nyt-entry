"""Page assembly for 'The World in One Page — Friday 27 November 2026'.

Builds a 1024x1024 broadsheet: folio, nameplate, subfolio, lead +
rail top block, day-in-numbers strip, eight illustrated cards,
news summary briefs, date-check box and footer.
"""
import math
import os
import sys

from PIL import Image

import content_v8 as content
from draw import SS, F, INK, SOFT, Page

HERE = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(HERE, "v8", "imgs")

ML = 26
MR = 998
CX = 512
CONTENT_W = MR - ML  # 972

NAVY = (22, 41, 77)
BURGUNDY = (122, 31, 31)
OCHRE = (150, 108, 30)

REGION_COLORS = {
    "N. AMERICA": (47, 77, 125),
    "EUROPE": (88, 74, 122),
    "ASIA": (156, 66, 33),
    "MIDDLE EAST": (125, 100, 32),
    "AFRICA": (71, 107, 47),
    "OCEANIA": (31, 111, 107),
    "S. AMERICA": (125, 47, 77),
    "SCIENCE": (85, 95, 110),
}
REGION_ORDER = [
    "N. AMERICA", "EUROPE", "ASIA", "MIDDLE EAST",
    "AFRICA", "OCEANIA", "S. AMERICA", "SCIENCE",
]

CARD_IMGS = {
    "gaza": "03-scene-gaza.png",
    "ukraine": "04-scene-ukraine.png",
    "storm": "05-scene-storm.png",
    "nz": "06-scene-nz.png",
    "hunger": "07-scene-hunger.png",
    "spain": "08-scene-spain.png",
    "karachi": "09-scene-karachi.png",
    "markets": "10-scene-markets.png",
}
LEAD_IMG = "01-scene-ship.png"
RAIL_IMG = "02-scene-eu.png"


def region_color(region):
    return REGION_COLORS.get(region, OCHRE)


def paste_image(p, x, y, w, h, filename):
    """Centre-crop the source to the slot ratio, resize, paste. No stretch."""
    path = os.path.join(IMG_DIR, filename)
    src = Image.open(path).convert("RGB")
    target_ratio = w / h
    sw, sh = src.size
    src_ratio = sw / sh
    if src_ratio > target_ratio:
        new_w = int(sh * target_ratio)
        x0 = (sw - new_w) // 2
        src = src.crop((x0, 0, x0 + new_w, sh))
    elif src_ratio < target_ratio:
        new_h = int(sw / target_ratio)
        y0 = (sh - new_h) // 2
        src = src.crop((0, y0, sw, y0 + new_h))
    src = src.resize((int(w * SS), int(h * SS)), Image.LANCZOS)
    p.img.paste(src, (int(x * SS), int(y * SS)))


def story_count_and_tally():
    n = 2 + len(content.CARDS) + len(content.BRIEFS)
    counts = {}
    regions = [content.HERO_LEAD["region"], content.HERO_RAIL["region"]]
    regions += [c[1] for c in content.CARDS]
    regions += [b[0] for b in content.BRIEFS]
    for r in regions:
        counts[r] = counts.get(r, 0) + 1
    parts = []
    for r in REGION_ORDER:
        if counts.get(r):
            parts.append(f"{r} {counts[r]}")
    # Any region outside the known order, appended in first-seen order.
    for r in regions:
        if r not in REGION_ORDER and counts.get(r):
            parts.append(f"{r} {counts[r]}")
            counts[r] = 0
    return n, "  ·  ".join(parts)


def draw_folio(p, n):
    p.line(ML, 13, MR, 1.6, INK)
    p.tracked(CX, 19, "FRIDAY, NOVEMBER 27, 2026", F("serif_b", 10.5), 0.5, NAVY)
    p.tracked_right(MR, 19, f"ONE PAGE · {n} STORIES", F("serif", 10.5), 0.4, INK)
    p.line(ML, 36, MR, 0.8, INK)


def draw_nameplate(p):
    # Left box
    p.d.rectangle([26 * 2, 46 * 2, 176 * 2, 110 * 2], outline=NAVY, width=2)
    left_cx = (26 + 176) / 2
    lines = ["“All the News", "That’s Fit", "to Print”"]
    y = 55
    for ln in lines:
        p.text(left_cx, y, ln, F("serif_i", 13.5), INK, anchor="ma")
        y += 17
    # Right box
    p.d.rectangle([848 * 2, 46 * 2, 998 * 2, 110 * 2], outline=BURGUNDY, width=2)
    right_cx = (848 + 998) / 2
    p.tracked(right_cx, 55, "LATE EDITION", F("sans_b", 10.5), 0.8, BURGUNDY)
    p.text(right_cx, 73, "The whole day’s news,", F("serif_i", 11.5), INK, anchor="ma")
    p.text(right_cx, 88, "set in one page.", F("serif_i", 11.5), INK, anchor="ma")
    # Title
    title = "The World in One Page"
    size = 88
    while size > 10 and p.text_w(title, F("blackletter", size)) > 640:
        size -= 2
    p.text(CX, 40, title, F("blackletter", size), NAVY, anchor="ma")
    p.line(ML, 116, MR, 3.4, NAVY)
    p.line(ML, 121.5, MR, 0.9, OCHRE)


def draw_subfolio(p, tally):
    p.tracked_left(ML, 130, "FRIDAY, NOVEMBER 27, 2026", F("serif", 9.3), 0.3, INK)
    p.tracked(CX + 16, 130, tally, F("serif_b", 9.3), 0.3, NAVY)
    p.tracked_right(MR, 130, "PRESS TIME 16:45 UTC", F("serif", 9.3), 0.3, INK)
    p.line(ML, 146, MR, 0.8, INK)


def draw_lead(p, y):
    lead = content.HERO_LEAD
    cx = 331
    color = region_color(lead["region"])
    p.tracked(cx, y, lead["kicker"], F("sans_b", 10.5), 1.2, color)
    hy = p.headline(cx, y + 15, lead["headline"], "disp_black", 606, 30, max_lines=2)
    # Deck: wrapped, each line centred
    deck_font = F("serif_i", 12.8)
    deck_lines = p.wrap(lead["deck"], deck_font, 584)
    dy = hy
    for ln in deck_lines:
        p.text(cx, dy, ln, deck_font, INK, anchor="ma")
        dy += 15.7
    byline_y = dy + 2
    p.tracked_left(ML, byline_y, lead["byline"], F("serif", 9), 0.8, SOFT)
    img_y = byline_y + 14
    paste_image(p, ML, img_y, 272, 140, LEAD_IMG)
    # Three narrow paragraphs beside the image
    col_x = ML + 288
    col_w = 632 - (ML + 288)  # 318
    font = F("serif", 10.9)
    ty = img_y
    for i, para in enumerate(lead["cols"][:3]):
        ty = p.flow(col_x, ty, para, font, col_w, 12.5, justify=True)
        if i < 2:
            ty += 5
    bottom = max(img_y + 140, ty)
    end_y = p.flow(ML, bottom + 6, lead["cols"][3], font, 606, 12.5, justify=True)
    return end_y


def draw_rail(p, y):
    rail = content.HERO_RAIL
    x0 = 664
    w = 334
    p.tracked_left(x0, y, rail["kicker"], F("sans_b", 10.5), 1.2, NAVY)
    paste_image(p, x0, y + 15, 334, 140, RAIL_IMG)
    hy = y + 161
    size, lines = p.fit_lines(rail["headline"], "disp_bold", w, 20, 3, minimum=15)
    font = F("disp_bold", size)
    cy = hy
    for ln in lines:
        p.text(x0, cy, ln, font, INK, anchor="la")
        cy += size * 1.07
    body_y = p.flow(x0, cy, rail["body"], F("serif", 10.8), w, 12.6, justify=True)
    pull_y = body_y + 6
    p.text((x0 + 998) / 2, pull_y, rail["pull"], F("serif_i", 13.5), BURGUNDY, anchor="ma")
    return pull_y + 20


def draw_numbers(p, y):
    p.line(ML, y, MR, 0.8, INK)
    p.tracked(CX, y + 6, "THE DAY IN NUMBERS", F("sans_b", 9.5), 1.1, NAVY)
    end_y = p.flow(ML, y + 17, content.DAY_NUMBERS, F("serif", 10.6), CONTENT_W, 12.4, justify=False)
    line_y = end_y + 1
    p.line(ML, line_y, MR, 0.8, INK)
    return line_y + 5


def section_head(p, y, left, right):
    p.tracked_left(ML, y, left, F("sans_b", 10), 1.0, NAVY)
    p.tracked_right(MR, y, right, F("sans_b", 10), 1.0, BURGUNDY)
    p.line(ML, y + 15, MR, 1.1, INK)
    p.line(ML, y + 17.5, MR, 0.5, INK)
    return y + 23


def draw_cards(p, y):
    start_y = y
    ncols = 4
    col_w = 232
    for row in range(2):
        row_y = y
        row_bottom = row_y
        for col in range(ncols):
            idx = row * ncols + col
            if idx >= len(content.CARDS):
                break
            key, region, headline, body = content.CARDS[idx]
            x = ML + col * 246.5
            if col > 0:
                p.vline(x - 7.25, row_y - 3, row_y + 150, 0.6, SOFT)
            paste_image(p, x, row_y, col_w, 64, CARD_IMGS[key])
            ly = row_y + 68
            p.tracked_left(x, ly, region, F("sans_b", 8), 0.9, region_color(region))
            hy = ly + 11
            size, lines = p.fit_lines(headline, "serif_b", col_w, 12.3, 2, minimum=10.5)
            font = F("serif_b", size)
            cy = hy
            for ln in lines:
                p.text(x, cy, ln, font, INK, anchor="la")
                cy += size * 1.12
            by = p.flow(x, cy + 1, body, F("serif", 9.2), col_w, 9.2, justify=False)
            if by > row_bottom:
                row_bottom = by
        y = row_bottom
        if row == 0:
            y += 2
            p.line(ML, y, MR, 0.6, SOFT)
            y += 3
    return y


def draw_briefs(p, y):
    briefs = content.BRIEFS
    per_col = math.ceil(len(briefs) / 4)
    col_xs = [ML, ML + 243, ML + 486, ML + 729]
    col_w = 229
    pitch = 9.0
    max_rows = 0
    for col in range(4):
        chunk = briefs[col * per_col:(col + 1) * per_col]
        max_rows = max(max_rows, len(chunk))
        x = col_xs[col]
        if col > 0:
            bottom = y + max(len(chunk), per_col) * pitch
            # separator drawn after loop using overall bottom; handled below
            pass
        for i, (region, headline) in enumerate(chunk):
            ry = y + i * pitch
            color = region_color(region)
            p.d.rectangle(
                [x * 2, (ry + 2.6) * 2, (x + 5) * 2, (ry + 7.6) * 2],
                fill=color,
            )
            size = 10.1
            font = F("serif", size)
            while size > 8.8 and p.text_w(headline, font) > col_w - 11:
                size -= 0.15
                if size < 8.8:
                    size = 8.8
                font = F("serif", size)
            p.text(x + 10, ry, headline, font, INK, anchor="la")
    bottom = y + max_rows * pitch
    for col in range(1, 4):
        x = col_xs[col]
        p.vline(x - 14, y - 2, bottom - 4, 0.6, SOFT)
    return bottom


def draw_date_check(p, y):
    items = content.DATE_CHECK.split(" · ")
    per_col = math.ceil(len(items) / 3)
    col_w = (972 - 48) // 3  # 308
    font = F("serif", 8.3)
    columns = []
    max_lines = 0
    for col in range(3):
        chunk = items[col * per_col:(col + 1) * per_col]
        text = " · ".join(chunk)
        lines = p.wrap(text, font, col_w) if text else []
        columns.append(lines)
        max_lines = max(max_lines, len(lines))
    height = 17.5 + max_lines * 9.6 + 5.0
    p.d.rectangle(
        [ML * 2, y * 2, MR * 2, (y + height) * 2],
        outline=BURGUNDY, width=2,
    )
    p.tracked_left(ML + 12, y + 6, "DATE CHECK — LEFT OUT ON PURPOSE",
                   F("sans_b", 8.6), 0.9, BURGUNDY)
    ty = y + 16.5
    for col, lines in enumerate(columns):
        x = ML + 12 + col * (col_w + 12)
        cy = ty
        for ln in lines:
            p.text(x, cy, ln, font, INK, anchor="la")
            cy += 9.6
    return y + height


def draw_footer(p):
    y = 986
    p.line(ML, y, MR, 1.6, INK)
    p.line(ML, y + 3.5, MR, 0.7, INK)
    p.text(CX, y + 8,
           "Continued on Page 1 — there is no other page.   ·   Every story here is Friday’s news, checked claim by claim; where news broke the night before, the page says so.   ·   Sources: Reuters, AP, UN News and other wires.",
           F("serif", 8.6), INK, anchor="ma")
    p.text(CX, y + 20,
           "Wrong-day stories — including several the first edition of this page printed — are named in the date check above; none is printed here as Friday’s news.",
           F("serif_i", 8.2), INK, anchor="ma")


def build():
    p = Page()
    n, tally = story_count_and_tally()
    draw_folio(p, n)
    draw_nameplate(p)
    draw_subfolio(p, tally)

    top_y = 152
    lead_end = draw_lead(p, top_y)
    rail_end = draw_rail(p, top_y)
    top_bottom = max(lead_end, rail_end)
    p.vline(650, top_y - 2, top_bottom, 0.7, SOFT)

    y = draw_numbers(p, top_bottom + 3)
    y = section_head(p, y + 1, "EIGHT MORE STORIES, ILLUSTRATED", "THE CARDS")
    y = draw_cards(p, y + 1)
    y = section_head(p, y + 1, "NEWS SUMMARY", f"{len(content.BRIEFS)} MORE STORIES")
    y = draw_briefs(p, y + 1)
    y = draw_date_check(p, y + 3)

    print(f"content bottom: {y}", file=sys.stderr)
    draw_footer(p)
    return p.finish()
