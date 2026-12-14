import urllib.request
from bs4 import BeautifulSoup
import json

targets = {
    "sugi": "https://www.jawic.or.jp/woods/sch.php?nam0=sugi",
    "hinoki": "https://www.jawic.or.jp/woods/sch.php?nam0=hinoki",
    "hiba": "https://www.jawic.or.jp/woods/sch.php?nam0=hiba",
    "karamatsu": "https://www.jawic.or.jp/woods/sch.php?nam0=karamatsu",
    "akamatsu": "https://www.jawic.or.jp/woods/sch.php?nam0=akamatsu",
    "keyaki": "https://www.jawic.or.jp/woods/sch.php?nam0=keyaki",
    "kuri": "https://www.jawic.or.jp/woods/sch.php?nam0=kuri",
    "nara": "https://www.jawic.or.jp/woods/sch.php?nam0=mizunara",
    "beimatsu": "https://www.jawic.or.jp/woods/sch.php?nam0=beimatsu",
    "beitsuga": "https://www.jawic.or.jp/woods/sch.php?nam0=beitsuga",
    "beihiba": "https://www.jawic.or.jp/woods/sch.php?nam0=beihiba",
    "wrc": "https://www.jawic.or.jp/woods/sch.php?nam0=beisugi",
    "whitewood_hro": "https://www.hro.or.jp/forest/research/fpri/koho/default/doumoku-index/eu-touhi.html",
    "redwood": "https://www.jawic.or.jp/woods/sch.php?nam0=ousyu",
    "supurusu": "https://www.jawic.or.jp/woods/sch.php?nam0=supurusu",
    "lodgepole": "https://www.jawic.or.jp/woods/sch.php?nam0=rozzi",
}

out = {}
for k, u in targets.items():
    req = urllib.request.Request(u, headers={"User-Agent": "wood-guide-bot/1.0"})
    raw = urllib.request.urlopen(req, timeout=15).read()
    soup = BeautifulSoup(raw, "html.parser")
    for tag in soup(["nav", "header", "footer", "script", "style"]):
        tag.decompose()
    main = soup.find(id="main") or soup.find("main") or soup.find(class_="contents") or soup.body
    txt = "\n".join(line.strip() for line in main.get_text("\n").splitlines() if line.strip())
    out[k] = {"url": u, "text": txt[:2500]}

with open("/tmp/jawic_species.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
print("Saved /tmp/jawic_species.json", len(out))
