"""日本上陸の機械ふるい。Claude を使わずに、過去記事の製品が日本に来ていそうかを当たりで拾う。

    python scripts/landing_sieve.py            # data/sieve.json を書き、data/sieve_log.json に追記
    python scripts/landing_sieve.py --dry-run  # 書かずに当たりだけ表示

毎晩の見回り(followup.yml)の前に回す。followup.py pick は、ここの当たりを
順番の見回りより先に Claude に渡す(2026-12-18〜 1週間の試し。12/17 に1回試したら、
335本から33本が当たり、うち16本は上陸していたのに記事が古いままだった)。

対象: 公開3〜180日、japan.status が「発売済み」でない記事。
見るもの:
- 楽天市場: 製品名(keyword)の語とブランド名(tags[0])の語が商品名にすべて入る物。
  中古・並行輸入・海外版・アクセサリーなどの商品と、店名に「海外」を含む店は除く
- PR TIMES の日本発売(data/japan_launch.json): 題名に製品名の語がすべて入り、記事より後の物
- 技適(総務省): ブランド名で記事より後の登録を引き、型式に製品名の語(ブランド名・数字以外)が入る物だけ

当たっただけでは上陸と決めない。確かめるのは Claude(followup.yml)。
sig は根拠(URL・型式)の並びのハッシュ。Claude が確かめた時の sig と同じなら、翌晩からは渡さない。
"""

import hashlib
import json
import re
import sys
import time
import unicodedata
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from find_rakuten_alt import ACCESSORY_WORDS, NG_WORDS, clean_keyword  # noqa: E402
from find_rakuten_alt import search as rakuten_search  # noqa: E402
from rakuten_search import EXTRA_NG, credentials  # noqa: E402
import giteki  # noqa: E402

POSTS = ROOT / "content" / "posts"
OUT = ROOT / "data" / "sieve.json"
LOG = ROOT / "data" / "sieve_log.json"
JST = timezone(timedelta(hours=9))
MIN_AGE_DAYS, MAX_AGE_DAYS = 3, 180
FINAL_STATUS = "発売済み"
NG_ITEM = ("並行輸入", "輸入品", "輸入", "海外版", "中国版", "グローバル版", "香港版", "並行",
           "中古", "再生品")
NG_SHOP = ("海外",)
RAKUTEN_HITS = 20
RAKUTEN_SLEEP = 1.2
# 型式の照合で使わないありふれた語
GENERIC = {"pro", "max", "mini", "plus", "ultra", "controller", "wireless", "keyboard", "mouse",
           "earbuds", "headphones", "speaker", "camera", "watch", "phone", "edition", "gen"}


def norm(s) -> str:
    return unicodedata.normalize("NFKC", str(s)).lower()


def tokens(s) -> list[str]:
    return [t for t in re.findall(r"[0-9a-z]+", norm(s)) if len(t) >= 2 or t.isdigit()]


def front_matter(p: Path) -> dict:
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", p.read_text(encoding="utf-8"), re.S)
    return (yaml.safe_load(m.group(1)) or {}) if m else {}


def targets(today: date) -> list[dict]:
    rows = []
    for p in sorted(POSTS.glob("*.md")):
        m = re.match(r"(\d{4}-\d\d-\d\d)", p.name)
        if not m:
            continue
        d = date.fromisoformat(m.group(1))
        if not MIN_AGE_DAYS <= (today - d).days <= MAX_AGE_DAYS:
            continue
        try:
            fm = front_matter(p)
        except yaml.YAMLError:
            continue
        if FINAL_STATUS in str((fm.get("japan") or {}).get("status") or ""):
            continue
        tags = fm.get("tags") or []
        rows.append({"file": p.name, "date": d.isoformat(), "keyword": str(fm.get("keyword") or ""),
                     "brand": str(tags[0]) if tags else ""})
    return rows


def check_rakuten(x: dict, app: str, key: str) -> list[dict]:
    kw = x["keyword"]
    need = set(tokens(kw)) | set(tokens(x["brand"]))
    non_brand = set(tokens(kw)) - set(tokens(x["brand"]))
    if not kw or not need or not non_brand:
        return []
    try:
        items = rakuten_search(app, key, clean_keyword(kw), RAKUTEN_HITS)
    except Exception as e:  # noqa: BLE001
        print(f"! 楽天を引けませんでした {x['file']}: {type(e).__name__}", file=sys.stderr)
        return []
    out = []
    for it in items:
        name = str(it.get("itemName") or "")
        shop = str(it.get("shopName") or "")
        if any(w in name for w in NG_WORDS + ACCESSORY_WORDS + EXTRA_NG + NG_ITEM):
            continue
        if any(w in shop for w in NG_SHOP):
            continue
        if all(t in norm(name) for t in need):
            out.append({"kind": "楽天", "shop": shop, "price": it.get("itemPrice"),
                        "name": name[:80], "url": str(it.get("itemUrl", "")).split("?")[0]})
    return out[:3]


def check_prtimes(x: dict, launches: list[dict]) -> list[dict]:
    # 数字や短い語だけの一致は無関係の題名を拾うので、ブランド名も含めて3文字以上の語が要る
    toks = set(tokens(x["keyword"])) | set(tokens(x["brand"]))
    if not any(len(t) >= 3 and not t.isdigit() for t in toks):
        return []
    return [{"kind": "PR TIMES", "name": j.get("title", "")[:80], "url": j.get("url", "")}
            for j in launches
            if all(t in norm(j.get("title", "")) for t in toks) and str(j.get("published", ""))[:10] >= x["date"]]


def check_giteki(x: dict, cache: dict, since: str) -> list[dict]:
    b = x["brand"]
    if not b or not re.search(r"[A-Za-z]", b):
        return []
    if b not in cache:
        try:
            cache[b] = giteki.search(name=b, since=since)
        except Exception as e:  # noqa: BLE001
            print(f"! 技適を引けませんでした {b}: {type(e).__name__}", file=sys.stderr)
            cache[b] = []
        time.sleep(1)
    # 「HE」「Pro」のような短い語では別の型式に当たるので、3文字以上の語だけで見る
    words = [t for t in set(tokens(x["keyword"])) - set(tokens(b)) - GENERIC
             if not t.isdigit() and len(t) >= 3]
    return [{"kind": "技適", "model": r["model"], "holder": r["holder"], "date": r["date"],
             "number": r.get("number", "")}
            for r in cache[b] if r["date"] >= x["date"] and any(t in norm(r["model"]) for t in words)][:3]


def sig(reasons: list[dict]) -> str:
    keys = sorted(r.get("url") or f"{r.get('model')}|{r.get('number')}" for r in reasons)
    return hashlib.sha1("\n".join(keys).encode("utf-8")).hexdigest()[:12]


def main(argv: list[str]) -> int:
    dry = "--dry-run" in argv
    today = datetime.now(JST).date()
    rows = targets(today)
    print(f"対象 {len(rows)} 本")
    app, key = credentials()
    if not (app and key):
        print("! 楽天のキーがありません。楽天は飛ばします", file=sys.stderr)
    launches = []
    jl = ROOT / "data" / "japan_launch.json"
    if jl.exists():
        launches = json.loads(jl.read_text(encoding="utf-8"))
        launches = launches if isinstance(launches, list) else launches.get("items", [])
    since = (today - timedelta(days=MAX_AGE_DAYS)).isoformat()
    cache: dict = {}
    hits = []
    for x in rows:
        reasons = []
        if app and key:
            reasons += check_rakuten(x, app, key)
            time.sleep(RAKUTEN_SLEEP)
        reasons += check_prtimes(x, launches)
        reasons += check_giteki(x, cache, since)
        if reasons:
            hits.append({"file": x["file"], "keyword": x["keyword"], "reasons": reasons, "sig": sig(reasons)})
    kinds = {k: sum(1 for h in hits if any(r["kind"] == k for r in h["reasons"])) for k in ("楽天", "PR TIMES", "技適")}
    print(f"当たり {len(hits)} 本 " + " / ".join(f"{k} {v}" for k, v in kinds.items()))
    for h in hits:
        print(f"- {h['file']}: " + "、".join(f"{r['kind']} {r.get('shop') or r.get('model') or r.get('name')}"
                                            for r in h["reasons"][:2]))
    if dry:
        return 0
    OUT.write_text(json.dumps({"date": today.isoformat(), "hits": hits}, ensure_ascii=False, indent=1) + "\n",
                   encoding="utf-8")
    log = json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else {}
    log[today.isoformat()] = [h["file"] for h in hits]
    LOG.write_text(json.dumps(dict(sorted(log.items())), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
