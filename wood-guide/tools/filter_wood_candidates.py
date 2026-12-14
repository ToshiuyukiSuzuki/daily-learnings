import json

with open("/tmp/commons_verified.json", "r", encoding="utf-8") as f:
    data = json.load(f)

WOOD_KW = ["wood", "timber", "lumber", "plank", "board", "grain", "cross", "section", "cut", "slice", "holz", "brett", "stamm", "floor", "beam", "panel", "veneer", "ply", "osb", "glulam", "laminat", "lvl", "clt", "dreischicht", "leimholz", "cypress", "檜", "杉", "欅", "栗", "楢", "床板", "木材", "木目", "sugi", "hinoki", "oak", "pine", "spruce", "cedar", "hemlock", "fir", "douglas"]

def is_wood_like(it):
    if not it.get("allowed"):
        return False
    blob = (it["title"] + " " + it["desc"] + " " + " ".join(it["cats"])).lower()
    return any(k in blob for k in WOOD_KW)

print("=== DIRECT FILES ===")
for it in data["files"]:
    if it.get("allowed"):
        print(f"  {it['title']} ({it['width']}x{it['height']}) [{it['license']}] artist={it['artist']!r}")
        print(f"    desc: {it['desc'][:140]}")
        print(f"    cats: {', '.join(it['cats'][:6])}")

for cat, items in data["cats"].items():
    matches = [it for it in items if is_wood_like(it)]
    print(f"\n=== {cat} ({len(matches)}/{len(items)}) ===")
    for it in matches[:15]:
        print(f"  {it['title']} ({it['width']}x{it['height']}) [{it['license']}] artist={it['artist']!r}")
        print(f"    desc: {it['desc'][:130]}")
        print(f"    cats: {', '.join(it['cats'][:6])}")
