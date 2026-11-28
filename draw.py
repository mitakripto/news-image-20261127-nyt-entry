"""The World in One Page — Thursday 26 November 2026.

A one-page broadsheet in the manner of a classic newspaper front page:
blackletter nameplate, folio lines, hairline rules, justified serif
columns.  The 45 stories are the verified, date-checked set for
26 November 2026 (3 heroes + 12 cards + 30 briefs); the date-check
box on the page names the wrong-day stories left out.  Rendered at
2x and downscaled so the small type stays crisp; the build is fully
deterministic.  Fonts ship in ./fonts (system paths are the
fallback), and the map data in ./data, so the program runs
self-contained with no network.
"""

import os

from PIL import Image, ImageDraw, ImageFont

SS = 2                      # supersample factor
W, H = 1024, 1024           # final size
PAPER = (247, 243, 233)     # newsprint
INK = (17, 17, 17)
SOFT = (74, 70, 62)         # warm grey for tags and small print
RULE = (17, 17, 17)

FONT_DIR = "/usr/share/fonts/truetype"
LOCAL_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "fonts")

_FILES = {
    "blackletter": ("UnifrakturMaguntia-Regular.ttf", None),
    "disp_black": ("NotoSerifDisplay-Black.ttf",
                   f"{FONT_DIR}/noto/NotoSerifDisplay-Black.ttf"),
    "disp_bold": ("NotoSerifDisplay-Bold.ttf",
                  f"{FONT_DIR}/noto/NotoSerifDisplay-Bold.ttf"),
    "serif": ("LiberationSerif-Regular.ttf",
              f"{FONT_DIR}/liberation/LiberationSerif-Regular.ttf"),
    "serif_b": ("LiberationSerif-Bold.ttf",
                f"{FONT_DIR}/liberation/LiberationSerif-Bold.ttf"),
    "serif_i": ("LiberationSerif-Italic.ttf",
                f"{FONT_DIR}/liberation/LiberationSerif-Italic.ttf"),
    "sans": ("NotoSans-Regular.ttf",
             f"{FONT_DIR}/noto/NotoSans-Regular.ttf"),
    "sans_b": ("NotoSans-Bold.ttf",
               f"{FONT_DIR}/noto/NotoSans-Bold.ttf"),
}

PATHS = {}
for _kind, (_fname, _fallback) in _FILES.items():
    _local = os.path.join(LOCAL_DIR, _fname)
    PATHS[_kind] = _local if os.path.exists(_local) else _fallback

_cache = {}


def F(kind, size):
    """Font at a size given in final-page pixels."""
    key = (kind, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(PATHS[kind], int(round(size * SS)))
    return _cache[key]


class Page:
    def __init__(self, paper=PAPER, ink=INK):
        self.ink = ink
        self.img = Image.new("RGB", (W * SS, H * SS), paper)
        self.d = ImageDraw.Draw(self.img)

    # -- primitives ----------------------------------------------------
    def text_w(self, s, font):
        return self.d.textlength(s, font=font) / SS

    def line(self, x0, y, x1, w=1.0, color=None):
        if color is None:
            color = self.ink
        self.d.line([x0 * SS, y * SS, x1 * SS, y * SS],
                    fill=color, width=max(1, int(round(w * SS))))

    def vline(self, x, y0, y1, w=1.0, color=None):
        if color is None:
            color = self.ink
        self.d.line([x * SS, y0 * SS, x * SS, y1 * SS],
                    fill=color, width=max(1, int(round(w * SS))))

    def text(self, x, y, s, font, color=None, anchor="la"):
        if color is None:
            color = self.ink
        self.d.text((x * SS, y * SS), s, font=font, fill=color, anchor=anchor)

    def tracked(self, cx, y, s, font, tracking, color=None):
        """Centred letter-spaced caps text; returns its total width."""
        widths = [self.text_w(ch, font) for ch in s]
        total = sum(widths) + tracking * (len(s) - 1)
        x = cx - total / 2
        for ch, wd in zip(s, widths):
            self.text(x, y, ch, font, color)
            x += wd + tracking
        return total

    def tracked_left(self, x, y, s, font, tracking, color=None):
        for ch in s:
            self.text(x, y, ch, font, color)
            x += self.text_w(ch, font) + tracking

    def tracked_right(self, xr, y, s, font, tracking, color=None):
        widths = [self.text_w(ch, font) for ch in s]
        x = xr - (sum(widths) + tracking * (len(s) - 1))
        for ch, wd in zip(s, widths):
            self.text(x, y, ch, font, color)
            x += wd + tracking

    # -- text flow -----------------------------------------------------
    def wrap(self, s, font, width):
        words, lines, cur = s.split(), [], ""
        for wd in words:
            trial = wd if not cur else cur + " " + wd
            if self.text_w(trial, font) <= width or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = wd
        if cur:
            lines.append(cur)
        return lines

    def flow(self, x, y, s, font, width, leading, justify=False, color=None):
        """Draw wrapped text; returns y just past the last line."""
        lines = self.wrap(s, font, width)
        for i, ln in enumerate(lines):
            if justify and i < len(lines) - 1 and " " in ln:
                words = ln.split(" ")
                gaps = len(words) - 1
                extra = (width - self.text_w(ln, font)) / gaps
                cx = x
                for wd in words:
                    self.text(cx, y, wd, font, color)
                    cx += self.text_w(wd, font) + self.text_w(" ", font) + extra
            else:
                self.text(x, y, ln, font, color)
            y += leading
        return y

    def flow_rich(self, x, y, head, tail, font, font_b, width, leading):
        """Brief: bold head, then regular tail, wrapped as one paragraph."""
        tokens = [(w, True) for w in head.split()]
        tokens += [(w, False) for w in tail.split()]
        lines, cur, cur_w = [], [], 0.0
        space_w = self.text_w(" ", font)
        for wd, bold in tokens:
            f = font_b if bold else font
            ww = self.text_w(wd, f)
            add = ww if not cur else space_w + ww
            if cur and cur_w + add > width:
                lines.append(cur)
                cur, cur_w = [(wd, bold)], ww
            else:
                cur.append((wd, bold))
                cur_w += add
        if cur:
            lines.append(cur)
        for line_tokens in lines:
            cx = x
            for wd, bold in line_tokens:
                f = font_b if bold else font
                self.text(cx, y, wd, f)
                cx += self.text_w(wd, f) + space_w
            y += leading
        return y, len(lines)

    def fit_lines(self, s, kind, width, start, max_lines, minimum=12):
        """Largest size <= start whose wrap fits within max_lines."""
        size = start
        while size > minimum:
            lines = self.wrap(s, F(kind, size), width)
            if len(lines) <= max_lines:
                return size, lines
            size -= 1
        return minimum, self.wrap(s, F(kind, minimum), width)

    def headline(self, cx, y, s, kind, width, start, leading_ratio=1.06,
                 max_lines=3):
        size, lines = self.fit_lines(s, kind, width, start, max_lines)
        font = F(kind, size)
        for ln in lines:
            self.text(cx, y, ln, font, anchor="ma")
            y += size * leading_ratio
        return y

    def finish(self):
        return self.img.resize((W, H), Image.LANCZOS)
