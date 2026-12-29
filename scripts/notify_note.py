"""note の週まとめの下書き(data/note/<日付>.md)を TamakoStock へ送る。

    python scripts/notify_note.py data/note/2026-10-04.md <ingest_url> <token>

weekly-note.yml が下書きを push したあとに呼ぶ。TamakoStock の GT タブに
「note 週まとめ」として並び、本人がコピーして note に貼って公開する。

本文は Markdown と HTML の両方を送る。note の編集画面は HTML を貼ると
見出し・太字・リンクを引き継ぐので、手直しが少なくて済む。

同じ週の X 長文ポスト(data/note/<日付>-x.txt)が隣にあれば、本文を xLong、
製品の写真(先頭4製品ぶん)を xImages として一緒に送る。無ければ送らない。

送信に失敗しても下書き自体は GitHub に残っているので、exit 0 で警告だけ出す
(notify_x.py と同じ考え方)。
"""

import base64
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

import markdown
import yaml

ROOT = Path(__file__).resolve().parent.parent


BARE_URL = re.compile(r"(?<![(<\"'])https?://[^\s<>()\"']+")


def autolink(md: str) -> str:
    """本文中の素の URL を <URL> にして、HTML でリンクになるようにする。

    Markdown の変換は素の URL をリンクにしないので、note に貼ると文字のままで、
    本人が毎週1本ずつ手でリンクを付けていた(2026-10-18 指摘)。
    写真の ![..](URL) や [..](URL) の中の URL は「(」の直後なので触らない。
    """
    return BARE_URL.sub(lambda m: f"<{m.group(0)}>", md)


def header_base(stem: str) -> str:
    """build.py が作った public/note/<日付>.png を base64 で返す。無ければその場で作る。

    header_hook のある下書き(2026-11-01 からの形)は、送る手順で入れた太い書体で毎回描き直す。
    """
    png = ROOT / "public" / "note" / f"{stem}.png"
    md = (ROOT / "data" / "note" / f"{stem}.md").read_text(encoding="utf-8")
    fm = yaml.safe_load(re.match(r"^---\r?\n(.*?)\r?\n---", md, re.S).group(1)) or {}
    import ogp  # main で sys.path に scripts を足してある
    if fm.get("header_hook"):
        site =yaml.safe_load((ROOT / "config" / "site.yaml").read_text(encoding="utf-8"))
        ogp.render_note_header(str(fm.get("title") or ""), str(fm.get("label") or "WEEKLY"),
                               str(fm["header_hook"]), str(fm.get("header_sub") or ""),
                               site["site"]["title"], png)
    if not png.exists():
        # ビルド全体は重いので、見出し画像だけ作る
        site =yaml.safe_load((ROOT / "config" / "site.yaml").read_text(encoding="utf-8"))
        ogp.render(str(fm.get("title") or ""), str(fm.get("label") or "WEEKLY"), site["site"]["title"], png,
                   photo_credit="製品画像: 各メーカー公式サイト・クラウドファンディングページより")
    if not png.exists():
        # フォントが無い環境だと ogp.render が黙って何も作らない。写真の合成が飛ぶので目立たせる
        print("⚠ 見出し画像の元を作れませんでした(日本語フォントが無い?)。"
              "TamakoStock では製品写真を合成できず、文字だけの見出し画像になります")
        return ""
    return base64.b64encode(png.read_bytes()).decode("ascii")


def main() -> int:
    if len(sys.argv) < 4:
        print("使い方: notify_note.py <下書き.md> <ingest_url> <token>")
        return 0
    path, url, token = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n(.*)$", text, re.S)
    if not m:
        print(f"⚠ {path.name}: front matter が読めません")
        return 0
    fm = yaml.safe_load(m.group(1)) or {}
    body = m.group(2).strip()
    sys.path.insert(0, str(ROOT / "scripts"))
    import ogp
    # 本数は note_weekly.py の検査(header_hook の字数)と同じく「## N.」の数で数える。
    # 写真の正規表現で数えると、1本だけ「画像:」の形が崩れた週に検査と食い違う(2026-11-29 レビュー)
    n_items = len(re.findall(r"(?m)^## \d+\.", body))
    grid = bool(fm.get("header_hook")) and n_items > 5
    site = yaml.safe_load((ROOT / "config" / "site.yaml").read_text(encoding="utf-8"))
    base = site["site"]["base_url"].rstrip("/")
    # サイト内の写真(/clips/… )は住所を補う。相対のままだと x-poster が写真を受け取れず、
    # 本文と見出し画像から抜けて残りがずれる(2026-12-27 の週、1本目の anyway)
    body = re.sub(r"(!\[[^\]]*\]\()/(?!/)", lambda m: f"{m.group(1)}{base}/", body)
    payload = {
        "id": path.stem,
        "title": fm.get("title") or "",
        "label": fm.get("label") or "",
        "hashtags": [str(h).lstrip("#") for h in (fm.get("hashtags") or [])],
        "markdown": body,
        "html": markdown.markdown(autolink(body), extensions=["sane_lists"]),
        # 製品の写真(1製品1枚)。note に本文を貼って写真が落ちたとき、GT タブから
        # 保存して差し込めるように、節の見出し・出典と組で送る。
        # 写真と「画像:」のあいだに空行があっても拾う(2026-12-20 の週は空行入りで、写真が0枚になり
        # x-poster の JPEG 変換と見出し画像の合成が丸ごと飛んだ)
        "images": [{"section": s, "url": u, "credit": c} for s, u, c in re.findall(
            r"(?m)^## (\d+\.[^\n]*)\n+!\[[^\]]*\]\(([^)\s]+)\)\n+画像[:：]\s*([^\n]+)", body)],
        # build.py が public/note/<日付>.png に作る見出し画像
        "headerImage": f"{base}/note/{path.stem}.png",
        # 見出し画像の元(文字だけ)。TamakoStock がここに製品写真を合成する(2026-10-18)。
        # 下書きを送る時点ではサイトの公開がまだなので、URL ではなく中身を送る。
        # 10選の週は下で重ね絵に差し替えるので、旧い形の見出しは描かない
        "headerBase": "" if grid else header_base(path.stem),
    }
    # x-poster が受け取る写真・枠は10まで(noteHeaderSlots)。11本以上書かれても10本で切る
    payload["images"] = payload["images"][:10]
    if grid:
        # 2026-11-29〜 10選の週: 写真を 5×2 に敷き詰め、暗い帯と題を上に重ねる形(BF バナーの形)。
        # 文字は透明な重ね絵で送り、TamakoStock が白い台紙に写真を入れてから重ねる(headerLayout "grid")。
        # 枠の数は写真の数(写真は payload["images"] の順に枠へ入る)
        n_slots = len(payload["images"]) or min(n_items, 10)
        title, hook = str(fm.get("title") or ""), str(fm["header_hook"])
        ov = ROOT / "public" / "note" / f"{path.stem}-grid.png"
        xov = ROOT / "public" / "note" / f"{path.stem}-grid-x.png"
        if ogp.render_note_grid(title, hook, ov, "note", n_slots) and \
                ogp.render_note_grid(title, hook, xov, "x", n_slots):
            payload["headerLayout"] = "grid"
            payload["headerBase"] = base64.b64encode(ov.read_bytes()).decode("ascii")
            payload["headerSlots"] = ogp.grid_slots("note", n_slots)
            payload["xCoverBase"] = base64.b64encode(xov.read_bytes()).decode("ascii")
            payload["xCoverSlots"] = ogp.grid_slots("x", n_slots)
        else:
            print("⚠ 10選の見出し画像の重ね絵を作れませんでした(日本語フォントが無い?)")
            payload["headerBase"] = header_base(path.stem)
    elif fm.get("header_hook"):
        # 写真を重ねる場所(1つ目が主役=「## 1.」の製品)。TamakoStock がこの位置に記事の順で入れる
        payload["headerSlots"] = ogp.NOTE_SLOTS
        # X 記事の表紙(5:2)も同じ形で。文字だけの元を送り、TamakoStock が X_SLOTS に写真を重ねる
        xpng = ROOT / "public" / "note" / f"{path.stem}-x.png"
        site_title = yaml.safe_load((ROOT / "config" / "site.yaml").read_text(encoding="utf-8"))["site"]["title"]
        if ogp.render_note_header(str(fm.get("title") or ""), str(fm.get("label") or "WEEKLY"),
                                  str(fm["header_hook"]), str(fm.get("header_sub") or ""),
                                  site_title, xpng, layout="x"):
            payload["xCoverBase"] = base64.b64encode(xpng.read_bytes()).decode("ascii")
            payload["xCoverSlots"] = ogp.X_SLOTS
    xfile = path.with_name(f"{path.stem}-x.txt")
    if xfile.is_file():
        x_text = xfile.read_text(encoding="utf-8").strip()
        payload["xLong"] = x_text
        # 写真は X 長文の並び順にそろえる(冒頭のつかみに使う製品が note と違うことがある)。
        # note の各製品は「写真 → … → 詳しくは: 記事URL」の順なので、写真を次の記事URLに結び付ける。
        img_of: dict[str, str] = {}
        pending = None
        for line in body.splitlines():
            m = re.match(r"^!\[[^\]]*\]\(([^)\s]+)\)", line)
            if m:
                pending = m.group(1)
                continue
            u = re.search(r"https://gadgetterminal\.com/posts/[\w.-]+\.html", line)
            if u and pending:
                img_of.setdefault(u.group(0), pending)
                pending = None
        order = re.findall(r"https://gadgetterminal\.com/posts/[\w.-]+\.html", x_text)
        payload["xImages"] = [img_of[u] for u in dict.fromkeys(order) if u in img_of][:4]
    req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), method="POST",
                                 headers={"Content-Type": "application/json",
                                          "Authorization": f"Bearer {token}"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"note の下書きを送りました: {r.read().decode('utf-8')}")
    except urllib.error.URLError as e:
        print(f"⚠ TamakoStock への送信に失敗しました(下書きは data/note/ に残っています): {e}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
