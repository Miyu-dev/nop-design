# Design Showcases — 作例の素材インデックス

> 8 つの場面 × 3 つのスタイル = 24 の作り置きのデザインの作例
> 方向性を提案するときに、「このスタイルで作るとどんな姿になるか」をそのまま見せるために使う

## スタイルの説明

| コード名 | 流派 | スタイル名 | 視覚の気質 |
|------|------|---------|---------|
| **Pentagram** | 情報アーキテクチャ派 | Pentagram / Michael Bierut | 白黒で控えめ、スイスのグリッド、強い書体の階層、#E63946 の赤の強調 |
| **Build** | ミニマリズム派 | Build Studio | ラグジュアリー級の余白(70%+)、繊細なウェイト(200-600)、#D4A574 の暖かい金、精緻 |
| **Takram** | 東洋の哲学派 | Takram | 柔らかなテック感、自然の色(ベージュ/灰/緑)、角丸、美術品のような図表 |

## 場面の早見表

### コンテンツのデザインの場面

| # | 場面 | 規格 | Pentagram | Build | Takram |
|---|------|------|-----------|-------|--------|
| 1 | ブログのアイキャッチ | 1200×510 | `cover/cover-pentagram` | `cover/cover-build` | `cover/cover-takram` |
| 2 | PPT のデータのページ | 1920×1080 | `ppt/ppt-pentagram` | `ppt/ppt-build` | `ppt/ppt-takram` |
| 3 | 縦長のインフォグラフィック | 1080×1920 | `infographic/infographic-pentagram` | `infographic/infographic-build` | `infographic/infographic-takram` |

### Web サイトのデザインの場面

| # | 場面 | 規格 | Pentagram | Build | Takram |
|---|------|------|-----------|-------|--------|
| 4 | 個人のホームページ | 1440×900 | `website-homepage/homepage-pentagram` | `website-homepage/homepage-build` | `website-homepage/homepage-takram` |
| 5 | AI ツールのナビサイト | 1440×900 | `website-ai-nav/ainav-pentagram` | `website-ai-nav/ainav-build` | `website-ai-nav/ainav-takram` |
| 6 | AI 執筆ツール | 1440×900 | `website-ai-writing/aiwriting-pentagram` | `website-ai-writing/aiwriting-build` | `website-ai-writing/aiwriting-takram` |
| 7 | SaaS のランディングページ | 1440×900 | `website-saas/saas-pentagram` | `website-saas/saas-build` | `website-saas/saas-takram` |
| 8 | 開発者向けドキュメント | 1440×900 | `website-devdocs/devdocs-pentagram` | `website-devdocs/devdocs-build` | `website-devdocs/devdocs-takram` |

> どの項目にも `.html`（ソース）と `.png`（スクリーンショット）の 2 ファイルがある

## 使い方

### 方向性の提案で引用する
方向性を提案したあと、対応する場面の作り置きのスクリーンショットを見せられる：
```
「Pentagram のスタイルでブログのアイキャッチを作るとこうなる → [cover/cover-pentagram.png を見せる]」
「Takram のスタイルで PPT のデータのページを作るとこんな感じ → [ppt/ppt-takram.png を見せる]」
```

### 場面の一致の優先順位
1. ユーザーの求める場面にぴったり一致するものがある → 対応する場面をそのまま見せる
2. ぴったりではないが種類が近い → 最も近い場面を見せる（例：「製品の公式サイト」→ SaaS のランディングページを見せる）
3. まったく一致しない → 作り置きの作例は飛ばし、その場で生成する

### 横並びの比較
同じ場面の 3 つのスタイルは並べて見せるのに向き、ユーザーが直感的に比べられる：
- 「同じブログのアイキャッチを 3 つのスタイルで作った結果です」
- 見せる順：Pentagram（理性的で控えめ）→ Build（豪華でミニマル）→ Takram（柔らかく暖かい）

## 内容の詳細

### ブログのアイキャッチ（cover/）
- 内容：Claude Code の Agent のワークフロー — 8 つの並列 Agent の構成
- Pentagram：巨大な赤い「8」+ スイスのグリッド線 + データの帯
- Build：極細のウェイトの「Agent」が 70% の余白に浮かぶ + 暖かい金の細い線
- Takram：8 ノードの放射状のフロー図を美術品として + ベージュの地

### PPT のデータのページ（ppt/）
- 内容：架空のオープンソースモデル Orion-7 の Coding 能力の突破（AIME 95.7 / SWE-bench 73.8% / τ²-Bench 87.4。比較対象の Atlas-3 / Vega-4 も含め、名前と数字はすべて架空）
- Pentagram：260px の「95.7」のアンカー + 赤/灰/淡い灰の比較の棒グラフ
- Build：120px の極細の数字 3 組が浮かぶ + 暖かい金のグラデーションの比較の帯
- Takram：SVG のレーダーチャート + 3 色の重ね + 角丸のデータのカード

### 縦長のインフォグラフィック（infographic/）
- 内容：AI の記憶システム CLAUDE.md を 93KB から 22KB に最適化
- Pentagram：巨大な「93→22」の数字 + 番号付きのブロック + CSS のデータの帯
- Build：極限の余白 + 柔らかい影のカード + 暖かい金の接続線
- Takram：SVG のドーナツグラフ + 有機的な曲線のフロー図 + すりガラスのカード

### 個人のホームページ（website-homepage/）
- 内容：個人開発者 Alex Chen のポートフォリオのトップページ
- Pentagram：112px の大きな名前 + スイスのグリッドの段組み + 編集的な数字
- Build：ガラス風のナビゲーション + 浮かぶ統計のカード + 極細のウェイト
- Takram：紙のテクスチャ + 小さな丸いアバター + 髪の毛のような区切り線 + 非対称のレイアウト

### AI ツールのナビサイト（website-ai-nav/）
- 内容：AI Compass — 500 以上の AI ツールのディレクトリ
- Pentagram：角ばった検索欄 + 番号付きのツールのリスト + 大文字の分類のラベル
- Build：角丸の検索欄 + 精緻な白いツールのカード + ピル形のラベル
- Takram：有機的にずらしたカードのレイアウト + 柔らかな分類のラベル + 図表のような接続

### AI 執筆ツール（website-ai-writing/）
- 内容：Inkwell — AI 執筆アシスタント
- Pentagram：86px の大見出し + ワイヤーフレームのエディタのモデル + グリッドの特徴の列
- Build：浮かぶエディタのカード + 暖かい金の CTA + 豪華な執筆の体験
- Takram：詩的なセリフの見出し + 有機的なエディタ + フロー図

### SaaS のランディングページ（website-saas/）
- 内容：Meridian — ビジネスインテリジェンスの分析プラットフォーム
- Pentagram：白黒の段組み + 構造化したダッシュボード + 140px の「3x」のアンカー
- Build：浮かぶダッシュボードのカード + SVG の面グラフ + 暖かい金のグラデーション
- Takram：角丸の棒グラフ + フローのノード + 柔らかなアースカラー

### 開発者向けドキュメント（website-devdocs/）
- 内容：Nexus API — AI モデルの統一ゲートウェイ
- Pentagram：左のナビゲーションバー + 角ばったコードブロック + 赤い文字列のハイライト
- Build：中央に浮かぶコードのカード + 柔らかい影 + 暖かい金のアイコン
- Takram：ベージュのコードブロック + フロー図の接続 + 破線の特徴のカード

## ファイルの統計

- HTML のソース：24 個
- PNG のスクリーンショット：24 個
- 素材の合計：48 ファイル

---

**バージョン**：v1.0
**作成日**：2026-02-13
**用途**：nop-design スキルの方向性の提案（`references/directions.md`）
