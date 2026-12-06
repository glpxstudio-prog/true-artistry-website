"""Download the portfolio photos from the old GoDaddy CDN and save optimized WebP copies.
Run once by the fetch-images workflow; output goes to assets/img/photos/{i}-{w}.webp."""
import io, json, pathlib, urllib.request
from PIL import Image, ImageOps

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://img1.wsimg.com/isteam/ip/b7d46b21-caa1-4774-86a6-b6eaa84c4453"
OUT = ROOT / "assets" / "img" / "photos"
OUT.mkdir(parents=True, exist_ok=True)
sizes = {}
for item in json.loads((ROOT / "src" / "images.json").read_text()):
    i = item["i"]
    if i == 0:
        continue  # old logo, not used
    req = urllib.request.Request(f"{BASE}/{item['file']}/:/rs=w:2000", headers={"User-Agent": "Mozilla/5.0"})
    im = ImageOps.exif_transpose(Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=60).read()))).convert("RGB")
    sizes[i] = im.size
    for w in (600, 1000, 1600):
        out = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS) if im.width > w else im
        out.save(OUT / f"{i}-{w}.webp", "WEBP", quality=78, method=6)
    print(i, im.size, flush=True)
(OUT / "sizes.json").write_text(json.dumps({str(k): v for k, v in sizes.items()}))
print("done", len(sizes))
