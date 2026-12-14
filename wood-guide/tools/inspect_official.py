import urllib.request
import subprocess
import tempfile
import os

for mod in ["pypdf", "PyPDF2", "fitz", "pdfplumber", "pdfminer"]:
    try:
        __import__(mod)
        print("HAS MOD:", mod)
    except ImportError:
        pass

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "wood-guide-bot/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read()

for name, url in [
    ("mlit_1452.pdf", "https://www.mlit.go.jp/gobuild/content/001888858.pdf"),
    ("hokkaido_density.pdf", "https://www.pref.hokkaido.lg.jp/fs/6/5/1/9/5/1/3/_/%E6%A8%B9%E7%A8%AE%E5%88%A5%E3%81%AE%E6%B0%97%E4%B9%BE%E5%AF%86%E5%BA%A6%E3%81%AE%E5%80%A4%E3%81%AE%E4%BE%8B.pdf"),
    ("wood_rescue.html", "https://www.wood-rescue.or.jp/mokuzai-taikyu/"),
    ("ffpri_db.html", "https://db.ffpri.go.jp/WoodDB/index.html"),
]:
    try:
        data = fetch(url)
        path = os.path.join("/tmp", name)
        with open(path, "wb") as f:
            f.write(data)
        print("SAVED", path, len(data))
    except Exception as e:
        print("ERR", name, e)
