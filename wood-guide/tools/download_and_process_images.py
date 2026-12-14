import json
import os
import time
import urllib.request
from io import BytesIO
from PIL import Image, ImageOps

UA = "wood-guide-bot/1.0"

with open("/tmp/chosen_meta.json", "r", encoding="utf-8") as f:
    meta = json.load(f)

PICKS = {
    "sugi": "sugi",
    "hinoki": "hinoki",
    "keyaki": "keyaki",
    "kuri": "kuri",
    "nara": "nara",
    "beimatsu": "beimatsu",
    "beitsuga": "beitsuga",
    "beihiba": "beihiba",
    "wrc": "wrc",
    "whitewood": "whitewood",
    "redwood": "redwood_alt",
    "glulam": "glulam",
    "lvl": "lvl",
    "clt": "clt",
    "plywood": "plywood",
    "osb": "osb",
}

os.makedirs("img", exist_ok=True)
os.makedirs("/tmp/img_alts", exist_ok=True)

def download_bytes(url):
    # strip tracking query params if present
    clean_url = url.split("?")[0]
    for attempt in range(5):
        req = urllib.request.Request(clean_url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 429:
                wait = int(e.headers.get("Retry-After", 10)) + attempt * 5
                print(f"  429 sleeping {wait}s...")
                time.sleep(wait)
            else:
                raise
    raise RuntimeError("Failed download")

def save_resized_jpg(raw_bytes, out_path):
    im = Image.open(BytesIO(raw_bytes))
    im = ImageOps.exif_transpose(im)
    if im.mode != "RGB":
        im = im.convert("RGB")
    max_w = 800
    for target_w in [800, 720, 640, 560]:
        w, h = im.size
        if w > target_w:
            new_h = round(h * (target_w / w))
            resized = im.resize((target_w, new_h), Image.Resampling.LANCZOS)
        else:
            resized = im
        resized.save(out_path, format="JPEG", quality=80, optimize=True)
        sz = os.path.getsize(out_path)
        if sz <= 120 * 1024:
            return resized.size, sz
    return resized.size, os.path.getsize(out_path)

for sid, mkey in PICKS.items():
    info = meta[mkey]
    url = info["url"]
    out_path = f"img/{sid}.jpg"
    print(f"Downloading {sid} from {info['title']}...")
    raw = download_bytes(url)
    dims, sz = save_resized_jpg(raw, out_path)
    print(f"  -> saved {out_path}: {dims[0]}x{dims[1]}, {sz} bytes ({sz/1024:.1f} KB)")
    time.sleep(1.0)
