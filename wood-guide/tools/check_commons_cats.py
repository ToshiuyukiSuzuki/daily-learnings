import urllib.request
import urllib.parse
import json

UA = "wood-guide-bot/1.0"
API = "https://commons.wikimedia.org/w/api.php"

def get_cat(cat, cmtype="subcat|file", limit=200):
    params = {
        "action": "query",
        "format": "json",
        "list": "categorymembers",
        "cmtitle": cat,
        "cmtype": cmtype,
        "cmlimit": str(limit),
    }
    url = API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))

for cat in [
    "Category:Wood by species",
    "Category:Wood samples",
    "Category:Wood grain",
    "Category:Timber",
    "Category:Engineered wood",
    "Category:Laminated timber",
    "Category:Plywood",
    "Category:Oriented strand board",
    "Category:Cross-laminated timber",
    "Category:Laminated veneer lumber",
    "Category:Glued laminated timber",
]:
    try:
        d = get_cat(cat, limit=100)
        members = [m["title"] for m in d.get("query", {}).get("categorymembers", [])]
        print(f"\n=== {cat} ({len(members)}) ===")
        for m in members[:40]:
            print(" ", m)
    except Exception as e:
        print(cat, "ERR:", e)
