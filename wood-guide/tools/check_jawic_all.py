import urllib.request
from bs4 import BeautifulSoup
import re

url = "https://www.jawic.or.jp/woods/sch.php?nam0=ousyu"
req = urllib.request.Request(url, headers={"User-Agent": "wood-guide-bot/1.0"})
raw = urllib.request.urlopen(req, timeout=15).read()
soup = BeautifulSoup(raw, "html.parser")
links = []
for a in soup.find_all("a", href=True):
    if "sch.php?nam0=" in a["href"] or "/woods/" in a["href"]:
        links.append((a.get_text(strip=True), a["href"]))
for text, href in links:
    print(f"{text} -> {href}")
