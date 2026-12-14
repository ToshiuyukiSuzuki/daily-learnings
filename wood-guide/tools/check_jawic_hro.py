import urllib.request
from bs4 import BeautifulSoup

urls = [
    "https://www.jawic.or.jp/woods/sch.php?nam0=ousyu",
    "https://www.jawic.or.jp/woods/sch.php?nam0=beihiba",
    "https://www.jawic.or.jp/qanda/index.php?no=13",
    "https://www.hro.or.jp/forest/research/fpri/koho/default/doumoku-index/eu-touhi.html",
    "https://www.hro.or.jp/forest/research/fpri/koho/default/doumoku-index/mizunara.html",
    "https://cofi.or.jp/wood-products/spf/",
    "https://cofi.or.jp/wood-products/hem-fir/",
    "https://cofi.or.jp/wood-products/douglas-fir/",
    "https://cofi.or.jp/wood-products/western-red-cedar/",
    "https://www.lvl.ne.jp/",
    "https://clta.jp/",
    "https://www.syuseizai.com/",
]

for u in urls:
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "wood-guide-bot/1.0"})
        with urllib.request.urlopen(req, timeout=15) as r:
            raw = r.read()
            soup = BeautifulSoup(raw, "html.parser")
            for tag in soup(["nav", "header", "footer", "script", "style"]):
                tag.decompose()
            main = soup.find("main") or soup.find(id="main") or soup.find(class_="main") or soup.body or soup
            txt = " ".join(main.get_text(" ", strip=True).split())
            print(f"\n=== {r.geturl()} ({r.status}) ===")
            print(txt[:1000])
    except Exception as e:
        print(f"\n=== {u}: ERR {e} ===")
