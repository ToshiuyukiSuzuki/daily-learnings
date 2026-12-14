import urllib.request
from bs4 import BeautifulSoup
import pypdf
import io
import json

urls = {
    "nilim": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQER3wCLhNG5VR6d1j2F1ogzBh8edHYx2KIDvpU2140RA2L2Fsq3mnWom84SCxP0ziZ8yhCTKWvDselQ_sRCKlIIajrLvEBaV6Y4dBSW149f79QZH31yfEH8D-NhxFFTvS1-I5bv9eCAHl4Uvva8LoxbmT_fDjKNLvg=",
    "seihoku": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH575pPrnHP0PEIGCwUODMb7eTbHuSqZONDtgPp552RghvrSKwyDxqyDOU5D47Ch8cu06U5OMp5y_B8J_HQhcmeeEjNBpHdisugLyWKaz_4H-SXbxFhRmMwFlIsBWkVrfSsGbIOtvmsFLAv",
    "tochigi": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE2pcVnv803rI4h3JNWYZW2DcjxhDJgYGmOxhpVeIt8qq8MlRjdVdzwqFgZ6KdhtFGRayOvZeoevj2h8Z2J_S0gROVulTp1Lmyuna1NIyExZPgyAsjDze13jsS1838Ey0Bxzt3i_K03RcyniwRXl6YAg9xEFIs=",
    "hokkaido_dur": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHPBig60VZ2G72LOn0hWf_UifSmgWmDsX7j7WBDevp6Vjy_4IY3G7PaW_WMfrtOmwDmpj0_3NVzwwidS7aTvCt0RcoUivvhP_RVJ7OtaQyb8FQdyEWkJZ79GYpVlG6XQrnjwZmmTrkHXgiNIlyVd3OghcLIICq01r5getWImqpM2rdtfMtH3WDpV122yv9sZWhFb5AEws7JBSRWEfuwdvGa63C35h09NfltV4xThTHx_nsOS8QWenAV10_o35ewbTKfro5Uubuf1ZH4GILJycBcRd0hfs4qHG2oEQ==",
}

for k, u in urls.items():
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "wood-guide-bot/1.0"})
        with urllib.request.urlopen(req, timeout=15) as r:
            raw = r.read()
            fu = r.geturl()
            print(f"\n=== {k}: {fu} ===")
            if fu.endswith(".pdf") or b"%PDF" in raw[:10]:
                reader = pypdf.PdfReader(io.BytesIO(raw))
                for pi, p in enumerate(reader.pages):
                    t = p.extract_text() or ""
                    if any(w in t for w in ["耐朽", "耐蟻", "シロアリ", "ベイスギ", "ベイヒバ", "スギ"]):
                        print(f"[p{pi+1}]", t[:1500])
            else:
                soup = BeautifulSoup(raw, "html.parser")
                print(soup.get_text(" ", strip=True)[:1500])
    except Exception as e:
        print(f"\n=== {k}: ERR {e} ===")
