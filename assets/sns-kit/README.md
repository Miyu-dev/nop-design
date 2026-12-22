# sns-kit：SNS 画像セットの共通部品

Instagram・X・note などの画像セットを HTML で組むための最小限の部品です。見本ページや素材は同梱していません。画像とデータはユーザー自身のものを使ってください（`references/materials.md`）。

- `sns.css`：ページの箱（既定 1080×1350）、絵巻（`.sns-strip`）、点描の紙面、切り抜き画像の影（`.cutout`）、文字サイズの下限の変数。
- `sns.js`：`SNS.number()` ページ番号、`SNS.straddle()` 継ぎ目をまたぐ配置、`SNS.wire()` / `SNS.perch()` 絵巻を貫く線と、その上に立たせる切り抜き画像。

## 使い方

1. このフォルダをプロジェクトの `_kit/` にコピーする。
2. HTML で `<link rel="stylesheet" href="_kit/sns.css"><script src="_kit/sns.js"></script>` を読み込む。
3. `<main class="sns-deck">` の中に 1 枚 1 つの `<section class="sns-page">` を並べる。
4. `python3 "$HD/scripts/sns_render.py" ページ.html --out 出力/` で切り出しと診断を行う。

サイズを変えるときは、ページの CSS で `:root{--W:1600px;--H:900px}` のように上書きし、`sns_render.py --size 1600x900` とそろえます。媒体ごとの寸法と文字サイズの下限は `references/modules/sns-jp.md` を参照してください。
