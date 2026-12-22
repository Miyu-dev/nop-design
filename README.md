![nop-design — 言葉から、デザインへ。](assets/readme/hero.png)

# nop-design

nop-design は、作りたいものを言葉で伝えるだけで、デザインを仕上げる Claude Code 用のスキルです。アプリや Web のプロトタイプ、プレゼン資料、アニメーション、インフォグラフィック、SNS 用の画像を作れます。

新しいデザインでは、いきなり完成品を作りません。まず方向性の違う 3 つの案を実際の画面で見せ、選ばれた案を作り込みます。仕上げでは、自分で撮ったスクリーンショットを見ながら、弱いところを直していきます。

デザインはすべて HTML で作るので、ブラウザですぐに確認できます。用途に合わせて、PDF、編集できる PowerPoint、動画（MP4 / GIF）、PNG に書き出せます。

下の画像は、どれも nop-design で作ったものです。

![SaaS「くらもり」の説明資料。廃棄率が 12 か月で 8.2% から 3.1% に下がるグラフと、ほか 3 枚のスライド](assets/readme/slides.jpg)

<p>
  <img src="assets/readme/app.jpg" width="49%" alt="潮干狩りアプリ「しおどき」のプロトタイプ。iPhone 3 台に、今日の潮、七日間の見通し、採れた貝の記録">
  <img src="assets/readme/infographic.png" width="49%" alt="インフォグラフィック「東京の光、365日」。1 年分の日の出と日の入りを光の帯で描いたポスター">
</p>

---

## 使い方

Claude Code で、作りたいものをそのまま伝えます。

```
/nop-design 新サービスの説明資料を 6 枚のスライドで作って。見る人は食料品店の経営者
```

```
/nop-design 潮干狩りに行く人向けのアプリのプロトタイプを作って
```

見る人、目的、入れたい内容を書き添えると、仕上がりが安定します。3 つの案が出たら、好みのものを選んでください。「案 1 の構図に、案 3 の色で」のような組み合わせもできます。

---

## 何ができるか

| 機能 | 成果物 |
|------|--------|
| インタラクティブプロトタイプ（アプリ / Web） | 単一ファイル HTML · 実機風の iPhone フレーム · クリック可能 · Playwright で検証 |
| プレゼン用スライド | HTML デッキ（ブラウザで発表）＋ PDF ＋ 編集可能な PPTX（テキストボックスを保持） |
| タイムラインアニメーション | MP4（25fps / 60fps）＋ GIF（パレット最適化）＋ BGM・効果音の合成（音源は同梱せず、ユーザーが用意） |
| デザインバリエーション | 3 案以上の横並び比較 · Tweaks によるリアルタイム調整 |
| インフォグラフィック / ビジュアライゼーション | 印刷品質の組版 · PDF/PNG/SVG 書き出し |
| App Store プロモ画像 | 1320×2868 の掲載画像（10 枚まで）· 同カテゴリの実ストア画像を参照 · 検索結果サイズのプレビュー |
| note / X / Instagram 画像 | note 見出し画像 1280×670 · X 1600×900 · Instagram カルーセル 1080×1350（`references/modules/sns-jp.md`） |
| LINE ミニアプリ | LINE 固有ヘッダーとセーフエリアを踏まえた UI プロトタイプ（`references/modules/line-mini-app.md`） |
| 三方向性ゲート | 3 つのロジックから各 2 候補（ベストデザイナー＋同じ媒体の実在作品＋秒数ルーレット）· 6 候補から 3 案を本物のビジュアルで提示 |
| 専門家レビュー | コンセプトの一票否決＋5 つの実行面の評価 · 修正リスト |

### 中核となる仕組み

- **三方向性ゲート**：新しいデザインは必ず 3 つの方向性の本物の初稿を出し、ユーザーが選んでから本制作に入る（`references/directions.md`）
- **ブランド資産プロトコル**：ブランドや製品が登場するなら、公式ロゴ・製品画像・UI を先に取得する
- **素材ファースト**：画像であるべき場所に絵文字やプレースホルダーを置かない
- **磨き込みループ**：自分のスクリーンショットを見て、最も痛い 3 か所を直すことを繰り返す
- **ゲートファイル**：`direction-approved.md` などで、工程を飛ばしていないことをファイルとして残す
- **反 AI っぽさのルール**：テンプレ装飾（全大文字の小ラベル、01/02/03、紫グラデーション等）を排除する

詳細は [SKILL.md](SKILL.md) を参照してください。

---

## インストール

本リポジトリを任意のスキルディレクトリに clone します。

```bash
# Claude Code の場合
git clone https://github.com/Miyu-dev/nop-design.git ~/.claude/skills/nop-design
```

インストール後、`SKILL.md` だけでなく `references/`、`assets/`、`scripts/` の 3 つのサブディレクトリがそろっていることを確認してください。スキルはこれらのファイルを参照します。

### 依存関係（任意）

PDF / PPTX / 動画の書き出しにはローカルのツールを使います。

```bash
npm install                      # playwright, pptxgenjs, pdf-lib
npx playwright install chromium  # ブラウザ（100MB 超）
pip install playwright pillow    # Python 側のスクリプト用
```

動画の書き出しには `ffmpeg` / `ffprobe` が必要です。

---

## セキュリティとデータの流れ

コアのパイプライン（デザイン → レンダリング → MP4/PDF/PPTX 書き出し）は完全にローカルで動作し、API キーは不要です。外部と通信するのは、ユーザーが明示的に実行する次のスクリプトだけです。

| 送信先 | スクリプト | 送るもの | 同意ゲート |
|---|---|---|---|
| `api.openai.com` | `scripts/gen_image.py --via api` | 画像生成のプロンプト | あり（`--yes` / `NOP_DESIGN_CLOUD_OK=1`）＋ホスト名の許可リスト |
| ローカルの `codex` CLI | `scripts/gen_image.py`（デフォルト） | 画像生成のプロンプト | なし（codex 側の設定に従う） |
| `commons.wikimedia.org` | `scripts/fetch_images.py` | 画像検索のキーワード | なし |
| `itunes.apple.com` | `scripts/appstore_shots.py` | アプリ名または ID | なし |
| `fonts.googleapis.com` | `scripts/offline.py` | 使用している文字のサブセット | なし |
| 任意の URL | `scripts/ref_board.py` | 指定した URL へのアクセス（ヘッドレス Chromium） | なし |

注意：

- `gen_image.py` の API 経路は、https かつ許可リスト（`api.openai.com`）にあるホストにしか API キーを送りません。社内プロキシなどを使う場合だけ `NOP_DESIGN_IMAGE_HOSTS` にホスト名を追加してください。
- `scripts/learn.py` と `scripts/design_lint.py` は、ホームディレクトリの `~/.nop-design/`（`NOP_DESIGN_HOME` で変更可）にユーザーの発言の引用とプロジェクトの絶対パスを記録します。送信はしません。
- 自動バージョンチェック（`git ls-remote`）はありません。
- BGM・効果音は同梱していません。使う場合は `assets/audio/` に置きます（[assets/audio/README.md](assets/audio/README.md)）。
- 音声合成サービスは同梱していません。ナレーション付き動画は、ユーザーが用意した音声ファイルから `scripts/narrate-pipeline.mjs` がローカルでタイムラインを作ります。
- `npm audit` は 0 件です。pptxgenjs が依存に挙げる `image-size` の脆弱性は、`package.json` の `overrides` で修正済みの版に上げて解消しています。

詳しくは [SECURITY.md](SECURITY.md) を参照してください。

---

## リポジトリ構成

```
nop-design/
├── SKILL.md                 # エージェントが最初に読む本体
├── README.md                # このファイル
├── LICENSE                  # MIT License
├── SECURITY.md              # データの流れの宣言
├── references/              # 手引き・リファレンス
│   └── modules/             # モジュール手引き
├── assets/                  # スターターコンポーネント、見本、sns-kit、vendor JS
│   └── audio/               # BGM・効果音の置き場所（空。README のみ）
├── scripts/                 # 書き出し・診断・レンダリングのスクリプト
└── package.json             # Node の依存関係
```

見本やショーケースに出てくる地名・人名・店名・モデル名は架空のものです。

---

## ライセンス

本リポジトリは [MIT License](LICENSE) です。
