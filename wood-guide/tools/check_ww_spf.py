import urllib.request
from bs4 import BeautifulSoup

for u in [
    "https://www.hro.or.jp/forest/research/fpri/koho/default/doumoku-index/eu-touhi.html",
    "https://cofi.or.jp/wood-products/spf/",
    "https://cofi.or.jp/wood-products/hem-fir/",
    "https://cofi.or.jp/wood-products/douglas-fir/",
    "https://cofi.or.jp/wood-products/western-red-cedar/",
]:
    req = urllib.request.Request(u, headers={"User-Agent": "wood-guide-bot/1.0"})
    raw = urllib.request.urlopen(req, timeout=15).read()
    soup = BeautifulSoup(raw, "html.parser")
    for t in soup(["nav", "header", "footer", "script", "style"]):
        t.decompose()
    print(f"=== {u} ===")
    for tbl in soup.find_all("table"):
        print("TABLE:", tbl.get_text(" | ", strip=True))
    txt = soup.get_text(" ", strip=True)
    for kw in ["比重", "密度", "0.", "耐朽", "シロアリ", "特徴"]:
        idx = txt.find(kw)
        if idx != -1:
            print(f"  [{kw}]:", txt[max(0, idx-60):idx+180])
