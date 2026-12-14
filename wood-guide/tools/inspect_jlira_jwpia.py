import urllib.request
import pypdf
import io

for name, url in [
    ("jlira", "https://www.jlira.jp/data/jas_file2312.pdf"),
    ("jwpia", "http://www.jwpia.or.jp/files/libs/122/202109021715028575.pdf"),
]:
    req = urllib.request.Request(url, headers={"User-Agent": "wood-guide-bot/1.0"})
    raw = urllib.request.urlopen(req, timeout=20).read()
    reader = pypdf.PdfReader(io.BytesIO(raw))
    print(f"=== {name} ({len(reader.pages)} pages) ===")
    for i, p in enumerate(reader.pages):
        txt = p.extract_text() or ""
        if name == "jlira":
            if i >= 6 or "無等級" in txt or "第五" in txt or "第六" in txt or "くり" in txt:
                print(f"--- jlira p{i+1} ---")
                print(txt)
        else:
            if any(k in txt for k in ["D1", "耐朽", "耐蟻", "表", "ヒバ", "シロアリ", "心材"]):
                print(f"--- jwpia p{i+1} ---")
                print(txt[:2500])
