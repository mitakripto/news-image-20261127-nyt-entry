"""Drawing engine for the one-page broadsheet.

Supersampled (SS=2) PIL canvas: all public coordinates are in final
1024x1024 pixels, drawing happens at twice that and is downscaled
with LANCZOS in finish().
"""
import os

from PIL import Image, ImageDraw, ImageFont

SS = 2
W = 1024
H = 1024
PAPER = (247, 243, 233)
INK = (17, 17, 17)
SOFT = (74, 70, 62)

_HERE = os.path.dirname(os.path.abspath(__file__))
_FONT_DIR = os.path.join(_HERE, "fonts")
_SYS_FONT_DIR = "/usr/share/fonts/truetype"

_FONT_FILES = {
    "blackletter": "UnifrakturMaguntia-Regular.ttf",
    "disp_black": "NotoSerifDisplay-Black.ttf",
    "disp_bold": "NotoSerifDisplay-Bold.ttf",
    "serif": "LiberationSerif-Regular.ttf",
    "serif_b": "LiberationSerif-Bold.ttf",
    "serif_i": "LiberationSerif-Italic.ttf",
    "sans": "NotoSans-Regular.ttf",
    "sans_b": "NotoSans-Bold.ttf",
}

_font_cache = {}


def _font_path(kind):
    name = _FONT_FILES[kind]
    local = os.path.join(_FONT_DIR, name)
    if os.path.exists(local):
        return local
    sys_path = os.path.join(_SYS_FONT_DIR, name)
    if os.path.exists(sys_path):
        return sys_path
    for root, _dirs, files in os.walk(_SYS_FONT_DIR):
        if name in files:
            return os.path.join(root, name)
    return local


def F(kind, size):
    """Return a truetype font of the given kind at size*SS pixels."""
    key = (kind, size)
    font = _font_cache.get(key)
    if font is None:
        font = ImageFont.truetype(_font_path(kind), int(round(size * SS)))
        _font_cache[key] = font
    return font


class Page:
    def __init__(self):
        self.img = Image.new("RGB", (W * SS, H * SS), PAPER)
        self.d = ImageDraw.Draw(self.img)

    def text_w(self, s, font):
        if not s:
            return 0.0
        return self.d.textlength(s, font=font) / SS

    def line(self, x0, y, x1, w, color=INK):
        lw = max(1, round(w * SS))
        self.d.line([(x0 * SS, y * SS), (x1 * SS, y * SS)], fill=color, width=lw)

    def vline(self, x, y0, y1, w, color=INK):
        lw = max(1, round(w * SS))
        self.d.line([(x * SS, y0 * SS), (x * SS, y1 * SS)], fill=color, width=lw)

    def text(self, x, y, s, font, color=INK, anchor="la"):
        self.d.text((x * SS, y * SS), s, font=font, fill=color, anchor=anchor)

    def _tracked_width(self, s, font, tracking):
        if not s:
            return 0.0
        total = sum(self.text_w(ch, font) for ch in s)
        return total + tracking * (len(s) - 1)

    def _draw_tracked(self, x, y, s, font, tracking, color):
        cx = x
        for i, ch in enumerate(s):
            self.text(cx, y, ch, font, color, anchor="la")
            cx += self.text_w(ch, font)
            if i < len(s) - 1:
                cx += tracking
        return cx

    def tracked(self, cx, y, s, font, tracking, color=INK):
        s = s.upper()
        total = self._tracked_width(s, font, tracking)
        self._draw_tracked(cx - total / 2, y, s, font, tracking, color)

    def tracked_left(self, x, y, s, font, tracking, color=INK):
        s = s.upper()
        self._draw_tracked(x, y, s, font, tracking, color)

    def tracked_right(self, xr, y, s, font, tracking, color=INK):
        s = s.upper()
        total = self._tracked_width(s, font, tracking)
        self._draw_tracked(xr - total, y, s, font, tracking, color)

    def wrap(self, s, font, width):
        words = s.split()
        lines = []
        cur = ""
        for word in words:
            trial = word if not cur else cur + " " + word
            if not cur or self.text_w(trial, font) <= width:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        return lines

    def flow(self, x, y, s, font, width, leading, justify=False, color=INK):
        lines = self.wrap(s, font, width)
        cy = y
        for idx, line_text in enumerate(lines):
            last = idx == len(lines) - 1
            if justify and not last:
                words = line_text.split()
                if len(words) > 1:
                    words_w = sum(self.text_w(wd, font) for wd in words)
                    gap = (width - words_w) / (len(words) - 1)
                    cx = x
                    for wd in words:
                        self.text(cx, cy, wd, font, color, anchor="la")
                        cx += self.text_w(wd, font) + gap
                else:
                    self.text(x, cy, line_text, font, color, anchor="la")
            else:
                self.text(x, cy, line_text, font, color, anchor="la")
            cy += leading
        return cy

    def fit_lines(self, s, kind, width, start, max_lines, minimum=12):
        size = start
        while True:
            lines = self.wrap(s, F(kind, size), width)
            if len(lines) <= max_lines or size <= minimum:
                break
            size -= 1
            if size < minimum:
                size = minimum
                lines = self.wrap(s, F(kind, size), width)
                break
        return size, lines

    def headline(self, cx, y, s, kind, width, start, leading_ratio=1.06, max_lines=3):
        size, lines = self.fit_lines(s, kind, width, start, max_lines)
        font = F(kind, size)
        cy = y
        for line_text in lines:
            self.text(cx, cy, line_text, font, INK, anchor="ma")
            cy += size * leading_ratio
        return cy

    def finish(self):
        return self.img.resize((W, H), Image.LANCZOS)
