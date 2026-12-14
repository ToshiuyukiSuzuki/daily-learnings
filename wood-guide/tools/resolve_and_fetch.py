import urllib.request
from bs4 import BeautifulSoup
import pypdf
import io

urls = {
    "jlira": "https://www.jlira.jp/data/jas_file2312.pdf",
    "jwpia_1": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF23IjhL6xWYG_7A9fNz7fsC0dthVP1RJ7DoMa6Z38kOHi7qvaEdBNeN2kbICFlnB2YCB-PTXCxYghIOvjmopSluY8wAO4Ty-cGeZDLbgAE7W0HaMoi1G87F824CZBcyncnhqsUyAG9ytwx0tb7_uWLPA==",
    "jwpia_2": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE-qtyT5frrYCmbfGarBZoAz8kHJ9judlSTk7-IJRQCpRAHXZoyNF2jSrJ59Z1TujE2EXGNzjlIkznvKDWffpVQ6b1BtfkooxwetxNVrIEwKRPxIsn-_j2n6PMNBDxnXHGxgypOe-my11l9xwLDNwnglmE=",
    "sakura": "http://officewhite.sakura.ne.jp/architecture05.html",
    "tokushima": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEoayauaHumneGcBylKlrtV1ar-OO7w17PdZTwqw3KpDuLxpH4A53MI_WLEzYsNl-ac9RE3q1kB7mHBECCDhMl5ajTPt1pSO_P43Qd975mAL6EcUmpC5YfRlDMZBYswU4WhfcaOpCZT9qAnSkMusUqI",
    "hro": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHidR_xtiJdlDgu3EFA4kW4-kLUZaa0cLK9CB60zGZ-QDqr0_D7-SsPgZoSXI5043flhmVlIAwH2u7xvesm5XK01xklOhM3-QSjfnsDcxpzLN1mlQiVdVbFaYOGXMIQsihE4VQ5pQ==",
    "1452_seesaa": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGc3cDo6V_EqeWjg4QOedEtc3pRBksJzlHHTXOC7F4f0cSloEmtkt1-EDmljcQOravvTioLz2axYxTfFyJQFtwCl18-6OlG54gnkAFdQ9yIQJVGt18-968NIgz0_9_xlWSOngC6VOd5KMVjOA==",
    "1452_main": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH3ULGE20MLyh18TSv3p6L2jilVOdPxRCFRktXh8Cjwg-nwHibk8IMHApL2oQDONz1pxs3Z-JhrBglbO2zljWDzciYT7kWlKIJVCirbarkmNbkGctHf-3LH5IxRC_23iU4rzw1i",
    "1452_mlit": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEjySVBwvhXVHHHnScLTnZZPqWuOVtmTvY7AxcTcm7VdpKeUH_IAd_7EfMBVLl-_ZNoqVWcazFFYCGYInXGNEX7lWF2d7QxhuHfI92RbJZjnO_y2LkZL3iKPmsrZT_joFFkcoQD7NAtBcm5",
    "jwood": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGV6ItT0rdEqxQpuqAhFpIRc4dQU-G-ctCXUxAKrcnB0DFU1QKao62qwgwc_SXuQ7aND814UoCirlwi5FqF1uq7evZZm6TBkbFHkFiMORbXJq_R-tdyMX-ZtRfWs7IOb6tByefX78oEhjpxMCKjBtN86wmD",
    "lvl": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFw-DXauzNJBh4DLVftcl6R6vXmOrlJ6jrIcJnGBoAj2_DnM1DBZqi6e0DX1n8CZb_c_18V-Xl89TSUWUghf8kFmgEnUvJzmBhZmkD7",
    "clta": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQELwLBWM115-mxtvFu08DhOpvFIDtHmPCt1Hk30YoGI5Ja9op6HYsbVGmoEBidh4X7AKJD_slM9tnUD4enOE4Ot6jUgC8hwc15v",
    "jpma": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE1Mjb5AlLlkiRZQyXO0QwZru6po_H3TCj79aEV9wo8K7X1lL9l_zBrNlhPnWMyBexeQSUEBKO0dPzxLV8yCH2HVB3_6FOCAkykrw==",
    "cofi": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFirGkYh-GN9-7xFUhtAcLZmeYq6OoeZeh2nN9OX-YqkOwV2Nl3Kr7k0pRQmst-3ZBm1oH1mY0gtP6nvhAIjFqqNlsGtH6KTB_vw9Njl7AsxxThhAhY_raWtrhN",
}

for k, u in urls.items():
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "wood-guide-bot/1.0"})
        with urllib.request.urlopen(req, timeout=15) as r:
            final_url = r.geturl()
            ct = r.headers.get("Content-Type", "")
            raw = r.read()
            print(f"\n=== {k}: {final_url} ({ct}, {len(raw)} bytes) ===")
            if "pdf" in ct or final_url.endswith(".pdf"):
                reader = pypdf.PdfReader(io.BytesIO(raw))
                for pi, page in enumerate(reader.pages[:8]):
                    t = page.extract_text() or ""
                    if any(w in t for w in ["無等級", "くり", "けやき", "あかまつ", "スギ", "ヒノキ", "密度", "比重", "耐朽"]):
                        print(f"[p{pi+1}]", t[:1500])
            else:
                soup = BeautifulSoup(raw, "html.parser")
                txt = soup.get_text("\n", strip=True)
                print(txt[:2000])
    except Exception as e:
        print(f"\n=== {k}: ERR {e} ===")
