import json

EXPECTED = [
    ("sugi", "スギ", "国産・針葉樹"),
    ("hinoki", "ヒノキ", "国産・針葉樹"),
    ("hiba", "ヒバ（青森ヒバ）", "国産・針葉樹"),
    ("karamatsu", "カラマツ", "国産・針葉樹"),
    ("akamatsu", "アカマツ", "国産・針葉樹"),
    ("keyaki", "ケヤキ", "国産・広葉樹"),
    ("kuri", "クリ", "国産・広葉樹"),
    ("nara", "ナラ（オーク）", "国産/輸入・広葉樹"),
    ("beimatsu", "ベイマツ（ダグラスファー）", "輸入・針葉樹"),
    ("beitsuga", "ベイツガ（ウエスタンヘムロック）", "輸入・針葉樹"),
    ("beihiba", "ベイヒバ（イエローシダー）", "輸入・針葉樹"),
    ("wrc", "ウエスタンレッドシダー（ベイスギ）", "輸入・針葉樹"),
    ("whitewood", "ホワイトウッド（欧州トウヒ）", "輸入・針葉樹"),
    ("redwood", "レッドウッド（欧州アカマツ）", "輸入・針葉樹"),
    ("spf", "SPF材", "輸入・針葉樹"),
    ("glulam", "集成材", "エンジニアードウッド"),
    ("lvl", "LVL（単板積層材）", "エンジニアードウッド"),
    ("clt", "CLT（直交集成板）", "エンジニアードウッド"),
    ("plywood", "構造用合板", "エンジニアードウッド"),
    ("osb", "OSB", "エンジニアードウッド"),
]

ALLOWED_USES = {"土台", "柱", "梁", "床", "内装", "外装", "下地・面材", "造作・家具"}
KEYS = {
    "id", "name", "group", "latin", "summary", "features", "pros", "cons",
    "uses", "density", "fb", "durability", "termite", "price", "workability",
    "sources", "image"
}

with open("data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

assert isinstance(data, list) and len(data) == 20, f"Expected 20 items, got {len(data)}"
for i, (item, (eid, ename, egroup)) in enumerate(zip(data, EXPECTED)):
    assert set(item.keys()) == KEYS, f"{eid}: key mismatch {set(item.keys()) ^ KEYS}"
    assert (item["id"], item["name"], item["group"]) == (eid, ename, egroup), f"Mismatch at {i}: {item['id']}"
    assert set(item["uses"]).issubset(ALLOWED_USES) and len(item["uses"]) >= 1, f"{eid}: bad uses {item['uses']}"
    assert 3 <= len(item["features"]) <= 4, f"{eid}: features len"
    assert 3 <= len(item["pros"]) <= 4, f"{eid}: pros len"
    assert 2 <= len(item["cons"]) <= 4, f"{eid}: cons len"
    assert item["durability"] in {"大", "中", "小", None}
    assert item["termite"] in {"強い", "中", "弱い", None}
    assert item["price"] in {1, 2, 3}
    assert item["workability"] in {1, 2, 3}
    assert len(item["sources"]) >= 2
print("ALL 20 ITEMS VALIDATED OK")
