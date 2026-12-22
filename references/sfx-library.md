# SFX Library · nop-design

> このファイルは効果音のカテゴリとファイル名の一覧です。音源ファイルは**同梱していません**。ここに挙げたカテゴリとファイル名は「どんな音が何秒あるとよいか」の目安として使い、ユーザーが用意した音源を `assets/audio/sfx/<category>/<name>.mp3` に置くと、下記のパスとキュー例がそのまま使えます（`assets/audio/README.md` 参照）。

> アニメーション/プレゼン/製品デモのあらゆる場面を想定している。

**置き場所**：`assets/audio/sfx/<category>/<name>.mp3`
**数**：37 個の SFX
**音質の目安**：44.1kHz MP3、Apple の発表会級の明瞭さ、余計なリバーブなし

---

## ディレクトリ構成

```
assets/audio/sfx/
├── keyboard/      type, type-fast, delete-key, space-tap, enter
├── ui/            click, click-soft, focus, hover-subtle, tap-finger, toggle-on
├── transition/    whoosh, whoosh-fast, swipe-horizontal, slide-in, dissolve
├── container/     card-snap, card-flip, stack-collapse, modal-open
├── feedback/      success-chime, error-tone, notification-pop, achievement
├── progress/      loading-tick, complete-done, generate-start
├── impact/        logo-reveal, logo-reveal-v2, brand-stamp, drop-thud
├── magic/         sparkle, ai-process, transform
└── terminal/      command-execute, output-appear, cursor-blink
```

---

## 早見表

### ⌨️ Keyboard（キーボード入力）

| ファイル | 長さ | 用途 | Prompt の要点 |
|---|---|---|---|
| `sfx/keyboard/type.mp3` | 0.5s | キーを 1 回打つ（mechanical keyboard single key） | mechanical keyboard single key press |
| `sfx/keyboard/type-fast.mp3` | 1.5s | 速く続けて打つ（プロンプトの入力のデモ） | fast continuous typing rhythm, apple magic keyboard |
| `sfx/keyboard/delete-key.mp3` | 0.5s | backspace で消す | single backspace key, low pitched thud |
| `sfx/keyboard/space-tap.mp3` | 0.5s | スペースキーを軽く打つ | soft spacebar tap, wide flat |
| `sfx/keyboard/enter.mp3` | 0.5s | Enter で確定 | enter key press, crisp tactile |

### 🎯 UI（画面のインタラクション）

| ファイル | 長さ | 用途 | Prompt の要点 |
|---|---|---|---|
| `sfx/ui/click.mp3` | 0.5s | 標準の UI のクリック | crisp modern interface click |
| `sfx/ui/click-soft.mp3` | 0.5s | 柔らかい UI のクリック（副次的なボタン/リンク） | soft gentle button click, mid pitched |
| `sfx/ui/focus.mp3` | 0.5s | 要素のフォーカス/選択 | subtle focus tone, element highlight |
| `sfx/ui/hover-subtle.mp3` | 0.5s | ホバーの合図（ごく短いフィードバック） | barely audible tick, air whisper |
| `sfx/ui/tap-finger.mp3` | 0.5s | モバイルの tap（iOS の画面） | finger tap on touchscreen, muted thud |
| `sfx/ui/toggle-on.mp3` | 0.5s | スイッチをオンにする | ios toggle switch flip, satisfying click |

### 🌊 Transition（トランジション）

| ファイル | 長さ | 用途 | Prompt の要点 |
|---|---|---|---|
| `sfx/transition/whoosh.mp3` | 0.5s | 標準の whoosh | air whoosh transition |
| `sfx/transition/whoosh-fast.mp3` | 0.6s | 速い whoosh（見出しが飛び込む、ラベルの切り替え） | quick fast air whoosh, cinematic |
| `sfx/transition/swipe-horizontal.mp3` | 0.7s | 横方向のスワイプ（カルーセル、タブの切り替え） | smooth left-to-right air movement |
| `sfx/transition/slide-in.mp3` | 0.6s | 要素のスライドイン（サイドパネル、ドロワー） | smooth soft whoosh with arrival |
| `sfx/transition/dissolve.mp3` | 0.8s | 柔らかく溶ける（画像のフェードアウト・イン） | soft dissolve, airy shimmer |

### 🃏 Container（カード/コンテナ）

| ファイル | 長さ | 用途 | Prompt の要点 |
|---|---|---|---|
| `sfx/container/card-snap.mp3` | 0.5s | カードが吸着/定位置に収まる | card snap into place |
| `sfx/container/card-flip.mp3` | 0.7s | カードを裏返す（表と裏の切り替え） | playing card flip, crisp snap |
| `sfx/container/stack-collapse.mp3` | 0.8s | 積み重ねがまとまる（リストの集約） | cards stacking, paper taps collapsing |
| `sfx/container/modal-open.mp3` | 0.6s | モーダルが開く | modal popping open, whoosh + thud |

### 🔔 Feedback（通知/フィードバック）

| ファイル | 長さ | 用途 | Prompt の要点 |
|---|---|---|---|
| `sfx/feedback/success-chime.mp3` | 1.0s | 成功の合図（支払い完了、タスク完了） | two ascending bell tones, ios-style |
| `sfx/feedback/error-tone.mp3` | 0.7s | エラーの合図（警告、失敗） | descending two-note warning, soft |
| `sfx/feedback/notification-pop.mp3` | 0.6s | メッセージが出る（toast、通知） | notification bloop, ios message alert |
| `sfx/feedback/achievement.mp3` | 1.5s | 達成（マイルストーン、バッジ） | triumphant rising arpeggio, game-style |

### ⏳ Progress（進捗/状態）

| ファイル | 長さ | 用途 | Prompt の要点 |
|---|---|---|---|
| `sfx/progress/loading-tick.mp3` | 0.5s | 読み込みの刻み（プログレスバーの拍） | soft short pulse, minimal ambient |
| `sfx/progress/complete-done.mp3` | 0.8s | 完了の確認（step の完了） | two ascending satisfying tones |
| `sfx/progress/generate-start.mp3` | 0.8s | AI が生成を始める | soft rising shimmer, magical whoosh |

### 💥 Impact（ブランド/インパクト）

| ファイル | 長さ | 用途 | Prompt の要点 |
|---|---|---|---|
| `sfx/impact/logo-reveal.mp3` | 0.7s | ロゴのインパクト | logo reveal thud |
| `sfx/impact/logo-reveal-v2.mp3` | 1.5s | より長いロゴのインパクト（映画的） | cinematic bass hit with shimmer tail |
| `sfx/impact/brand-stamp.mp3` | 1.0s | 判を強く押す（認証、押印） | rubber stamp thud, paper contact |
| `sfx/impact/drop-thud.mp3` | 0.7s | 物が落ちて着地する（挿入、配置） | heavy thud, wood surface contact |

### ✨ Magic（AI による変化）

| ファイル | 長さ | 用途 | Prompt の要点 |
|---|---|---|---|
| `sfx/magic/sparkle.mp3` | 0.8s | 魔法のきらめき（AI のハイライト、驚き） | bright twinkling stars, fairy dust |
| `sfx/magic/ai-process.mp3` | 1.2s | AI の処理音（thinking の状態） | modulating digital hum with shimmer |
| `sfx/magic/transform.mp3` | 1.0s | 変形のトランジション（morph の効果） | rising shimmer whoosh with sparkle tail |

### 💻 Terminal（コマンドライン）

| ファイル | 長さ | 用途 | Prompt の要点 |
|---|---|---|---|
| `sfx/terminal/command-execute.mp3` | 0.5s | コマンドの実行 | crisp digital beep with tick, hacker ui |
| `sfx/terminal/output-appear.mp3` | 0.6s | 出力が現れる | rapid digital ticks, retro printout |
| `sfx/terminal/cursor-blink.mp3` | 0.5s | カーソルの点滅 | subtle soft digital pulse, rhythmic |

---

## 場面ごとのおすすめの組み合わせ

### 💻 Terminal のインタラクションのデモ
```
type (0.5s) → enter (0.5s) → command-execute (0.5s) → output-appear (0.6s)
```
ループの要素：`cursor-blink` を idle のときの環境音にする。

### 🃏 カードを選ぶ流れ
```
hover-subtle (0.5s, UI のホバー) → click-soft (0.5s, クリック) → card-snap (0.5s, 定位置へ)
```
上級版：`card-flip` で表と裏を切り替える。

### 🤖 AI 生成の全体の流れ
```
generate-start (0.8s, 開始) → ai-process (1.2s, 処理) → sparkle (0.8s, きらめき) → complete-done (0.8s, 完了)
```
エラーのときは `complete-done` の代わりに `error-tone` を使う。

### 🎬 Logo Reveal（ブランドの瞬間）
```
whoosh-fast (0.6s, 前振り) → logo-reveal-v2 (1.5s, 着地) → sparkle (0.8s, 余韻)
```
簡略版：`whoosh → logo-reveal`（基本の 2 点セット）。

### 📱 UI のインタラクションのデモ（モバイル）
```
tap-finger (0.5s, タップ) → slide-in (0.6s, パネルがスライドイン) → toggle-on (0.5s, スイッチ)
```
完了後：`success-chime` または `notification-pop`。

### 📊 データの可視化/ダッシュボード
```
loading-tick (0.5s, 拍) × N → complete-done (0.8s, データが揃う) → achievement (1.5s, 印象的な着地)
```

### 🎯 フォーム送信の流れ
```
click-soft (0.5s) → loading-tick ×2 (1.0s) → success-chime (1.0s)
```
失敗の分岐：`error-tone (0.7s)`。

### 🪄 Magic Transform の場面
```
whoosh-fast (0.6s) → transform (1.0s) → sparkle (0.8s)
```
向いている：要素の変形、効果の前後比較、「AI が書き直す」などのデモ。

---

## 使い方の規範

### 音量の目安（apple-gallery-showcase.md の音声 2 トラック方式から）
- **SFX の主トラック**：`1.0`（減衰させない）
- **BGM の背景トラック**：`0.4 ~ 0.5`（SFX がはっきり抜ける）
- **複数の SFX を重ねる**：`amix=inputs=N:duration=longest:normalize=0` でダイナミックレンジを保つ

### ffmpeg でつなぐテンプレート
```bash
# 1 つの SFX を時間に合わせる：
ffmpeg -i video.mp4 -itsoffset 2.5 -i sfx/ui/click.mp3 \
  -filter_complex "[0:a][1:a]amix=inputs=2:duration=longest:normalize=0[a]" \
  -map 0:v -map "[a]" output.mp4

# 複数の SFX + BGM：
ffmpeg -i video.mp4 \
  -itsoffset 1.0 -i sfx/transition/whoosh-fast.mp3 \
  -itsoffset 1.6 -i sfx/impact/logo-reveal-v2.mp3 \
  -i bgm.mp3 \
  -filter_complex "[3:a]volume=0.4[bgm];[0:a][1:a][2:a][bgm]amix=inputs=4:normalize=0[a]" \
  -map 0:v -map "[a]" output.mp4
```

### 選び方の決定木
1. **触覚的な動作がある**（タイプ/クリック/スワイプ）→ `keyboard/` or `ui/`
2. **要素の登場/退場** → `transition/`
3. **コンテナ層の操作**（カード/モーダル） → `container/`
4. **状態のフィードバック**（成功/失敗/通知） → `feedback/`
5. **進捗/時間の経過** → `progress/`
6. **ブランドの着地/重要な瞬間** → `impact/`
7. **AI の魔法/変化** → `magic/`
8. **コマンドライン/コードのデモ** → `terminal/`

### 音を積み重ねすぎない
- 同じ時点で同時に鳴らすのは `max 2 個の SFX`
- BGM を 0.3 未満に下げたときは 3 個まで
- ブランドのインパクトのときは他の SFX を空ける（0.2s 空けてから着地）

---

## Prompt の書き方の原則（再利用向け）

参考のスタイル：`apple keynote, tight, minimal, no reverb unless ambient, crisp, elegant`

**良い prompt の 3 要素**：
1. **音の物理的な描写**：どんな物の、どんな動作か（"mechanical keyboard single key press"）
2. **質感/スタイルの限定**：apple-style / ios-style / cinematic / retro
3. **悪い例の除外**：no reverb / clean studio / minimal

❌ "click sound"
✅ "crisp ui button click, clean modern interface sound, apple-style, high pitched"

❌ "magic"
✅ "bright twinkling stars sound, high pitched glittery chime, fairy dust"

---

## 詳しくは
- 音声の 2 トラック方式と ffmpeg でのつなぎ方：`apple-gallery-showcase.md`
- 音の設計の規則：`audio-design-rules.md`
