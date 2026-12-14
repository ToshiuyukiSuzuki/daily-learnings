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
                wait = int(e.headers.get("Retry-After", 5)) + attempt * 3
                print(f"  429 rate limited, sleeping {wait}s...")
                time.sleep(wait)
            else:
                raise
    raise RuntimeError("Failed after retries")

def search_commons(query, limit=20):
    data = api_get({
        "action": "query",
        "format": "json",
        "generator": "search",
        "gsrsearch": query,
        "gsrnamespace": "6",
        "gsrlimit": str(limit),
        "prop": "imageinfo|categories",
        "iiprop": "url|size|mime|extmetadata",
        "cllimit": "30",
    })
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
            "desc": desc[:350],
            "cats": cats,
        })
    return results

QUERIES = {
    "sugi": '"Cryptomeria japonica" (wood OR timber OR plank OR board OR grain OR log)',
    "hinoki": '"Chamaecyparis obtusa" (wood OR timber OR plank OR board OR grain OR Hinoki)',
    "hiba": '"Thujopsis dolabrata" (wood OR timber OR plank OR board OR grain OR Hiba)',
    "karamatsu": '"Larix kaempferi" (wood OR timber OR plank OR board OR grain OR larch)',
    "akamatsu": '"Pinus densiflora" (wood OR timber OR plank OR board OR grain OR pine)',
    "keyaki": '"Zelkova serrata" (wood OR timber OR plank OR board OR grain OR Keyaki)',
    "kuri": '"Castanea crenata" (wood OR timber OR plank OR board OR grain OR chestnut)',
    "nara": '("Quercus crispula" OR "Quercus mongolica" OR "Quercus alba") (wood OR timber OR oak)',
    "beimatsu": '"Pseudotsuga menziesii" (wood OR timber OR lumber OR grain OR plank)',
    "beitsuga": '"Tsuga heterophylla" (wood OR timber OR lumber OR grain OR plank)',
    "beihiba": '("Cupressus nootkatensis" OR "Chamaecyparis nootkatensis" OR "Callitropsis nootkatensis" OR "yellow cedar") (wood OR timber OR lumber)',
    "wrc": '"Thuja plicata" (wood OR timber OR lumber OR grain OR plank OR cedar)',
    "whitewood": '"Picea abies" (wood OR timber OR lumber OR grain OR plank OR Fichtenholz)',
    "redwood": '"Pinus sylvestris" (wood OR timber OR lumber OR grain OR plank OR Kiefernholz)',
    "spf": '("Spruce-pine-fir" OR "SPF lumber" OR "dimensional lumber" OR "2x4 lumber")',
    "glulam": '("Glued laminated timber" OR "Glulam")',
    "lvl": '"Laminated veneer lumber"',
    "clt": '"Cross-laminated timber"',
    "plywood": '("Structural plywood" OR "Plywood" wood)',
    "osb": '"Oriented strand board"',
}

all_res = {}
for sid, q in QUERIES.items():
    try:
        res = search_commons(q, limit=20)
        all_res[sid] = res
        print(f"{sid}: {len(res)} candidates")
    except Exception as e:
        print(f"{sid}: ERR {e}")
        all_res[sid] = []
    time.sleep(1.5)

with open("/tmp/commons_candidates.json", "w", encoding="utf-8") as f:
    json.dump(all_res, f, ensure_ascii=False, indent=2)
print("Saved /tmp/commons_candidates.json")
