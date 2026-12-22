# Animation Pitfalls：HTML アニメーションで踏んだ落とし穴と規則

アニメーションを作るときに最もよく踏むバグと、その避け方。どの規則も実際の失敗例から来ている。

アニメーションを書く前にこれを読み切れば、1 回分の反復を省ける。

## 1. 重ねるレイアウト —— `position: relative` は既定の義務

**踏んだ落とし穴**：sentence-wrap 要素が 3 つの bracket-layer（`position: absolute`）を包んでいた。sentence-wrap に `position: relative` を付けなかったため、absolute の bracket は `.canvas` を座標系にし、画面の下 200px の外まで飛んでいった。

**規則**：
- `position: absolute` の子要素を含むコンテナには、**必ず**明示的に `position: relative` を付ける
- 見た目の上で「ずらす」必要がなくても、座標系のアンカーとして `position: relative` を書く
- `.parent { ... }` を書いていて、その子に `.child { position: absolute }` があるなら、反射的に parent に relative を足す

**すばやい確認**：`position: absolute` が出てくるたびに ancestor を上へたどり、最も近い positioned の祖先が*意図した*座標系であることを確かめる。

## 2. 文字の罠 —— 珍しい Unicode に頼らない

**踏んだ落とし穴**：「空白 token」を可視化するのに `␣` (U+2423 OPEN BOX) を使おうとした。Noto Serif JP / Cormorant Garamond のどちらにもこのグリフがなく、空白/豆腐としてレンダリングされ、観る人にはまったく見えなかった。

**規則**：
- **アニメーションに出てくるすべての文字は、選んだフォントに存在しなければならない**
- よくある珍しい文字のブラックリスト：`␣ ␀ ␐ ␋ ␨ ↩ ⏎ ⌘ ⌥ ⌃ ⇧ ␦ ␖ ␛`
- 「空白 / 改行 / タブ」のようなメタ文字を表すには、**CSS で組んだ意味のある箱**を使う：
  ```html
  <span class="space-key">Space</span>
  ```
  ```css
  .space-key {
    display: inline-flex;
    padding: 4px 14px;
    border: 1.5px solid var(--accent);
    border-radius: 4px;
    font-family: monospace;
    font-size: 0.3em;
    letter-spacing: 0.2em;
    text-transform: uppercase;
  }
  ```
- 絵文字も検証する：一部の絵文字は Noto Emoji 以外のフォントでは灰色の四角に fallback するので、`emoji` の font-family か SVG を使うのが望ましい

## 3. データ駆動の Grid/Flex のテンプレート

**踏んだ落とし穴**：コードでは `const N = 6` 個の tokens なのに、CSS には `grid-template-columns: 80px repeat(5, 1fr)` と固定で書いていた。結果、6 個目の token には column がなく、行列全体がずれた。

**規則**：
- count が JS の配列（`TOKENS.length`）から来るなら、CSS のテンプレートもデータ駆動にする
- 案 A：CSS 変数で JS から注入する
  ```js
  el.style.setProperty('--cols', N);
  ```
  ```css
  .grid { grid-template-columns: 80px repeat(var(--cols), 1fr); }
  ```
- 案 B：`grid-auto-flow: column` でブラウザに自動で広げさせる
- **「固定の数字 + JS の定数」の組み合わせは禁止**。N を変えても CSS は同期して変わらない

## 4. つなぎの断絶 —— 場面の切り替えは連続させる

**踏んだ落とし穴**：zoom1 (13-19s) → zoom2 (19.2-23s) の間で、主な文は既に hidden、zoom1 の fade out（0.6s）+ zoom2 の fade in（0.6s）+ stagger の delay（0.2s+）= 約 1 秒の真っ白な画面。観る人はアニメーションが止まったと思った。

**規則**：
- 場面を続けて切り替えるときは、fade out と fade in を**交差して重ね**、前の場面が完全に消えてから次を始めるのではない
  ```js
  // 悪い：
  if (t >= 19) hideZoom('zoom1');      // 19.0s out
  if (t >= 19.4) showZoom('zoom2');    // 19.4s in → 間に 0.4s の空白

  // 良い：
  if (t >= 18.6) hideZoom('zoom1');    // 0.4s 早く fade out を始める
  if (t >= 18.6) showZoom('zoom2');    // 同時に fade in（cross-fade）
  ```
- あるいは「アンカーの要素」（主な文など）を場面どうしの視覚のつなぎにし、zoom の切り替えの間はそれを短く再表示する
- CSS transition の duration をきちんと計算し、transition が終わらないうちに次を起動しないようにする

## 5. Pure Render の原則 —— アニメーションの状態は seek できるべき

**踏んだ落とし穴**：`setTimeout` + `fireOnce(key, fn)` の連鎖でアニメーションの状態を起動していた。普通の再生では問題ないが、フレームごとの録画/任意の時点への seek をすると、既に実行された setTimeout は「過去に戻る」ことができない。

**規則**：
- `render(t)` 関数は理想的には **pure function**：t を与えると唯一の DOM の状態を出力する
- 副作用（class の切り替えなど）がどうしても必要なら、`fired` の set と明示的な reset を組み合わせる：
  ```js
  const fired = new Set();
  function fireOnce(key, fn) { if (!fired.has(key)) { fired.add(key); fn(); } }
  function reset() { fired.clear(); /* すべての .show class を消す */ }
  ```
- Playwright / デバッグ用に `window.__seek(t)` を公開する：
  ```js
  window.__seek = (t) => { reset(); render(t); };
  ```
- アニメーションに関わる setTimeout は 1 秒を超えてまたがせない。そうしないと seek で戻ったときに乱れる

## 6. フォントの読み込み前に測る = 測り間違える

**踏んだ落とし穴**：ページが DOMContentLoaded になった直後に `charRect(idx)` を呼んで bracket の位置を測ったが、フォントはまだ読み込まれておらず、各文字の幅は fallback のフォントの幅で、位置が全部ずれた。フォントが読み込まれても（約 500ms 後）、bracket の `left: Xpx` は古い値のままで、ずっとずれていた。

**規則**：
- DOM の計測（`getBoundingClientRect`、`offsetWidth`）に頼るレイアウトのコードは、**必ず** `document.fonts.ready.then()` で包む
  ```js
  document.fonts.ready.then(() => {
    requestAnimationFrame(() => {
      buildBrackets(...);  // この時点でフォントは準備でき、計測は正確
      tick();              // アニメーション開始
    });
  });
  ```
- 追加の `requestAnimationFrame` でブラウザに layout をコミットする 1 フレームを与える
- Google Fonts CDN を使うなら、`<link rel="preconnect">` で最初の読み込みを速める

## 7. 録画の準備 —— 動画の書き出しのための取っ手を用意する

**踏んだ落とし穴**：Playwright の `recordVideo` は既定で 25fps、context を作った瞬間から録り始める。ページの読み込み、フォントの読み込みの最初の 2 秒がすべて録られる。納品した動画の冒頭 2 秒が空白/白飛び。

**規則**：
- `render-video.js` ツールで処理する：warmup の navigate → reload でアニメーションを再起動 → duration だけ待つ → ffmpeg で先頭を trim + H.264 の MP4 に変換
- アニメーションの**第 0 フレーム**は、最終のレイアウトが既に整った完全な初期状態にする（空白や読み込み中ではない）
- 60fps が欲しい？ ffmpeg の `minterpolate` で後処理し、ブラウザのソースのフレームレートに期待しない
- GIF が欲しい？ 2 段階の palette（`palettegen` + `paletteuse`）で、30s 1080p のアニメーションを 3MB まで圧縮できる

スクリプトの呼び出し方の全体は `video-export.md` を参照。

## 8. まとめての書き出し —— tmp フォルダは並行の衝突を防ぐため PID を付ける

**踏んだ落とし穴**：`render-video.js` の 3 つのプロセスを並行で走らせて 3 つの HTML を録った。TMP_DIR を `Date.now()` だけで命名していたため、3 つのプロセスが同じミリ秒に起動すると同じ tmp フォルダを共有した。最初に終わったプロセスが tmp を片付け、残りの 2 つはフォルダを読むときに `ENOENT` になり、すべて落ちた。

**規則**：
- 複数のプロセスで共有されうる一時フォルダの名前には、必ず **PID かランダムな接尾辞**を付ける：
  ```js
  const TMP_DIR = path.join(DIR, '.video-tmp-' + Date.now() + '-' + process.pid);
  ```
- どうしても複数のファイルを並行させたいなら、1 つの node スクリプトで fork するのではなく、shell の `&` + `wait` を使う
- 複数の HTML をまとめて録るときの保守的なやり方：**順番に**走らせる（2 つ以内なら並行してよいが、3 つ以上はおとなしく並ぶ）

## 9. 録画に進捗バー/リプレイボタンが入る —— Chrome の要素が動画を汚す

**踏んだ落とし穴**：アニメーションの HTML に、人がデバッグ再生しやすいよう `.progress` の進捗バー、`.replay` のリプレイボタン、`.counter` のタイムスタンプを付けた。MP4 に録って納品すると、これらの要素が動画の下部に出て、開発者ツールを撮り込んだように見えた。

**規則**：
- HTML の中の人向けの「chrome 要素」（progress bar / replay button / footer / masthead / counter / phase labels）は、動画の内容の本体と分けて管理する
- **約束の class 名** `.no-record`：この class が付いた要素は、録画スクリプトが自動で隠す
- スクリプト側（`render-video.js`）は既定で、よくある chrome の class 名を隠す CSS を注入する：
  ```
  .progress .counter .phases .replay .masthead .footer .no-record [data-role="chrome"]
  ```
- Playwright の `addInitScript` で注入する（毎回の navigate の前に効き、reload でも安定）
- 元のままの HTML（chrome 付き）を見たいときは `--keep-chrome` flag を付ける

## 10. 録画の冒頭の数秒でアニメーションが繰り返される —— Warmup のフレームの漏れ

**踏んだ落とし穴**：`render-video.js` の古い流れは `goto → フォントを 1.5s 待つ → reload → duration 待つ`。録画は context を作った瞬間から始まり、warmup の段階でアニメーションはもう一部再生されていて、reload 後に 0 から再起動する。結果、動画の最初の数秒は「アニメーションの中盤 + 切り替え + アニメーションが 0 から始まる」で、繰り返し感が強い。

**規則**：
- **Warmup と Record は別々の context を使わなければならない**：
  - Warmup の context（`recordVideo` オプションなし）：url を読み込み、フォントを待ち、close するだけ
  - Record の context（`recordVideo` あり）：fresh な状態で始まり、animation は t=0 から録る
- ffmpeg の `-ss trim` で裁てるのは Playwright のわずかな startup latency（~0.3s）だけで、warmup のフレームを隠すのには**使えない**。元からきれいにすること
- 録画の context を閉じる = webm ファイルがディスクに書き込まれる。これは Playwright の制約
- 関連するコードのパターン：
  ```js
  // Phase 1: warmup (throwaway)
  const warmupCtx = await browser.newContext({ viewport });
  const warmupPage = await warmupCtx.newPage();
  await warmupPage.goto(url, { waitUntil: 'networkidle' });
  await warmupPage.waitForTimeout(1200);
  await warmupCtx.close();

  // Phase 2: record (fresh)
  const recordCtx = await browser.newContext({ viewport, recordVideo });
  const page = await recordCtx.newPage();
  await page.goto(url, { waitUntil: 'networkidle' });
  await page.waitForTimeout(DURATION * 1000);
  await page.close();
  await recordCtx.close();
  ```

## 11. 画面の中に「偽の chrome」を描かない —— 装飾の player UI が本物の chrome とぶつかる

**踏んだ落とし穴**：アニメーションは `Stage` コンポーネントを使っていて、scrubber + タイムコード + 一時停止ボタンが既に付いている（`.no-record` の chrome に属し、書き出し時に自動で隠れる）。そのうえで画面の下部に「`00:60 ──── PROJECT / ANATOMY`」という「雑誌のページ番号風の装飾の進捗バー」を描いて、悦に入っていた。**結果**：ユーザーには進捗バーが 2 本見えた——1 本は Stage のコントローラー、1 本は私が描いた装飾。見た目は完全にぶつかり、バグと判定された。「動画の中にもう 1 本進捗バーがあるのはなぜ？」

**規則**：

- Stage は既に scrubber + タイムコード + 一時停止/リプレイボタンを提供している。**画面の中にもう一度**進捗の表示、現在のタイムコード、著作権の帯、章のカウンターを描かない——それらは chrome とぶつかるか、filler slop（「earn its place」の原則に違反）になる。
- 「ページ番号風」「雑誌風」「下部の署名の帯」といった**装飾の欲求**は、AI が自動で足しがちな filler。どれか 1 つでも出てきたら警戒する——それは本当に替えのきかない情報を伝えているか？ それとも空白を埋めているだけか？
- ある下部の帯がどうしても必要だと確信するなら（たとえばアニメーションのテーマがまさに player UI を語るもの）、それは**物語に必要**で、かつ**視覚的に Stage の scrubber とはっきり区別**されていなければならない（違う位置、違う形、違う色調）。

**要素の帰属のテスト**（canvas に描くすべての要素が答えられなければならない）：

| それは何に属するか | 扱い |
|------------|------|
| ある幕の物語の内容 | OK、残す |
| 全体の chrome（操作/デバッグ用） | `.no-record` class を付け、書き出し時に隠す |
| **どの幕にも属さず、chrome でもない** | **消す**。これは持ち主のないもので、必ず filler slop |

**セルフチェック（納品前の 3 秒）**：静止画を 1 枚撮り、自分に問う——

- 画面に「video player の UI のように見えるもの」（横線の進捗バー、タイムコード、操作ボタンのようなもの）はあるか？
- あるなら、それを消して物語は損なわれるか？ 損なわれないなら消す。
- 同じ種類の情報（進捗/時間/署名）が 2 回出ていないか？ chrome の 1 か所にまとめる。

**反例**：下部に `00:42 ──── PROJECT NAME` を描く、画面の右下に「CH 03 / 06」の章のカウンターを描く、画面の端にバージョン番号「v0.3.1」を描く——どれも偽の chrome の filler。

## 12. 録画の前の空白 + 録画の開始点のずれ —— `__ready` × tick × lastTick の三重の罠

**踏んだ落とし穴（A · 前の空白）**：60 秒のアニメーションを MP4 に書き出したら、最初の 2〜3 秒が空白のページ。`ffmpeg --trim=0.3` では切り取れない。

**踏んだ落とし穴（B · 開始点のずれ、2026-04-20 の実際の事故）**：24 秒の動画を書き出したら、ユーザーの体感では「動画が 19 秒目でやっと最初のフレームを再生し始めた」。実際にはアニメーションは t=5 から録られ、t=24 まで録ってから t=0 に loop し、さらに 5 秒録って終わった——つまり動画の最後の 5 秒がアニメーションの本当の冒頭だった。

**根本の原因**（2 つの落とし穴は根本の原因を共有している）：

Playwright の `recordVideo` は `newContext()` の瞬間から WebM を書き始め、このとき Babel/React/フォントの読み込みに合計 L 秒（2〜6s）かかる。録画スクリプトは `window.__ready = true` を「アニメーションはここから始まる」アンカーとして待つ——これはアニメーションの `time = 0` と厳密に pair でなければならない。よくある間違い方が 2 つある：

| 間違い方 | 症状 |
|------|------|
| `__ready` を `useEffect` や同期の setup の段階で設定する（tick の最初のフレームより前） | 録画スクリプトはアニメーションが始まったと思うが、実際には WebM はまだ空白のページを録っている → **前の空白** |
| tick の `lastTick = performance.now()` を**スクリプトのトップレベル**で初期化する | フォントの読み込みの L 秒が最初のフレームの `dt` に入り、`time` が一瞬で L に飛ぶ → 録画全体が L 秒遅れる → **開始点のずれ** |

**✅ 正しい完全な starter tick のテンプレート**（手書きのアニメーションは必ずこの骨組みを使う）：

```js
// ━━━━━━ state ━━━━━━
let time = 0;
let playing = false;   // ❗ 既定では再生しない。フォントが ready になってから起動する
let lastTick = null;   // ❗ sentinel——tick の最初のフレームでは dt を強制的に 0 にする（performance.now() を使わない）
const fired = new Set();

// ━━━━━━ tick ━━━━━━
function tick(now) {
  if (lastTick === null) {
    lastTick = now;
    window.__ready = true;   // ✅ pair：「録画の開始点」と「アニメーションの t=0」が同じフレーム
    render(0);               // もう一度描画して DOM の準備を確実にする（この時点でフォントは ready）
    requestAnimationFrame(tick);
    return;
  }
  const dt = (now - lastTick) / 1000;   // 最初のフレームの後にやっと dt が進み始める
  lastTick = now;

  if (playing) {
    let t = time + dt;
    if (t >= DURATION) {
      t = window.__recording ? DURATION - 0.001 : 0;  // 録画中は loop しない。0.001s 残して最後のフレームを保つ
      if (!window.__recording) fired.clear();
    }
    time = t;
    render(time);
  }
  requestAnimationFrame(tick);
}

// ━━━━━━ boot ━━━━━━
// トップレベルですぐ rAF しない——フォントの読み込みが終わってから起動する
document.fonts.ready.then(() => {
  render(0);                 // まず初期の画面を描く（フォントは準備済み）
  playing = true;
  requestAnimationFrame(tick);  // 最初の tick が __ready と t=0 を pair にする
});

// ━━━━━━ seek のインターフェース（render-video の防御的な補正用）━━━━━━
window.__seek = (t) => { fired.clear(); time = t; lastTick = null; render(t); };
```

**このテンプレートがなぜ正しいか**：

| 部分 | なぜこうでなければならないか |
|------|-------------|
| `lastTick = null` + 最初のフレームで `return` | 「スクリプトの読み込みから tick の最初の実行まで」の L 秒がアニメーションの時間に入るのを避ける |
| 既定で `playing = false` | フォントの読み込み中に `tick` が走っても time は進まず、描画のずれを避ける |
| `__ready` を tick の最初のフレームで設定する | 録画スクリプトはこの瞬間から時間を計り始め、対応する画面はアニメーションの本当の t=0 |
| `document.fonts.ready.then(...)` の中で tick を起動する | fallback のフォントの幅での計測を避け、最初のフレームのフォントの跳ねを避ける |
| `window.__seek` がある | `render-video.js` が能動的に補正できる——第 2 の防衛線 |

**録画スクリプト側の対応する防御**：
1. `addInitScript` で `window.__recording = true` を注入する（page の goto より前）
2. `waitForFunction(() => window.__ready === true)` で、この瞬間のずれを ffmpeg の trim として記録する
3. **さらに**：`__ready` の後に能動的に `page.evaluate(() => window.__seek && window.__seek(0))` を呼び、HTML にありうる time のずれを強制的にゼロに戻す——これは starter テンプレートを厳密に守っていない HTML に対する第 2 の防衛線

**検証方法**：MP4 を書き出した後
```bash
ffmpeg -i video.mp4 -ss 0 -vframes 1 frame-0.png
ffmpeg -i video.mp4 -ss $DURATION-0.1 -vframes 1 frame-end.png
```
最初のフレームはアニメーションの t=0 の初期状態（中盤でも黒でもない）、最後のフレームはアニメーションの最終状態（2 周目の loop のある時刻ではない）でなければならない。

**参考実装**：`assets/animations.jsx` の Stage コンポーネント、`scripts/render-video.js` はどちらもこのプロトコルどおりに実装済み。手書きの HTML は必ず starter tick のテンプレートに当てはめる——どの行も具体的なバグを防いだものだ。

## 13. 録画中の loop は禁止 —— `window.__recording` の合図

**踏んだ落とし穴**：アニメーションの Stage は既定で `loop=true`（ブラウザで効果を見るのに便利）。`render-video.js` は duration 秒録り終えたあと、さらに 300ms のバッファを待ってから止まり、この 300ms で Stage は次のループに入る。ffmpeg の `-t DURATION` で切り取ると、最後の 0.5〜1s が次のループに入る——動画の終わりで突然最初のフレーム（Scene 1）に戻り、観る人は動画のバグだと思う。

**根本の原因**：録画スクリプトと HTML の間に「録画中だ」という握手のプロトコルがない。HTML は自分が録られていることを知らず、ブラウザでのインタラクションの場面どおりにループし続ける。

**規則**：

1. **録画スクリプト**：`addInitScript` で `window.__recording = true` を注入する（page の goto より前）：
   ```js
   await recordCtx.addInitScript(() => { window.__recording = true; });
   ```

2. **Stage コンポーネント**：この合図を識別し、loop=false を強制する：
   ```js
   const effectiveLoop = (typeof window !== 'undefined' && window.__recording) ? false : loop;
   // ...
   if (next >= duration) return effectiveLoop ? 0 : duration - 0.001;
   //                                                       ↑ 0.001 残して Sprite end=duration が閉じられるのを防ぐ
   ```

3. **最後の Sprite の fadeOut**：録画の場面では `fadeOut={0}` にするべき。さもないと動画の終わりが透明/暗い色へグラデーションする——ユーザーが期待するのはフェードアウトではなく、くっきりした最後のフレームで止まること。手書きの HTML では最後の Sprite をすべて `fadeOut={0}` にすることを勧める。

**参考実装**：`assets/animations.jsx` の Stage / `scripts/render-video.js` にはどちらも握手が組み込まれている。手書きの Stage は `__recording` の検出を必ず実装する——さもないと録画で必ずこの落とし穴を踏む。

**検証**：MP4 を書き出した後 `ffmpeg -ss 19.8 -i video.mp4 -frames:v 1 end.png` で、最後の 0.2 秒がまだ期待した最後のフレームで、別の scene に突然切り替わっていないか確認する。

## 14. 60fps の動画は既定でフレームの複製を使う —— minterpolate は互換性が悪い

**踏んだ落とし穴**：`convert-formats.sh` が `minterpolate=fps=60:mi_mode=mci...` で生成した 60fps の MP4 は、macOS の QuickTime / Safari の一部のバージョンでは開けなかった（真っ黒か、開くのを拒否）。VLC / Chrome なら開ける。

**根本の原因**：minterpolate が出力する H.264 の elementary stream には、プレーヤーによっては解析に問題がある SEI / SPS のフィールドが含まれる。

**規則**：

- 既定の 60fps には単純な `fps=60` filter（フレームの複製）を使い、互換性が広い（QuickTime/Safari/Chrome/VLC のどれでも開ける）
- 高品質なフレーム補間は `--minterpolate` flag で明示的に有効にする——ただし**対象のプレーヤーでローカルで必ず試してから**納品する
- 60fps というラベルの価値は**アップロード先のプラットフォームのアルゴリズムでの識別**（YouTube などでは 60fps の印が優先的に配信されることがある）で、CSS アニメーションでは実際に感じる滑らかさの向上はわずか
- `-profile:v high -level 4.0` を付けて H.264 の一般的な互換性を上げる

**`convert-formats.sh` は既定で互換モードに変更済み**。高品質なフレーム補間が必要なら `--minterpolate` flag を付ける：
```bash
bash convert-formats.sh input.mp4 --minterpolate
```

## 15. `file://` + 外部の `.jsx` の CORS の罠 —— 1 ファイルの納品ではエンジンを内蔵する

**踏んだ落とし穴**：アニメーションの HTML で `<script type="text/babel" src="animations.jsx"></script>` と外部からエンジンを読み込んでいた。ローカルでダブルクリックして開く（`file://` プロトコル）→ Babel Standalone が XHR で `.jsx` を取りに行く → Chrome が `Cross origin requests are only supported for protocol schemes: http, https, chrome, chrome-extension...` を出す → ページ全体が真っ黒になり、`pageerror` は出ず console error だけ出るので、「アニメーションが起動しなかった」と誤診しやすい。

HTTP server を立てても救えるとは限らない——ローカルにグローバルなプロキシがあると `localhost` もプロキシを通り、502 / 接続失敗が返る。

**規則**：

- **1 ファイルでの納品（ダブルクリックですぐ開ける HTML）** → `animations.jsx` は `<script type="text/babel">...</script>` タグの中に**内蔵**しなければならず、`src="animations.jsx"` は使わない
- **複数ファイルのプロジェクト（HTTP server を立ててデモする）** → 外部から読み込んでよいが、納品時に `python3 -m http.server 8000` のコマンドをはっきり書く
- 判断の基準：ユーザーに納品するのは「HTML ファイル」か「server 付きのプロジェクトフォルダ」か？ 前者なら内蔵する
- Stage コンポーネント / animations.jsx はよく 200 行を超える——HTML の `<script>` ブロックに貼るのはまったく問題なく、大きさを恐れない

**最小の検証**：生成した HTML をダブルクリックし、どんな server も**通さずに**開く。Stage がアニメーションの最初のフレームを正しく表示してはじめて合格。

## 16. scene をまたぐ反転の文脈 —— 画面の中の要素に色をハードコードしない

**踏んだ落とし穴**：複数の場面のアニメーションで、`ChapterLabel` / `SceneNumber` / `Watermark` など **scene をまたいで出てくる**要素のコンポーネントに `color: '#1A1A1A'`（濃い色の文字）と書いていた。最初の 4 つの scene は明るい地で OK だったが、5 つ目の黒い地の scene で「05」と透かしがそのまま消えた——エラーも出ず、どのチェックにも引っかからず、鍵となる情報が見えなくなった。

**規則**：

- **複数の scene で再利用する画面の中の要素**（chapter のラベル / scene の番号 / タイムコード / 透かし / 著作権の帯）には**色の値をハードコードしない**
- 次の 3 つのどれかに替える：
  1. **`currentColor` の継承**：要素には `color: currentColor` だけを書き、親の scene のコンテナで `color: 計算した値` を設定する
  2. **invert prop**：コンポーネントが `<ChapterLabel invert />` を受け取り、手動で濃淡を切り替える
  3. **地の色から自動で計算**：`color: contrast-color(var(--scene-bg))`（CSS 4 の新しい API、または JS で判断）
- 納品前に Playwright で**各 scene の代表のフレーム**を抜き出し、「scene をまたぐ要素」がすべて見えるか目で確認する

この落とし穴の隠れやすさは——**バグの警告がない**ことにある。人の目か OCR でしか見つけられない。

## 17. オフライン/CDN なしの本当の自己完結 —— React/Babel をすべて内蔵し、エンジンも transpile する

**踏んだ落とし穴（2026-05 のある製品の紹介アニメーション）**：アニメーションの HTML が `<script src="https://unpkg.com/react...">` + `<script src=".../@babel/standalone">` で CDN を使っていた。ローカルにグローバルなプロキシがあり、Playwright での録画時に chromium から unpkg / Google Fonts への接続がすべて `net::ERR_CONNECTION_CLOSED` になった：

1. React/ReactDOM が読み込まれない → `window.React undefined`
2. Babel が読み込まれない → `<script type="text/babel">` の中の JSX が普通の JS として走る → `Unexpected token '<'`

React/Babel を直したら 2 つ目の落とし穴を踏んだ：**`animations.jsx` のエンジンを普通の `<script>` として内蔵したら、やはり `Unexpected token '<'` → `window.Animations is undefined` になった**。根本の原因：**`animations.jsx` のエンジン自体が JSX を含んでいる**（`Stage`/`Sprite` コンポーネントの `return (<div>...)`）。もともと `<script type="text/babel">` で Babel に変換させて読み込む設計だった。app のコードだけ transpile して、エンジンの transpile を忘れた → エンジンの JSX がコンパイルされなかった。

**規則**（「ダブルクリックですぐ開ける / オフライン / Playwright で録れる」本当に自己完結した 1 ファイルを作るとき）：

- **React + ReactDOM をローカルで内蔵する**：`react.production.min.js`（~10KB）+ `react-dom.production.min.js`（~131KB）を `curl` でローカルに落とし、`<script>` に inline して CDN を使わない
- **ビルド時に Babel で事前コンパイルし、実行時には Babel を持たない**：`@babel/standalone`（一度だけ落とし、ビルドにだけ使う）で node の中で `Babel.transform(src,{presets:['react']}).code` し、JSX → `React.createElement` にする。**app と `animations.jsx` のエンジンの両方を transform に通す**——エンジンは JSX を含むので、漏らすと必ず `Unexpected token '<'` になる
- **フォントはシステムフォントに替える**：Google Fonts CDN も同じくプロキシで切られる。日本語のアニメーションには `'Hiragino Sans'`（sans）/ `'Hiragino Mincho ProN'`（serif）のシステムフォントを使い、ネットワークに頼らない。`document.fonts.ready` はシステムフォントならすぐ resolve し、録画が止まらない
- **画像の素材は base64 で内蔵する**：`<img src="png/x.png">` の相対パスは `file://` でもレンダリングできるが、本当に持ち運べるように（ファイルを動かしても画像を失わないように）するなら base64 の data URL で内蔵する。背景の大きい画像は先に JPEG にして圧縮してから base64 にする
- **ビルドをテンプレート化する**：HTML のテンプレートに `__REACT__/__REACTDOM__/__ASSETS__/__ENGINE__` の token + `type="text/jsx-source"` の app のソースを 1 区間残し、node のビルドスクリプトが token を読んで注入する（vendor はそのまま、エンジン + app は Babel に通す）→ 最終の 1 ファイルを書き出す。アニメーションを直すときはテンプレートだけ直してビルドし直す

**検証**：Playwright の `page.evaluate(()=>({React:typeof window.React, Animations:typeof window.Animations}))`——どちらも `object` になるはず。どちらかが `undefined` → 対応する `<script>` がエラーを投げた（ほとんどは transpile していない JSX）。

**落とし穴 #15 との関係**：#15 は「1 ファイルでは `src=` で `.jsx` を外部参照しない（file:// の CORS）」を扱う。この落とし穴はさらに一歩進む——React/Babel/フォントの**リモートの CDN も制限されたネットワークでは切れる**ので、本当に自己完結させるにはすべて内蔵 + ビルド時に transpile しなければならない。

## 18. 【HyperFrames】CSS transition + class の切り替えは seek のレンダリングでは不確定

CSS の `transition` が従うのは壁時計で、タイムラインではない。フレームごとの seek のレンダリングでは各フレームが独立したスクリーンショットで、transition の中間の状態は「そのフレームに seek したときに壁時計でどれだけ経ったか」で決まる——まったく不確定で、ずっと開始値のままのこともあれば、中間でランダムに止まることもある。c3 の移行の実測（2026-07-17）：`.watermark-br` が `transition: opacity 0.6s` + class の切り替えを使っていて、seek のレンダリングで透明度が言うことを聞かなかった。

**直し方**：レンダリングの経路上のすべての状態の変化を tween か t の純粋関数で表す。古い demo を移行するときは全文で `transition:` を検索し、1 つずつ `render(t)` の中の lerp に直す。新しく書く合成では最初から transition を書かない。hover などのインタラクションの状態の transition は構わない（レンダリング時には起動しない）。

## 19. 【HyperFrames】代理 tween の最初のフレームが起動しない —— 手で `render(0)` を補う

代理 tween で `render(t)` を GSAP の timeline に掛けるとき（古い demo のアダプターのルート）、timeline が t=0 の状態で止まっていると `onUpdate` が呼ばれるとは限らない——最初のフレームが `render(0)` の画面ではなく、HTML の静的な未初期化の状態になることがある。

**直し方**：timeline を登録したあと、手で同期的に `render(0)` を 1 回呼ぶ。レシピの全文は `references/hyperframes-backend.md` を参照。

## 20. 【HyperFrames】contrast のゲートと暗い映画風がぶつかる —— `--no-contrast` を使い、他の 4 つのゲートは 0 error 必須

`npm run check` の contrast のゲートは WCAG AA の 4.5:1 ですべての文字を検査する。暗い cinematic のデザインでは、16〜40% の透明度の透かし、mono のラベル、装飾の文字は**意図的な**低いコントラスト（映画らしさの一部）で、まとめてエラーになり、しかもフレームワークには要素ごとの免除の仕組みがない。c3 の実測では 42 個の contrast error がすべてデザインの意図どおりだった。

**直し方**：暗い映画風の成果物には `npx hyperframes check --no-contrast` を使い、lint/runtime/layout/motion の 4 つのゲートは引き続き 0 error でなければならない。**明るい地の情報型の成果物では contrast を飛ばさない**——その場面でのエラーはふつう本当の読みやすさの問題だ（読みやすさのハードな最低ラインは SKILL.md の狭い橋 5 を参照）。

## 21. 【HyperFrames/GSAP】fromTo の immediateRender の幻影 —— 要素が数秒早く現れる

GSAP の `fromTo()` は既定で `immediateRender: true`：timeline を build したときに from の状態を要素に描画してしまう。from の状態そのものが見える（`autoAlpha > 0`）なら、要素はその tween が始まる前から画面に出てしまう——火花、クリックの輪、波紋、舞い上がる埃のような「短いエフェクト」が最も引っかかりやすい（実測では一度に 4 か所踏んだ：エフェクトが元の位置に戻る時刻の数秒前から画面に掛かっていた）。

**直し方**：from の状態が見えるすべての `fromTo()` に明示的に `immediateRender: false` を付ける。または「set で初期を隠す + to」に変える。セルフチェックの方法：レンダリング後に各幕の冒頭のフレームを抜き出し、「その場にいるべきでないエフェクトの要素」がないか見る。

## 22. 【カメラ】3D/拡大のモードで文字がぼける —— 拡大は transform scale ではなく CSS zoom で

**症状**：`transform: scale()` でページに寄ると（特に 3D の perspective のモードで）文字がぼけ、倍率が高いほどぼけ、2x 以上は納品できない。

**根本の原因**：Chromium は要素の**レイアウトのサイズ**でラスター化してから、ビットマップを拡大する。scale はビットマップを拡大するだけ。

**解法**（ショット作法の判例、ライブラリ全体で最も高価な知識）：カメラの層の拡大は **CSS の `zoom` 属性**で行う（レイアウト単位の拡大縮小で、拡大後のサイズでレイアウトをやり直してラスター化するので、文字はどの倍率でも鋭い）。座標の換算と完全な式は `camera-language.md` §3.4、`gsap-recipes.md` §9.2 を参照。注意：`zoom` は毎フレーム re-layout を起こし、「レイアウトの属性の tween の禁止」の唯一の合法な例外で、`#world` のカメラの層にだけ使うことが許される。オフラインのフレームごとのレンダリングでレンダリングの時間が遅くなるのは正常で、成果物の品質を優先する。付随：ページ全体のスクリーンショットは 2x から、クローズアップには別に 4x の切り出しを用意して寄りの間に 6f のクロスフェードで重ねる。

## 23. 【カメラ】perspective が中間の層で断ち切られる —— 3D が一瞬で平らになる

**症状**：`perspective` + `preserve-3d` を設定したのに、レンダリングするとまったく 3D の感じがなく、すべての層が平らに貼り付いている。

**根本の原因**：`#camera` と 3D の子要素の間の**どこかの中間の層**に `overflow: hidden`、`filter`、`opacity < 1`、`clip-path` のどれかが付いていると、新しい stacking context ができて preserve-3d が flatten される。

**解法**：3D のモードではフィルター/透明度の効果は**最も内側の要素**にだけ付ける。コンテナの連鎖を 1 層ずつ上の 4 種類の属性について確認する。調べ方の合言葉：`#camera` から問題の要素まで、間のすべての層で `getComputedStyle` でこの 4 項目を確認する。

## 24. 【カメラ】pan で端が見える —— 平行移動のときにキャンバスの外の空白が見える

**症状**：カメラの平行移動/パンのときに、画面の端に白い縁や黒い縁が見える。

**根本の原因**：`#world` のサイズがビューポートと同じ大きさにしかなっておらず、カメラが動くとはみ出す。

**解法**：`#world` の四方に bleed を広げる ≥ 最大の pan の振幅 + 8% のセーフマージン（camera-language §3.3）。背景の層/雰囲気の層も bleed の領域まで敷き詰め、ビューポートだけに敷かない。セルフチェック：timeline を各 pan の両端に seek してスクリーンショットを撮り、四辺を見る。

## すばやいセルフチェックリスト（着手前の 5 秒）

- [ ] すべての `position: absolute` の親要素に `position: relative` があるか？
- [ ] アニメーションの中の特殊な文字（`␣` `⌘` `emoji`）がすべてフォントに存在するか？
- [ ] Grid/Flex のテンプレートの count と JS のデータの length は一致しているか？
- [ ] 場面の切り替えの間に cross-fade があり、>0.3s の真っ白がないか？
- [ ] DOM の計測のコードは `document.fonts.ready.then()` で包まれているか？
- [ ] `render(t)` は pure か、明確な reset の仕組みがあるか？
- [ ] 第 0 フレームは空白ではなく完全な初期状態か？
- [ ] 画面の中に「偽の chrome」の装飾（Stage の scrubber とぶつかる進捗バー/タイムコード/下部の署名の帯）がないか？
- [ ] アニメーションの tick の最初のフレームで同期的に `window.__ready = true` を設定しているか？（animations.jsx には付属。手書きの HTML は自分で足す）
- [ ] Stage は `window.__recording` を検出して loop=false を強制しているか？（手書きの HTML では必須）
- [ ] 最後の Sprite の `fadeOut` を 0 にしているか（動画の最後でくっきりしたフレームで止める）？
- [ ] 60fps の MP4 は既定でフレームの複製モード（互換性）を使い、高品質のフレーム補間のときだけ `--minterpolate` を付けているか？
- [ ] 書き出した後に第 0 フレーム + 最後のフレームを抜き出し、アニメーションの初期/最終状態であることを検証したか？
- [ ] 具体的なブランド（Stripe/Anthropic/...）が関わる：「ブランド素材プロトコル」（SKILL.md の狭い橋 2、5 ステップ）を通ったか？ `brand-spec.md` を書いたか？
- [ ] 1 ファイルで納品する HTML：`animations.jsx` は `src="..."` ではなく内蔵されているか？（file:// では外部の .jsx は CORS で真っ黒になる）
- [ ] scene をまたいで出てくる要素（chapter のラベル/透かし/scene の番号）の色をハードコードしていないか？ どの scene の地の色でも見えるか？
- [ ] オフライン/本当の自己完結が必要：React+ReactDOM をローカルで内蔵し、**app と `animations.jsx` のエンジンの両方を Babel で transpile し**、フォントはシステムフォントか？（落とし穴 #17 を参照。エンジンは JSX を含むので、transpile を漏らすと必ず `Unexpected token '<'`）
- [ ] 【HyperFrames】レンダリングの経路上に CSS の `transition` がないか？ 状態の変化はすべて tween か t の純粋関数か？（落とし穴 #18）
- [ ] 【HyperFrames】代理 tween の場面では登録後に `render(0)` を補ったか？（落とし穴 #19）
- [ ] 【HyperFrames】check を通したか？ 暗い映画風は `--no-contrast` で、他の 4 つのゲートは 0 error か？（落とし穴 #20）
- [ ] 【HyperFrames/GSAP】from の状態が見える `fromTo()` にすべて `immediateRender:false` を付けたか？（落とし穴 #21、実測で 4 か所の幻影）
- [ ] 【カメラ】3D/拡大のクローズアップは CSS の `zoom` を使い、scale の拡大でぼけていないか？（落とし穴 #22）
- [ ] 【カメラ】`#camera` から 3D の要素までの中間の層に overflow/filter/opacity/clip-path がないか？（落とし穴 #23）
- [ ] 【カメラ】`#world` に bleed を広げ、pan の両端のスクリーンショットの四辺に白い縁がないか？（落とし穴 #24）
