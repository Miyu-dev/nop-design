# GSAP Recipes · デザイン言語から GSAP Timeline への翻訳の層

> このファイルがやることは 1 つだけ：nop-design が蓄積してきたアニメーションのデザイン言語
> （`animation-best-practices.md` の 5 段の物語、easing の体系、動きの言語 8 か条、場面のレシピ、
> そして `cinematic-patterns.md` の 22 秒 5-scene のテンプレート）を、そのまま貼れる
> GSAP timeline の実装のレシピに翻訳し、HyperFrames のレンダリングのバックエンドで走らせる。
>
> **デザインの判断はこのスキル自身の references を基準にし、GSAP は実装の道具にすぎない。**
> いつ浮遊させるか、どの物語の弧を使うか、何が美しいかは `animation-best-practices.md` §0 を読む。
> このファイルが答えるのは「この規則を GSAP でどう書くか」だけ。
> HyperFrames の合成の契約（composition root の属性、`.clip` の印、レンダリングのコマンド、check の監査）
> は `references/hyperframes-backend.md` を参照。ここでは引用するだけで繰り返さない。

---

## 0 · 基本のひな形（どの合成もここから始める）

```html
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<script>
  window.__timelines = window.__timelines || {};

  const tl = gsap.timeline({
    paused: true,                                   // 必須。seek は HyperFrames が担う
    defaults: { ease: "expo.out", duration: 0.6 },  // このスキルの主 easing（§1 を参照）
  });

  // ... すべての tween をこの timeline に掛ける ...

  window.__timelines["main"] = tl;  // key は合成の root の data-composition-id と等しくなければならない
</script>
```

ハードな制約（どれか 1 つでも違反するとレンダリングの結果は不確定）：

- timeline は必ず `paused: true`。レンダリングの鍵となるアニメーションのために**`tl.play()` を決して呼ばない**
- timeline は同期のコードで組み立て、async / タイマー / イベントのコールバックに入れない
- レンダリングの長さは合成の root の `data-duration` から来て、timeline の長さではない。空の tween で長さを水増ししない
- `repeat: -1` は禁止。ループする動作は見える長さから有限の repeat の回数を算出する
- 注意：`defaults: { ease: "expo.out" }` は hyperframes-animation の文書の
  `power3.out` の house default とは違う。あれはあちらの好みで、このスキルの既存の規則は
  「expoOut が既定の主 easing」なので、翻訳の層は自分たちのデザイン言語に従う

---

## 1 · Easing の対応表 · 自作の Easing → GSAP

`assets/animations.jsx` の自作の Easing 関数を、1 つずつ GSAP の書き方に対応させる。
最初の 3 つは数学的に**まったく同じ曲線**で、近似ではない。

| 自作の Easing | 数学的な定義 | GSAP の書き方 | 関係 | 用途（既存の規則） |
|---|---|---|---|---|
| `expoOut` | `1 - 2^(-10t)` | `"expo.out"` | 完全に一致 | **既定の主 easing**。カードの rise-in、パネルの登場、Terminal の fade、focus overlay |
| `overshoot` | easeOutBack、c1=1.70158 | `"back.out"`（既定 1.70158）か `"back.out(1.7)"` | 完全に一致 | Toggle の切り替え、ボタンの飛び出し、インタラクションの強調 |
| `spring` | easeOutElastic、周期 2π/3 | `"elastic.out(1, 0.3)"`（つまり既定の `"elastic.out"`） | 完全に一致 | 幾何形の帰還、物理的な定位置、UI の弾み |
| `easeIn` | `t²` | `"power1.in"` | 完全に一致 | 退場、Anticipation の予備の区間 |
| `easeOut` | `1-(1-t)²` | `"power1.out"` | 完全に一致 | 副次的な要素の軽い動作（説明の文字の fade など） |
| `easeInOut` | quad inOut | `"power1.inOut"` | 完全に一致 | 持続する動き（マウスの軌跡の補間などの対称な動き） |
| `linear` | `t` | `"none"` | 完全に一致 | proxy 駆動 / カメラの一定速度の動きだけに使う。**要素のモーションに使うのは禁止** |
| `anticipation` | 区間に分けた曲線、まず -0.3 に下がってから上がる | 組み込みの同等物はなく、関数の ease を使う（下を参照） |  | 予備動作のある登場 |

### 1.1 anticipation · 関数の ease

GSAP は任意の `(p) => number` を ease として受け取るので、自作の定義をそのまま持ってくればよい：

```js
// animations.jsx の Easing.anticipation と点ごとに一致
const anticipation = (t) => {
  if (t < 0.2) return -0.3 * (t / 0.2) * (t / 0.2);   // 最初の 20%：逆向きに下がる
  const a = (t - 0.2) / 0.8;
  return -0.012 + 1.012 * a * a * (3 - 2 * a);         // 後の 80%：smoothstep で上がる
};

tl.fromTo("#card", { y: 40 }, { y: 0, duration: 0.7, ease: anticipation }, "s2");
```

注意：この曲線は 0 を越える（負の値の領域）ので、**transform にだけ使える**（y / scale / rotation）。
opacity や色には使わない（合法な範囲から押し出される）。

### 1.2 spring のもう 1 つの選択肢 · 焼き込んだばね（seek-safe な本物の物理）

`"elastic.out(1, 0.3)"` は自作の spring の正確な同等物なので、そのまま使って問題ない。
**減衰を調整できる**本物のばねの手触り（たとえば「定位置でほとんどオーバーシュートせず、尾が長いだけ」）が欲しいときは、
hyperframes-animation が提供する `springEase` の閉じた式の解を使う（`adapters/gsap-easing-and-stagger.md`
に 40 行の完全な実装がある。閉じた式の解は時間の純粋関数で、seek-safe）：

```js
// dampingFraction 1.0 = オーバーシュートのない落ち着いた定位置。0.6-0.7 ≈ 自作の spring の弾み
const settle = springEase({ response: 0.4, dampingFraction: 0.65 });
tl.fromTo("#hero", { scale: 0 }, { scale: 1,
  duration: settle.duration, ease: settle.ease }, "s4");   // duration は必ず一緒に使う。物理の一部だから
```

リアルタイムのばねのライブラリ（react-spring などの積分器）を持ち込むのは**禁止**：状態がフレームごとに累積し、決定的に seek できない。

---

## 2 · 5 段の物語の骨格 · Slow-Fast-Boom-Stop（15/15/40/20/10%）

なぜか：均一なリズムのアニメーションは技術のデモで、リズムのあるアニメーションこそが物語だ（best-practices §1）。

label 付きの timeline の骨格のテンプレート。`D` を変えれば任意の全体の長さに合わせられる：

```js
const D = 15;   // 全体の長さ（秒）。合成の root の data-duration と一致させる
const at = (p) => D * p;

const tl = gsap.timeline({
  paused: true,
  defaults: { ease: "expo.out", duration: 0.6 },
});

// ── 5 段の label、比率 15 / 15 / 40 / 20 / 10 ──────────────────
tl.addLabel("s1_trigger",  at(0));     // 遅い · 起動：人に反応の時間を与え、本物らしさを築く
tl.addLabel("s2_generate", at(0.15));  // 中 · 生成：視覚の驚きの点が現れる
tl.addLabel("s3_process",  at(0.30));  // 速い · 過程：制御のしやすさ/密度/細部を見せる
tl.addLabel("s4_boom",     at(0.70));  // Boom · 爆発：引き/3D pop-out/複数のパネルが湧き出る
tl.addLabel("s5_hold",     at(0.90));  // 静 · 着地：ロゴの変形 + ぴたりと止める

// ── S1 起動（リズムは遅い：単一の動作 + たっぷりの余白）─────────────────────
tl.fromTo("#terminal", { y: 48, autoAlpha: 0 },
  { y: 0, autoAlpha: 1, duration: 0.8 }, "s1_trigger+=0.1");

// ── S2 生成（はっきりした驚きの点を 1 つ、動作を積み上げない）─────────────────────
tl.fromTo("#result-panel", { scale: 0.92, autoAlpha: 0 },
  { scale: 1, autoAlpha: 1, duration: 0.7 }, "s2_generate");

// ── S3 過程（密度が最も高い：stagger、typewriter、focus の切り替えはすべてここ）──
tl.fromTo(".row", { y: 10, autoAlpha: 0 },
  { y: 0, autoAlpha: 1, duration: 0.4, stagger: 0.03 }, "s3_process");

// ── S4 爆発（カメラ単位の動作：引き / rotationX / 複数の要素が湧き出る）───────
tl.to("#stage", { scale: 0.82, rotationX: 8, duration: 1.2,
  ease: "expo.inOut" }, "s4_boom");

// ── S5 着地（ロゴの変形による収束、§3.6 を参照。その後は何も起こらない）────────
// 最後の ~0.5s は意図的な静止の hold：tween を一切加えず、fade to black も絶対にしない

window.__timelines["main"] = tl;
```

要点：

- **S5 の後に余白を残す**：`data-duration` は最後まで覆うが、timeline には tween がなく、
  画面は最後のフレームで hold する。これが「ぴたりと止める」の実装（fade out の締めは禁止）
- 22 秒 5-scene のテンプレート（cinematic-patterns の Pattern B）も同じ構造：比率を
  Invoke 3-4s / Process 5-6s / Insight 4-5s / Output 3-4s / Hero 4-5s に替え、label は同じ要領で
- scene の間の画面全体の切り替えは autoAlpha の重ね + 移動で行い、display の切り替えは使わない
  （`display` / 裸の `visibility` はレンダラーの禁止領域で、show/hide はすべて `autoAlpha`）

---

## 3 · 動きの言語 8 か条 · 1 つずつ翻訳

### 3.1 地の色に純粋な黒や白を使わない

timeline の規則ではない：地の色は静的な CSS で、色温度のある中間色。具体的な色の値はブランドの spec に従う。
唯一の GSAP との関わり：scene の間で地の色を変えるときは `backgroundColor` を tween する（許可リストにある）。
2 つの scene の地の色は同じ色系統にするべき（cinematic-patterns §2 の配色の一貫性の制約）：

```js
tl.to("#stage", { backgroundColor: "#F4EFE6", duration: 0.8, ease: "sine.inOut" }, "s4_boom");
```

### 3.2 Easing は決して linear にしない

なぜか：`linear` はデジタルの要素を機械のようにし、`expoOut` は物理的な重さを与える（best-practices §2）。

実装：timeline の `defaults` に `ease: "expo.out"` と書き（§0 のひな形を参照）、
個別の tween は §1 の対応表で上書きする。`ease: "none"` が許されるのは 2 か所だけ：
proxy 駆動の tween（§7）と意図的な機械的な動き（カメラの一定速度の pan）。

### 3.3 Slow-Fast-Boom-Stop

§2 の骨格を参照。繰り返さない。

### 3.4「魔法の結果」ではなく「過程」を見せる

なぜか：製品は魔術師ではなく協力者で、tweak / エラーの修正 / redline を見せることで「一発の魔法」
の AI slop を打ち消す（best-practices §3.4）。

最もよく使う「過程の感じ」のレシピ 2 つ：

**Chunk Reveal（token のストリーミング出力をシミュレート）**。元のレシピは `setTimeout + Math.random` を使うが、
どちらも seek のレンダリングでは違法。「事前に計算した時刻表 + proxy 駆動」に翻訳すると、双方向の seek でも安全：

```js
// なぜ tl.call() を使わないか：コールバックは逆戻りできず、preview で後ろへドラッグすると状態が残る
const rand = mulberry32(42);                              // シード付きの乱数、§7.4 を参照
const text = "候補を 3 つ作りました。1 つ目がいちばん攻めています。";
const chunks = text.split(/(?=[、。，；])|(?<=[、。，；])/); // 日本語は句読点で chunk に切る
const times = []; let acc = 0;
chunks.forEach(() => { acc += 0.04 + rand() * 0.08; times.push(acc); }); // 不規則な 40-120ms

const tw = { t: 0 };
tl.to(tw, {
  t: acc, duration: acc, ease: "none",
  onUpdate: () => {   // 毎フレーム t から見えるテキスト全体を計算し直す：純粋関数なので後ろへドラッグしても正しい
    let n = 0;
    while (n < times.length && times[n] <= tw.t) n++;
    document.querySelector("#stream").textContent = chunks.slice(0, n).join("");
  },
}, "s2_generate+=0.3");
```

**数字の counter（本物のデータが増えていくのを見せる）**：

```js
// snap で整数を保証。innerText は HyperFrames が認める counter の書き方
tl.fromTo("#metric", { innerText: 0 },
  { innerText: 237, snap: { innerText: 1 }, duration: 1.2, ease: "expo.out" }, "s3_process");
```

桁区切り / 接尾辞の整形が要るときは proxy + onUpdate（`tw.v` から `toLocaleString` を導く）に替え、やり方は同じ。

### 3.5 マウスの軌跡 · 弧 + 手ぶれ

なぜか：直線で補間したマウスには潜在意識での機械らしさがあり、人は「加速、弧、減速して修正」する
（best-practices §3.5）。

ベジェの弧は普通の属性の tween では表せないので、proxy で駆動する。手ぶれには Perlin を使わず
（元の実装は実行時のノイズに頼る）、通約できない周波数の 2 本の正弦を重ね、決定的に同等にする：

```js
const mouse = { p: 0 };
const P0 = [100, 100];                       // 始点
const P2 = [tx, ty];                          // 終点（クリックの目標）
const P1 = [tx - 200, ty + 80];               // 制御点：中点からずらして弧を作る

tl.to(mouse, {
  p: 1, duration: 1.1, ease: "power1.inOut",  // 対称の easing：出だしで加速 + 到着で減速
  onUpdate: () => {
    const t = mouse.p;
    let x = (1-t)*(1-t)*P0[0] + 2*(1-t)*t*P1[0] + t*t*P2[0];
    let y = (1-t)*(1-t)*P0[1] + 2*(1-t)*t*P1[1] + t*t*P2[1];
    x += Math.sin(t * 47.13) * 2 * (1 - t);   // ±2px の手ぶれ、目標に近づくと収束する
    y += Math.sin(t * 33.7 + 1.3) * 2 * (1 - t);
    gsap.set("#cursor", { x, y });            // すべて p から導くので seek-safe
  },
}, "s1_trigger+=0.5");

// クリックのフィードバック：Anticipation で縮んでから跳ね返る
tl.to("#cursor", { scale: 0.85, duration: 0.08, ease: "power1.in" }, ">");
tl.to("#cursor", { scale: 1, duration: 0.25, ease: "back.out" }, ">");
```

### 3.6 ロゴの変形による収束（Morph）

なぜか：ロゴのフェードインには物語の収束の感じがない。前の視覚の要素を「崩れ込ませ」てから「膨らませて」ロゴにし、
物語をブランドの点に崩れ込ませる（best-practices §3.6）。

blur は CSS 変数で行う（`filter` は paint-only で seek-safe、公式の depth-of-field-blur
rule が認めるやり方）：

```css
#lastVisual, #logo { --blur: 0px; filter: blur(var(--blur)); will-change: filter; }
```

```js
tl.addLabel("morph", "s5_hold-=0.3");

// 崩れ込み：前の視覚の要素が色ブロックに縮み、motion blur が立ち上がる
tl.to("#lastVisual", { scale: 0.1, "--blur": "6px",
  duration: 0.5, ease: "expo.out" }, "morph");

// 膨らみ：ロゴが色ブロックの中心から飛び出し、blur が鋭さへ収束する
tl.fromTo("#logo",
  { scale: 0.1, "--blur": "6px", autoAlpha: 0 },
  { scale: 1, "--blur": "0px", autoAlpha: 1, duration: 0.6, ease: "back.out" },
  "morph+=0.35");                              // 150ms 程度の重なり = すばやい切り替え

tl.to("#lastVisual", { autoAlpha: 0, duration: 0.15 }, "morph+=0.5");
// その後：hold、tween なし、ぴたりと止める
```

### 3.7 セリフ + サンセリフの 2 書体

timeline の規則ではない：静的な CSS で、書体の選択はブランドの spec に従う。
HyperFrames のコンパイラは Google Fonts を自動で取得して決定的な @font-face を注入する
（Phase 0 の実測。自作のパイプラインのフォントのタイミングの落とし穴は新しいバックエンドには存在しない）ので、CSS で普通に Google Fonts を参照すればよい。

### 3.8 焦点の切り替え = 背景を弱める + 前景を鋭くする + Flash で導く

なぜか：opacity を下げるだけでは焦点でない要素は鋭いままで、blur を加えてはじめて本当に後景へ下がる
（best-practices §3.8）。

filter の 3 点セットはすべて CSS 変数で行い、GSAP は変数そのものを tween する：

```css
.tile {
  --f: 0;   /* focusIntensity 0→1 */
  filter: brightness(calc(1 - 0.5 * var(--f)))
          saturate(calc(1 - 0.3 * var(--f)))
          blur(calc(var(--f) * 4px));          /* ← 鍵：blur が焦点でないものを本当に下げる */
  will-change: filter;
}
```

```js
tl.addLabel("focus", "s3_process+=1.5");

// 焦点でない要素：3 つのフィルター + dim を 1 回の tween で
tl.to(".tile:not(.focus-target)", {
  "--f": 1, opacity: 0.4, duration: 0.5, ease: "expo.out",
}, "focus");

// Flash highlight で視線を戻す。
// 注意：元のレシピは element.animate()（WAAPI）を使うが、それは壁時計に従い seek では不確定なので、tween に翻訳しなければならない
tl.fromTo("#focusFlash",
  { backgroundColor: "rgba(255,255,255,0.3)" },
  { backgroundColor: "rgba(255,255,255,0)", duration: 0.15, ease: "power1.out" },
  "focus+=0.5");

// 焦点の解放：settle sharp。次の scene に渡す前に blur を 0 に戻さなければならない。
// 半分ぼけた状態で止まっていると、観る人には「レンダリングのバグ」に読まれる
tl.to(".tile", { "--f": 0, opacity: 1, duration: 0.5, ease: "power2.inOut" }, "focus+=2.5");
```

性能の制約（公式の DoF rule より）：面積の大きい要素の blur の半径は ≤24px。blur を最大にするより「dim + ほどほどの blur」を優先。
`will-change: filter` は実際に blur を動かす要素にだけ付ける。

---

## 4 · 具体的な動きの技法 · §4 のコードの断片の GSAP 版

### 4.1 FLIP / Shared Element（ボタンが入力欄に膨らむ）

なぜか：同じ要素が 2 つの状態の間をつなぐのであって、2 つの要素が cross-fade するのではない（best-practices §4.1）。

元のレシピは Framer Motion の layoutId を使う。GSAP 側では Flip プラグインを持ち込まず（HyperFrames では未検証）、
手で計算する：合成のビューポートは固定（data-width/height）で、2 つの状態の幾何はどちらもデザインの定数なので、
fromTo に直接書けばよい。移動と拡大縮小はすべて transform で行い、要素は最終のレイアウトの位置に置いたまま：

```css
/* 要素は「終わりの状態」でレイアウトし、始まりの状態は transform で表す */
#search-box { width: 560px; height: 56px; }   /* 静的な終わりの状態、サイズは tween しない */
```

```js
// 始まりの状態の幾何：ボタン 120x44 が (400, 300)、終わりの状態の入力欄 560x56 が (200, 300)
tl.fromTo("#search-box",
  { x: 200, y: 0, scaleX: 120/560, scaleY: 44/56, transformOrigin: "left top" },
  { x: 0,   y: 0, scaleX: 1, scaleY: 1, duration: 0.6, ease: "expo.out" },
  "s2_generate");
// 内側の文字は逆向きに補正するか遅れて登場させ、scaleX で引き伸ばされるのを避ける（§4.2 と同じ扱い）
tl.fromTo("#search-box .placeholder", { autoAlpha: 0 },
  { autoAlpha: 1, duration: 0.3 }, "s2_generate+=0.4");
```

### 4.2 呼吸するような展開（まず広げ、それから水を注ぐ）

なぜか：パネルは width と height を同時に引き伸ばすべきではなく、まず横に広げてから縦に膨らませてはじめて物理の世界らしくなる
（best-practices §4.2）。

元のレシピは width/height を直接 tween するが、これは HyperFrames では reflow の禁止領域（整数ピクセルへの snap で、
遅い区間で目に見えて揺れる、§7.2）。scaleX/scaleY に翻訳し、時間のずれはそのまま保つ：

```js
// L = 展開の全体の長さ。最初の 40% で横に引き、30% の地点から縦に膨らませ、2 区間を重ねる
const L = 0.9;
tl.fromTo("#panel",
  { scaleX: 0, scaleY: 0.12, transformOrigin: "left top" },
  { scaleX: 1, duration: 0.4 * L, ease: "expo.out" }, "open");
tl.to("#panel", { scaleY: 1, duration: 0.7 * L, ease: "expo.out" }, "open+=" + 0.3 * L);

// 内容は殻が広がり終えてから浮かび上がる：「まず広げてから水を注ぐ」の像に合い、
// scale の途中での内容の引き伸ばしの変形も見えなくなる
tl.fromTo("#panel .content", { autoAlpha: 0, y: 8 },
  { autoAlpha: 1, y: 0, duration: 0.35 }, "open+=" + 0.75 * L);
```

scale 版はピクセル単位で忠実ではない点に注意（角丸と枠線は比率に応じて変形する）。広がる殻が単色 / 大きな角丸のパネルなら
気づかれない。パネルの枠線の細部が重要なら、「殻は固定 + 内容を clip-path で見せる」案に替え、実測でフレームを撮る。

### 4.3 Staggered Fade-up（30ms の stagger）

なぜか：リストが 1 つずつ登場するほうが、ひとかたまりで出るより「物体の感じ」があり、30ms は既定の間隔（best-practices §4.3）。

```js
tl.fromTo(".row",
  { y: 10, autoAlpha: 0 },
  { y: 0, autoAlpha: 1, duration: 0.4, ease: "expo.out", stagger: 0.03 },
  "s3_process");

// 変種：中央から両側へ湧き出る（S4 の爆発での複数のパネルの湧き出しによく使う）
tl.fromTo(".panel",
  { y: 24, autoAlpha: 0, scale: 0.96 },
  { y: 0, autoAlpha: 1, scale: 1, duration: 0.5, ease: "expo.out",
    stagger: { each: 0.03, from: "center" } },
  "s4_boom");
```

`from` ではなく `fromTo` を使う：sub-composition は何度も re-seek され、`from` は登録した時点で
開始の状態をスナップショットするので、後ろへドラッグするとずれることがある。`fromTo` は両端を明示的に宣言するので、常に一致する。

### 4.4 鍵となる結果の前に 0.5s 浮遊する

なぜか：機械の実行は速く途切れないが、人の脳には反応の時間が要る。鍵となる結果の前に 0.5 秒止まるのは観る人に譲ること
（best-practices §4.4、§0.2 の核となる信念の第 3 条）。

GSAP での「浮遊」は position パラメータ上の空白の区間で、label で止まりを明示的なデザインの決定として書く：

```js
// 生成が終わった時刻
tl.addLabel("generated", "s2_generate+=1.2");
// loading の状態で 0.5s 止まる：この 0.5s には tween が 1 つもなく、観る人は読み込みの状態を見つめる
tl.addLabel("reveal", "generated+=0.5");

tl.fromTo("#result", { scale: 0.94, autoAlpha: 0 },
  { scale: 1, autoAlpha: 1, duration: 0.7, ease: "expo.out" }, "reveal");
```

### 4.5 Anticipation → Action → Follow-through

なぜか：Action だけのアニメーションは PowerPoint のアニメーションで、Disney の 3 段が動作に生命感を与える
（best-practices §4.6）。

3 段を順番の tween で。easing は §1 の対応に従う（予備は power1.in、主動作は expo.out、跳ね返りは elastic）：

```js
tl.addLabel("pop", "s2_generate+=0.2");
tl.to("#card", { scale: 0.95, duration: 0.12, ease: "power1.in"  }, "pop");        // 予備
tl.to("#card", { scale: 1.05, duration: 0.30, ease: "expo.out"   }, ">");          // 主動作
tl.to("#card", { scale: 1.00, duration: 0.35, ease: "elastic.out(1, 0.3)" }, ">"); // 跳ね返り
```

1 つの tween の版：`ease: anticipation`（§1.1）で「予備 + 主動作」を一度に済ませ、跳ね返りをもう 1 区間補う。

### 4.6 3D Perspective + translateZ の層分け

なぜか：rotateX 8° / rotateY -4° は、カメラが机の左上から見下ろす natural angle をシミュレートする
（best-practices §4.7）。

透視と層分けは静的な CSS（元のレシピをそのまま写す。perspective / translateZ は動かす必要がない）。
動く部分（登場時に立ち上がる、S4 の引き）は GSAP の 3D transform の別名を使う：

```css
.stage-wrap { perspective: 2400px; perspective-origin: 50% 30%; }
.card-grid  { transform-style: preserve-3d; }
.card:nth-child(3n) { transform: translateZ(30px); }
.card:nth-child(5n) { transform: translateZ(-20px); }
.card:nth-child(7n) { transform: translateZ(60px); }
```

```js
// 登場：正面からゆっくり黄金角まで立ち上がる
tl.fromTo("#card-grid", { rotationX: 0, rotationY: 0 },
  { rotationX: 8, rotationY: -4, duration: 1.4, ease: "expo.out" }, "s2_generate");
```

### 4.7 斜めの Pan · XY を同時に、違う周波数で動かす

なぜか：X と Y に違う周波数を使って Lissajous のループが規則的になるのを避け、手持ちカメラの斜めの漂いをシミュレートする
（best-practices §4.8）。

元のレシピは `Math.sin(flowT * ...)` をフレームごとに計算する。GSAP 版は duration の違う 2 本の
yoyo の tween を重ねる（GSAP は x / y を独立して追うので、2 本の tween はぶつからない）。repeat は有限でなければならない：

```js
// 周期が違う（4.6s vs 2.9s）= 周波数が違う、経路は閉じない
// repeat の数は見える長さから算出：Math.ceil(D / dur) で全編を覆うことを保証
tl.to("#stage", { x: 40, duration: 4.6, ease: "sine.inOut",
  yoyo: true, repeat: Math.ceil(D / 4.6) }, 0);
tl.to("#stage", { y: 30, duration: 2.9, ease: "sine.inOut",
  yoyo: true, repeat: Math.ceil(D / 2.9) }, 0);
```

### 4.8 ぴたりと止める締め

なぜか：fade out には決断の感じがなく、最後のフレームははっきりと確かでなければならない（best-practices §0.3 の余白）。

実装は「コードを書かない」こと：S5 でロゴが定位置に着いたら、timeline にはもう tween がなく、
`data-duration` は最後の tween の終わりの時刻より 0.5-1s 長く、画面は最終の状態で hold する。
BGM があるなら、volume の tween で最後に音を収める（volume は許可リストにある）：

```js
tl.to("#bgm", { volume: 0, duration: 0.4 }, "s5_hold+=0.8");  // 音声は止め、画面は動かさない
```

---

## 5 · 場面のレシピ A/B/C · timeline の構造の要点

デザインの判断（どれを選ぶか、SFX の密度、BGM のスタイル）は best-practices §5 を参照。ここでは timeline 側の違いだけを示す。

### レシピ A · Apple Keynote の劇的な型

- 骨格：§2 の 5 段の構成をそのまま、S4 の Boom を十分に
- defaults：`ease: "expo.out"`、インタラクションの強調では `"back.out"` で上書き
- S4 の看板の動作：カメラが急に引く + drop。`tl.to("#stage", { scale: 0.78, y: -40, duration: 1.1, ease: "expo.inOut" }, "s4_boom")`
- S5：ロゴの Morph（§3.6）+ 澄んだ単音 + hold

### レシピ B · ワンカットの道具の型

- 骨格：5 段のピークの構成は**使わず**、持続する 1 本の flow。label は BGM の小節で打つ：
  `tl.addLabel("bar1", 0); tl.addLabel("bar2", 60/88*4);`（88 BPM、1 小節 ≈ 2.73s）
- 鍵となる UI の動作の position パラメータを kick/snare の時刻に直接書き、音楽のグルーヴがそのままインタラクションの効果音になる
- easing：`springEase`（§1.2）+ `"expo.out"`、爆発より定位置の感じが多い
- S4 のような Boom はなく、締めは同じくぴたりと止める

### レシピ C · オフィスの効率の物語の型

- 骨格：複数の scene のハードカット。scene ごとに label を 1 つ、scene の間は長い重なりではなく autoAlpha のすばやい切り替え（0.15s）。
  Dolly In/Out と組み合わせる：
  `tl.fromTo("#scene2", { scale: 1.06 }, { scale: 1, duration: 1.2, ease: "expo.out" }, "sc2")`
- toggle 類のインタラクションはすべて `"back.out"`、パネルはすべて `"expo.out"`
- 全編に必ず 1 か所ハイライトがある：3D の pop-out（§4.6 の rotationX + translateZ の要素が浮き上がる）。
  一度だけやる。どこでも技巧を見せるのは安っぽさの合図（§0.3 の抑制）

---

## 6 · seek の安全規則（Phase 0 の実測、すべて踏んだ）

HyperFrames のレンダリングはフレームごとの seek + スクリーンショット。「時間の純粋関数」でない状態はどれも、
レンダリングで不確定な結果になり、しかも**preview では良く見えることが多く**、レンダリングの成果物で初めて露見する。

### 6.1 CSS transition + class の切り替えは禁止 · すべて tween で表す

CSS transition はブラウザの壁時計に従い、タイムラインには従わない。フレームごとの seek では各フレームが「状態の急変」になり、
transition は起動しないか、開始点が乱れる。Phase 0 で c3 を移行したとき実測で引っかかった。

```css
/* ✗ 古い書き方：JS で classList.add('lit') し、transition でつなぐ */
.capsule { transition: transform 0.3s ease; }
.capsule.lit { transform: scale(1.06); }
```

```js
// ✓ 新しい書き方：状態の変化そのものを timeline 上の 1 区間の tween にする
tl.to("#capsule", { scale: 1.06, duration: 0.3, ease: "expo.out" }, "lit_at");
tl.to("#capsule", { scale: 1.0,  duration: 0.3, ease: "expo.out" }, "lit_at+=1.2");
```

同類の禁止領域：`element.animate()`（WAAPI、同じく壁時計に従う。§3.8 の Flash で翻訳を示した）、
レンダリングの鍵となるアニメーションに CSS の `@keyframes` animation を使うこと。
納品前に一度走査する：`grep -n "transition:\|animation:\|\.animate(" index.html`、
当たったものはどれも消すか tween に翻訳する。

### 6.2 reflow を起こす属性の animate は禁止 · transform で代わりにする

layout の属性はブラウザの layout の段階で整数のデバイスピクセルに snap する。速い tween では見えないが、
遅い ease-out の尾ではフレームごとの移動が 1px に満たず、「数フレーム溜めて 1px 跳ぶ」、目に見える揺れになる。
Phase 0 の lint はその場で letterSpacing のフレームごとの揺れを捕まえた。まさにこの種の警告の出ない視覚のバグだ。

| ✗ tween 禁止 | ✓ 忠実な代わり |
|---|---|
| `width` / `height` | `scaleX` / `scaleY` + `transformOrigin`（内容の扱いは §4.2 を参照） |
| `top` / `left` / `right` / `bottom` | 要素を CSS の終わりの位置に置き、`x` / `y` のずれを tween する |
| `fontSize` | `scale`（視覚的に同等で、サブピクセルでなめらか） |
| `letterSpacing` / `wordSpacing` | 1 文字ずつ split してから各文字の `x` を tween する（uniform な scale は同じ効果ではない。字間ではなく字形を拡大縮小する） |
| `margin*` / `padding*` | レイアウトは固定で書き、`x` / `y` を動かす |

修正の原則：**同じ視覚を再現し、揺れだけを取り除く**。lint を通ることは基準ではなく、元のアニメーションとフレームごとに比べることが基準。

### 6.3 t=0 で onUpdate が起動しない · 代理 tween は最初のフレームを手で補う

timeline を 0 に seek したとき、proxy の tween の `onUpdate` が起動しないことがあり、最初のフレームが真っ白 / 初期の DOM になる。
proxy で駆動するすべての場面（§3.4 の chunk reveal、§3.5 のマウス、§7 の古い demo のアダプター）では、
timeline を登録したあと手で 1 回呼ぶ：

```js
window.__timelines["main"] = tl;
render(0);   // 最初のフレームの保険：t=0 の画面を明示的に描く
```

### 6.4 Math.random / Date.now は禁止 · 乱数にはシード付きの関数を使う

同じフレームはどの seek でも同じ画面にならなければならない。実行時の乱数 = レンダリングのたびに違う = フレームごとにレンダリングできない。
「ランダムな感じ」（粒子、揺れ、不規則な間隔）が要るときは mulberry32 を使い、**timeline を組み立てる前に**
すべての乱数をまとめて生成する（Phase 0 の 3D の粒子の demo の実測の書き方）：

```js
function mulberry32(seed) {
  return function () {
    seed |= 0; seed = (seed + 0x6d2b79f5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const rand = mulberry32(20260717);   // シードは固定で書く。シードを変える = 別の版の乱数

// 使い方：事前に生成し、onUpdate の中でその場で引かない
const offsets = Array.from({ length: 40 }, () => (rand() - 0.5) * 24);
```

同じ理由で禁止：`Date.now()`、`performance.now()`、イベント駆動のあらゆる状態（レンダリングのモードには入力のイベントがない）。

---

## 7 · 古い demo のアダプターのレシピ · render(t) を GSAP に掛ける

自作のエンジンの古い demo 21 本は、アニメーションの核がすべて `render(t)` の純粋関数だ。移行ではアニメーションの論理を書き直さず、
1 つの代理 tween で render(t) を GSAP の timeline に掛ける（Phase 0 の実測：demo 1 本あたり
20〜30 分、アニメーションのコードは 1 行も変えず、c3 の映画級の demo 1134 行で検証済み）。

### 7.1 代理 tween のテンプレート（12 行、c3 の実測の原本）

```js
// =============== HyperFrames adapter ===============
// 代理 tween が元の render(t) を駆動する。どのフレームもタイムラインの時間の純粋関数：
// rAF なし、時計なし、入力の状態なし。
window.__timelines = window.__timelines || {};
const proxy = { t: 0 };
const tl = gsap.timeline({ paused: true });
tl.to(proxy, {
  t: T.DURATION,            // 古い demo の全体の長さの定数
  duration: T.DURATION,
  ease: "none",             // 時間は一定の速さで対応させる。easing は render(t) の内部にある
  onUpdate: () => render(proxy.t),
}, 0);
window.__timelines["main"] = tl;

// 最初のフレームの保険（timeline が t=0 で止まっていると onUpdate は起動しない、§6.3）
render(0);
```

### 7.2 移行の 4 ステップ

1. **root / clip で包む**：いちばん外側のコンテナに合成の root の属性を付ける
   （`data-composition-id="main"` + `data-duration` + サイズ）。
   舞台の要素に `.clip` と `data-start` / `data-duration` / `data-track-index` を付ける。
   契約の全体は `hyperframes-backend.md` を参照
2. **自走を消す**：rAF のループ、`setInterval`、自動の play の論理、
   `performance.now()` の起点を消す。`render(t)` は引数の t だけを受け取り、もう自分で時間を探さない
3. **proxy を掛ける**：§7.1 のテンプレートを貼り、`T.DURATION` を `data-duration` に合わせ、末尾に `render(0)`
4. **transition を走査する**：`grep -n "transition:\|animation:\|\.animate(\|Math.random\|Date.now\|performance.now"`
   で 1 つずつゼロにする。class の切り替えの類の効果は §6.1 に従って t の純粋関数に直す（古い demo で最もよく残っているのは
   「classList.add + transition」の組み合わせ）

移行し終えたら `npx hyperframes check` を 1 回走らせ（暗い cinematic は `--no-contrast`、
他の 4 つのゲートは 0 error 必須）、さらに 3〜4 つの鍵となる時刻のフレームを撮って古い版と比べる。

### 7.3 アダプターを使わないとき

アダプターは**既存の資産の移行**の案だ。新しく書くアニメーションは、このファイルの §0-§5 のネイティブの timeline の書き方をそのまま使う：
label は読みやすく、stagger は宣言的で、GSAP の inspector で tween ごとに確認できる。
proxy という大きなブラックボックスの中のアニメーションは、監査のツールからは不透明だ。

---

## 8 · 納品前のセルフチェック（GSAP 側、best-practices §7 のリストの補足）

- [ ] timeline は `paused: true` で、登録の key は `data-composition-id` と等しいか？
- [ ] defaults は `expo.out` で、要素のモーションに裸の `linear` / `ease` が出てこないか？
- [ ] 5 段の label が揃い、S5 の後に hold の余白があるか（fade out がない）？
- [ ] `grep "transition:\|\.animate(\|Math.random\|Date.now"` の結果は 0 か？
- [ ] width / height / top / left / letterSpacing / fontSize を tween していないか？
- [ ] すべての `repeat` は有限の数か？
- [ ] proxy の場面の末尾で `render(0)` を補ったか？
- [ ] blur / filter はすべて CSS 変数で行い、blur を動かした要素に `will-change: filter` があるか？
- [ ] sub-composition の中の登場はすべて `from` ではなく `fromTo` か？
- [ ] `npx hyperframes check` を通ったか（暗い映像は `--no-contrast`、他は 0 error）？

---

## 9 · Camera Rig のレシピ · カメラの動きの実装の層

なぜか：カメラの動きと要素のアニメーションが同じ transform を奪い合うのが、カメラワークの混乱の技術的な根源
（camera-language.md §3）。カメラ単位の tween はすべて専用の rig のコンテナにまとめ、
カメラの状態は 1 つの proxy オブジェクトに持たせ、毎フレームそこからすべてのカメラの DOM の状態を導くので、seek-safe。

### 9.1 rig のコンテナの構造（静的な骨組み）

```html
<div id="viewport">                <!-- 固定のビューポート -->
  <div id="camera">                <!-- カメラの層：カメラの transform だけ -->
    <div id="world">...</div>      <!-- 世界の層：要素のアニメーションはこの中だけで起こる -->
  </div>
  <div id="hud">...</div>          <!-- 字幕/隅のラベル：#camera の兄弟で、自然に静止 -->
</div>
```

```css
#viewport { position: relative; width: 1920px; height: 1080px; overflow: hidden; }
#camera   { position: absolute; inset: 0; perspective-origin: 960px 540px; }
#world    { position: absolute; transform-origin: 0 0; will-change: transform; }
/* pan で端が見えないための保険：#world のサイズ ≥ ビューポート + 最大の pan の振幅 + 8% のマージン（camera-language §3.3） */
```

### 9.2 カメラの proxy + PageCam のキーフレームの翻訳

カメラは普通のオブジェクトで、GSAP はそのフィールドを tween し、`onUpdate` の中で状態を DOM に書き込む。
すべて cam から導くので、後ろへドラッグしても正しい（§3.4 の chunk reveal の proxy の発想と同じ）：

```js
const cam = { cx: 960, cy: 540, zoom: 1, rotX: 0, rotY: 0, rotZ: 0, persp: 1200 };
const camEl = document.querySelector("#camera");
const world = document.querySelector("#world");

// ── 平面のモード（zoom + pan だけ、回転なし）──────────────────────────
function applyCam() {
  world.style.transform =
    `translate(${960 - cam.cx * cam.zoom}px, ${540 - cam.cy * cam.zoom}px) scale(${cam.zoom})`;
  applyCounter();
}

// ── 3D のモード（rotX/rotY/rotZ あり）· 拡大は scale ではなく CSS の zoom 属性で ──
// レイアウト単位の拡大縮小で Chromium に拡大後のサイズでラスター化させ、3D での文字のぼけを根治する
// （camera-language §3.4、ライブラリ全体で最も高価な知識）。zoom は座標系を変えるので、translate は zoom で割る。
function applyCam3d() {
  camEl.style.perspective = `${cam.persp * cam.zoom}px`;
  world.style.zoom = cam.zoom;
  world.style.transformOrigin = `${cam.cx}px ${cam.cy}px`;
  world.style.transform =
    `translate(${960 / cam.zoom - cam.cx}px, ${540 / cam.zoom - cam.cy}px)` +
    ` rotateY(${cam.rotY}deg) rotateX(${cam.rotX}deg) rotateZ(${cam.rotZ}deg)`;
  applyCounter();
}
```

注意：CSS の `zoom` は毎フレーム re-layout を起こし、§6.2 の reflow の禁止の**唯一の合法な例外**で、
`#world` のカメラの層にだけ使うことが許される。HyperFrames / Playwright のオフラインのフレームごとのレンダリングでは 1 フレームの時間は成果物に影響しない。
リアルタイムの preview でフレームが落ちるのは正常で、レンダリングの成果物を基準にする。

### 9.3 対数の長さの helper（固定の duration は素人っぽさの源）

```js
// camera-language §4.2：1→2x でちょうど 0.55s、どんな幅の zoom でも視覚の速さが一定
function zoomDur(z1, z2) {
  return gsap.utils.clamp(0.30, 0.94,
    0.55 * Math.abs(Math.log(z2 / z1)) / Math.LN2);
}
```

### 9.4 カメラの区間の書き方（寄り → hold → 平行移動 → カーテンコールの引き）

カメラの tween はすべて cam を駆動し、easing は camera-language §4.1 に従う：
能動的な寄り引きは `power3.inOut`、追従は `cubic-bezier(0.33,0,0.15,1)`（カスタムの ease は下を参照）。

```js
const followEase = gsap.parseEase("0.33,0,0.15,1");   // ショット作法のカメラの既定

// 定場のわずかな寄り：始まった瞬間から 1.06x、3s かけてゆっくり全景に戻る（映像の長さ >14s かつ最初のショット >7s のときだけ加える）
tl.fromTo(cam, { zoom: 1.06 },
  { zoom: 1, duration: 3.0, ease: "power2.out", onUpdate: applyCam }, 0);

// クローズアップへの寄り：目標点 (1240, 430)、1 → 1.8x、長さは式で与える
tl.to(cam, { cx: 1240, cy: 430, zoom: 1.8,
  duration: zoomDur(1, 1.8), ease: "power3.inOut", onUpdate: applyCam },
  "s2_generate");
// カメラが着いたら ≥1.2s hold してから次へ（tween を書かないことが hold）

// 中距離の焦点の移動：1x に戻らず、そのまま平行移動する（ショット間の文法：0.22-0.45 は平行移動に変える）
tl.to(cam, { cx: 880, cy: 620,
  duration: 0.7, ease: followEase, onUpdate: applyCam }, "s3_process+=1.5");

// カーテンコール：0.55s の引き + ≥0.8s の全景の静止。data-duration は静止の終わりまで覆う
tl.to(cam, { cx: 960, cy: 540, zoom: 1,
  duration: 0.55, ease: "power3.inOut", onUpdate: applyCam }, "s5_hold");

window.__timelines["main"] = tl;
applyCam();   // 最初のフレームの保険：timeline が t=0 で止まっていると onUpdate は起動しない（§6.3）
```

カメラの予算はコードには書かず、ショットを並べるときに書く：隣り合うカメラの tween の開始の間隔 ≥2.6s、
15s の窓で ≤4-5 個、<1.25x の zoom は並べない（camera-language §0/§4.4）。

### 9.5 counter-transform · 追従する字幕/注記の文字サイズを一定に保つ

字幕と chrome は `#hud` に置くのが第一候補（カメラについて動かず、コストゼロ）。world の中に掛けて、
要素について動くが文字サイズは一定にしなければならない注記は、カメラの拡大縮小を逆に打ち消す：

```js
const counters = gsap.utils.toArray(".cam-counter");   // 文字サイズを一定にしたい注記
function applyCounter() {
  const inv = 1 / cam.zoom;
  counters.forEach((el) => { el.style.transform = `scale(${inv})`; });
}
```

`.cam-counter` 自身の登場のアニメーションは**子要素**に書き、counter の scale と transform を奪い合うのを避ける。

### 9.6 多層の parallax · すべて cam から導く

層ごとに独立した tween は与えず、速度係数を同じカメラの移動量にかける（層間の係数比 ≥2 倍、≤4 層、
camera-language §8.1）ので、自然に同期し、自然に seek-safe：

```js
const LAYERS = [
  { el: document.querySelector("#bg"),  k: 0.35 },
  { el: document.querySelector("#mid"), k: 0.7  },
  { el: document.querySelector("#fg"),  k: 1.4  },
];
function applyParallax() {
  const dx = 960 - cam.cx, dy = 540 - cam.cy;    // カメラの移動量
  LAYERS.forEach(({ el, k }) => {
    el.style.transform = `translate(${dx * k}px, ${dy * k}px)`;
  });
}
// applyParallax() を applyCam() の末尾に足せばよい
```

### 9.7 Camera Rig のセルフチェック（§8 のリストに追加）

- [ ] カメラの tween は cam の proxy だけを動かし、`#world` の中の要素にカメラの tween が触れていないか？
- [ ] timeline を登録したあと最初のフレームの `applyCam()` を補ったか？
- [ ] 3D の文字のクローズアップに CSS の `zoom` を使い、`scale()` の拡大でぼけていないか？
- [ ] `zoom` 属性は `#world` にだけ出てくるか（reflow の例外を広げない）？
- [ ] 寄り引きの長さはすべて `zoomDur()` から来て、手で書いた定数がないか？
- [ ] カーテンコールの引きの後に ≥0.8s の tween のない全景の hold があるか？
