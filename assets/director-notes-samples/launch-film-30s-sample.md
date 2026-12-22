# v5 · "Markdown is the new typewriter."

> Director's Notes for the **md-html v2.0** launch film
> 30 seconds · 1920×1080 · 25 fps · no voiceover
> Director: nop-design (acting as Apple-tier launch film director)
> Composer: TBD (target: Max Richter / Ólafur Arnalds / Jóhann Jóhannsson minimal-cinematic register)
> Color base: ivory white #FAFAF6 · ink #1A1A1A · terracotta #C2410C
> Type: Newsreader (display + body) · JetBrains Mono (interface) · Noto Serif JP (日本語)

---

## 目次

- [Part I · Director's Statement](#part-i--directors-statement)
- [Part II · Visual System](#part-ii--visual-system)
- [Part III · Story Arc](#part-iii--story-arc)
- [Part IV · Shot-by-Shot Storyboard](#part-iv--shot-by-shot-storyboard)
- [Part V · Production Manifest](#part-v--production-manifest)

---

# Part I · Director's Statement

## 1.1 これは「機能紹介の映像」ではない

ほとんどの SaaS のアップデート動画は同じ過ちを犯す——ショットを PPT として扱うことだ。開く → 6 つの機能が流れる → logo + slogan → 終わり。どの 1 秒も「見せて」いて、「語って」いる 1 秒がない。観客が去るときに覚えているのは製品ではなく、「また AI が作ったようなページ」だ。

**この映像はそれをしない**。

私たちは物語を語る。物語はたった 1 行：

> **「md はソースコードで、ほかのすべては生成物だ。」**

これは slogan ではなく、世界観だ。Markdown は「軽量なドキュメントの形式の 1 つ」ではない——書くことの源だ。下流のすべての形（html、docx、pdf、epub）は、この同じ源から派生した生成物だ。md-html v2.0 はこの生成物の連なりを 4 本から 6 本に延ばす——だが延びるのは「機能の一覧」ではなく、**源の影響の半径**だ。

観客がこの映像を見てひとつだけ覚えているなら、それは「md こそがソースコードだったのか」であってほしい。機能の一覧をどれだけ覚えているかはおまけだ。

## 1.2 視覚言語の文脈との対話

良いプロモーション映像はどれも、先行するいくつかの作品と対話している。この映像が対話する文脈はこうありたい：

**Apple — "Designed by Apple in California" (2013)**

あの映像は、私にとってテック企業のプロモーション映像の天井だ。監督の Mark Romanek は 3 つのことを正しくやった：
1. **純白の地 + セリフ体**——観客に、これは demo ではなく「デザインについてのデザイン」だと伝える
2. **遅い拍**——どの字幕も観客の読む速さより半拍遅く、観客をとどまらせる
3. **Jony Ive のナレーションはほとんどささやき**——売り込みではなく、分かち合い

この映像には **voiceover がない**ので、前の 2 つの原則を typography と timing で 200% に強めなければならない。

**Apple Silicon Launch Films (M1 / M2 / M3, 2020-2024)**

このシリーズは **typography も踊れる** ことを教えてくれた。"M1" の 3 文字は、消え、現れ、拡大し、回転し、塵に砕け、また組み直される——観客は 1 つの logo が 30 秒で舞踊劇の主役になるのを見る。

**この映像の hero は製品の UI ではなく、`md.` の 2 文字 + オレンジの句点 1 つだ**。それが 30 秒で舞踊劇の主役になる。

**Anthropic のブランド言語（2024-2026）**

Anthropic は「テラコッタオレンジ + セリフ + 幾何の抽象」を AI 企業の反 slop の手本にした。業界にこう告げている：テック企業であっても、Penguin Classics が出す哲学の小さな本のように見えてよい。

私たちはこの色の体系を受け継ぐ。ただし**もっと控えめに**——Anthropic はときに純粋なテラコッタオレンジを大きな色ブロックに使う。私たちのテラコッタオレンジは常に accent だけ（画面全体の面積の 8% 未満）で、残りの 92% は象牙の白と墨の黒に任せる。

**Penguin Classics（1947 年から、Romek Marber の 1961 年の grid 以降）**

Penguin は **typography の勇気** を教えてくれた。本の表紙は大きな文字サイズのセリフ + 黒い横線 1 本 + 挿絵なしでもよい——読者はかえって立ち止まる。

25-29 秒の slogan の reveal はこの言語を借りる：**ONE SOURCE.** と **SIX FORMS.** は「装飾の文字」ではなく、それ自体が画面だ。

**Pentagram (Paula Scher / Michael Bierut)**

Pentagram の看板は **情報アーキテクチャ** だ——文字と文字の距離、文字と境界の距離、文字の階層どうしの文字サイズの比は、どれも「直感」ではなく数学だ。

私たちのグリッドの体系（Part II.3）はこの伝統から来ている。

**原研哉『白』(2008)**

原研哉はこう書いた：「白は色彩ではなく、感受性なのだ。」

この映像の本当の主役は `md.` ではなく、それを包む**象牙の白の広がり**だ。どの shot も少なくとも 60% のネガティブスペースを残す。ネガティブスペースは「まだ埋まっていない」のではなく、内容そのものだ。

**Massimo Vignelli — Modernism in design**

Vignelli の格言：「If you can design one thing, you can design everything.」（1 つのものをうまくデザインできれば、すべてをうまくデザインできる）

私たちのデザインの体系は「このショットだけ臨時に書体を 1 つ足す」「このショットだけ臨時に角丸の値を 1 つ足す」を許さない。13 の shots すべてが、同じ 10 の色の値、3 つの書体、4 本の easing curves を共有する。

## 1.3 観客の像

3 種類の観客を、重要度の順に：

**主な観客 A · v1 を使っている md-html の既存ユーザー（流入の約 60%）**

彼らが映像を開くのは「何がアップデートされたか」を知るためだ。彼らへの約束：30 秒以内に、はっきりわかること——
- 新しい能力 5：md → 出版級の PDF
- 新しい能力 6：md → 標準の EPUB
- この 2 つの能力の視覚の品質は想像以上に高い（「wkhtmltopdf でも作れる」水準ではない）

→ Shot 08 と Shot 09 はそれぞれ 3 秒で、必ず「★ NEW」のラベル + destination card には「印刷所のトンボ」「Apple Books の frame」のような**目に見えるプロ級の細部**が見えなければならない——既存ユーザーに「数合わせの機能ではなく、ちゃんと作ったものだ」と一瞬でわからせる。

**次の観客 B · md-html を聞いたことはあるが使っていない AI Native のクリエイター（約 25%）**

彼らの関心は「このスキルが自分にどう関係するか」だ。彼らへの約束：30 秒以内に、気づくこと——
- 記事を書く / 調査する / 白書を作るとき、**md があなたの source of truth であるべき**
- 6 つの下流の形式を、1 回のコマンドで解決

→ Shot 04（any → md）では PDF/DOCX/PPTX/XLSX/HTML が一緒に md に吸収されるのを見せる——これが「源の思考」の視覚的な具体化だ。

**外側の観客 C · まったくなじみのないデザイナー / 編集者 / 出版人（約 15%）**

彼らが見るのは「きれいなテックの短編」で、必ずしも follow up しない。彼らへの約束：30 秒以内に、印象を残すこと——
- ここが作るものには**出版社の品位がある**
- これまで見てきた AI ツールとは違う

→ 映像全体の反 AI slop のセルフチェック（Part II.7）は彼らのためのものだ。紫のグラデーション、emoji のアイコン、SVG の手描きの人物——一切出さない。

## 1.4 リズムの哲学

Apple のプロモーション映像のリズムは等速ではない。**遅い拍 — 加速 — 頂点 — ゆるやかな収束** の曲線だ（詳細は Part III の感情の曲線の図を参照）。

この映像に当てはめると：

- **0-3s 遅い拍**：観客が入る。typography が 1 文字ずつ呼吸する。
- **3-6s 最初の加速**：md の文字が生まれ、6 枚のファイルの cards が次々に飛び込む。
- **6-22s 2 つ目の加速の区間**：6 つの capability を一気に、各 3 秒、手を緩めない。
- **22-26s 頂点**：slogan の 2 行の reveal、すべての chrome が同期して脈打つ。
- **26-30s ゆるやかな収束**：capability map がゆっくりフェードインし、最後の 1 秒はブランドの印章 + ごく弱い piano の残響に任せる。

**鍵となる決定**：22 秒がこの映像のクライマックスだ（29 秒ではない）。29 秒は resolution、22 秒は climax。この 2 つを混同しない。

## 1.5 この映像が**しない**こと（反 AI slop のセルフチェック）

重要度の順に：

| しないこと | 理由 |
|------|------|
| 紫のグラデーションを使わない | 学習データの「テック感」の万能公式で、2026 年に見ると cyber slop |
| emoji をアイコンに使わない | 「プロらしくないから emoji で埋める」病 |
| SVG の人物 / 手 / 抽象的な人の形を描かない | AI が描く SVG の人物は必ず目鼻がずれ、比率がおかしい |
| Inter/Roboto/Arial を display に使わない | ありふれすぎて、system fonts とぶつかる |
| サイバーなネオン / 深い青の地 #0D1117 を使わない | GitHub dark mode の美学のありふれた複製 |
| effects（blur/glow/particle）を積まない | 1 つの effect が 2 回出たら装飾、3 回出たら slop |
| Lorem ipsum を使わない | どのダミー文も本当に読める内容にする（「md is the source. Anything else is product.」のような hook を含む） |
| stock photo を使わない | 映像全体に本物の写真を一切出さない（it's about typography, not lifestyle） |
| 進捗バー + タイムコード + 著作権の署名の帯を描かない | これらは player chrome であって content chrome ではない——外部のプレイヤーとぶつかる |
| md の文字をどの scene でも同じ姿にしない | 13 のショットで 13 の状態を持つが、同じ核の字形は保つ |

## 1.6 ひとことの位置づけ

> **"Markdown is the new typewriter."**
>
> A 30-second film about source-of-truth thinking, made for designers who write and writers who design.

---

# Part II · Visual System

## 2.1 完全なパレット

3 色ではなく、10 色。どの色にも**機能の定義**がある（「きれいだから使う」ではない）。

```
名前            HEX        役割                             画面に占める比率の上限
─────────────────────────────────────────────────────────────────────
Ivory paper    #FAFAF6    主の地の色（象牙の白、ひとさじの温度） 60-70%
Mist           #F2EDE4    次の背景の層（card の影の下のわずかな暗さ） < 15%
Mica           #E6E1D6    細い線 / 区切り / カードの縁          < 5%
Smoke          #6B6B6B    副次的な文字 / metadata             < 5%
Cinder         #3D3530    副次的な濃い色（深い茶黒、純黒ではない） < 10%
Ink            #1A1A1A    主の黒 / 主の文字                    20-25%
Charred        #2A2620    ごく深い茶黒（表紙のカード専用）        < 5%
Terracotta     #C2410C    主の accent（Anthropic 調）          5-8%
Terra Hot      #E55D21    ハイライトの variant（NEW ラベルが一瞬光るときだけ）< 1%
Terra Deep     #8B2D08    影の variant（テラコッタオレンジの投影）  < 1%
```

**鉄則**：
- どのショットにも上の 10 色以外の色を出さない。**「このショットだけ臨時に冷たい灰を少し」はない**。
- テラコッタオレンジ系（Terracotta + variants）の 3 色の合計は画面の 10% 未満。超えると視覚が過負荷になる。
- どの文字も 4 色のどれかしか使えない：Ink / Cinder / Smoke / Terracotta。

## 2.2 書体の体系

```
文字サイズの階層  書体                  weight    用途                       字間 (em)
────────────────────────────────────────────────────────────────────────────────────
Display XXL    Newsreader            700       slogan の最上位の文字（200px） -0.035
Display XL     Newsreader            700       capability number（48px）   -0.020
Display L      Newsreader            600       hero の md の文字（300-480px） -0.040
Display M      Newsreader            600       chapter title (32-44px)     -0.015
Body L         Newsreader            400       essay の本文 (18-22px)       0
Body M (ja)    Noto Serif JP         500       日本語の sub-line (20-26px)  +0.04
Italic         Newsreader italic     400       引用、副題                   +0.01
Mono S         JetBrains Mono        500       ラベル / capability counter  +0.18
Mono XS        JetBrains Mono        700       NEW / version chip (11-14px) +0.22
Caret          (block 3px wide)      —         typing cursor               —
```

**書体の読み込みの方針**：
- Google Fonts に事前接続 `<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>`
- 1 つの `<link>` のリクエストにすべての weights をまとめ、round-trip を減らす
- MP4 を収録する前に `document.fonts.ready` が完了してから計時を始める（Stage で実装済み）

## 2.3 グリッドの体系

**メインのキャンバス**：1920 × 1080

**外側の余白（safe zone）**：上下左右 80px

**メインの内容の領域**：1760 × 920

**12-column grid**：column-width = 132px、gutter = 16px

**Baseline grid**：8px の基本の律。すべての vertical position は 8 の倍数でなければならない（特別な視覚上の理由がない限り）。

**黄金分割のアンカー**：
- 上の 1/3 線：y = 360
- 下の 1/3 線：y = 720
- 中線：y = 540（hero の md の既定の anchor）
- 黄金分割の上：y = 412
- 黄金分割の下：y = 668

**鍵となる安全区域**：
- 上部 60px 以内：chrome の要素の区域（capability counter, version chip）
- 下部 60px 以内：watermark / metadata の区域
- 中央の 800×600 の区域：メインの内容の聖域（どのショットの hero の要素もこの区域に収める）

## 2.4 アニメーションの体系

**Easing のライブラリ**（全 4 本、ほかは禁止）：

```
名前           曲線の式                            用途
──────────────────────────────────────────────────────────────────
expoOut       1 - 2^(-10t)                       既定の ease（登場の 90% はこれ）
overshoot     cubic-bezier(0.34, 1.56, 0.64, 1)  NEW ラベルのポップ / ボタンの浮上
linear        t                                   地の色の fade / paper texture の移動
expoIn        2^(10(t-1))                        退場の ease（退場の 10% はこれ）
```

**Duration の辞書**：

```
イベントの種類              長さ          備考
────────────────────────────────────────────────────────
文字の stagger            30-50ms       タイピングの効果 / slogan の文字が順に出る
小さな要素の登場           300ms         file card / pill / chip
中くらいの要素の登場       500ms         destination card / capability number
hero の要素の登場          700-900ms     md の文字の morph
slogan の文字の登場        800ms         "ONE SOURCE." 全体
scene 間の転換             300ms の重なり cross-dissolve + scale
退場                      200-300ms     退場は常に登場より速い
```

**Stagger の法則**：
- 複数の要素が同時に入るとき、隣り合う要素の delay は 30-80ms（0 ではなく、100ms も超えない）
- 6 つの pill の登場：累計の stagger 250ms（各 50ms）
- slogan の文字の登場：累計の stagger 280ms（各 ~30ms × 10 文字）

**Scene 間の転換**：
- 常に **cross-dissolve + soft scale**（ハードカットに切り替えない）
- 前のショットは末尾の 300ms で：opacity 1 → 0、scale 1 → 0.96
- 次のショットは冒頭の 300ms で：opacity 0 → 1、scale 1.04 → 1
- 2 つのショットが 300ms 重なる（タイムライン上で Sprite の end が次のショットの start より 0.3s 大きい）

## 2.5 Chrome の要素（映像全体を貫く）

これらは**画面にずっといる小さなもの**で、「これは 1 本の完成した映像だ」という感覚を与える。

**Chrome A · top-left · capability counter（00-22s）**

```
   ┌─────────────┐
   │  ●  CAP·01  │     pulse dot (terracotta) + label
   │  ●●●●○○○○○  │     6-dot progress (filled = current)
   └─────────────┘
```

- 書体：JetBrains Mono 12px、letter-spacing 0.24em
- 色：Ink for label, Terracotta for current dot, Mica for upcoming dots
- アニメーション：scene が切り替わるたびに、次の dot が白抜き → 塗りに（500ms expoOut）

**Chrome B · top-right · version chip（02-30s）**

```
   ╔═════════════════════════╗
   ║ ● MD-HTML · v2.0 ║
   ╚═════════════════════════╝
```

- 書体：JetBrains Mono 13px Bold、letter-spacing 0.22em
- 色：Terracotta dot + Ink label
- 登場：02s に全体を fade-in 600ms
- pulse dot：4 秒ごとにごく弱い呼吸を 1 回（opacity 1 → 0.6 → 1, 1500ms ease-in-out）

**Chrome C · bottom-center · timeline ticker（07-22s）**

```
   any→md  ━━━━●━━━━━━━━━━━━  md→html  ─  html→md  ─  md→docx  ─  md→pdf  ─  md→epub
```

- 書体：JetBrains Mono 11px、letter-spacing 0.18em
- 現在の capability は Terracotta + bold、ほかは Smoke
- 1 本の横線が 6 つの名前をつなぎ、進捗の点（●）が時間とともに左から右へ滑る
- 登場：07s に全体を fade-in 500ms

**Chrome D · bottom-right · watermark（常時）**

```
   CREATED BY NOP-DESIGN
```

- 書体：JetBrains Mono 10px、letter-spacing 0.24em
- 色：rgba(26,26,26,0.32)
- 完全に静的で、動かない

**Chrome E · ごく淡い paper texture（常時）**

- SVG のノイズ + ごくゆっくりした 0.3% の scale の呼吸
- opacity ≤ 0.04
- 収録時はほとんど見えないが、画面に「呼吸」を与える

## 2.6 音声の体系

### BGM の流れ（30 秒の区間の曲線）

```
強さ
 │                            ╱╲
1│                          ╱╱  ╲╲
 │                       ╱╱      ╲╲
 │                    ╱╱             ╲
 │                ╱╱                   ╲
 │            ╱╱                          ╲
 │       ╱╱                                  ╲
 │   ╱╱                                          ╲
0└──┴──┴──┴──┴──┴──┴──┴──┴──┴──┴──┴──┴──┴──┴──┴──┴
   0  2  4  6  8 10 12 14 16 18 20 22 24 26 28 30s
   │  │     │              │           │  │
   入り│  弦が入る│     リズムの脈動が加わる│ 頂点 │  decay
     piano                               swell
```

**層（どの層も 30 秒続き、強さの変化は envelope で制御）**：

- **L0 · Room tone**（00-30s）：ごく弱い background noise で、画面が「死んだように静か」にならない呼吸感を与える
- **L1 · Piano single note**（00-08s）：ピアノの単音を 1.2 秒ごとに打ち続け、少しずつ積み上げる
- **L2 · Piano arpeggio**（03-22s）：ピアノのアルペジオが入り、「リズムを拾う」感覚を与える
- **L3 · Cello drone**（08-22s）：低音の弦で下地を敷き、「重さ」を与える
- **L4 · Pulse**（15-22s）：ごく弱い sub-kick、4/4 のリズム（dance beat ではなく cinematic pulse）
- **L5 · String swell**（22-26s）：弦の全体が climax へ swell up
- **L6 · Decay + reverb tail**（26-30s）：すべての層が decay し、ピアノ + reverb が残る

**スタイルの目標**：Max Richter の *On the Nature of Daylight* + Ólafur Arnalds の *Re:member* + Jóhann Jóhannsson の *Orphée*

### SFX の辞書

```
Cue                          時間        種類               音量
────────────────────────────────────────────────────────────────────
keyboard click               00.5-02.0   keypress × 12     -18dB（各 30ms）
cursor blink                 02.0-02.8   subtle tick        -28dB
md morph swell               02.8-03.2   soft whoosh + bloom -16dB
file card whoosh × 6         05.5-08.0   short whoosh       -20dB（各 200ms）
absorb / ink drop             08.0-08.4   "absorb" splash    -16dB
paper rustle                 08.5-09.0   paper turn         -22dB
chime: capability 02 →        09.0       single chime tone  -18dB
chime: capability 03 →        12.0       single chime tone  -18dB
chime: capability 04 →        15.0       single chime tone  -18dB
chime: NEW (05)               18.0       double chime + glow -14dB
chime: NEW (06)               21.0       double chime + glow -14dB
build sweep                  22.0-22.6   ascending sweep    -10dB
impact (slogan ONE)          22.6        deep impact         -8dB
impact (slogan SIX)          23.4        deep impact         -8dB
pen flourish                 24.0-24.4   pen on paper        -22dB
final stamp / sign-off       29.0-29.5   ink stamp           -14dB
```

**SFX の帯域の分離**（ぶつかり合いを防ぐ）：
- BGM は低域 (40Hz-2kHz)
- SFX の whooshes / chimes は中高域 (2kHz-8kHz)
- SFX の impacts は低域の sub (40Hz-120Hz) — BGM の cello と重なるが、同時に BGM を duck -3dB

## 2.7 反 AI slop のセルフチェック表（per-shot）

どのショットも実行の前にこの checklist を通す：

```
□  紫がない（どの彩度でも）
□  角丸のカード + 左の border accent の組み合わせがない（destination card の誠実な mica border を除く）
□  emoji をアイコンにしていない
□  SVG で描いた人物 / 抽象的な人の形がない
□  Part II.1 のパレットにない色がない
□  Inter / Roboto / Arial を display にしていない
□  字間、行の高さ、文字サイズはすべて Part II.2 の書体の体系から（「手の感覚」で足した値がない）
□  vertical position は 8 の倍数（意図的な視覚上の理由を除く）
□  テラコッタオレンジがこのショットの画面の 10% 未満
□  このショットに「pause で止めたときスクリーンショットする価値がある」細部が少なくとも 1 つある（120% の署名）
□  前のショットからこのショットへの転換は cross-dissolve + scale で、ハードカットではない
□  このショットの終わりで次のショットに視覚的に「場所を譲って」いる（「最後まで画面全体を埋め尽くす」ではない）
```

---

# Part III · Story Arc

## 3.1 三幕の構成

**ACT I · SET-UP (00.0 — 06.0s)**

観客が画面に入る。問いが出される：source of truth とは何か？

- SHOT 01 (0.0-1.5s) · BLANK PAGE
- SHOT 02 (1.5-3.0s) · THE CURSOR
- SHOT 03 (3.0-5.0s) · THE TRANSFORMATION
- SHOT 04 (5.0-6.0s) · gathering に入る（ACT II と重なる）

**ACT II · ESCALATION (06.0 — 22.0s)**

答えが展開する：md が源だ。そこから 6 本の生成物の連なりが外へ放射する。

- SHOT 04 (5.0-8.5s) · GATHERING（any → md）
- SHOT 05 (8.5-11.5s) · FIRST FLOWER（md → html）
- SHOT 06 (11.5-14.5s) · REVERSE FLOW（html → md）
- SHOT 07 (14.5-17.5s) · PUBLISHER GRADE（md → docx）
- SHOT 08 (17.5-20.5s) · ★ NEW · PRINT（md → pdf）
- SHOT 09 (20.5-22.5s) · ★ NEW · EBOOK（md → epub、ACT III と 0.5s 重なる）

**ACT III · PAYOFF (22.5 — 30.0s)**

主題が昇華する。slogan が現れる。ブランドの印章。

- SHOT 10 (22.5-24.0s) · THE CONVERGENCE
- SHOT 11 (24.0-26.5s) · ONE SOURCE.
- SHOT 12 (26.5-29.0s) · SIX FORMS.
- SHOT 13 (29.0-30.0s) · SIGN-OFF

## 3.2 感情の曲線

```
感情の強さ
 │                                       ╔═══╗
 │                                    ╔══╝   ╚══╗
 │                              ╔═════╝         ╚══╗
 │                          ╔═══╝                   ╚══╗
 │                       ╔══╝                          ╚══╗
 │                   ╔═══╝                                 ╚════════╗
 │             ╔═════╝                                              ╚══╗
 │       ╔═════╝                                                       ╚══
 │  ╔════╝
 │══╝
 0──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──>
    0     2     4     6     8    10    12    14    16    18    20    22    24    26    28    30s
    │     │     │            │           │            │            │     │     │
    blank cursor morph      gather       cap 02-04   cap 05/06 ★  slogan slogan sign-off
                                                                  ONE   SIX
                                                                  ──────►
                                                                  PEAK 24.5s
```

**鍵となる emotional beats**：
- **02.0s**：最初の keyboard click → 観客が入る
- **03.0s**：md の文字が生まれる → 最初の「awe」
- **08.0s**：6 枚のファイルの cards が md に収束 → 「あ、md が源なのか」の最初の click
- **18.0s**：最初の NEW ラベルが現れる → 既存ユーザーの「おっ」
- **22.5s**：すべての chrome が収束し、Act III へ入る準備 → tension build-up の peak
- **24.5s**：SIX FORMS. が着地 → emotional climax
- **30.0s**：md の印章が静かにとどまる → resolution

---

# Part IV · Shot-by-Shot Storyboard

各ショットの書式：

```
SHOT NN · NAME
[TIMECODE]  |  FUNCTION
[VISUAL]     画面の構図
[TYPE]       組版の正確な spec
[ANIM]       要素ごとの in/out/easing/delay
[AUDIO]      music beat + SFX cue
[CHROME]     四隅の要素の状態
[ANTI-SLOP]  通過したセルフチェックの項目
[WHY]        受け + 推進
```

---

## SHOT 01 · "BLANK PAGE"

**[TIMECODE]** 00.00 — 01.50s (1.5s) `|` **FUNCTION** 開幕。観客を引き込む。「空」に時間を与える。

**[VISUAL]**

1920×1080 全体が Ivory paper #FAFAF6。**画面には何もない**。

唯一の存在：ごく淡い paper texture の層（SVG のノイズ + 0.3% の scale のごくゆっくりした呼吸）。ほとんど見えないが、画面に「これは本物の紙だ」という潜在意識を与える。

構図：完全に空。原研哉の意味での「白」——「まだ描いていない」のではなく、「内容そのもの」。

**[TYPE]** 文字なし。

**[ANIM]**

- 0.00s · paper texture の opacity を 0 → 0.04（500ms linear）
- 0.50-1.50s · 画面全体を hold、動きなし。観客の目をこの白に慣れさせる。
- 1.40-1.50s · 画面の中央やや左（x=860, y=540）に cursor の位置が浮かび始める（透明で、次のショットで姿を現す）

**[AUDIO]**

- BGM: room tone が入る (300ms fade-in to -38dB)
- SFX: なし

**[CHROME]** すべて隠す。Chrome A/B/C/D/E はまだどれも姿を現さない。

**[ANTI-SLOP]**

- ✅ logo なし、「Loading...」なし、ブランドの前置きは一切なし
- ✅ グラデーションなし、effects なし
- ✅ このショットの「pause-and-look」の signature：画面に質感（paper texture）があるが決して出しゃばらない

**[WHY]**

Apple の "Designed by Apple in California" もこう始まる——空白に時間を与える。それは観客に「この映像はあなたにゆっくりになってほしい」と伝える。冒頭から logo と chrome を積むと、観客の注意が散り、残りの 30 秒で取り戻せない。

この 1.5 秒は、この映像で最も大事な 1.5 秒の 1 つだ。

---

## SHOT 02 · "THE CURSOR"

**[TIMECODE]** 01.50 — 03.00s (1.5s) `|` **FUNCTION** typewriter の誕生。最初の内容。

**[VISUAL]**

画面の中央やや左（x=860, y=540）で、垂直の黒い block（3px × 56px, Ink #1A1A1A）が点滅を始める。これが cursor だ。

2 回点滅したあと（0.7s の周期 × 2）、cursor の後ろに 1 文字ずつ `# markdown.md` が現れる。書体は JetBrains Mono 56px、色は Ink #1A1A1A、letter-spacing -0.01em。

1 文字打つごとに、キーボードの click 音が 1 回鳴る。最後の文字を打ち終えると（全 13 文字）、cursor は `.md` の後ろでさらに 1 回点滅する。

**[TYPE]**

- Text: `# markdown.md`
- Font: JetBrains Mono 500 weight
- Size: 56px
- Color: Ink #1A1A1A
- Letter-spacing: -0.01em
- Position: horizontal center, y = 540（baseline。文字の vertical center はこれより少し下）

**[ANIM]**

- 01.50s · cursor block の opacity 0 → 1 (200ms)
- 01.50-01.85s · cursor の 1 回目の blink（off 200ms / on 200ms）
- 01.85-02.20s · cursor の 2 回目の blink
- 02.20-02.85s · 13 文字が staggered で現れる、間隔は各 50ms（計 650ms で完了）、各文字がそれぞれ fade + 1px の slide-down (180ms expoOut)
- 02.85-03.00s · cursor が末尾でもう 1 回 blink（最後の 1 回で、入力の完了を示す）

**[AUDIO]**

- BGM: piano の最初の音を 01.50s に打つ (-22dB)
- SFX: keyboard click × 13 (1 文字に 1 回, -18dB, 30ms each)
- SFX: 最後の cursor の blink のあと 200ms の無音（次のショットの morph に場所を譲る）

**[CHROME]** まだ隠す。

**[ANTI-SLOP]**

- ✅ cursor は sci-fi の点滅（0.1s のごく速い点滅）ではなく、macOS terminal の cursor のリズムの本物の再現
- ✅ typing は「文字が一度に出る」のではなく、本当にリズムのあるタイピング
- ✅ font は JetBrains Mono で、Courier や Menlo のようなシステムの既定の mono ではない
- ✅ pause-and-look signature：cursor の 3px の幅（2px でも 4px でもない）—— とても精密な細部で、わかる人は「本物の terminal のデザインだ」と気づく

**[WHY]**

このショットは setup の核だ：**markdown は名詞ではなく、動作だ**——「キーボードを打って文字を構造に変える」ことそのものだ。

cursor は書くことの最小の単位だ。1 つの cursor から始めることは、「ソースコード」の誕生だ。

次のショットの morph は、観客が「私たちは markdown を書いている」とすでに受け入れているという前提の上に立つ。

---

## SHOT 03 · "THE TRANSFORMATION"

**[TIMECODE]** 03.00 — 05.00s (2.0s) `|` **FUNCTION** hero を明かす。`# markdown.md` が hero の `md.` に morph する

**[VISUAL]**

03.00 秒：`# markdown.md`（56px mono）が中央へ集まり、拡大し、変形を始める。

**morph の過程**（詳しい分解）：

- 03.00-03.30s（300ms）：`# markdown.md` の `#` と `arkdown` の部分がフェードアウト（opacity 1 → 0）、同時に `m` と `d.md` の `md` の部分が残る。
- 03.30-04.10s（800ms）：残った `md` が mono の書体から Newsreader serif に morph し、56px から 480px に拡大、Ink から Ink へ（色は変えない）、位置は変えない（画面中央のまま）。
- 04.10-04.80s（700ms）：`md` の文字の右下に、Terracotta の句点 `.` が浮かぶ（fade-in + scale 0.6 → 1 + overshoot easing）。
- 04.80-05.00s（200ms）：句点が正式に settle し、hero が完成。下 30px に幅 320px のテラコッタオレンジの細い線（terracotta accent rule, 2px thick）が現れ、中央から両端へ伸びる。

**終わりのフレーム**：`md.`（Newsreader 600 weight, 480px, Ink with Terracotta dot）+ 下にテラコッタオレンジの細い線 1 本。画面のほかはすべて空。

**[TYPE]**

- Text: `md.`（`md` Ink, `.` Terracotta）
- Font: Newsreader 600 weight
- Size: 480px (display L)
- Letter-spacing: -0.04em
- Color: `m`+`d` Ink #1A1A1A, `.` Terracotta #C2410C
- hero の中線（y = 540）で水平・垂直に中央
- accent rule は下 30px、width 320px（0 から伸びる）

**[ANIM]**

- 03.00-03.30s · `#` `arkdown` `md`（中ほど）がフェードアウト (opacity 1 → 0, expoOut)
- 03.30-04.10s · `md` の morph：fontFamily の切り替え、fontSize を 56 → 480、weight を 500 → 600（800ms expoOut。morph は abrupt な切り替えではなく、ghost の残像の重ね + scale up + opacity の切り替えであることに注意）
- 04.10-04.80s · `.` の登場 (700ms overshoot, scale 0.6 → 1)
- 04.80-05.00s · accent rule の width 0 → 320px (300ms expoOut)

**[AUDIO]**

- BGM: piano の 2 音目を 03.00s に (-20dB)、3 音目を 04.20s に (-18dB) — piano が積み上がる
- SFX: 03.00-03.20s soft whoosh（morph の始まり, -16dB）
- SFX: 04.10s subtle bloom（句点が現れる瞬間, -20dB）
- SFX: 04.80s short paper rustle（accent rule が伸びる, -22dB）

**[CHROME]**

- 04.50s · Chrome B（右上の version chip）が浮かび始める (fade-in 600ms)
  - 形：`● MD-HTML · v2.0`
  - terracotta dot, mono text, Ink color
  - 入る位置：top: 78px, right: 80px
- まだ隠す：Chrome A, C, E（visible only ≥ 06s）

**[ANTI-SLOP]**

- ✅ morph は「フェードアウト + フェードイン」の安っぽい transition ではなく、本当の文字の変形（ghost の残像の重ねを含む）
- ✅ 句点は hero の「署名の細部」（120% やり切ったもの）：Terracotta の句点は爪ほどの小ささだが、この映像の視覚のアンカーで、**後のすべてのショットでこの句点を hero の印として残す**
- ✅ accent rule は装飾ではなく、hero の base line——Shot 11 の slogan で再び現れ、最初と最後の呼応を作る
- ✅ pause-and-look signature：480px の Newsreader の 'md' の字間 -0.04em で m と d がほとんど接するが触れない。これが Newsreader という書体の大きな文字サイズでの看板の質感

**[WHY]**

これが hero shot だ。残り 25 秒の映像全体の「主役」（`md.`）がここで生まれる。

morph のデザインの哲学：**mono から serif へは、「私はタイプしている」から「私は書いている」への隠喩だ**。mono は typewriter、serif は publishing。md はその両方だ——キーボードで打つが、それは publishing のソースコードだ。

次のショットは ACT II に入り、hero はもう立っている——画面の上へ押し上げられ、「物質化した生成物」に場所を譲る。

---

## SHOT 04 · "GATHERING" (any → md)

**[TIMECODE]** 05.00 — 08.50s (3.5s) `|` **FUNCTION** CAPABILITY 01 を明かす。すべて → md。「md が源」という世界観を打ち立てる。

**[VISUAL]**

05.00s：hero の `md.` が画面中央（y=540）から y=280（高さの 1/4 の位置）へ上に滑り、同時に 220px に縮む。

続いて画面の下半分（y=520 ~ y=900 の区域）に 6 枚のファイルの cards が現れ、順に画面の外（下の y=1140）から飛び込み、見えない放物線の軌跡に沿って md の hero へ集まる。

6 枚の cards のデザイン（**どれも本物のファイルの種類の小さな demo で、fake bar lines ではない**）：

```
.pdf   │ 2 段組 + ヘッダー "doc.pdf" + ページ番号 "— 12 —" + 本物の組版の小さな文字の数行
.docx  │ heading "On Markdown" + 副題 italic + 6 行の段落 ascii
.pptx  │ 見出し "MD AS SOURCE" + 簡略化した bar chart のプレースホルダー
.xlsx  │ 6×4 の spreadsheet のグリッド + いくつかの数字
.epub  │ Apple Books 風のページ + 章の見出し "Chapter 01"
.html  │ ブラウザの chrome（3 つの丸 + URL bar "example.com"）+ 見出し + 段落
```

各 card のサイズは 130×180px、白い地 + Mica の縁 + 右上の 24° の fold。

**飛行の軌跡**：下の y=1140 から出発し、放物線に沿って md の hero の「.」の位置（約 x=960+50, y=280+90）へ集まる。中ほど（画面の中央にいるとき）で 6 枚の cards が扇形に並び、隣り合う 2 枚の間隔は 220px。最後に 6 枚すべてが md に「吸収」される（scale 1 → 0.5 + opacity 1 → 0、同時に position が 1 点へ集まる）。

吸収のタイミング：05.60s から 0.18s ごとに 1 枚 launch。各枚は 1.1s 飛んだあと吸収される。最後の 1 枚の absorb の完了は約 07.60s。

吸収の完了後（07.60-08.20s）、下 60px にタグラインが現れる：「すべて → md」（日本語のセリフ、36px、Ink、italic）

08.20-08.50s · 全体を hold し、Shot 05 への準備。

**[TYPE]**

- hero の `md.`：220px に縮小（SHOT 03 と同じ書体の規格）
- 6 枚の cards の中の組版：ラベルは JetBrains Mono 12-14px、内容は Newsreader 12-16px
- タグライン「すべて → md」：Noto Serif JP 36px italic + 中の → は Newsreader italic + Terracotta
- 上部の Chrome A の文字：JetBrains Mono 12px

**[ANIM]**

- 05.00-05.30s · hero の md の縮小 + 上への移動（300ms expoOut）
- 05.30s · Chrome A の capability counter が登場（CAPABILITY · 01 を表示、最初の dot が塗り）
- 05.60-07.60s · 6 枚の cards を順に発射（各枚の launch delay = 5.60 + i × 0.18s、飛行 1.1s、absorb at launch+1.1）
- 07.60-08.20s · タグライン「すべて → md」が登場（fade-in 400ms + わずかな y の slide 12px → 0）
- 08.20-08.50s · hold

**[AUDIO]**

- BGM: piano arpeggio L2 が 05.00s に入る（-26dB → -20dB で漸増）
- SFX: file card whoosh × 6（各枚の launch で 1 回、各 200ms、-20dB）
- SFX: absorb / ink drop（最後の 1 枚が吸収されるとき、-16dB）
- SFX: paper rustle（タグラインの登場時、-22dB）

**[CHROME]**

- A（左上の capability counter）: ON、`CAPABILITY · 01` を表示、最初の dot が塗り
- B（version chip）: ON、表示し続ける
- C（timeline ticker）: OFF（SHOT 05 で登場）
- D（watermark）: ON、常に ON
- E（paper texture）: ON

**[ANTI-SLOP]**

- ✅ 6 枚の cards は emoji でもアイコンでもなく、**中に内容のある小さな demo**——どれも readable
- ✅ 飛行の軌跡は放物線（重力の感じ）で、直線（コンピューターの感じ）ではない
- ✅ 集まるときは「吸収」（scale + position を同時に縮める）で、「重ね」ではない
- ✅ md の文字に glow や particle effects を一切与えない（「md が吸収している」と説明する必要はない、観客は自分でわかる）
- ✅ pause-and-look signature：どの card も飛行の中ほどで pause して見ると「これは PDF / これは DOCX」と読める——これが 120% やり切った細部
- ✅ タグラインは「to」や「へ」ではなく「→」を使う。markdown 自身の文字だから

**[WHY]**

これは ACT II の扉のショットだ。観客がこの 3.5 秒で「あ、md が源なのか」と気づかなければ、後のショットは無駄になる。

3.5 秒の中に 3 つの micro-narrative beats がある：
1. hero が場所を譲る（md が上へ）—— 「私の生成物たちに場所を譲る」の暗示
2. 6 つの生成物が姿を見せる —— 「私が取り込めるもの」を明かす
3. すべてが md に戻る —— 「だが結局それらはすべて md だ」

次のショットは md → html の順方向の流れに入る——観客はすでに「md が源」を受け入れていて、今は「md がどう変わるか」を見る ready ができている。

---

## SHOT 05 · "FIRST FLOWER · HTML" (md → html)

**[TIMECODE]** 08.50 — 11.50s (3.0s) `|` **FUNCTION** CAPABILITY 02。最初の順方向の出力。ScenePipeline の型を打ち立てる（後の 5 ショットがこの構造を共有する）。

**[VISUAL]**

08.50s：hero の `md.` が中央上の位置から画面の左（x=480, y=540）へ滑り、サイズは 220px のまま。

同時に画面の右 (x=1400, y=540) に destination card が現れる：「Tufte CSS 風の essay の html」を模したもの。

destination card のデザイン（**本当に読める内容で、bar lines ではない**）：

```
┌─────────────────────────────────┐
│                                  │
│  On Markdown                     │  ← Newsreader 600, 32px, Ink
│  AN ESSAY · 2026                 │  ← Mono 11px, 0.18em, Smoke
│  ▬▬▬                             │  ← Terracotta rule 60×3px
│                                  │
│  md is the source of truth.      │  ← Newsreader 400, 18px, line-height 1.7
│  Anything else is product.       │
│  We write once. Publish six      │
│  ways. The river forks; the      │
│  spring stays the same.          │
│                                  │
│  ─ author, 2026.05.11            │  ← italic 14px, Smoke
│                                  │
│  article.html · TUFTE THEME      │  ← Mono 10px, 0.18em, Smoke (bottom)
└─────────────────────────────────┘
   幅 480px × 高さ 560px
   白い地 + Mica border + 24° の角の折り
```

md の文字と destination card の間を terracotta の細い線でつなぐ。md の dot から出発し、右へ 380px 伸び、矢印の head が card の左辺に届く。線の上 30px にラベル「md → html」（JetBrains Mono 14px Terracotta、letter-spacing 0.14em）を表示。

09.80s：Chrome C（timeline ticker）が初めて登場し、y=1000 に固定。

**[TYPE]**

- visual の説明の中に記載
- ラベル「md → html」は文字サイズ 14px、Mono Bold、Terracotta、letter-spacing 0.14em
- destination card の上部の chapter title は Newsreader 600, 32px, Ink
- destination card の下部の小さな印は mono 10px Smoke 0.18em

**[ANIM]**

- 08.50-08.80s · hero の md が center-top から left-mid へ滑る（300ms expoOut）
- 08.80-09.10s · arrow line が md.dot の起点から右へ伸びる（300ms expoOut, 0 → 380px）
- 09.10s · arrow head が浮かぶ（200ms overshoot）
- 09.20-09.40s · ラベル「md → html」が登場（fade-in + 8px の y の slide-down, 300ms expoOut）
- 09.40-10.10s · destination card 全体が登場（700ms expoOut, scale 0.85 → 1 + opacity 0 → 1）
- 10.10-10.80s · destination card の中が staggered で登場：title (400ms delay 0) → 副題の metadata (delay 200ms) → terracotta rule (delay 400ms) → 6 行の本文 (each delay 60ms cascade) → 署名 (delay 1000ms) → bottom mono (delay 1100ms)
- 10.80-11.50s · hold + ミクロの呼吸（全体の scale 1 → 1.005 → 1, 600ms ease-in-out infinite。ただしこのショットでは半周期だけ再生）

**[AUDIO]**

- BGM: cello drone L3 が 09.00s に入る (-30dB → -24dB)
- SFX: chime: capability 02 at 09.00s (-18dB)
- SFX: paper rustle（card の登場時, -22dB）
- SFX: micro ticks（文字の各行が staggered で登場するとき, -26dB each）

**[CHROME]**

- A: `CAPABILITY · 02` に進み、2 つ目の dot が塗り
- B: ON
- **C: 初登場** at 09.80s、`any→md  ━━━━●━━━━━  md→html  ─  html→md  ─  md→docx  ─  md→pdf  ─  md→epub`、進捗の点 ● は 2 つ目のマスの上
- D: ON
- E: ON

**[ANTI-SLOP]**

- ✅ destination card の「On Markdown」の essay の内容は本当に読める英語の哲学の小段落で、Lorem ipsum ではない
- ✅ 「article.html · TUFTE THEME」という小さな印は「pause したとき読める細部の署名」
- ✅ md → html の変換を「強調」するために glow や particle を一切使わない——typography と構図に自分で語らせる
- ✅ arrow line は dashed や dotted ではなく（「Web のチュートリアル」感を避ける）、1.5px の実線の Terracotta
- ✅ pause-and-look signature：destination card の上部の「AN ESSAY · 2026」の副題に Newsreader の small caps の OpenType feature、0.18em の字間——これがこのショットの 120% の細部

**[WHY]**

これが ScenePipeline の型の最初の確立だ。後の 5 つの capability shots はこの構造で進む：
1. md が左、destination が右
2. arrow + label が中央
3. destination card の中が staggered で登場（どの card にも 6-8 の文字の階層がある）
4. card の内容は本当に読めるもので、fake bar lines ではない

観客は 2 回目（SHOT 06）でこの型を理解し、6 回目（SHOT 09）で「あ、また来た、でも今回は NEW だ」と感じる——これこそが ACT II のリズムの設計だ。

---

## SHOT 06 · "REVERSE FLOW · MD" (html → md)

**[TIMECODE]** 11.50 — 14.50s (3.0s) `|` **FUNCTION** CAPABILITY 03。逆方向のアーカイブ：html → md。「双方向の流れ」の概念を打ち立てる。

**[VISUAL]**

cross-dissolve で入る。前のショットの destination card は 11.50-11.80s で右下へ縮んで退場し、新しい destination card（今回は markdown のソースコードを表示）が右から登場する。

新しい destination card のデザイン：**暗い地の markdown source の表示**（SHOT 05 の明るい地の html と視覚的な対比を作る）。

```
┌─────────────────────────────────┐
│                                  │  ← 背景 Charred #2A2620
│  # On Markdown                   │  ← Terracotta, mono 14px
│                                  │
│  An essay · 2026                 │  ← Smoke, mono 14px
│                                  │
│  > md is the source.             │  ← italic Smoke, mono 14px
│  > Anything else is **product**. │     `**product**` はハイライト mica + bold
│                                  │
│  - 1 source                      │  ← mono 14px Smoke
│  - 6 forms                       │
│  - ∞ outputs                     │
│                                  │
│  essay.md · CLEAN MARKDOWN       │  ← bottom Mono 10px Smoke
└─────────────────────────────────┘
   480×560px、Charred の地、上部の 24° の角の折りは Cinder
```

arrow の向きは逆：右の destination card から左の md の文字の方向へ（短い Terracotta の線 + 左を指す矢印の head）。ラベルは「html → md」に変える。

**鍵となる違い**（SHOT 05 と visual rhyme を作る）：
- destination が右、md が左（SHOT 05 と同じ）
- ただし arrow の向きは逆（visual: アーカイブしている/引き戻している）
- card は暗い地（視覚の対比で、これが source だと強調）

**[TYPE]**

- カードの中はすべて JetBrains Mono 14px
- markdown の構文の要素の配色：`#` の見出しは Terracotta、`>` の引用は italic Smoke、`**bold**` は Mica + bold、リストの dash は Smoke
- bottom mono 10px Smoke

**[ANIM]**

- 11.50-11.80s · 前のショットの card が退場（縮む → 右下へ, fade out）+ md の文字はそのまま
- 11.80-12.10s · arrow line が逆向きに伸びる（今回は右から左へ, 300ms expoOut）
- 12.10s · arrow head（左向き）が浮かぶ
- 12.20-12.40s · ラベル「html → md」が登場
- 12.40-13.10s · 新しい destination card が登場（SHOT 05 と同じ登場のロジック）
- 13.10-13.80s · markdown の中の 6 行が staggered で登場（各行 100ms の delay）
  - 特別な micro-detail：各行の登場で typewriter を模す——行の character-by-character の cascade reveal（観客に「これは markdown が『書き出される』過程だ」と感じさせる）
- 13.80-14.50s · hold

**[AUDIO]**

- BGM: L1+L2+L3 の layers を継続
- SFX: chime: capability 03 at 12.00s (-18dB)
- SFX: paper rustle (12.40s)
- SFX: 各行の登場でごく弱い keyboard click の ticker（-26dB each, 100ms apart）

**[CHROME]**

- A: `CAPABILITY · 03` に進み、3 つ目の dot が塗り
- B: ON
- C: 進捗の点 ● が「html→md」の位置へ滑る
- D: ON
- E: ON

**[ANTI-SLOP]**

- ✅ これは映像全体で唯一の「暗い地」のショット——意図的に視覚の対比を作り、観客に「これは source code だ」とわからせる。「また destination が来た」ではない
- ✅ markdown の中の syntax highlighting の色は cyber の配色（VS Code Dark+ のようなもの）ではなく、出版社の配色（Terracotta + Smoke + Mica）
- ✅ 「essay.md · CLEAN MARKDOWN」の下部の小さな印 → pause-and-look signature
- ✅ 逆向きの arrow は「U-turn の曲線」ではなく、直線 + 逆向きの矢印——構造の一貫性を保つ

**[WHY]**

このショットの本当の役目は「capability 03 を見せびらかす」ことではなく、**観客にこのパイプラインが双方向だと伝える**ことだ。

映像の 6 つの capability がすべて md から外へ放射するだけなら、観客は「md は出ていくだけ」と思う。3 つ目の capability で流れを逆にし、「md はすべての中枢だ」という世界観を打ち立てる。

だから capability の順を 02 (md→html) → 03 (html→md) → 04 (md→docx) にした——逆方向の capability をわざと 3 番目に挟み、「双方向の流れ」の認知の surprise を最大にする。

---

## SHOT 07 · "PUBLISHER GRADE · DOCX" (md → docx)

**[TIMECODE]** 14.50 — 17.50s (3.0s) `|` **FUNCTION** CAPABILITY 04。出版社の品位の docx。「md はプログラマーのためだけではない」という論点を打ち立てる。

**[VISUAL]**

明るい地に戻り、「md が左、destination が右」に戻る。

destination card のデザイン：**出版社級の docx の章の扉ページ**（情報密度は高いが、完全に控えめ）。

```
┌─────────────────────────────────┐
│                       ON MARKDOWN│  ← page header, right-aligned, Smoke italic mono 9px
│  CHAPTER · 01                    │  ← Terracotta mono 11px bold 0.22em
│                                  │
│  On Markdown                     │  ← Newsreader 700, 36px, Ink, lh 1.1
│  A short essay on source-of-truth│  ← Newsreader italic 14px, Smoke
│  thinking                        │
│                                  │
│  ━━━━━━━━━━━━━━━━━━━━━━━━━━━     │  ← Terracotta full-width rule 3px
│                                  │
│  ▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬       │  ← 10 lines of mica bar paragraphs
│  ▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬           │     (varied widths 76-95%)
│  ...                             │
│                                  │
│                — 1 —             │  ← page number, centered, mono 10px Smoke
└─────────────────────────────────┘
   480×580px, white card, Mica border, 24° corner fold
```

**特別な細部**：
- 右上の「page header」（書名の italic の灰色の mono）は本物の出版社の docx の細部の署名
- 「CHAPTER · 01」の接頭辞で観客は一目で「これは記事ではなく本の 1 ページだ」と気づく
- terracotta の full-width rule（細い線ではなく、3px の太い rule）は出版社の章の扉ページの看板
- 下部のページ番号「— 1 —」の前後のダッシュは Newsreader の em-dash で、hyphen ではない

**[TYPE]**

- page header: Newsreader italic 9px, Smoke, letter-spacing 0.14em
- CHAPTER · 01: JetBrains Mono Bold 11px, Terracotta, letter-spacing 0.22em
- main title: Newsreader 700, 36px, Ink, line-height 1.05
- subtitle: Newsreader italic 14px, Smoke
- terracotta rule: 3px thick, full card width
- bar paragraphs: Mica color #E6E1D6, height 6px
- page number: JetBrains Mono 10px, Smoke, letter-spacing 0.18em

**[ANIM]**

- 14.50-14.80s · 前のショットの card が退場 + md はそのまま
- 14.80-15.10s · arrow line が順方向に伸びる
- 15.10s · arrow head、ラベル「md → docx」が登場
- 15.30-16.10s · destination card 全体が登場
- 16.10-17.00s · 中の stagger：page header (delay 0) → CHAPTER の印 (delay 100ms) → title (delay 300ms) → subtitle (delay 500ms) → rule (delay 700ms) → 10 行の段落の cascade (delay 850ms + 60ms cascade) → page number (delay 1600ms)
- 17.00-17.50s · hold

**[AUDIO]**

- BGM: 継続。15.00s で BGM 全体を swell +2dB（クライマックスへ向かっていることの暗示）
- SFX: chime: capability 04 at 15.00s (-18dB)
- SFX: paper rustle (15.30s)

**[CHROME]**

- A: `CAPABILITY · 04`、4 つ目の dot が塗り
- B/C/D/E: ON

**[ANTI-SLOP]**

- ✅ 「これは本の中のページの mockup です」という説明の文字を書かない（組版自身に語らせる）
- ✅ bar paragraphs は黒ではなく Mica（#E6E1D6）のようなごく淡い灰——「これは組版のスタイルのプレビューで、本物の内容ではない」という誠実な合図
- ✅ pause-and-look signature：上部の right-aligned の page header の italic mono——観客の 99% は見ないが、1% のデザイナーは見て「ここは下調べをしている」とわかる
- ✅ このショットは 6 つの capability の中で色が最も濃い（Terracotta が page rule + chapter label + 右上の chrome counter を占める）——ちょうど物語の弧の中ほどで、「クライマックスへの build-up」の曲線に合う

**[WHY]**

CAPABILITY 04 は前後をつなぐ鍵のショットだ：
- 「md は web 用だけではない」と確認する——出版社級の docx を作れる
- 「印刷物」の視覚の文脈を打ち立て、SHOT 08（pdf）と SHOT 09（epub）に備える

観客はこのショットを見終えると、「md → 印刷物」という連なりへの ready ができている。続く 2 ショットの NEW のラベルに受け皿ができる。

---

## SHOT 08 · "★ NEW · PRINT" (md → pdf)

**[TIMECODE]** 17.50 — 20.50s (3.0s) `|` **FUNCTION** CAPABILITY 05。**NEW**。md → 出版級の PDF。最初の「アップグレード」の印が光る。

**[VISUAL]**

cross-dissolve で入る。このショットの視覚の強さは SHOT 05-07 より**はっきり高い**——「新しいもの」で、覚えてもらう必要があるから。

視覚の違い：
1. **NEW のラベル**：左上の capability counter の横に Terracotta の矩形の枠が光り、中に「★ NEW」の文字（JetBrains Mono Bold 13px, Terracotta, letter-spacing 0.22em、4px Terracotta border、6px×12px padding）
2. **destination は 1 枚のカードではなく、2 枚の PDF が扇形に開く**：A4 が後ろ（わずかに +5° の回転）、四六判（128×188mm、日本の単行本の定番の判型）が前（わずかに -3° の回転）で、「2 つの page-size のどちらにも対応」という視覚を作る
3. **各 PDF に「印刷のトンボ」（crop marks）がある**——四隅にそれぞれ L 字の小さな線、2px の太さ、Smoke の色——本物の印刷所の PDF の細部
4. arrow + label の配色をすべて Terracotta にし（Ink ではない）、全体の配色をより暖かく

**2 枚の PDF の内容**：

PDF A（A4、後ろ）：

```
┌──────────────────────────┐
│ ┌                      ┐ │  ← crop marks
│  A4 · 210×297mm           │  ← Mono Bold 10px Terracotta
│  ─── (Terracotta rule)    │
│  On Markdown              │  ← Newsreader 22px
│  ──────────────────       │
│  ▬▬▬▬▬▬▬▬▬▬▬             │  ← 7 lines mica bars
│  ▬▬▬▬▬▬▬▬▬▬▬▬            │
│  ...                      │
│                           │
│ └                      ┘ │  ← crop marks
└──────────────────────────┘
   360×460px, white card, +5° rotation
```

PDF B（四六判、前）：

```
┌────────────────────┐
│ ┌                ┐ │  ← crop marks
│  四六判 · 128×188mm │  ← Mono Bold 10px Terracotta
│  ───                │
│  On Markdown        │  ← Newsreader 19px
│  ──────────         │
│  ▬▬▬▬▬▬▬▬▬▬        │  ← 6 lines mica bars
│  ...                │
│ └                ┘ │
└────────────────────┘
   290×410px, white card, -3° rotation
```

**[TYPE]**

- NEW のラベル：Mono Bold 13px Terracotta, 0.22em letter-spacing, 1.5px Terracotta border
- arrow label「md → pdf」：Mono Bold 14px Terracotta, 0.14em
- PDF の spec のラベル (A4 · 210×297mm など)：Mono Bold 10px Terracotta, 0.2em
- PDF の中の chapter titles：Newsreader 600 weight, 19-22px, Ink

**[ANIM]**

- 17.50-17.80s · 前のショットの card が退場 + md はそのまま
- 17.70s · **NEW のラベルが光る**（特別な処理：scale 0.8 → 1.1 → 1.0 over 400ms with overshoot easing。同時にごく弱い terracotta の glow が短く pulse して消える）
- 17.80-18.10s · arrow + label が登場（今回は Terracotta の accent で「これは NEW」を強調）
- 18.20-18.60s · PDF B（前の 1 枚）が登場（400ms expoOut, scale 0.85 → 1 + 時計回りに -8° → -3°）
- 18.50-18.90s · PDF A（後ろの 1 枚）がすぐ続いて登場（400ms expoOut, scale 0.85 → 1 + 時計回りに 0° → +5°、stagger delay 300ms）
- 18.90-19.70s · 2 枚の PDF の中が cascade staggered で登場
- 19.70s · 4 つの crop marks（PDF B の）が順に現れる（80ms cascade、「印刷所の技」の細部の署名を与える）
- 19.70-20.50s · hold

**[AUDIO]**

- BGM: percussion pulse L4 が 18.00s に加わる (-32dB)（ごく弱い sub-kick の 4/4 のリズムを打ち立てる）
- **SFX: chime: NEW (05) at 17.70s（double chime + soft glow + reverb tail, -14dB）** ← 映像全体で最も重要な SFX cue の 1 つ
- SFX: paper rustle × 2（各 PDF の登場時、-22dB each）
- SFX: subtle "ink stamp" at 19.70s（crop marks が現れるとき, -22dB）

**[CHROME]**

- A: `CAPABILITY · 05`、5 つ目の dot が塗り
- A の横に NEW のラベルを新たに追加
- B: ON。このとき version chip の横のオレンジの点が同期して pulse（「v2.0 の新機能」を強調）
- C: 進捗の点 ● が「md→pdf」の位置へ滑り、この位置の文字の文字サイズを 0.5px 大きくして強調
- D: ON
- E: ON

**[ANTI-SLOP]**

- ✅ NEW のラベルは emoji でも sticker でもない——typographic mark（mono + 0.22em + ★ + border）
- ✅ 2 枚の PDF は「重ねただけ」の安っぽい stacking ではなく、fan + 回転（「開いて見る」という物理的な動作の暗示）
- ✅ crop marks は本物の印刷所の用語の視覚的な表現で、pause すると「あ、これは print-ready だ」とわかる
- ✅ 「NEW」を強調するために glow や particle を使わない——typography と SFX に自分で語らせる
- ✅ pause-and-look signature：PDF B の上部の「四六判 · 128×188mm」の和欧混植は、日本の書籍の判型への敬意

**[WHY]**

これは ACT II のクライマックスのショットの 1 つだ。2 つのことが同時に起きなければならない：
1. 観客が immediate に「これは新機能だ」と気づく
2. 視覚の細部で「これは数合わせの wkhtmltopdf の包装ではなく、本当に出版級だ」と示す

NEW のラベル + crop marks + 2 枚の PDF の fan + A4 / 四六判の完全な規格の説明——この 4 つで上の 2 つを一緒に達成する。

次のショットの epub は 2 つの NEW のショットの 2 つ目で、リズム感と感情の強さはこのショットよりもう一段上げる。

---
## SHOT 09 · "★ NEW · EBOOK" (md → epub)

**[TIMECODE]** 20.50 — 22.50s (2.0s) `|` **FUNCTION** CAPABILITY 06。**NEW**。md → 標準の EPUB3。2 つ目の新機能。最後の capability。

**[VISUAL]**

cross-dissolve で入る。このショットの長さは**前より短い**（3.0s ではなく 2.0s だけ）——「NEW + destination」の型はすでに打ち立てたので、2 回目は観客が一瞬でわかり、リズムを速められる。

destination card のデザイン：**Apple Books 風の EPUB の reader frame**（「この本はもうリーダーの中にある」という現実感を強調）。

```
   ╔════════════════════════════════════╗
   ║ ● ● ●                              ║  ← window chrome (Apple Books)
   ╠════════════════════════════════════╣
   ║                                    ║
   ║  ORANGE BOOK              ║  ← Mono Bold 10px Terracotta 0.22em
   ║                                    ║
   ║                                    ║
   ║  On                                ║  ← Newsreader 700, 30px, Ivory paper
   ║  Markdown                          ║     (on Charred bg)
   ║                                    ║
   ║  ───                               ║  ← Terracotta rule 40×2px
   ║                                    ║
   ║  an essay · author                   ║  ← italic 14px Smoke on Charred
   ║                                    ║
   ╠════════════════════════════════════╣
   ║ Apple Books · 1 of 24    EPUB 3   ║  ← Mono 10px Smoke 0.14em
   ╚════════════════════════════════════╝
   460×470px, ivory paper outer + Charred inner book cover area
   2px Ink border, 22px border-radius (modern app frame)
```

**鍵となる視覚の違い**：
- 全体の frame は「macOS のアプリのウィンドウ」の感じ（3 つの丸 + 角丸 22px）
- 中央は「開いた電子書籍」の cover area（Charred の地 + 出版社の品位の typography）
- 下部は「Apple Books · 1 of 24」の reader chrome
- card 全体で「Apple Books でこの本を読んでいる」という現実感を与える

**[TYPE]**

- ORANGE BOOK：Mono Bold 10px, Terracotta, 0.22em
- book title (On Markdown)：Newsreader 700, 30px, Ivory (on Charred bg), line-height 1.0
- terracotta rule：40×2px
- author italic：Noto Serif JP italic 14px, Smoke
- Apple Books chrome：Mono 10px, Smoke, 0.14em

**[ANIM]**

- 20.50-20.80s · 前のショットの PDF が退場 + md はそのまま
- 20.70s · NEW のラベルは**光ったまま**（今回はポップし直さない。SHOT 08 で打ち立て済みなので、「★ NEW」をそのまま表示すればよい）
- 20.80-21.10s · arrow + label「md → epub」が登場（Terracotta の accent、SHOT 08 と同じ）
- 21.20-21.80s · EPUB の destination card 全体が登場（600ms expoOut, scale 0.88 → 1）
- 21.30-22.00s · 中の staggered：window chrome dots (delay 0) → 上部の brand label (delay 200ms) → book title 「On」(delay 400ms) → 「Markdown」(delay 480ms) → rule (delay 700ms) → author italic (delay 850ms) → bottom chrome (delay 1000ms)
- 22.00-22.50s · hold + ACT III への transition の準備

**[AUDIO]**

- BGM: percussion は継続、ただし 22.00s で BGM 全体を swell +3dB（SHOT 10 の convergence への build-up）
- **SFX: chime: NEW (06) at 20.70s（double chime + soft glow、SHOT 08 より半音高い, -14dB）**——半音の差で 2 つの NEW のショットに musical relationship を作る
- SFX: window chrome の subtle "click" at 21.20s（macOS のウィンドウが現れる感じ, -24dB）
- SFX: page turn rustle at 21.40s

**[CHROME]**

- A: `CAPABILITY · 06`、6 つ目の dot が塗り（**すべて塗り — 6/6**）
- A の横の NEW のラベルは継続
- B: version chip のオレンジの点の pulse を強める（amplitude × 1.5）
- C: 進捗の点 ● が右端の「md→epub」の位置に着く
- D: ON
- E: ON

**[ANTI-SLOP]**

- ✅ Kindle や Apple Books の本物の logo は描かない（IP のリスクを避ける）。macOS のウィンドウの chrome で「リーダー」を暗示すれば足りる
- ✅ e-ink の灰色のフィルターは使わない（Kindle slop を避ける）
- ✅ 「Apple Books · 1 of 24」の chrome は本物の出版のデータの感じ（24 章、第 1 章）
- ✅ pause-and-look signature：書名「On / Markdown」の**改行**——Newsreader の 30px の大きな文字サイズでの改行の設計で、Penguin Classics の表紙の組版へのオマージュ

**[WHY]**

このショットは ACT II の締めくくりだ。2 つのことを果たさなければならない：
1. 6 つの capability をすべて見せ終える（counter が 6/6 で塗り）
2. 感情が ACT III のクライマックスへ build-up を始める

ショットの長さを 3.0 → 2.0s にしたのは意図的だ——リズムが加速し、観客は「頂点に近づいている」と感じる。

---

## SHOT 10 · "THE CONVERGENCE"

**[TIMECODE]** 22.50 — 24.00s (1.5s) `|` **FUNCTION** ACT II → ACT III の転換。すべての要素が元の場所へ。slogan の準備。

**[VISUAL]**

22.50s：それまでの destination card はすべて退場済み。Chrome A/C が fade out を始める（capability counter は 6/6 で完了、役目を果たした）。

画面中央で、md の文字が左の位置（x=480）から真ん中（x=960）へ滑って戻り、同時にサイズが 220px → 300px。

md のまわりに 6 つの capability label（any→md / md→html / html→md / md→docx / md→pdf / md→epub）が遠く（円周 r=380px）から 1 つずつ浮かび、md の文字を円形に囲む。60° ごとに 1 つ、時計回りの順に並ぶ（上の「any→md」から始まる）。これらの label は Mono Bold 14px Smoke（非 active）+ Terracotta（actually new）の mix。

全体の効果：**md の文字が太陽で、6 つの capability が惑星。**

ただしこのショットで観客を長くとどめる必要はない——これは転換のショットだ。

23.50-24.00s：6 つの capability label がゆっくり fade out（各 200ms、inverse cascade）。md の文字は中央にとどまり、180px に縮んで slogan に場所を譲る準備をする。

**[TYPE]**

- 6 つの capability label：JetBrains Mono Bold 14px, letter-spacing 0.16em
  - 最初の 4 つ（any→md / md→html / html→md / md→docx）：Smoke
  - 最後の 2 つ（md→pdf / md→epub）：Terracotta

**[ANIM]**

- 22.50-22.80s · 前のショットの EPUB の card が退場、Chrome A/C を fade out（300ms linear）
- 22.50-23.00s · md の文字が中央へ戻る + 拡大（500ms expoOut）
- 22.80-23.40s · 6 つの capability label が md のまわりに浮かぶ（各 60° の位置、r=380px、stagger 80ms each、fade-in 300ms + 外向きのわずかな slide 20px）
- 23.40-23.80s · hold（6 つの label が md のまわりに settle）
- 23.80-24.00s · 6 つの label を同時に fade out（200ms linear）、md の文字を 180px に縮小（200ms expoOut）

**[AUDIO]**

- BGM: 23.00s で all-layer の swell が始まる（L1+L2+L3+L4 → +4dB）
- BGM: 23.50s で percussion が 1 拍だけ短く止まる（sudden silence の緊張を与える）
- SFX: 6 つの capability label の登場時にごく弱い「click」（-30dB each, staggered）
- SFX: 23.50s から ascending sweep（24.00s へ build-up）

**[CHROME]**

- A: 22.50s に fade out（counter は 6/6、役目を果たした）
- B: ON。ただし ACT III への転換の準備を始める（位置は変えず、中の spacing をわずかに tighten）
- C: 22.50s に fade out
- D: ON
- E: ON

**[ANTI-SLOP]**

- ✅ 6 つの capability label は「md のまわりを 1 周回る」のではない（「惑星の spinner」の cyber slop を避ける）。「固定の位置に settle してから一緒に fade」（より控えめ）
- ✅ Chrome A/C は役目を果たしたあと品よく退場する（「ずっと画面にいる」のではない）。これは「次の幕に場所を譲る」良い習慣
- ✅ pause-and-look signature：23.40s に 6 つの label が同時に画面にあり、時計回りに読める。これはこの映像で唯一の「全 capability の全景」の 1 フレーム——観客がここで止めれば 6 本のパイプラインをすべて見られる——marketing のスクリーンショットに最適な frame

**[WHY]**

これは橋だ。

ACT II は 22.50s で終わる（NEW (06) を終えたところ）が、slogan は 24.00s まで登場できない——この間の 1.5s は「空白の待ち」にしてはならず、narrative motion が必要だ。

「convergence」の概念：6 本のパイプラインを終えたあと、すべての capability が md という源へ戻る。これこそがこの映像の物語全体の essence だ——**すべての流れは、最後に源へ戻る**。

次のショットで、slogan に場所を譲る。md の文字は 180px に縮み、slogan の「ブランドの印章」になる準備をする。

---

## SHOT 11 · "ONE SOURCE."

**[TIMECODE]** 24.00 — 26.50s (2.5s) `|` **FUNCTION** ACT III の peak の前半。slogan の上の行が登場。感情の climax。

**[VISUAL]**

md の文字はすでに 180px に縮み、画面中央（y=540）にとどまっている。

24.00s：md の文字は**さらに画面の top-left へ滑り**、(x=128, y=88) で 56px に縮む——左上に固定された「ブランドの印章」になる。これはブランドが定位置に戻ることだ。

24.20s：画面の中央やや上（y=460）に hero の slogan の上の行が浮かび始める：

```
ONE SOURCE.
```

書体：Newsreader 700、**168px**、letter-spacing -0.03em、line-height 0.95、Ink #1A1A1A
位置：水平中央（x=960）、y=460（character baseline）

登場の仕方：**staggered letter reveal**——10 文字（O-N-E-space-S-O-U-R-C-E-.）が 30ms の stagger で順に登場し、各文字が fade + 12px の y の slide-down + scale 0.92 → 1.0（260ms expoOut each）。

26.00s：slogan の下 30px に短い Terracotta の rule（320×3px）が現れ、中央から両端へ伸びる（300ms expoOut）。

26.50s：次のショットへ。

**[TYPE]**

- ONE SOURCE.：Newsreader 700, 168px, Ink, letter-spacing -0.03em, line-height 0.95
- terracotta rule: 320×3px, centered, accent

**[ANIM]**

- 24.00-24.30s · md の文字が top-left へ滑る（300ms expoOut、size 180 → 56）
- 24.20s · ONE SOURCE. の最初の文字 'O' が登場（260ms expoOut）
- 24.23s · 'N' が登場
- 24.26s · 'E' が登場
- 24.29s · space（見た目はないが、layout の場所を取る）
- 24.32s · 'S'
- 24.35s · 'O'
- 24.38s · 'U'
- 24.41s · 'R'
- 24.44s · 'C'
- 24.47s · 'E'
- 24.50s · '.'（句点）
- 24.20-25.00s · ONE SOURCE. 全体が完成（10 文字 × 30ms の stagger + 各 260ms = total ~560ms）
- 25.00-26.00s · hold（観客に「ONE SOURCE.」を読ませる）
- 26.00-26.30s · Terracotta の rule が現れる（300ms expoOut from 0 → 320px）
- 26.30-26.50s · hold

**[AUDIO]**

- BGM: 22.00s に始まった swell が 24.50s で peak に達する（最大 -6dB）
- BGM: 弦の全体が入る（L5）、cello + violin + viola の 3 層を重ねる
- **SFX: impact (slogan ONE) at 24.20s — deep bass impact + short reverb tail (-8dB)** ← これがこの映像で最も強い SFX cue
- SFX: ごく軽い pen-on-paper の stroke at 26.00s（rule が現れるとき, -22dB）

**[CHROME]**

- A: OFF (退場済み)
- B: ON。ただし**重要な変化**：このとき version chip が新しい形に cross-dissolve する——右上の同じ位置だが、chip のサイズを少し大きく、文字サイズ 18px（以前は 16px）で、より目立たせる。同時に Terracotta の dot の pulse の amplitude × 2（「v2.0 のアップグレードの瞬間」を強調）
- C: OFF (退場済み)
- D: ON
- E: ON

**新しい chrome**：
- md の文字（top-left、56px、Newsreader 600 + Terracotta dot）が正式に corner に収まり、ブランドの印章になる

**[ANTI-SLOP]**

- ✅ slogan は「単語ごとの fade-in」（安っぽい）ではなく、letter-by-letter の stagger（映画級）
- ✅ 1 文字の stagger の時間 30ms は計算済み——cascade が見えるには十分で、リズムを遅くしない（60ms だと遅く見える）
- ✅ 文字サイズ 168px は layout で検証済み——これ以上大きいと SIX FORMS.（SHOT 12）とぶつかり、小さいと迫力が足りない
- ✅ pause-and-look signature：「ONE SOURCE.」の末尾の「.」は Terracotta（Ink ではない）で、hero の md の文字の Terracotta の dot と呼応する——最初と最後のブランドの署名がそろう

**[WHY]**

これは emotional climax の前半だ。

「ONE SOURCE.」はこの映像の thesis だ。観客が映像全体を見てひとことだけ覚えているなら、この 1 文だ。

この瞬間に md の文字を top-left へ退かせるのは戦略的だ——slogan が主役で、md はブランドの印章。両者は主役を奪い合わない。

次のショットで、SIX FORMS. が落ちてきて、thesis が完成する。

---

## SHOT 12 · "SIX FORMS."

**[TIMECODE]** 26.50 — 29.00s (2.5s) `|` **FUNCTION** ACT III の peak の後半。slogan の下の行 + capability map の完全な提示。映像全体の emotional resolution。

**[VISUAL]**

26.50s：ONE SOURCE. はまだ画面上部の位置（y=460）にある。

画面の下半分（y=720）に hero の slogan の下の行が登場し始める：

```
SIX FORMS.
```

書体：Newsreader 700、168px、letter-spacing -0.03em、line-height 0.95、**Terracotta #C2410C**
位置：水平中央（x=960）、y=720（character baseline）

登場の仕方：SHOT 11 の鏡像——staggered letter reveal、9 文字 + . 1 つ（計 10）、各 30ms の stagger（climax なのでより遅い stagger）。

登場の細部：各文字は fade + 12px の y の **slide-up**（SHOT 11 の slide-down ではなく、向きを対称に）+ scale 0.92 → 1.0（260ms expoOut each）。

27.20s：SIX FORMS. が完成し、slogan の 2 行の typography が完全になる。

27.20-27.80s：SIX FORMS. の下 30px に、6 つの capability pills が順に登場：

```
[any→md] [md→html] [html→md] [md→docx] [md→pdf ★NEW] [md→epub ★NEW]
```

各 pill：
- 書体：JetBrains Mono Bold 14px、letter-spacing 0.16em
- 大きさ：10px×18px padding、1.5px border
- 最初の 4 つ：Ink text + Ink border + transparent background
- 最後の 2 つ（NEW）：Terracotta text + Terracotta border + Mist (#FFF7F0) background + 右上の -8/-10px に Terra Hot の「NEW」の mini badge

各 pill の間隔は 14px。組全体を水平中央（x=960）、y=820 に。

登場：左から右へ staggered、各 80ms の delay、fade-in + 4px の y の slide-up (300ms expoOut)。

27.80-28.30s：副題の行が登場（y=890）：

```
md はソースコード、ほかのすべては生成物。
```

書体：Noto Serif JP italic 26px、Ink、letter-spacing 0.04em
水平中央。

登場：fade-in + 8px の y の slide-up (400ms expoOut)。

28.30-29.00s：全体を hold。これがこの映像で最も静的な 1 フレーム——すべての要素がそろい、観客に「読み終えて」もらう。

**[TYPE]**

- SIX FORMS.：Newsreader 700, 168px, Terracotta, letter-spacing -0.03em, line-height 0.95
- pills：JetBrains Mono Bold 14px, letter-spacing 0.16em, 1.5px border
- 副題：Noto Serif JP italic 26px, Ink, letter-spacing 0.04em

**[ANIM]**

- 26.50-27.20s · SIX FORMS. の文字の stagger（SHOT 11 の鏡像）
- 27.20-27.30s · short hold
- 27.30-27.80s · 6 pills の cascade（各 80ms の stagger × 6 = 480ms total + 各 pill の duration 300ms）
- 27.80-28.30s · 副題が登場（400ms）
- 28.30-29.00s · 全体を hold

**[AUDIO]**

- BGM: 26.50s の peak の swell が続き、27.20s で映像全体で最も大きくなる（-4dB）
- BGM: 27.20s 以降、BGM は sustain に入る（それ以上強めないが、peak intensity を保つ）
- **SFX: impact (slogan SIX) at 26.50s — deep bass impact、ONE のショットの impact より半音重い (-7dB)**
- SFX: 6 つの pills の登場時に staggered な metallic clicks（各 -24dB, 50ms）
- SFX: 27.80s にごく軽い pen flourish（副題の登場）

**[CHROME]**

- B: ON、version chip を継続
- D: ON、watermark を継続
- E: ON
- md の印章 (top-left): ON

**[ANTI-SLOP]**

- ✅ ONE SOURCE. は Ink、SIX FORMS. は Terracotta——それぞれ「源」と「生成物」を表す色の対比で、装飾の色ではない
- ✅ 6 pills のうち NEW の 2 つの background は #FFF7F0（ごく淡い mist tint）で、「オレンジの塗り」ではない——控えめ
- ✅ NEW の mini badge は pill の右上 -8/-10px の突き出た位置だが、文字サイズは 9px だけ——細部の署名の標準の位置
- ✅ 副題は日本語の読点「、」と句点「。」を使う——日本語の組版への敬意
- ✅ このフレーム（28.30s）はこの映像の「marketing 用の最も完全な 1 フレーム」——thumbnail / X のポスター / ブログのアイキャッチとしてスクリーンショットでき、すべての情報が 1 フレームにある：slogan + 6 capability + 副題 + ブランドの印章 + version

**[WHY]**

これは resolution のショットだ。

SHOT 11 が thesis（ONE SOURCE.）なら、SHOT 12 は antithesis + synthesis（SIX FORMS. に完全な capability map を加えたもの）だ。

観客はこのフレームの 27.50s に、弦の peak を聞きながら、視覚的には typography に fully absorbed されているべきだ——これがこの映像で最も価値のある 5 秒だ。

次のショットは締めくくりで、弦を decay させ、md の印章をひとりで輝かせる。

---

## SHOT 13 · "SIGN-OFF"

**[TIMECODE]** 29.00 — 30.00s (1.0s) `|` **FUNCTION** 結末。slogan の要素をすべて退場させ、md の印章だけをひとりで輝かせる。ブランドの印。

**[VISUAL]**

29.00s：SIX FORMS. + 6 pills + 副題が hold-in-place を始める。

29.20-29.60s：ONE SOURCE. + SIX FORMS. + 6 pills + 副題をゆっくり fade out（各 400ms linear、**stagger しない**、同期してフェードアウト——「画面が沈殿していく」感覚を作る）。

29.40s：top-left の md の印章の文字が 56px から 88px へゆっくり拡大し、同時に位置が (128, 88) から画面中央 (960, 540) へ滑る——これが md の「最後の帰還」だ。

29.40-29.80s：md の文字が画面中央に settle、size 88px、color Ink + Terracotta dot。

29.80-30.00s：md の文字の下 30px に短い Terracotta の rule（120×2px、SHOT 03 より短く、より精緻）が現れ、0 から伸びる。

30.00s：すべての要素がそろう。最後のフレームは：

```
                                                                  ● MD-HTML · v2.0
                                                                                              (top-right chrome)


                                            md.                   ← Newsreader 600, 88px, Ink + Terracotta dot
                                          ───                     ← Terracotta rule, 120×2px

                                                                                CREATED BY NOP-DESIGN
                                                                                              (bottom-right watermark)
```

画面全体の要素は 4 つだけ：md の印章、accent rule、top-right の chrome、bottom-right の watermark。ほかはすべて空。

**[TYPE]**

- md.：Newsreader 600, 88px, Ink + Terracotta dot
- accent rule: 120×2px Terracotta

**[ANIM]**

- 29.00-29.20s · 前のショットを hold（観客に完全に吸収させる）
- 29.20-29.60s · ONE SOURCE. + SIX FORMS. + 6 pills + 副題を同期して fade out（400ms linear、同期）
- 29.40-29.80s · md の印章を拡大 + 中央へ滑らせる（400ms expoOut, size 56 → 88, position (128,88) → (960,540)）
- 29.80-30.00s · accent rule が伸びる（200ms expoOut, 0 → 120px）
- 30.00s · final hold（loop するなら 00.00s へ loop）

**[AUDIO]**

- BGM: 29.00s から decay して L6 に入る（すべての layers が弱まる）
- BGM: 29.40s に弦が fade し、piano + reverb tail が残る
- BGM: 30.00s、すべてが silence + room tone に戻る
- **SFX: final stamp / sign-off at 29.40s（ink stamp + soft reverb, -14dB）**——md が中央に落ちるとき
- SFX: ごく軽い paper rustle at 29.80s（accent rule の登場）

**[CHROME]**

- B: ON、継続
- D: ON、継続
- E: ON、継続
- ほかはすべて OFF

**[ANTI-SLOP]**

- ✅ 「Thank you」「Made with love」のような sign-off の文字は使わない（安っぽい）
- ✅ logo の大きな拡大は使わない（必要ない）
- ✅ md の印章はこの映像の物語全体の本当の主役で、最後にひとりで画面中央に残すのが resolution の最も簡潔な形
- ✅ pause-and-look signature：最後のフレームの md. は 88px の Newsreader で、Terracotta の dot が画面全体の視覚の焦点——観客の目は自然にこの dot にとどまり、次に下の accent rule、そして top-right の version chip へ行く。この「視線の動線」が visual hierarchy の設計の成功だ
- ✅ 最後の 0.2s の silence が画面に breathing room を残す

**[WHY]**

映像全体は空白のページで始まり、md の印章 + ひとさじのテラコッタオレンジで終わる。

これは最初と最後の呼応（visual rhyme）だ：
- 0.0s：blank ivory page（空）
- 30.0s：ivory page + md（満）

観客は「空」から「満」へ歩くが、「満」は実は `md.` の文字 1 つだけ——これが「source-of-truth」の視覚の宣言だ：**すべては 1 つの簡素な md から始まる。**

映像全体で観客に 1 フレームだけ覚えてもらうなら、このフレームであってほしい。

---

# Part V · Production Manifest

## 5.1 書体の一覧 + 読み込み方

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,wght@0,300;0,400;0,500;0,600;0,700;1,400;1,500&family=JetBrains+Mono:wght@400;500;700&family=Noto+Serif+JP:wght@400;500;700;900&display=swap" rel="stylesheet">
```

**実測の読み込み時間**：CDN の状態によって約 800-1500ms。`document.fonts.ready` が returns true になるまで待ってから Stage のタイマーを起動する（Stage で実装済み）。

## 5.2 パレットの CSS 変数

```css
:root {
  --paper:       #FAFAF6;
  --mist:        #F2EDE4;
  --mica:        #E6E1D6;
  --smoke:       #6B6B6B;
  --cinder:      #3D3530;
  --ink:         #1A1A1A;
  --charred:     #2A2620;
  --terracotta:  #C2410C;
  --terra-hot:   #E55D21;
  --terra-deep:  #8B2D08;
}
```

## 5.3 BGM の出どころの選び方

**第一候補**：AI の音楽生成サービスで 30 秒の cinematic minimal piece を自分で生成する（利用規約で商用利用と再配布の権利を確認すること）。prompt のキーワード：

```
minimal cinematic piano, slow tempo 60bpm, single piano notes,
sparse arpeggio, low cello drone, subtle sub-kick percussion,
swelling strings at climax, decay to silence,
in the style of Max Richter on the nature of daylight,
no vocals, 30 seconds duration, ivory paper mood
```

**次の候補**：ロイヤリティフリーの音源ライブラリで探す（"minimal cinematic"、"cinematic"、"Jóhann Jóhannsson style" などで検索）。ライセンスの範囲は必ず確認する。

**最低基準**：BGM は 30 秒の長さ、44.1kHz のサンプリングレート、aim for -16 LUFS integrated loudness。

## 5.4 SFX の出どころ

**第一候補**：ユーザーが用意した効果音（`assets/audio/sfx/<category>/*.mp3` に置く。nop-design は音源を同梱しない。`assets/audio/README.md` を参照）。下の表はイベントごとに選ぶ参考：

```
イベント                       推奨の SFX ファイル
─────────────────────────────────────────────────────
keyboard clicks            sfx/ui/keyboard-click-*.mp3
cursor blink               sfx/ui/tick-soft.mp3
md morph swell             sfx/cinematic/whoosh-bloom.mp3
file card whoosh           sfx/cinematic/whoosh-short-*.mp3
absorb / ink drop          sfx/foley/ink-drop.mp3
paper rustle               sfx/foley/paper-turn.mp3
chime capability           sfx/melodic/chime-single-*.mp3
chime NEW (double)         sfx/melodic/chime-double-warm.mp3
build sweep                sfx/cinematic/ascending-sweep.mp3
impact (slogan)            sfx/cinematic/deep-impact-*.mp3
pen flourish               sfx/foley/pen-stroke.mp3
final stamp                sfx/foley/ink-stamp.mp3
```

## 5.5 スクリーンショットでの検証の計画

HTML を実装したら、以下の鍵となるフレームを必ず検証する（Playwright + `?t=NN` の URL パラメータを使う）：

```
t=0.5    ← SHOT 01 mid: blank ivory page (paper texture が出しゃばらないかを確認)
t=2.5    ← SHOT 02 mid: typing in progress (cursor blink + JetBrains Mono を確認)
t=3.8    ← SHOT 03 mid: md morphing (ghost residual + scale curve を確認)
t=5.0    ← SHOT 03 end: hero md settled (480px + Terracotta dot を確認)
t=7.0    ← SHOT 04 mid: cards in flight (放物線 + card の内容が本当に読めるかを確認)
t=8.4    ← SHOT 04 tagline (「すべて → md」の日本語の italic を確認)
t=10.5   ← SHOT 05 mid: html card complete (essay の内容が読めるかを確認)
t=13.5   ← SHOT 06 mid: md source visible (syntax highlighting を確認)
t=16.5   ← SHOT 07 mid: docx page complete (chapter title + page number を確認)
t=19.0   ← SHOT 08 mid: PDFs fanned out (crop marks が見えるかを確認)
t=21.5   ← SHOT 09 mid: EPUB frame complete (Apple Books chrome を確認)
t=23.4   ← SHOT 10 mid: 6 capability orbit (capability の全景がそろうかを確認)
t=25.0   ← SHOT 11 mid: ONE SOURCE. complete (字間 + Terracotta period を確認)
t=27.5   ← SHOT 12 mid: SIX FORMS. + pills (slogan の 2 行がそろうかを確認)
t=28.5   ← SHOT 12 marketing frame (全体が marketing-ready な 1 フレームかを確認)
t=29.9   ← SHOT 13 final hold (md の印章 + accent rule を確認)
```

どのフレームも満たすこと：
- 1920×1080 の canvas からはみ出す要素がない
- 字間、行の高さが visually correct
- 反 AI slop の checklist を通過
- 鍵となる typography の細部（Terracotta dot、page number の em-dash、chapter title の small caps など）が識別できる

## 5.6 収録のパラメータ

```bash
node scripts/render-video.js \
  --file file:///path/to/v5-six-forms.html \
  --duration 30 \
  --fps 25 \
  --width 1920 \
  --height 1080 \
  --out v5-final-silent.mp4
```

**鍵となる codec のパラメータ**：
- video codec: libx264
- pixel format: yuv420p (互換性)
- bitrate: 12 Mbps (high quality、30s のファイルで約 45MB)
- profile: high
- preset: slow (quality > speed)

**後からのフレーム補間**（任意、60fps のなめらかな版）：

```bash
bash scripts/convert-formats.sh v5-final-silent.mp4 --fps 60
```

## 5.7 音声のミックス

```bash
# Step 1: BGM を加える（音源は自分で用意したものを渡す）
bash scripts/add-music.sh v5-final-silent.mp4 \
  --music=assets/audio/bgm-cinematic-minimal.mp3 \
  --out=v5-with-bgm.mp4

# Step 2: SFX cues を加える (Part II.6 の SFX の辞書に従って cue ごとに加える)
# ffmpeg の -filter_complex amix で複数系統をミックス
ffmpeg -i v5-with-bgm.mp4 \
  -i assets/audio/sfx/ui/keyboard-click-1.mp3 \
  -i assets/audio/sfx/ui/keyboard-click-2.mp3 \
  ... \
  -filter_complex "[1]adelay=500|500[s1];[2]adelay=550|550[s2];...;[0][s1][s2]...amix=inputs=N:duration=longest:dropout_transition=0[out]" \
  -map 0:v -map "[out]" \
  -c:v copy -c:a aac -b:a 192k \
  v5-final.mp4

# Step 3: audio stream を検証
ffprobe -i v5-final.mp4 -show_streams -select_streams a 2>&1 | grep -E "(codec_type|sample_rate|channels|duration)"
```

**期待される出力**：
- audio codec: aac
- sample rate: 44100Hz or 48000Hz
- channels: 2 (stereo)
- duration: 30.0s

## 5.8 納品物の一覧

```
v5-final.mp4              メインの納品（30s, 1920×1080, 25fps, with audio, ~50MB）
v5-final-60fps.mp4        高フレームレート版（60fps の補間, ~80MB, X / YouTube 用）
v5-final.gif              SNS 版（30s, palette の最適化, < 8MB, ブログへの埋め込み用）
v5-final-silent.mp4       無音版（予備。後から音声を付け直す/BGM を替えるのに便利）
v5-poster.png             ポスター版（t=28.5s のフレームを切り出し、X のカード / ブログのアイキャッチ用）
v5-director-notes.md      この文書（演出ノート）
v5-six-forms.html         ソースファイル（HTML のアニメーション）
v5-shot-list.csv          shot のタイムコード + 鍵となるパラメータの対照表（pause での検証用）
```

## 5.9 全工程の時間の見積もり

| ステップ | 見込みの所要時間 |
|-----|----------|
| Director's notes の執筆 | 完了 |
| HTML のアニメーションの実装 | 4-6 時間 |
| 鍵となるフレームのスクリーンショット + 視覚の検証 | 1 時間 |
| 無音の MP4 の収録 | 5-10 分（Playwright の起動を含む） |
| BGM の生成 / 選定 | 30 分 |
| SFX の cue 付け + ミックス | 2-3 時間 |
| GIF の派生 | 5 分 |
| ポスターのスクリーンショット + 命名 | 10 分 |
| 最終の納品 + git へのコミット | 10 分 |
| **合計** | **8-11 時間** |

---

# 付録 · この映像の first principle

監督としてこの映像のひとことだけを残せるなら、それは：

> **「源」についての typographic film で、主役は `md.` の文字 1 つ。**

ほかのすべてのデザインの決定——パレット、書体、リズム、SFX、chrome、anti-slop checklist——はこのひとことから導かれている。

ある具体的な決定がこのひとことまで trace できないなら、それはやらない。

---

*Director's notes — end of document*
*Next: ユーザーの review を通ったら、HTML の実装の段階に入る*
