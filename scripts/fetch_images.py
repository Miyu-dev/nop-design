#!/usr/bin/env python3
"""
Wikimedia Commons から実写画像（パブリックドメイン / CC）を取得する。nop-design の「内容型デザインには実写画像を使う」ためのもの（Phase 3.5）。

このスクリプトがある理由：内容型デザイン（オウム/コーヒー/マレーシア…）は実写画像を使うべきで、CSS の色ブロックでごまかしてはいけない。
毎回モデルに取得処理をその場で書かせると遅いうえ落とし穴を踏みやすい（プロキシの解除を忘れて TLS が失敗 / 規約どおりの UA を忘れて 429）。ここに固めておき、次からはキーワードを変えるだけにする。

使い方：
  python3 scripts/fetch_images.py --query "Petronas Towers" "Langkawi beach" "George Town street" \
      --out プロジェクト/assets/img --count 2 --width 1600

各 query について先頭 count 枚を取り、width に縮小して out にダウンロードし、一覧（パス | ライセンス | 作者 | 出典ページ）を表示して誠実さの確認に使う。
1 枚も取れなければ → 終了コード 1。Phase 3.5 の画像取得の 3 段階の代替（Unsplash/Pexels → 画像生成 → 正直なプレースホルダー）に進むよう案内する。
"""
import argparse, json, os, re, sys, urllib.parse, urllib.request

# ① プロキシを解除：ローカルの curl/urllib がプロキシを通ると TLS が失敗することがある
for _k in ("ALL_PROXY", "all_proxy", "HTTP_PROXY", "http_proxy", "HTTPS_PROXY", "https_proxy"):
    os.environ.pop(_k, None)

API = "https://commons.wikimedia.org/w/api.php"
# ② 規約どおりの User-Agent は必須。ないと Wikimedia は 429 を返す
UA = "nop-design-image-fetcher/1.0 (https://github.com/Miyu-dev/nop-design)"


def _api_get(params):
    url = API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


CTYPE_EXT = {"image/jpeg": ".jpg", "image/png": ".png", "image/webp": ".webp", "image/gif": ".gif", "image/svg+xml": ".svg"}


def _safe(name):
    return re.sub(r"[^\w\-.]", "_", name)[:60]


def fetch(query, out, count, width):
    params = {
        "action": "query", "format": "json", "generator": "search",
        "gsrsearch": query, "gsrnamespace": 6, "gsrlimit": count,
        "prop": "imageinfo", "iiprop": "url|extmetadata", "iiurlwidth": width,
    }
    try:
        data = _api_get(params)
    except Exception as e:
        print(f"[FAIL search] {query}: {e}", file=sys.stderr)
        return []
    pages = (data.get("query", {}) or {}).get("pages", {})
    got = []
    for p in list(pages.values())[:count]:
        ii = (p.get("imageinfo") or [{}])[0]
        thumb = ii.get("thumburl") or ii.get("url")
        if not thumb:
            continue
        meta = ii.get("extmetadata", {}) or {}
        lic = (meta.get("LicenseShortName", {}) or {}).get("value", "?")
        artist = re.sub("<[^>]+>", "", (meta.get("Artist", {}) or {}).get("value", "?")).strip()
        # 拡張子は URL のパスからだけ取る（サムネイルの URL には ?utm_source=commons.wikimedia.org… が付き、文字列全体に splitext すると .org&… を取ってしまう）
        ext = os.path.splitext(urllib.parse.urlparse(thumb).path)[1].lower()
        fn = _safe(query) + "_" + _safe(p.get("title", "img").replace("File:", ""))
        fn = os.path.splitext(fn)[0][:55]
        try:
            req = urllib.request.Request(thumb, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                body, ctype = r.read(), (r.headers.get("Content-Type") or "").split(";")[0]
            ext = CTYPE_EXT.get(ctype) or (ext if ext in (".jpg", ".jpeg", ".png", ".webp", ".gif", ".svg") else ".jpg")
            path = os.path.join(out, fn + ext)
            with open(path, "wb") as f:
                f.write(body)
            got.append(path)
            print(f"[OK] {path}  | {lic} | {artist} | {ii.get('descriptionurl','')}")
        except Exception as e:
            print(f"[FAIL dl] {thumb}: {e}", file=sys.stderr)
    if not got:
        print(f"[EMPTY] 「{query}」は取得できなかった——キーワードを変えるか、Phase 3.5 の代替に進む", file=sys.stderr)
    return got


def main():
    ap = argparse.ArgumentParser(description="Wikimedia Commons の実写画像取得（nop-design Phase 3.5）")
    ap.add_argument("--query", nargs="+", required=True, help="1 つ以上の英語キーワード（英語のほうがヒット率が高い）")
    ap.add_argument("--out", required=True, help="出力ディレクトリ（推奨 プロジェクト/assets/img）")
    ap.add_argument("--count", type=int, default=2, help="キーワードごとの取得枚数（既定 2）")
    ap.add_argument("--width", type=int, default=1600, help="縮小後の幅 px（既定 1600）")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    allgot = []
    for q in a.query:
        allgot += fetch(q, a.out, a.count, a.width)
    print(f"\n=== 合計 {len(allgot)} 枚を {a.out} にダウンロード ===")
    print("⚠️ 誠実さの確認：各画像を外すと情報が損なわれるか？ライセンスはこの用途を許すか？合わないものは削除する。")
    if not allgot:
        print("❌ すべて失敗 → Phase 3.5 の画像取得の 3 段階の代替へ（Unsplash/Pexels → 画像生成 → 正直なプレースホルダー。作業は止めない）", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    for _s in (sys.stdout, sys.stderr):   # Windows の端末（cp932）でも ✓ ✗ などの記号で落ちないように
        try:
            _s.reconfigure(encoding='utf-8', errors='replace')
        except Exception:
            pass
    main()
