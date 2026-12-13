#!/usr/bin/env python3
"""Turns media-kit.html into assets/guides/true-artistry-media-kit.pdf (one 1280x720 page per slide).

    python3 scripts/make_media_kit_pdf.py
Needs Google Chrome (headless) and macOS `sips`.

Chrome stores WebP photos in a PDF losslessly, which makes the file huge. So the photos are
first converted to compressed JPEGs (Chrome embeds JPEGs as they are) and the page is printed
from a temporary copy that points at them.
"""
import pathlib
import re
import subprocess
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OUT = ROOT / "assets" / "guides" / "true-artistry-media-kit.pdf"
QUALITY = "70"  # JPEG quality, 0-100


def to_jpeg(src, tmp):
    dst = tmp / (src.replace("/", "_").rsplit(".", 1)[0] + ".jpg")
    if not dst.exists():
        subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", QUALITY,
                        str(ROOT / src), "--out", str(dst)], check=True, capture_output=True)
    return dst.as_uri()


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        tmp = pathlib.Path(t)
        page = (ROOT / "media-kit.html").read_text()
        page = re.sub(r'src="(assets/img/[^"]+\.webp)"', lambda m: f'src="{to_jpeg(m.group(1), tmp)}"', page)
        page = page.replace("<head>", f'<head>\n<base href="{ROOT.as_uri()}/">', 1)
        html = tmp / "media-kit.html"
        html.write_text(page)
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        f"--user-data-dir={tmp / 'chrome'}", "--virtual-time-budget=15000",
                        "--allow-file-access-from-files", "--run-all-compositor-stages-before-draw",
                        f"--print-to-pdf={OUT}", html.as_uri()], check=True, capture_output=True)
    print(f"wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size / 1e6:.1f} MB)")
