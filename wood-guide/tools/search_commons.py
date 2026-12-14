import urllib.request
import urllib.parse
import json
import re
import time
from html import unescape

UA = "wood-guide-bot/1.0"
API = "https://commons.wikimedia.org/w/api.php"

ALLOWED_LICENSES = [
    "cc0", "public domain", "pd-", "cc-by-", "cc by ", "cc by-sa", "cc-by-sa"
]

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

def search_commons(query, limit=12):
    params = {
        "action": "query",
        "format": "json",
        "generator": "search",
        "gsrsearch": query,
        "gsrnamespace": "6",
        "gsrlimit": str(limit),
        "prop": "imageinfo|categories",
        "iiprop": "url|size|mime|extmetadata",
        "cllimit": "30",
    }
    url = API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.loads(r.read().decode("utf-8"))
    pages = data.get("query", {}).get("pages", {})
    results = []
    for pid, p in pages.items():
        ii = (p.get("imageinfo") or [{}])[0]
        mime = ii.get("mime", "")
        if not mime.startswith("image/") or mime == "image/svg+xml":
            continue
        meta = ii.get("extmetadata", {})
        lic = strip_html(meta.get("LicenseShortName", {}).get("value", ""))
        if not is_allowed_license(lic):
            continue
        artist = strip_html(meta.get("Artist", {}).get("value", ""))
        desc = strip_html(meta.get("ImageDescription", {}).get("value", ""))
        cats = [c["title"].replace("Category:", "") for c in p.get("categories", [])]
        results.append({
            "title": p.get("title"),
            "page_url": ii.get("descriptionurl"),
            "url": ii.get("url"),
            "width": ii.get("width"),
            "height": ii.get("height"),
            "mime": mime,
            "license": lic,
            "artist": artist,
            "desc": desc[:300],
            "cats": cats,
        })
    return results

QUERIES = {
    "sugi": ['"Cryptomeria japonica" wood', 'Cryptomeria japonica timber', 'Cryptomeria japonica grain', 'Sugi wood'],
    "hinoki": ['"Chamaecyparis obtusa" wood', 'Chamaecyparis obtusa timber', 'Hinoki wood'],
    "hiba": ['"Thujopsis dolabrata" wood', 'Thujopsis dolabrata timber', 'Thujopsis dolabrata'],
    "karamatsu": ['"Larix kaempferi" wood', 'Larix kaempferi timber', 'Japanese larch wood'],
    "akamatsu": ['"Pinus densiflora" wood', 'Pinus densiflora timber', 'Pinus densiflora trunk'],
    "keyaki": ['"Zelkova serrata" wood', 'Zelkova serrata timber', 'Keyaki wood'],
    "kuri": ['"Castanea crenata" wood', 'Castanea crenata timber', 'Castanea crenata'],
    "nara": ['"Quercus crispula" wood', '"Quercus mongolica" wood', '"Quercus alba" wood', 'Quercus wood grain'],
    "beimatsu": ['"Pseudotsuga menziesii" wood', 'Douglas fir wood grain', 'Douglas fir lumber'],
    "beitsuga": ['"Tsuga heterophylla" wood', 'Western hemlock wood'],
    "beihiba": ['"Cupressus nootkatensis" wood', '"Chamaecyparis nootkatensis" wood', '"Callitropsis nootkatensis" wood', 'Yellow cedar wood'],
    "wrc": ['"Thuja plicata" wood', 'Western red cedar wood', 'Thuja plicata lumber'],
    "whitewood": ['"Picea abies" wood', 'Picea abies timber', 'Norway spruce wood'],
    "redwood": ['"Pinus sylvestris" wood', 'Pinus sylvestris timber', 'Scots pine wood'],
    "spf": ['Spruce pine fir lumber', 'SPF lumber', 'Dimensional lumber 2x4'],
    "glulam": ['Glued laminated timber', 'Glulam beam'],
    "lvl": ['Laminated veneer lumber', 'LVL beam wood'],
    "clt": ['Cross-laminated timber', 'Cross laminated timber'],
    "plywood": ['Structural plywood', 'Plywood sheets'],
    "osb": ['Oriented strand board', 'OSB board'],
}

all_res = {}
for sid, qlist in QUERIES.items():
    seen = {}
    for q in qlist:
        try:
            res = search_commons(q, limit=10)
            for r in res:
                seen[r["title"]] = r
        except Exception as e:
            print(sid, q, "ERR:", e)
        time.sleep(0.2)
    all_res[sid] = list(seen.values())
    print(f"{sid}: {len(all_res[sid])} candidates")

with open("/tmp/commons_candidates.json", "w", encoding="utf-8") as f:
    json.dump(all_res, f, ensure_ascii=False, indent=2)
print("Saved /tmp/commons_candidates.json")
