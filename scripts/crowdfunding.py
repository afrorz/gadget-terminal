#!/usr/bin/env python3
"""
crowdfunding.py — クラウドファンディング発の新着プロダクトを収集する。

RSSを出していないプラットフォームが多いため、方式を2つ用意している。

  sitemap 方式  サイトマップから新着プロジェクトURLを拾い、各ページの
                OGPタグ（og:title / og:description / og:image）を読む。
                Makuake で動作を確認済み。
  atom 方式     公式のAtomフィードを読む。Kickstarter はブラウザ相当の
                User-Agent を送らないと 406 を返すことがある。

守っていること:
  - robots.txt で禁止されている領域は取りに行かない（設定側で制御）
  - リクエスト間隔を空ける（既定 1.2 秒）
  - 1回の実行で取得するページ数に上限を設ける
  - 取得できないソースがあっても例外で止めず、そのソースを飛ばす

collect.py から呼ばれる。単体でも動く:
    python3 scripts/crowdfunding.py --dry-run
"""
from __future__ import annotations

import argparse
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "config" / "feeds.yaml"

BROWSER_UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
              "(KHTML, like Gecko) Chrome/126.0 Safari/537.36")

# ガジェット/テック系のプロジェクトだけを残すための手がかり。
# Makuake は食品・ファッションなども多いため、この網で絞る。
TECH_HINTS = [
    "ガジェット", "スマホ", "スマートフォン", "イヤホン", "ヘッドホン", "スピーカー",
    "カメラ", "モバイルバッテリー", "充電", "USB", "Type-C", "ワイヤレス", "Bluetooth",
    "Wi-Fi", "スマートウォッチ", "ウェアラブル", "プロジェクター", "モニター", "ディスプレイ",
    "キーボード", "マウス", "PC", "パソコン", "タブレット", "ドローン", "ロボット",
    "センサー", "IoT", "AI", "電動", "バッテリー", "LED", "ライト", "時計", "オーディオ",
    "レンズ", "SSD", "ストレージ", "ハブ", "ドック", "アプリ連携", "リモコン", "掃除機",
    "3Dプリンタ", "電子", "デバイス", "端末", "アダプタ", "ケーブル", "軽量", "折りたたみ",
]

_TAG = re.compile(r'<meta[^>]+property=["\']og:(title|description|image)["\'][^>]*content=["\']([^"\']*)["\']', re.I)
_TAG_ALT = re.compile(r'<meta[^>]+content=["\']([^"\']*)["\'][^>]*property=["\']og:(title|description|image)["\']', re.I)
_LOC = re.compile(r"<loc>\s*([^<\s]+)\s*</loc>", re.I)
_URL_BLOCK = re.compile(r"<url>(.*?)</url>", re.I | re.S)
_LASTMOD = re.compile(r"<lastmod>\s*([^<\s]+)\s*</lastmod>", re.I)


def _get(url: str, ua: str, timeout: int = 20) -> str | None:
    """1本取得する。失敗しても例外を投げず None を返す。"""
    req = urllib.request.Request(url, headers={
        "User-Agent": ua,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "ja,en;q=0.8",
    })
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read()
        return raw.decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        print(f"    ! {e.code} {url}", file=sys.stderr)
    except Exception as e:
        print(f"    ! {type(e).__name__} {url}", file=sys.stderr)
    return None


def _ogp(html_text: str) -> dict:
    """OGPタグを取り出す。属性の順序が逆のパターンにも対応する。"""
    out: dict[str, str] = {}
    for key, val in _TAG.findall(html_text):
        out.setdefault(key.lower(), val.strip())
    for val, key in _TAG_ALT.findall(html_text):
        out.setdefault(key.lower(), val.strip())
    return out


def _unescape(s: str) -> str:
    import html as _h
    return _h.unescape(s or "").strip()


def looks_tech(text: str) -> bool:
    """ガジェット系かどうかを、手がかり語の有無で判定する。"""
    t = text.lower()
    return any(h.lower() in t for h in TECH_HINTS)


# ────────────────────────── sitemap 方式 ──────────────────────────
def collect_sitemap(src: dict, cfg: dict, seen: set[str], id_of=None) -> list[dict]:
    """サイトマップから新着プロジェクトを拾い、各ページのOGPを読む。"""
    ua = cfg.get("user_agent", BROWSER_UA)
    interval = float(cfg.get("request_interval", 1.2))
    max_pages = int(cfg.get("max_pages_per_run", 40))
    pattern = re.compile(src["project_pattern"])

    index = _get(src["sitemap_index"], ua)
    if not index:
        return []
    children = _LOC.findall(index)
    if not children:
        children = [src["sitemap_index"]]

    # 新しいプロジェクトは後ろのサイトマップに入るので、末尾から見る
    candidates: list[tuple[str, str]] = []
    for child in list(reversed(children))[: int(src.get("scan_sitemaps", 2))]:
        time.sleep(interval)
        body = _get(child, ua)
        if not body:
            continue
        for block in _URL_BLOCK.findall(body):
            loc = _LOC.search(block)
            if not loc or not pattern.match(loc.group(1)):
                continue
            lm = _LASTMOD.search(block)
            candidates.append((loc.group(1), lm.group(1) if lm else ""))

    # lastmod の新しい順。未取得のものだけを対象にする
    candidates.sort(key=lambda x: x[1], reverse=True)
    def _known(u: str) -> bool:
        return (id_of(u) in seen) if id_of else (u in seen)

    todo = [(u, lm) for u, lm in candidates if not _known(u)][:max_pages]
    print(f"  + {src['id']}: サイトマップ {len(candidates)}件 → 新規 {len(todo)}件を確認")

    items = []
    for url, lastmod in todo:
        time.sleep(interval)
        page = _get(url, ua)
        if not page:
            continue
        og = _ogp(page)
        title = _unescape(og.get("title", ""))
        desc = _unescape(og.get("description", ""))
        if not title:
            continue
        if src.get("tech_filter", True) and not looks_tech(f"{title} {desc}"):
            continue
        items.append({
            "title": title[:300],
            "url": url,
            "summary": desc[:400],
            "image": og.get("image", ""),
            "published": _to_iso(lastmod),
            "source_id": src["id"],
            "source": src["name"],
            "category": src.get("category", "weird"),
            "tier": src.get("tier", 1),
            "kind": "crowdfunding",
        })
    print(f"    → ガジェット系として {len(items)}件を採用")
    return items


def _to_iso(lastmod: str) -> str:
    for fmt in ("%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%d"):
        try:
            dt = datetime.strptime(lastmod[:25] if "T" in lastmod else lastmod[:10], fmt)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            return dt.isoformat()
        except ValueError:
            continue
    return datetime.now(timezone.utc).isoformat()


# ────────────────────────── atom 方式 ──────────────────────────
def collect_atom(src: dict, cfg: dict) -> list[dict]:
    """公式Atomフィードを読む。ブラウザ相当のUAで取りに行く。"""
    import feedparser
    ua = BROWSER_UA if src.get("browser_ua") else cfg.get("user_agent", BROWSER_UA)
    body = _get(src["url"], ua)
    if not body:
        print(f"  ! {src['id']}: 取得できず（この回はスキップ）", file=sys.stderr)
        return []
    feed = feedparser.parse(body)
    items = []
    for e in feed.entries[: int(src.get("limit", 30))]:
        link = e.get("link")
        if not link:
            continue
        tt = e.get("published_parsed") or e.get("updated_parsed")
        pub = datetime(*tt[:6], tzinfo=timezone.utc).isoformat() if tt else datetime.now(timezone.utc).isoformat()
        items.append({
            "title": re.sub(r"<[^>]+>", " ", e.get("title", "")).strip()[:300],
            "url": link,
            "summary": re.sub(r"<[^>]+>", " ", e.get("summary", "")).strip()[:400],
            "image": "",
            "published": pub,
            "source_id": src["id"],
            "source": src["name"],
            "category": src.get("category", "weird"),
            "tier": src.get("tier", 1),
            "kind": "crowdfunding",
        })
    print(f"  + {src['id']}: {len(items)}件")
    return items


def _curl(url: str, timeout: int = 25) -> str | None:
    """curl で取る。Kickstarter と Indiegogo は Python(urllib)からの接続を 403 で
    弾くことがあり(付けるヘッダーや TLS の癖で判定しているらしい)、同じ UA の curl
    なら 200 が返る(2026-10-05 実測)。GitHub Actions の Ubuntu にも curl はある。"""
    import subprocess
    try:
        # Windows 標準の curl.exe(schannel)は Kickstarter に 403 で弾かれる。手元で試すときは
        # Git for Windows の curl を CF_CURL に渡す。Actions(Ubuntu)の curl はそのままでよい。
        r = subprocess.run([os.environ.get("CF_CURL", "curl"), "-4", "-sL", "--fail", "--max-time", str(timeout),
                            "-A", BROWSER_UA, url], capture_output=True, timeout=timeout + 5)
    except Exception as e:
        print(f"    ! {type(e).__name__} {url}", file=sys.stderr)
        return None
    if r.returncode != 0:
        print(f"    ! curl exit {r.returncode} {url}", file=sys.stderr)
        return None
    return r.stdout.decode("utf-8", "replace")


# ────────────────────────── Kickstarter（JSON）──────────────────────────
# Atom フィードは 2026-09 時点で 406 を返し続け、9月以降 Kickstarter の案件が
# ダイジェストに1件も載っていなかった(載っていた【クラファン】は全部 Makuake)。
# 検索画面が裏で使っている advanced.json はブラウザ相当の UA で 200 を返す。
# robots.txt で /discover は禁止されていない(2026-10-05 確認)。
# 一般向けのガジェット媒体として扱わないもの
ADULT = re.compile(r"sex|adult|erotic|vibrator", re.I)

KS_HARDWARE = {"Gadgets", "Hardware", "Wearables", "Camera Equipment", "DIY Electronics",
               "3D Printing", "Robots", "Sound", "Fabrication Tools", "Flight",
               "Technology", "Space Exploration"}


def collect_kickstarter_json(src: dict, cfg: dict) -> list[dict]:
    """検索結果の JSON から、資金が集まり始めているハードウェア案件を拾う。

    新着順だと支援0件のソフトウェア・アプリ・教材が大半なので、人気順で取り、
    カテゴリと集まり具合で絞る。数値は取得時点のもの。記事を書くときは必ず
    プロジェクトページで取り直す(手順は daily-article.yml の手順6)。
    """
    import json as _json
    items = []
    min_pct = float(src.get("min_percent_funded", 30))
    min_backers = int(src.get("min_backers", 50))
    for page in range(1, int(src.get("pages", 2)) + 1):
        time.sleep(float(cfg.get("request_interval", 1.2)))
        body = _curl(f"{src['url']}&page={page}")
        if not body:
            print(f"  ! {src['id']}: 取得できず（この回はスキップ）", file=sys.stderr)
            break
        try:
            projects = _json.loads(body).get("projects") or []
        except ValueError:
            print(f"  ! {src['id']}: JSON を読めず（この回はスキップ）", file=sys.stderr)
            break
        for pj in projects:
            cat = (pj.get("category") or {}).get("name", "")
            if pj.get("state") != "live" or cat not in KS_HARDWARE:
                continue
            if ADULT.search(f"{pj.get('name', '')} {pj.get('blurb', '')}"):
                continue
            pct = float(pj.get("percent_funded") or 0)
            backers = int(pj.get("backers_count") or 0)
            if pct < min_pct and backers < min_backers:
                continue
            url = ((pj.get("urls") or {}).get("web") or {}).get("project", "").split("?")[0]
            if not url:
                continue
            deadline = datetime.fromtimestamp(int(pj.get("deadline") or 0), timezone.utc)
            stats = (f"{cat} / {pj.get('country', '')} / 目標 {pj.get('goal'):,.0f} {pj.get('currency', '')}"
                     f" に対して {pct:.0f}%・支援者 {backers}人 / 締切 {deadline:%Y-%m-%d}（取得時点）")
            items.append({
                "title": str(pj.get("name") or "")[:300],
                "url": url,
                "summary": f"{pj.get('blurb') or ''} — {stats}"[:400],
                "image": ((pj.get("photo") or {}).get("full") or ""),
                "published": datetime.fromtimestamp(int(pj.get("launched_at") or 0), timezone.utc).isoformat(),
                "source_id": src["id"],
                "source": src["name"],
                "category": src.get("category", "weird"),
                "tier": src.get("tier", 1),
                "kind": "crowdfunding",
            })
    print(f"  + {src['id']}: {len(items)}件")
    return items


# ────────────────────────── Indiegogo（一覧ページ）──────────────────────────
def _indiegogo_list(page: str) -> list[dict]:
    """一覧ページの script に埋め込まれた検索結果(JSON)から案件を取り出す。"""
    import json as _json
    out: list[dict] = []

    def walk(o):
        if isinstance(o, dict):
            if o.get("relativeUrl") and "phaseLabel" in o:
                out.append(o)
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    for m in re.finditer(r"SearchProjectsResults, (?=\{)", page):
        try:
            walk(_json.JSONDecoder().raw_decode(page, m.end())[0])
        except ValueError:
            continue
    return out


def collect_indiegogo_explore(src: dict, cfg: dict, seen: set[str], id_of=None) -> list[dict]:
    """分野ごとの一覧から、募集中の案件を支援者の多い順に拾う。

    公開のフィードは無いが、一覧ページに段階・締切・支援者数まで入っている(robots.txt は Allow: /)。
    支援者が min_backers 人に届かない案件は返さない。返すと既読になり、後で伸びても拾えなくなる。
    """
    interval = float(cfg.get("request_interval", 1.2))
    found: dict[str, dict] = {}
    got = failed = 0
    for cat in src.get("categories", []):
        for n in range(int(src.get("list_pages", 2))):
            if got or failed:
                time.sleep(interval)
            page = _curl(f"{src['url']}?projectCatalogCategories={cat}" + (f"&pageIndex={n}" if n else ""))
            if not page:
                failed += 1
                if not got:  # 最初から拒否される環境(GitHub Actions)では、残りを試さない
                    print(f"  ! {src['id']}: 取得できず（この回はスキップ）", file=sys.stderr)
                    return []
                continue
            got += 1
            for o in _indiegogo_list(page):
                found[o["relativeUrl"]] = o
    if not found:
        print(f"  ! {src['id']}: 一覧から1件も読めない（ページの作りが変わった可能性）", file=sys.stderr)
        return []

    now = datetime.now(timezone.utc).isoformat()
    # phase: 0=公開前 / 10=募集中 / 20=募集中(目標達成) / 36・40=募集終了後
    live = [o for o in found.values()
            if o.get("phase") in (10, 20) and (o.get("campaignEnd") or "") > now
            and (o.get("backersCount") or 0) >= int(src.get("min_backers", 3))]
    live.sort(key=lambda o: -(o.get("backersCount") or 0))
    items = []
    for o in live:
        url = "https://www.indiegogo.com" + o["relativeUrl"]
        if (id_of(url) if id_of else url) in seen:
            continue
        name, desc = o.get("name") or "", o.get("shortDescription") or ""
        if not name or ADULT.search(f"{name} {desc}"):
            continue
        by = (o.get("creator") or {}).get("name") or ""
        items.append({
            "title": f"{name}{' by ' + by if by else ''} - Indiegogo"[:300],
            "url": url,
            "summary": f"支援者{o['backersCount']}人・{o['campaignEnd'][:10]}まで。{desc}"[:400],
            "image": o.get("imageUrl") or "",
            "published": now,
            "source_id": src["id"],
            "source": src["name"],
            "category": src.get("category", "weird"),
            "tier": src.get("tier", 1),
            "kind": "crowdfunding",
        })
        if len(items) >= int(src.get("max_pages", 15)):
            break
    print(f"  + {src['id']}: 一覧 {len(found)}件(取得失敗 {failed}ページ) → 募集中 {len(live)}件 → 新規 {len(items)}件")
    return items


# ────────────────────────── 自宅PCの先読み ──────────────────────────
# GitHub Actions のランナーからは Kickstarter も Indiegogo も 403 で読めない(2026-12-10 確認。
# 10/05 に今の方式にしてから、ランナーの収集では両方とも0件だった)。自宅PCの
# ks_prefetch.py が毎晩ここで候補を取って data/cf_prefetch.json に置き、ランナーは
# その場で取れなかったときにこれを読む。
PREFETCH = ROOT / "data" / "cf_prefetch.json"
PREFETCH_TYPES = {"kickstarter_json", "indiegogo_explore"}
PREFETCH_MAX_AGE_H = 36


def prefetch_home(seen: set[str] | None = None, id_of=None) -> dict:
    """自宅PCで、ランナーから読めないソースの候補を取って PREFETCH に書く。"""
    import json as _json
    cf = (yaml.safe_load(CONFIG.read_text(encoding="utf-8")) or {}).get("crowdfunding") or {}
    out = {"fetched_at": datetime.now(timezone.utc).isoformat(), "items": {}}
    for src in cf.get("sources", []):
        if not src.get("enabled", True) or src.get("type") not in PREFETCH_TYPES:
            continue
        try:
            if src["type"] == "kickstarter_json":
                got = collect_kickstarter_json(src, cf)
            else:
                got = collect_indiegogo_explore(src, cf, seen or set(), id_of)
        except Exception as e:  # noqa: BLE001
            print(f"  ! {src['id']}: {type(e).__name__}: {e}", file=sys.stderr)
            got = []
        out["items"][src["id"]] = got
    PREFETCH.write_text(_json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    return out


def _from_prefetch(src: dict, seen: set[str], id_of) -> list[dict]:
    import json as _json
    if not PREFETCH.exists():
        return []
    try:
        d = _json.loads(PREFETCH.read_text(encoding="utf-8"))
        age_h = (datetime.now(timezone.utc) - datetime.fromisoformat(d["fetched_at"])).total_seconds() / 3600
    except (ValueError, KeyError):
        return []
    if age_h > PREFETCH_MAX_AGE_H:
        print(f"  ! {src['id']}: 先読みが {age_h:.0f} 時間前で古いので使わない", file=sys.stderr)
        return []
    items = [i for i in d.get("items", {}).get(src["id"], [])
             if not (id_of and id_of(i["url"]) in seen)]
    print(f"  + {src['id']}: 自宅PCの先読み({age_h:.0f}時間前)から {len(items)}件")
    return items


# ────────────────────────── 入口 ──────────────────────────
def collect_all(seen: set[str] | None = None, id_of=None) -> list[dict]:
    cfg_all = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
    cf = cfg_all.get("crowdfunding") or {}
    if not cf.get("enabled", True):
        return []
    seen = seen or set()
    out: list[dict] = []
    print(f"■ クラウドファンディング収集 — {len(cf.get('sources', []))}ソース")
    for src in cf.get("sources", []):
        if not src.get("enabled", True):
            continue
        try:
            if src.get("type") == "sitemap":
                out.extend(collect_sitemap(src, cf, seen, id_of))
            elif src.get("type") == "atom":
                out.extend(collect_atom(src, cf))
            elif src.get("type") in PREFETCH_TYPES:
                if src["type"] == "kickstarter_json":
                    got = collect_kickstarter_json(src, cf)
                else:
                    got = collect_indiegogo_explore(src, cf, seen, id_of)
                out.extend(got or _from_prefetch(src, seen, id_of))
        except Exception as e:  # 1ソースの失敗で全体を止めない
            print(f"  ! {src.get('id')}: {type(e).__name__}: {e}", file=sys.stderr)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    got = collect_all()
    print(f"\n合計 {len(got)}件")
    for g in got[:15]:
        print(f"  [{g['source']}] {g['title'][:70]}")
