# 編集できる PPTX の書き出し：HTML のハード制約 + サイズの決め方 + よくある間違い

この文書は、**`scripts/html2pptx.js` + `pptxgenjs` で HTML を要素ごとに本物の編集できる PowerPoint のテキストボックスに翻訳する**ルートを扱う。これは `export_deck_pptx.mjs` が対応している唯一のルートでもある。

> ## 🔴 まずルートを選ぶ：この文書は 2 つのルートのうち 1 つだけを扱う
>
> | 状況 | どちらに進むか |
> |---|---|
> | **HTML がまだない**、ゼロから deck を作る | **この文書**（4 つのハード制約どおりに書く → `html2pptx.js`）。構造がいちばんきれいで、後からの編集に最も向く |
> | **HTML が既にある**、視覚主導（flex / 中央寄せ / 裸のテキスト / 背景画像 / SVG のグラフ） | → `references/pptx-from-rendered-html.md`（レンダリング後の座標を読む。**改修ゼロ**） |
> | **クライアントが「必ずうちのテンプレートで」と言う** | → 同上、**そのルートしかない**。pptxgenjs は既存の pptx を土台にマスターを継承できない |
>
> 2 つのルートを同じプロジェクトで混ぜないこと。以下の 4 つの制約はこの文書のルートでだけ成り立つ——
> 既に書いた視覚重視のデザインを、PPTX に変換するために適合した構造へ書き直す**必要はない**。
>
> **核となる前提**：このルートを使うなら、HTML は最初の 1 行から以下の 4 つの制約どおりに書く。**書き終えてから変換するのではない**——後から取り繕うと 2〜3 時間の手戻りになる（2026-04-20 のオプション取引の役員会プロジェクトで実際に踏んだ）。

---

## キャンバスのサイズ：960×540pt（LAYOUT_WIDE）を使う

PPTX の単位は **inch**（物理的なサイズ）で、px ではない。決め方の原則：body の computedStyle のサイズを **presentation layout の inch のサイズに一致させる**（±0.1"。`html2pptx.js` のサイズ一致チェックで強制される）。

### 3 つの候補サイズの比較

| HTML body | 物理サイズ | 対応する PPT layout | いつ選ぶか |
|---|---|---|---|
| **`960pt × 540pt`** | **13.333″ × 7.5″** | **pptxgenjs `LAYOUT_WIDE`** | ✅ **既定の推奨**（現代の PowerPoint の 16:9 標準） |
| `720pt × 405pt` | 10″ × 5.625″ | カスタム | ユーザーが「古い PowerPoint の Widescreen」テンプレートを指定したときだけ |
| `1920px × 1080px` | 20″ × 11.25″ | カスタム | ❌ この文書のルートでは非標準のサイズで、投影すると文字が異様に小さく見える。⚠️ ただし**クライアントのテンプレートを継承するときはキャンバスをテンプレートに合わせる必要がある**（26.67″×15″ に実際に遭遇した）。そのルートは `pptx-from-rendered-html.md` を参照 |

**HTML のサイズを解像度だと考えないこと。** PPTX はベクターの文書で、body のサイズが決めるのは**物理的なサイズ**であって精細さではない。巨大な body（20″×11.25″）にしても文字はくっきりしない——キャンバスに対して文字の pt が相対的に小さくなるだけで、投影や印刷ではかえって見栄えが悪い。

### body の書き方は 3 つのどれでもよい（等価）

```css
body { width: 960pt;  height: 540pt; }    /* いちばん明快、推奨 */
body { width: 1280px; height: 720px; }    /* 等価、px に慣れている人向け */
body { width: 13.333in; height: 7.5in; }  /* 等価、インチの感覚 */
```

対応する pptxgenjs のコード：

```js
const pptx = new pptxgen();
pptx.layout = 'LAYOUT_WIDE';  // 13.333 × 7.5 inch、カスタム不要
```

---

## 4 つのハード制約（違反するとそのままエラーになる）

`html2pptx.js` は DOM を 1 回走査し、タグと computed style で各要素を「テキストボックス / 図形 / 画像 / 無視」に分類する。分類規則の背後には PowerPoint のファイル形式そのものの制限があり、それを HTML に投影したのが以下の 4 つ——書くときに頭の中で一度確認すれば、変換してからページごとに手戻りする時間を省ける。

### 規則 1：DIV に直接テキストを置かない — `<p>` か `<h1>`-`<h6>` で包む

```html
<!-- ❌ 誤り：テキストが div の直接の子テキストノード -->
<div class="metric">DAU 12.4 万、前週比 +8%</div>

<!-- ✅ 正しい：テキストを <p>/<h1>-<h6> に包み、div は配置と背景だけを担う -->
<div class="metric"><p>DAU 12.4 万、前週比 +8%</p></div>
```

**判定方法**：スクリプトは div の**直接の子ノード**に空白以外のテキストノードがあるかを調べる——`<p>`/`<h1>`-`<h6>` の中に入れ子になったテキストは数えず、「文字が div に直接貼り付いている」場合だけが違反になる。エラーには違反したテキストの先頭 50 文字（超えた分は `...` で終わる）が含まれるので、どの段落か特定しやすい。

**span も単独では使えない**：span はインライン要素で、スクリプトは `<p>`/`<h1>`-`<h6>` の内部の部分的なスタイルの上書き（太字、色替え、下線）としてしか扱わず、単独のテキストボックスにはしない。独立して編集できる文を置きたいなら、外側に `<p>`/`<h1>`-`<h6>` が必要。

### 規則 2：CSS グラデーションは使えない（本質は「background-image が使えない」の一種）

```css
/* ❌ 誤り：linear-gradient/radial-gradient はどちらも background-image 扱い */
.banner { background: linear-gradient(135deg, #FF6B6B, #4ECDC4); }

/* ✅ 正しい：単色 */
.banner { background: #FF6B6B; }

/* ✅ 複数色の移り変わりの見た目が欲しいなら、単色の flex の子ブロックをずらして並べ、透明度や色の段階でグラデーション感を出す */
.banner { display: flex; }
.banner div { flex: 1; }
.banner .c1 { background: #FF6B6B; }
.banner .c2 { background: #FF9B6B; }
.banner .c3 { background: #4ECDC4; }
```

**なぜか**：スクリプトの div の検査は computed の `background-image` が `none` かどうかしか見ない——`none` でない限り、中身が画像でも CSS のグラデーション関数でも止められる（グラデーションは本質的に特殊な background-image）。PowerPoint のネイティブの shape fill で pptxgenjs が安定して扱えるのは単色だけで、グラデーションには別の OOXML 構造が要り、ツールチェーンはまだ対応していない。

### 規則 3：背景 / 枠線 / 影は DIV にしか付けられず、テキストのタグ（`<ul>`/`<ol>` を含む）には一切付けられない

```html
<!-- ❌ 誤り：<h2> 自体に背景と角丸がある -->
<h2 style="background: #FFD700; border-radius: 6pt; padding: 6pt 10pt;">核心の結論</h2>

<!-- ✅ 正しい：外側の div が背景/枠線を担い、<h2> は文字だけ -->
<div style="background: #FFD700; border-radius: 6pt; padding: 6pt 10pt;">
  <h2>核心の結論</h2>
</div>
```

**なぜか**：スクリプトはすべての `<p>`/`<h1>`-`<h6>`/`<ul>`/`<ol>`（とその内部に取り込まれる `<li>`）について、まず自身の background/border/box-shadow を個別に検査する——3 つのどれか 1 つでも空でなければそのままエラーになり、「プレースホルダー」（`class` に `placeholder` を含む）のような他の規則に同時に当たっているかどうかに関係なく違反と判定する。この検査は他のどの分類よりも先に行われる。PowerPoint では「背景 / 枠線 / 影を描ける shape」と「文字を入れられる text frame」は別のオブジェクトで、`<p>`/`<h*>` は後者にしか翻訳されず、前者の属性を置く場所がないからだ。

### 規則 4：DIV に `background-image` は使えない — 画像は必ず `<img>` タグで

```html
<!-- ❌ 誤り -->
<div style="background-image: url('trend.png'); width: 300pt; height: 200pt;"></div>

<!-- ✅ 正しい -->
<img src="trend.png" style="position: absolute; left: 60pt; top: 80pt; width: 300pt; height: 200pt;" />
```

**なぜか**：スクリプトは `<img>` 要素から（ブラウザが解決した）絶対の `src` を読んで画像オブジェクトを作るだけで、div の `background-image` の `url(...)` はまったく解析しない。この規則に当たっても、その div の子孫は巻き添えにならない——`div` 自体は何も出力しないが、内部に `<p>`/`<img>` などがあれば、それぞれ個別に処理され続ける。この背景画像の層が消えるだけ。画像と文字を重ねたいなら、`<img>` と文字の層を 2 つの独立した要素として置き、配置で揃える。

---

## テキストボックスの結合（`data-pptx-merge`）

**既定の動作**：HTML の `<p>`/`<h1>`-`<h6>` はそれぞれ PPTX で**独立したテキストボックス**になる。カードに `<p>` を 3 つ書く → PPT ではテキストボックスが 3 つ積み重なり、編集時に Enter で段落を足せず、文字サイズや揃えを 1 つずつ直す必要がある。

**解決法**：外側の div に `data-pptx-merge="true"` を付けると、コンテナ内のすべての `<p>/<h*>` が**1 つの編集できるテキストボックス**に結合され、段落の間は段落区切りで分けられる。PPT では段落が続けて編集できる。

```html
<!-- ✅ 結合の書き方：4 段落すべてが 1 つのテキストボックスに入る -->
<div class="card" data-pptx-merge="true"
     style="position: absolute; top: 60pt; left: 60pt; width: 420pt;
            background: #1A4A8A; border-radius: 8pt; padding: 20pt 24pt;">
  <h2 style="font-size: 24pt; color: #FFFFFF;">見出し</h2>
  <p  style="font-size: 14pt; color: #DDEEFF;">1 段落目の本文。</p>
  <p  style="font-size: 14pt; color: #FFD166;">2 段落目：色を変えて強調。</p>
  <p  style="font-size: 14pt; color: #DDEEFF;">3 段落目：同じテキストボックスの中で続けて書く。</p>
</div>
```

**保たれるスタイル**（per-paragraph に run options として書き込まれる）：`font-size`、`color`、`font-family`、`font-weight`（bold）、`font-style`（italic）、`text-decoration: underline`、`<b>/<i>/<u>/<strong>/<em>/<span>` のインラインのスタイル。

**1 段落目から取り、ボックス全体で統一されるもの**：`text-align`、`line-height`。PowerPoint の揃えと行間は paragraph/textbox の単位なので——1 つのボックスには揃えが 1 種類しか持てない。段落ごとに揃えが違うなら merge を使わず、それぞれ独立させること。

**コンテナ自身の `background`/`border`/`box-shadow`/`border-radius`** は通常どおり shape としてレンダリングされ、普通の div とまったく同じに振る舞う——つまり青いカードの地 + 文字は依然として「shape + text frame」の 2 層で、文字の層が 3〜4 個のテキストボックスから 1 個にまとまるだけ。

**制限**：
- `data-pptx-merge` は入れ子にできない（エラーになる）。
- コンテナには `background-image` を使えない（4 つのハード制約の規則 4 と同じ）。
- コンテナ内に `background`/`border` を持つ子 div を置かない——それらは独立した shape としてレンダリングされるが、中の文字は結合で持っていかれているので、見た目がずれることがある。

**いつ使うか**：内容を何度も直し、PPT で編集を続ける場面。一度書き出してアーカイブするだけなら付けなくてよく、振る舞いは同じ。

---

## Path A の HTML テンプレートの骨組み

スライド 1 枚につき独立した HTML ファイルを 1 つ作り、互いのスコープを分ける（1 ファイルの deck の CSS 汚染を避ける）。

```html
<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body {
    width: 960pt; height: 540pt;           /* ⚠️ LAYOUT_WIDE に一致させる */
    font-family: system-ui, -apple-system, "Hiragino Sans", sans-serif;
    background: #FEFEF9;                    /* 単色、グラデーション不可 */
    overflow: hidden;
  }
  /* DIV がレイアウト/背景/枠線を担う */
  .card {
    position: absolute;
    background: #1A4A8A;                    /* 背景は DIV に */
    border-radius: 4pt;
    padding: 12pt 16pt;
  }
  /* テキストのタグは文字のスタイルだけを担い、背景/枠線は付けない */
  .card h2 { font-size: 24pt; color: #FFFFFF; font-weight: 700; }
  .card p  { font-size: 14pt; color: rgba(255,255,255,0.85); }
</style>
</head>
<body>

  <!-- 見出しの領域：外側の div で配置、内側にテキストのタグ -->
  <div style="position: absolute; top: 40pt; left: 60pt; right: 60pt;">
    <h1 style="font-size: 36pt; color: #1A1A1A; font-weight: 700;">見出しは主題の単語ではなく言い切りの文にする</h1>
    <p style="font-size: 16pt; color: #555555; margin-top: 10pt;">サブタイトルで補足する</p>
  </div>

  <!-- 内容のカード：div が背景を、h2/p が文字を担う -->
  <div class="card" style="top: 130pt; left: 60pt; width: 240pt; height: 160pt;">
    <h2>要点その 1</h2>
    <p>短い説明文</p>
  </div>

  <!-- リスト：ul/li を使い、• の記号を手で打たない -->
  <div style="position: absolute; top: 320pt; left: 60pt; width: 540pt;">
    <ul style="font-size: 16pt; color: #1A1A1A; padding-left: 24pt; list-style: disc;">
      <li>1 つ目の要点</li>
      <li>2 つ目の要点</li>
      <li>3 つ目の要点</li>
    </ul>
  </div>

  <!-- 挿絵：<img> タグを使い、background-image は使わない -->
  <img src="illustration.png" style="position: absolute; right: 60pt; top: 110pt; width: 320pt; height: 240pt;" />

</body>
</html>
```

---

## よくある間違いの早見表

| エラーメッセージ | 原因 | 直し方 |
|---------|------|---------|
| `<div> に直接テキスト「XXX」が書かれていて…` | div に裸のテキストがある | テキストを `<p>`、`<h1>`-`<h6>` か `<ul>`/`<ol>` に包む |
| `<div> の背景に CSS グラデーションは使えない…` | linear/radial-gradient を使った | 単色の background-color に替えるか、グラデーションを PNG に書き出してから `<img>` / `slide.addImage()` で置く |
| `テキストタグ <p> に background… が設定されている` | `<p>` タグに背景/枠線/影を付けた | 外側の `<div>` に背景を持たせ、`<p>` には文字だけを書く |
| `<div> に background-image は使えない…` | div に background-image を使った | `<img>` タグに替える |
| `内容がページの縦を Xpt はみ出している` | 内容が 540pt を超えている | 内容を減らすか文字を小さくするか、`overflow: hidden` で切る |
| `ページサイズが一致しない…` | body のサイズと pres layout が合わない | body は `960pt × 540pt` に `LAYOUT_WIDE` を組み合わせる。または defineLayout でカスタムサイズ |
| `テキストボックス「XXX」がページ下端から…しか離れていない` | 大きい文字の `<p>` と body の下端の距離が 0.5 inch 未満 | 上へ動かして下の余白を十分に取る。PPT の下部はそもそも一部隠れる |

---

## 基本のワークフロー（3 ステップで PPTX を出す）

### Step 1：制約どおりにページごとの独立した HTML を書く

```
MyDeck/
├── slides/
│   ├── 01-cover.html    # どのファイルも完全な 960×540pt の HTML
│   ├── 02-agenda.html
│   └── ...
└── illustration/        # <img> が参照するすべての画像
    ├── chart1.png
    └── ...
```

### Step 2：build.js を書いて `html2pptx.js` を呼ぶ

```js
const pptxgen = require('pptxgenjs');
const html2pptx = require('../scripts/html2pptx.js');  // このスキルのスクリプト

(async () => {
  const pres = new pptxgen();
  pres.layout = 'LAYOUT_WIDE';  // 13.333 × 7.5 inch、HTML の 960×540pt に一致

  const slides = ['01-cover.html', '02-agenda.html', '03-content.html'];
  for (const file of slides) {
    await html2pptx(`./slides/${file}`, pres);
  }

  await pres.writeFile({ fileName: 'deck.pptx' });
})();
```

### Step 3：開いて確認する

- 書き出した PPTX を PowerPoint/Keynote で開く
- どの文字もダブルクリックでそのまま編集できるはず（画像になっていたら規則 1 に違反している）
- overflow を確認する：各ページは body の範囲内に収まり、切れていないはず

---

## このルート vs 他の選択肢（いつ何を選ぶか）

| 要件 | 何を選ぶか |
|------|------|
| 同僚が PPTX の文字を直す / 技術者でない人に渡して編集を続けてもらう | **この文書のルート**（editable。最初から 4 つの制約どおりに HTML を書く必要がある） |
| 発表用 / アーカイブ用で、もう直さない | `export_deck_pdf.mjs`（複数ファイル）か `export_deck_stage_pdf.mjs`（1 ファイルの deck-stage）でベクターの PDF を出す |
| 視覚の自由度を優先（アニメーション、web component、CSS グラデーション、複雑な SVG）、編集できなくてよい | **PDF**（同上）——PDF は忠実でクロスプラットフォームでもあり、「画像の PPTX」より適している |

**視覚を自由に書いた HTML に html2pptx を無理に走らせない**——実測では視覚主導の HTML の pass 率は 30% 未満で、残りをページごとに改修するのは書き直すより遅い。この場面では PDF を出すべきで、無理に PPTX に押し込むべきではない。

---

## Fallback：視覚重視のデザインが既にあるが、ユーザーが editable PPTX を譲らない

ときどきこういう場面がある：あなた/ユーザーが視覚主導の HTML（グラデーション、web component、複雑な SVG を全部使った）を既に書いていて、本来は PDF を出すのが最適だが、ユーザーがはっきり「だめ、編集できる PPTX でないと」と言う。

**`html2pptx` を無理に走らせて pass を期待しない**——実測では視覚主導の HTML の html2pptx での pass 率は 30% 未満で、残りの 70% はエラーになるか崩れる。

> 🔴 **2026-09 以降は、下の A/B を考える前に 3 つ目のルートを試す**：`scripts/pptx_from_rendered.py` はブラウザの
> **レンダリング後の**座標を読み、ソースは読まないので、視覚主導の HTML も改修ゼロでそのまま変換できる（実測で 20 ページすべて通過）。
> ユーザーに「視覚を捨てる」か「編集性を捨てる」かの二択を迫る必要もない。`references/pptx-from-rendered-html.md` を参照。
> 下の A/B は、そのルートも使えないときだけ持ち出す。

正しい fallback は：

### Step 1 · まず限界を伝える（透明なコミュニケーション）

ひと言でユーザーに 3 つのことをはっきり伝える：

> 「今の HTML は [具体的に列挙：グラデーション / web component / 複雑な SVG / ...] を使っているので、そのまま editable PPTX に変換すると fail します。案は 2 つあります：
> - A. **PDF を出す**（推奨）——視覚は 100% 保たれ、受け取った人は見て印刷できるが文字は直せない
> - B. **視覚重視のデザインを下敷きに、editable な HTML を書き直す**（色・レイアウト・文言のデザイン上の決定は保ち、4 つのハード制約どおりに HTML の構造を組み直す。グラデーション、web component、複雑な SVG などの視覚表現は**犠牲になる**）→ そのうえで editable PPTX を書き出す
>
> どちらにしますか？」

B 案を軽く言わないこと——**何を失うか**をはっきり伝え、ユーザーに取捨選択させる。

### Step 2 · ユーザーが B を選んだら：AI が自分から書き直し、ユーザーに書かせない

ここでの doctrine は：**ユーザーが渡すのはデザインの意図で、あなたがそれを適合した実装に翻訳する**。ユーザーに 4 つのハード制約を学ばせて自分で書き直させるのではない。

書き直すときに従う原則：
- **保つ**：色の体系（主色/補助色/中間色）、情報の階層（見出し/サブタイトル/本文/注記）、核となる文言、layout の骨組み（上中下 / 左右の分割 / グリッド）、ページのリズム
- **格下げする**：CSS グラデーション → 単色か flex の分割、web component → 段落単位の HTML、複雑な SVG → 簡略化した `<img>` か単色の幾何形、影 → 削除するかごく弱く、カスタムフォント → システムフォントに寄せる
- **書き直す**：裸のテキスト → `<p>` / `<h*>` に包む、`background-image` → `<img>` タグ、`<p>` の背景や枠線 → 外側の div に持たせる

### Step 3 · 対照リストを出す（透明な納品）

書き直したら、どの視覚の細部が簡略化されたかがわかるよう、before/after の対照をユーザーに渡す：

```
元のデザイン → editable 版での調整
- 見出し領域の紫のグラデーション → 主色 #5B3DE8 の単色の背景
- データカードの影 → 削除（2pt の枠線で区別）
- 複雑な SVG の折れ線グラフ → <img> の PNG に簡略化（HTML のスクリーンショットから生成）
- Hero 領域の web component のアニメーション → 静止した最初のフレーム（web component は翻訳できない）
```

### Step 4 · 書き出し & 2 形式での納品

- `editable` 版の HTML → `scripts/export_deck_pptx.mjs` を走らせて編集できる PPTX を出す
- **元の視覚重視のデザインも残すことを勧める** → `scripts/export_deck_pdf.mjs` を走らせて忠実度の高い PDF を出す
- 2 形式でユーザーに納品する：視覚重視のデザインの PDF + 編集できる PPTX、それぞれ役割が違う

### B 案をそのまま断るべき場合

書き直しのコストが高すぎる場面では、editable PPTX を諦めるようユーザーに勧めるべき：
- HTML の核となる価値がアニメーションやインタラクション（書き直すと静止した最初のフレームだけになり、情報量が 50% 以上失われる）
- ページ数が 30 を超え、書き直しのコストが 2 時間を超える
- 視覚デザインが精密な SVG / カスタム filter に深く依存している（書き直すと元の絵とほとんど無関係になる）

このときはユーザーにこう伝える：「この deck は書き直しのコストが高すぎるので、PPTX ではなく PDF を出すことを勧めます。受け取る人がどうしても pptx 形式を必要とするなら、見た目が大幅に素朴になることを受け入れることになります——PDF にしますか？」

---

## なぜ 4 つの制約はバグではなく物理的な制約なのか

この 4 つは `html2pptx.js` の作者の手抜きではない——**PowerPoint のファイル形式（OOXML）そのものの制約**を HTML に投影した結果だ：

- PPTX の文字は text frame（`<a:txBody>`）の中になければならず、段落単位の HTML 要素に対応する
- PPTX の shape と text frame は 2 つのオブジェクトで、同じ element で背景を描きつつ文字を書くことはできない
- PPTX の shape fill のグラデーション対応は限られている（一部の preset gradients だけで、CSS の任意の角度のグラデーションには対応しない）
- PPTX の picture オブジェクトは実際の画像ファイルを参照しなければならず、CSS の属性ではない

これを理解したら、**ツールが賢くなるのを期待しない** —— HTML の書き方を PPTX の形式に合わせるのであって、その逆ではない。
