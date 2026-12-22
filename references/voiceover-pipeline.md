# Voiceover Pipeline · ナレーション駆動のアニメーション

> アニメーションを「無音の画面 + 後からナレーション」から「**先にナレーション原稿があり、音声の実測の長さで画面を駆動する**」ワークフローへ格上げする。
> 対象：5〜20 分のコンセプト解説動画、チュートリアル動画、長編の知識解説。
>
> `references/animation-best-practices.md` と組み合わせて使う——このファイルは **ナレーションと画面をどう合わせるか** を扱い、
> animation-best-practices は **各フレームの画面をどう動かすか** を扱う。
>
> **nop-design での注意**：音声合成サービスは同梱していません。ナレーション音声はユーザーが用意します（自分の録音、または好きな音声合成サービスで作ったファイル）。`narrate-pipeline.mjs` はその音声から実測でタイムラインを作り、外部には何も送りません。下の「音声の用意」を参照。

---

## 🛑 鉄則 · コードを 1 行書く前に必ず読む

> **何度強調しても足りない：ナレーション付きアニメーションの失敗パターン #1 は、ナレーション付きの PowerPoint になってしまうこと。**

### 第 1 条 · 映像全体は 1 つの連続した動きの物語で、独立した場面の集まりではない

PowerPoint は 7 枚のスライド。私たちが作るのは **X 分間続く 1 本の映画**。

**立場の切り替え**：
- ❌ あなたは「7 つの scene の内容を作っている」のではない
- ✅ あなたは「画面の上で 1 つか数個の hero element に X 分間の芝居をさせている」

**視覚の骨格 = 映像全体を貫く 1 つか数個の hero element**：
- t=0 で登場し、最後まで退場しない
- 各 cue はその**状態の変化**（位置 / 大きさ / 色 / 透視 / 形）で、「新しい要素に替える」ことではない
- scene の境界は台本にはあるが、**画面にはあるべきではない**——観る人には「これは 3 つ目の scene だ」とわからず、ひと続きの動きだけが見える

**反例（このスキル v1 の実戦での失敗 · 2026-05-10）**：
- 7 つの `<Scene>` がそれぞれ独立した layout で、scene の切り替え = ページ全体の opacity 1→0 で次のページへ
- 各 cue = `opacity: p, transform: translateY((1-p)*30px)`（fade-up の単調な使い回し）
- 結果：観た人の第一声は「keynote を 1 枚ずつめくっているみたい」で、映像全体の質感はゼロに

**正しいパターン**：
- 1〜2 個の hero element を選ぶ（この記事の demo なら「md」「html」の 2 つの文字列を骨格に選ぶべき）
- この 2 つの文字列は**冒頭から最後まで**ずっと画面にある
- 各「scene」は実際には hero element の 1 回の状態の変化
  - opening：2 つの文字列が画面中央で対峙する
  - md-side：md が大きく太くなって画面を占め、html は隅の小さな文字に下がる。データが md の周りに流れ込む
  - html-side：html が主役に反転し、md は隅に下がる
  - the-real-question：2 つの文字列が中央に戻るが、間に「≠」の区切りが現れる
  - the-split：2 つの文字列が両側へ押し広げられ、中央の空白が広がる
  - activity-proof：2 つの文字列が timeline の上で交互に点滅する
  - closing：2 つの文字列が最終的な答えの位置に落ち着く
- こうすれば映像全体は「md と html が画面で X 分間芝居をした」ものになり、独立した 7 枚の PPT にはならない

**最小の実装の骨組み**（そのまま写して直す）：

```jsx
// ── Step 1: 各 scene での hero の目標の状態（位置/大きさ/不透明度）を定義する ──
const HERO_KEYS = {
  opening:    { md: { x: 50, y: 35, scale: 1.0, opacity: 1 }, html: { x: 50, y: 65, scale: 1.0, opacity: 1 } },
  'md-side':  { md: { x: 78, y: 50, scale: 1.6, opacity: 1 }, html: { x: 92, y: 8,  scale: 0.25, opacity: 0.4 } },
  'html-side':{ md: { x: 8,  y: 8,  scale: 0.25, opacity: 0.4 }, html: { x: 22, y: 50, scale: 1.6, opacity: 1 } },
  // ... 段ごとに 1 つの entry。連続した動きは前の段の final → この段の from
};

// ── Step 2: easing + lerp のツール ──
const expoOut = t => t === 1 ? 1 : 1 - Math.pow(2, -10 * t);
const lerp = (a, b, t) => a + (b - a) * t;
const lerpPos = (from, to, t) => ({
  x: lerp(from.x, to.x, t), y: lerp(from.y, to.y, t),
  scale: lerp(from.scale, to.scale, t),
  opacity: lerp(from.opacity ?? 1, to.opacity ?? 1, t),
});

// ── Step 3: HeroAnchor コンポーネント —— <NarrationStage> の直下の子に置き、<Scene> には入れない ──
const HeroAnchor = () => {
  const { time, scene, timeline } = useNarration();
  if (!scene) return null;
  const idx = timeline.scenes.findIndex(s => s.id === scene.id);
  const prevId = idx > 0 ? timeline.scenes[idx - 1].id : scene.id;
  const from = HERO_KEYS[prevId];
  const to   = HERO_KEYS[scene.id];

  // 段の最初の ~45% の時間で prev の状態からこの段の状態へ morph し、残りは hold
  const transitionDur = Math.min(2.0, scene.duration * 0.45);
  const t = expoOut(Math.min(1, (time - scene.start) / transitionDur));
  const md   = lerpPos(from.md,   to.md,   t);
  const html = lerpPos(from.html, to.html, t);

  // subtle な breathing を加えて、どのフレームにも動きがあるようにする（鉄則の第 3 条に対応）
  const breath = 1 + Math.sin(time * 0.6) * 0.012;

  const renderHero = (label, pos, color) => (
    <div style={{
      position: 'absolute', left: `${pos.x}%`, top: `${pos.y}%`,
      transform: `translate(-50%, -50%) scale(${pos.scale * breath})`,
      opacity: pos.opacity, color, fontSize: 360, fontWeight: 800,
      lineHeight: 1, willChange: 'transform, opacity', pointerEvents: 'none',
    }}>{label}</div>
  );
  return <>
    {renderHero('md',   md,   '#1B4965')}
    {renderHero('html', html, '#C04A1A')}
  </>;
};

// ── Step 4: メインのコンポーネント —— hero は NarrationStage の子、scene 内の補助要素は別に管理 ──
const App = () => (
  <NarrationStage timeline={TIMELINE} audioSrc="_narration/voiceover.mp3" width={1920} height={1080}>
    <HeroAnchor />  {/* ← scene をまたいで存在し続ける、映像全体の視覚の骨格 */}
    {/* scene 内の補助要素は useSceneFade で柔らかくフェードさせ、ハードカットしない */}
    <MdSideAux />
    <HtmlSideAux />
    {/* ... */}
  </NarrationStage>
);
```

### 第 2 条 · 場面の間を「ハードカット」してはならない

| 誤ったパターン（PowerPoint slop） | 正しいパターン（映画的） |
|---|---|
| scene A 全体が `opacity 1→0`、同時に scene B が `opacity 0→1` | scene A の核となる要素が B へ **morph して入る**（位置/大きさ/色がなめらかに変わる） |
| scene ごとに独立した layout で、要素が現れては消える | 要素は画面に**存在し続け**、位置と形だけが変わる |
| `keepMounted=false` で、scene の切り替えの瞬間にコンポーネントがアンマウントされる | hero には `keepMounted=true` を使い、scene をまたいで DOM ノードを共有する |
| 字幕のバー/データカードがそれぞれ fade in fade out する | 字幕のバーは画面で唯一の「hero でない」登場で、hold したあと **hero の動きと一緒に退場する** |

実装の面では：
- **scene をまたぐ共有要素** → hero を `<NarrationStage>` の直下の子に上げ、**どの `<Scene>` にも入れない**
- `useNarration()` hook で hero の中から `time`、`scene`、`isCueTriggered` を読み、現在の時間から自分で形を決める
- `<Scene>` はその段にだけ現れる補助要素（データカード、引用ブロックなど）の管理だけに使い、**それらの補助要素もハードカットしない**——登場は expoOut + stagger、退場は fade overlap で次の段と重ねる

### 第 3 条 · どのフレームの画面にも動きがなければならない

**セルフチェックの方法**：録画の中から**任意の 1 フレーム**を切り出す（cue が起動したその 1 秒ではなく）。
- 画面が「**完全に静止している**」ように見えたら → 誤り。下地の動きを足しに戻る（background drift / hero の subtle な scale / camera pan / parallax）
- 常に**下地の動き**が 1 つ走っている（焦点でなくても）：
  - hero element の `scale: 1 ↔ 1.02` の 5 秒の呼吸のループ
  - 背景の `translateX: 0 ↔ -20px` のゆっくりした漂い
  - データカードは登場後に `translateY` のわずかな揺れ（Perlin noise）を残す
- 完全に静止した画面 = PowerPoint slop

### 第 4 条 · Easing / Stagger / Hold は最低ライン

| 項目 | 必須 | 禁止 |
|---|---|---|
| Easing | `expoOut` を主軸（`cubic-bezier(0.16, 1, 0.3, 1)`）、強調には `overshoot`、定位置には `spring` | `linear`、`ease`、CSS の既定 |
| 複数の要素の登場 | 30ms の stagger（1 つずつ 30ms 遅れて入る） | 一斉に全部出す |
| 鍵となる cue の前 | 0.3〜0.5s hold して観る人に「見せる」（前の段の要素を先に 0.3s 静止させてから cue を起動） | 1 段話し終えたら継ぎ目なく次の段へ切る |
| 締め | ぴたりと止め、最後のフレームを 1s hold | fade to black |

詳しい規則は `animation-best-practices.md` の §1-§4 を参照。

### セルフチェック · 最初の観客の反応

できたら、まだ見ていない人に見せる（か、自分で 24 時間後に見直す）。**その人の第一声**は何か？

| 反応 | 評価 | 行動 |
|---|---|---|
| 「ナレーション付きの PPT だ」 | 失敗 | 作り直す |
| 「声に合わせて画面が切り替わっている」 | 不合格 | 連続した物語が欠けている。hero element がないか、貫かれていない |
| 「これは動いている」 | 合格 | だが記憶に残る点がない |
| 「最後まで見たい」 | 良 | リズムは合っている |
| 「この部分をスクリーンショットしたい」 | great | 達成した |

---

## ワークフロー（概要）

```
                ┌──────────────────────────┐
                │  ナレーション原稿 .md    │
                │（## scene + [[cue:xx]]   │
                │  で鍵となる文に印）      │
                └──────────────┬───────────┘
                               │
                  narrate-pipeline.mjs
                               │
                               ▼
            ┌──────────────────────────────┐
            │ voiceover.mp3（つないだ全体）│
            │ timeline.json（実測の長さ）  │
            └──────────────┬───────────────┘
                           │
              ┌────────────┴────────────┐
              ▼                         ▼
    ┌─────────────────┐      ┌──────────────────┐
    │ HTML アニメ      │      │ MP4 の録画 + ミックス │
    │ (NarrationStage)│      │ render-narration │
    │ 再生時に audio と│      │ → 最終公開用 MP4 │
    │ 同期            │      │                  │
    └─────────────────┘      └──────────────────┘
       納品形態 1                納品形態 2
```

## ナレーション原稿の形式

プロジェクトのフォルダのどこに置いてもよく、ファイル名は `script.md` を勧める：

```markdown
---
title: LLM とは
gap: 0.4             # 段の間の無音の秒数。既定 0.3
---

## intro
こんにちは。今日は 5 分で LLM が何かをはっきり説明します。

## what-is
LLM は Large Language Model の略で、[[cue:bigmodel]]数千億のパラメータを持つニューラルネットワークです。
本質は、文章のしりとりの予測器です。

## demo
たとえば「今日の天気は」と入力すると、[[cue:input]]モデルは次に来る語として最もありそうなものを予測します。
[[cue:predict]]「いいね」かもしれないし、「まあまあ」かもしれません。
```

**規則**：
- 段の見出し `## scene-id` は英字/数字 + ハイフン（`## what-is`、`## scene-1` など）
- `[[cue:xx]]` は**鍵となる文の途中**に置く——スクリプトの実行時にその位置でテキストが切られ、cue の直後の瞬間が画面の起動点になる
- cue id はアニメーションの HTML で `<Cue id="xx">` で受ける
- ナレーションを書くときは**リズム + 短い文**に注意する。長い文は読み上げると平板になる

## timeline.json schema

```ts
{
  title: string,
  gap: number,
  totalDuration: number,        // voiceover.mp3 全体の実測秒数
  voiceover: 'voiceover.mp3',   // timeline.json からの相対パス
  scenes: [
    {
      id: string,
      start: number,            // 全体の音声の中でこの段が始まる時刻
      end: number,
      duration: number,
      audio: 'audio/<id>.mp3',  // この段単独の音声（区切りごとの音声はつないだ後）
      text: string,             // [[cue:xx]] の印を取り除いた段全体のテキスト
      // chunks は字幕表示の元——各 chunk は cue で切られた区切りで、時間の窓を持つ（区切りごとの音声なら実測、段の音声なら文字数比の推定）
      chunks: [
        {
          text: string,            // 区切りのテキスト
          start: number,           // 段の中での相対時間
          end: number,
          absoluteStart: number,   // トラック全体での絶対時間（voiceover.mp3 に揃う）
          absoluteEnd: number,
          // words: 字単位のタイムスタンプ。ユーザー提供の音声からは得られないため nop-design では常に空配列
          words: [
            { text: string, start: number, end: number, absoluteStart: number, absoluteEnd: number }
          ],
        }
      ],
      cues: [
        {
          id: string,
          offset: number,       // 段の中での相対時間
          absoluteTime: number, // 全体のタイムラインでの絶対時間
        }
      ]
    }
  ]
}
```

`absoluteTime` と `absoluteStart/End` の精度は音声の用意の仕方で決まる：**区切りごとの音声**（`<scene-id>-1.mp3`、`-2.mp3` …）を置けば、各区切りの実測時間を足し合わせるので正確。**段ごとの音声**（`<scene-id>.mp3`）だけなら、段の実測時間を文字数の比率で配分した推定値になる。cue に画面を厳密に合わせたい段は区切りごとに用意する。

## 字幕（Subtitles）

> **字幕は既定で付ける**——長いナレーション動画に字幕がないと、視聴維持率が大きく下がる。NarrationStage は `<Subtitles />` をそのまま使える形で提供している。

### 使い方（1 行）

```jsx
const { NarrationStage, Subtitles } = NarrationStageLib;
<NarrationStage timeline={TIMELINE} audioSrc="...">
  {/* あなたの hero / scene の内容 */}
  <Subtitles />  {/* ← timeline.scenes[].chunks から再生中のテキストを自動で取る */}
</NarrationStage>
```

### 視覚の規則（動画サイト風 · 反 PowerPoint）

| 項目 | 規則 | 反例 |
|---|---|---|
| 背景 | **背景なし**（黒い帯も backdrop-blur も使わない）| 半透明の黒地 + blur = 字幕の帯が画面を押さえつける = PPT 感 |
| 文字色 | **明るい地には濃い墨色 `#1a1a1a` + 白い光のにじみ**、暗い地には白い文字 + 黒い光のにじみ | 明るい地に白い文字 + 黒い縁取り = 文字がつぶれる |
| 文字サイズ | 32px（1080p の動画）| <24px は読めない、>40px は主な視覚を奪う |
| 書体 | `Hiragino Sans` / `Noto Sans JP`（サンセリフ、動画字幕の標準）| セリフ体 = 映画の字幕のよう |
| 位置 | bottom: 90px（端に付けない）| 下端に貼り付くと安っぽい |
| 1 行の長さ | **≤ 12〜13 字**（和欧混在のときは英字を 0.5 字と数える）| 1 行 15 字を超えるとスマートフォンで読み切れない |
| 文を切る規則 | **句点をまたいで切らない**：まず `。！？` で文を切り、各文を `，、；：` で ≤maxLen にまとめる | 字数で機械的に切り、「これはよい」を「これはよ」+「い」に切ってしまう |

`<Subtitles />` は既定で上の規則で動き、props を渡す必要はない。暗い地の場面：`<Subtitles color="#fff" haloColor="rgba(0,0,0,0.85)" />`。

### カラオケモード（字単位のハイライト）

```jsx
<Subtitles karaoke />                          {/* 読んでいる字がブランドのオレンジ #e8590c に変わる */}
<Subtitles karaoke karaokeColor="#0a84ff" />   {/* ハイライト色をカスタム */}
```

- timeline の chunks にある `words` の字単位のタイムスタンプに依存する。nop-design の `narrate-pipeline.mjs` はユーザー提供の音声から字単位の時刻を取れないため、`words` は常に空で、下のフォールバック（chunk 単位の字幕）になる。字単位の時刻を持つ timeline.json を別の手段で作れば使える
- 1 行全体を表示し、1 字ずつ色を変える。行の分け方は ≤maxLen + 句点をまたがない規則を再利用する（words から行を組むので発音と厳密に揃う）
- chunk に words がないときは自動で普通の chunk モードにフォールバックし、呼び出し側は判断しなくてよい

### 文を切るアルゴリズム（narration_stage.jsx に組み込み済み）

```js
splitChunkToLines(text, maxLen = 13)
// 1. 強い句読点で文を切る（。！？\n）
// 2. 各文が ≤ maxLen ならそのまま残す
// 3. そうでなければ弱い句読点（，、；：）で切り分け、≤ maxLen にまとめる
// 4. 最後の手段として機械的に切る（まれ）
// 和欧混在：英字/数字は視覚の幅を 0.5 字と数える
```

chunk を切ったあと、ある行が明らかに長すぎたり短すぎたりするなら、**ナレーション原稿の cue の位置を直す**（cue で段をもっと細かく切る）。フロントエンドで文を切る論理をいじらないこと。

## NarrationStage API

```jsx
import 'assets/narration_stage.jsx';
const { NarrationStage, Scene, Cue, useNarration } = NarrationStageLib;

<NarrationStage
  timeline={TIMELINE}                  // timeline.json の内容
  audioSrc="_narration/voiceover.mp3"  // 現在の HTML からの相対パス
  width={1920} height={1080}
  background="#f5f1e8"
  controls={true}                      // 再生時に下部の再生バーを表示
>
  {/* hero element：scene をまたいで存在し続ける —— NarrationStage の直下の子に置く */}
  <HeroAnchor />

  {/* scene 内の補助要素：その段にだけ現れる */}
  <Scene id="intro">
    <Cue id="bigmodel">{(triggered, progress) => (
      <SomeElement style={{ opacity: progress }} />
    )}</Cue>
  </Scene>
</NarrationStage>
```

**Hooks**：
- `useNarration()` は `{ time, scene, sceneTime, isCueTriggered, cueProgress }` を返す
- カスタムのコンポーネントの中で直接読め、props を渡す必要はない

**Scene コンポーネント**：
- 既定では `scene.id === id` のときだけマウントされる
- `keepMounted` を付けるとマウントされ続ける（scene をまたいでアニメーションを連続させるときに使う）

**Cue コンポーネント**：
- children は `(triggered, progress) => ReactNode` でなければならない
- progress は cue の起動後に 0→1 へ進む値（既定は 0.6s の ramp）

## 時間の源（2 系統）

NarrationStage は `window.__recording` を自動で検出する：
- **再生モード**（既定）：audio 要素の currentTime に従い、ユーザーの一時停止やドラッグでの seek にも同期する
- **録画モード**（render-video.js が `window.__recording = true` を設定）：rAF の wall-clock で 0 から自走し、render-video.js がリセットするための `window.__seek(t)` を公開する

## 3 つのスクリプト

| スクリプト | 入力 | 出力 |
|---|---|---|
| `scripts/narrate-pipeline.mjs` | ナレーション原稿 .md + ユーザーが用意した音声（`--audio-dir`） | voiceover.mp3 + timeline.json |
| `scripts/mix-voiceover.sh` | 動画 + voiceover.mp3 [+ BGM] | 音声付きの MP4 |
| `scripts/render-narration.sh` | ナレーションの HTML + timeline.json | 最終の MP4（録画 + ミックスを一括で）|

## 音声の用意

`--audio-dir` で指定したディレクトリに、原稿の段 ID と同じ名前で音声ファイルを置く（mp3 / wav / m4a。どれも 24kHz モノラル mp3 に変換してからつなぐ）。

```
voice/
  intro.mp3          段ごと：cue の時刻は文字数比で推定
  what-is-1.mp3      区切りごと：[[cue:…]] で区切った順に 1 から。段のすべての区切りがそろえば実測
  what-is-2.mp3
```

- 録音するときは原稿を見ながら区切りごとに止めて書き出すと、cue が正確になる。
- 音声合成サービスを使う場合は、そのサービスの規約・料金・データの扱いをユーザーが確認する。nop-design のスクリプトは外部に何も送らない。
- 音声がそろっていない段があると、処理を始める前にどの段が足りないかを表示して止まる。

## 標準のワークフロー（10 ステップ）

1. **ナレーション原稿を書く**：ナレーション原稿はソースコード。まず話す内容を通しで書き切り、段の見出し `## scene-id` を付け、鍵となる文の前に `[[cue:xx]]` を入れる
2. **用意した音声でタイムラインを作る**：`node scripts/narrate-pipeline.mjs --script script.md --audio-dir voice/ --out-dir _narration`
3. **voiceover.mp3 を通しで聴く**：リズムが合わなければ原稿を直しに戻る。**このステップが映像全体の品質の上限を決める**
4. **🛑 設計の前に鉄則に答える**：hero element は何か？ 各段でどんな状態か？ 場面をまたいでどう morph するか？ 答えられないならコードを書かない
5. **アニメーションの HTML を書く**：NarrationStage + 1 つか数個の hero element に scene をまたいで芝居をさせる
6. **再生してプレビュー**：ブラウザで HTML を開き、▶ Play を押して、画面とナレーションの同期を聴く
7. **最初の観客のセルフチェック**：上の「セルフチェック · 最初の観客の反応」の表で採点する。失敗なら Step 4 に戻ってやり直す
8. **動画を録る**：`bash scripts/render-narration.sh demo.html --timeline=_narration/timeline.json`（無音の MP4 を自動で録り + voiceover を混ぜる）
9. **BGM は任意**：render-narration に `--bgm=<自前の音源>` を加えるか、音源を `assets/audio/bgm-<mood>.mp3` に置いてから `--bgm-mood=<mood>` を使う（nop-design は音源を同梱しない）
10. **納品**：ブラウザの HTML（リアルタイムのデモ用）+ 最終の MP4（公開用）

## 異常時の対処

| 問題 | 解決 |
|---|---|
| 「音声ファイルがない段」で止まる | `--audio-dir` に `<scene-id>.mp3` か区切りごとのファイルを置く（段 ID は原稿の `## ` の名前） |
| cue の位置がずれる | 段ごとの音声は文字数比の推定。その段を区切りごとの音声に分ける |
| cue の absoluteTime が不正確 | 段の中の区切りをつなぐときに ffmpeg に問題がある → mp3 のエンコードが揃っているか確認する |
| 録画の結果に黒い画面がある | render-video.js が `window.__ready` の合図を受け取れていない → NarrationStage が正しくマウントされているか確認する |
| 録画の画面がカクつく | アニメーションに重い layout がある（大量の box-shadow / blur）→ 簡略化するか事前に合成する |
| 再生時に音と画面がずれる | audio 要素の読み込みが遅い → `preload="auto"` を付けるかローカルで事前に読み込む |

## このパイプラインを使わないとき

- **<60s の短いアニメーション**：無音のアニメーションを作ってから音声を付ける（`mix-voiceover.sh` で用意した音声を重ねる）だけでよく、timeline で駆動する必要はない
- **BGM だけの動画**：`add-music.sh --music=<自前の音源>` で BGM を付ける

---

**最後にもう一度**：コードを書く前に鉄則に戻る。**ナレーション付きの PowerPoint を作らない**。
