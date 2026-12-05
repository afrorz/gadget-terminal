#!/usr/bin/env python3
"""代替品リンクが実際に収益になる形で書かれているかを確かめる。

    python scripts/checklinks.py                        # 全記事（棚卸し用）
    python scripts/checklinks.py content/posts/2026-08-29-*.md   # 公開前の門番
    python scripts/checklinks.py --check-alive           # リンクの生存も見る（遅い）

**この検査が存在する理由。** 2026-08-16〜28 の46記事で、代替品リンク20本すべてが
merchant: amazon で書かれていた。もしもアフィリエイトで提携できているのは楽天だけで、
moshimo_amazon は空。build.py はテンプレートが空なら黙って素のURLを返す仕様なので、
12日間ひとつも報酬が発生しないまま、どこにも警告が出なかった。
記事は正しく積み上がっているのに収益だけがゼロ、という壊れ方は目で気づけない。
だから機械が毎回見る。

画像（checkimages.py）が「読者に届くか」の門番なのに対し、これは
「書いた労力が収益につながる形になっているか」の門番。
"""
from __future__ import annotations

import glob
import re
import sys
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

import yaml

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

# build.py の MERCHANT_HOSTS と同じ対応表。片方だけ直すと検査をすり抜けるので、
# 変更するときは必ず両方あわせる。
MERCHANT_HOSTS = {
    "amazon": ("amazon.co.jp",),
    "rakuten": ("rakuten.co.jp",),
    "yahoo": ("yahoo.co.jp", "paypaymall.yahoo.co.jp"),
    "a8_minisforum": ("minisforum.jp",),
    "a8_gmktec": ("jp.gmktec.com",),
    "a8_huawei": ("consumer.huawei.com",),
    "a8_switchbot": ("switchbot.jp",),
    "a8_geekom": ("geekom.jp",),
}

# 海外メーカー直販（front matter の buy）。これも build.py と同じ表を持つ。
DIRECT_MERCHANTS = {
    "minisforum": ("store.minisforum.com", "minisforum.com"),
    "aliexpress": ("aliexpress.com", "ja.aliexpress.com"),
}

# buy に書ける技適判定。ここに無い値（未確認・未記入）は購入リンクを出さない。
# 「未取得」は警告付きで出す（所持と有線利用は合法なため）。
GITEKI_BUY = ("取得済み", "対象外", "未取得")

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")


def live_merchants(aff: dict) -> set[str]:
    """いま実際に報酬が発生する merchant。テンプレートが入っているものだけ。"""
    out = set()
    for m in MERCHANT_HOSTS:
        if m.startswith("a8_"):
            t = str((aff.get("a8") or {}).get(m[3:]) or "").strip()
        else:
            t = str(aff.get(f"moshimo_{m}") or "").strip()
        if t and "{url}" in t:
            out.add(m)
    return out


def alive(url: str) -> tuple[bool | None, str]:
    """商品ページが生きているか。判定できないときは None を返す。

    Amazon と楽天はボット避けで 403 / 503 を返すことがある。これを NG に
    すると門番が誤爆して公開が止まるので、確認できない場合は素通しにする。
    """
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=25) as r:
            body = r.read(800_000).decode("utf-8", "ignore")
            code = r.status
    except urllib.error.HTTPError as e:
        if e.code in (403, 429, 503):
            return None, f"確認できず (HTTP {e.code}・ボット避け)"
        return False, f"HTTP {e.code}"
    except Exception as e:
        return None, f"確認できず ({type(e).__name__})"
    # 楽天は終了した商品でも 200 を返し、本文で知らせる。
    # Amazon は色・サイズ違いのある商品ページに、読み上げ用の定型文
    # 「、選択された色では現在お取り扱いできません」を常に埋め込んでいる。これを終了と誤判定しないよう除く
    # (2026-11-16 在庫のある Bambu Lab A1 Combo などが「終了」と出た)。
    body = body.replace("選択された色では現在お取り扱いできません", "")
    for ng in ("この商品は現在ご購入いただけません", "販売期間が終了",
               "ページが見つかりません", "現在お取り扱いできません"):
        if ng in body:
            return False, f"商品が終了している（{ng}）"
    # 2026-11-16 本人「在庫切れや販売終了のリンクがいくつかある」。それまでは在庫を見ておらず、
    # 楽天11件・Amazon14件の在庫切れを素通しにしていた。
    # 楽天は売り切れでも上の文言を出さず、構造化データの availability だけが OutOfStock になる。
    # (「売り切れました」という文字は、在庫がある商品のページにも隠れて入っているので使わない)
    if "rakuten.co.jp" in url and re.search(r'itemprop="availability" content="[^"]*/OutOfStock"', body):
        return False, "在庫切れ（楽天の在庫表示が OutOfStock）"
    # Amazon は「現在在庫切れです」。カートのボタンがあれば、ほかの出品者の在庫で買えるので生きている扱い
    if "amazon.co.jp" in url and "現在在庫切れです" in body and 'id="add-to-cart-button"' not in body:
        return False, "在庫切れ（Amazon「現在在庫切れです」）"
    return True, f"HTTP {code}"


def missing_buy(files: list[str]) -> int:
    """buy も収益になる alternatives も無い記事を、古い順に挙げる。

    この媒体は国内未流通の製品を扱うので、alternatives(国内の代替品)だけでは
    収益リンクが1本も無い記事が大量に残る。そこを buy で埋めるための一覧。
    毎朝の自動実行が上から数本ずつ消化する。
    """
    rows = []
    for f in sorted(files):
        text = Path(f).read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        if not m:
            continue
        meta = yaml.safe_load(m.group(1)) or {}
        if [x for x in (meta.get("buy") or []) if x.get("url")]:
            continue
        # 楽天・Amazonの代替品がある記事は、すでに収益導線がある。優先度を下げる。
        has_revenue_alt = any(str(x.get("merchant") or "") in ("rakuten", "amazon")
                          for x in (meta.get("alternatives") or []))
        rows.append((Path(f).name, meta.get("title") or "", has_revenue_alt))

    print(f"buy が無い記事 {len(rows)}本"
          f"（うち収益リンクが1本も無い {sum(1 for r in rows if not r[2])}本）\n")
    for name, title, has_revenue_alt in rows:
        mark = "--" if has_revenue_alt else "NG"
        print(f"{mark}  {name}\n      {str(title)[:70]}")
    print("\nNG = 収益リンクが1本も無い記事。ここから埋めると効果が大きい。")
    return 0


def main(argv: list[str]) -> int:
    args = [a for a in argv[1:] if not a.startswith("--")]
    check_alive = "--check-alive" in argv

    if "--missing-buy" in argv:
        files = sorted({f for pat in (args or ["content/posts/*.md"]) for f in glob.glob(pat)})
        return missing_buy(files)

    site = yaml.safe_load(Path("config/site.yaml").read_text(encoding="utf-8")) or {}
    # affiliate は site.yaml の site: 配下にある。build.py も site["site"] で読む。
    aff = (site.get("site") or {}).get("affiliate") or {}
    enabled = bool(aff.get("enabled"))
    live = live_merchants(aff)

    print(f"提携中の merchant: {', '.join(sorted(live)) or '(なし)'}"
          f"{'' if enabled else '  ※ affiliate.enabled が false のため全て素のリンク'}")
    if not live:
        print("NG  もしもアフィリエイトのテンプレートが1つも入っていません。"
              "config/site.yaml の affiliate を設定してください。")
        return 1

    files = sorted({f for pat in (args or ["content/posts/*.md"]) for f in glob.glob(pat)})
    if not files:
        print("対象の記事がありません:", " ".join(args))
        return 1

    dead_merchant, mismatch, no_money, gone, bad_buy, no_image = [], [], [], [], [], []
    money_links = plain_links = 0

    for f in files:
        text = Path(f).read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        if not m:
            continue
        meta = yaml.safe_load(m.group(1)) or {}
        name = Path(f).name

        # 海外直販の buy。技適の判定が無いものは build.py がリンクごと落とすので、
        # 書いた本人に見えるようここで NG として出す（黙って消えるのがいちばん悪い）。
        for x in (meta.get("buy") or []):
            if not x.get("url"):
                continue
            label = f"{name}: {x.get('name') or x['url']}"
            giteki = str(x.get("giteki") or "").strip()
            if giteki not in GITEKI_BUY:
                bad_buy.append(label)
                print(f"NG  {label}\n      buy の giteki が {giteki or '未記入'}。"
                      f"購入リンクは出力されません → {' / '.join(GITEKI_BUY)} のどちらかを書く。"
                      f"\n      確認が取れないなら buy ごと消す（無線機を確認せず買わせない）")
                continue
            merchant = str(x.get("merchant") or "").strip()
            if merchant and merchant not in DIRECT_MERCHANTS:
                bad_buy.append(label)
                print(f"NG  {label}\n      buy の merchant={merchant} は未対応。"
                      f"使える値: {' / '.join(sorted(DIRECT_MERCHANTS))}")
                continue
            if merchant:
                host = urlparse(str(x["url"])).netloc.lower()
                hosts = DIRECT_MERCHANTS[merchant]
                if not any(host == h or host.endswith("." + h) for h in hosts):
                    bad_buy.append(label)
                    print(f"NG  {label}\n      buy の merchant={merchant} だが URL は {host}")
                    continue
            print(f"OK  {label}  (直販 {merchant or '素のリンク'} / 技適{giteki})")

        # 特集(content/features)の製品に付けた楽天の購入先。
        for x in (meta.get("products") or []):
            rk = str((x.get("rakuten") or {}).get("url") or "").strip()
            if not rk:
                continue
            label = f"{name}: {x.get('name')}（楽天）"
            host = urlparse(rk).netloc.lower()
            if not (host == "rakuten.co.jp" or host.endswith(".rakuten.co.jp")):
                mismatch.append(label)
                print(f"NG  {label}\n      rakuten の URL が {host}")
                continue
            if check_alive:
                ok, why = alive(rk)
                if ok is False:
                    gone.append(label)
                    print(f"NG  {label}\n      {why}\n      {rk}")
                    continue
            money_links += 1
            print(f"OK  {label}")

        # alternatives（別の製品）と gear（一緒に使うもの）は同じ基準で検査する。
        for field, jp_name in (("alternatives", "代替品"), ("gear", "一緒に使えるもの")):
            alts = [x for x in (meta.get(field) or []) if x.get("name") and x.get("url")]
            if not alts:
                continue

            earning = 0
            for x in alts:
                url = str(x["url"]).strip()
                merchant = str(x.get("merchant") or "").strip()
                label = (f"{name}: {x['name']}" if field == "alternatives"
                         else f"{name}: [gear] {x['name']}")

                # 画像の無いおすすめは、並んだときに明らかに見劣りして押されない。
                # 毎朝の記事生成に画像を付ける手順が無く、2026-09-28/29 の記事で
                # 5件抜けていた(本人の指摘で発覚)。公開前にここで止める。
                if not str(x.get("image") or "").strip():
                    no_image.append(label)
                    print(f"NG  {label}\n      image がありません → "
                          f"python3 scripts/find_alt_images.py --apply で楽天から探すか、"
                          f"メーカー公式ページの製品画像URLを書く(型番違い・付属品でないか目で確かめる)")
                # Amazon の商品画像は、アソシエイトの規約で認められた方法(PA-API など)以外では
                # 使えない。提携は3回目の申請でやっと通ったので、規約違反の危険は取らない。
                # 2026-10-13 の gear の付け足しで12件混ざったのを受けて、ここで止める。
                elif re.search(r"(^|\.)(media-amazon|images-amazon|ssl-images-amazon)\.com$",
                               urlparse(str(x["image"])).netloc.lower()):
                    no_image.append(label)
                    print(f"NG  {label}\n      image が Amazon の商品画像です(規約で使えない) → "
                          f"メーカー公式ページの製品画像URLか、楽天の商品画像に差し替える")

                if not merchant:
                    # merchant なしは「対応ストアではない」の意思表示。事故ではない。
                    plain_links += 1
                    print(f"--  {label}\n      merchant なし（素のリンク）")
                    continue
                if merchant not in live:
                    dead_merchant.append(label)
                    print(f"NG  {label}\n      merchant={merchant} は未提携。"
                          f"報酬が発生しません → merchant を消すか {'/'.join(sorted(live))} に差し替える")
                    continue
                host = urlparse(url).netloc.lower()
                hosts = MERCHANT_HOSTS[merchant]
                if not any(host == h or host.endswith("." + h) for h in hosts):
                    mismatch.append(label)
                    print(f"NG  {label}\n      merchant={merchant} だが URL は {host}")
                    continue
                if check_alive:
                    ok, why = alive(url)
                    if ok is False:
                        gone.append(label)
                        print(f"NG  {label}\n      {why}\n      {url}")
                        continue
                earning += 1
                money_links += 1
                print(f"OK  {label}  ({merchant})")

            if earning == 0:
                no_money.append(name)
                print(f"△   {name}: {jp_name}が {len(alts)}件あるが、報酬になるリンクは0本")

    print(f"\n記事 {len(files)}本 / 収益リンク {money_links}本 / 素のリンク {plain_links}本"
          f" / 未提携 merchant {len(dead_merchant)}本 / ドメイン不一致 {len(mismatch)}本"
          f" / 終了した商品 {len(gone)}本 / 収益リンク0本の記事 {len(no_money)}本"
          f" / 画像なしのおすすめ {len(no_image)}件")

    if no_image:
        print("\n公開できません。おすすめ欄(alternatives / gear)の画像が無いものがあります。")
        return 1
    if dead_merchant or mismatch or gone:
        print("\n公開できません。代替品を "
              f"{'/'.join(sorted(live))} の商品ページに差し替えてください。"
              "\n楽天に妥当な商品が無い場合は merchant を書かずに素のリンクにする。"
              "\n報酬のために転売価格や怪しい並行輸入を勧めてはいけません。")
        return 1
    if no_money:
        # 収益ゼロは事故ではなく編集判断のこともあるので、止めずに知らせるだけ。
        print("\n上の△は、楽天に妥当な商品が無かったのなら問題ありません。")
    print("\n書いたリンクは収益になる形になっています。")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
