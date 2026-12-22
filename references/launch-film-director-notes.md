# Launch Film のワークフロー：まず 1 万字の director's notes を書き、それからアニメーションを作る

> ハイスペックな視覚作品（≥ 20 秒、ブランドの物語を含む、slogan reveal を含む、X / ブログ / YouTube でのプロモーションに使われうる）の標準ワークフロー。
>
> 起動条件：タスクが「製品アップデートの紹介映像 / ブランドの launch film / launch trailer / superbowl-tier ad / brand campaign / hero animation video」で、かつ**ユーザーが品質に明確な期待を持っている**（「スーパーボウル級の質感」「10x の細部」「Apple レベル」など）。
>
> 起動しない条件：「さっとアニメーションの demo を作って」「簡単な motion graphic」「アイコン 1 つのアニメーション」ではこの流れを使わない——過剰な工学になる。

---

## 1. なぜ先に director's notes を書くのか

実戦の教訓（2026-05-11 md-html v2.0 プロジェクト）：

1 回目はいきなり HTML を書き、できたのは「プログラマー視点のアニメーション」だった——どの capability にも均等に力を入れ、リズムは一定、slogan がぶつかり合い、物語の弧がない。
2 回目はユーザーから「止まって、まず Apple の監督の視点で 1 万字の絵コンテ台本を書いて」という指示を受け、v5-director-notes.md（11500 字、13 ショットの shot-by-shot spec）を書いてから台本どおりに実装した——一発で通り、どのフレームで pause しても見応えがあり、リズムに起伏と climax があった。

**核となる違い**：台本を書くのは think、HTML を書くのは execute。先に think し尽くせば、execute は機械的な翻訳になる。先に execute すると、どの shot もその場の判断になり、必ず乱れる。

director's notes を書くのは「格好つけ」ではなく、すべての視覚の決定を**手を動かす前に**文書に落とし込むこと——どのショットも頭の中で visualize し、reasoning し、前後の文脈と trace 済みになる。HTML の実装ではもう創造的な判断をする必要がなく、忠実に翻訳するだけになる。

---

## 2. 起動の判断（まず自分に 3 つ問う）

launch film のワークフローを始める前に問う：

1. **この映像はブランドの物語を担うか？**（thesis / slogan reveal / アップデートの儀式感がある）—— はい → director's notes の流れに進む
2. **観る人は一時停止して見るか？**（スクリーンショット、X のポスター、カバー、スロー再生でのレビューの可能性）—— はい → どのフレームも見応えが必要
3. **クライアント/ユーザーに「XXX みたいにしたい」という参照があるか？**（Apple / Anthropic / Nike / Penguin / ある監督）—— はい → 視覚の文脈を明確にしなければならない

どれか 1 つでも「はい」なら流れに進む。3 つとも「いいえ」なら飛ばし、[animations.md](animations.md) の標準の流れをそのまま使う。

> 🔴 **前提のゲート（この流れより先）**：launch film でも、まず SKILL.md の 3 方向のハードゲートを通らなければならない——方向ごとに 1 枚の「方向ボード」（hero キーフレームの本物の静止画 + カラーパレット + 雰囲気を表す一文 + 参照）を作り、ユーザーが方向を選んでから、その方向を軸に 1 万字の director's notes を展開する。「Apple 級」のようなスタイルの言葉が指定されていても免除されない（2026-07-18 に実際に確認済み）。

---

## 3. Director's Notes の 5 大パートの構成

1 万字（日本語なら 10000〜12000 字 / 英語なら同等の量）の director's notes には、この 5 大パートが必ず含まれる。**どれか 1 つでも欠けていれば不完全で、品質に影響する**。

### Part I · Director's Statement（創作論、約 1500〜2000 字）

5 つの問いに答える：

1. **この映像は何ではないか？**（はっきり除外する——「これは機能紹介の映像ではない」「demo ではない」など）
2. **核となる thesis を 1 行で**——観る人が見終わって 1 文だけ覚えているとしたら、どの文か？
3. **誰の文脈と対話するか？**——5〜8 個の視覚の参照（監督 / デザイナー / ブランド / 写真家 / 作品名 + 年）を挙げ、それぞれから何を学んだかを説明する
4. **3 種類の観客像 + それぞれへの約束**：主な受け手 / 副次の受け手 / 外側の受け手、それぞれに 1 段落ずつ
5. **リズムの哲学**——スロー / 加速 / 頂点 / 緩やかな収束の曲線の説明 + emotional climax が何秒目にあるか（**最後の 1 秒とは限らない**）

最後に anti-slop checklist を 1 段落加える：**この映像がやらないこと**（具体的に挙げ、あいまいにしない）。

### Part II · Visual System（視覚システムの全体、約 1500〜2500 字）

これは工学化された視覚の spec。完成すれば、どの実行者が受け取っても一貫した視覚を作れる。

必須の小節：

- **完全なカラーパレット**：少なくとも 8〜10 色、各色に HEX + 機能の定義 + 画面に占める割合の上限
- **書体のシステム**：少なくとも 6 段階の文字サイズ、各段階に書体名 + weight + size + letter-spacing + 用途
- **グリッドのシステム**：キャンバスのサイズ + 外側の余白 + column grid + baseline grid + 鍵となるセーフエリア + 黄金分割のアンカー
- **アニメーションのシステム**：easing のライブラリ（4 本以内）+ duration の辞書 + stagger の法則 + scene の切り替えの規則
- **Chrome の要素**：映像全体を通す小さな細部（counter / chip / ticker / watermark / texture）、それぞれに位置 + 登場・退場のタイミング
- **音声のシステム**：BGM の 30 秒の推移の曲線（層に分ける）+ SFX の辞書（10 以上の cues、タイムコード + 音量 + 帯域の分離を含む）
- **反 AI slop checklist**：per-shot のセルフチェック表（10〜15 項目）

鉄則：**すべての視覚の決定は Visual System から導き、shot list でその場で新しい値を発明しない**。

### Part III · Story Arc（物語の弧、約 500〜800 字）

三幕構成 + 感情の曲線：

- **Act I · SETUP**（0 → 全体の 1/5、e.g. 30s なら 0-6s）：観る人が入り込み、問いが提示される
- **Act II · ESCALATION**（中間の 2/3）：答えが展開され、主題が敷き詰められる
- **Act III · PAYOFF**（最後の 1/4）：昇華、slogan reveal、ブランドの刻印

ASCII の感情の曲線図 + emotional climax の時点の印を含める。

**鍵となる決定**：climax は最後とは限らない。30s の映像なら climax はふつう 22-25s（29s ではない）——最後の数秒は resolution / decay で、peak ではない。この規則に違反すると、作品は必ず「竜頭蛇尾」になる。

### Part IV · Shot-by-Shot Storyboard（絵コンテ台本、約 5000〜7000 字 · 分量の 60%）

各ショットに 11 の項目を入れる（1 つも欠かせない）：

```
SHOT NN · NAME
[TIMECODE]    開始・終了の時刻 + 長さ
[FUNCTION]    このショットの物語の弧での役割（一文）
[VISUAL]      画面の構図 + 要素の位置 + 動きの方向
[CAMERA]      ショットサイズ（遠景/全景/中景/近景/クローズアップ、zoom の段階に対応）+ カメラワーク + 動機を一文。「静止」でもなぜ静止なのかを書く。push-in には具体的なアンカーを書く（語彙と予算は camera-language.md、ショットサイズの体系は storyboard-basics.md §3 を参照）
[TYPE]        組版の spec（書体 / 文字サイズ / 字間 / 行の高さ / 色 / 揃え）
[ANIM]        各要素の in/out のタイミング + easing + duration + stagger + delay
[AUDIO]       music beat + SFX cue（各ショットに対応する BGM のリズム + 必須の SFX の時刻表）
[CHROME]      四隅の要素の状態（どの chrome があるか / どれが fade in/out するか / どれが pulse するか）
[ANTI-SLOP]   このショットが通ったセルフチェック項目 + どんな 120% の細部の署名があるか
[WHY]         前のショットから受け継ぐ論理 + 次のショットへ進めるフック
```

**1 項目あたり平均 30〜80 字 → 1 ショット 400〜700 字 → 12〜15 ショット → 5000〜7000 字**。

実戦の経験：storyboard を書き終えたら**自分で一度読む**——どれか 1 ショットを消しても、映像全体は成り立つか？ 消せるなら、そのショットは余分なので消す。

### Part V · Production Manifest（制作リスト、約 800〜1200 字）

工学的な納品リスト：

- フォント読み込みの URL（preconnect を含む）
- CSS 変数（そのまま貼り付けられる）
- BGM の出どころの選定基準 + Suno/Udio の prompt のキーワード + 予備のライブラリ
- SFX の辞書（タイムコードごとに cue ごとのファイルパス + 音量を列挙）
- **キーフレームの検証計画**：12〜15 枚の pause-and-check キーフレームのタイムコード、各フレームの検証項目（fonts / positions / chrome state）を列挙
- 録画のパラメータ（fps / codec / bitrate / preset）
- ffmpeg の音声ミックスのコマンド（audio stream の検証を含む）
- 納品物のリスト（mp4 / mp4-60fps / gif / poster.png / silent.mp4 / shot-list.csv）
- 全工程の時間の見積もり（時間単位の精度）

---

## 4. director's notes を書くための 5 つの助言

**4.1 PM の口調ではなく、監督の口調で書く**

❌「This shot displays the product features.」
✅「This is the hero shot — if the audience pauses anywhere, I want it to be here.」

監督のノートは実行者が読むものだが、未来の自分が読むものでもある。一人称 + judgment の表現は、description の表現より多くの判断の手がかりを残す。

**4.2 流派の名前だけでなく、具体的な作品（年を含む）を引く**

❌「Apple-inspired」
✅「Apple 'Designed by Apple in California' (2013, dir. Mark Romanek) — 学ぶのはスローなテンポ + セリフ体 + 大きな白い地」

具体的な作品を引く利点：(a) 観る人なら誰でもネットで検索して照合できる (b) 何の具体的な技術を学ぶのか自分に考え抜かせる (c)「ぼんやりしたインスピレーション」を防ぐ。

**4.3 どの決定も first principle まで trace する**

映像全体に 1 文の first principle（"Markdown is the new typewriter." など）がある。具体的な決定——配色 / 書体 / リズム / chrome——はすべてこの 1 文まで trace できなければならない。

trace できない決定は装飾なので、消す。

**4.4 do-this より anti-slop を書くほうが重要**

「この映像がやらないこと」のリスト（紫のグラデーション / 絵文字 / Lorem ipsum / Inter display / SVG で人物を描く / 角丸カード + 左の border accent）は、「この映像がやること」のリストより品質を守る。

肯定の決定は無限にあるが、否定の checklist は有限だ——しかし否定の checklist は一度でも破れば slop になる。

**4.5 書き終えてすぐ実装しない——30 分空けてからもう一度読む**

書いているとき、頭は「生産モード」で inconsistency が見えない。30 分空けて自分の storyboard を読むと、次のことに気づく：
- 2 つのショットの役割が重複している（1 つ消す）
- あるショットで物語が飛びすぎている（つなぎを足す）
- emotional climax の位置が違う（動かす）
- chrome の要素とショットの数が合っていない（揃え直す）

この 30 分で省けるのは、後工程の 2 時間の手戻りだ。

---

## 5. Director's Notes → HTML の実装の流れ

director's notes を書き終えたら、HTML の実装の手順：

1. **starter components を再利用する**（`assets/animations.jsx` の Stage/Sprite/Easing/interpolate）— 発明し直さない
2. **CSS 変数は Visual System の Part II からそのまま貼る** — HTML の中でその場で色を変えない
3. **Sprite の start/end のタイムラインを Part IV のタイムコードと照合する** — 勝手にショットを足さない
4. **chrome の要素を独立したコンポーネントに切り出す**（ChromeA/B/C/D）。useTime() で状態の切り替えを駆動する
5. **destination cards の内容は本物で読めるものにする**（fake bar lines ではなく）—— これは v5 プロジェクトで最も何度も挙げられた 120% の細部の署名
6. **1 ショット書き終えるごとにすぐキーフレームを撮って検証する**（`?t=NN` の URL パラメータ + Playwright）。全編を書き終えてからまとめて検証しない

---

## 6. キーフレームの検証の流れ

URL パラメータの実装（Stage コンポーネントに必ず加える）：

```js
const urlMatch = window.location.search.match(/[?&]t=([\d.]+)/);
const frozenTime = urlMatch ? parseFloat(urlMatch[1]) : null;
const [time, setTime] = useState(frozenTime != null ? frozenTime : 0);
const [playing, setPlaying] = useState(frozenTime == null);
```

→ これで `file:///path/animation.html?t=14.5` がそのまま 14.5 秒で freeze する。

まとめてスクリーンショットを撮る：

```bash
for t in 0.5 2.5 4.9 7.0 10.5 13.5 16.5 19.0 21.5 23.4 25.5 28.0 29.9; do
  npx -y playwright screenshot \
    "file://$PWD/animation.html?t=$t" \
    "keyframes/t-$t.png" \
    --viewport-size=1920,1136 \
    --wait-for-timeout=2500
done
```

各スクリーンショットで必ず検証すること：
- [ ] 要素が 1920×1080 の canvas からはみ出していない
- [ ] 字間・行の高さが visually correct（詰まりすぎず、散らばりすぎず）
- [ ] 鍵となる typography の細部（句点の色 / em-dash / italic / small caps）が識別できる
- [ ] chrome の要素の位置 + 状態が正しい
- [ ] 反 AI slop checklist を通っている
- [ ] 「pause したときに見る価値がある」120% の細部がある

---

## 7. 複数視点の並行戦略（advanced）

複雑なプロジェクト（launch film の方向が決められない / 複数の美学の違いを見たい / クライアントがスタイルを決めていない など）では、**複数の subagent を起動して、違う監督の視点の版を並行で作る**ことができる。

実戦の構成（2026-05-11 md-html プロジェクト、6 版を並行）：

```
v5  · ベースライン（Anthropic / Penguin Classics の出版社的な品のよさ）
v5a · Wes Anderson（対称 + レトロ + 章のカード）
v5b · Saul Bass（切り紙 + 60 年代の大きな文字 + 幾何の切断）
v5c · ウォン・カーウァイ（漢字のセリフ体 + スローモーション + ノスタルジー）
v5d · Massimo Vignelli（モダニズムの grid + 赤と黒）
v5e · 原研哉 Kenya Hara（ミニマルな日本のデザイン + 余白）
v5f · 草間彌生 Yayoi Kusama（水玉 + 反復 + 単一の強い色）
```

各 subagent が受け取る独立した brief：
- プロジェクトの背景（共通）
- 必読の参考資料（共通の v5-director-notes.md を方法論のテンプレートとして）
- **指定されたアーティストの DNA**（カラーパレット / 書体 / 視覚言語 / リズム / 看板の要素 / 反 slop の強化版、各 30〜50 字）
- 統一したタスクのリスト（director-notes.md + animation.html + keyframes/ + README.md）
- 統一した制約（30s / 1920×1080 / file:// / Google Fonts）

並行で起動 + バックグラウンドで実行し、約 30〜60 分で完全な版が 6 セットできる。

完了後のレビューと比較：
1. 各版の核となる美学の決定の表
2. キーフレームを並べて比較（各版の同じ時刻の 1 フレーム）
3. 投票：どれがユーザーの本当の要求に最も合っているか

**鍵**：subagent どうしを参照させない——それぞれ独立して作らなければ「平均値」にぶつかる。各 subagent の指示には「v5 の美学を繰り返さない」と明記する。

---

## 8. 起動する典型的な場面

| ユーザーの場面 | 起動するか | 備考 |
|---------|---------|------|
| 「SaaS のアップデート紹介映像を作って」 | ✅ 起動 | 既定で全体の流れを通す |
| 「Apple レベル / スーパーボウル級の質感の動画」 | ✅ 起動 + 格上げ | 複数視点の並行を強く推奨 |
| 「30 秒のブランド launch film」 | ✅ 起動 | |
| 「このプロジェクトは 1 万字の台本を書いてからアニメーションを作って」 | ✅ 起動 | ユーザーが明示 |
| 「簡単な motion graphic、ロゴをちょっと回して」 | ❌ 起動しない | animations.md の標準の流れを使う |
| 「onboarding のアニメーションの demo を作って」 | ❌ 起動しない | animations.md を使う |
| 「ナレーション付きのチュートリアル動画」 | ❌ 起動しない | voiceover-pipeline.md に進む |
| 「hero animation 1 つ」 | ⚠️ 複雑さ次第 | ハイスペックな hero なら起動、普通の hero は hero-animation-case-study.md を使う |

---

## 9. 参考サンプル

完全な director's notes の参考サンプル（self-contained、このスキル内）：

`assets/director-notes-samples/launch-film-30s-sample.md`（約 94KB · 13 ショット · 5 大パートがすべて揃っている）

元のプロジェクトの場所（対応する実装の HTML + キーフレームを含む）：

- v5-director-notes.md（director's notes、作者のローカル、リポジトリには同梱していない）
- v5-six-forms.html（HTML の実装、作者のローカル、リポジトリには同梱していない）
- v5-keyframes/（キーフレームの検証のスクリーンショット、作者のローカル、リポジトリには同梱していない）

新しいプロジェクトを書くときは、**まずこのサンプルを Read し**、作業量と細部の密度を理解してから、全工程を通すかどうか決めることを強く勧める。

---

## 10. 反パターン（こうしてはいけない）

❌ **1000 字の簡略版の director's notes を書いただけで手を動かす**
→ 簡略版は必ず Visual System のどこかの小項目を漏らし、HTML の実装中に何度も spec を補いに戻ることになる。やるなら 1 万字級、省くならいっそ飛ばす。

❌ **storyboard に 5〜8 ショットしか書かない**
→ 30 秒の映像なら少なくとも 12〜15 ショット（1 ショット 2〜3 秒）。ショットが少ない = リズムが一定 = climax がない。

❌ **director's notes を書いたら納品して、実装しない**
→ 文書は納品物ではなく、アニメーションが納品物。文書 + アニメーションを一緒に納品し、文書は「デザインの根拠」の付録にする。

❌ **複数視点の並行で subagent に他の版を見せる**
→ 各 subagent は独立していなければ似通う。比較はレビューの段階で行う。

❌ **キーフレームの検証を飛ばしてそのまま MP4 を録る**
→ 必ず手戻りになる。キーフレームの検証は最も安い quality gate。

❌ **アニメーションの細部の決定を「録るときに考えよう」と先送りする**
→ 録画の段階は機械的な実行で、創造的な判断はできない。すべての決定は director's notes に書き切っておく。

---

*最終改訂：2026-05-11*
*実例：md-html v2.0 launch film（v5-director-notes.md）*
