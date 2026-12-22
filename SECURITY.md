# セキュリティとデータの流れ

このドキュメントは、本スキルが行いうる**すべての外部通信、認証情報の扱い、サブプロセス、ファイルの書き込みと削除**を宣言するものです。利用者や自動化されたセキュリティレビューが、コードと照合して検証できるように書いています。本文とコードが食い違っていたら、それはバグとして扱います。

**要約：コアのパイプライン（HTML デザイン → レンダリング → MP4/PDF/PPTX 書き出し）は完全にローカルで動作し、通信も API キーも不要です。外部に通信するのは、エージェントまたはユーザーが明示的に実行するスクリプトだけです。API キーを送る経路はすべて同意ゲート（`--yes` または `NOP_DESIGN_CLOUD_OK=1`）を通り、送信先は許可リストで制限しています。テレメトリはありません。**

最終確認日：2026-12-22（nop-design 0.1.0）

## 外部への通信先（全件）

| 送信先 | どこで | 何を送るか | いつ | 同意ゲート |
|---|---|---|---|---|
| `api.openai.com`（OpenAI 公式 API） | `scripts/gen_image.py --via api` | 画像生成のプロンプト。認証にユーザー自身の `OPENAI_API_KEY` | 画像生成の API 経路を使うときだけ | **あり**（`--yes` / `NOP_DESIGN_CLOUD_OK=1`）。送信先は許可リスト（`api.openai.com`）で制限。`HD_IMAGE_BASE_URL` を許可外のホストにすると、キーを送らずに中止する。リダイレクトは追わない（転送先にキーが渡るのを防ぐ）。画像 URL が返った場合は https だけを受け付ける。互換ゲートウェイは `NOP_DESIGN_IMAGE_HOSTS` で明示的に追加する必要がある |
| ローカルの `codex` CLI | `scripts/gen_image.py`（デフォルトの経路） | 画像生成のプロンプトと参照画像。送り先は Codex 自身（ユーザーがログインした OpenAI アカウント）。結果は `~/.codex/generated_images/` から読む | Codex が入っていて画像生成するときだけ | なし（ユーザー自身のローカルツールを `-s read-only` で呼ぶ） |
| `commons.wikimedia.org`（画像本体は `upload.wikimedia.org`） | `scripts/fetch_images.py` | 画像検索のキーワード。CC / パブリックドメインの画像をダウンロードし、ライセンス情報を表示する | コンテンツ用の実写画像を取得するときだけ | なし |
| `itunes.apple.com`（画像本体は `*.mzstatic.com`） | `scripts/appstore_shots.py` | アプリ名またはアプリ ID、国コード。結果のストアスクリーンショットをダウンロードする | App Store の参照画像を集めるときだけ | なし |
| `fonts.googleapis.com` / `fonts.gstatic.com` | `scripts/offline.py` | 納品ファイルで使っているフォント名と、**ページで使われている文字の一覧**（サブセット化のため） | オフライン用の単一ファイルに変換するときだけ | なし |
| エージェントが選んだ参照作品の URL（任意） | `scripts/ref_board.py` | ヘッドレス Chromium による通常の GET。スクリプトは URL を絞り込まないので、ローカルファイルや localhost を渡せばそれも開く | 三方向性の工程で参照ボードを作るときだけ | なし |
| ブランドの公式サイト、`cdn.simpleicons.org`、Google のファビコンサービス | `references/brand-asset-protocol.md`（手順書。スクリプトはない） | ロゴなどの公開されたブランド資産への通常の GET | ブランドが関わるデザインのときだけ | なし |
| `fonts.googleapis.com`、`cdn.jsdelivr.net`、`unpkg.com` などの CDN | デモ・成果物・見本の HTML 内の `<link>` / `<script>` | ブラウザが通常行うフォント・ライブラリの取得 | **ユーザーが**生成された HTML を開いたとき（ブラウザ側） | なし |

これが全件です。検証するには次を実行してください：

```bash
grep -rnE "https?://|urlopen|requests\.|fetch\(" scripts --include=*.py --include=*.mjs --include=*.js --include=*.sh
```

## API キー

- キーはどこにもハードコードしていません。`.env` は `.gitignore` 済みです。
- キーはプロセスの環境変数（`OPENAI_API_KEY`）からだけ読みます。ファイルからは読みません。
- キーは上表の公式エンドポイントにだけ、HTTPS の認証ヘッダーとして送ります。エラーメッセージにキーを含めません（`scripts/tests/test_gen_image.py` で検証）。
- `capabilities.py` は `OPENAI_API_KEY` / `GEMINI_API_KEY` が**設定されているかどうか**だけを確認し、値は読まず表示もしません。
- `references/react-setup.md` の選択肢 B（デモページの入力欄に Anthropic のキーを貼る）はローカルのデモ専用で、推奨しません。デフォルトの選択肢はキーを必要としません。

## 同意ゲート

API キーを使って外部に送るスクリプトは `gen_image.py --via api` の 1 つだけです。このスクリプトは何をどのホストに送るかを表示し、`--yes` を付けるか `NOP_DESIGN_CLOUD_OK=1` を設定しない限り、通信の前に終了します。エージェントはユーザーの同意を得てから `--yes` を付けます。

## スキルのディレクトリ外への書き込み

| ファイル | 書き込むスクリプト | 内容 |
|---|---|---|
| `~/.nop-design/experience.md` | `scripts/learn.py add` | 好みと教訓。デザインについての**ユーザーの発言の短い引用**を含む。エージェントは記録するときにユーザーに伝え、断られたら記録しない |
| `~/.nop-design/ledger.jsonl` | `scripts/design_lint.py ledger add` | 納品したデザインの「外観の指紋」（背景色の分類、パレット、フォント名、大まかなレイアウトのベクトル）、プロジェクト名、**プロジェクトの絶対パス**。次のプロジェクトで同じ外観の繰り返しを避けるため |

どちらも送信されることはありません。保存先は `NOP_DESIGN_HOME` で変更でき、フォルダを削除すれば記録はすべて消えます。

ほかに、ユーザーが指定した出力先（`--out` など）と、プロジェクト内の作業ファイル（`design-demos/`、`refs/`、`_design/`、`_narration/` など）に書き込みます。

## サブプロセス

ローカルのツールだけを呼びます：`ffmpeg`、`ffprobe`、`node`、`ps`（`capabilities.py` が実行環境の判定に使う）、`codex exec -s read-only`（`gen_image.py`）、Playwright / Chromium。`shell=True` は使わず、curl をシェルにパイプするようなパターンもありません。シェルスクリプト内で外部の値をコードとして評価する箇所（`eval` など）はありません。インラインの Python / awk には、値を引数として渡します。

## ファイルの削除

`ref_board.py`、`build_specimens.py`、`appstore_render.py`、`sns_render.py` は出力の横に一時 HTML を 1 つ書き、スクリーンショット後に削除します。`ref_board.py` は、すべての取得元が失敗したときに自分が前回作ったボードを削除します（古いボードを今回のものと取り違えないため）。再帰的な削除は、スクリプト自身が一意な名前を付けて作った一時ディレクトリ（`.video-tmp-*`、`.seek-tmp-*`、ナレーションの出力先に作る `.tmp-*`、Python の `tempfile.TemporaryDirectory`）に限られます。ユーザーのデータや作業領域の外のものは削除しません。

## 依存関係

npm レジストリの主要パッケージだけを使います（`playwright`、`pptxgenjs`、`pdf-lib`。Python 側は `playwright`、`pillow`、`python-pptx`）。任意の URL からバイナリをダウンロードすることはありません。

`npm audit` は 0 件です（2026-12-22 時点）。`pptxgenjs` が依存に挙げている `image-size` 1.x には high の脆弱性が 2 件ありますが、`package.json` の `overrides` で修正済みの 2.x に上げています。`pptxgenjs` 4.0.1 の配布コードは `image-size` を読み込まないため、書き出しには影響しません。`overrides` が効くのは本リポジトリの `package.json` を使って `npm ci` / `npm install` した場合だけです。

ショーケースの HTML が読み込む lucide は、バージョンを固定し、`integrity` で改ざんを検知します。`assets/vendor/` の React 18.3.1 / Babel 7.29.0 は公式配布物とバイト単位で同一です。

注意が必要な例外：`npx hyperframes init`（任意のアニメーション用バックエンド。`references/hyperframes-backend.md`）は、hyperframes のドキュメント用スキル 19 個を `~/.claude/skills/` にインストールします。手引きにはコマンドの前に警告を書いています。

## フック

`scripts/design-gate-hook.sh` は**自動ではインストールされません**。本スキルが `settings.json` に書き込むことはありません。ユーザーが手動で設定した場合の動作は、デザイン承認ファイル（`direction-approved.md`）がないまま 45 秒以上の長尺をレンダリングしようとしたコマンドを止める（exit 2）ことだけです。通信、書き込み、削除はしません。

## プロキシの扱い

`fetch_images.py` は、自身のリクエストでプロキシの環境変数を引き継ぎません（起動時に `ALL_PROXY` / `HTTP_PROXY` / `HTTPS_PROXY` をクリア）。ローカルの古いプロキシ設定で TLS が壊れるのを避けるためで、監視を回避するためではありません。プロキシを通したい場合は、スクリプトの実行時に明示的に設定してください。

## 音源

nop-design は BGM・効果音を同梱しません。ユーザーが `assets/audio/` に置いた音源だけを使い、ネットからダウンロードすることもありません（`assets/audio/README.md`）。

## 報告

この文書とコードの食い違いを見つけたら、Issue で知らせてください。
