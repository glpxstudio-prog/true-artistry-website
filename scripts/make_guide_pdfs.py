#!/usr/bin/env python3
"""Turns the client guides into branded PDFs in assets/guides/.

Run after `python3.12 build.py`:
    python3.12 scripts/make_guide_pdfs.py
Needs Google Chrome (headless). Writes one PDF per guide plus one with all of them.
The print look lives in the @media print block at the end of assets/css/style.css.
"""
import html
import pathlib
import re
import subprocess
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "guides"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SITE = "true-artistry.com"

GUIDES = [  # (page, pdf name)
    ("bride-preview.html", "true-artistry-01-preview-preparation.pdf"),
    ("bride-final-details.html", "true-artistry-02-final-details.pdf"),
    ("bride-party.html", "true-artistry-03-bridal-party-guide.pdf"),
    ("bride-morning.html", "true-artistry-04-wedding-morning.pdf"),
]
ALL = "true-artistry-bridal-guides.pdf"


def select_to_boxes(m):
    """A dropdown can't be filled in on paper: show its options as tick boxes."""
    opts = [html.unescape(o) for o in re.findall(r"<option>(.*?)</option>", m.group(0))]
    return '<div class="print-opts">' + "".join(f"<span>&#9744; {html.escape(o)}</span>" for o in opts) + "</div>"


def printable(src, page):
    s = src.replace('loading="lazy"', 'loading="eager"')
    s = s.replace("<head>", f'<head>\n<base href="{ROOT.as_uri()}/">', 1)
    s = re.sub(r'type="(date|time)"', 'type="text"', s)  # blank box on paper, not mm/dd/yyyy
    s = s.replace('<div class="inner wrap"><span class="label">',
                  '<div class="inner wrap"><img class="print-logo" src="assets/img/logo-wordmark-light.svg" alt="True Artistry">'
                  '<span class="label">')
    s = re.sub(r"<select\b.*?</select>", select_to_boxes, s, flags=re.S)
    online = f"{SITE}/{page[:-5]}"
    s = s.replace('<div class="actions mt-m"><button',
                  f'<p class="print-note">Prefer to fill it in online? Go to <strong>{online}</strong>, '
                  'or snap a photo of this page and text it to 407-738-1155.</p><div class="actions mt-m"><button')
    return s


def main_of(src):
    return re.search(r'<main id="main">(.*)</main>', src, re.S).group(1)


def render(html_text, pdf, tmp):
    f = tmp / (pdf + ".html")
    f.write_text(html_text)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--user-data-dir={tmp / 'chrome'}", "--virtual-time-budget=15000",
                    "--run-all-compositor-stages-before-draw", f"--print-to-pdf={OUT / pdf}", f.as_uri()],
                   check=True, capture_output=True)
    print("wrote", (OUT / pdf).relative_to(ROOT))


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        tmp = pathlib.Path(t)
        pages = {p: printable((ROOT / p).read_text(), p) for p, _ in GUIDES}
        for p, pdf in GUIDES:
            render(pages[p], pdf, tmp)
        # One file with everything: the hub as a cover, then each guide from a new page.
        hub = printable((ROOT / "bride.html").read_text(), "bride.html")
        rest = "".join(f'<div style="break-before:page"></div>{main_of(pages[p])}' for p, _ in GUIDES)
        combined = hub.replace("</main>", rest + "</main>", 1)
        render(combined, ALL, tmp)
