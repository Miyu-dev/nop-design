# Video Export：HTML アニメーションを MP4/GIF に書き出す

アニメーションの HTML ができあがると、ユーザーはよく「動画に書き出せる？」と言う。このガイドは完全な流れを示す。

## いつ書き出すか

**書き出すタイミング**：
- アニメーションが最後まで通しで動き、見た目の検証が済んでいる（Playwright のスクリーンショットで各時点の状態が正しいことを確認）
- ユーザーがブラウザで少なくとも一度見て、効果に OK を出している
- アニメーションのバグを直し終えていない段階では書き出さ**ない**——動画にした後に直すほうが高くつく

**ユーザーが言いそうなきっかけの言葉**：
- 「動画に書き出せる？」
- 「MP4 にして」
- 「GIF にして」
- 「60fps」

## 成果物の仕様

既定では 3 つの形式を一度に渡し、ユーザーに選んでもらう：

| 形式 | 仕様 | 向いている場面 | 典型的なサイズ（30s） |
|---|---|---|---|
| MP4 25fps | 1920×1080 · H.264 · CRF 18 | 記事への埋め込み、SNS の動画投稿、YouTube | 1-2 MB |
| MP4 60fps | 1920×1080 · 既定はフレーム複製（互換性が安定）· H.264 · CRF 18。高品質なフレーム補間は明示的に `--minterpolate`。Stage の時計で動くものは render-video-seek.js で本物の 60fps を直接録る | 高フレームレートの展示、動画サイト、ポートフォリオ | 1.5-3 MB |
| GIF | 960×540 · 15fps · palette 最適化 | Twitter/X、README、Slack のプレビュー | 2-4 MB |

## ツールチェーン

4 つのスクリプトが `scripts/` にある：

### 1. `render-video.js` — HTML → MP4

25fps の MP4 の基本版を録る。グローバルの playwright に依存する。

```bash
NODE_PATH=$(npm root -g) node "$HD/scripts/render-video.js" <html ファイル>
```

任意の引数：
- `--duration=30` アニメーションの長さ（秒）
- `--width=1920 --height=1080` 解像度
- `--trim=2.2` 動画の先頭から切り落とす秒数（reload + フォントの読み込み時間を除く）
- `--fontwait=1.5` フォントの読み込みを待つ時間（秒）。フォントが多いときは上げる

出力：HTML と同じディレクトリに、同名の `.mp4`。

### 2. `add-music.sh` — MP4 + BGM → MP4

無音の MP4 に BGM をミックスする。場面（mood）に応じて BGM のライブラリから選ぶか、自分の音声を渡す。長さを自動で合わせ、フェードイン・アウトを加える。

```bash
bash add-music.sh <input.mp4> [--mood=<name>] [--music=<path>] [--out=<path>]
```

> **nop-design での注意**：BGM は同梱していません。下の mood 名は目安です。ユーザーが用意した音源を `assets/audio/bgm-<mood>.mp3` に置くか、`--music=<path>` で直接渡してください（`assets/audio/README.md`）。

**BGM の mood 名の約束事**（`assets/audio/bgm-<mood>.mp3` に置く。音源は自分で用意する）：

| `--mood=` | スタイル | 合う場面 |
|-----------|------|---------|
| `tech` | Apple Silicon / Apple の発表会。ミニマルなシンセ+ピアノ | 製品発表、AI ツール、スキルの宣伝 |
| `ad` | アップビートな現代的エレクトロ。build + drop あり | ソーシャルメディア広告、製品の予告、販促映像 |
| `educational` | 温かく明るい。軽いギター/エレピ、inviting | 科学解説、チュートリアルの紹介、講座の予告 |
| `educational-alt` | 同じ系統の予備。別の曲を試す | 同上 |
| `tutorial` | lo-fi の環境音。ほとんど存在感がない | ソフトウェアのデモ、プログラミングのチュートリアル、長いデモ |
| `tutorial-alt` | 同じ系統の予備 | 同上 |

**振る舞い**：
- 音楽を動画の長さに合わせて切る
- 0.3s のフェードイン + 1s のフェードアウト（ぶつ切りを避ける）
- 映像ストリームは `-c:v copy` で再エンコードせず、音声は AAC 192k
- `--music=<path>` は `--mood` より優先され、任意の外部音声を直接指定できる
- mood 名を間違えると使える選択肢をすべて表示し、黙って失敗しない

**典型的なパイプライン**（アニメーション書き出しの 3 点セット + BGM）：
```bash
node render-video.js animation.html                        # 画面録画
bash convert-formats.sh animation.mp4                      # 60fps + GIF を派生
bash add-music.sh animation-60fps.mp4 --music=my-bgm.mp3   # 自分で用意した BGM を使う
# または場面に合わせて：
bash add-music.sh tutorial-demo.mp4 --mood=tutorial
bash add-music.sh product-promo.mp4 --mood=ad --out=promo-final.mp4
```

### 3. `convert-formats.sh` — MP4 → 60fps MP4 + GIF

既存の MP4 から 60fps 版と GIF を生成する。

```bash
bash "$HD/scripts/convert-formats.sh" <input.mp4> [gif_width] [--minterpolate]
```

出力（入力と同じディレクトリ）：
- `<name>-60fps.mp4` — 既定は `fps=60` のフレーム複製（互換性が広い）。`--minterpolate` で高品質なフレーム補間を有効にする
- `<name>.gif` — palette 最適化した GIF（既定の幅 960。変更可）

**60fps のモードの選び方**：

| モード | コマンド | 互換性 | 使う場面 |
|---|---|---|---|
| フレーム複製（既定）| `convert-formats.sh in.mp4` | QuickTime/Safari/Chrome/VLC すべて通る | 一般的な納品、プラットフォームへのアップロード、ソーシャルメディア |
| minterpolate による補間 | `convert-formats.sh in.mp4 --minterpolate` | macOS の QuickTime/Safari で再生を拒否されることがある | 本物の補間が必要な動画サイトでの展示。**納品前に対象のプレーヤーでローカルに必ず試す** |

なぜ既定をフレーム複製に変えたか？minterpolate が出力する H.264 の elementary stream には既知の互換性のバグがある——以前 minterpolate を既定にしていたときに「macOS の QuickTime で開けない」問題に何度も当たった。詳しくは `animation-pitfalls.md` §14 を参照。

`gif_width` 引数：
- 960（既定）—— ソーシャルプラットフォームで汎用
- 1280 —— より鮮明だがファイルが大きい
- 600 —— Twitter/X で優先して読み込まれる

### 4. `render-video-seek.js` — 本物の 60fps / 決定的なレンダリング（高品質な納品に推奨）

`render-video.js` の recordVideo の経路には 3 つの本質的な制約がある：フレームレートが Chromium の compositor で 25fps に固定される、冒頭に読み込みの黒フレームがあり trim が必要、60fps は後からの minterpolate による補間に頼るしかない（ゴースト + macOS の QuickTime の互換バグがある。`animation-pitfalls.md §14` を参照）。**本物の 60fps、決定的な出力、または動画サイト/ポートフォリオへの納品**が必要なときは、seek レンダリングに切り替える。

フレームごとにタイムスタンプへ seek してスクリーンショットを撮り、ffmpeg で PNG の連番を MP4 にエンコードする。技術の核は HeyGen HyperFrames（Apache 2.0）の「時計を止め、seek して撮る」という考え方を参考にしたが、サードパーティのパッケージは一切入れていない——このスキルにある playwright + ffmpeg だけを使い、ランタイムに依存しない。

```bash
NODE_PATH=$(npm root -g) node "$HD/scripts/render-video-seek.js" <html ファイル> --fps=60
```

引数：`--duration` · `--fps`（既定 60）· `--width` · `--height` · `--concurrency`（既定 4 つの worker で並列）· `--settle`（seek 後、撮る前に待つ rAF の数。既定 2。レイアウトが重いアニメーションでは上げる）· `--keep-chrome`。出力は HTML と同じディレクトリに同名の `.mp4`。

recordVideo の 3 つの行き詰まりを正面から解決する：
- **本物のネイティブな任意のフレームレート**：`--fps=60` で本物の 60fps を出す（どのフレームも本物の seek 画面）。`convert-formats.sh` の minterpolate による補間を通らないので、ゴースト + macOS の互換バグを避けられる
- **冒頭の黒フレームがない**：画面録画しないので読み込み中の黒フレームがそもそもなく、`--trim` / `--fontwait` が要らない
- **決定的**：タイムスタンプへ seek して撮るので、同じ入力なら同じ出力で、マシンの負荷/フレーム落ちの影響を受けない

**適用の境界（重要）**：Stage の時計で動くアニメーションだけに対応——`assets/animations.jsx` の `<Stage>` か `narration_stage.jsx` の `<NarrationStage>`。これらは `window.__seekRender` に応じて自走する時計を止め、`window.__seek(t)` を公開する。純粋な CSS `@keyframes` / Lottie / 手書きの Stage 以外のアニメーションは `__seek` に反応しないので、引き続き `render-video.js` を使う（スクリプトは `__seek` を検出できなければエラーを出して案内する）。

**代償**：フレームごとにスクリーンショットを撮るので、長い動画は recordVideo のリアルタイム録画より総時間がかかることがある（`--concurrency` の複数 worker で和らげる）。大量の一時 PNG がディスクを使うので、レンダリング前にメモリを多く使う他のアプリを閉じておくとよい。

**二択の方針**：既定は引き続き `render-video.js`（リスクゼロ、すべての種類のアニメーションをカバー）。本物の 60fps / 決定性 / 高品質な納品が必要で、しかもアニメーションが Stage の時計で動くなら `render-video-seek.js` を使う。ナレーション付きの長いアニメーションは `render-narration.sh --seek` で seek レンダリング + ミックスを一括で行う。

## 完全な流れ（標準の推奨）

ユーザーが「動画に書き出して」と言ったら：

```bash
cd <プロジェクトのディレクトリ>

# $HD はこのスキルのルートディレクトリ（インストール先に合わせて置き換える）

# 1. 25fps の基本の MP4 を録る
NODE_PATH=$(npm root -g) node "$HD/scripts/render-video.js" my-animation.html

# 2. 60fps の MP4 と GIF を派生させる
bash "$HD/scripts/convert-formats.sh" my-animation.mp4

# 成果物の一覧：
# my-animation.mp4         (25fps · 1-2 MB)
# my-animation-60fps.mp4   (60fps · 1.5-3 MB)
# my-animation.gif         (15fps · 2-4 MB)
```

## 技術の詳細（トラブルシューティング用）

### Playwright recordVideo の落とし穴

- フレームレートは 25fps 固定で、60fps を直接録れない（Chromium headless の compositor の上限）
- context の作成時から録画が始まるので、`trim` で冒頭の読み込み時間を切り落とす必要がある
- 既定は webm 形式で、汎用的に再生するには ffmpeg で H.264 の MP4 に変換する必要がある

`render-video.js` は以上の問題を処理済み。

### ffmpeg minterpolate のパラメーター

現在の設定：`minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1`

- `mi_mode=mci` — motion compensation interpolation（動き補償）
- `mc_mode=aobmc` — adaptive overlapped block motion compensation
- `me_mode=bidir` — 双方向の動き推定
- `vsbmc=1` — 可変サイズのブロック動き補償

CSS の **transform アニメーション**（translate/scale/rotate）にはよく効く。
**純粋な fade** では軽いゴーストが出ることがある——ユーザーが嫌がったら、単純なフレーム複製に戻す：

```bash
ffmpeg -i input.mp4 -r 60 -c:v libx264 ... output.mp4
```

### GIF の palette を 2 段階にする理由

GIF は 256 色しか使えない。1 回のパスで作る GIF は、アニメーション全体の色を 256 色の汎用 palette に押し込むので、ベージュの地+オレンジのような繊細な配色はぼやける。

2 段階：
1. `palettegen=stats_mode=diff` —— まず全編を走査し、**このアニメーション専用の optimal palette** を生成する
2. `paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle` —— その palette でエンコードする。rectangle diff は変化した領域だけを更新し、ファイルを大きく減らす

fade のトランジションには `dither=bayer` のほうが `none` より滑らかだが、ファイルは少し大きくなる。

## Pre-flight check（書き出しの前に）

書き出し前の 30 秒のセルフチェック：

- [ ] HTML をブラウザで最後まで一通り動かし、コンソールのエラーがない
- [ ] アニメーションの 0 フレーム目が完全な初期状態（読み込み中の白紙ではない）
- [ ] アニメーションの最後のフレームが安定した締めの状態（途中ではない）
- [ ] フォント/画像/絵文字がすべて正常にレンダリングされている（`animation-pitfalls.md` を参照）
- [ ] Duration の引数が HTML の実際のアニメーションの長さと一致している
- [ ] HTML の Stage が `window.__recording` を検出して loop=false を強制する（手書きの Stage は必ず確認。`assets/animations.jsx` には組み込み済み）
- [ ] 最後の Sprite が `fadeOut={0}`（動画の最終フレームはフェードアウトしない）
- [ ] 「Created by nop-design」の透かしを入れる（アニメーションの場面だけ必須。サードパーティのブランドの作品には「非公式 · 」の接頭辞を付ける。詳しくはこのファイルの「スキル宣伝の透かしのテンプレート」の節と `references/modules/motion.md` を参照）

## 納品時に添える説明

書き出しが終わったらユーザーに渡す標準の説明の形式：

```
**納品物一式**

| ファイル | 形式 | 仕様 | サイズ |
|---|---|---|---|
| foo.mp4 | MP4 | 1920×1080 · 25fps · H.264 | X MB |
| foo-60fps.mp4 | MP4 | 1920×1080 · 60fps（既定はフレーム複製。補間版なら明記）· H.264 | X MB |
| foo.gif | GIF | 960×540 · 15fps · palette 最適化 | X MB |

**説明**
- 60fps は既定でフレーム複製（互換性が良い）。明示的に求められたときだけ minterpolate で補間する（transform のアニメーションにはよく効き、複雑な画面ではアーティファクトが出やすい）。本物の 60fps は render-video-seek.js でフレームごとに seek して直接録る
- GIF は palette 最適化済みで、30s のアニメーションを 3MB 前後に収められる

サイズやフレームレートを変えたいときは言ってください。
```

## ユーザーからのよくある追加の要望

| ユーザーの言葉 | 対応 |
|---|---|
| 「大きすぎる」 | MP4：CRF を 23〜28 に上げる。GIF：解像度を 600 に、または fps を 10 に下げる |
| 「GIF がぼやける」 | `gif_width` を 1280 に上げる。または MP4 を代わりに勧める（X や Instagram も対応） |
| 「縦の 9:16 にしたい」 | HTML のソースを `--width=1080 --height=1920` にして録り直す |
| 「透かしを入れたい」 | ffmpeg で `-vf "drawtext=..."` を加えるか、PNG を `overlay=` する |
| 「背景を透明にしたい」 | MP4 は alpha 非対応。WebM VP9 + alpha か APNG を使う |
| 「可逆にしたい」 | CRF を 0 + preset veryslow にする（ファイルは 10 倍大きくなる） |

## スキル宣伝の透かしのテンプレート（アニメーションの書き出し専用）

`references/modules/motion.md` は、アニメーションの MP4/GIF に既定で透かしを入れると定めている。テンプレートは以下（暗い地では `rgba(255,255,255,0.35)` に変える。サードパーティのブランドのアニメーションには「非公式 · 」の接頭辞を付ける）：

```jsx
<div style={{
  position: 'absolute', bottom: 24, right: 32,
  fontSize: 11, color: 'rgba(0,0,0,0.4)',
  letterSpacing: '0.15em', fontFamily: 'monospace',
  pointerEvents: 'none', zIndex: 100,
}}>
  Created by nop-design
</div>
```
