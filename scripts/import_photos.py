"""Build the site's photo library from the "True Artistry Wedding Pictures Website" Dropbox folder.
src/images.json lists each photo: its id, Dropbox file name, category and alt text.
Writes assets/img/photos/{i}-{600,1000,1600}.webp and sizes.json. Run: python3 scripts/import_photos.py"""
import json, pathlib, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageOps

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else \
    pathlib.Path.home() / "Library/CloudStorage/Dropbox/True Artistry Wedding Pictures Website"
OUT = ROOT / "assets" / "img" / "photos"
OUT.mkdir(parents=True, exist_ok=True)


def convert(item):
    im = ImageOps.exif_transpose(Image.open(SRC / item["file"])).convert("RGB")
    im.thumbnail((2400, 2400), Image.LANCZOS)  # cap huge camera files before resizing
    for w in (600, 1000, 1600):
        out = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS) if im.width > w else im
        out.save(OUT / f"{item['i']}-{w}.webp", "WEBP", quality=78, method=6)
    return item["i"], [min(im.width, 1600), round(im.height * min(im.width, 1600) / im.width)]


items = json.loads((ROOT / "src" / "images.json").read_text())
for old in OUT.glob("*.webp"):
    old.unlink()
with ThreadPoolExecutor(6) as ex:
    sizes = dict(ex.map(convert, items))
(OUT / "sizes.json").write_text(json.dumps({str(k): sizes[k] for k in sorted(sizes)}))
print("done", len(sizes))
