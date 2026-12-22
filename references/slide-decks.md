# Slide Decks：HTML スライド制作の規範

スライドを作るのはデザインの仕事で頻繁にある場面だ。この文書は HTML のスライドをうまく作る方法——アーキテクチャの選び方、1 ページのデザインから、PDF/PPTX の書き出しまでの全体の道筋——を説明する。

**このスキルがカバーする能力**：
- **HTML のプレゼン版（基本の成果物、常に既定で必ず作る）** → ページごとに独立した HTML + `assets/deck_index.html` でまとめ、ブラウザでキーボードでページを送り、全画面で発表する
- HTML → PDF の書き出し → `scripts/export_deck_pdf.mjs` / `scripts/export_deck_stage_pdf.mjs`
- HTML → 編集できる PPTX の書き出し → `references/editable-pptx.md` + `scripts/html2pptx.js` + `scripts/export_deck_pptx.mjs`（HTML を 4 つのハード制約どおりに書く必要がある）

> **⚠️ HTML が基本で、PDF/PPTX は派生物。** 最終的にどの形式を納品するにしても、まず HTML のまとめのプレゼン版（`index.html` + `slides/*.html`）を**必ず**作る。それがスライド作品の「ソース」だ。PDF/PPTX は HTML から 1 行のコマンドで書き出すスナップショット。
>
> **なぜ HTML を優先するか**：
> - 発表/デモの現場で最も使いやすい（プロジェクター / 画面共有でそのまま全画面、キーボードでページ送り、Keynote/PPT のソフトに依存しない）
> - 開発中は各ページを単独でダブルクリックして開いて確認でき、毎回書き出しを走らせ直す必要がない
> - PDF/PPTX の書き出しの唯一の上流になる（「書き出してから HTML を直す必要に気づき、また出し直す」無限ループを避ける）
> - 納品物を「HTML + PDF」や「HTML + PPTX」の 2 つにでき、受け取る人は好きなほうを使える
>
> 2026-04-22 のあるブランドのパンフレットの実測：13 ページの HTML + index.html のまとめを作り終えたら、`export_deck_pdf.mjs` 1 行で PDF を書き出せ、変更はゼロだった。HTML 版そのものが、そのままブラウザで発表できる納品物になる。

---

## 🛑 作り始める前に納品形式を確認する（最もハードな checkpoint）

**この判断は「1 ファイルか複数ファイルか」より先。** 2026-04-20 のオプション取引の役員会プロジェクトの実測：**手を動かす前に納品形式を確認しない = 2〜3 時間の手戻り。**

### 判断ツリー（HTML-first のアーキテクチャ）

すべての納品は同じ HTML のまとめのページ（`index.html` + `slides/*.html`）から始まる。納品形式が決めるのは **HTML の書き方の制約** と **書き出しのコマンド** だけ：

```
【常に既定 · 必須】 HTML のまとめのプレゼン版（index.html + slides/*.html）
   │
   ├── ブラウザでの発表 / ローカルの HTML のアーカイブだけ   → ここで完了。HTML の視覚の自由度は最大
   │
   ├── PDF も必要（印刷 / グループに送る / アーカイブ）     → export_deck_pdf.mjs で一発
   │                                          HTML の書き方は自由、視覚に制約なし
   │
   └── 編集できる PPTX も必要（同僚が文字を直す）    → 最初の 1 行の HTML から 4 つのハード制約どおりに書く
                                              export_deck_pptx.mjs で一発
                                              グラデーション / web component / 複雑な SVG を犠牲にする
```

### 作り始めるときの言い方（そのまま使える）

> 最終的な納品が HTML、PDF、PPTX のどれであっても、まずブラウザで切り替えて発表できる HTML のまとめ版（`index.html` にキーボードでのページ送りを付けたもの）を作ります——これが常に既定の基本の成果物です。そのうえで、追加で PDF / PPTX のスナップショットが要るかをお聞きします。
>
> どの書き出し形式が必要ですか？
> - **HTML だけ**（発表/アーカイブ）→ 視覚は完全に自由
> - **PDF も** → 同上、書き出しのコマンドが 1 つ増えるだけ
> - **編集できる PPTX も**（同僚が PPT で文字を直す）→ 最初の 1 行の HTML から 4 つのハード制約どおりに書く必要があり、視覚の表現がいくらか犠牲になります（グラデーションなし、web component なし、複雑な SVG なし）。

### なぜ「PPTX が要るなら最初から 4 つのハード制約に従う」のか

PPTX が編集できる前提は、`html2pptx.js` が DOM を要素ごとに PowerPoint のオブジェクトに翻訳できることだ。そのためには **4 つのハード制約** が要る：

1. body は 960pt × 540pt に固定（`LAYOUT_WIDE` に一致、13.333″ × 7.5″、1920×1080px ではない）
2. すべての文字を `<p>`/`<h1>`-`<h6>` に包む（div に直接文字を置くのは禁止、主な文字を `<span>` に持たせるのは禁止）
3. `<p>`/`<h*>` 自体に background/border/shadow を付けない（外側の div に置く）
4. `<div>` に `background-image` を使わない（`<img>` タグを使う）
5. CSS gradient を使わない、web component を使わない、複雑な SVG の装飾を使わない

**このスキルの既定の HTML は視覚の自由度が高い**——大量の span、入れ子の flex、複雑な SVG、web component（`<deck-stage>` など）、CSS のグラデーション——**ほとんどどれも、そのままでは html2pptx の制約を通らない**（実測では視覚主導の HTML をそのまま html2pptx にかけると、pass 率は 30% 未満）。

### 2 つの実際の道筋のコストの比較（2026-04-20 に実際に踏んだ）

| 道筋 | やり方 | 結果 | コスト |
|------|------|------|------|
| ❌ **まず自由に HTML を書き、後から PPTX を取り繕う** | 1 ファイルの deck-stage + 大量の SVG/span の装飾 | 編集できる PPTX に残る道は 2 つだけ：<br>A. pptxgenjs で数百行の座標を手書きでハードコード<br>B. 17 ページの HTML を Path A の形式に書き直す | 2〜3 時間の手戻り。しかも手書き版は**保守コストがずっと続く**（HTML の 1 文字を直すたびに、PPTX も手で同期し直す） |
| ✅ **最初から Path A の制約どおりに書く** | ページごとに独立した HTML + 4 つのハード制約 + 960×540pt | 1 つのコマンドで 100% 編集できる PPTX を書き出せ、ブラウザで全画面の発表もできる（Path A の HTML はブラウザで再生できる標準の HTML） | HTML を書くときに「文字をどう `<p>` に包むか」を 5 分余計に考えるだけで、手戻りはゼロ |

### 混合の納品はどうするか

ユーザーが「HTML で発表 **と** 編集できる PPTX が欲しい」と言う——**これは混合ではなく**、PPTX の要件が HTML の要件を包含している。Path A どおりに書いた HTML はそれ自体でブラウザで全画面の発表ができる（`deck_index.html` のつなぎ役を加えるだけ）。**追加のコストはない。**

ユーザーが「PPTX **と** アニメーション / web component が欲しい」と言う——**これは本当の矛盾**。ユーザーに伝える：編集できる PPTX が欲しいなら、これらの視覚の表現は犠牲になる。本人に取捨選択させ、こっそり pptxgenjs の手書きの案を進めない（ずっと続く保守の負債になる）。

### 後から PPTX が要るとわかったらどうするか（緊急の取り繕い）

ごくまれに：HTML を書き終えてから PPTX が要るとわかる。**fallback の流れ**に進むことを勧める（全体の説明は `references/editable-pptx.md` の末尾「Fallback：視覚重視のデザインが既にあるが、ユーザーが editable PPTX を譲らない」を参照）：

1. **第一候補：PDF に変える**（視覚は 100% 保たれ、クロスプラットフォームで、受け取る人は見て印刷できる）—— 受け取る人の実際の要件が「発表/アーカイブ」なら、PDF が最良の納品物
2. **次の候補：AI が視覚重視のデザインを下敷きに editable な HTML を書き直す** → editable PPTX を書き出す —— 色/レイアウト/文言のデザイン上の決定は保ち、グラデーション、web component、複雑な SVG などの視覚の表現を犠牲にする
3. **勧めない：pptxgenjs で手書きで再構築する**——位置、書体、揃えをすべて手で調整する必要があり、保守コストが高く、その後 HTML の 1 文字を直すたびに手で同期し直さなければならない

常に選択肢をユーザーに伝え、本人に決めさせる。**最初の反応で pptxgenjs を手書きし始めない**——それは最後の手段だ。

---

## 🛑 まとめて作る前に：まず 2 ページの showcase で grammar を決める

**deck が 5 ページ以上なら、1 ページ目から最後のページまでいきなり書くのは絶対にだめ。** 2026-04-22 のあるブランドのパンフレットの実戦で検証した正しい順序：

1. **視覚の違いが最も大きい 2 種類のページ**を先に showcase として作る（「表紙」+「感情/引用のページ」、または「表紙」+「製品紹介のページ」など）
2. スクリーンショットを撮ってユーザーに grammar（masthead / 書体 / 色 / 間隔 / 構造 / 和欧の比率）を確認してもらう
3. 方向が通ったら残りの N-2 ページをまとめて進め、どのページも確立した grammar を再利用する
4. すべて終わったら HTML のまとめ + PDF / PPTX の派生物を一緒に作る

**なぜか**：13 ページを最後まで一気に書く → ユーザーが「方向が違う」と言う = 13 回手戻り。先に 2 ページの showcase を作る → 方向が違っても手戻りは 2 回。視覚の grammar が一度確立すれば、残りの N ページの判断の余地は大きく狭まり、「内容をどう入れるか」だけが残る。

**showcase のページの選び方の原則**：視覚の構造が最も違う 2 ページを選ぶ。この 2 ページが通れば、その間の状態はどれも通る。

| Deck の種類 | 勧める showcase のページの組み合わせ |
|-----------|---------------------|
| B2B のパンフレット / 製品のプロモーション | 表紙 + 内容のページ（理念/情緒のページ） |
| ブランドの発表 | 表紙 + 製品の特長のページ |
| データの報告 | データの大きな図のページ + 分析の結論のページ |
| 教材のスライド | 章の扉のページ + 具体的な知識のページ |

---

## 📐 出版物の grammar のテンプレート（実測で再利用できる）

B2B のパンフレット / 製品のプロモーション / 長い報告の類の deck に向く。どのページもこの構造を再利用する = 13 ページの視覚が完全に一致し、手戻りゼロ。

### 各ページの骨組み

```
┌─ masthead（上部の strip + 横線）────────────┐
│  [logo 22-28px] · A Product Brochure                Issue · Date · URL │
├──────────────────────────────────────────┤
│                                          │
│  ── kicker（緑の短い横線 + uppercase のラベル）   │
│  CHAPTER XX · SECTION NAME                 │
│                                          │
│  H1（和文 Noto Serif JP 900）             │
│  重要な語だけブランドの主色に              │
│                                          │
│  English subtitle (Lora italic、サブタイトル)   │
│  ─────────── 区切り線 ──────────            │
│                                          │
│  [具体的な内容：2 段 60/40 / 2x2 grid / リスト] │
│                                          │
├──────────────────────────────────────────┤
│ section name                     XX / total │
└──────────────────────────────────────────┘
```

### スタイルの約束（そのまま使える）

- **H1**：和文 Noto Serif JP 900、文字サイズは情報量に応じて 80-140px、重要な語だけブランドの主色に（全文に色を積まない）
- **英文のサブ**：Lora italic 26-46px、ブランドの署名語（"AI team" など）は太字 + 主色の斜体
- **本文**：Noto Serif JP 17-21px、line-height 1.75-1.85
- **accent のハイライト**：本文の中で主色の太字で鍵となる語に印を付け、1 ページ 3 か所まで（多すぎるとアンカーの役割を失う）
- **背景**：暖かいオフホワイトの地 #FAFAFA + ごく淡い radial-gradient の noise（`rgba(33,33,33,0.015)`）で紙の感じを足す

### 視覚の主役は差別化しなければならない

13 ページがすべて「文字 + スクリーンショット 1 枚」では単調すぎる。**ページごとの視覚の主役の種類を入れ替える**：

| 視覚の種類 | 向いている section |
|---------|---------------|
| 表紙の組版（大きな文字 + masthead + pillar） | 1 ページ目 / 篇の扉 |
| 単体のキャラクターの portrait（特大のマスコット 1 体など） | 単一の概念/キャラクターの紹介 |
| 複数のキャラクターの集合写真 / アバターのカードを並べる | チーム / ユーザーの事例 |
| タイムラインのカードを段階的に | 「長期的な関係」「進化」を見せる |
| ナレッジグラフ / ノードをつないだ図 | 「協働」「流れ」を見せる |
| Before/After の比較カード + 中央の矢印 | 「変化」「違い」を見せる |
| 製品 UI のスクリーンショット + 縁取りのデバイスの枠 | 具体的な機能の紹介 |
| 大きな引用符の big-quote（半ページの大きな文字） | 情緒のページ / 問いのページ / 引用のページ |
| 実在の人物のアバター + 引用のカード（2×2 か 1×4） | ユーザーの証言 / 使用場面 |
| 大きな文字の裏表紙 + URL の楕円ボタン | CTA / 結び |

---

## ⚠️ よくある落とし穴（実戦のまとめ）

### 1. Chromium / Playwright で書き出すと絵文字がレンダリングされない

Chromium は既定でカラー絵文字のフォントを持っておらず、`page.pdf()` や `page.screenshot()` のときに絵文字が空の四角として表示される。

**対策**：Unicode の文字記号（`✦` `✓` `✕` `→` `·` `—`）で置き換えるか、いっそ普通の文字に変える（「📧 23 emails」ではなく「Email · 23」）。

### 2. `export_deck_pdf.mjs` が `Cannot find package 'playwright'` を出す

原因：ESM のモジュール解決は、スクリプトのある場所から上へ `node_modules` を探す。スクリプトは `~/.claude/skills/nop-design/scripts/` にあり、そこには依存がない。

**対策**：スクリプトを deck のプロジェクトのフォルダにコピーし（たとえば `brochure/build-pdf.mjs`）、プロジェクトの root で `npm install playwright pdf-lib` を走らせ、それから `node build-pdf.mjs --slides slides --out output/deck.pdf`。

### 3. Google Fonts の読み込みが終わる前にスクリーンショットを撮る → 和文がシステム既定のゴシックで表示される

Playwright でスクリーンショット/PDF を撮る前に、少なくとも `wait-for-timeout=3500` で webfont をダウンロードして paint させる。あるいはフォントを `shared/fonts/` に self-host してネットワークへの依存を減らす。

### 4. 情報密度の偏り：内容のページに詰め込みすぎ

あるパンフレットの理念のページの最初の版は 2×2 = 4 段 + 下部の 3 つの信条 = 7 ブロックの内容で、詰まっていて重複もあった。1×3 = 3 段に変えたら、すぐに息継ぎの感じが戻った。

**対策**：1 ページを「核となる情報 1 つ + 補助の点 3〜4 つ + 視覚の主役 1 つ」に収め、超えたら新しいページに分ける。**少ないほど多い**——観る人が 1 ページを見るのは 10 秒で、記憶の点を 4 つ与えるより 1 つ与えるほうが覚えやすい。

---

## 🛑 まずアーキテクチャを決める：1 ファイルか、複数ファイルか？

**この選択はスライドを作る最初のステップで、間違えると何度も落とし穴を踏む。この節を読み切ってから手を動かす。**

### 2 つのアーキテクチャの比較

| 観点 | 1 ファイル + `deck_stage.js` | **複数ファイル + `deck_index.html` のつなぎ役** |
|------|--------------------------|--------------------------------------|
| コードの構造 | 1 つの HTML で、すべての slide が `<section>` | ページごとに独立した HTML、`index.html` が iframe でつなぐ |
| CSS のスコープ | ❌ グローバルで、1 ページのスタイルが全ページに影響しうる | ✅ 自然に分離、iframe ごとに独立した世界 |
| 検証の粒度 | ❌ あるページに切り替えるのに JS の goTo が要る | ✅ 1 ページのファイルをダブルクリックすればブラウザで見られる |
| 並行の開発 | ❌ 1 つのファイルで、複数の agent が直すと衝突する | ✅ 複数の agent が違うページを並行で作れ、衝突ゼロで merge |
| デバッグの難しさ | ❌ 1 か所の CSS の誤りで deck 全体が崩れる | ✅ 1 ページの誤りはそのページだけに影響 |
| 埋め込みのインタラクション | ✅ ページをまたいだ状態の共有がとても簡単 | 🟡 iframe 間で postMessage が要る |
| PDF への印刷 | ✅ 組み込み | ✅ つなぎ役が beforeprint で iframe を走査 |
| キーボードのナビゲーション | ✅ 組み込み | ✅ つなぎ役に組み込み |

### どちらを選ぶか？（判断ツリー）

```
│ 問い：deck は何ページになる見込みか？
├── ≤10 ページ、in-deck のアニメーションやページをまたぐインタラクションが要る、pitch deck → 1 ファイル
└── ≥10 ページ、学術講義、教材、長い deck、複数の agent の並行 → 複数ファイル（推奨）
```

**既定では複数ファイルの道筋に進む**。それは「予備」ではなく、**長い deck とチームでの協働の主な道筋**だ。理由：1 ファイルのアーキテクチャの利点（キーボードのナビゲーション、印刷、scale）は複数ファイルにもすべてあり、複数ファイルのスコープの分離と検証のしやすさは 1 ファイルでは取り戻せない。

### なぜこの規則はこれほどハードなのか？（実際の事故の記録）

1 ファイルのアーキテクチャは、かつて AI 心理学の講義の deck を作る中で 4 つの落とし穴を続けて踏んだ：

1. **CSS の詳細度による上書き**：`.emotion-slide { display: grid }`（詳細度 10）が `deck-stage > section { display: none }`（詳細度 2）を打ち負かし、すべてのページが同時にレンダリングされて重なった。
2. **Shadow DOM の slot の規則が外側の CSS に押さえつけられる**：`::slotted(section) { display: none }` が outer rule の上書きを防げず、sections が隠れなかった。
3. **localStorage + hash のナビゲーションの競合**：更新すると hash の位置ではなく、localStorage が記録した古い位置で止まった。
4. **検証のコストが高い**：あるページを撮るのに `page.evaluate(d => d.goTo(n))` が必要で、`goto(file://.../slides/05-X.html)` で直接開くより倍遅く、しかもよくエラーになった。

根本の原因はすべて**単一のグローバルな名前空間**だ——複数ファイルのアーキテクチャは物理的な層でこれらの問題を消し去る。

---

## 道筋 A（既定）：複数ファイルのアーキテクチャ

### フォルダ構成

```
MyDeck/
├── index.html              # assets/deck_index.html からコピーし、MANIFEST を直す
├── shared/
│   ├── tokens.css          # 共有のデザイントークン（カラーパレット/文字サイズ/よく使う chrome）
│   └── fonts.html          # <link> で Google Fonts を読み込む（各ページで include）
└── slides/
    ├── 01-cover.html       # どのファイルも完全な 1920×1080 の HTML
    ├── 02-agenda.html
    ├── 03-problem.html
    └── ...
```

### 各スライドのテンプレートの骨組み

```html
<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<title>P05 · Chapter Title</title>
<link href="https://fonts.googleapis.com/css2?family=..." rel="stylesheet">
<link rel="stylesheet" href="../shared/tokens.css">
<style>
  /* このページ固有のスタイル。どんな class 名を使っても他のページを汚さない。*/
  body { padding: 120px; }
  .my-thing { ... }
</style>
</head>
<body>
  <!-- 1920×1080 の内容（body の width/height は tokens.css で固定）-->
  <div class="page-header">...</div>
  <div>...</div>
  <div class="page-footer">...</div>
</body>
</html>
```

**鍵となる制約**：
- `<body>` がキャンバスで、その上に直接レイアウトする。`<section>` や他の wrapper で包まない。
- `width: 1920px; height: 1080px` は `shared/tokens.css` の `body` の規則で固定する。
- `shared/tokens.css` を参照して共有のデザイントークン（カラーパレット、文字サイズ、page-header/footer など）を使う。
- フォントの `<link>` は各ページで自分で書く（fonts を個別に import してもコストは小さく、各ページが独立して開けることを保証する）。

### つなぎ役：`deck_index.html`

**`assets/deck_index.html` からそのままコピーする**。直す必要があるのは 1 か所だけ——`window.DECK_MANIFEST` の配列で、すべての slide のファイル名と人が読めるラベルを順に並べる：

```js
window.DECK_MANIFEST = [
  { file: "slides/01-cover.html",    label: "表紙" },
  { file: "slides/02-agenda.html",   label: "目次" },
  { file: "slides/03-problem.html",  label: "問題提起" },
  // ...
];
```

つなぎ役には組み込み済み：キーボードのナビゲーション（←/→/Home/End/数字キー/P で印刷）、scale + letterbox、右下のカウンター、localStorage での記憶、hash でのページ移動、印刷モード（iframe を走査してページごとに PDF を出力）。

#### 2 つの概観モード（自動調整 + 落とし穴防止、2026-06 に書き直し）

deck を開くと既定で**概観**に入り、ユーザーが指定しなければ秒数でランダムに：**グリッド grid 60% / 無限ギャラリー gallery 40%**（URL の `?ov=grid|gallery` か `window.DECK_OVERVIEW='grid'|'gallery'` で固定できる）。

- **グリッド grid（既定の主力）**：**iframe で本物の子ページをレンダリング**する（くっきりして、見たままで、サムネイル不要）。**自動調整**：1 画面に収まる → 対角に傾けて中央に敷き詰める。ページが多くて収まらない → カードは見やすい大きさを保ち、**縦にスクロール**する（何十ページを 1 画面に無理に詰め込んで切手のように縮めることは決してしない）。
- **無限ギャラリー gallery**：すべてのページを**継ぎ目なく無限に敷き詰め + ゆっくり漂い + わずかに呼吸するように拡大縮小**する。1 つの tile に全ページを含む（シャッフルして並べ、全ページを見終わるまで繰り返さない）。タイルが多いので、性能のために**`<img>` のサムネイルを使わなければならない**（下を参照）。thumb がないときは iframe にフォールバック。

🛑 **実戦から来た 3 つのハードな制約（このファイルを直す前に必ず読む。さもないと同じ轍を踏む）**：
1. **概観の壁で `transform-style: preserve-3d` をカードの壁に使うことは決してしない**。preserve-3d の 3D の場面では、ブラウザの「奥へ下がったカード」（上の列）の当たり判定が当てにならない → 上の列がクリックできず、中の列は効いたり効かなかったりする。**正解**：壁全体を **3D に傾けた 1 枚の平面**にし（preserve-3d を有効にしない）、すべてのカードを同じ平面に置き、クリックを 1 つの平面に逆投影する → 確実。hover には `translateZ` ではなく 2D の `scale` を使う。
2. **どのページ数でも自動調整しなければならない**：列数を固定 + 壁全体に強い傾きを固定で書くと、ページが増えたとたんにはみ出して角がつぶれ/透視が歪む。ページ数 + ビューポートで列数を計算し、行が多ければ傾きを平らにし、1 画面に収まらなければスクロールさせなければならない。
3. **サムネイルの解像度を低くしすぎない**：ギャラリーのサムネイルが 1000px 未満だと、hover で拡大したときにぼける。既定は 1600px。

**ギャラリーのためにサムネイルを生成する**：`scripts/gen_deck_thumbs.mjs` を使う（playwright で各ページを撮る + sharp で縮小）：
```bash
npm install playwright sharp
node gen_deck_thumbs.mjs --slides slides --out thumbs --width 1600
```
それから MANIFEST の各項目に `thumb: "thumbs/<同名>.jpg"` を加える。グリッドのモードは thumb を無視し（常に iframe）、ギャラリーのモードだけがそれを使う。

### 1 ページの検証（これが複数ファイルのアーキテクチャの決定的な利点）

どのスライドも独立した HTML。**1 枚作り終えたらブラウザでダブルクリックして開いて見る**：

```bash
open slides/05-personas.html
```

Playwright のスクリーンショットも `goto(file://.../slides/05-personas.html)` で直接開くので、JS でのページ移動は要らず、他のページの CSS に邪魔されることもない。これで「少し直して少し確かめる」ワークフローのコストはほぼゼロになる。

### 並行の開発

各スライドのタスクを別々の agent に割り振り、同時に走らせる——HTML ファイルは互いに独立しているので、merge で衝突しない。長い deck ではこの並行のやり方で制作時間を 1/N に圧縮できる。

### `shared/tokens.css` に何を置くか

**本当にページをまたいで共用する**ものだけを置く：

- CSS 変数（カラーパレット、文字サイズの段階、間隔の段階）
- `body { width: 1920px; height: 1080px; }` のような canvas の固定
- `.page-header` / `.page-footer` のような、どのページでもまったく同じものを使う chrome

1 ページのレイアウトの class を詰め込**まない**——それは 1 ファイルのアーキテクチャのグローバルな汚染の問題に逆戻りする。

---

## 道筋 B（小さな deck）：1 ファイル + `deck_stage.js`

≤10 ページで、ページをまたいで状態を共有する必要がある（たとえば React の tweaks のパネル 1 つで全ページを操作する）場面や、pitch deck の demo のようにきわめてコンパクトさが求められる場面に向く。

### 基本の使い方

1. `assets/deck_stage.js` から内容を読み、HTML の `<script>` に埋め込む（か `<script src="deck_stage.js">`）
2. body の中で `<deck-stage>` で slide を包む
3. 🛑 **script タグは `</deck-stage>` の後に置かなければならない**（下のハードな制約を参照）

```html
<body>

  <deck-stage>
    <section>
      <h1>Slide 1</h1>
    </section>
    <section>
      <h1>Slide 2</h1>
    </section>
  </deck-stage>

  <!-- ✅ 正しい：script は deck-stage の後 -->
  <script src="deck_stage.js"></script>

</body>
```

### 🛑 Script の位置のハードな制約（2026-04-20 に実際に踏んだ）

**`<script src="deck_stage.js">` を `<head>` に置いてはいけない。** たとえ `<head>` で `customElements` を定義できても、parser が `<deck-stage>` の開始タグを解析した時点で `connectedCallback` が起動する——このとき子の `<section>` はまだ parse されておらず、`_collectSlides()` は空の配列を受け取り、counter は `1 / 0` を表示し、すべてのページが同時に重なってレンダリングされる。

**合法な書き方は 3 つ**（どれか 1 つ）：

```html
<!-- ✅ 最も推奨：script は </deck-stage> の後 -->
</deck-stage>
<script src="deck_stage.js"></script>

<!-- ✅ これも可：script は head だが defer を付ける -->
<head><script src="deck_stage.js" defer></script></head>

<!-- ✅ これも可：module のスクリプトは天然で defer -->
<head><script src="deck_stage.js" type="module"></script></head>
```

`deck_stage.js` 自体に `DOMContentLoaded` での遅延収集の防御が組み込まれているので、script を head に置いても完全には壊れない——ただし `defer` か body の末尾に置くほうがやはりきれいなやり方で、防御の分岐に頼らずに済む。

### ⚠️ 1 ファイルのアーキテクチャの CSS の罠（必ず読む）

1 ファイルのアーキテクチャで最もよくある落とし穴——**`display` 属性が 1 ページのスタイルに奪われる**。

よくある誤った書き方 1（section に直接 display: flex を書く）：

```css
/* ❌ 外側の CSS の詳細度 2 が、shadow DOM の ::slotted(section){display:none}（これも 2）を上書きする */
deck-stage > section {
  display: flex;            /* すべてのページが同時に重なってレンダリングされる！ */
  flex-direction: column;
  padding: 80px;
  ...
}
```

よくある誤った書き方 2（section に詳細度の高い class がある）：

```css
.emotion-slide { display: grid; }   /* 詳細度：10、もっと悪い */
```

どちらも **すべての slide が同時に重なってレンダリングされる**——counter は `1 / 10` と表示して正常を装うかもしれないが、見た目では 1 ページ目が 2 ページ目を覆い、2 ページ目が 3 ページ目を覆っている。

### ✅ Starter CSS（作り始めにそのまま copy、落とし穴を踏まない）

**section 自体**は「見える/見えない」だけを管理し、**layout（flex/grid など）は `.active` に書く**：

```css
/* section は display 以外の共通のスタイルだけを定義する */
deck-stage > section {
  background: var(--paper);
  padding: 80px 120px;
  overflow: hidden;
  position: relative;
  /* ⚠️ ここに display を書かない！ */
}

/* 「アクティブでなければ隠す」を固定——詳細度 + 重みの二重の保険 */
deck-stage > section:not(.active) {
  display: none !important;
}

/* アクティブなページだけに必要な display + layout を書く */
deck-stage > section.active {
  display: flex;
  flex-direction: column;
  justify-content: center;
}

/* 印刷モード：すべてのページを表示し、:not(.active) を上書きする */
@media print {
  deck-stage > section { display: flex !important; }
  deck-stage > section:not(.active) { display: flex !important; }
}
```

代わりの案：**1 ページの flex/grid を内側の wrapper の `<div>` に書き**、section 自体は常に `display: block/none` の切り替え役だけにする。これが最もきれいなやり方：

```html
<deck-stage>
  <section>
    <div class="slide-content flex-layout">...</div>
  </section>
</deck-stage>
```

### カスタムのサイズ

```html
<deck-stage width="1080" height="1920">
  <!-- 9:16 の縦型 -->
</deck-stage>
```

---

## Slide Labels

deck_stage と deck_index はどちらも各ページにラベルを付ける（カウンターに表示）。**もっと意味のある** label を与える：

**複数ファイル**：`MANIFEST` に `{ file, label: "04 問題提起" }` と書く
**1 ファイル**：section に `<section data-screen-label="04 Problem Statement">` を付ける

**鍵：スライドの番号は 0 ではなく 1 から始める**。

ユーザーが「slide 5」と言うとき、それは 5 枚目のことで、配列の位置 `[4]` では決してない。人は 0-indexed では話さない。

---

## Speaker Notes

**既定では付けない**。ユーザーがはっきり求めたときだけ付ける。

speaker notes を付ければ、スライドの文字を最小限に減らし、focus on impactful visuals できる——notes が完全な台本を担う。

### 形式

**複数ファイル**：`index.html` の `<head>` に書く：

```html
<script type="application/json" id="speaker-notes">
[
  "1 枚目の台本...",
  "2 枚目の台本...",
  "..."
]
</script>
```

**1 ファイル**：同じ位置。

### Notes の書き方の要点

- **完全に**：要点のメモではなく、本当に話す言葉
- **会話調で**：書き言葉ではなく、普段話すように
- **対応させる**：配列の N 番目が N 枚目のスライドに対応する
- **長さ**：200〜400 字が最良
- **感情の線**：アクセント、間、強調点に印を付ける

---

## スライドのデザインのパターン

### 1. システムを 1 つ作る（必須）

design context を探り終えたら、**まず使うシステムを口頭で述べる**：

```markdown
Deck のシステム：
- 背景色：最大 2 種類（90% 白 + 10% 濃い色の section divider）
- 書体：display は Instrument Serif、body は Geist Sans
- リズム：section divider は full-bleed の色地 + 白い文字、普通の slide は白地
- 画像：hero slide は full-bleed の写真、data slide は chart

このシステムで作ります。問題があれば教えてください。
```

ユーザーが確認してから先へ進む。

### 2. よく使う slide layouts

- **Title slide**：単色の背景 + 巨大な見出し + サブタイトル + 作者/日付
- **Section divider**：色の背景 + 章の番号 + 章の見出し
- **Content slide**：白地 + 見出し + 1-3 bullet points
- **Data slide**：見出し + 大きなグラフ/数字 + 短い説明
- **Image slide**：full-bleed の写真 + 下部の小さな caption
- **Quote slide**：余白 + 巨大な quote + attribution
- **Two-column**：左右の比較（vs / before-after / problem-solution）

1 つの deck で使う layout は最大 4〜5 種類。

### 3. Scale（もう一度強調）

- 本文は最小 **24px**、理想は 28-36px
- 見出しは **60-120px**
- Hero の文字は **180-240px**
- スライドは 10 メートル離れて見るものなので、文字は十分に大きく

### 4. 視覚のリズム

Deck には **intentional variety** が要る：

- 色のリズム：ほとんどは白地 + ときどき色の section divider + ときどき dark の区間
- 密度のリズム：text-heavy な数枚 + image-heavy な数枚 + 余白の quote の数枚
- 文字サイズのリズム：普通の見出し + ときどき巨大な hero の文字

**どのスライドも同じ見た目にしない**——それは PPT のテンプレートで、デザインではない。

### 5. 空間の息継ぎ（データの密なページでは必読）

**初心者が最も踏みやすい落とし穴**：置ける情報をすべて 1 ページに詰め込む。

情報密度 ≠ 有効な情報伝達。学術/講演の類の deck では特に抑制が要る：

- リスト/行列のページ：N 個の要素をすべて同じ大きさに描かない。**主従の層分け**を使う——今日話す 5 つを大きくして主役にし、残りの 16 個は小さくして背景の hint にする。
- 大きな数字のページ：数字そのものが視覚の主役。周りの caption は 3 行を超えないこと。超えると観る人の目が行き来する。
- 引用のページ：引用と attribution の間に余白を置いて離し、くっつけない。

「データは主役か」「文字が詰まっていないか」の 2 つで自己審査し、余白が少し不安になるくらいまで直す。

---

## PDF として印刷する

**複数ファイル**：`deck_index.html` が既に `beforeprint` イベントを処理し、ページごとに PDF を出力する。

**1 ファイル**：`deck_stage.js` も同じく処理する。

印刷のスタイルは既に書いてあり、`@media print` の CSS を追加で書く必要はない。

---

## PPTX / PDF として書き出す（セルフサービスのスクリプト）

HTML を優先するのが第一の原則。しかしユーザーはよく PPTX/PDF での納品を必要とする。汎用のスクリプトを 2 つ用意していて、**どの複数ファイルの deck でも使える**。`scripts/` の下にある：

### `export_deck_pdf.mjs` — ベクターの PDF を書き出す（複数ファイルのアーキテクチャ）

```bash
node scripts/export_deck_pdf.mjs --slides <slides-dir> --out deck.pdf
```

**特徴**：
- 文字は**ベクターのまま**（コピーでき、検索できる）
- 視覚は 100% 忠実（Playwright 内蔵の Chromium でレンダリングしてから印刷）
- **HTML を 1 文字も直す必要がない**
- 各 slide を独立に `page.pdf()` し、`pdf-lib` で結合する

**依存**：`npm install playwright pdf-lib`

**制限**：PDF では文字をもう編集できない——直すなら HTML に戻って直す。

### `export_deck_stage_pdf.mjs` — 1 ファイルの deck-stage のアーキテクチャ専用 ⚠️

**いつ使うか**：deck が 1 つの HTML ファイル + `<deck-stage>` の web component が N 個の `<section>` を包む（つまり道筋 B のアーキテクチャ）とき。このとき `export_deck_pdf.mjs` の「HTML ごとに 1 回 `page.pdf()`」のやり方は通らないので、この専用のスクリプトに進む必要がある。

```bash
node scripts/export_deck_stage_pdf.mjs --html deck.html --out deck.pdf
```

**なぜ export_deck_pdf.mjs を再利用できないか**（2026-04-20 に実際に踏んだ記録）：

1. **Shadow DOM は `!important` に勝つ**：deck-stage の shadow CSS には `::slotted(section) { display: none }`（active の 1 枚だけ `display: block`）がある。light DOM で `@media print { deck-stage > section { display: block !important } }` としても押さえきれない——`page.pdf()` が print のメディアを起動すると、Chromium の最終的なレンダリングには active の 1 枚しか残らず、結果**PDF 全体が 1 ページだけ**（現在 active の slide の繰り返し）になる。

2. **各ページに goto をループしても 1 ページしか出ない**：直感的な解法「各 `#slide-N` に 1 回ずつ navigate してから `page.pdf({pageRanges:'1'})`」も失敗する——print CSS の shadow DOM の外にも `deck-stage > section { display: block }` の規則があり、それが override されたあと、最終的なレンダリングは常に section のリストの最初のもの（navigate したページではない）になる。結果、17 回のループで P01 の表紙が 17 枚できる。

3. **absolute の子要素が次のページへ飛ぶ**：すべての section をレンダリングさせることに成功しても、section 自体が `position: static` なら、その absolute で配置した `cover-footer`/`slide-footer` は initial containing block を基準に配置される——section が print で 1080px の高さに強制されると、absolute の footer が次のページに押し出されることがある（PDF が section の数より 1 ページ多くなり、余分なページには孤児の footer だけが入っている、という形で現れる）。

**修正の戦略**（スクリプトに実装済み）：

```js
// HTML を開いたあと、page.evaluate で section を deck-stage の slot から抜き出し、
// body の下の普通の div に直接掛け、position:relative + 固定サイズを inline の style で保証する
await page.evaluate(() => {
  const stage = document.querySelector('deck-stage');
  const sections = Array.from(stage.querySelectorAll(':scope > section'));
  document.head.appendChild(Object.assign(document.createElement('style'), {
    textContent: `
      @page { size: 1920px 1080px; margin: 0; }
      html, body { margin: 0 !important; padding: 0 !important; }
      deck-stage { display: none !important; }
    `,
  }));
  const container = document.createElement('div');
  sections.forEach(s => {
    s.style.cssText = 'width:1920px!important;height:1080px!important;display:block!important;position:relative!important;overflow:hidden!important;page-break-after:always!important;break-after:page!important;background:#F7F4EF;margin:0!important;padding:0!important;';
    container.appendChild(s);
  });
  // 最後のページは改ページを禁じ、末尾の空白ページを避ける
  sections[sections.length - 1].style.pageBreakAfter = 'auto';
  sections[sections.length - 1].style.breakAfter = 'auto';
  document.body.appendChild(container);
});

await page.pdf({ width: '1920px', height: '1080px', printBackground: true, preferCSSPageSize: true });
```

**なぜこれでうまくいくか**：
- section を shadow DOM の slot から light DOM の普通の div へ引き抜く——`::slotted(section) { display: none }` の規則を完全に迂回する
- inline の `position: relative` で absolute の子要素を section 基準で配置させ、はみ出さない
- `page-break-after: always` でブラウザの印刷時に各 section を独立した 1 ページにする
- `:last-child` は改ページせず、末尾の空白ページを避ける

**`mdls -name kMDItemNumberOfPages` で検証するときの注意**：macOS の Spotlight の metadata にはキャッシュがあり、PDF を書き直したあとは `mdimport file.pdf` を走らせて強制的に更新しないと、古いページ数が表示される。`pdfinfo` か `pdftoppm` でファイル数を数えるのが本当の数。

---

### `export_deck_pptx.mjs` — 編集できる PPTX を書き出す

```bash
# 唯一のモード：テキストボックスがネイティブで編集できる（フォントはシステムフォントにフォールバックする）
node scripts/export_deck_pptx.mjs --slides <dir> --out deck.pptx
```

仕組み：`html2pptx` が要素ごとに computedStyle を読んで DOM を PowerPoint のオブジェクト（text frame / shape / picture）に翻訳する。文字は本物のテキストボックスになり、PPT でダブルクリックすれば編集できる。

**ハードな制約**（HTML がこれを満たさないとそのページは skip される。詳しい説明は `references/editable-pptx.md` を参照）：
- すべての文字は `<p>`/`<h1>`-`<h6>`/`<ul>`/`<ol>` の中になければならない（裸のテキストの div は禁止）
- `<p>`/`<h*>` タグ自体に background/border/shadow を付けない（外側の div に置く）
- `::before`/`::after` で装飾の文字を挿入しない（疑似要素は取り出せない）
- inline の要素（span/em/strong）に margin を付けない
- CSS gradient を使わない（レンダリングできない）
- div に `background-image` を使わない（`<img>` を使う）

スクリプトは自動の前処理を**しない**：裸のテキストの div は最もよくある違反で、そのままエラーになってそのページは飛ばされるので、HTML のソースの段階で文字を `<p>`/`<h1>`-`<h6>`/`<ul>`/`<ol>` に包まなければならない。他の違反（p に border、span に margin など）も同じくソースで合法にする。

**フォントのフォールバックの caveat**：
- Playwright は webfont で text-box のサイズを測り、PowerPoint/Keynote はその機械のフォントでレンダリングする
- 両者が違うと**はみ出しやずれ**が起こる——どのページも目で確認する
- 対象の機械に HTML で使ったフォントを入れておくか、`system-ui` にフォールバックすることを勧める

**視覚優先の場面ではこの道筋を使わない** → `export_deck_pdf.mjs` で PDF を出すことに切り替える。PDF は視覚が 100% 忠実で、ベクターで、クロスプラットフォームで、文字を検索できる——視覚優先の deck の本当の行き先で、「編集できない妥協」などではない。

### 最初から HTML を書き出しに優しくする

性能が最も安定する deck：**HTML を書く段階から editable の 4 つのハード制約どおりに書く**。こうすれば `export_deck_pptx.mjs` はそのまま全部 pass する。追加のコストは大きくない：

```html
<!-- ❌ 良くない -->
<div class="title">鍵となる発見</div>

<!-- ✅ 良い（p で包み、class は継承） -->
<p class="title">鍵となる発見</p>

<!-- ❌ 良くない（border が p にある） -->
<p class="stat" style="border-left: 3px solid red;">41%</p>

<!-- ✅ 良い（border は外側の div に） -->
<div class="stat-wrap" style="border-left: 3px solid red;">
  <p class="stat">41%</p>
</div>
```

### いつどれを選ぶか

| 場面 | 推奨 |
|------|------|
| 主催者に渡す/アーカイブに保存する | **PDF**（汎用、高い忠実度、文字を検索できる） |
| 協力者に送って文字を微調整してもらう | **PPTX editable**（フォントのフォールバックを受け入れる） |
| 現場で発表する、内容は直さない | **PDF**（ベクターで忠実、クロスプラットフォーム） |
| HTML が第一の表示媒体 | ブラウザでそのまま再生し、書き出しはバックアップにすぎない |

## 編集できる PPTX として書き出す深い道筋（長期のプロジェクトだけ）

deck を長く保守し、何度も直し、チームで協働するなら——**最初から html2pptx の制約どおりに HTML を書く**ことを勧める。こうすれば `export_deck_pptx.mjs` はそのまま全部 pass する。詳しくは `references/editable-pptx.md`（4 つのハード制約 + HTML のテンプレート + よくある間違いの早見表 + 視覚重視のデザインが既にあるときの fallback の流れ）を参照。

---

## よくある質問

**複数ファイル：iframe の中のページが開けない / 真っ白**
→ `MANIFEST` の `file` のパスが `index.html` から見て正しいか確認する。ブラウザの DevTools で iframe の src に直接アクセスできるか見る。

**複数ファイル：あるページのスタイルが他のページとぶつかる**
→ ありえない（iframe で分離されている）。ぶつかっていると感じるなら、それはキャッシュ——Cmd+Shift+R で強制的に更新する。

**1 ファイル：複数の slide が同時に重なってレンダリングされる**
→ CSS の詳細度の問題。上の「1 ファイルのアーキテクチャの CSS の罠」の節を参照。

**1 ファイル：拡大縮小がおかしく見える**
→ すべての slide が `<section>` として `<deck-stage>` の直下に掛かっているか確認する。間に `<div>` を挟めない。

**1 ファイル：特定の slide に飛びたい**
→ URL に hash を付ける：`index.html#slide-5` で 5 枚目に飛ぶ。

**どちらのアーキテクチャにも当てはまる：画面によって文字の位置が一致しない**
→ 固定サイズ（1920×1080）と `px` の単位を使い、`vw`/`vh` や `%` を使わない。拡大縮小は一括で処理する。

---

## 検証のチェックリスト（deck を作り終えたら必ず通す）

1. [ ] ブラウザで `index.html`（か主な HTML）を直接開き、1 ページ目に壊れた画像がなく、フォントが読み込まれていることを確認する
2. [ ] → キーで各ページへ送り、空白のページもレイアウトのずれもない
3. [ ] P キーで印刷プレビューし、各ページがちょうど A4（か 1920×1080）1 枚で、切れていない
4. [ ] ランダムに 3 ページを選んで Cmd+Shift+R で強制更新し、localStorage の記憶が正しく働く
5. [ ] Playwright でまとめてスクリーンショットを撮り（複数ファイルのアーキテクチャ：`slides/*.html` を走査、1 ファイルのアーキテクチャ：goTo で切り替え）、人の目で一通り確認する
6. [ ] `TODO` / `placeholder` の残りを検索し、すべて片付いていることを確認する
