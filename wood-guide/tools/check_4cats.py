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

for cat in [
    "Category:Pinus densiflora products",
    "Category:Thujopsis dolabrata var. hondai",
    "Category:Larch wood",
    "Category:Oregon pine",
]:
    d = api_get({
        "action": "query",
        "format": "json",
        "generator": "categorymembers",
        "gcmtitle": cat,
        "gcmtype": "file|subcat",
        "gcmlimit": "50",
        "prop": "imageinfo|categories",
        "iiprop": "url|size|extmetadata",
        "cllimit": "15",
    })
    pages = d.get("query", {}).get("pages", {})
    print(f"\n=== {cat} ({len(pages)}) ===")
    for pid, p in pages.items():
        if p.get("ns") == 14:
            print("  [SUBCAT]", p.get("title"))
            continue
        ii = (p.get("imageinfo") or [{}])[0]
        meta = ii.get("extmetadata", {})
        lic = meta.get("LicenseShortName", {}).get("value", "")
        desc = meta.get("ImageDescription", {}).get("value", "")[:140]
        print(f"  * {p.get('title')} ({ii.get('width')}x{ii.get('height')}) [{lic}]")
        print(f"    desc: {desc}")
    time.sleep(3)
