# モジュール · アニメーション / 動画 / プロモ映像

タイムライン駆動のものはすべてここ：HTML アニメーション、製品の機能デモ、ローンチフィルム、ナレーション付きの解説動画、MP4/GIF の書き出し。本スキルで最も機能が多いモジュールなので、独自のルーティングを持つ。まず SKILL.md の必須ルールを通し（三方向性ゲートも同様に通す。初稿の形態は方向性ボード）、それからこの手引きに従う。

## まず作品の種類を判断する

| 種類 | 主線 | 必読 |
|---|---|---|
| 短いアニメーション / コンセプトデモ（1 分未満、ナレーションなし） | 下の「共通フロー」 | `storyboard-basics.md` → `animation-pitfalls.md` → バックエンドのファイル |
| 製品 UI が主役（機能デモ、広告案件、UI 紹介） | 共通フロー＋UI 展示 | `ui-demo-animation.md`（スクリーンショットのカメラワーク vs HTML 再構築の判断ツリー、UI 展示の 8 つの型）＋ `assets/cursor.jsx` |
| ローンチフィルム / ブランドプロモ映像（「Apple 級」の期待） | 三方向性ボード → 決定後に一万字級の演出台本を書く | `launch-film-director-notes.md`、`cinematic-patterns.md` |
| ナレーション付きの長尺動画（1 分以上、一つの概念を説明しきる） | ナレーション駆動：先にナレーション原稿を書き、それから画面を作る | `voiceover-pipeline.md`＋ `assets/narration_stage.jsx` |
| 素材が多く同質（20 以上のスクリーンショット／作品で規模を表現） | ギャラリー型シーン | `hero-animation-case-study.md`、`apple-gallery-showcase.md` |
| 複数バージョンを見たい / 複数プラットフォームに配信 | 多視点並列 | `multi-perspective-parallel-case-study.md` |

（上記の参照先はいずれも `references/` 配下。本モジュール以外は未翻訳）

## 共通フロー

1. **三方向性ボード**：方向性ごとにボード 1 枚——hero キーフレームの実 HTML 静止画スクリーンショット ×1–2＋カラーパレットの帯＋一文の雰囲気ポジショニング＋参照作品名。完成映像を 3 本作るのではないが、必ず実際にレンダリングした画面であること（`references/directions.md`）。3 方向性の違いは色だけでなく、動きの言語と素材に表れるようにする。
2. **絵コンテカード**：どのアニメーションも着手前に軽量な絵コンテカードを出す。各カットはまず「動く表紙」から（`storyboard-basics.md` §5 の形式。[CAMERA] 列と検収フレーム番号を含む）。20 秒以上の作品は絵コンテカードを `director-script.md`（演出台本）に書き、**視覚密度の条項**も書く——物語とカメラワークしか書いていない演出台本からはワイヤーフレームしか生まれない（`animation-best-practices.md` §6.5）。
3. **カメラ言語**：zoom / pan / トランジションなどのカメラ単位の動きは、まず `camera-language.md`（予算制、カット間の文法）を読み、実装は `gsap-recipes.md` §9 を見る。
4. **バックエンドを選び**（下表）、アニメーションを書く。手を動かす前に `animation-pitfalls.md` を必ず読む。
5. **フレームを見る**：重要な瞬間をキャプチャし、実際に見る——クリッピング、衝突、空フレーム、紙の上でしか成立しないリズム。シーンが切り替わった直後の 1 秒もキャプチャする。
6. **音**：ユーザーの音源があれば SFX＋BGM 付きの MP4 を納品する（下の「音」）。
7. **書き出しと検証**（下の「書き出し」）。

## バックエンド

| バックエンド | いつ使うか | 読むもの |
|---|---|---|
| **HyperFrames**（新規アニメーションのデフォルト） | 完成映像にレンダリングしたい、決定論性が必要、60fps が必要 | `hyperframes-backend.md`（選定の境界、合成の契約、旧デモの移行）＋ `gsap-recipes.md` |
| **Stage + Sprite**（`assets/animations.jsx`） | 単一ファイル納品、純粋なインタラクティブデモ、軽量ランタイム | `animations.md` |
| ナレーション駆動（`assets/narration_stage.jsx`） | 音声付きの長尺動画 | `voiceover-pipeline.md` |

Stage / Sprite を手書きする（`animations.jsx` を使わない）場合は次の 2 点を必ず実装する。でないと動画録画で必ず問題が出る：tick の最初のフレームで同期的に `window.__ready = true` を設定する；`window.__recording === true` を検出したら `loop = false` を強制する。

## 最もよくある 2 つの失敗

- **音声付きの PowerPoint**：各シーンが独立したレイアウト＋文字の fade-up＋ページ全体の opacity 切り替え。作品全体は一つの連続した動きの物語であるべき：1–2 個の hero element を選んでシーンをまたいで存在させ続け、各区間はその状態変化とし、シーン間は切らずに morph する（`voiceover-pipeline.md`「鉄則」）。
- **画面内に偽の chrome を描く**：下部のプログレスバー、タイムコード、著作権表示の帯が Stage 組み込みのスクラバーとぶつかる。画面には物語の内容だけを置く（`animation-pitfalls.md` §11）。

## 音

無音版は半製品。BGM＋SFX の 2 トラックを同時に作る。BGM だけでは完成度 3 分の 1。

**nop-design は BGM・効果音を同梱しない**（ライセンスが明確でない素材を再配布しないため）。音源はユーザーが用意したものだけを使う：

- まず音源の有無をユーザーに確認する。`assets/audio/`（または環境変数 `NOP_DESIGN_AUDIO_DIR` / `NOP_DESIGN_SFX_DIR`）に置いてあるか、使ってよいファイルのパスをもらう。置き方は `assets/audio/README.md`
- 音源がない場合：キューリスト（何秒にどんな音を何 dB で）だけを設計して納品物に添え、無音版であることを明記する。ネットから音源を勝手にダウンロードしない
- SFX は `audio-design-rules.md` に従ってキューリストを設計する。カテゴリと用途の目安は `sfx-library.md`（カテゴリとファイル名の一覧。音源は同梱していない）。ローンチ hero は 10 秒あたり約 6 個、ツールデモは 10 秒あたり 0–2 個。`scripts/sfx-cues.sh` でタイミングを打つ
- BGM：`scripts/add-music.sh --music=<ユーザーの音源>`（または `assets/audio/bgm-<mood>.mp3` を置いて `--mood=<mood>`）
- 納品前に `ffprobe -select_streams a` で音声トラックがあることを確認する
- ユーザーが「音声不要」「画面だけ」「自分でナレーションを入れる」と言った場合はスキップする

## 書き出し

- HyperFrames：`npm run check`（5 項目の監査。暗めのシネマ調なら `--no-contrast` を付ける）→ `npx hyperframes render --fps 60` → `scripts/verify-video.sh`
- 自前パイプライン：`scripts/render-video.js`（25fps の中間成果物）または `scripts/render-video-seek.js --fps=60`（フレームごとの seek。本物の 60fps で黒フレームなし。Stage のクロックを使う場合）→ `scripts/convert-formats.sh` で 60fps の MP4 とパレット最適化済み GIF を派生
- ナレーション付き：`bash "$HD/scripts/render-narration.sh" demo.html --timeline=_narration/timeline.json [--bgm=<ユーザーの音源>]`（内部で `scripts/mix-voiceover.sh` を呼んで人の声をミックスする。単独のミックスにもそのまま使える）
- 最終レンダリング後、`scripts/verify-video.sh` でフレームを切り出して目で見る（nop-design はクラウドの AI 映像レビューを同梱しない）
- 詳しい説明：`video-export.md`

**透かし**：アニメーションの成果物にはデフォルトで「Created by nop-design」を入れる（スライド、インフォグラフィック、プロトタイプ、Web ページには入れない）。第三者ブランドの非公式オマージュアニメーションには接頭辞「非公式制作 · 」を付ける。ユーザーが不要と言えば外す。テンプレートは `video-export.md` の最終節。

**ゲート**：45 秒以上の長尺をレンダリングする前に、`scripts/design-gate-hook.sh` が `direction-approved.md` を確認し、ファイルがなければレンダリングを止める。ユーザーが明示的にスキップと言った場合は `SKIP_DESIGN_GATE=1` で通す。

## スターターコンポーネント

| ファイル | 用途 |
|---|---|
| `assets/animations.jsx` | Stage＋Sprite＋useTime＋Easing＋interpolate |
| `assets/narration_stage.jsx` | NarrationStage＋Scene＋Cue＋Subtitles（ナレーション駆動） |
| `assets/cursor.jsx` | 製品デモ内のカーソル：4 種類の形、弧を描く軌跡、クリックの波紋、フレーム決定論 |
| `assets/ios_frame.jsx`、`android_frame.jsx`、`macos_window.jsx`、`browser_window.jsx` | デバイスとウィンドウの外枠 |

## エンジン層（予約）

このモジュールの方法論（演出判断、動きの言語、リズム、音響設計）と実行エンジン（レンダリング、発音、検証）は分かれた 2 つの層である。上に挙げたのは既存のエンジン。今後新しいエンジンを接続するときは「バックエンド」表と「音」「書き出し」の 2 節に接続すればよく、方法論層のファイルは変更しなくてよい。
