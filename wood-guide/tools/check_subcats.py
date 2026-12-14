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

# 1. Check File:Cedar lumber cedarsolutions.ca.jpg and File:2 By 4 Clue Stick.jpg
d = api_get({
    "action": "query",
    "format": "json",
    "titles": "File:Cedar lumber cedarsolutions.ca.jpg|File:2 By 4 Clue Stick.jpg|File:16 wood samples.jpg",
    "prop": "imageinfo|categories|revisions",
    "iiprop": "url|size|user|extmetadata",
    "rvprop": "content",
    "rvslots": "main",
    "cllimit": "20",
})
for pid, p in d.get("query", {}).get("pages", {}).items():
    print("\n===", p.get("title"), "===")
    ii = (p.get("imageinfo") or [{}])[0]
    print("  url:", ii.get("url"), "size:", ii.get("width"), "x", ii.get("height"))
    meta = ii.get("extmetadata", {})
    print("  Artist:", meta.get("Artist", {}).get("value", ""))
    print("  Lic:", meta.get("LicenseShortName", {}).get("value", ""))
    print("  cats:", [c["title"] for c in p.get("categories", [])])
    revs = p.get("revisions") or []
    if revs:
        print("  wt:", revs[0].get("slots", {}).get("main", {}).get("*", "")[:350].replace("\n", " | "))

time.sleep(3)

# 2. Check subcategories of Wood by species & Softwood & Larix kaempferi & Pinus densiflora & Thujopsis dolabrata
for cat in [
    "Category:Wood by species",
    "Category:Softwood",
    "Category:Pinus densiflora",
    "Category:Larix kaempferi",
    "Category:Thujopsis dolabrata",
]:
    d = api_get({
        "action": "query",
        "format": "json",
        "list": "categorymembers",
        "cmtitle": cat,
        "cmtype": "subcat",
        "cmlimit": "200",
    })
    subcats = [m["title"] for m in d.get("query", {}).get("categorymembers", [])]
    print(f"\n=== SUBCATS of {cat} ({len(subcats)}) ===")
    for s in subcats:
        if cat == "Category:Wood by species":
            if any(k in s.lower() for k in ["larix", "pinus", "thujopsis", "chamaecyparis", "cupressus", "xanthocyparis", "callitropsis", "zelkova", "castanea", "quercus", "picea", "tsuga", "thuja", "pseudotsuga", "cryptomeria"]):
                print(" ", s)
        else:
            print(" ", s)
    time.sleep(3)
