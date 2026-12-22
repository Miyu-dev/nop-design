# Cinematic Patterns · Workflow Demo の Best Practice

> 「PPT のアニメーション」から「発表会級の cinematic」へ格上げする 5 つの鍵となる pattern。
> 2026-04 の「スキルについて話そう」deck の 2 つの cinematic demo（Nuwa workflow + Darwin workflow）から抽出し、実測で再現できる。

---

## 0 · この文書が解決する問題

「ワークフローを見せるデモのアニメーション」を作る必要があるとき（典型的な場面：スキルのワークフロー、製品の onboarding、API 呼び出しの流れ、エージェントのタスク実行）、よくあるやり方は 2 つ：

| パラダイム | どんな姿か | 結果 |
|---|---|---|
| **PPT のアニメーション**（悪い） | step 1 fade in → step 2 fade in → step 3 fade in、4 つの box を同じ画面に並べる | 観る人は「PPT に fade を付けただけ」と感じ、wow moment がない |
| **Cinematic**（良い） | scene-based。一度に 1 つのことだけに focus し、scene の間は dissolve / focus pull / morph | 観る人は「製品発表会の一場面だ」と感じ、スクリーンショットを撮って共有したくなる |

違いの根源は**アニメーションの技術ではなく**、**物語のパラダイム**。この文書は前者から後者へどう格上げするかを扱う。

---

## 1 · 5 つの核となる pattern

### Pattern A · Dashboard + Cinematic Overlay の 2 層構造

**問題**：単純な cinematic は既定で黒画面 + ▶ ボタン 1 つで、ユーザーがこのページを開いても押さなければ何も見えない。

**解決**：
```
DEFAULT の状態 (常に表示)：完全な静止した workflow dashboard
  └── 観る人はこのスキル / ワークフローがどう動くかをひと目で理解できる

POINT ▶ で起動 (overlay が浮かび上がる)：22 秒の cinematic
  └── 終わったら自動で DEFAULT に fade で戻る

```

**実装の要点**：
- `.dash` は既定で visible、`.cinema` は既定で `opacity: 0; pointer-events: none`
- `.play-cta` は右下の金色の小さなボタン（中央の大きな覆いではない）
- クリック → `cinema.classList.add('show')` + `dash.classList.add('hide')`
- `requestAnimationFrame` で 1 回だけ走らせ（ループではない）、終わったら `endCinematic()` で状態を戻す

**反 pattern**：既定 = 中央の大きな ▶ overlay がすべてを覆い、押すまでページが空白。

---

### Pattern B · Scene-based, NOT Step-based

**問題**：アニメーションを「step 1 を表示 → step 2 を表示 → ...」に分けるのは PPT の発想。

**解決**：5 つの scene に分け、各 scene は**独立したショット**で、画面全体で 1 つのことだけに focus する：

| Scene の種類 | 役割 | 長さ |
|---|---|---|
| 1 · Invoke | ユーザーの入力で起動（ターミナルの typewriter）| 3-4s |
| 2 · Process | 核となるワークフローの可視化（独自の視覚言語）| 5-6s |
| 3 · Result/Insight | 抽出された鍵となる成果物（可視化）| 4-5s |
| 4 · Output | 実際の成果物の提示（ファイル / diff / 数字）| 3-4s |
| 5 · Hero Reveal | 締めの hero moment（大きな文字 + 価値の主張）| 4-5s |

**全体の長さ ≈ 22 秒**——これはテスト済みの黄金の長さ：
- 18 秒より短い：PM が乗ってくる前に終わってしまう
- 25 秒より長い：忍耐を失う
- 22 秒はちょうど「引っかける → 展開 → 締める → 印象を残す」に足りる

**実装の要点**：
- `T = { DURATION: 22.0, s1_in: [0, 0.7], s2_in: [3.8, 4.6], ... }` という全体のタイムライン
- 1 つの `requestAnimationFrame(render)` ですべての scene の opacity / transform を計算する
- setTimeout の連鎖を使わない（切れやすく、デバッグしにくい）
- Easing は必ず `expoOut` / `easeOut` / cubic-bezier を使い、**linear は禁止**

---

### Pattern C · デモごとの視覚言語は独立していなければならない

**問題**：1 つ目の cinematic を作った後、2 つ目で手を抜いて同じテンプレート（同じ orbit + pentagon + typewriter + hero の大きな文字）を使い回し、文言だけを替える。

**結果**：観る人は 2 つのスキルが「まったく同じ見た目」だと気づき、「この 2 つのスキルに違いはない」と言っているのと同じになる。

**解決**：ワークフローごとに核となる比喩が違えば、視覚言語も違わなければならない。

**対照の事例**：

| 観点 | Nuwa（人物を蒸留する）| Darwin（スキルを最適化する）|
|---|---|---|
| 核となる比喩 | 集める → 抽出する → 書く | 循環 → 評価 → ラチェット |
| 視覚的な動き | 漂う / 放射 / pentagon | 循環 / 上昇 / 対比 |
| Scene 2 | 3D Orbit · 8 枚の資料が透視の楕円上を漂う | Spin Loop · token が 6 ノードの円環を 5 周する |
| Scene 3 | Pentagon · 5 つの token が中央から放射 | v1 vs v5 · 並べた diff（赤版 vs 金版） |
| Scene 4 | SKILL.md の typewriter | Hill-Climb · 全画面で曲線を描く |
| Scene 5 hero | 「21 分」のセリフ体の斜体の大きな文字 | 回る歯車 ⚙ + 「KEPT +1.1」の金色の tag |

**判断の基準**：文言を隠して映像だけを見て、どのデモか区別できるか？区別できないなら手抜き。

---

### Pattern D · 絵文字や手描きの SVG ではなく、AI が生成した本物らしい素材を使う

**問題**：3D orbit / gallery では素材の断片を漂わせる必要があるが、絵文字（📚🎤）は醜くブランドもなく、手描きの SVG の本の背表紙はいつまでも本物の本に見えない。

**解決**：画像生成スキルか `scripts/gen_image.py` で 4×2 グリッドの大きな画像（主題に関係する 8 つの物 · 白い地 · 60px の breathing space · unified style）を 1 枚作り、グリッドに沿って切り分けて（切り分けのツールは各自で用意）8 枚の独立した透過 PNG にする。

**Prompt の要点**（詳しい prompt のパターンは使う画像生成ツールの説明を参照）：
- IP の固定（"1960s Caltech archive aesthetic" / "Hearthstone-style consistent treatment"）
- 白い地（切り抜きやすい。灰色の地は雰囲気は良いが透過背景の切り抜きが難しい）
- 5×5 ではなく 4×2（最終行が圧縮されるバグを避ける）
- Persona finishing（"You are a Wired magazine curator preparing an exhibition photo"）

**反 pattern**：絵文字をアイコンにする、CSS のシルエットで製品画像の代わりにする。

---

### Pattern E · BGM + SFX の 2 トラック方式

**問題**：アニメーションだけで音がないと、観る人は無意識に「みすぼらしいデモだ」と感じる。

**解決**：BGM の長い音 + 11 個の SFX cues。

**汎用的な SFX の cue のレシピ**（ワークフローのデモ向け）：

| 時点 | SFX | 起動する場面 |
|---|---|---|
| 0.10s | whoosh | ターミナルが下から上がってくる |
| 3.0s | enter | typewriter が終わり、enter を押す |
| 4.0s | slide-in | scene 2 の要素の登場 |
| 5-9s × 5 回 | sparkle | 鍵となる過程の節目（世代ごと / token ごと / データ点ごと）|
| 14s | click | output の scene に切り替え |
| 17.8s | logo-reveal | hero reveal の瞬間 |
| typewriter | type | 2 文字ごとに 1 回（密度を上げすぎない）|

**帯域の分離**：BGM の volume 0.32（低域の下地のノイズ）、SFX の volume 0.55（中高域の punch）、sparkle 0.7（目立たせる）、logo-reveal 0.85（最も強い hero moment）。

**ユーザーの操作**：
- ▶ の起動用の覆いが必須（ブラウザの autoplay の制限）
- 右上に小さな mute ボタン（ユーザーがいつでも消音できる）
- 「このページを開いたら強制的に鳴る」ようにはしない

---

## 2 · 静止した Dashboard の設計の要点

Dashboard は 2 層構造の Layer 1 で、PM が ▶ を押さなくてもこのスキルを理解できる。

**レイアウト**：3 列のグリッド（または大 1 + 小 2）で、各 panel が 1 つの問いに答える：

| Panel の種類 | どんな問いに答えるか | 事例 |
|---|---|---|
| **Pipeline / Flow Diagram** | 「このスキルのワークフローは何か？」| Nuwa の 4 段階の pipeline · Darwin の autoresearch loop |
| **Snapshot / State** | 「実行して出てきた本物のデータはどんな姿か？」| Darwin の 8 次元の rubric の snapshot |
| **Trajectory / Evolution** | 「何度も実行するとどう変わるか？」| Darwin の 5 世代の hill-climb の曲線 |
| **Examples / Gallery** | 「これまでに何を生み出したか？」| Nuwa の 21 personas の gallery |
| **Strip · Example I/O** | 「何を入れると → 何が出るか」| Nuwa の example strip：`› nuwa ファインマンを蒸留 → feynman.skill (21 min)` |

**鍵となる制約**：
- 情報の密度は十分に（どの panel も差別化された情報を担う）
- ただしデータの slop を詰め込まない（どの数字にも意味がある）
- 配色は cinematic と一致させる（同じ色系統で、切り替えが唐突にならない）

---

## 3 · デバッグと開発のツール

長いアニメーションには必ず 3 つの dev ツールを付ける。そうしないとデバッグが破綻する。

### ツール 1 · `?seek=N` で N 秒目に止める

```js
const seek = parseFloat(params.get('seek'));
if (!isNaN(seek)) {
  started = true; muted = true;
  frozenT = seek;  // render() は elapsed ではなくこの t を使う
  cinema.classList.add('show'); dash.classList.add('hide');
}

// render() の中で：
let t = frozenT !== null ? frozenT : (elapsed % T.DURATION);
```

使い方：`http://.../slide.html?seek=12` で再生を待たずに 12 秒目の画面を直接見る。

### ツール 2 · `?autoplay=1` で ▶ overlay を飛ばす

playwright での自動スクリーンショットのテストに便利で、iframe に埋め込むときに強制的に起動するのにも便利。

### ツール 3 · 手動の REPLAY ボタン

右上の小さなボタンで、ユーザーもデバッグ時も何度でも再生し直せる。CSS：

```css
.replay{position:absolute;top:18px;right:18px;background:rgba(212,165,116,0.1);
  border:1px solid rgba(212,165,116,0.3);color:#D4A574;
  font-family:monospace;font-size:10px;letter-spacing:.28em;text-transform:uppercase;
  padding:6px 12px;border-radius:1px;cursor:pointer;backdrop-filter:blur(6px);z-index:6}
```

---

## 4 · iframe 埋め込みの落とし穴（cinematic を deck に埋め込む場合）

### 落とし穴 1 · 親ウィンドウの click zone が iframe 内のボタンを横取りする

deck の index.html に「左右 22vw の透明な click zone でページ送り」を加えていると、**iframe 内の ▶ play ボタンを覆ってしまう**——ユーザーがボタンを押すと「次のページ」として飲み込まれる。

**修正**：click zone に `top: 12vh; bottom: 25vh` を加え、上部と下部 25% は横取りしないようにし、iframe 内の中央の ▶ と右下の ▶ のどちらも押せるようにする。

### 落とし穴 2 · iframe がフォーカスを奪うとキーボードのイベントが失われる

ユーザーが iframe を一度押すとフォーカスが iframe の中にあり、親ウィンドウは ←/→ のキーボードのイベントを受け取れない。

**修正**：
```js
iframe.addEventListener('load', () => {
  // キーボードの転送を注入
  const doc = iframe.contentDocument;
  doc.addEventListener('keydown', (e) => {
    window.dispatchEvent(new KeyboardEvent('keydown', { key: e.key, ... }));
  });
  // クリック後にフォーカスを親ウィンドウに引き戻す
  doc.addEventListener('click', () => setTimeout(() => window.focus(), 0));
});
```

### 落とし穴 3 · file:// と https:// の振る舞いの違い

ローカルの file:// でうまくいった cinematic がデプロイ後に壊れることがある。理由：
- file:// では iframe の contentDocument が同一オリジン
- https:// でも同一オリジン（同じ host なら）だが、audio の autoplay の制限がより厳しい

**修正**：
- デプロイ前に `python3 -m http.server` でローカルの HTTP を立ててテストを一通り行う
- BGM はユーザーが ▶ を押してから `bgm.play()` し、ページ読み込み直後には鳴らさない

---

## 5 · 反 pattern の早見表

| ❌ 反 pattern | ✅ 正しい pattern |
|---|---|
| 既定 = 黒画面の ▶ overlay | 既定 = 静止した dashboard、▶ は補助 |
| 4 つの step を横に並べて同じ画面で fade in | 5 つの scene を全画面で切り替え、各場面は 1 つのことだけに focus |
| テンプレートを使い回して文言だけ替え、別のデモにする | デモごとに独立した視覚言語（文言を隠しても区別できる） |
| 絵文字 / 手描きの SVG を素材にする | 画像生成モデルの大きな画像 + グリッドの切り抜き |
| BGM も SFX もない | BGM + 11 SFX cues の 2 トラック方式 |
| setTimeout の連鎖で schedule する | requestAnimationFrame + 全体のタイムラインの T オブジェクト |
| linear のアニメーション | Expo / cubic-bezier の easing |
| dev ツールがない | `?seek=N` + `?autoplay=1` + REPLAY ボタン |
| iframe 内のボタンが親の click zone に飲み込まれる | click zone に top/bottom の余白を加えてボタンに場所を譲る |

---

## 6 · 時間の見積もり

この pattern 一式で、完全な cinematic のデモ 1 本（dashboard 込み）：

| 作業 | 時間 |
|---|---|
| 5 つの scene の物語 + 視覚言語の設計 | 30 分（独立性を決めるので慎重に）|
| Dashboard の静止したレイアウト + 内容 | 1 時間 |
| Cinematic の 5 scenes の実装 | 1.5 時間 |
| Audio cues のタイミング調整 + replay ボタン | 30 分 |
| Playwright で 5 つの鍵となる瞬間のスクリーンショットを検証 | 15 分 |
| **デモ 1 本の合計** | **3〜4 時間** |

2 本目は枠組みを使い回せるが**視覚言語は必ず独立させる**。時間は約 2〜3 時間。
