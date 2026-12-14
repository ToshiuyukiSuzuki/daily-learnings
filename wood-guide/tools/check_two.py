import urllib.request
from bs4 import BeautifulSoup

for k, u in [
    ("fairwood", "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEPTap1WS9kLvBjj0VsiLFRooudp6s64WJuVHC5u8OV66-ZNGodrbQkDIoiKTbs-TPu38o6vb80bHipJRz-l4blvzGZ1UNQuMVTD7EDhkQTnJA3f5d8rM8LCOHBtN_DwAWqRJBv0bNlIqZOssOI4g=="),
    ("cofi_ply", "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFWRxx9NyHKcl7WxxgWQKvWBMgsxgs-3U2xmr_QbsCzcZNwTvYcG3kf4BkqYJJMT4nve32tOd-IXi4VMZqoUHLqSdcG5ilAiv08cVeIhvnxrvP2l7VH67d3PDd7"),
]:
    req = urllib.request.Request(u, headers={"User-Agent": "wood-guide-bot/1.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        soup = BeautifulSoup(r.read(), "html.parser")
        print(f"=== {k}: {r.geturl()} ===")
        print(" ".join(soup.get_text(" ", strip=True).split())[:1000])
