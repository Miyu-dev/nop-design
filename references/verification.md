# Verification：成果物の検証の流れ

一部の design-agent のネイティブ環境（Claude.ai Artifacts など）には、subagent を起動して iframe でスクリーンショットを撮って検査する `fork_verifier_agent` が内蔵されている。大半のエージェント環境（Claude Code / Codex / Cursor など）にはこの機能はない——Playwright で手動で行えば、同じ検証の場面をカバーできる。

## 🔴 第 0 条：まず検証ツールそのものを検証する

**レンダリング結果を信じる前に、そのレンダラー自体が正しくレンダリングできることを確かめる。** これはすべての検証より前に来る。
ツールが信用できないと、その後のすべてのステップが偽の青信号を出すことになるから。

実測での 2 つの失敗（2026-09、発注者のテンプレートを使った PPTX の納品で）：

- **macOS の `qlmanage -t` が生成したサムネイルは、文字が重なる原因になる 4 つのバグを見逃した**。これは簡略化した
  レンダリング経路を通り、行間の扱いが本物の PowerPoint よりずっと寛容——20 ページを 1 ページずつ見てすべて正しかったのに、ユーザーが別のスライドソフトで
  開いたとたん文字が文字に重なっていた。**サムネイルはレンダリングではない。受け入れの根拠にしない。**
- **LibreOffice は macOS で和文（CJK）の PPTX をレンダリングすると、すべて豆腐（□）になり**、一時はファイルが壊れていると思い込んだ。

**ツールの問題か成果物の問題かを判断するには：対照実験をする。**
**正しいとわかっている同種のファイル**を同じレンダラーに渡す——上の 2 つ目の例では、発注者の公式テンプレートの原本を
レンダリングすると、その和文も同じようにすべて消えたので、その場で環境の問題であってあなたのファイルの問題ではないと判定できる。
このステップで、間違った方向への何時間もの調査を省ける。

**信頼度の順位（macOS）**：

| ツール | 信じられるか |
|---|---|
| `qlmanage -t` のサムネイル | ❌ 受け入れの根拠にできない |
| LibreOffice headless | ⚠️ レイアウトは信頼できるが、フォント/和文がまるごと失われることがある |
| Keynote + AppleScript で PDF に書き出す | ✅ 自動化できる第一候補。本物の組版エンジン |
| 対象ソフト本体（PowerPoint / Keynote）で開く | ✅ 最終確認。人が目で見る |

⚠️ **System Events でキー入力を注入して** GUI でページ送りしてスクリーンショットを撮らない——キー入力がユーザーが今
入力しているウィンドウに飛んでしまう。AppleScript の文書レベルの API（Keynote の `export` など）を使うか、人が目で見る。

**さらに、どのレンダラーにも頼らない機械的なチェックを 1 つ組み合わせる**：文字の一字ごとの照合（元データ vs 成果物。
`re.sub(r'\s+','')` の後で完全に一致すること）、要素の数のページごとの照合。レンダラーは目はだませても、数はだませない。

---

## 検証のチェックリスト

検証が答えるのは「壊れているか」。「良いか」は磨き込みのループ（`references/polish-loop.md`、原寸のスクリーンショットを一画面ずつ見て直す）で見る。両方とも行う。

HTML を作ったら毎回、このチェックリストを一通り行う：

### 1. ブラウザでのレンダリングの確認（必須）

最も基本：**HTML が開けるか**？macOS なら：

```bash
open -a "Google Chrome" "/path/to/your/design.html"
```

または Playwright でスクリーンショットを撮る（次の節）。

### 2. コンソールのエラーの確認

HTML ファイルで最もよくある問題は、JS のエラーによる白画面。Playwright で一度走らせる：

```bash
python3 "$HD/scripts/verify.py" path/to/design.html   # $HD = このスキルのルートディレクトリ
```

このスクリプトは：
1. ヘッドレスの chromium で HTML を開く
2. スクリーンショットをプロジェクトのディレクトリに保存する
3. コンソールのエラーを取得する
4. status を報告する

詳しくは `scripts/verify.py` を参照。

### 3. 複数のビューポートの確認

レスポンシブなデザインなら、複数の viewport を撮る：

```bash
python3 "$HD/scripts/verify.py" design.html --viewports 1920x1080,1440x900,768x1024,375x667
```

### 4. インタラクションの確認

Tweaks、アニメーション、ボタンの切り替え——既定の静止スクリーンショットでは見えない。**ユーザー自身にブラウザを開いて一通り触ってもらうのがおすすめ**。または Playwright で画面を録画する：

```python
page.video.record('interaction.mp4')
```

### 5. スライドのページごとの確認

Deck 系の HTML は、1 枚ずつ撮る：

```bash
python3 "$HD/scripts/verify.py" deck.html --slides 10  # 先頭 10 枚を撮る
```

`deck-slide-01.png`、`deck-slide-02.png`... が生成され、素早く見て回れる。

## Playwright のセットアップ

初めて使うときは：

```bash
# まだインストールしていなければ
npm install -g playwright
npx playwright install chromium

# または Python 版
pip install playwright
playwright install chromium
```

ユーザーがすでに Playwright をグローバルにインストールしているなら、そのまま使えばよい。

## スクリーンショットのベストプラクティス

### ページ全体を撮る

```python
page.screenshot(path='full.png', full_page=True)
```

### viewport を撮る

```python
page.screenshot(path='viewport.png')  # 既定では見えている範囲だけを撮る
```

### 特定の要素を撮る

```python
element = page.query_selector('.hero-section')
element.screenshot(path='hero.png')
```

### 高解像度のスクリーンショット

```python
page = browser.new_page(device_scale_factor=2)  # retina
```

### アニメーションが終わってから撮る

```python
page.wait_for_timeout(2000)  # 2 秒待ってアニメーションを落ち着かせる
page.screenshot(...)
```

## スクリーンショットをユーザーに送る

### ローカルのスクリーンショットを直接開く

```bash
open screenshot.png
```

ユーザーは自分の Preview/Figma/VSCode/ブラウザで見る。

### 画像ホスティングにアップロードしてリンクを共有する

遠隔の協力者に見せる必要があるなら（Slack/Teams/LINE など）、ユーザー自身の画像ホスティングのツールか MCP でスクリーンショットをアップロードしてもらい、どこにでも貼れる恒久的なリンクを得る。

## 検証でエラーが出たとき

### ページが白画面

コンソールに必ずエラーがある。まず確認する：

1. React+Babel の script タグの integrity hash が正しいか（`react-setup.md` を参照）
2. `const styles = {...}` の名前の衝突ではないか
3. ファイルをまたぐコンポーネントを `window` に export したか
4. JSX の構文エラー（babel.min.js はエラーを出さないので、非圧縮版の babel.js に替える）

### アニメーションがカクつく

- Chrome DevTools の Performance タブで一区間を記録する
- layout thrashing（頻繁な reflow）を探す
- 動きには `transform` と `opacity`（GPU で加速される）を優先する

### フォントが違う

- `@font-face` の url にアクセスできるか確認する
- fallback のフォントを確認する
- 和文フォントの読み込みが遅い：先に fallback を表示し、読み込み後に切り替える

### レイアウトがずれる

- `box-sizing: border-box` が全体に適用されているか確認する
- `*  margin: 0; padding: 0` のリセットを確認する
- Chrome DevTools で gridlines を開いて実際のレイアウトを見る

## 検証 = デザイナーのもう 1 組の目

**必ず自分で一通り見る**。AI がコードを書くとよく起きること：

- 見た目は正しいが interaction にバグがある
- 静止スクリーンショットは良いが scroll するとずれる
- 広い画面ではきれいだが狭い画面で崩れる
- Dark mode の確認を忘れる
- Tweaks を切り替えた後、一部のコンポーネントが反応しない

**最後の 1 分の検証が、1 時間のやり直しを省く**。

## よく使う検証スクリプトのコマンド

```bash
# 基本：開く+スクリーンショット+エラー取得
python3 "$HD/scripts/verify.py" design.html

# 複数の viewport
python3 "$HD/scripts/verify.py" design.html --viewports 1920x1080,375x667

# 複数の slide
python3 "$HD/scripts/verify.py" deck.html --slides 10

# 指定したディレクトリに出力
python3 "$HD/scripts/verify.py" design.html --output ./screenshots/

# headless=false。実際のブラウザを開いて見せる
python3 "$HD/scripts/verify.py" design.html --show
```

## 動画の成果物の厳格なチェック（verify-video.sh）

レンダリングした MP4/完成品は目視に頼らず、スクリプトで厳格にチェックする（HTML の合成側のチェックは `hyperframes check` の 5 つの関門の監査が担い、このスクリプトは成果物側だけを見る）：

```bash
# 完成品（既定で音声トラックを要求）
bash scripts/verify-video.sh final.mp4 --duration=22 --fps=60 --width=1920 --height=1080

# 無音の中間生成物
bash scripts/verify-video.sh raw.mp4 --duration=10 --fps=60 --no-audio

# 意図的に黒で始める映画調
bash scripts/verify-video.sh film.mp4 --duration=30 --fps=60 --allow-black-open
```

チェック項目：解像度/フレームレート、長さの誤差（±2%）、audio stream の有無（「音声トラックなし = 半製品」という鉄則を機械で実行）、先頭と末尾の黒フレーム（blackdetect。録画開始位置のずれ/ループの巻き戻りの典型的な症状）、LUFS ラウドネス（完成品の目標 -14±4）。exit code が 0 でなければ納品しない。
