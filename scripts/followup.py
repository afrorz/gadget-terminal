"""日本上陸の見回り。公開済みの記事から、今日確認する分を選んで記録する。

    python scripts/followup.py pick            # 今日見る記事を選んで一覧を出す
    python scripts/followup.py pick --n 3      # 本数を変える
    python scripts/followup.py pick --files a.md b.md  # 記事を指名する(手動実行用)
    python scripts/followup.py done FILE...    # 見終わった記事を記録する

この媒体は「海外で出たばかりで、まだ日本で買えない製品」を先に書く。
日本で検索されるのは上陸したとき(Makuake開始・国内発売)なので、そのとき記事が
「買えない」のままだと、先に書いた意味が無くなる。そこで毎日少しずつ過去記事を
見回り、上陸していれば front matter の japan に続報を書く(docs/PLAYBOOK.md)。

選び方:
- 公開から3日以内は見ない(公開時に調べたばかり)。180日を過ぎたものも見ない
- japan.status が「発売済み」のものは見ない(続報として完結している)
- それ以外(発売予定・予約受付中・クラファン中・未上陸)は、前回から7日空けて再訪する。
  予約受付中→発売済み、技適がデータベースに載った、といった変化を拾うため
- 一度も見ていないもの → 前回確認が古いもの、の順。同順なら新しい記事から
  (新しいほど上陸が近いことが多い)

並べる順(2026-12-18〜 1週間の試し):
1. 日本上陸アラートの登録者が待っている記事(毎日)
2. 機械のふるい(scripts/landing_sieve.py → data/sieve.json)の当たり。最大 --sieve-max 本。
   Claude が確かめたときと同じ根拠(sig)のままなら飛ばす(data/sieve_seen.json)
3. 上の順番の見回り。--n 本

記録は data/followup.json。{記事ファイル名: 最終確認日}。
"""

import argparse
import json
import os
import re
import sys
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
POSTS = ROOT / "content" / "posts"
STATE = ROOT / "data" / "followup.json"
SIEVE = ROOT / "data" / "sieve.json"
SIEVE_SEEN = ROOT / "data" / "sieve_seen.json"
JST = timezone(timedelta(hours=9))

MIN_AGE_DAYS = 3
MAX_AGE_DAYS = 180
REVISIT_DAYS = 7
FINAL_STATUS = "発売済み"


def today() -> date:
    return datetime.now(JST).date()


def front_matter(path: Path) -> dict:
    # 画像URLに "---" を含む記事があるので、単純な split("---") では切らない
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", path.read_text(encoding="utf-8"), re.S)
    return yaml.safe_load(m.group(1)) if m else {}


def load_state() -> dict:
    return json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}


ALERT_URL = os.environ.get("ALERT_URL", "https://alert.gadgetterminal.com")


def pending_slugs() -> set[str]:
    """日本上陸アラートに登録者がいる記事の slug(alert/ の Worker の /pending)。

    登録のある記事は読者が待っているので、7日おきでなく毎日見る(2026-11-01 本人決定)。
    届かなければ空にして、通常の見回りだけにする(見回りを止めない)。
    """
    try:
        # Cloudflare は Python 既定の UA(Python-urllib)を 403 で弾くので、名乗りを付ける
        req = urllib.request.Request(f"{ALERT_URL}/pending",
                                     headers={"User-Agent": "GadgetTerminal-followup/1.0 (+https://gadgetterminal.com)"})
        with urllib.request.urlopen(req, timeout=10) as r:
            return set(json.load(r).get("slugs") or [])
    except Exception as e:  # noqa: BLE001
        print(f"! 登録のある記事の一覧を取れませんでした({e})。通常の見回りだけにします", file=sys.stderr)
        return set()


def load_json(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default
    except ValueError:
        return default


def sieve_hits() -> dict:
    """{記事ファイル名: 当たり}。今日の data/sieve.json だけ使う(古い当たりは使わない)。"""
    d = load_json(SIEVE, {})
    if str(d.get("date")) != today().isoformat():
        return {}
    return {h["file"]: h for h in d.get("hits") or []}


def pick(n: int, sieve_max: int = 8, files: list[str] | None = None) -> list[tuple[Path, dict]]:
    if files:
        # 指名のときも、ふるいの根拠があれば一覧に出す(日付は問わない)
        allhits = {h["file"]: h for h in load_json(SIEVE, {}).get("hits") or []}
        out = []
        for f in files:
            p = POSTS / Path(f).name
            if p.exists():
                fm = front_matter(p)
                if p.name in allhits:
                    fm["_sieve"] = allhits[p.name]
                out.append((p, fm))
            else:
                print(f"! 記事がありません: {f}", file=sys.stderr)
        return out
    state = load_state()
    t = today()
    waiting = pending_slugs()
    hits = sieve_hits()
    seen = load_json(SIEVE_SEEN, {})
    cands, priority, sieved = [], [], []
    for p in sorted(POSTS.glob("*.md")):
        fm = front_matter(p)
        try:
            d = date.fromisoformat(str(fm.get("date")))
        except ValueError:
            continue
        if str((fm.get("japan") or {}).get("status") or "") == FINAL_STATUS:
            continue
        # 登録者が待っている記事は、公開からの日数や前回の確認日に関係なく毎日見る(n の枠の外)
        if (fm.get("slug") or re.sub(r"^\d{4}-\d{2}-\d{2}-", "", p.stem)) in waiting:
            fm["_waiting"] = True
            priority.append((p, fm))
            continue
        h = hits.get(p.name)
        if h and seen.get(p.name) != h.get("sig"):
            fm["_sieve"] = h
            sieved.append((p, fm))
            continue
        age = (t - d).days
        if not (MIN_AGE_DAYS <= age <= MAX_AGE_DAYS):
            continue
        last = state.get(p.name)
        if last and (t - date.fromisoformat(last)).days < REVISIT_DAYS:
            continue
        # 未確認を先に、次に確認が古い順、同順なら新しい記事から
        cands.append(((last is not None, last or "", -d.toordinal()), p, fm))
    cands.sort(key=lambda x: x[0])
    # ふるいの当たりは新しい記事から
    sieved.sort(key=lambda x: x[0].name, reverse=True)
    return priority + sieved[:sieve_max] + [(p, fm) for _, p, fm in cands[:n]]


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sp = sub.add_parser("pick")
    sp.add_argument("--n", type=int, default=3)
    sp.add_argument("--sieve-max", type=int, default=8)
    sp.add_argument("--files", nargs="*", default=None)
    sd = sub.add_parser("done")
    sd.add_argument("files", nargs="+")
    a = ap.parse_args(argv)

    if a.cmd == "pick":
        files = [f for f in (a.files or []) for f in f.replace(",", " ").split() if f]
        rows = pick(a.n, a.sieve_max, files or None)
        if not rows:
            print("今日見る記事はありません。")
        for p, fm in rows:
            j = fm.get("japan") or {}
            now = f'{j.get("status")}({j.get("checked")}確認)' if j else "続報なし"
            mark = "  ★登録者が待っている(毎日見る)" if fm.get("_waiting") else ""
            if fm.get("_sieve"):
                mark = "  ★ふるいの当たり(根拠のページを最初に開く)"
            print(f"- {p.relative_to(ROOT).as_posix()}{mark}")
            print(f"    製品: {fm.get('keyword') or ''} / 公開: {fm.get('date')} / 現在: {now}")
            print(f"    タイトル: {fm.get('title')}")
            for r in (fm.get("_sieve") or {}).get("reasons", [])[:3]:
                if r["kind"] == "技適":
                    print(f"    根拠(技適): {r.get('model')} / {r.get('holder')} / {r.get('date')} / {r.get('number')}")
                else:
                    price = f" / {r['price']}円" if r.get("price") else ""
                    print(f"    根拠({r['kind']}): {r.get('shop') or r.get('name')}{price} / {r.get('url')}")
        return 0

    state = load_state()
    for f in a.files:
        state[Path(f).name] = today().isoformat()
    STATE.write_text(json.dumps(dict(sorted(state.items())), ensure_ascii=False, indent=1) + "\n",
                     encoding="utf-8")
    # ふるいの当たりは、確かめたときの根拠(sig)を覚えて、同じ根拠では翌晩から渡さない
    hits = {h["file"]: h for h in load_json(SIEVE, {}).get("hits") or []}
    seen = load_json(SIEVE_SEEN, {})
    for f in a.files:
        h = hits.get(Path(f).name)
        if h:
            seen[Path(f).name] = h["sig"]
    if hits:
        SIEVE_SEEN.write_text(json.dumps(dict(sorted(seen.items())), ensure_ascii=False, indent=1) + "\n",
                              encoding="utf-8")
    print(f"{len(a.files)} 本を記録しました")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
