# Design Context：既存のコンテキストから出発する

**これがこのスキルで最も大切な one thing。**

良い hi-fi のデザインは、必ず既存の design context から生まれる。**何もないところから hi-fi を作るのは last resort で、必ず generic な作品になる**。だからデザインの作業を始めるたびに、まず問う：参考にできるものはあるか？

## Design Context とは何か

優先度の高い順に：

### 1. ユーザーの Design System/UI Kit
ユーザー自身の製品がすでに持っているコンポーネントライブラリ、色の token、書体の規約、アイコンの体系。**最も理想的な状況**。

### 2. ユーザーの Codebase
ユーザーがコードベースをくれたなら、そこに生きたコンポーネントの実装がある。それらのコンポーネントのファイルを Read する：
- `theme.ts` / `colors.ts` / `tokens.css` / `_variables.scss`
- 具体的なコンポーネント（Button.tsx、Card.tsx）
- レイアウトの骨組み（App.tsx、MainLayout.tsx）
- グローバルなスタイルシート

**コードを読んで exact values を写す**：hex コード、spacing の scale、font stack、border radius。記憶で描き直さない。

### 3. ユーザーが公開済みの製品
ユーザーに公開済みの製品があるがコードをもらえないなら、Playwright を使うか、ユーザーにスクリーンショットを用意してもらう。

```bash
# Playwright で公開 URL のスクリーンショットを撮る
npx playwright screenshot https://example.com screenshot.png --viewport-size=1920,1080
```

これで本物のビジュアルの語彙が見える。

### 4. ブランドガイドライン/ロゴ/既存の素材
ユーザーは次のものを持っているかもしれない：ロゴのファイル、ブランドカラーの規約、マーケティングの制作物、slide のテンプレート。これらはすべて context。

### 5. 競合の参考
ユーザーが「XX のサイトのように」と言ったら——URL かスクリーンショットをもらう。学習データの中のぼんやりした印象で作っては**いけない**。

### 6. よく知られた design system（fallback）
上のどれもなければ、広く認められたデザインシステムを base にする：
- Apple HIG
- Material Design 3
- Radix Colors（配色）
- shadcn/ui（コンポーネント）
- Tailwind の既定の palette

何を使ったかをユーザーに明確に伝え、これは出発点であって確定版ではないとわかってもらう。

## Context を得る流れ

### Step 1：ユーザーに尋ねる

作業開始時に尋ねてよい質問（`workflow.md` の質問集から、最も重要なものを選んで聞く）：

```markdown
1. 既存の design system/UI kit/コンポーネントライブラリはありますか？どこにありますか？
2. ブランドガイドライン、色/書体の規約はありますか？
3. 既存の製品のスクリーンショットか URL をいただけますか？
4. 読ませてもらえる codebase はありますか？
```

### Step 2：ユーザーが「ない」と言ったら、一緒に探す

すぐに諦めない。試してみる：

```markdown
手がかりがないか見てみます：
- 以前のプロジェクトに関連するデザインはありますか？
- 会社のマーケティングサイトはどんな色/書体を使っていますか？
- 製品のロゴはどんなスタイルですか？1 枚いただけますか？
- 参考にしたい、気に入っている製品はありますか？
```

### Step 3：見つかる context をすべて Read する

ユーザーが codebase のパスをくれたら、次を読む：
1. **まずファイル構成を一覧する**：style/theme/component に関係するファイルを探す
2. **theme/token のファイルを読む**：具体的な hex/px の値を写し取る
3. **代表的なコンポーネントを 2〜3 個読む**：ビジュアルの語彙（hover state、shadow、border、padding のパターン）を見る
4. **グローバルなスタイルシートを読む**：基本のリセット、フォントの読み込み
5. **Figma のリンク/スクリーンショットがあれば**：画像を見るが、**コードのほうを信じる**

**重要**：ひと目見ただけで印象で作っては**いけない**。読んで具体的な値が 30 個以上手元にあって初めて、本当に写し取れたと言える。

### Step 4：使う体系を言葉にする

context を見たら、使う体系をユーザーに伝える：

```markdown
あなたの codebase と製品のスクリーンショットから抽出したデザインシステム：

**色**
- Primary: #C27558（tokens.css から）
- Background: #FDF9F0
- Text: #1A1A1A
- Muted: #6B6B6B

**書体**
- Display: Instrument Serif（global.css の @font-face から）
- Body: Geist Sans
- Mono: JetBrains Mono

**Spacing**（あなたの scale の体系から）
- 4, 8, 12, 16, 24, 32, 48, 64

**Shadow のパターン**
- `0 1px 2px rgba(0,0,0,0.04)`（subtle card）
- `0 10px 40px rgba(0,0,0,0.1)`（elevated modal）

**Border-radius**
- 小さな部品 4px、カード 12px、ボタン 8px

**コンポーネントの語彙**
- Button：filled primary、outlined secondary、ghost tertiary。すべて角丸 8px
- Card：白い背景、subtle shadow、border なし

この体系で作り始めます。問題ないでしょうか？
```

ユーザーが確認してから手を動かす。

## 何もないところからのデザイン（Context がないときの fallback）

**強い警告**：この場合の成果物の品質ははっきり落ちる。ユーザーに明確に伝える。

```markdown
design context がないので、一般的な直感に基づいて作るしかありません。
成果物は「見た目は OK だが独自性に欠ける」ものになります。
このまま進めますか、それとも先に参考資料を補いますか？
```

ユーザーがそれでも作ってほしいと言うなら、次の順で判断する：

### 1. aesthetic direction を 1 つ選ぶ
generic な結果を出さない。はっきりした方向を 1 つ選ぶ：
- brutally minimal
- editorial/magazine
- brutalist/raw
- organic/natural
- luxury/refined
- playful/toy
- retro-futuristic
- soft/pastel

どれを選んだかをユーザーに伝える。

### 2. よく知られた design system を骨格に選ぶ
- 配色は Radix Colors（https://www.radix-ui.com/colors）
- コンポーネントの語彙は shadcn/ui（https://ui.shadcn.com）
- Tailwind の spacing scale（4 の倍数）

### 3. 特徴のある書体の組み合わせを選ぶ

Inter/Roboto は使わない。おすすめの組み合わせ（Google Fonts で無料）：
- Instrument Serif + Geist Sans
- Cormorant Garamond + Inter Tight
- Bricolage Grotesque + Söhne（有料）
- Fraunces + Work Sans（Fraunces はすでに AI に使い古されている点に注意）
- JetBrains Mono + Geist Sans（technical feel）

和文を含む場合の組み合わせは `references/typography.md` を参照。

### 4. 重要な判断にはすべて理由を付ける

黙って選ばない。HTML のコメントに書く：

```html
<!--
Design decisions:
- Primary color: warm terracotta (oklch 0.65 0.18 25) — fits the "editorial" direction  
- Display: Instrument Serif for humanist, literary feel
- Body: Geist Sans for cleanness contrast
- No gradients — committed to minimal, no AI slop
- Spacing: 8px base, golden ratio friendly (8/13/21/34)
-->
```

## Import の方針（ユーザーが codebase をくれた場合）

ユーザーが「この codebase を参考として import して」と言ったら：

### 小規模（50 ファイル未満）
すべて Read し、context を取り込む。

### 中規模（50〜500 ファイル）
次に絞る：
- `src/components/` または `components/`
- styles/tokens/theme に関係するすべてのファイル
- 代表的なページ全体のコンポーネント 2〜3 個（Home.tsx、Dashboard.tsx）

### 大規模（500 ファイル超）
ユーザーに焦点を指定してもらう：
- 「settings ページを作りたい」→ 既存の settings 関連を読む
- 「新しい機能を作りたい」→ 全体の shell + 最も近い参考を読む
- 網羅ではなく、的確さを求める

## Figma/デザインデータとの連携

ユーザーが Figma のリンクをくれたら：

- 「Figma をそのまま HTML に変換」できるとは期待**しない**——それには別のツールが要る
- Figma のリンクはたいてい公開アクセスできない
- ユーザーには：**スクリーンショット**として書き出して送ってもらい + 具体的な color/spacing の値を教えてもらう

Figma のスクリーンショットだけをもらった場合は、ユーザーに伝える：
- 見た目は見えるが、正確な値は取れない
- 重要な数字（hex、px）を教えてほしい、または export as code してほしい（Figma が対応している）

## 最後の注意

**1 つのプロジェクトのデザイン品質の上限は、手に入れた context の質で決まる**。

10 分かけて context を集めるほうが、1 時間かけて何もないところから hi-fi を描くより価値がある。

**context がない状況では、無理に進めるより、まずユーザーに求める**。
