# HyperFrames レンダリングバックエンド · 選定の境界と操作マニュアル

> 2026-07-17 の実測で検証に通った後に導入（ツールチェーン/和文フォント/プロキシ環境/移行/3D の 5 項目すべて合格。主要なデータは本文に埋め込み済み）。
> HyperFrames は HeyGen がオープンソースで公開している HTML→動画のフレームワーク（Apache 2.0）：純粋な HTML + 一時停止した GSAP timeline を、ヘッドレスブラウザがフレームごとに seek して決定的にレンダリングする。

## 選定の境界（作業前にまずこの表を見る）

| 場面 | どのレンダリング経路を使うか |
|---|---|
| 新しいアニメーションのプロジェクト（既定） | **HyperFrames**。監査ツール一式が無料で付き、3D/GSAP/Lottie/shader がすべて使える |
| 3D / パーティクル / 物理的な慣性 / shader のトランジションが必要 | HyperFrames（自前の Stage ではできない） |
| 古い Stage のデモを再利用/改版する | ついでに移行する（アダプターのレシピは下記。1 本 20〜30 分）。再レンダリングだけで手を加えないなら、引き続き render-video-seek.js を使う |
| 弱いランタイム（npm がない / 依存を入れられない / 単一ファイルを納品してユーザーがダブルクリックで開く） | 自前の Stage（assets/animations.jsx）。従来の手順のまま |
| インタラクティブなデモ（ユーザーがブラウザで触る。動画は書き出さない） | 自前の Stage か普通の HTML。HyperFrames はレンダリングのパイプラインで、インタラクションのフレームワークではない |
| ナレーション付きの長尺動画（narration_stage で駆動） | **自前の narration パイプライン**（voiceover-pipeline.md + render-narration.sh）。今のところ HyperFrames は使わない——2 つの時間源/字幕/音声の timeline が自前の Stage と深く結びついている。「アニメーションは既定で HyperFrames」の行と同時に当てはまるときは、この行で判断する |
| 大量のパラメーター化動画（一人ひとり違う/テンプレートの文字差し替え） | Remotion（計画の方向 5 を参照。このスキルの主な流れとは独立） |

**デザインの言語が常に発注者**：物語の構造、easing の体系、SFX/BGM の 2 トラック方式はすべてこれまでどおり有効（animation-best-practices.md / audio-design-rules.md）。HyperFrames は実装とレンダリングの道具にすぎない。GSAP の実装レシピは `references/gsap-recipes.md` を参照。

## プロジェクトの雛形

> ⚠️ インストール前の注意：`hyperframes init` はプロジェクトのファイルを生成するだけでなく、**19 個の hyperframes skill を
> `~/.claude/skills/` にインストールする**（レンダリングバックエンドの合成の約束事を書いた文書で、実行可能な hook のない純粋な文書）。気になるなら先に
> `npx hyperframes docs` でローカルの文書一覧を見てから init するかどうかを決める。

```bash
npx -y hyperframes init プロジェクト名 --example blank   # 非対話で実行するには --example が必須
cd プロジェクト名 && npm install
```

index.html / hyperframes.json / meta.json / package.json（CLI のバージョンを pin）+ プロジェクト単位の CLAUDE.md を生成する。init は 19 個の hyperframes skill を `~/.claude/skills/` に入れる。合成の書き方の約束事は hyperframes-core skill の SKILL.md を読む（init が各ランタイムのスキルディレクトリに入れる。Claude Code の既定は `~/.claude/skills/`。スキルの仕組みがないランタイムでは代わりに `npx hyperframes docs` のローカル文書を直接読む）。ローカル文書は `npx hyperframes docs <topic>`（data-attributes / gsap / rendering / troubleshooting）。

**バージョンの方針**：プロジェクトの package.json は正確なバージョンを pin する（現在実測済みは 0.7.61）。更新が非常に速い（300 以上の releases）ので、アップグレードはまず `npx hyperframes@latest upgrade --project . --check` で差分を見て、回帰用のデモを一通り走らせてから行う。

## 合成の約束事の早見表（完全版は hyperframes-core を読む）

- ルートコンテナ：`data-composition-id` + `data-start` + `data-duration` + `data-width/height`
- 時間を持つ各要素：`class="clip"` + `data-start` + `data-duration` + `data-track-index`
- timeline は paused にして登録する：`window.__timelines["合成id"] = gsap.timeline({paused:true})`
- 動画素材は `muted` にし、音声トラックは別の `<audio>` 要素にする
- **決定的なロジックだけを許す**：`Date.now()` / `Math.random()` / 実行時のネットワーク fetch は禁止。乱数はシード付きの関数を使う
- フォント：Google Fonts はコンパイラが自動で取得し、決定的な @font-face を注入する（キャッシュは `~/.cache/hyperframes/fonts/`）。純粋なシステムフォント（Hiragino Sans など）は `@font-face { font-family:"Hiragino Sans"; src: local("Hiragino Sans"); }` を 1 行加えれば lint を通る
- Three.js は `hf-seek` イベントのアダプター（`~/.claude/skills/hyperframes-animation/adapters/three.md`）を使い、ルートコンテナに `data-duration` を明示する必要がある

## 古いデモの移行 · アダプターのレシピ（実測 1 本 20〜30 分）

自前の Stage/純粋な render(t) のアニメーションは書き直さなくてよい。4 ステップ：

1. **コンテナで包む**：外側を合成の data 属性を持つ `#root` で包む。`.stage` 全体を唯一の clip にするのが最も手軽（`class="stage clip"` + data-start/duration/track-index）。`.stage` は fixed の中央寄せから absolute inset:0 に変え、html/body は 1920×1080 に固定する
2. **自走を削る**：rAF の tick ループ、fitStage/resize のリスナー、replay ボタン、`__ready/__setTime/__seek` の約束事はすべて削除する（レンダラーには不要）
3. **プロキシの tween を掛ける**（核心の 12 行）：
   ```js
   const proxy = { t: 0 };
   const tl = gsap.timeline({ paused: true });
   tl.to(proxy, { t: DURATION, duration: DURATION, ease: "none",
     onUpdate: () => render(proxy.t) }, 0);
   window.__timelines = window.__timelines || {};
   window.__timelines["main"] = tl;
   render(0);   // 必須：timeline が t=0 で止まっていると onUpdate が呼ばれないので、この行がないと最初のフレームが初期化されないことがある
   ```
4. **transition を洗う**：全文から `transition:` の宣言を探す。CSS transition + class の切り替えは実時間で動き、フレームごとの seek では非決定的になるので、render(t) 内の t の純粋関数（lerp）に必ず書き換える

## 検査とレンダリング

```bash
npm run check                        # lint+runtime+layout+motion+contrast の 5 つの関門の監査
npx hyperframes check --no-contrast  # 暗い映画調専用（下記参照）
npx -y hyperframes@<pin したバージョン> render --fps 60   # 最終レンダリング。既定は 30fps
```

- **check はエラー 0 でなければレンダリングしない**（contrast の関門を除く）。lint は letterSpacing のちらつき、フォントの欠落、非決定性など、「警告の出ない見た目のバグ」をまとめて止められる
- **contrast の関門の扱い**：WCAG 4.5:1 で検査するので、暗い映画調の低コントラストな透かし/装飾の文字（透明度 16〜40%）とは根本的にぶつかり、しかも要素ごとの免除がない。暗い cinematic の成果物は一律に `--no-contrast`、残りの 4 つの関門は引き続きエラー 0 が必須。明るい地の情報型の成果物では飛ばさない。contrast のエラーはたいてい本物の問題
- **2 段階のレンダリング**：まず既定の 30fps で素早く出し、目視＋フレームの切り出しで確認が通ってから `--fps 60` で最終レンダリング。60fps 600 フレーム 1080p で実測約 20 秒
- レンダリング成果物側の検査（audio stream / 黒フレーム / ラウドネス / 長さ）は `scripts/verify-video.sh` を使う（verification.md を参照）

## 透明チャンネル（オーバーレイの装飾文字/パーツを編集トラックに直接重ねる）

`npx hyperframes render --format mov` は ProRes 4444（yuva444p12le、alpha 付き。2026-07-17 の実測で色地に重ねると柔らかい影まで正しく半透明になった）を出力する。`--format webm` も同じく透明付きで容量が小さい。`--format png-sequence` は AE/DaVinci 用の RGBA の連番を出す。合成側の要点：html/body の背景は `transparent` にし、地色を敷かない。装飾文字/角のマーク/lower-third のようなオーバーレイ素材は、これで切り抜きなしに直接編集トラックに入れられる。MOV は容量が大きい（ProRes の可逆に近い品質で、4 秒で 15MB 程度）ので編集の受け渡し用に。ネットワークでの受け渡しは webm を使う。

## 音声

HyperFrames の合成では `<audio>` 要素をそのままタイムラインに入れられる（BGM/ナレーションを映像と一緒にレンダリング）。今の音声の手順は変わらない：SFX/BGM の 2 トラック方式は audio-design-rules.md に従い、add-music.sh / mix-voiceover.sh で後からミックスしてもよい。どちらが良いかは実戦で決め、今は強制しない。SFX の打ち込みは `scripts/sfx-cues.sh <動画> <cue 表.tsv> <出力>` を使う（cue 表 = 秒数/sfx のパス/音量 dB の 3 列。B00 の実戦から得たもので、表を直して再実行すれば 10 秒で出力できる）。

## 落とし穴の差分（自前のパイプラインと比べて）

自前のパイプラインの落とし穴（animation-pitfalls.md §7/10/12/13 の録画の約束事、§6 のフォントのタイミング、§15/17 のネットワーク）は HyperFrames バックエンドには**当てはまらない**：録画の約束事はフレームワーク内部で処理され、フォントはコンパイル時に取得され、CDN はプロキシ下でも実測で通る。新しい落とし穴は計 4 つで、animation-pitfalls.md §18-21 に記録済み：CSS transition の非決定性、プロキシ tween の最初のフレーム、contrast の関門との衝突、fromTo の immediateRender による幻影。
