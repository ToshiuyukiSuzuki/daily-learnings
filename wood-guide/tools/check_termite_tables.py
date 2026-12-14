import urllib.request
from bs4 import BeautifulSoup
import pypdf
import io

urls = {
    "seihoku": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH575pPrnHP0PEIGCwUODMb7eTbHuSqZONDtgPp552RghvrSKwyDxqyDOU5D47Ch8cu06U5OMp5y_B8J_HQhcmeeEjNBpHdisugLyWKaz_4H-SXbxFhRmMwFlIsBWkVrfSsGbIOtvmsFLAv",
    "tochigi": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE2pcVnv803rI4h3JNWYZW2DcjxhDJgYGmOxhpVeIt8qq8MlRjdVdzwqFgZ6KdhtFGRayOvZeoevj2h8Z2J_S0gROVulTp1Lmyuna1NIyExZPgyAsjDze13jsS1838Ey0Bxzt3i_K03RcyniwRXl6YAg9xEFIs=",
    "df": "https://cofi.or.jp/wood-products/douglas-fir/",
}

for k, u in urls.items():
    req = urllib.request.Request(u, headers={"User-Agent": "wood-guide-bot/1.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        raw = r.read()
        fu = r.geturl()
        print(f"=== {k}: {fu} ===")
        if b"%PDF" in raw[:10]:
            reader = pypdf.PdfReader(io.BytesIO(raw))
            for i, p in enumerate(reader.pages):
                t = p.extract_text() or ""
                if any(w in t for w in ["耐朽", "耐蟻", "シロアリ", "ベイヒバ", "ベイスギ"]):
                    print(f"[p{i+1}]", t[:1800])
        else:
            soup = BeautifulSoup(raw, "html.parser")
            for t in soup(["nav", "header", "footer", "script", "style"]):
                t.decompose()
            print(" ".join(soup.get_text(" ", strip=True).split())[:2000])
