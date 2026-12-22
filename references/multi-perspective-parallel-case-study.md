# 複数視点の並行実験 · Case Study

> md-html v2.0 launch film プロジェクト · 2026-05-11
> 6 人のアーティストの視点による並行の director's notes + HTML + キーフレームの実験

---

## 背景

ユーザーが「md-html v2.0 の 30 秒のアップデート紹介映像を作って」と頼んだとき、メインスレッドはまず v5 のベースライン（Anthropic / Penguin Classics の出版社的な品のよさ）を作った。しかしユーザーはもっと良くできると考え、critical instruction を出した：

> 「別々の subagent を呼んで、表現も視覚デザインもまったく違う 6 つの版を作ってみて。違う監督やアーティストを起用してみていい。全部できたら、評価してレビューして。」

これは初めての体系的な「複数視点の並行 director's notes」実験で、再利用できるワークフローを検証した。

---

## 6 つの視点の選び方

デザイナーを適当に 6 人選んではいけない——彼らは**視覚的な差がきわめて大きく**なければならず、似通うのを避ける。

最終的に選んだ v5 のベースライン + 6 つの新しい視点（選んだ理由つき）：

| 視点 | 流派 | 美学の拠り所 | 他の視点との違い |
|------|------|---------|----------------|
| **v5 ベースライン** | 現代の出版社 | Anthropic のテラコッタオレンジ + Penguin Classics のセリフ + Vignelli grid | 安全な「品のよさ」の選択 |
| **v5a Wes Anderson** | 映画の章立ての美学 | The French Dispatch の雑誌感 + 1960 Olivetti の工業カタログ | 対称の構図 + 章のカード + 装飾の枠 |
| **v5b Saul Bass** | 60 年代の映画タイトルの芸術 | cut-paper + Trajan caps + 流れる幾何 | 切り紙の silhouette + 大きな文字 + 強い対角線 |
| **v5c ウォン・カーウァイ** | 香港ニューウェーブ | 『花様年華』『2046』の letterboxing + 漢字のセリフ体 | スローモーション + 霞んだ光のにじみ + 漢字の文字組みが主役 |
| **v5d Massimo Vignelli** | 1970 年代のモダニズム | Knoll identity manual + NYC Subway map | 厳格な grid + 3 色の鉄則 + 装飾の拒否 |
| **v5e 原研哉** | ミニマルな日本のデザイン | MUJI のポスター + 『白』 | 余白の哲学 + chrome なし + 間 |
| **v5f 草間彌生** | インスタレーション・アート | Infinity Mirror Rooms + Polka Dot Obsession | obsessive な反復 + 単一の強い色 + 水玉 |

**選ぶ原則**：
1. **3 つの異なる地域文化**（西洋の映画 / 日本のデザイン / 香港の映画）
2. **3 つの異なる年代**（1960s / 1970s / 2010s+）
3. **3 つの異なる媒体**（映画 / グラフィックデザイン / インスタレーション）
4. **どれも「学習データにありがちな汎用 SaaS の美学とは正反対」の視覚的な署名を持つ**

---

## 実施の流れ

### Step 1 · 視点ごとに独立した brief を書く（約 15 分）

各 brief には 8 つの固定の項目を入れる：

```
1. プロジェクトの背景（共通）
2. 必読の参考資料（共通の v5-director-notes.md を方法論のテンプレートとして）
3. やること（4 項目の成果物リスト）
4. そのアーティストの DNA（核となる 6 項目）：
   - カラーパレット（具体的な HEX）
   - 書体（具体的な名前 + 代替案）
   - 視覚言語（核となる数か条）
   - 看板となる要素（identifiable signatures）
   - リズム（他の視点との違い）
   - 反 AI slop の強化版（そのスタイルの文脈での禁止事項）
5. 30 秒の構成の参考（4〜6 の shot の草案）
6. destination cards のデザイン要件（本物らしく読めるままに）
7. 鍵となる制約（30s / 1920×1080 / file:// / Google Fonts CDN）
8. 出力の検証リスト + 完了報告の形式
```

**鍵**：どの brief でも「**v5 の美学を繰り返さない**」を強調する——さもないと subagent は v5 の director-notes に引っ張られて似通ってしまう。

### Step 2 · 6 つの subagent を並行で起動する（同じ message で 6 回の Agent tool call）

```js
Agent({ subagent_type: "general-purpose", run_in_background: true, name: "v5a-anderson", ... })
Agent({ subagent_type: "general-purpose", run_in_background: true, name: "v5b-bass", ... })
// ... 6 つ
```

バックグラウンドで動かし、30〜60 分を見込む。

### Step 3 · 待っている間の idle work

agent の状態を polling しない。subagent が終わると自動で task-notification が来る。待っている間にやること：

- メインスレッドの v5 ベースラインのバグを直す
- review framework を書く（各版を採点する観点 / Q&A）
- 方法論をスキルに蓄積する（まさにこの case study の出どころ）
- final summary の文書の骨組みを用意する

### Step 4 · 失敗の扱い（失敗率は約 16%、許容範囲）

実際の観測：6 つの subagent のうち約 1 つがネットワークや token 超過で失敗する（Bass は初回で socket error）。対処：

1. completion notification を受け取ったら**すぐに**その agent の出力フォルダを確認する
2. 鍵となる成果物が欠けている → その agent を再起動する（同じ brief に「前回は失敗したので、もう一度実行してください」と添えてよい）
3. 一部だけ完了（html はあるがスクリーンショットがない等）→ メインスレッドが Playwright でスクリーンショットを補い、agent は再起動しない

### Step 5 · 6 版が揃ったら体系的にレビューする

レビューの framework（5 つの観点 + 3 つの最上位の問い + use case の割り当て）：

```
5 つの観点の採点（各 1〜10）：
- Distinctiveness 視覚的な差別化
- Coherence 美学の一貫性
- Anti-slop 反 AI slop の徹底
- Story arc リズムと物語の弧
- Pause-and-look 細部の密度

3 つの最上位の問い：
- Q1 スクリーンショットで共有されるか？（SNS で手を止めさせられるか）
- Q2 一言で記憶に残るか？（命題級の記憶を残せるか）
- Q3 時代を越えるか？（5 年後に見返しても安っぽくないか）

use case の割り当て（プラットフォームと受け手ごと）：
- ブログ / X / YouTube / LINE / Dribbble / クライアントへのデモ / 社内共有 / ...
```

詳しくは `assets/director-notes-samples/launch-film-30s-sample.md` と同じフォルダの REVIEW.md を参照（作者のローカルのファイル。リポジトリには同梱していない）。

---

## 実験の成果（事実）

### 文書の量

- v5 ベースラインの director-notes：11500 字
- 6 視点の director-notes はそれぞれ 4000〜12000 字
- 文書の総量：約 55000〜70000 字
- 5 大パートの構成が揃っている：6/6 版

### HTML の実装

- 各版に独立した animation.html、30 秒、1920×1080
- ファイルサイズは 28〜74KB
- すべて file:// で開ける（server に依存しない）

### キーフレーム

- 各版 10〜18 枚の PNG で、30 秒の物語の弧全体をカバー
- スクリーンショットの総数：80 枚以上
- PNG 1 枚の平均サイズ：100〜200KB

### 所要時間

- 6 つの subagent の並行実行：約 12〜15 分（duration_ms の表示）
- メインスレッドの並行の idle work（v5 の修正 + 方法論の執筆）：同じ期間に完了
- 全体の「6 視点を起動してからすべての成果物が揃うまで」：約 60 分

---

## 鍵となる洞察（nop-design の今後のユーザーへ）

### 洞察 1 · 「まず 1 万字の director's notes を書く」方法論は**完全に reproducible**

6 つの subagent はどれも 5 大パートの構成で 4000〜12000 字の完全な spec を書き、HTML の実装でもすべて marketing-ready の品質に達した。これは、方法論そのものが一人の実行者の才能に依存しないことを示している——**brief が明確でありさえすれば、複数の独立した実行者が一貫した高品質の結果を出せる**。

### 洞察 2 · 「視点」は「作品 + 年」まで具体的でなければならない

どの brief にも、対話する具体的な作品を挙げた：
- Anderson → *The French Dispatch* (2021) + *Moonrise Kingdom* (2012) + Penguin Classics dust jackets + 1960s Olivetti catalogues
- WKW → *In the Mood for Love* (2000) + *2046* (2004)
- Vignelli → 1972 NYC Subway map + Knoll identity manual + *The Vignelli Canon*
- 原研哉 → MUJI brand 1995-2023 + 『白』 + 石上純也の transparency
- 草間 → Infinity Mirrored Rooms (2013-2023) + Polka Dot Obsession のインスタレーション

**実際の結果**：どの subagent もその作品の核となる visual DNA を正確に捉え、流派の「平均値」にはならなかった。

### 洞察 3 · 反 AI slop の「スタイル強化版」が鍵

汎用の anti-slop（紫のグラデーション / 絵文字 / SVG の人物）はすべての版に当てはまる。しかし**スタイルごとに「専用の anti-slop」も書く**必要がある：

- Bass: Helvetica を使わない（きれいすぎる。Bass は荒々しい）
- Vignelli: 角丸を使わない（corner はすべて 90°）
- 原研哉: グラデーションを一切使わない + sans の display 書体を使わない
- 草間: 現代の SaaS の look を使わない
- Anderson: cyber な配色を使わない
- WKW: Inter を使わない（WKW はセリフ体）

これを加えた後、6 版はどれもスタイルの純度がきわめて高く、互いに似通うものは 1 つもなかった。

### 洞察 4 · 複数視点の本当の価値は「winner を選ぶ」ことではない

最初は A/B テストで最良の版を選ぶつもりだった。実際にレビューすると、**6 版それぞれに明確な use case があった**：
- v5 ベースライン → 製品ページ / 電子書籍リーダー（情報密度が高い）
- Anderson → ブログの長文記事のヘッダー画像（雑誌をめくる感覚が強い）
- WKW → YouTube / 文化寄りの受け手（ノスタルジーの温度）
- Vignelli → デザイン界隈 / Dribbble（どのフレームも印刷ポスター）
- 原研哉 → クライアントへのデモ / 静止画のスクリーンショット（ミニマルの哲学）
- 草間 → X のショート動画 / バイラル拡散（視覚的なインパクト）

**結論**：marketing は single-shot ではなく、platform-specific multiplex。6 視点の並行の本当の価値は**1 つのプロジェクトに 6 つの差別化された武器を持たせる**ことで、5 版をお蔵入りにすることではない。

### 洞察 5 · subagent の失敗率 ~16% は許容範囲

6 つのうち 1 つが失敗した（Bass は初回で socket error）。対処のコスト：再起動 + 5 分で簡略版の brief、さらに 12〜15 分待つ。**1 つの agent に 6 版を順番に作らせる場合（90 分以上）と比べると**——並行 + 再試行のほうが明らかに経済的。

### 洞察 6 · 待っている間、メインスレッドは substantive な idle work をしなければならない

subagent が終わるまで 12〜15 分かかる。この間、メインスレッドが遊んでいてはいけない：

- **メイン版のバグを直す**（ユーザーから既に指摘があったもの）
- **review framework を書く**（レビュー時に埋める）
- **方法論をスキルに蓄積する**（この case study のように）
- **final summary を用意する**（ユーザーが戻ってきたときにひと目でわかるように）

これは parallel multi-agent workflow の「メインスレッドの職責」——PM が結果を待つのではなく、orchestrator として同時に前へ進める。

---

## 「複数視点の並行」を使うべきとき

| 場面 | 使うか | 理由 |
|------|---------|------|
| ユーザーが明確に「違う方向を見たい」「もっと版を作って」と言う | ✅ すぐに使う | 直接の要望 |
| 最初の版にユーザーが不満だが、何が欲しいかはっきり言えない | ✅ 使う | A/B で選ぶほうが「たぶんこれが欲しいはず」と推測するより良い |
| プロジェクトを複数のプラットフォームで配信する予定（X / ブログ / YouTube / LINE） | ✅ 使う | プラットフォームごとに 1 版 |
| クライアントがスタイルを決めていないが予算（time + token）はある | ✅ 使う | 何度も直す = 5 倍のコスト |
| ユーザーが明確なスタイルの参考を示し、1 版だけ欲しい | ❌ 使わない | 無駄 |
| タスクが簡単な motion graphic / アイコンのアニメーション | ❌ 使わない | 過剰な工学 |
| 時間が 30 分未満と切迫している | ❌ 使わない | subagent が終わらない |

---

## 方法論の全体の流れ図

```
ユーザーの brief（品質の期待を含む）
       ↓
[メインスレッド] v5 ベースラインの director's notes を書く（1 万字級の 5 大パート）
       ↓
[メインスレッド] v5 の HTML を実装 + キーフレームを撮る（marketing baseline）
       ↓
[判断点] 複数視点を使うか？
       ↓ YES
[メインスレッド] 差別化された 6 視点を選ぶ + 独立した brief を 6 本書く（各 8 項目）
       ↓
[6 subagents を並行]
   ├── v5a brief → director-notes + html + keyframes + README
   ├── v5b brief → ...
   ├── v5c brief → ...
   ├── v5d brief → ...
   ├── v5e brief → ...
   └── v5f brief → ...
       ↓
[メインスレッドが同時にやる] v5 のバグ修正 · review framework の執筆 · 方法論の蓄積
       ↓
[6 つすべての通知が届く]
       ↓
[メインスレッド] 失敗の検出 + 再試行 / スクリーンショットの補完
       ↓
[メインスレッド] 5 観点の採点 + 3 つの最上位の問い + use case の割り当て
       ↓
[メインスレッド] final の REVIEW.md を書く
       ↓
[納品] 完全な 6 版 + review + プラットフォーム配信の推奨
```

---

## 関連文書

- 方法論の全体：`references/launch-film-director-notes.md`
- 単一視点のサンプル：`assets/director-notes-samples/launch-film-30s-sample.md`（v5 ベースライン）
- 実プロジェクトの場所：作者のローカルの demos フォルダ（6 + 1 視点の全ファイルを含む。リポジトリには同梱していない）
- レビュー：作者のローカルの REVIEW.md（リポジトリには同梱していない）

---

*Last updated: 2026-05-11*
*Real case study: md-html v2.0 launch film 6-perspective parallel experiment*
