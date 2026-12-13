#!/usr/bin/env python3
"""Turns media-kit.html into assets/guides/true-artistry-media-kit.pdf (one 1280x720 page per slide).

    python3 scripts/make_media_kit_pdf.py
Needs Google Chrome (headless).
"""
import pathlib
import subprocess
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OUT = ROOT / "assets" / "guides" / "true-artistry-media-kit.pdf"

if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        f"--user-data-dir={t}", "--virtual-time-budget=15000",
                        "--run-all-compositor-stages-before-draw", f"--print-to-pdf={OUT}",
                        (ROOT / "media-kit.html").as_uri()], check=True, capture_output=True)
    print("wrote", OUT.relative_to(ROOT))
