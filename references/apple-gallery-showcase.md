# Apple Gallery Showcase · ギャラリーの展示ウォールのアニメーションスタイル

> 着想の出どころ：Claude Design 公式サイトの hero 動画 + Apple 製品ページの「作品ウォール」式の陳列
> 実戦での出どころ：nop-design 発表 hero v5
> 向いている場面：**製品発表の hero アニメーション、スキルの能力のデモ、ポートフォリオの展示**——「高品質な成果物を何点も」同時に陳列し、観る人の注意を導く必要がある場面すべて

---

## 使うかどうかの判断：いつこのスタイルを使うか

**向いている**：
- 本物の成果物 10 点以上（PPT、アプリ、Web ページ、インフォグラフィック）を同じ画面に並べたい
- 観る人が専門家（開発者、デザイナー、プロダクトマネージャー）で、「質感」に敏感
- 伝えたい雰囲気が「抑制、展覧会的、上質、空間の広がり」
- 焦点と全体を同時に見せる必要がある（細部を見せつつ全体を失わない）

**向いていない**：
- 単一製品への集中（frontend-design の製品 hero テンプレートを使う）
- 感情に訴える/物語性の強いアニメーション（タイムラインの物語テンプレートを使う）
- 小さな画面 / 縦画面（傾いた視点は小さな画面ではぼやける）

---

## 核となるビジュアルの Token

```css
:root {
  /* 明るいギャラリーのパレット */
  --bg:         #F5F5F7;   /* メインのキャンバスの地 — Apple 公式サイトのグレー */
  --bg-warm:    #FAF9F5;   /* 暖かいオフホワイトの変種 */
  --ink:        #1D1D1F;   /* メインの文字色 */
  --ink-80:     #3A3A3D;
  --ink-60:     #545458;
  --muted:      #86868B;   /* 二次的な文字 */
  --dim:        #C7C7CC;
  --hairline:   #E5E5EA;   /* カードの 1px の枠線 */
  --accent:     #D97757;   /* テラコッタのオレンジ — Claude brand */
  --accent-deep:#B85D3D;

  --serif-ja: "Noto Serif JP", "Hiragino Mincho ProN", Georgia, serif;
  --serif-en: "Source Serif 4", "Tiempos Headline", Georgia, serif;
  --sans:     "Inter", -apple-system, "Hiragino Sans", system-ui;
  --mono:     "JetBrains Mono", "SF Mono", ui-monospace;
}
```

> この配色は nop-design 自身のプロモーション映像のためのブランドの選択（Claude のエコシステムに寄せた）で、**既定値ではない**。このギャラリーの手法を別の題材に使うときは、色を題材から導き直す——暖かいオフホワイト＋テラコッタ色は、まさに 2026 年の AI の既定の外観の筆頭。

**重要な原則**：
1. **真っ黒の地は決して使わない**。黒い地は作品を映画のように見せ、「採用できる仕事の成果」には見せない
2. **テラコッタのオレンジが唯一の色相の accent**。それ以外はすべてグレースケール + 白
3. **4 つの書体のスタック**（欧文セリフ+和文セリフ+サンセリフ+等幅）で、「インターネット製品」ではなく「出版物」の雰囲気を作る

---

## 核となるレイアウトのパターン

### 1. 浮かぶカード（このスタイル全体の基本単位）

```css
.gallery-card {
  background: #FFFFFF;
  border-radius: 14px;
  padding: 6px;                          /* 内側の余白は「額装の台紙」 */
  border: 1px solid var(--hairline);
  box-shadow:
    0 20px 60px -20px rgba(29, 29, 31, 0.12),   /* 主な影。柔らかく長い */
    0 6px 18px -6px rgba(29, 29, 31, 0.06);     /* 2 層目の近い光で浮遊感を出す */
  aspect-ratio: 16 / 9;                  /* slide の比率を統一 */
  overflow: hidden;
}
.gallery-card img {
  width: 100%; height: 100%;
  object-fit: cover;
  border-radius: 9px;                    /* カードの角丸より少し小さく、視覚的に入れ子にする */
}
```

**悪い例**：端までぴったり並べたタイル（padding も border も shadow もない）にしない——それはインフォグラフィックの密度の表現で、展覧会ではない。

### 2. 3D に傾いた作品ウォール

```css
.gallery-viewport {
  position: absolute; inset: 0;
  overflow: hidden;
  perspective: 2400px;                   /* やや深めの透視で、傾きを大げさにしない */
  perspective-origin: 50% 45%;
}
.gallery-canvas {
  width: 4320px;                         /* キャンバス = ビューポートの 2.25 倍 */
  height: 2520px;                        /* pan する余地を残す */
  transform-origin: center center;
  transform: perspective(2400px)
             rotateX(14deg)              /* 後ろに倒す */
             rotateY(-10deg)             /* 左に回す */
             rotateZ(-2deg);             /* わずかに傾け、整いすぎを崩す */
  display: grid;
  grid-template-columns: repeat(8, 1fr);
  gap: 40px;
  padding: 60px;
}
```

**パラメーターのスイートスポット**：
- rotateX: 10〜15deg（それ以上はパーティーの VIP 背景パネルのようになる）
- rotateY: ±8〜12deg（左右の対称感）
- rotateZ: ±2〜3deg（「機械が並べたのではない」という人の手の感じ）
- perspective: 2000〜2800px（2000 未満は魚眼になり、3000 を超えると正投影に近づく）

### 3. 2×2 の四隅からの集合（選択の場面）

```css
.grid22 {
  display: grid;
  grid-template-columns: repeat(2, 800px);
  gap: 56px 64px;
  align-items: start;
}
```

各カードは対応する隅（tl/tr/bl/br）から中央へスライドイン + fade in する。対応する `cornerEntry` のベクトル：

```js
const cornerEntry = {
  tl: { dx: -700, dy: -500 },
  tr: { dx:  700, dy: -500 },
  bl: { dx: -700, dy:  500 },
  br: { dx:  700, dy:  500 },
};
```

---

## 5 つの核となるアニメーションのパターン

### パターン A · 四隅からの集合（0.8〜1.2s）

4 つの要素がビューポートの四隅からスライドインし、同時に 0.85→1.0 に拡大、ease-out を当てる。「複数の方向の選択を見せる」導入に向く。

```js
const inP = easeOut(clampLerp(t, start, end));
card.style.transform = `translate3d(${(1-inP)*ce.dx}px, ${(1-inP)*ce.dy}px, 0) scale(${0.85 + 0.15*inP})`;
card.style.opacity = inP;
```

### パターン B · 選んだものを拡大 + 他はスライドアウト（0.8s）

選ばれたカードは 1.0→1.28 に拡大し、他のカードは fade out + blur + 四隅へ漂って戻る：

```js
// 選ばれたもの
card.style.transform = `translate3d(${cellDx*outP}px, ${cellDy*outP}px, 0) scale(${1 + 0.28*easeOut(zoomP)})`;
// 選ばれなかったもの
card.style.opacity = 1 - outP;
card.style.filter = `blur(${outP * 1.5}px)`;
```

**鍵**：選ばれなかったものには blur をかけ、単なる fade にしない。blur は被写界深度を模し、選ばれたものを視覚的に「押し出す」。

### パターン C · Ripple の波紋の広がり（1.7s）

中央から外へ、距離に応じて delay をかけ、各カードが順にフェードイン + 1.25x から 0.94x へ縮む（「カメラが引く」）：

```js
const col = i % COLS, row = Math.floor(i / COLS);
const dc = col - (COLS-1)/2, dr = row - (ROWS-1)/2;
const dist = Math.sqrt(dc*dc + dr*dr);
const delay = (dist / maxDist) * 0.8;
const localT = Math.max(0, (t - rippleStart - delay) / 0.7);
card.style.opacity = easeOut(Math.min(1, localT));

// 同時に全体を scale 1.25→0.94
const galleryScale = 1.25 - 0.31 * easeOut(rippleProgress);
```

### パターン D · Sinusoidal Pan（続く漂い）

正弦波 + 線形の漂いを組み合わせ、marquee のような「始まりと終わりがある」ループ感を避ける：

```js
const panX = Math.sin(panT * 0.12) * 220 - panT * 8;    // 横方向に左へ漂う
const panY = Math.cos(panT * 0.09) * 120 - panT * 5;    // 縦方向に上へ漂う
const clampedX = Math.max(-900, Math.min(900, panX));   // 端が見えないようにする
```

**パラメーター**：
- 正弦の周期 `0.09〜0.15 rad/s`（ゆっくり。1 往復に約 30〜50 秒）
- 線形の漂い `5〜8 px/s`（観る人のまばたきより遅い）
- 振幅 `120〜220 px`（感じられるほど大きく、酔わないほど小さく）

### パターン E · Focus Overlay（焦点の切り替え）

**鍵となる設計**：focus overlay は**平面の要素**（傾けない）で、傾いたキャンバスの上に浮かぶ。選ばれた slide はタイルの位置（約 400×225）から画面中央（960×540）へ拡大し、背景のキャンバスは傾きは変えずに**45% まで暗くなる**：

```js
// Focus overlay (flat, centered)
focusOverlay.style.width = (startW + (endW - startW) * focusIntensity) + 'px';
focusOverlay.style.height = (startH + (endH - startH) * focusIntensity) + 'px';
focusOverlay.style.opacity = focusIntensity;

// 背景のカードは暗くするが、見えたままにする（重要！100% のマスクにしない）
card.style.opacity = entryOp * (1 - 0.55 * focusIntensity);   // 1 → 0.45
card.style.filter = `brightness(${1 - 0.3 * focusIntensity})`;
```

**鮮明さの鉄則**：
- Focus overlay の `<img>` の `src` は必ず元画像に直接つなぐ。**ギャラリーで使った圧縮サムネイルを使い回さない**
- すべての元画像を前もって `new Image()[]` の配列に preload しておく
- overlay 自身の `width/height` はフレームごとに計算し、ブラウザが毎フレーム元画像をリサンプルする

---

## タイムラインの構成（再利用できる骨格）

```js
const T = {
  DURATION: 25.0,
  s1_in: [0.0, 0.8],    s1_type: [1.0, 3.2],  s1_out: [3.5, 4.0],
  s2_in: [3.9, 5.1],    s2_hold: [5.1, 7.0],  s2_out: [7.0, 7.8],
  s3_hold: [7.8, 8.3],  s3_ripple: [8.3, 10.0],
  panStart: 8.6,
  focuses: [
    { start: 11.0, end: 12.7, idx: 2  },
    { start: 13.3, end: 15.0, idx: 3  },
    { start: 15.6, end: 17.3, idx: 10 },
    { start: 17.9, end: 19.6, idx: 16 },
  ],
  s4_walloff: [21.1, 21.8], s4_in: [21.8, 22.7], s4_hold: [23.7, 25.0],
};

// 核となる easing（v9 の過去の実装では cubic。新しいプロジェクトの主要な easing の既定は expoOut。best-practices §2 / hero-case-study パターン 1 の修正を参照）
const easeOut = t => 1 - Math.pow(1 - t, 3);
const easeInOut = t => t < 0.5 ? 4*t*t*t : 1 - Math.pow(-2*t+2, 3)/2;
function lerp(time, start, end, fromV, toV, easing) {
  if (time <= start) return fromV;
  if (time >= end) return toV;
  let p = (time - start) / (end - start);
  if (easing) p = easing(p);
  return fromV + (toV - fromV) * p;
}

// 1 つの render(t) 関数がタイムスタンプを読み、すべての要素を書く
function render(t) { /* ... */ }
requestAnimationFrame(function tick(now) {
  const t = ((now - startMs) / 1000) % T.DURATION;
  render(t);
  requestAnimationFrame(tick);
});
```

**構成の要点**：**すべての状態をタイムスタンプ t から導く**。ステートマシンも setTimeout もない。だから：
- `window.__setTime(12.3)` で任意の時点へ即座に飛べる（playwright でフレームごとに撮りやすい）
- ループが自然に継ぎ目なくつながる（t mod DURATION）
- デバッグ時に任意の 1 フレームで止められる

---

## 質感の細部（見落としやすいが致命的）

### 1. SVG noise texture

明るい地で最も怖いのは「平板すぎる」こと。ごく弱い fractalNoise を 1 層重ねる：

```html
<style>
.stage::before {
  content: '';
  position: absolute; inset: 0;
  background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0.078  0 0 0 0 0.078  0 0 0 0 0.074  0 0 0 0.035 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>");
  opacity: 0.5;
  pointer-events: none;
  z-index: 30;
}
</style>
```

見た目には違いがないが、外すとあったことがわかる。

### 2. 隅のブランド表示

```html
<div class="corner-brand">
  <div class="mark"></div>
  <div>NOP · DESIGN</div>
</div>
```

```css
.corner-brand {
  position: absolute; top: 48px; left: 72px;
  font-family: var(--mono);
  font-size: 12px;
  letter-spacing: 0.22em;
  text-transform: uppercase;
  color: var(--muted);
}
```

作品ウォールの scene でだけ表示し、フェードイン・フェードアウトする。美術館の展示ラベルのように。

### 3. ブランドで締める wordmark

```css
.brand-wordmark {
  font-family: var(--sans);
  font-size: 148px;
  font-weight: 700;
  letter-spacing: -0.045em;   /* 負の字間が鍵。文字を詰めてロゴにする */
}
.brand-wordmark .accent {
  color: var(--accent);
  font-weight: 500;           /* accent の文字はかえって少し細くし、視覚的な差を出す */
}
```

`letter-spacing: -0.045em` は Apple 製品ページの大きな文字の標準的なやり方。

---

## よくある失敗のパターン

| 症状 | 原因 | 解決 |
|---|---|---|
| PPT のテンプレートのように見える | カードに shadow / hairline がない | 2 層の box-shadow + 1px の border を加える |
| 傾きが安っぽい | rotateY だけで rotateZ を加えていない | ±2〜3deg の rotateZ を加えて整いすぎを崩す |
| Pan が「カクつく」と感じる | setTimeout や CSS keyframes のループを使った | rAF + sin/cos の連続関数を使う |
| Focus のときに文字が読めない | ギャラリーのタイルの低解像度の画像を使い回した | 独立した overlay + 元画像の src に直接つなぐ |
| 背景が空っぽすぎる | 単色の `#F5F5F7` | SVG fractalNoise を opacity 0.5 で重ねる |
| 書体が「インターネット」っぽすぎる | Inter だけ | セリフ（和文と欧文に 1 つずつ）+ 等幅の 3 つのスタックを加える |

---

## 参照

- 完全な実装のサンプル：hero-animation-v5.html（作者のローカルのサンプル。リポジトリには同梱していない）
- 元の着想：claude.ai/design の hero 動画
- 参考にした美意識：Apple の製品ページ、Dribbble の shot のまとめページ

「高品質な成果物を何点も陳列する」アニメーションが必要になったら、このファイルから骨格をそのままコピーし、内容を替えて timing を調整すればよい。
