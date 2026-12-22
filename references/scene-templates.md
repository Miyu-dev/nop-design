# 場面テンプレート集：出力の種類ごとに整理

> design-styles.md の「プロンプト DNA」と組み合わせて使う。
> 公式：`[スタイルのプロンプト DNA] + [場面テンプレート] + [具体的な内容の説明]`

---

## 1. note 見出し画像 / 記事のタイトル画像

**仕様**：
- 見出し画像：1280×670px（約 1.91:1。`references/modules/sns-jp.md`）
- 本文の挿絵：16:9（1200×675px）または 4:3（1200×900px）

**鍵となるデザインの要素**：
- 視覚的なインパクトを優先（ユーザーはフィードを素早く流し見る）
- 文字はごく少ないか、なし（記事タイトルは別に表示される）
- 彩度はほどほどに（note の閲覧画面は白地）
- 細部を描き込みすぎない（サムネイルでも判別できること）

**おすすめのスタイル**：01 Pentagram / 11 Build / 12 Sagmeister / 18 Kenya Hara / 07 Field.io

**場面のプロンプトのテンプレート**：
```
[ここにスタイルの DNA を挿入]
- Article header image for a blog platform (note)
- Landscape format, 1280×670 (about 1.91:1)
- Bold visual impact, minimal or no text
- Moderate color saturation for white reading environment
- Must remain recognizable as thumbnail
- Clean composition with clear focal point
```

---

## 2. 本文の挿絵 / コンセプトのイラスト

**仕様**：
- 16:9（1200×675px）が最も汎用的
- 1:1（800×800px）は強調に向く
- 4:3（1200×900px）は情報が多いときに向く

**鍵となるデザインの要素**：
- 記事の論点に奉仕し、装飾にしない
- 前後の文脈と視覚的なリズムを作る
- 1 つの核となる概念を簡潔に表す
- AI による生成を優先し、HTML のスクリーンショットは正確なデータの表のときだけ使う

**おすすめのスタイル**：記事の調子に応じて選ぶ。よく使うのは 01/04/10/17/18

**場面のプロンプトのテンプレート**：
```
[ここにスタイルの DNA を挿入]
- Article illustration, concept visualization
- [16:9 / 1:1 / 4:3] aspect ratio
- Single clear concept: [核となる概念を説明]
- Serve the argument, not decoration
- [Light/Dark] background to match article tone
```

---

## 3. インフォグラフィック / データの可視化

**仕様**：
- 縦長の画像：1080×1920px（スマートフォンで読む）
- 横長：1920×1080px（記事に埋め込む）
- 正方形：1080×1080px（ソーシャルメディア）

**鍵となるデザインの要素**：
- 情報の階層がはっきりしている（タイトル → 核となるデータ → 細部）
- データは正確で、作らない
- 視線の誘導線（ユーザーが読む経路）
- 理解を助けるアイコン/グラフを適度に使う

**おすすめのスタイル**：04 Fathom / 10 Müller-Brockmann / 02 Stamen / 17 Takram

**場面のプロンプトのテンプレート**：
```
[ここにスタイルの DNA を挿入]
- Infographic / data visualization
- [Vertical 1080x1920 / Horizontal 1920x1080 / Square 1080x1080]
- Clear information hierarchy: title → key data → details
- Visual flow guiding reader's eye path
- Icons and charts for comprehension
- Data-accurate, no decorative distortion
```

---

## 4. PPT / Keynote のプレゼンテーション

**仕様**：
- 標準：16:9（1920×1080px）
- ワイド：16:10（1920×1200px）

**鍵となるデザインの要素**：
- 1 ページに 1 つの核となるメッセージ（詰め込まない）
- 文字サイズの階層がはっきりしている（タイトル 40pt+ / 本文 24pt+ / 注 16pt+）
- 余白を多く取り、投影したときにはっきり見えるように
- 図と文字の比率は少なくとも 60:40
- 一貫したビジュアルの体系（色、書体、間隔）

**おすすめのスタイル**：01 Pentagram / 10 Müller-Brockmann / 11 Build / 18 Kenya Hara / 04 Fathom

**場面のプロンプトのテンプレート**：
```
[ここにスタイルの DNA を挿入]
- Presentation slide design, 16:9
- One core message per slide
- Clear type hierarchy (title 40pt+, body 24pt+)
- Generous whitespace for projection clarity
- Consistent visual system throughout
- [Light/Dark] theme
```

---

## 5. PDF のホワイトペーパー / 技術レポート

**仕様**：
- A4 縦（210×297mm / 595×842pt）
- Letter 縦（216×279mm / 612×792pt）

**鍵となるデザインの要素**：
- 長文の読みやすさを最適化（欧文で行長 66 字、行の高さ 1.5〜1.8）
- はっきりした章のナビゲーションの体系
- ヘッダー/フッター/ページ番号の統一したデザイン
- 図表と本文の美しい共存
- 引用/注の体系
- 表紙のデザインを丁寧に

**おすすめのスタイル**：10 Müller-Brockmann / 04 Fathom / 03 Information Architects / 17 Takram / 19 Irma Boom

**場面のプロンプトのテンプレート**：
```
[ここにスタイルの DNA を挿入]
- PDF document / white paper design
- A4 portrait format (210×297mm)
- Long-form reading optimized (66 char line width, 1.5 line height)
- Clear chapter navigation system
- Elegant header/footer/page number design
- Charts integrated with body text
- Professional cover page
```

---

## 6. ランディングページ / 製品の公式サイト

**仕様**：
- Desktop: 幅 1440px でデザイン（320px までレスポンシブ）
- 最初の画面の高さ：100vh

**鍵となるデザインの要素**：
- 最初の画面で 5 秒以内に核となる価値を伝える
- はっきりした CTA（行動ボタン）
- スクロールで語る構造（問題→解決策→証拠→行動）
- モバイル対応
- 読み込みの速さ

**おすすめのスタイル**：05 Locomotive / 01 Pentagram / 11 Build / 08 Resn / 06 Active Theory

**場面のプロンプトのテンプレート**：
```
[ここにスタイルの DNA を挿入]
- Landing page / product website
- Desktop 1440px width, responsive
- Hero section 100vh, core value in 5 seconds
- Clear CTA button design
- Scroll narrative: problem → solution → proof → action
- Modern web aesthetic
```

---

## 7. App UI / プロトタイプの画面

**仕様**：
- iOS: 390×844pt（iPhone 15）
- Android: 360×800dp
- タブレット: 1024×1366pt（iPad Pro）

**鍵となるデザインの要素**：
- タッチしやすい（最小のタップ領域 44×44pt）
- システムのデザイン言語との一貫性
- ステータスバー/ナビゲーションバー/タブバーの標準的な扱い
- 情報の密度はほどほど（モバイルでは詰めすぎない）

**おすすめのスタイル**：17 Takram / 11 Build / 03 Information Architects / 01 Pentagram

**場面のプロンプトのテンプレート**：
```
[ここにスタイルの DNA を挿入]
- Mobile app UI design
- iOS [390×844pt] / Android [360×800dp]
- Touch-friendly (44pt minimum tap targets)
- Consistent design system
- Standard status bar / navigation / tab bar
- Moderate information density
```

---

## 8. SNS の画像（Instagram / X / note）

> この節は画像生成のプロンプト。HTML で組んで画像と文字、表紙、複数枚のカルーセルを作るなら、`references/modules/sns-jp.md`（仕様と出力スクリプト `scripts/sns_render.py`）を使う。

**仕様**：
- Instagram 縦長：4:5（1080×1350px）が最適
- 正方形：1:1（1080×1080px）
- X 横長：16:9（1600×900px）。note の見出し画像：1280×670px
- 1 枚目がクリック率を決める

**鍵となるデザインの要素**：
- 視覚的な魅力が第一（フィードの中で競う）
- 少量の文字は入れてよい（ただし画面の 20% を超えない）
- 色ははっきりしているが俗っぽくない
- 生活感/質感/雰囲気

**おすすめのスタイル**：12 Sagmeister / 11 Build / 20 Neo Shen / 09 Experimental Jetset

**場面のプロンプトのテンプレート**：
```
[ここにスタイルの DNA を挿入]
- Social media image for Instagram
- Vertical 4:5 (1080×1350px)
- Eye-catching in a scrolling feed
- Minimal text overlay (under 20% of area)
- Vivid but tasteful colors
- Lifestyle/texture/atmosphere feel
```

---

## 組み合わせの例

**場面**：note の記事の見出し画像。AI プログラミングツールを紹介し、専門的だが温かみのあるものにしたい

**Step 1**：スタイルを選ぶ → 17 Takram（専門性+温かみ）
**Step 2**：Takram のプロンプト DNA + note 見出し画像のテンプレートを取る

```
Takram Japanese speculative design:
- Elegant concept prototypes and diagrams
- Soft tech aesthetic (rounded corners, gentle shadows)
- Charts and diagrams as art pieces
- Modest sophistication
- Neutral natural colors (beige, soft gray, muted green)
- Design as philosophical inquiry

Article header image for a blog platform (note)
- Landscape format, 1280×670 (about 1.91:1)
- Bold visual impact, minimal text
- Moderate color saturation for white reading environment
- Must remain recognizable as thumbnail
- Clean composition with clear focal point

Content: An AI coding assistant tool, showing the concept of human-AI collaboration
in software development, warm and professional atmosphere
```

---

**バージョン**：v1.0
**更新日**：2026-02-13
