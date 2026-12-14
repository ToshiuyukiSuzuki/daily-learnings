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

CANDIDATES = {
    "sugi": "File:柳杉木材樣本.jpg",
    "sugi_alt": "File:Cryptomeria japonica01.jpg",
    "hinoki": "File:石井家住宅の床板.jpg",
    "keyaki": "File:Zelkova serrata wood.jpg",
    "kuri": "File:Castanea crenata - Japanese Chestnut floor.jpg",
    "nara": "File:Weißeiche Holz.JPG",
    "beimatsu": "File:Douglasie Holz.JPG",
    "beimatsu_alt": "File:Wood slice from Douglas Fir.JPG",
    "beitsuga": "File:Wood of Tsuga heterophylla.jpg",
    "beihiba": "File:Cedar lumber cedarsolutions.ca.jpg",
    "wrc": "File:Western Redcedar milling 07082008-DSC 6855.jpg",
    "whitewood": "File:Wood picea abies (horiz).jpg",
    "whitewood_alt": "File:Spruce wood (2).JPG",
    "redwood": "File:Pinus sylvestris shelfs.jpg",
    "redwood_alt": "File:Jaarringen pijnboom 1957-2006.jpg",
    "glulam": "File:Fichte Leimholz 2009.jpg",
    "lvl": "File:Marché Pièce de bois.jpg",
    "lvl_alt": "File:Laminated Veneer Lumber.png",
    "clt": "File:Многослойная клееная деревянная панель Райн Александр Дмитриевич.jpg",
    "clt_alt": "File:Fichte Dreischichtplatte 2009.jpg",
    "plywood": "File:Spruce plywood.JPG",
    "osb": "File:Oriented strand board (OSB).jpg",
}

d = api_get({
    "action": "query",
    "format": "json",
    "titles": "|".join(CANDIDATES.values()),
    "prop": "imageinfo|categories",
    "iiprop": "url|size|user|extmetadata",
    "cllimit": "30",
})

by_title = {}
for pid, p in d.get("query", {}).get("pages", {}).items():
    by_title[p.get("title")] = p

out = {}
for k, title in CANDIDATES.items():
    p = by_title.get(title, {})
    ii = (p.get("imageinfo") or [{}])[0]
    meta = ii.get("extmetadata", {})
    artist = strip_html(meta.get("Artist", {}).get("value", ""))
    lic = strip_html(meta.get("LicenseShortName", {}).get("value", ""))
    desc = strip_html(meta.get("ImageDescription", {}).get("value", ""))
    cats = [c["title"].replace("Category:", "") for c in p.get("categories", [])]
    out[k] = {
        "title": title,
        "page_url": ii.get("descriptionurl"),
        "url": ii.get("url"),
        "width": ii.get("width"),
        "height": ii.get("height"),
        "user": ii.get("user"),
        "artist": artist,
        "license": lic,
        "desc": desc,
        "cats": cats,
    }
    print(f"{k:14s} | {title} | {ii.get('width')}x{ii.get('height')} | {lic} | artist={artist!r} | user={ii.get('user')!r}")
    print(f"               | desc={desc[:120]}")
    print(f"               | cats={cats}")

with open("/tmp/chosen_meta.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
