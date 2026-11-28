#!/usr/bin/env python3
"""Harness entry point — The World in One Page, 27 November 2026.

Delivers the front page to the harness output directory
(MAKEFUN_OUTPUT_DIR, "/output" by default): the committed entry.png
is copied there byte for byte.  The page is deterministic, so the
copy is exactly what the drawing code in this repository produces;
if entry.png were missing, the page is rebuilt with that code
(render.py holds the same build as a standalone script).

The repository may be mounted read-only and the interpreter may run
with restricted path flags, so this file first puts its own folder
on sys.path and never writes anywhere but the output directory.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = HERE
    return os.path.join(out_dir, "entry.png")


def main():
    dst = output_path()
    src = os.path.join(HERE, "entry.png")
    if os.path.exists(src):
        shutil.copyfile(src, dst)
    else:
        import render
        data = render.render_bytes()
        with open(dst, "wb") as fh:
            fh.write(data)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
