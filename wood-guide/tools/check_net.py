import urllib.request
import json

urls = [
    "https://commons.wikimedia.org/w/api.php?action=query&meta=siteinfo&format=json",
]

for url in urls:
    req = urllib.request.Request(url, headers={"User-Agent": "wood-guide-bot/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            print(url, resp.status, len(resp.read()))
    except Exception as e:
        print(url, "ERROR:", e)
