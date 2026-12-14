import json

with open("/tmp/commons_verified.json", "r", encoding="utf-8") as f:
    data = json.load(f)

def show(label, items):
    print(f"\n================ {label} ({len(items)}) ================")
    for it in items:
        if not it.get("allowed"):
            print(f"  [SKIP LIC {it.get('license')}] {it['title']}")
            continue
        print(f"  * {it['title']} ({it['width']}x{it['height']}) [{it['license']}] by {it['artist']}")
        print(f"    page: {it['page_url']}")
        print(f"    url : {it['url']}")
        print(f"    desc: {it['desc'][:180]}")
        print(f"    cats: {', '.join(it['cats'][:8])}")

show("DIRECT FILES", data["files"])
for cat, items in data["cats"].items():
    show(cat, items)
