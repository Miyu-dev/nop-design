# Animations：タイムラインのアニメーションエンジン

アニメーション/モーションデザインの HTML を作るときに読む。原理、使い方、典型的なパターン。

## 核となるパターン：Stage + Sprite

このアニメーションの仕組み（`assets/animations.jsx`）は、タイムラインで駆動するエンジンを提供する：

- **`<Stage>`**：アニメーション全体のコンテナ。auto-scale（ビューポートに合わせる）+ scrubber + play/pause/loop の操作を自動で提供する
- **`<Sprite start end>`**：時間の区間。Sprite は `start` から `end` までの間だけ表示される。中では `useSprite()` hook で自分のローカルな進捗 `t` (0→1) を読める
- **`useTime()`**：現在の全体の時間（秒）を読む
- **`Easing.easeInOut` / `Easing.easeOut` / ...**：イージング関数
- **`interpolate(t, from, to, easing?)`**：t に応じて補間する

このパターンは Remotion/After Effects の考え方を参考にしているが、軽量で依存がない。

## 書き出し

```html
<script type="text/babel" src="animations.jsx"></script>
<script type="text/babel">
  const { Stage, Sprite, useTime, useSprite, Easing, interpolate } = window.Animations;

  function Title() {
    const { t } = useSprite();  // ローカルな進捗 0→1
    const opacity = interpolate(t, [0, 1], [0, 1], Easing.easeOut);
    const y = interpolate(t, [0, 1], [40, 0], Easing.easeOut);
    return (
      <h1 style={{ 
        opacity, 
        transform: `translateY(${y}px)`,
        fontSize: 120,
        fontWeight: 900,
      }}>
        Hello.
      </h1>
    );
  }

  function Scene() {
    return (
      <Stage duration={10}>  {/* 10 秒のアニメーション */}
        <Sprite start={0} end={3}>
          <Title />
        </Sprite>
        <Sprite start={2} end={5}>
          <SubTitle />
        </Sprite>
        {/* ... */}
      </Stage>
    );
  }

  const root = ReactDOM.createRoot(document.getElementById('root'));
  root.render(<Scene />);
</script>
```

## よく使うアニメーションのパターン

### 1. Fade In / Fade Out

```jsx
function FadeIn({ children }) {
  const { t } = useSprite();
  const opacity = interpolate(t, [0, 0.3], [0, 1], Easing.easeOut);
  return <div style={{ opacity }}>{children}</div>;
}
```

**範囲に注意**：`[0, 0.3]` は sprite の最初の 30% の時間でフェードインを終え、その後は opacity=1 を保つという意味。

### 2. Slide In

```jsx
function SlideIn({ children, from = 'left' }) {
  const { t } = useSprite();
  const progress = interpolate(t, [0, 0.4], [0, 1], Easing.easeOut);
  const offset = (1 - progress) * 100;
  const directions = {
    left: `translateX(-${offset}px)`,
    right: `translateX(${offset}px)`,
    top: `translateY(-${offset}px)`,
    bottom: `translateY(${offset}px)`,
  };
  return (
    <div style={{
      transform: directions[from],
      opacity: progress,
    }}>
      {children}
    </div>
  );
}
```

### 3. タイピングの効果（⚠️ まず 2 つの場面を区別し、1 文字ずつ跳ねさせない）

一定の速さで 1 文字ずつ出る Typewriter は公式の悪い例（best-practices の「AI slop」一覧：古い映画の字幕のよう）。内容に応じて正解を選ぶ：

- **AI の出力**（token がストリームで湧き出る）→ Chunk Reveal：不規則なかたまりで湧き出す。`animation-best-practices.md` §4.5 / `gsap-recipes.md` §3.4 を参照
- **ユーザーの入力**（人が入力欄でタイプする）→ 1 文字 3f + カーソルは点灯から点滅へ + ときどきバックスペース。`ui-demo-animation.md` の 8 つの型 ③ を参照

### 4. 数字のカウント

```jsx
function CountUp({ from = 0, to = 100, duration = 0.6 }) {
  const { t } = useSprite();
  const progress = interpolate(t, [0, duration], [0, 1], Easing.easeOut);
  const value = Math.floor(from + (to - from) * progress);
  return <span>{value.toLocaleString()}</span>;
}
```

### 5. 段階を追った説明（典型的な教育アニメーション）

```jsx
function Scene() {
  return (
    <Stage duration={20}>
      {/* Phase 1: 問題を示す */}
      <Sprite start={0} end={4}>
        <Problem />
      </Sprite>

      {/* Phase 2: 考え方を示す */}
      <Sprite start={4} end={10}>
        <Approach />
      </Sprite>

      {/* Phase 3: 結果を示す */}
      <Sprite start={10} end={16}>
        <Result />
      </Sprite>

      {/* 全編で表示する字幕 */}
      <Sprite start={0} end={20}>
        <Caption />
      </Sprite>
    </Stage>
  );
}
```

## Easing 関数

あらかじめ用意した easing curves：

| Easing | 性質 | 使いどころ |
|--------|------|------|
| `linear` | 等速 | スクロールする字幕、続くアニメーション |
| `easeIn` | 遅→速 | 退場して消える |
| `easeOut` | 速→遅 | 登場して現れる |
| `easeInOut` | 遅→速→遅 | 位置の変化 |
| **`expoOut`** ⭐ | **指数的な減速** | **Anthropic 級の主要な easing**（物理的な重み）|
| **`overshoot`** ⭐ | **弾んで戻る** | **Toggle / ボタンが弾む / 強調するインタラクション** |
| `spring` | ばね | インタラクションのフィードバック、図形が定位置に戻る |
| `anticipation` | 先に逆へ、それから正方向へ | 動作の強調 |

**既定の主要な easing は `expoOut`**（`easeOut` ではない）—— `animation-best-practices.md` §2 を参照。
登場は `expoOut`、退場は `easeIn`、toggle は `overshoot`——Anthropic 級のアニメーションの基本法則。

## リズムと長さのガイド

### マイクロインタラクション（0.1〜0.3 秒）
- ボタンの hover
- カードの expand
- Tooltip の表示

### UI のトランジション（0.3〜0.8 秒）
- ページの切り替え
- モーダルの表示
- リストに item が加わる

### 物語のアニメーション（1 区切り 2〜10 秒）
- 概念説明の 1 つの phase
- データのグラフの reveal
- 場面の切り替え

### 1 区切りの物語のアニメーションは最長でも 10 秒
人の注意力には限りがある。10 秒で 1 つのことを語り、語り終えたら次へ。

## アニメーションを設計するときの考える順番

### 1. まず内容/物語、それからアニメーション

**誤り**：先に派手なアニメーションを作りたいと思い、そこに内容を詰め込む
**正しい**：まず伝えたい情報をはっきりさせ、アニメーションの手段でその情報に奉仕する

アニメーションは**信号**であって**装飾**ではない。fade-in が強調するのは「ここが重要、見て」——何もかも fade-in させると信号が効かなくなる。

### 2. Scene ごとにタイムラインを書く

```
0:00 - 0:03   問題が現れる（fade in）
0:03 - 0:06   問題を拡大/展開（zoom+pan）
0:06 - 0:09   解決策が現れる（slide in from right）
0:09 - 0:12   解決策を展開して説明（typewriter）
0:12 - 0:15   結果のデモ（counter up + chart reveal）
0:15 - 0:18   一言でまとめる（static、3 秒読ませる）
0:18 - 0:20   CTA または fade out
```

タイムラインを書き終えてからコンポーネントを書く。

### 3. 素材を先に

アニメーションで使う画像/アイコン/フォントは**先に**用意する。描いている途中で素材を探しに行かない——リズムが途切れる。

## よくある問題

**アニメーションがカクつく**
→ 主に layout thrashing。`transform` と `opacity` を使い、`top`/`left`/`width`/`height`/`margin` は動かさない。ブラウザは `transform` を GPU で加速する。

**アニメーションが速すぎて見えない**
→ 人が漢字 1 文字を読むのに 100〜150ms、1 語に 300〜500ms かかる。文字で物語を語るなら、1 文に少なくとも 3 秒は残す。

**アニメーションが遅すぎて退屈**
→ 面白い見た目の変化を密にする。静止画面が 5 秒を超えると退屈になる。

**複数のアニメーションが影響し合う**
→ CSS の `will-change: transform` でこの要素が動くことをブラウザに先に伝え、reflow を減らす。

**動画として録画する**
→ スキル同梱のツールチェーンを使う（1 つのコマンドで 3 つの形式を出す）：`video-export.md` を参照
- `scripts/render-video.js` — HTML → 25fps MP4（Playwright + ffmpeg）
- `scripts/convert-formats.sh` — 25fps MP4 → 60fps MP4 + 最適化した GIF
- もっと正確なフレームのレンダリングが欲しい？render(t) を純粋関数にする。`animation-pitfalls.md` 第 5 項を参照

## 動画ツールとの連携

このスキルが作るのは**HTML のアニメーション**（ブラウザで動くもの）。最終的な成果物を動画素材にするなら：

- **短いアニメーション/コンセプトのデモ**：ここでの方法で HTML アニメーションを作る → 画面録画
- **長尺の動画/物語**（5〜20 分のナレーション付き）：`references/modules/motion.md` のナレーション駆動の流れ（`voiceover-pipeline.md`）を使い、他のツールには回さない
- **モーショングラフィックス**：専門の After Effects/Motion Canvas のほうが向いている

## 物理的なアニメーション（spring / decay）が必要なとき

Popmotion は入れない（CDN は制限されたネットワークでは必ず落ち、自己完結の原則に反する。`animation-pitfalls.md` #17 を参照）。spring が必要なら GSAP を使う：`elastic.out` / `back.out` と独自の springEase の対応は `gsap-recipes.md` §1.2 を参照。着地の余震は dampedSettle の閉じた解を使う（`camera-language.md` §9）。
