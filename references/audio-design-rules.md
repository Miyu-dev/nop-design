# 音のデザインの規則 · nop-design

> すべてのアニメーションのデモに音を付けるためのレシピ。`sfx-library.md`（素材の一覧）と組み合わせて使う。
> 実戦で鍛えたもの：nop-design 発表 hero v1〜v9 の反復 · Anthropic の公式映像 3 本の Gemini による詳細な分解 · 8000 回以上の A/B 比較

---

## 核となる原則 · 音の 2 トラック方式（鉄則）

アニメーションの音は**2 つの層に分けて独立に設計しなければならず**、1 層だけにしてはいけない：

| 層 | 役割 | 時間の尺度 | 映像との関係 | 占める周波数帯 |
|---|---|---|---|---|
| **SFX（拍の層）** | 映像の各 beat に印を付ける | 0.2〜2 秒の短いもの | **強い同期**（フレーム単位で揃える） | **高域 800Hz+** |
| **BGM（雰囲気の下地）** | 感情の下地、音場 | 20〜60 秒続く | 弱い同期（段落単位） | **中低域 <4kHz** |

**BGM だけのアニメーションは欠陥品**——観る人は無意識に「絵は動いているのに音が応えていない」と感じ、安っぽさの根源はここにある。

---

## 黄金基準 · 黄金の配分

これらの数値は Anthropic の公式映像 3 本 + 自分たちの v9 確定版を実測で比較して得た**工学的な固定のパラメーター**で、そのまま当てはめればよい：

### 音量
- **BGM の音量**：`0.40-0.50`（フルスケール 1.0 に対して）
- **SFX の音量**：`1.00`
- **ラウドネスの差**：BGM は SFX のピークより **-6 から -8 dB 低く**（SFX の絶対的な大きさで目立たせるのではなく、ラウドネスの差で目立たせる）
- **amix のパラメーター**：`normalize=0`（normalize=1 は決して使わない。ダイナミックレンジが平らに潰れる）

### 周波数帯の分離（P1 の固定の最適化）
Anthropic の秘訣は「SFX の音量が大きい」ことではなく、**周波数帯の階層化**：

```bash
[bgm_raw]lowpass=f=4000[bgm]      # BGM を 4kHz 未満の中低域に制限
[sfx_raw]highpass=f=800[sfx]      # SFX を 800Hz+ の中高域に押し上げる
[bgm][sfx]amix=inputs=2:duration=first:normalize=0[a]
```

理由：人の耳は 2〜5kHz の範囲（「presence 帯域」）に最も敏感で、SFX がすべてこの範囲にあり、BGM が全帯域を覆っていると、**SFX が BGM の高域に覆い隠される**。highpass で SFX を押し上げ + lowpass で BGM を押し下げれば、両者はスペクトル上でそれぞれの場所を占め、SFX の明瞭さが一段上がる。

### Fade
- BGM の入り：`afade=in:st=0:d=0.3`（0.3s。ぶつ切りを避ける）
- BGM の終わり：`afade=out:st=N-1.5:d=1.5`（1.5s の長い尾で締めくくる）
- SFX は自前の envelope を持つので、別途 fade は要らない

---

## SFX の cue の設計の規則

### 密度（10 秒あたりいくつの SFX か）
Anthropic の映像 3 本の SFX の密度を実測すると 3 段階ある：

| 映像 | 10s あたりの SFX 数 | 製品の性格 | 場面 |
|---|---|---|---|
| Artifacts（ref-1） | **~9 個/10s** | 機能が密集、情報が多い | 複雑なツールのデモ |
| Code Desktop（ref-2） | **0 個** | 純粋な雰囲気、瞑想的 | 開発ツールの集中状態 |
| Word（ref-3） | **~4 個/10s** | バランス、オフィスのリズム | 生産性ツール |

**経験則**：
- 製品の性格が冷静/集中 → SFX の密度は低く（0〜3 個/10s）、BGM が主
- 製品の性格が活発/情報が多い → SFX の密度は高く（6〜9 個/10s）、SFX がリズムを駆動
- **映像のすべての beat を埋めない**——余白は密集より上質。**cue の 30〜50% を削ると、残ったものがよりドラマチックになる**。

### Cue を選ぶ優先度
映像のどの beat にも SFX が要るわけではない。この優先度で選ぶ：

**P0 必ず付ける**（省くと違和感がある）：
- タイピング（ターミナル/入力）
- クリック/選択（ユーザーが決める瞬間）
- 焦点の切り替え（視覚の主役の移動）
- Logo reveal（ブランドで締める）

**P1 付けることを推奨**：
- 要素の登場/退場（modal / card）
- 完了/成功のフィードバック
- AI の生成の開始/終了
- 大きなトランジション（scene の切り替え）

**P2 任意**（多いと散らかる）：
- hover / focus-in
- 進捗の tick
- 装飾的な ambient

### タイムスタンプの揃え方の精度
- **同じフレームに揃える**（誤差 0ms）：クリック/焦点の切り替え/ロゴの着地
- **1〜2 フレーム前に置く**（-33ms）：速い whoosh（観る人に心の準備を与える）
- **1〜2 フレーム後に置く**（+33ms）：物の着地/impact（現実の物理に合う）

---

## BGM を選ぶ決定木

> **nop-design での注意**：BGM は同梱していません。下の mood 名は目安です。ユーザーが用意した音源を `assets/audio/bgm-<mood>.mp3` に置くか、`--music=<path>` で直接渡してください（`assets/audio/README.md`）。

アニメーションの性格に応じて BGM のスタイルを選ぶ（音源は自分で用意する。名前の約束事は `assets/audio/bgm-*.mp3`）：

```
アニメーションの性格は？
├─ 製品発表 / 技術デモ → bgm-tech.mp3（minimal synth + piano）
├─ チュートリアルの説明 / ツールの使い方 → bgm-tutorial.mp3（warm, instructional）
├─ 教育・学習 / 原理の説明 → bgm-educational.mp3（curious, thoughtful）
├─ マーケティング広告 / ブランドの宣伝 → bgm-ad.mp3（upbeat, promotional）
└─ 同じ系統で変化が欲しい → bgm-*-alt.mp3（それぞれの代替版）
```

### BGM なしの場面（検討する価値がある）
Anthropic の Code Desktop（ref-2）を参考に：**SFX 0 + 純粋な Lo-fi の BGM** でも十分に上質になりうる。

**BGM なしを選ぶとき**：
- アニメーションの長さが 10s 未満（BGM が成立しない）
- 製品の性格が「集中/瞑想」
- 場面自体に環境音/解説の声がある
- SFX の密度がとても高いとき（聴覚の過負荷を避ける）

---

## 場面のレシピ（すぐ使える）

### レシピ A · 製品発表の hero（nop-design v9 と同じ）
```
長さ：25 秒
BGM：bgm-tech.mp3 · 45% · 帯域 <4kHz
SFX の密度：~6 個/10s

cue：
  ターミナルのタイピング → type × 4（間隔 0.6s）
  Enter     → enter
  カードの集合 → card × 4（0.2s ずつずらす）
  選択     → click
  Ripple   → whoosh
  4 回の焦点  → focus × 4
  Logo     → thud（1.5s）

音量：BGM 0.45 / SFX 1.0 · amix normalize=0
```

### レシピ B · ツールの機能デモ（Anthropic の Code Desktop を参考に）
```
長さ：30〜45 秒
BGM：bgm-tutorial.mp3 · 50%
SFX の密度：0〜2 個/10s（ごく少ない）

方針：BGM + 解説の voiceover で駆動し、SFX は**決定的な瞬間**（ファイルの保存/コマンドの実行完了）にだけ
```

### レシピ C · AI 生成のデモ
```
長さ：15〜20 秒
BGM：bgm-tech.mp3 か BGM なし
SFX の密度：~8 個/10s（高密度）

cue：
  ユーザーの入力 → type + enter
  AI が処理を開始 → magic/ai-process（1.2s のループ）
  生成の完了 → feedback/complete-done
  結果の提示 → magic/sparkle
  
見どころ：ai-process を 2〜3 回ループさせて生成の過程全体を貫ける
```

### レシピ D · 純粋な雰囲気の長回し（Artifacts を参考に）
```
長さ：10〜15 秒
BGM：なし
SFX：丁寧に設計した cue を 3〜5 個だけ使う

方針：どの SFX も主役で、BGM で「ぼやけて混ざる」問題がない。
向いている：単一製品のスローモーション、クローズアップの展示
```

---

## ffmpeg で合成するテンプレート

### テンプレート 1 · 1 つの SFX を動画に重ねる
```bash
ffmpeg -y -i video.mp4 -itsoffset 2.5 -i sfx.mp3 \
  -filter_complex "[0:a][1:a]amix=inputs=2:normalize=0[a]" \
  -map 0:v -map "[a]" output.mp4
```

### テンプレート 2 · 複数の SFX をタイムラインで合成（cue の時刻に揃える）
```bash
ffmpeg -y \
  -i sfx-type.mp3 -i sfx-enter.mp3 -i sfx-click.mp3 -i sfx-thud.mp3 \
  -filter_complex "\
[0:a]adelay=1100|1100[a0];\
[1:a]adelay=3200|3200[a1];\
[2:a]adelay=7000|7000[a2];\
[3:a]adelay=21800|21800[a3];\
[a0][a1][a2][a3]amix=inputs=4:duration=longest:normalize=0[mixed]" \
  -map "[mixed]" -t 25 sfx-track.mp3
```
**鍵となるパラメーター**：
- `adelay=N|N`：前が左チャンネルの遅延(ms)、後ろが右チャンネル。2 回書いてステレオを揃える
- `normalize=0`：ダイナミックレンジを保つ。重要！
- `-t 25`：指定した長さで切る

### テンプレート 3 · 動画 + SFX track + BGM（周波数帯の分離付き）
```bash
ffmpeg -y -i video.mp4 -i sfx-track.mp3 -i bgm.mp3 \
  -filter_complex "\
[2:a]atrim=0:25,afade=in:st=0:d=0.3,afade=out:st=23.5:d=1.5,\
     lowpass=f=4000,volume=0.45[bgm];\
[1:a]highpass=f=800,volume=1.0[sfx];\
[bgm][sfx]amix=inputs=2:duration=first:normalize=0[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k final.mp4
```

---

## 失敗パターンの早見表

| 症状 | 根本原因 | 修正 |
|---|---|---|
| SFX が聞こえない | BGM の高域に覆い隠されている | BGM に `lowpass=f=4000` + SFX に `highpass=f=800` を加える |
| 効果音がうるさく耳に刺さる | SFX の絶対音量が大きすぎる | SFX の音量を 0.7 に下げ、同時に BGM を 0.3 に下げて差を保つ |
| BGM と SFX のリズムがぶつかる | BGM の選択を誤った（強い beat のある音楽を使った） | ambient / minimal synth の BGM に替える |
| アニメーションの終わりで BGM が突然切れる | fade out をしていない | `afade=out:st=N-1.5:d=1.5` |
| SFX が重なってぼやける | cue が密すぎる + 各 SFX が長すぎる | SFX の長さを 0.5s 以内に抑え、cue の間隔を 0.2s 以上にする |
| SNS に投稿した mp4 の音が出ない | プラットフォームによっては自動再生をミュートする | 心配ない。ユーザーが開けば音が出る。gif はもともと音がない |

---

## 映像との連動（上級）

### SFX の音色を映像のスタイルに合わせる
- 暖かいベージュ/紙の感じの映像 → SFX は**木質/柔らかい**音色（Morse, paper snap, soft click）
- 冷たい黒のテクノロジーの映像 → SFX は**金属/デジタル**の音色（beep, pulse, glitch）
- 手描き/子どもらしい映像 → SFX は**漫画的/大げさ**な音色（boing, pop, zap）

今の `apple-gallery-showcase.md` の暖かいベージュの地色 → `keyboard/type.mp3`（mechanical）+ `container/card-snap.mp3`（soft）+ `impact/logo-reveal-v2.mp3`（cinematic bass）を組み合わせる

### SFX で映像のリズムを導ける
上級の技：**先に SFX のタイムラインを設計し、それから映像のアニメーションを SFX に揃える**（逆ではない）。
SFX の各 cue は「時計の tick」なので、映像のアニメーションを SFX のリズムに合わせるととても安定する——逆に SFX が映像を追うと、±1 フレーム合わないだけで違和感が出がち。

---

## 品質のチェックリスト（公開前のセルフチェック）

- [ ] ラウドネスの差：SFX のピーク - BGM のピーク = -6 から -8 dB？
- [ ] 帯域：BGM に lowpass 4kHz + SFX に highpass 800Hz？
- [ ] amix normalize=0（ダイナミックレンジを保つ）？
- [ ] BGM の fade-in 0.3s + fade-out 1.5s？
- [ ] SFX の数は適切か（場面の性格に応じて密度を選んだか）？
- [ ] 各 SFX が映像の beat と同じフレームに揃っているか（±1 フレーム以内）？
- [ ] Logo reveal の効果音の長さは十分か（1.5s を推奨）？
- [ ] BGM を切って一度聴く：SFX だけで十分なリズム感があるか？
- [ ] SFX を切って一度聴く：BGM だけで感情の起伏があるか？

2 つの層のどちらを単独で聴いても成り立っているべき。2 層を重ねたときだけ良く聞こえるなら、うまくできていない。

---

## 参考

- SFX の素材の一覧：`sfx-library.md`
- 映像のスタイルの参考：`apple-gallery-showcase.md`
- Anthropic の映像 3 本の詳しい音の分析：AUDIO-BEST-PRACTICES.md（作者のローカルの資料。リポジトリには同梱していない）
- nop-design v9 の実戦の事例：hero-animation-v9-final.mp4（作者のローカルのサンプル。リポジトリには同梱していない）
