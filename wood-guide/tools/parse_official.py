import pypdf
import re
from bs4 import BeautifulSoup

print("=== HOKKAIDO DENSITY PDF ===")
reader = pypdf.PdfReader("/tmp/hokkaido_density.pdf")
print("Pages:", len(reader.pages))
for i, page in enumerate(reader.pages):
    print(f"--- Page {i+1} ---")
    print(page.extract_text())

print("\n=== MLIT 1452 PDF (pages with 第五 or 無等級材) ===")
reader2 = pypdf.PdfReader("/tmp/mlit_1452.pdf")
print("Total pages in mlit_1452:", len(reader2.pages))
for i, page in enumerate(reader2.pages):
    txt = page.extract_text() or ""
    if "無等級" in txt or "第五" in txt or "くり、なら" in txt or "あかまつ" in txt or "1452" in txt or "１４５２" in txt:
        print(f"--- MLIT Page {i+1} ---")
        print(txt[:3000])

print("\n=== WOOD RESCUE HTML ===")
with open("/tmp/wood_rescue.html", "r", encoding="utf-8", errors="ignore") as f:
    soup = BeautifulSoup(f.read(), "html.parser")
    text = soup.get_text("\n", strip=True)
    print(text[:4000])
