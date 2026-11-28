#!/usr/bin/env python3
"""Rebuild entry.png — The World in One Page, Friday 27 Nov 2026.

The page is assembled by layout_v8 from content_v8 (the audited
Friday story pool) and the generated scenes in v8/imgs, then
quantised to a 256-colour palette so the PNG stays well under the
1 MiB gate.  The build is deterministic: two runs write the same
bytes.  Run:  python3 render.py
"""

import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from PIL import Image  # noqa: E402

import layout_v8  # noqa: E402


def render_bytes():
    img = layout_v8.build().convert("RGB")
    q = img.quantize(colors=256, method=Image.MEDIANCUT)
    buf = io.BytesIO()
    q.save(buf, format="PNG", optimize=True)
    return buf.getvalue()


def main():
    data = render_bytes()
    out = os.path.join(HERE, "entry.png")
    with open(out, "wb") as fh:
        fh.write(data)
    print(f"wrote {out} ({len(data)} bytes, "
          f"sha256 {hashlib.sha256(data).hexdigest()})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
