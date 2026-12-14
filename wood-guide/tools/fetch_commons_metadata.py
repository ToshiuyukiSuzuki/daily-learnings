import urllib.request
import urllib.parse
import json
import re
import time
from html import unescape

UA = "wood-guide-bot/1.0"
API = "https://commons.wikimedia.org/w/api.php"

def strip_html(s):
    if not s:
        return ""
    s = re.sub(r"<[^>]+>", " ", s)
    s = unescape(s)
    return " ".join(s.split())

def is_allowed_license(lic):
    l = (lic or "").lower().strip()
    if "nc" in l or "nd" in l:
        return False
    return any(k in l for k in ["cc0", "public domain", "cc by", "cc-by"])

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

def extract_pages(data):
    out = []
    for pid, p in data.get("query", {}).get("pages", {}).items():
        if p.get("ns") != 6:
            continue
        ii = (p.get("imageinfo") or [{}])[0]
        mime = ii.get("mime", "")
        if not mime.startswith("image/") or mime == "image/svg+xml":
            continue
        meta = ii.get("extmetadata", {})
        lic = strip_html(meta.get("LicenseShortName", {}).get("value", ""))
        artist = strip_html(meta.get("Artist", {}).get("value", ""))
        desc = strip_html(meta.get("ImageDescription", {}).get("value", ""))
        cats = [c["title"].replace("Category:", "") for c in p.get("categories", [])]
        out.append({
            "title": p.get("title"),
            "page_url": ii.get("descriptionurl"),
            "url": ii.get("url"),
            "width": ii.get("width"),
            "height": ii.get("height"),
            "mime": mime,
            "license": lic,
            "allowed": is_allowed_license(lic),
            "artist": artist,
            "desc": desc[:350],
            "cats": cats,
        })
    return out

FILES = [
    "File:Cryptomeria japonica00.jpg",
    "File:Cryptomeria japonica01.jpg",
    "File:Japanese cypress woods C032473.jpg",
    "File:Hinoki Village wooden wall by Chiayi Forestry District Office 20160326.jpg",
    "File:Thujopsis dolabrata2.jpg",
    "File:Japanese Larch Larix Trunk.JPG",
    "File:Zelkova serrata wood.jpg",
    "File:Castanea crenata - Japanese Chestnut floor.jpg",
    "File:Wood slice from Douglas Fir.JPG",
    "File:Douglasie.jpg",
    "File:Tsuga heterophylla MHNT.BOT.2010.6.78.jpg",
    "File:Wood of Tsuga heterophylla.jpg",
    "File:Wood picea abies.jpg",
    "File:Wood picea abies (horiz).jpg",
    "File:Fichte Holz.JPG",
    "File:Fichtenholz.jpg",
    "File:Fichte Leimholz 2009.jpg",
    "File:Cross-laminated timber (detail).jpg",
    "File:Fichte Dreischichtplatte 2009.jpg",
    "File:Laminated Veneer Lumber.png",
    "File:Spruce wood (2).JPG",
    "File:Spruce plywood.JPG",
    "File:Pine Wood - lumber, table, floor, desk.jpg",
    "File:16 wood samples.jpg",
]

CATS = [
    "Category:Sugi wood",
    "Category:Cupressus nootkatensis (wood)",
    "Category:Thuja plicata (wood)",
    "Category:Pinus sylvestris wood",
    "Category:White oak wood",
    "Category:Oak wood",
    "Category:Glued laminated timber",
    "Category:Plywood",
    "Category:Oriented strand boards",
    "Category:Laminated wood",
    "Category:Cross-laminated timber",
    "Category:Wood samples",
    "Category:Pinus densiflora",
    "Category:Larix kaempferi",
    "Category:Chamaecyparis obtusa",
    "Category:Thujopsis dolabrata",
]

results = {"files": [], "cats": {}}

# Batch files in 1 call
print("Fetching direct file list...")
d = api_get({
    "action": "query",
    "format": "json",
    "titles": "|".join(FILES),
    "prop": "imageinfo|categories",
    "iiprop": "url|size|mime|extmetadata",
    "cllimit": "30",
})
results["files"] = extract_pages(d)
print(f"Direct files: {len(results['files'])}")
time.sleep(2.5)

for cat in CATS:
    print(f"Fetching {cat}...")
    d = api_get({
        "action": "query",
        "format": "json",
        "generator": "categorymembers",
        "gcmtitle": cat,
        "gcmtype": "file",
        "gcmlimit": "30",
        "prop": "imageinfo|categories",
        "iiprop": "url|size|mime|extmetadata",
        "cllimit": "20",
    })
    items = extract_pages(d)
    results["cats"][cat] = items
    print(f"  -> {len(items)} files")
    time.sleep(2.5)

with open("/tmp/commons_verified.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)
print("Saved /tmp/commons_verified.json")
