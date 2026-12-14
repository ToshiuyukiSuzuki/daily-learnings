import urllib.request
import urllib.parse
import json
import time

UA = "wood-guide-bot/1.0"
API = "https://commons.wikimedia.org/w/api.php"

def api_get(params):
    url = API + "?" + urllib.parse.urlencode(params)
    for attempt in range(5):
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=25) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code == 429:
                wait = int(e.headers.get("Retry-After", 15)) + attempt * 10
                print(f"  429 sleeping {wait}s...")
                time.sleep(wait)
            else:
                raise
    return {}

FILES = [
    "File:Thujopsis dolabrata2.jpg",
    "File:Zelkova serrata wood.jpg",
    "File:Japanese cypress woods C032473.jpg",
    "File:石井家住宅の床板.jpg",
    "File:Japanese Larch Larix Trunk.JPG",
    "File:Yellow Cedar (being used for this pole) is harder and denser than the Red Cedar traditionally used in poles.-(26458840-b1b6-447d-8c17-9b9bf6e4b612).JPG",
    "File:1956. Detail of Phloeosinus spp. egg gallery and larval mines on wood surface of Chamaecyparis nootkatensis. (34029295924).jpg",
    "File:Lumber Stacked in Yard - Biei - Hokkaido - Japan (48028560446).jpg",
    "File:Stacked Lumber (53832000192).jpg",
    "File:Lumber stack in Picture Rocks.jpg",
]

d = api_get({
    "action": "query",
    "format": "json",
    "titles": "|".join(FILES),
    "prop": "imageinfo|categories|revisions",
    "iiprop": "url|size|user|extmetadata",
    "rvprop": "content",
    "rvslots": "main",
    "cllimit": "20",
})

for pid, p in d.get("query", {}).get("pages", {}).items():
    print("\n===", p.get("title"), "===")
    ii = (p.get("imageinfo") or [{}])[0]
    print("  uploader user:", ii.get("user"), "size:", ii.get("width"), "x", ii.get("height"))
    meta = ii.get("extmetadata", {})
    print("  Artist:", meta.get("Artist", {}).get("value", ""))
    print("  LicenseShortName:", meta.get("LicenseShortName", {}).get("value", ""))
    print("  cats:", [c["title"] for c in p.get("categories", [])])
    revs = p.get("revisions") or []
    if revs:
        wt = revs[0].get("slots", {}).get("main", {}).get("*", "")
        print("  wikitext:", wt[:450].replace("\n", " | "))
