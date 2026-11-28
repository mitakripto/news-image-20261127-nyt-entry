"""Assemble the v8 front page: real generated scenes, honest ratios.

Same furniture as v6 and v7 (folio, nameplate, subfolio, footer)
but every picture is a generated raster scene pasted at a fixed
slot.  Each source image is centre-cropped to the slot's aspect
ratio and resized — never stretched — so the aspect the page
shows is the aspect the scene was composed at, within a few
percent.  Content is content_v8, this edition's own audited pool:
2 heroes + 8 illustrated cards + 33 briefs, 43 stories in all.
"""

import os
import sys

from PIL import Image

from draw import Page, F, INK, SOFT
import content_v8 as content

IMG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "v8", "imgs")
CARD_IMG = {"gaza": "03-scene-gaza.png", "ukraine": "04-scene-ukraine.png",
            "storm": "05-scene-storm.png", "nz": "06-scene-nz.png",
            "hunger": "07-scene-hunger.png", "spain": "08-scene-spain.png",
            "karachi": "09-scene-karachi.png",
            "markets": "10-scene-markets.png"}

ML, MR = 26, 998          # margins; content width 972
CX = 512                  # page centre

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

N_STORIES = 2 + len(content.CARDS) + len(content.BRIEFS)


def _tally():
    counts = {}
    for region in [content.HERO_LEAD["region"],
                   content.HERO_RAIL["region"]]:
        counts[region] = counts.get(region, 0) + 1
    for _key, region, _h, _b in content.CARDS:
        counts[region] = counts.get(region, 0) + 1
    for region, _h in content.BRIEFS:
        counts[region] = counts.get(region, 0) + 1
    order = ["N. AMERICA", "EUROPE", "ASIA", "MIDDLE EAST", "AFRICA",
             "OCEANIA", "S. AMERICA", "SCIENCE"]
    return "  ·  ".join(f"{r} {counts[r]}" for r in order
                        if counts.get(r))


def paste_img(p, name, x, y, w, h):
    """Centre-crop the source to the slot ratio, resize, paste."""
    src = Image.open(os.path.join(IMG_DIR, name)).convert("RGB")
    ss = p.img.width // 1024
    target = w / h
    sw, sh = src.size
    if sw / sh > target:            # too wide: trim the sides
        nw = int(sh * target)
        x0 = (sw - nw) // 2
        src = src.crop((x0, 0, x0 + nw, sh))
    else:                           # too tall: trim top and bottom
        nh = int(sw / target)
        y0 = (sh - nh) // 2
        src = src.crop((0, y0, sw, y0 + nh))
    src = src.resize((int(w * ss), int(h * ss)), Image.LANCZOS)
    p.img.paste(src, (int(x * ss), int(y * ss)))


def folio(p):
    p.line(ML, 13, MR, 1.6)
    f = F("serif", 10.5)
    p.tracked(CX, 19, "FRIDAY, NOVEMBER 27, 2026",
              F("serif_b", 10.5), 0.5, NAVY)
    p.tracked_right(MR, 19, f"ONE PAGE · {N_STORIES} STORIES", f, 0.4)
    p.line(ML, 36, MR, 0.8)


def nameplate(p):
    bx0, bx1, by0, by1 = ML, 176, 46, 110
    p.d.rectangle([bx0 * 2, by0 * 2, bx1 * 2, by1 * 2], outline=NAVY,
                  width=2)
    fi = F("serif_i", 13.5)
    for i, ln in enumerate(["“All the News", "That’s Fit", "to Print”"]):
        p.text((bx0 + bx1) / 2, 55 + i * 17, ln, fi, anchor="ma")
    ex0, ex1 = 848, MR
    p.d.rectangle([ex0 * 2, by0 * 2, ex1 * 2, by1 * 2],
                  outline=BURGUNDY, width=2)
    p.tracked((ex0 + ex1) / 2, 55, "LATE EDITION", F("sans_b", 10.5),
              0.8, BURGUNDY)
    fe = F("serif_i", 11.5)
    p.text((ex0 + ex1) / 2, 73, "The whole day’s news,", fe, anchor="ma")
    p.text((ex0 + ex1) / 2, 88, "set in one page.", fe, anchor="ma")
    size = 88
    while p.text_w("The World in One Page", F("blackletter", size)) > 640:
        size -= 2
    p.text(CX, 40, "The World in One Page", F("blackletter", size),
           NAVY, anchor="ma")
    p.line(ML, 116, MR, 3.4, NAVY)
    p.line(ML, 121.5, MR, 0.9, OCHRE)


def subfolio(p):
    f = F("serif", 9.3)
    p.tracked_left(ML, 130, "FRIDAY, NOVEMBER 27, 2026", f, 0.3)
    p.tracked(CX + 16, 130, _tally(), F("serif_b", 9.3), 0.3, NAVY)
    p.tracked_right(MR, 130, "PRESS TIME 16:45 UTC", f, 0.3)
    p.line(ML, 146, MR, 0.8)


def lead_story(p, y):
    h = content.HERO_LEAD
    p.tracked(331, y, h["kicker"], F("sans_b", 10.5), 1.2,
              REGION_COLORS["MIDDLE EAST"])
    yy = y + 15
    yy = p.headline(331, yy, h["headline"], "disp_black", 606, 30,
                    max_lines=2)
    yy += 1
    fd = F("serif_i", 12.8)
    for ln in p.wrap(h["deck"], fd, 584):
        p.text(331, yy, ln, fd, anchor="ma")
        yy += 15.7
    yy += 2
    p.tracked_left(ML, yy, h["byline"], F("serif", 9), 0.8, SOFT)
    yy += 14
    img_y = yy
    paste_img(p, "01-scene-ship.png", ML, img_y, 272, 140)
    tx, tw = ML + 288, 632 - (ML + 288)
    ty = img_y
    fb = F("serif", 10.9)
    for col in h["cols"][:3]:
        ty = p.flow(tx, ty, col, fb, tw, 12.5, justify=True)
        ty += 5
    bottom = max(img_y + 140, ty)
    yy = bottom + 6
    yy = p.flow(ML, yy, h["cols"][3], fb, 606, 12.5, justify=True)
    return yy


def rail_story(p, y):
    h = content.HERO_RAIL
    x0, x1 = 664, MR
    w = x1 - x0
    p.tracked_left(x0, y, h["kicker"], F("sans_b", 10.5), 1.2, NAVY)
    paste_img(p, "02-scene-eu.png", x0, y + 15, w, 140)
    yy = y + 161
    size, lines = p.fit_lines(h["headline"], "disp_bold", w, 20, 3,
                              minimum=15)
    fh = F("disp_bold", size)
    for ln in lines:
        p.text(x0, yy, ln, fh)
        yy += size * 1.07
    yy += 2
    yy = p.flow(x0, yy, h["body"], F("serif", 10.8), w, 12.6,
                justify=True)
    yy += 6
    p.text((x0 + x1) / 2, yy, h["pull"], F("serif_i", 13.5), BURGUNDY,
           anchor="ma")
    return yy + 20


def stat_strip(p, y):
    p.line(ML, y, MR, 0.9)
    yy = y + 6
    p.tracked(CX, yy, "THE DAY IN NUMBERS", F("sans_b", 9.5), 1.1, NAVY)
    yy += 11
    yy = p.flow(ML, yy, content.DAY_NUMBERS, F("serif", 10.6), MR - ML,
                12.4, justify=False)
    p.line(ML, yy + 1, MR, 0.9)
    return yy + 5


def section_head(p, y, left, right):
    p.tracked_left(ML, y, left, F("sans_b", 10), 1.0, NAVY)
    p.tracked_right(MR, y, right, F("sans_b", 10), 1.0, BURGUNDY)
    p.line(ML, y + 15, MR, 1.1)
    p.line(ML, y + 17.5, MR, 0.5)
    return y + 23


def cards(p, y):
    x0s = [ML + i * 246.5 for i in range(4)]
    col_w = 232
    for row in range(2):
        row_bottom = y
        for c in range(4):
            key, region, head, body = content.CARDS[row * 4 + c]
            x = x0s[c]
            yy = y
            paste_img(p, CARD_IMG[key], x, yy, col_w, 64)
            yy += 68
            p.tracked_left(x, yy, region, F("sans_b", 8), 0.9,
                           REGION_COLORS[region])
            yy += 11
            size, lines = p.fit_lines(head, "serif_b", col_w, 12.3, 2,
                                      minimum=10.5)
            fh = F("serif_b", size)
            for ln in lines:
                p.text(x, yy, ln, fh)
                yy += size * 1.12
            yy = p.flow(x, yy + 1, body, F("serif", 9.2), col_w, 9.2)
            row_bottom = max(row_bottom, yy)
            if c:
                p.vline(x - 7.25, y - 3, y + 150, 0.6)
        y = row_bottom + 2
        if row < 1:
            p.line(ML, y, MR, 0.6)
            y += 3
    return y


def briefs(p, y):
    per = (len(content.BRIEFS) + 3) // 4
    cols = [content.BRIEFS[i:i + per]
            for i in range(0, len(content.BRIEFS), per)]
    x0s = [ML, ML + 243, ML + 486, ML + 729]
    col_w = 229
    pitch = 9.0
    bottom = y
    for ci, col in enumerate(cols):
        yy = y
        for region, head in col:
            color = REGION_COLORS[region]
            p.d.rectangle([x0s[ci] * 2, (yy + 2.6) * 2,
                           (x0s[ci] + 5) * 2, (yy + 7.6) * 2],
                          fill=color)
            size = 10.1
            while size > 8.8 and p.text_w(head, F("serif", size)) \
                    > col_w - 11:
                size -= 0.15
            p.text(x0s[ci] + 10, yy, head, F("serif", size))
            yy += pitch
        bottom = max(bottom, yy)
    for x in x0s[1:]:
        p.vline(x - 14, y - 2, bottom - 4, 0.6)
    return bottom


def date_check(p, y):
    """Three-column bordered box naming the wrong-day stories out."""
    items = content.DATE_CHECK.split(" · ")
    third = (len(items) + 2) // 3
    cols = [" · ".join(items[i:i + third])
            for i in range(0, len(items), third)]
    col_w = (MR - ML - 48) // 3
    fa = F("serif", 8.3)
    wrapped = [p.wrap(c, fa, col_w) for c in cols]
    n = max(len(w) for w in wrapped)
    box_h = 17.5 + n * 9.6 + 5.0
    p.d.rectangle([ML * 2, y * 2, MR * 2, (y + box_h) * 2],
                  outline=BURGUNDY, width=2)
    p.tracked_left(ML + 12, y + 6, "DATE CHECK — LEFT OUT ON PURPOSE",
                   F("sans_b", 8.6), 0.9, BURGUNDY)
    for ci, lines in enumerate(wrapped):
        yy = y + 16.5
        for ln in lines:
            p.text(ML + 12 + ci * (col_w + 12), yy, ln, fa)
            yy += 9.6
    return y + box_h


def footer(p):
    y = 986
    p.line(ML, y, MR, 1.6)
    p.line(ML, y + 3.5, MR, 0.7)
    f = F("serif", 8.6)
    p.text(CX, y + 8,
           "Continued on Page 1 — there is no other page.   ·   Every "
           "story here is Friday’s news, checked claim by claim; "
           "where news broke the night before, the page says so.   "
           "·   Sources: Reuters, AP, UN News and other wires.",
           f, anchor="ma")
    p.text(CX, y + 20,
           "Wrong-day stories — including several the first edition "
           "of this page printed — are named in the date check "
           "above; none is printed here as Friday’s news.",
           F("serif_i", 8.2), anchor="ma")


def build(p=None):
    if p is None:
        p = Page()
    folio(p)
    nameplate(p)
    subfolio(p)

    y = 152
    lead_bottom = lead_story(p, y)
    rail_bottom = rail_story(p, y)
    top_bottom = max(lead_bottom, rail_bottom)
    p.vline(650, y - 2, top_bottom, 0.7)

    y = stat_strip(p, top_bottom + 3)
    y = section_head(p, y + 1, "EIGHT MORE STORIES, ILLUSTRATED",
                     "THE CARDS")
    y = cards(p, y + 1)
    y = section_head(p, y + 1, "NEWS SUMMARY",
                     f"{len(content.BRIEFS)} MORE STORIES")
    y = briefs(p, y + 1)
    y = date_check(p, y + 3)

    print("content bottom:", y, file=sys.stderr)
    footer(p)
    return p.finish()
