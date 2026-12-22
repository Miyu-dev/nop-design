# デザインスタイルのライブラリ：Web 20 + PPT 20 + インフォグラフィック 20 + App 12（HTML ネイティブ優先、どれにも見本あり）

> **2026-06 に再構成**。世界の Web サイトの 10 大類型 + プレゼンの 10 大類型について、それぞれ top5 の定評ある最良のデザイン（合計 100 の実例）を調べて逆算した。
> 旧版の 20 種の「グラフィック/インスタレーションのデザイナーの哲学」のライブラリの致命的な問題：大胆なスタイルのほとんどが AI 生成でしか作れない（粒子/光と影/手描き）もので、**ユーザーが既定で画像生成の能力を持たず、default がすべて HTML で進むと、大胆な半分がそのままゼロになり、ミニマルだけが残る——これが「default が千篇一律」の根源**。このライブラリはどの項目にも「純粋な HTML/CSS、画像生成なし」での**再現度**を示した。
>
> ⚖️ **ただし位置づけを忘れないこと**：これは**「アイデアがないときにめくる弾薬」で、「必ずここから選ぶ」リストではない**。ユーザーが内容/ブランド/参考を示したなら、デザインはそこから展開し、ライブラリを当てはめない。スキルの役目はユーザーが最悪を避ける手助けで、良いデザインがどんな姿かを決めることではない——良いデザインはユーザーの本当の要件から生まれる。

## このライブラリの使い方

0. **まず見本を見て、それから文字を読む。** 各区分に一覧 `assets/style-specimens/sheet-<web|ppt|info|app>.jpg` が 1 枚あり、各スタイルの末尾の「見本」は単独の大きな画像（同名の .html がソースで、CSS をそのまま読んで手法を学べる）。文字の説明はそれが何かを伝え、見本はきちんとできたらどんな姿かを伝える——モデルが名前だけを読むと、作られるのはそのスタイルの平均的な印象になる。見本の題材と数字はすべて架空で、借りるのは版面と雰囲気で、内容ではない。
1. **まず出力の種類で区分を選ぶ**：Web/ランディングページ/公式サイトを作る → Web の 20 種。PPT/deck/プレゼンを作る → PPT の 20 種。インフォグラフィック/データの可視化/1 枚の縦長の画像を作る → インフォグラフィックの 20 種。App/モバイルのプロトタイプを作る → App の 12 種。SNS の画像/カルーセルを作る → `references/modules/sns-jp.md` を参照。
   - 判断の基準は**題材ではなく成果物の形**：クリックできるサイトは Web の区分、ページを送るものは PPT の区分、**データを主役にし、インタラクションなしで独立して読める 1 枚（か 1 組）の画像はインフォグラフィックの区分**。
   - 迷いやすい 2 つのよくある場合：Dashboard のプロトタイプは Web の区分（製品の画面だから）。deck の 1 ページに埋め込んだデータのページは PPT の区分のまま（ページを送るから）。
2. **温度の体系**：どれにも `大胆 / 中性 / 静か` の印を付けた。**わざと大胆なものを多数派にしている**——モデルの確定性の偏りは天然で静かなミニマルに寄るので、ライブラリの配分でそれを大胆の側へ押す。
   - このライブラリは 3 方向の「秒数ルーレット」の池（`references/directions.md` を参照）。最良のデザイナー、現実の参照の 2 つの論理でアイデアがないときもここをめくってよい。
   - ❌ 3 つの方向をすべて同じ雰囲気（たとえばどれも「オフホワイト + 余白 + アクセント色 1 つ」）に落とさない。
3. **再現度**：≥90% は目をつぶってでも作れる。70-90% は主体は作れ、一部の細部は格下げ。<70%（Memphis の古びたテクスチャなど）は、成果物の中で**どの部分を単色のブロックに格下げしたかを明示しなければならず**、元の質感が作れるふりをしない。
4. **書体**：どれにもオープンソースの代替（Inter/Geist/Manrope/Space Grotesk/Fraunces/Playfair など）を示した。有料の書体（Söhne/Circular など）を書かない。
5. 付随：3 方向の「秒数ルーレット」はこのライブラリから引く（`references/directions.md`）。本物の写真が要るスタイル（暗いギャラリー、白い箱のギャラリー、地図が主役 など）は、見本では正直なプレースホルダーになっていて、実際に作るときはまず画像を取る。

---

## 色の導き方のプロトコル（どのスタイルを使う前にもこの 3 ステップを通る）

> ⚠️ **以下のすべてのスタイルの項目の hex は例のアンカーで、レシピではない。** 同じスタイルでも違う内容に使うなら、このプロトコルで違う色の値を導くべきだ——項目の hex をそのまま写すのは、品のいい slop を作っているだけ。なぜか：レシピを固定すると 100 人のユーザーが 100 個の同じ色の成果物を受け取り、色の情報量がゼロになる。導けば、色は「この内容に固有」の証拠になる。
>
> **書体も同じ**：項目の書体名も例のアンカー。スタイルを選んだら、display+body の組み合わせはまず `references/typography.md` の組み合わせの論理と「使い古されたリスト」を通す——**リストと項目がぶつかるときは typography.md を基準にする**（項目に Fraunces とあれば、リストに従って代替に替える）。

### 3 ステップ：採取 → 収束 → 論証

| ステップ | 何をするか | なぜか |
|------|--------|--------|
| **1. 採取** | 主色は 3 つの出どころから取り、何もないところから発明しない：① ブランドの素材（ロゴ/既存の VI から直接色を吸う）② 内容の本物の画像（製品のスクリーンショット/写真素材の主な色）③ 文化の文脈（内容のテーマが持つ色の記憶、下の表を参照） | 何もないところから色を選ぶ = モデルの事前分布からくじを引くことで、引けるのはいつも同じ流行りの色。内容から採った色には天然の「なぜ」がある |
| **2. 収束** | oklch でパレットを **2〜3 の有彩色 + 1 組の中間色**に圧縮する。中間色は明度の列で書き（L 0.15/0.35/0.65/0.92/0.98 など）、有彩色どうしは oklch の色相角 H ≥60° か明度 L の差 ≥0.3 で離す | 色が多いと必ず乱れる。oklch の L のチャンネルは知覚的に均一なので、明度の列を書けばそれが階層の体系になり、ばらばらの hex の山より推論しやすい |
| **3. 論証** | 「なぜこの色か」を 1 文で書き、成果物の注釈か納品の説明に入れる。例：「主色はユーザーのロゴのオーカーから取り、chroma を 0.08 まで下げてインクをシミュレートした」 | **この 1 文が書けない = レシピを写している。** 論証は slop を防ぐセルフチェックの門で、儀式ではない |

### 印刷の色の質感：なぜ低い彩度は純粋な画面の色より上品なのか

紙に刷ったインクは決して画面の RGB の最大の彩度に届かない——CMYK の色域はより狭く、紙はインクを吸い、環境光が反射して、どれも色を「灰色に押す」。人の目が何十年も印刷物で鍛えられてきた「上品さ」の正体は、この物理的な灰色の層だ。だから画面のデザインでわざと chroma を下げるのは、印刷の質感の記憶を借りることに等しい。

| 用途 | oklch chroma の参考 | 効果 |
|------|------------------|------|
| 広い面積の地の色 | 0.01–0.04 | 紙の感じ、目に刺さらない |
| ブランドの主色/強調 | 0.08–0.15 | インクの感じ、十分目立つがプラスチックではない |
| 小さい面積のアクセント（ボタン/リンク） | 0.15–0.22 | 活力を残す、小さい面積に限る |
| >0.25 を全面に敷く | 慎重に | 画面の蛍光の感じ。Wrapped/キャンディのような意図的に「電子ネイティブ」なスタイルにだけ向く |

### 文化の文脈の早見表：同じ色相、違う文脈

色を選ぶのは色相を選ぶことだけではなく、その背後の文化の座標を選ぶことだ。同じ「赤」でも、着地点は大きく違う：

| 色相 | 文脈 A | 文脈 B | どこが違うか |
|------|--------|--------|--------|
| 赤 | 神社の朱（橙寄りで灰を含む、oklch で L も C も低め、コーラの赤より暗く濁る）→ 伝統/荘重 | コーラの赤（高彩度の純赤）→ 消費/興奮 | chroma を下げるだけで、商品棚から社殿へ跳ぶ |
| 青 | 藍染/瑠璃紺（深く、紫灰寄り）→ 手仕事/静けさ | テックの青 #0066FF 系 → SaaS/効率 | 後者はモデルが最も好む既定の青で、使う前にくじを引いていないか自分に問う |
| 緑 | 抹茶/苔の緑（黄み、低い彩度）→ 自然/和 | 蛍光の緑 #39FF14 → ターミナル/ハッカー | 同じ緑でも、一方はお茶を飲み、一方はコードを打つ |
| 黄 | 藤黄/からし（茶灰を含む）→ レトロな印刷 | 警告の黄/Mailchimp の黄 → 目立つ/遊び心 | 灰色の度合いが古い本のページか安全ヘルメットかを決める |
| 白 | クリームの紙の白 #F5F0E8 → 出版物/暖かい | 純白 #FFF → 実験室/スイス | 地の色の 2% の色温度の差が雰囲気の分かれ目 |

---

## Web のスタイルのライブラリ（20 種）

#### 大胆派

**メディア級ブルータリズム Editorial Brutalism（巨大な Helvetica で小さな本文を押さえ込む）** `大胆·再現98%`
- 参考:Bloomberg Businessweek（Richard Turley の 2010-2014 の刷新、Code and Theory が担当）；Neue Haas Grotesk の系譜
- 向いている:メディア/コンテンツの出版、AI 製品の発表、ブランドの公式サイトの hero、調査報告の表紙、オピニオン型の長文のヘッダー画像
- 視覚の DNA:配色は純黒 #000 + 純白 #FFF + ハイパーリンクの青 #0000EE、アクセントに信号の橙赤 #FF433D/ターミナルの緑 #00A33E。書体は Helvetica/Neue Haas Grotesk、120px 以上の巨大な headline を左揃えで字間を詰め、14px の小さな本文を直接押さえ込む、極端な文字サイズの対比。レイアウトはモジュールのグリッド + 1px の罫線での段組みの切り分け、高い情報密度でわざと余白を残さない。看板の要素：rule line の段組み、ハイパーリンクの青の下線、白黒の地の大きな色ブロック。
- HTML の実装:純粋な CSS で 1:1 に再現できる。CSS Grid でモジュールのグリッド + border で罫線の段組み、clamp() で特大のレスポンシブな文字サイズ + letter-spacing を詰める、システムの Helvetica/Arial のスタックか Inter を予備に、ハイパーリンクはそのまま #0000EE の下線。素材への依存ゼロ。
- 書体:Inter（Helvetica/Neue Haas Grotesk の代わり）、コードは Geist Mono
- 見本:assets/style-specimens/web/01-editorial-brutalism.jpg

**ネオ・ブルータリズムの対比色のフィード Neo-Brutalism（太い黒の縁取りのカード + 高彩度の対比色）** `大胆·再現95%`
- 参考:The Verge 2022 redesign（in-house team、PolySans + Mānuka）
- 向いている:メディア/コンテンツのサイト、AI 製品のまとめのページ、イベントの landing、コミュニティのランキングのページ、SNS 風の情報カード
- 視覚の DNA:配色は電光の紫 #5200FF〜マゼンタ #E1306C の高彩度の主色 + 明るい黄 #F8E000 の強調 + 純黒 #08080D + 白、広い面積の対比色のブロックでわざと柔らげない。書体は幾何のサンセリフの大見出し + セリフの本文の対比。レイアウトはカードのフィード、2-4px の太い黒の縁取り、硬い色ブロックの区分け、ほぼ角丸なし。看板の要素：太い縁取りのカードの hover での対比色の反転、未完成の画面の雰囲気。
- HTML の実装:純粋な CSS の得意分野。border:3px solid #000 の太い縁取り + box-shadow の硬い影のずれ（4px 4px 0 #000）+ grid/flex のカードのフィード + :hover で background を切り替えて対比色を反転。3D/光と影の障害なし。
- 書体:Space Grotesk（PolySans の代わり）+ Fraunces などの任意のセリフ
- 見本:assets/style-specimens/web/02-neo-brutalism.jpg

**メンフィスのレトロなコラージュのマキシマリズム Memphis Maximalism（対比色のブロック + ずらした重ね + レトロな書体）** `大胆·再現72%`
- 参考:Gucci Vault のコンセプトストア（Alessandro Michele）；Memphis デザイン運動 / Sagmeister の反骨の遺伝子
- 向いている:EC のコンセプトストア、クリエイティブなイベントのページ、ブランドの実験的な campaign、Y2K のレトロなテーマ、季節の販促のページ
- 視覚の DNA:配色はレトロな赤/からしの黄/ロイヤルブルー/紫/オリーブの緑の広い面積の対比色を並べ + 古びたベージュの暖かい地、濃くわざと不調和。書体はレトロなセリフ + 装飾の書体を混ぜ、印刷の質感、グリッドを破ってずらして重ねる。レイアウトは反グリッドのコラージュのキュレーション、大きさのまちまちなモジュールが不揃いに重なる、デジタルの部屋を歩き回るよう。看板の要素：対比色のブロック、ずらした重ね、型破りなナビゲーションの隠し要素。
- HTML の実装:transform:rotate() でずらした重ね + position:absolute で重ねる + 高彩度の background の対比色のブロック + レトロな Google Fonts。本物の古びたテクスチャは CSS で再現できず、単色のブロック + mix-blend-mode/contrast のフィルターで質感をシミュレートする形に格下げ。幾何のコラージュ版は成り立つが、archival の古びた版は格下げになる。
- 書体:DM Serif Display + Bungee（装飾）+ Space Mono
- 見本:assets/style-specimens/web/03-memphis-maximalism.jpg

**キャンディ色の立体ボタンのゲーミフィケーション Friendly Geometric Candy** `大胆·再現85%`
- 参考:Duolingo（Johnson Banks + Monotype、Feather Bold の書体）；反シリコンバレーのミニマル
- 向いている:教育の語学学習、消費者向け App の landing、ゲーミフィケーションの製品、一般向けの親しみやすい製品、イベントの申し込みのページ
- 視覚の DNA:配色は Duo の緑 #58CC02 + アヒルの黄 #FFC800 + 空色 #1CB0F6 のキャンディの高彩度 + 白地、丸く親しみやすい。書体は超太字の丸ゴシック（Feather Bold の感じ）。レイアウトは大きな角丸のカード、立体の 3D ボタン（下部の硬い影 = 押せる感じ）、マスコットの位置 + 進捗の吹き出し。看板の要素：3px の塗りの影の立体ボタン、押すと動くアニメーション、超角丸。
- HTML の実装:純粋な CSS。box-shadow:0 4px 0 の硬い下の影で立体のボタン + :active translateY(4px) で影を消して押す動きをシミュレート、border-radius の大きな角丸、単色のブロック。マスコットは画像生成なしなら CSS の幾何形か絵文字でプレースホルダー（わずかに格下げ）。
- 書体:Baloo 2 / Nunito（超太字の丸ゴシックで Feather の代わり）
- 見本:assets/style-specimens/web/04-friendly-candy.jpg

**純粋な CSS の幾何のイラスト + レスポンシブな変形の隠し要素 Pure-CSS Art** `大胆·再現80%`
- 参考:Lynn Fisher（lynnandtonic.com、純粋な CSS アートの伝説、Adobe の特集記事あり）
- 向いている:個人のホームページ、クリエイティブな 404/隠し要素のページ、ブランドの遊び心のある landing、技術ブログのヘッダー画像、デザイナーの自己紹介
- 視覚の DNA:配色は 2-4 色の高対比の平らな面（breakpoint ごとに配色を替える）。書体は太い幾何のサンセリフの見出し。レイアウトの核は「絵がビューポートに応じて変形する」——一組の CSS の形が違うブレークポイントで違う絵に組み変わる（建物が画面の幅に応じて階数を変える など）。看板の要素：純粋な CSS で描いた幾何のイラスト、ブレークポイント駆動の組み替えの隠し要素、画像ゼロ。
- HTML の実装:純粋な CSS の技巧の戦場で、素材ゼロが利点。div + border-radius/clip-path/transform/box-shadow で幾何形を積み、@media のブレークポイントで形のサイズと位置を変えて変形させる。難しさは技術ではなく設計の構想にあるが、形の 1 つ 1 つを丁寧に手作りする必要がある。
- 書体:Rubik / Archivo（太い幾何でカスタムの代わり）
- 見本:assets/style-specimens/web/05-pure-css-art.jpg

**巨大な文字の白黒の高対比のファッションの大判ポスター Bold Big-Type Editorial** `大胆·再現88%`
- 参考:Jacquemus の公式サイト / Rik Oostenbroek / Domestika；ファッション誌の大判ポスター
- 向いている:EC のファッション、ポートフォリオ、メディアの特集、ブランドの宣言のページ、動画講座の表紙、調査報告の大きな文字の版
- 視覚の DNA:配色はミニマルな白黒 + 単一の控えめなアクセント色（ヌードピンク #E8C4C0 か純赤）。書体は特大の Display のサンセリフ/高対比のセリフ、見出しが画面全体を占める。レイアウトは全幅のグリッド、巨大な文字とネガティブスペースのせめぎ合い、図と文字の 1:1 の分割。看板の要素：画面を占める巨大な headline、贅沢な余白、左右の対位の組版。
- HTML の実装:純粋な CSS で完璧に再現できる。clamp() の巨大な文字 + CSS Grid の全幅の分割 + 大量の padding の余白 + vh の単位で見出しをビューポートいっぱいに。画像がなければ単色のブロック/文字のブロックでファッションの大判写真の代わりのプレースホルダーに（わずかに格下げだが版面は成り立つ）。
- 書体:Archivo Expanded / Anton（Display）+ Playfair Display（高対比のセリフ）
- 見本:assets/style-specimens/web/06-bold-big-type.jpg

**レトロフューチャーの宇宙の図録 Cosmic Retro-Futurism** `大胆·再現75%`
- 参考:Perplexity Comet ブラウザの発表サイト（The Brand Identity：Black/Blue/Cream、『2001 年宇宙の旅』の雰囲気）
- 向いている:AI 製品の発表サイト、テックブランドの宣言のページ、イベントのカウントダウンのページ、未来感のある landing、コンセプトの発表会
- 視覚の DNA:配色は純黒 #0A0A0A + クリームの紙の白 cream #F0EAD8 + コバルトブルー〜ピーコックブルー #2B4F91 をひと塗り、古い天文の図録のような低い彩度。書体は高対比のセリフ（古典的な天文の図版集の感じ）+ 余白。レイアウトは線描きの軌道/放物線の SVG、惑星の点、クリームの地に黒い文字、古籍のような組版。看板の要素：SVG の天体の軌道の線、クリーム + 青 + 黒の 3 色、レトロなセリフの大きな文字、天文の図録の質感。
- HTML の実装:純粋な CSS + SVG で静的版の雰囲気を 8 割再現できる。SVG の path で軌道の放物線を描く + CSS の放射状の配置で惑星の点 + 3 色の変数 + 高対比のセリフ。欠けているのは「宇宙から地球へ降りる」全画面の動画の転換（魂の部分）——CSS の scroll の視差 + SVG の軌道の回転で近似する形に格下げ。
- 書体:Cormorant Garamond / EB Garamond（高対比のセリフ）+ Space Mono
- 見本:assets/style-specimens/web/07-cosmic-retro-futurism.jpg

**映画的な音波の可視化 Cinematic Sound-Viz Dark** `大胆·再現72%`
- 参考:ElevenLabs；映画のタイトルシークエンス（Saul Bass 式のミニマルな動き）× 音響工学の画面
- 向いている:音声/音声 AI の製品、音楽テックのサイト、ポッドキャストのプラットフォーム、メディアの発表のページ、映画館級のブランドの hero
- 視覚の DNA:配色は純黒 #000 の地 + 純白の文字 + 青紫のグラデーションの accent の波形。書体は大きなサンセリフの見出し、Saul Bass 式のミニマル。レイアウトは全幅の暗い場面、音波/スペクトルの可視化が全体を貫く、巨大な見出しが波形を押さえ込む、カードの機能の区画。看板の要素：色付きの audio-waveform の波形の帯、映画のタイトル式のミニマル、高対比の白黒 + 単一のグラデーション、音の可視化のモチーフ。
- HTML の実装:純粋な CSS + SVG で雰囲気の 70% を再現（骨格は完璧、波形が格下げの点）。SVG の polyline で静的な波形を描くか、高さの違う複数の div の柱の列 + CSS animation で『偽の波形』の跳ねを近似。欠けているのは：音に合わせてリアルタイムに跳ねる Web Audio/Canvas のスペクトルは純粋な CSS で再現できず、静的な版は似るが、動きの魂は戻らない。
- 書体:Inter / Sora（大きなサンセリフ）
- 見本:assets/style-specimens/web/08-cinematic-sound-viz.jpg

**ピクセルゲームの横スクロールの物語 Pixel-Game Side-Scroller** `大胆·再現70%`
- 参考:Robby Leonardi のインタラクティブな履歴書（8/16-bit のプラットフォームアクションゲームの物語、任天堂 SNES へのオマージュ）
- 向いている:クリエイティブな履歴書/ポートフォリオ、ブランドの遊び心のある campaign、ゲーミフィケーションの landing、イベントの隠し要素のページ、個人の趣味のホームページ
- 視覚の DNA:配色はレトロなゲームの複数区画——森の緑 #4CAF50 の草地 + 空色 #5DADE2、移り変わって宇宙の紫 #2C2A4A、火山の橙赤 #E8743B、海底の青緑 #1ABC9C、『ステージ』ごとに高彩度のカートゥーンの配色を替える。書体はピクセルの書体（8-bit の感じ）+ 太いサンセリフ。レイアウトは横/縦スクロールでステージごとの場面、視差の層、scroll で移動を起動。看板の要素：ステージごとの色替え、ピクセルの美学、視差スクロール、ゲームの HUD 式の UI。
- HTML の実装:純粋な CSS + 少しの JS で骨格を再現（原作がまさに HTML+CSS+jQuery で WebGL なし）。視差の層の position + scroll での移動、image-rendering:pixelated、CSS のコマ送りの background-position で sprite のアニメーション、区画ごとの背景色。欠けているのは：オリジナルのキャラクター/場面の手描きのピクセルのイラスト——画像生成なしなら CSS の四角を組んだ簡単なピクセルのアイコンで代わりにする（美術は格下げ、技術は格下げしない）。
- 書体:Press Start 2P / VT323（ピクセルの書体）+ Inter
- 見本:assets/style-specimens/web/09-pixel-side-scroller.jpg


#### 中性派

**バウハウスの幾何の標章 + フラットなイラストの体系 Bauhaus Geometric** `中性·再現90%`
- 参考:Khan Academy の rebrand（六角形 + 花びらの logomark + Wonder Blocks のデザインシステム）；バウハウスの幾何の構成
- 向いている:教育の講座のサイト、ブランドのロゴの体系、インフォグラフィック、子ども向けの親しみやすい製品、イベントの KV
- 視覚の DNA:配色は三原色の系譜——バウハウスの赤 #E63946/黄 #FFB703/青 #0077B6 + 白黒、単色のブロックの組み合わせ。書体は幾何のサンセリフ（丸みのある幾何の感じ）。レイアウトは円/三角/四角の基本の幾何の単位でイラストを組み、グリッドに揃え、モジュールのパズル。看板の要素：純粋な幾何の形の logomark、グラデーションのないフラットなイラスト、原色のブロックの構成。
- HTML の実装:純粋な CSS は幾何に万能。border-radius:50% で円、clip-path/border で三角形、四角の div を組んで幾何のイラスト、CSS Grid のグリッドに揃え、単色の fill で素材不要。イラストは CSS の形かインラインの SVG の幾何の path で手作り。
- 書体:Poppins / Manrope（丸みのある幾何で Wonder Blocks の代わり）
- 見本:assets/style-specimens/web/10-bauhaus-geometric.jpg

**暗い 2 色のサイドバーの開発者ポートフォリオ Dark Editorial（深い地 + 単一の蛍光の accent + 等幅の文字）** `中性·再現96%`
- 参考:Brittany Chiang（brittanychiang.com v4、dev portfolio の事実上の標準）
- 向いている:ポートフォリオの個人のホームページ、開発者向けの製品、技術ブランドのサイト、履歴書のページ、AI ツールの landing
- 視覚の DNA:配色は深い墨緑/ネイビーの地 #0A192F + スレートグレーの文字 #8892B0 + 単一の蛍光の青緑の accent #64FFDA。書体はサンセリフの本文 + 等幅の文字（番号/ラベル）。レイアウトは左の固定サイドバーのナビゲーション + 右のスクロールする主区画の 2 段、section の番号 01/02、リンクの hover で下線が滑り込む。看板の要素：単一の accent 色、等幅の番号のラベル、サイドバーのアンカーのハイライト。
- HTML の実装:純粋な CSS で完全に再現できる。position:sticky で固定サイドバー + CSS Grid の 2 段 + 単一の accent の変数 + 等幅の文字のラベル + :hover の下線の transform の滑り込み。素材ゼロ、純粋な版面とマイクロインタラクション。
- 書体:Inter + JetBrains Mono（等幅）
- 見本:assets/style-specimens/web/11-dark-editorial.jpg

**暖かい出版物 Warm Editorial（クリームの紙の地 + テラコッタのオレンジ + セリフとサンセリフの混植）** `中性·再現97%`
- 参考:Anthropic / Claude（DBCo + Geist Studio、Styrene×Tiempos）；Penguin/Pelican のペーパーバックの組版
- 向いている:AI 製品のサイト、ブランドの公式サイト、長文を読むページ、電子書籍、調査報告、研修の資料
- 視覚の DNA:配色はクリームの紙の地 #F5F0E8 + テラコッタのオレンジ #CC785C/#D97757 のアクセント + 黒に近い文字 #191919、暖かく低い彩度。書体はセリフの見出し（Tiempos の感じ）× サンセリフの本文（Styrene の感じ）の混植。レイアウトは本のような 1 段の読む流れ、心地よい行の高さ、控えめな区切り線。看板の要素：紙の感じの暖かい地、テラコッタのオレンジ、出版級の組版のリズム。
- HTML の実装:純粋な CSS で 100% 再現、素材ゼロ。背景色の変数 + セリフとサンセリフの書体のスタックの混植 + max-width で読む幅を制限 + line-height 1.7 の心地よい行の高さ。
- 注意：これはモデルが考えずに最も落ちやすい外観でもある（Claude 自身の配色、`references/content-guidelines.md` を参照）。使うのは問題ないが、前提は滑り込んだのではなく選んだこと：3 つの方向をすべてここに押し込まない。外観の帳簿で最近使ったなら替える。
- 書体:Fraunces / Newsreader（Tiempos のセリフの代わり）+ Inter（Styrene の代わり）
- 見本:assets/style-specimens/web/12-warm-editorial.jpg

**Linear の暗い発光 + Bento グリッド Glassmorphism Bento** `中性·再現85%`
- 参考:Linear / Cursor（'The Linear Look' の現象級の流派、Frontend Horse にコードのレシピあり）
- 向いている:SaaS/AI 製品のサイト、開発者ツール、技術ブランドの hero、製品の機能の紹介、暗い dashboard のデモ
- 視覚の DNA:配色は黒に近い地 #08090A + 彩度を落とした青紫のブランド色 #5E6AD2 + 低い彩度の青紫のかすかな光のグラデーション #4EA7FC→#B59AFF。書体は幾何のサンセリフ、負の字間で詰める。レイアウトは弁当箱の bento グリッドの区分け、髪の毛のような区切り線、ガラスモーフィズムのカード。看板の要素：暗い地で発光するグラデーションの縁、bento の区分け、流れる光の streamer、すりガラス。
- HTML の実装:純粋な CSS で強く再現できる。box-shadow/filter blur + radial-gradient で発光のにじみ、backdrop-filter:blur でガラスモーフィズム、conic/linear-gradient で縁、CSS Grid で bento を組む。欠けているのは「本物の製品の UI のスクリーンショット」だけ——色ブロック + 文字で組んだ簡略な偽の UI で代わりにする（この部分は格下げ）。
- 書体:Inter / Geist（負の字間）+ Geist Mono
- 見本:assets/style-specimens/web/13-glassmorphism-bento.jpg

**斜めに切った流体のグラデーションの帯 Angled Fluid Gradient** `中性·再現92%`
- 参考:Stripe（看板の angled gradient banner、Klim がカスタムした Söhne の書体）
- 向いている:SaaS/Fintech のランディングページ、ブランドの公式サイトの hero、製品の発表のページ、イベントの banner、AI 製品のマーケティングのページ
- 視覚の DNA:配色は多色の流体のグラデーション（インディゴ #635BFF→シアン→ピンク→オレンジの暖色）を hero の背景に + 純白の内容の区画 + 黒に近い文字。書体は洗練されたサンセリフ（Söhne の感じ）。レイアウトは傾けて分割した色ブロック（skew で角を切った区分け）、グラデーションの hero が構造化されたグリッドの本文を押さえ込む。看板の要素：angled の斜めに切った境界、多色の流体のグラデーション、理性的なグリッドが表現的なグラデーションを押さえ込む。
- HTML の実装:純粋な CSS。transform:skewY() か clip-path:polygon() で斜めに切った区分け、linear-gradient を多色で重ねて（CSS animation でゆっくり流してもよい）流体のグラデーションの帯、Grid で下の構造化された本文。素材ゼロ。
- 書体:Inter / Hanken Grotesk（Söhne の代わり）
- 見本:assets/style-specimens/web/14-angled-fluid-gradient.jpg

**実用主義の虹の分類の文書 Utility-First Colorful Docs** `中性·再現98%`
- 参考:Tailwind CSS Docs（Sky/Cyan のブランド色 + 機能の分類の虹の色相の帯）
- 向いている:技術文書、API リファレンス、デザインシステムのサイト、チュートリアルのサイト、開発者の knowledge base、SaaS のヘルプセンター
- 視覚の DNA:配色は Sky の青 #38BDF8 のブランド色 + teal→cyan→sky の青緑のグラデーション + Slate のグレースケール #0F172A/#64748B/#F8FAFC、文書は虹の色相の帯で機能の分類を区別（ピンク #EC4899/紫 #A855F7/緑 #10B981/オレンジ）。書体は爽やかなサンセリフ + 等幅のコード。レイアウトは左のサイドバーのナビゲーション + 中央の本文 + 右の TOC の 3 段、色付きでハイライトしたコードブロック、分類の色の印。看板の要素：青緑のグラデーションの hero、虹の分類の色、3 段の文書の骨格、シンタックスハイライトのコードブロック。
- HTML の実装:純粋な CSS で 98% 再現（それ自体が CSS フレームワークの文書）。Grid の 3 段 + linear-gradient の青緑の hero + 分類の色の変数 + コードブロックの構文の色は span で着色。Inter はオープンソースで、ダークモードの切り替え/copy にだけ軽い JS が要る。光と影/3D/手描きはゼロ。
- 書体:Inter + JetBrains Mono / Fira Code（コード）
- 見本:assets/style-specimens/web/15-utility-colorful-docs.jpg

**ターミナルコアのソフトフューチャリズム Terminal-Core Soft-Futurism（等幅の文字 + 等角の立方体）** `中性·再現80%`
- 参考:Cursor (Anysphere)；開発者のターミナルの美学 × Teenage Engineering の工業的なミニマル
- 向いている:AI プログラミングツールのサイト、CLI 製品の landing、開発者のインフラ、技術ブランドの hero、ターミナル系の製品
- 視覚の DNA:配色は炭の黒 #0B0D14 の地 + 暖かい白の文字 #F2F0EF + 控えめな青紫のグラデーションの accent をボタンと光のにじみにアクセントとして。書体は等幅の文字が主役（コマンドラインの感じ）+ サンセリフが補助。レイアウトはコマンドライン/コードブロックの前景、bento の区分け、2.5D の等角の cube の図解。看板の要素：等幅の文字のコマンドライン、等角投影の立方体、暖かい白 × 炭の黒、控えめなグラデーションの光のにじみ、工業的なミニマル。
- HTML の実装:純粋な CSS で 80% 再現。等幅の文字のコードブロック + 暗い bento + box-shadow の光のにじみ。2.5D の等角の cube は CSS の 3D transform（rotateX/Y+skew）か SVG の等角投影で手作り。欠けているのは：クリックで切り替えられる複数画面の demo には JS + 偽の UI の組み合わせが要る。WebGL は必須ではない。
- 書体:Geist Mono / JetBrains Mono（主役）+ Inter（補助）
- 見本:assets/style-specimens/web/16-terminal-core.jpg


#### 静か派

**機能主義のグリッドのコミュニティ Functional Brutalism（灰色の線の分割 + システムの文字 + 青いリンク）** `静か·再現98%`
- 参考:Are.na / Lobsters / Quartz；Müller-Brockmann のグリッドのデジタルへの着地 + Tufte の情報密度
- 向いている:コミュニティ/UGC のプラットフォーム、コンテンツのまとめのサイト、文書のナレッジベース、モバイル優先のコンテンツのフロー、ギーク向けの製品
- 視覚の DNA:配色は白に近い地 #FBFBFB + 黒い文字 + 1px の灰色の区切り線 #E0E0E0 + 古典的なリンクの青 #0000EE/訪問済みの紫。書体はシステムの文字のスタック（-apple-system/装飾なし）。レイアウトは高密度の情報のリスト、細い灰色の線の段組み、極小の余白、詰まった行間。看板の要素：髪の毛のような灰色の区切り線、青いリンク、システムの文字、情報密度優先。
- HTML の実装:純粋な CSS で最も再現しやすい。これが Brutalist Web の本来の姿。border-bottom:1px の灰色の線のリスト + system-ui の文字のスタック + 詰めた padding + 青いリンク。素材も JS もほとんど要らず、純粋な構造。
- 書体:system-ui のシステムの文字のスタック / IBM Plex Sans（予備）
- 見本:assets/style-specimens/web/17-functional-brutalism.jpg

**暗いギャラリーの額装 Gallery Dark（深い黒のネガティブスペース + 1 段の大きな画像 + EXIF の小さな文字）** `静か·再現75%`
- 参考:Glass (glass.photo) / Bottega Veneta；美術館の暗室 + Apple Photos の内容至上
- 向いている:写真のポートフォリオ、ラグジュアリーの EC、視覚コンテンツの没入的な展示、個人のギャラリーのページ、高級な製品の陳列
- 視覚の DNA:配色は純黒の地 #0A0A0A + 作品の画像そのものが唯一の色 + ごく淡い灰色の EXIF の小さな文字 #666。書体はごく細いサンセリフの小さな文字。レイアウトは 1 段の中央の大きな画像、巨大なネガティブスペースの額装、画像の下に metadata の小さな文字。看板の要素：暗室の黒い地、内容至上で UI は退く、EXIF 式の小さな文字の脚注、大きな画像がビューポートを独占。
- HTML の実装:純粋な CSS で版面の骨格を再現。純黒の地 + 中央の max-width の 1 段 + 巨大な padding の額装の余白 + 小さな文字の metadata。欠けているのは「本物の写真作品」そのもの——プレースホルダーの画像/単色のブロックで代わりにすると魂は失われるが、暗室の雰囲気と版面は 100% 組める。
- 書体:Inter（細いウェイト 300）/ Cormorant（セリフのラグジュアリー感、任意）
- 見本:assets/style-specimens/web/18-gallery-dark.jpg

**スイスの極限の白黒 Swiss Monochrome（Vercel 式の純粋な白黒 + Geist + 鋭い角）** `静か·再現98%`
- 参考:Vercel / Next.js Docs（自社開発の Geist はオープンソース化済み）；Massimo Vignelli の less is more
- 向いている:開発者ツールの文書、技術ブランドの公式サイト、AI 製品のサイト、SaaS のランディングページ、ミニマルな調査報告
- 視覚の DNA:配色は純黒 #000 + 純白 #FFF + グレースケール #888、有彩色ゼロか青いリンクをひと塗りだけ。書体は Geist の幾何のサンセリフ + Geist Mono。レイアウトは鋭い直角（角丸なしかごく小さい）、高対比、精密なグリッド、控えめな余白。看板の要素：純粋な白黒、鋭い角、Geist の書体、三角/矢印の幾何の印。
- HTML の実装:純粋な CSS で 100% 再現、Geist はオープンソースなのでそのまま参照できる。CSS Grid の精密なグリッド + 純粋な白黒の変数 + border-radius:0 の鋭い角 + 髪の毛のような縁。これは HTML で最も心地よいミニマルの本拠地で、素材への依存ゼロ。
- 書体:Geist + Geist Mono（Vercel のオープンソースの原版）
- 見本:assets/style-specimens/web/19-swiss-monochrome.jpg

**和の余白の白い箱のギャラリー Kenya Hara White Gallery** `静か·再現80%`
- 参考:Cosmos (cosmos.so) / Aesop の公式サイト；原研哉『白』の空寂 + スイスのグリッドの混血
- 向いている:高級な EC、クリエイティブなギャラリー、コンテンツのキュレーションのプラットフォーム、デザイナーのポートフォリオ、ブランドのセレクトショップ、moodboard のサイト
- 視覚の DNA:配色はほぼ全面白の地 #FAFAFA + 純黒の文字 #0A0A0A + ごく淡い灰色の区切り #EFEFEF、内容の画像がすべての色を担い、UI は背景に退く。書体はミニマルなシステム/幾何のサンセリフの小さな文字、大きな字間。レイアウトは masonry の滝のグリッド、極限の余白、淡い灰色の髪の毛のような区切り、東洋の空寂。看板の要素：白い箱の美学、贅沢な余白、内容至上で UI は退く、滝の流れのキュレーション。
- HTML の実装:純粋な CSS で静的な版面を再現（暗いギャラリーとの違いは『白』にある）。CSS columns か Grid で masonry + 白に近い変数 + 大きな padding の余白 + 淡い灰色の区切り。欠けているのは Lenis/GSAP のなめらかな慣性スクロールと画像の登場の easing（上品さの 60% はここにある）で、CSS には基本の transition しかなく、動きの層は格下げ。
- 書体:Inter（細いウェイト）/ Cooper Hewitt（Aesop と同じオープンソース）
- 見本:assets/style-specimens/web/20-kenya-hara-white-gallery.jpg


## PPT のスタイルのライブラリ（20 種）

#### 大胆派

**ネオ・スイスの大判ポスター / Neo-Swiss Billboard Editorial** `大胆·再現98%`
- 参考:Scribe $75M、Flock Safety $47M などの AI/SaaS のピッチ deck の Big-Number Editorial の流派；Bloomberg Businessweek のインフォグラフィック；Pentagram
- 向いている:資金調達のピッチ、QBR/業務の振り返り、年間のトレンドの総括、製品発表の鍵となるページ
- 視覚の DNA:配色=純白（#FFFFFF）か黒に近い（#0A0A0A）地 + 単一の高彩度の強調色（電光の青 #2D5BFF/蛍光の緑 #00E676/ブランドのオレンジ #FF6B2C）+ 中間色のグリッドの線 #E5E5E5。書体=特大の太いサンセリフ、見出しが画面の半分を占め、数字は tabular-nums の等幅で字間を詰める。マスター=① 大きな色ブロックの章のページに 1 語 ② 巨大な数字が画面の半分（3.2x）+ 小さな注 ③ 左右の段組みの比較 ④ 全幅のフラットな折れ線/棒グラフ。看板=billboarding の大きな文字、厳格なベースラインのグリッド、大きな色ブロックの章のページ
- HTML の実装:特大の数字は clamp()。厳格なグリッドは CSS Grid。大きな色ブロックの章のページは background-color。折れ線と棒は純粋な div+CSS かインラインの SVG（画像を貼るより鋭い）。数字の揃えは font-variant-numeric:tabular-nums。イラストゼロ、3D ゼロ
- 書体:Inter / Geist / Söhne で Neue Haas Grotesk の代わり。数字には Geist Mono
- 見本:assets/style-specimens/ppt/01-neo-swiss-billboard.jpg

**黒地の巨大な数字の劇場 / Black Big-Number Stage** `大胆·再現97%`
- 参考:Steve Jobs 2007 iPhone Keynote、Apple の製品発表のキーノート、Spotify Wrapped、Presentation Zen(Garr Reynolds)
- 向いている:製品発表の基調講演、思想のプレゼン、全社の town hall、感情に訴える年間の振り返り
- 視覚の DNA:配色=純黒 #000000 の地 + 純白 #FFFFFF の文字の高対比、1 ページにブランドの強調色を 1 つだけハイライト(オレンジ #FF6900/Spotify の緑 #1ED760/Apple の青 #2997FF)。書体=幾何のサンセリフの太字、1 画面に 1 語か 1 つの特大の数字が視野を占め、字間を詰める。マスター=① 表題のページは黒地の中央に 1 行の大きな文字 ② データの山場のページは巨大な数字 + 単位 + 1 行の注 ③ 左右のスペックの比較の 2 段(強調色 vs 灰) ④ スローガンの単独ページ。大量のネガティブスペース
- HTML の実装:黒地に白い文字は数行の CSS。巨大な数字は clamp() + flex で中央。強調色のハイライトは単独の span。左右の比較は CSS Grid の 2 段 + 棒のハイライト。tabular-nums。製品写真を外して純粋な文字にすると、むしろ Zen の本質に近づく
- 書体:Geist / Inter / Noto Sans JP で SF Pro の代わり
- 見本:assets/style-specimens/ppt/02-black-big-number-stage.jpg

**高彩度の単色ブランドの対比色ポスター / Mono-Brand Type-as-Hero** `大胆·再現96%`
- 参考:Spotify Wrapped の視覚の体系、Mailchimp Brand Book(Collins)、Netflix の赤黒の現代の再現、COLLINS のブランドの体系
- 向いている:ブランド/マーケティングの戦略、campaign の説明、town hall の文化のページ、イベントのメインビジュアル
- 視覚の DNA:配色=単一のブランドの主色を全面に敷く(Spotify の緑 #1ED760/Mailchimp の黄 #FFE01B/Netflix の赤 #E50914)+ 黒か白の対比の文字、2 層の対比色。書体=特大の文字そのものがメインビジュアル(type-as-hero)で天地いっぱい。マスター=① 全面の色ブロックの地 + 白抜きの巨大な文字 ② 2 色のブロックの上下/左右の分割 ③ 巨大な数字でいっぱいに。看板=単色の全面、文字を絵として使う、高対比の対比色
- HTML の実装:全面の background-color。特大の文字は clamp() でいっぱいに。2 色は 2 つの 100vh の色ブロック。文字を絵にするのは font-weight 900 + 負の letter-spacing。純粋な色ブロックで素材ゼロ、HTML ネイティブで最も気持ちいい
- 書体:Inter / Manrope / Archivo(超太字)で Circular/Cavendish の代わり
- 見本:assets/style-specimens/ppt/03-mono-brand-type-hero.jpg

**全幅のグラデーションの宣言の版面 / Full-Bleed Gradient Manifesto** `大胆·再現82%`
- 参考:Zuora『Tell a Different Story』の営業 deck(Andy Raskin の分析)、Nike『Just Do It』campaign、National Geographic の見開き
- 向いている:営業提案のビジョンのページ、ブランドの宣言、keynote の転換のページ、ミッション・ビジョンの単独ページ
- 視覚の DNA:配色=全面の CSS グラデーション(暖かいオレンジ→マゼンタ/深い青→シアン)か単色の裁ち落とし + 白抜きの宣言の大きな文字 + hashtag のスローガン(#shifthappens)。書体=重厚なサンセリフの全大文字のスローガンが横断。マスター=① 全面のグラデーション + 中央の白抜きの宣言 ② 約束の地のビジョンのページ ③ 顧客の logo の壁。看板=full-bleed の裁ち落とし、白抜きの大きなスローガン、hashtag のスローガン
- HTML の実装:linear-gradient/radial-gradient を全面に(粒子/光と影はやらない、純粋な CSS のグラデーションは許される)。白抜きの文字は position で中央。logo の壁は grid でグレースケールの SVG/文字のプレースホルダー。本来ドキュメンタリーの大きな写真に頼る部分は、CSS のグラデーションの地 + 大きな文字に格下げ。写真の欠落で再現度は約 15% 下がる
- 書体:Archivo / Anton / Manrope(超太字)
- 見本:assets/style-specimens/ppt/04-full-bleed-gradient-manifesto.jpg

**CS50 の 1 概念のキャンディの舞台 / Candy-Color Lecture Stage** `大胆·再現94%`
- 参考:Harvard CS50(David Malan)、Lessig Method/高橋メソッド、Presentation Zen
- 向いている:教育の講義資料、技術の講演、概念の解説、コードの授業
- 視覚の DNA:配色=深い黒の地 #0A0A0A + 高彩度のキャンディ色の大きな文字を交替(マゼンタ #FF2D95/シアン #00E5FF/明るい黄 #FFD500/緑 #39FF14)。書体=サンセリフの特大の文字が中央に浮かぶ、1 画面に 1 概念、文字はごく少ない。マスター=① 深い黒の地に 1 つのキャンディ色の大きな語 ② 等幅のコードブロックのシンタックスハイライト ③ 舞台のスポットライトのような大きな文字。看板=深い黒に浮かぶキャンディ色の大きな文字、等幅のコードのハイライト、強い舞台のスポットライト、ごく少ない文字
- HTML の実装:深い黒の背景 + 単色の特大の文字を clamp() で中央。コードブロックは pre + 等幅の文字 + span の着色でシンタックスハイライト。スポットライトの感じはごく淡い radial-gradient の周辺減光(粒子の光の効果ではない)。再現度は高い
- 書体:Inter の超太字 + JetBrains Mono(コード)
- 見本:assets/style-specimens/ppt/05-candy-lecture-stage.jpg

**遊び心のある手描きのミニマル / Playful Maximalist Editorial (Collins 式)** `大胆·再現75%`
- 参考:Mailchimp Brand Book(Collins 2018)、New Yorker の漫画の気質、Cooper の丸いセリフ、Cavendish の蛍光の黄
- 向いている:主張のあるブランドの deck、クリエイティブエージェンシーの提案、文化寄りの town hall、反 SaaS ミニマルのマーケティングのページ
- 視覚の DNA:配色=Cavendish の蛍光の黄 #FFE01B を広い面積に + 黒 + 少しの対比色、反 SaaS ミニマル。書体=Cooper 式の丸いセリフの大見出し(playful)+ 雑誌式の余白の組版。マスター=① 蛍光の黄の全面 + 奇妙な見出し ② 雑誌式の不規則な余白の組版 ③ 大きな文字のネタのコピー。看板=蛍光の黄、丸いセリフ、playful な組版、奇妙な手描きの気質(幾何の色ブロック/絵文字で本物のイラストの代わりに格下げ)
- HTML の実装:蛍光の黄の background。丸いセリフの font-family。雑誌の余白は非対称の Grid。手描きのゴリラ/イラストという核の要素は画像生成なしでは作れず、CSS の幾何の色ブロック + 大きな絵文字 + 不規則な transform で回した文字のブロックで代わりにする格下げ。イラストの欠落で再現度は約 20% 下がる
- 書体:Fraunces(丸みを調整できる)/ Bree Serif で Cooper の代わり。本文は Inter
- 見本:assets/style-specimens/ppt/06-playful-collins-editorial.jpg

**型破りなネタのポップ版 / Irreverent Pop (Reddit 式)** `大胆·再現80%`
- 参考:Reddit Ads の営業 deck(Dock が最も個性的と評した)、David Carson 式の型破りな組版、90 年代の web のレトロ、Memphis の遊び心
- 向いている:Z 世代のブランド、ネタのマーケティングの deck、コミュニティ/クリエイター向け、あえて真面目すぎない提案
- 視覚の DNA:配色=Reddit のオレンジ赤 #FF4500 + 対比色、90s の web のレトロな色。書体=混植/グリッドを破る David Carson 式の組版、ネタの口語のコピー。マスター=① fun のページはネタの大きな文字 ② facts のページはリズムを転じて真面目なデータ ③ 口語の見出し。看板=グリッドを破る混植、オレンジ赤、ネタの口語、fun→facts のリズムの反転、レトロな web の質感
- HTML の実装:わざとグリッドを破るのは transform の回転/重ねる配置/混ぜた文字サイズ。オレンジ赤 + 対比色のブロック。レトロな質感は太い黒の縁の border + 硬い影の box-shadow(blur なし)。カスタムの meme のイラストは絵文字 + 幾何のコラージュに格下げするが、混植の組版そのものは HTML で再現できる
- 書体:Archivo / Space Grotesk + Inter を混ぜて対比を作る
- 見本:assets/style-specimens/ppt/07-irreverent-pop.jpg

**Y2K の膨らんだ大きな文字 / Maximalist 3D-Type (Wrapped 式)** `大胆·再現78%`
- 参考:Spotify Wrapped 2022/2023/2025、Memphis の対比色、Y2K/Maximalism、duotone の人物のグラデーション
- 向いている:年間の振り返り(感情に訴えて広がる向き)、パーソナライズされたデータのカード、SNS で共有する縦長のカード、ブランドの年末
- 視覚の DNA:配色=高彩度の対比色の全面の背景(マゼンタ + シアン + オレンジ)+ Spotify の緑のアクセント + duotone の 2 色のグラデーション。書体=天地いっぱいの巨大な数字、年/数字を 3D の膨らみ/金属の質感に。マスター=① 対比色の全面 + 巨大な膨らんだ数字 ② duotone の人物/色ブロックの地 + 白抜きの大きな文字 ③ 縦長の共有できるカード。看板=巨大な膨らんだ 3D の数字、対比色の全面、duotone のグラデーション、年の金属の質感、縦長の story のカード
- HTML の実装:対比色の全面の background。3D の膨らんだ数字は CSS の text-shadow の多層の重ね + transform:perspective か SVG + stroke で立体感を作る(本物の 3D レンダリングではない)。duotone は mix-blend-mode + グラデーションをグレースケールのプレースホルダーのブロックに重ねる。金属の質感はグラデーションで塗った文字 background-clip:text に格下げ、再現度は約 15% 下がる
- 書体:Archivo Black / Anton の超太字 + 数字は Clash Display
- 見本:assets/style-specimens/ppt/08-y2k-inflated-wrapped.jpg


#### 中性派

**Bento の弁当箱のモジュールのグリッド / Bento Grid** `中性·再現95%`
- 参考:Apple Keynote の Bento Grid の時代、新世代の MBB の Bento/Big-Type の deck(2024-2026)、Stripe の年次報告の指標カードの行列、Pitch.com の QBR のテンプレート
- 向いている:製品の機能のまとめ、コンサル/QBR のデータの報告、営業の成果のページ、town hall の指標のページ
- 視覚の DNA:配色=淡い灰/クリームの地(#F5F5F7/cream)か黒に近い地 + ブランドの主色 + 1-2 の強調色、カードは淡い色の区画の地 + 角丸 + かすかな縁/かすかな影。書体=特大の display の見出し + 標準の本文、ウェイトの対比が強い、KPI の数字は tabular figures。マスター=① 表題のページは巨大な 1 文 + 余白 ② bento のページは 2×2/3 段の高さのそろわないカードで、各カードに 1 つの洞察(数字/線のアイコン/sparkline) ③ one-insight の特大の数字のページ。看板=高さのそろわないカードのグリッド、角丸のかすかな縁、呼吸感
- HTML の実装:CSS Grid の grid-template-areas で高さのそろわない bento。カードは border-radius + box-shadow のかすかな影 + 1px の hairline。sparkline はインラインの SVG。線のアイコンはインラインの SVG の stroke。画像の貼り付けゼロ
- 書体:Inter / Geist + 数字は Geist Mono
- 見本:assets/style-specimens/ppt/09-bento-grid.jpg

**Neo-Swiss の暗いターミナルの美学 / Dark Hairline Terminal** `中性·再現94%`
- 参考:Linear の pitch deck、Vercel のデザイン言語、CS50 の深い黒の舞台の講義資料。書体は Inter Tight + JetBrains Mono
- 向いている:開発者ツール/技術製品の発表、技術のピッチ、エンジニアリング向けの報告
- 視覚の DNA:配色=黒に近い地(#0D0D0F/#111113)+ hairline の細い線 #262629 のグリッド + 単一の青紫の強調(#5B5BD6/#7C7CFF)。書体=Inter Tight の大見出し + JetBrains Mono でラベル/データ。マスター=① ミニマルな表題のページは 1 文 + mono の小さな見出し ② hairline で区切ったデータのグリッド ③ mono のラベルの特徴のリスト。看板=1px の細い線のグリッド、mono の等幅のラベル、極限の余白、純黒ではない黒に近い色
- HTML の実装:黒に近い背景 + border:1px solid の hairline のグリッド。mono のラベルは等幅の font-family。かすかな光はごく淡い box-shadow/border のハイライトで本物の光の効果ではない(サイバーなネオンの禁止区域を避ける格下げ)。#0D1117 の深い青の禁止区域を避け、中間色の黒に近い色を使うこと
- 書体:Inter Tight + JetBrains Mono / IBM Plex Mono
- 見本:assets/style-specimens/ppt/10-dark-hairline-terminal.jpg

**2 書体のコンサル版 / Two-Font Consulting (Bower 式)** `中性·再現90%`
- 参考:McKinsey 2019 のブランドの体系(Wolff Olins のデザイン、Bower のセリフ + サンセリフ)、BCG Executive Perspectives、深い青の細い線の pattern
- 向いている:コンサルの報告書、経営層への報告、業界の調査、権威ある機関の提案
- 視覚の DNA:配色=深い青(#051C2C/McKinsey の深い青)× 白の二元 + 単一のブランド色のハイライト(BCG の緑 #00805A)、暖かい灰の地で呼吸感。書体=characterful なセリフの大見出し(Bower 式)とサンセリフの本文を高対比で並べる。マスター=① 左上に結論の action-title ② 青い細い線の pattern の装飾 ③ 雑誌式の左右の分担(結論の文字 + 視覚) ④ 大きな数字の data-point のカード。看板=セリフ × サンセリフの高対比、深い青の細い線の pattern、action-title、暖かい灰の上質感
- HTML の実装:2 書体の font-family を並べる(セリフの見出し + サンセリフの本文)。細い線の pattern は repeating-linear-gradient か SVG の line。data-point のカードは純粋な CSS。写真のグレースケール処理は写真がなければ省ける。青紫の edge shimmer は単色の縁に格下げ
- 書体:Playfair Display / Fraunces のセリフの見出し + Inter の本文(Bower の代わり)
- 見本:assets/style-specimens/ppt/11-two-font-consulting.jpg

**図解の矢印の企業版 / Diagram-Driven Isotype** `中性·再現88%`
- 参考:Salesforce の営業 deck、Isotype(Otto Neurath)の系譜、Gene Zelazny『Say It With Charts』、Hans Rosling/Gapminder
- 向いている:プラットフォーム/アーキテクチャの説明、カスタマージャーニー、プロセスの方法論、エコシステムの地図
- 視覚の DNA:配色=企業の青の色ブロック + 製品の系列ごとの色分け + アイコン化した能力のグリッド。書体=明快なサンセリフ。マスター=① 横向きのカスタマージャーニーの矢印の流れ ② 階層化したプラットフォームのアーキテクチャ図 ③ アイコン化した能力のグリッド ④ 2×2/ウォーターフォール/ピラミッドの構造図。看板=矢印のプロセス、階層化したアーキテクチャの箱、Isotype のアイコンのグリッド、プロセスこそが物語
- HTML の実装:矢印のプロセスは Flexbox + CSS の clip-path の三角か SVG の arrow。アーキテクチャの階層は入れ子の縁付きの div。アイコンはインラインの SVG の stroke で縁取りを統一。ウォーターフォール/ピラミッドは Grid + 斜めの切り。バブルチャートは CSS の円 + 配置で作れる。純粋なベクターの描画
- 書体:Inter / IBM Plex Sans(図表に向く)
- 見本:assets/style-specimens/ppt/12-diagram-isotype.jpg

**1 枚の母図の概念図解 / Diagrammatic Minimalism** `中性·再現95%`
- 参考:Simon Sinek のゴールデンサークル(Golden Circle)の TED、Bauhaus の幾何の抽象、情報アーキテクチャの『1 枚の図で全体を決める』
- 向いている:理論の枠組みの説明、TED 式の思想の伝達、モデル/方法論の可視化、1 概念の keynote
- 視覚の DNA:配色=ミニマルな白/淡い地 + 黒 + 強調色 1 つ、幾何の単色。書体=サンセリフ、ラベルは大文字で図形に埋め込む。マスター=① 唯一の幾何の母図(同心円/三角/行列)がすべての概念を担う ② 内から外への矢印 ③ 対比の事例。看板=単一の幾何の母図、入れ子の同心円/三角、大文字のラベル、1 枚の図が概念を担う
- HTML の実装:同心円は border-radius:50% の入れ子の div か SVG の circle。三角は clip-path/SVG の polygon。矢印は SVG の marker。ラベルは absolute で図形の上に配置。純粋な幾何で、HTML で完璧に再現
- 書体:Manrope / Futura 系(Jost がオープンソースの代わり)の幾何の感じ
- 見本:assets/style-specimens/ppt/13-diagrammatic-minimalism.jpg

**Sparkline の物語の波形 / Narrative Sparkline (Duarte 式)** `中性·再現91%`
- 参考:Nancy Duarte『Resonate』の Sparkline の物語の図、Al Gore『不都合な真実』、Duarte Inc. のデータの物語
- 向いている:講演の構成の設計、変革の物語、before/after の対照、データの物語の弧
- 視覚の DNA:配色=深い地か白い地 + ブランドのオレンジで転換点を強調 + 灰色にした対照。書体=サンセリフ、annotation の注記の点。マスター=① 画面全体を横切る振動する波形の線 ② 波形の上の text の注記の点 ③ 上下に並べた対照の波形 ④ 全面の黒い地に浮かぶ 1 本のデータの線 ⑤ 段階的な reveal。看板=横切る波形の線、波形の注記の点、オレンジの転換、対照の波形、画面から這い出る曲線
- HTML の実装:波形の線はインラインの SVG の path(なめらかなベジェ)。注記の点は SVG の circle + text の配置。対照の波形は上下 2 本の path。reveal は CSS アニメーションの stroke-dashoffset。純粋な SVG の描画で素材なし
- 書体:Inter + 数字は Geist Mono
- 見本:assets/style-specimens/ppt/14-narrative-sparkline.jpg


#### 静か派

**主張-証拠 / Tufte の情報デザイン** `静か·再現93%`
- 参考:Michael Alley の Assertion-Evidence(Penn State の実証)、McKinsey/BCG の action-title、Edward Tufte のデータインク比、Barbara Minto のピラミッド原則
- 向いている:学術/エンジニアリングの報告、データに厳密なコンサルのページ、政策の調査報告、技術のレビュー
- 視覚の DNA:配色=白/ごく淡い灰の地 + 黒い本文 + 単一の控えめな強調色(深い青/レンガの赤)。書体=文の形の見出し(名詞句ではない)、見出しの下に図を 1 枚だけ、文字の注記は図の中に埋め込む。マスター=① 文の形の action-title ② 見出しの下の 1 枚の図の証拠 ③ 箇条書きゼロ。看板=文の形の見出し、1 枚の図の証拠、埋め込みの注記、chartjunk ゼロ、高いデータインク比
- HTML の実装:文の形の見出しは組版の階層で。図表は純粋な CSS/インラインの SVG でミニマルな折れ線と散布図を描く(グリッド線と凡例を外し、注記は text でデータ点のそばに直接配置)。装飾ゼロ。Tufte の控えめさはまさに HTML の得意分野
- 書体:Source Serif / Lora の見出し + Inter の本文(2 書体の読み物級)
- 見本:assets/style-specimens/ppt/15-assertion-evidence.jpg

**スイスの機関のミニマル / Institutional Swiss Minimal** `静か·再現96%`
- 参考:Sequoia の公式 10 ページの pitch テンプレート、Airbnb 2009 シードラウンドの deck、Müller-Brockmann のグリッド、Massimo Vignelli
- 向いている:投資のピッチ、標準的なビジネスの提案、課題-解決の物語、装飾を外したブランドの提案
- 視覚の DNA:配色=純白の地 + 黒灰の本文 + 単一のブランドの強調色(Airbnb のコーラルレッド #FF5A3C/中間色の青)。書体=Helvetica 系のサンセリフ、見出しは中くらいの太字で 1 文、本文は短い文で広い間隔。マスター=① 中央の logo + slogan ② 上部に 1 文の見出しの帯 + 下に 3 段の対句(Problem/Solution の 3 点) ③ TAM の大きな数字の階層 ④ 2×2 の競合の行列。看板=上部の見出しの帯、3 段の対句、単色の強調、2×2 の行列
- HTML の実装:Flexbox の 3 段の対句。2×2 の行列は純粋な CSS Grid + border で描く。TAM の階層は入れ子の div か同心の四角。1 ページに 1 メッセージ。ほぼ純粋な組版のグリッドで、HTML の理想的な対象
- 書体:Inter / Helvetica Now で Helvetica の代わり。本文は Inter
- 見本:assets/style-specimens/ppt/16-institutional-swiss.jpg

**雑誌の編集の長文の流れ / Editorial Longform** `静か·再現95%`
- 参考:Stripe Annual Letter($1.9T)、Amazon の 6 ページの物語のメモ、Benedict Evans『X eats the world』、Stripe Press
- 向いている:年次の手紙/振り返りの物語、深い思想の長文、社内の更新、調査報告型の読み物
- 視覚の DNA:配色=クリーム/オフホワイトの地(#FBFAF8)+ 深い墨の文字 + ブランド色のアクセント(Stripe の紫 #635BFF)。書体=セリフか上質なサンセリフ、散文の段落 + インラインのデータのカード、特大の display の数字を差し込む。マスター=① 題字の大見出し ② 複数段の散文 + インラインの指標カード ③ 特大の数字の段落のアンカー。看板=出版物の読むリズム、インラインのデータのカード、控えめな余白、箇条書きではなく散文
- HTML の実装:複数段は column-count か Grid。インラインのデータのカードは float/inline-block で本文に埋め込む。セリフの本文は max-width で行の幅を 65ch に制御。特大の数字を差し込む。純粋な組版、素材ゼロ
- 書体:Newsreader / Source Serif の本文 + Inter の補助。数字は tabular
- 見本:assets/style-specimens/ppt/17-editorial-longform.jpg

**人文的な角丸のカード / Humanist Rounded Cards (Khan 式)** `静か·再現80%`
- 参考:Khan Academy の Wonder Blocks のデザインシステム、Source Serif Pro のセリフ、森の緑のブランド、親しみのある人文主義
- 向いている:教育の製品、親しみやすい講義資料、公益/非営利の deck、暖かいブランドの提案
- 視覚の DNA:配色=森の緑 #14BF96/#0A5C4B + オフホワイトの地 + 暖色の補助、柔らかく目に刺さらない。書体=Source Serif のセリフの見出し(人文の気配)+ サンセリフの本文。マスター=① 角丸のカードのコンポーネントの組 ② セリフの見出し + 親しみやすい本文 ③ 本物の写真の位置(緑系の幾何/角丸の色ブロックに格下げ)。看板=森の緑、セリフの見出し、大きな角丸のカード、人文的な暖かさ、不完全な親しみの質感
- HTML の実装:大きな角丸の border-radius のカード + 柔らかい box-shadow。セリフの見出しの font-family。暖かいオフホワイトの地。本物の教師と生徒の写真は画像生成なしでは作れず、緑系の幾何のイラストのブロック/大きな角丸の単色のプレースホルダー + 絵文字の人物に格下げ。写真の欠落で再現度は約 18% 下がる
- 書体:Source Serif 4 の見出し + Nunito Sans / Inter の本文(Nunito の丸みが人文と呼応)
- 見本:assets/style-specimens/ppt/18-humanist-rounded-cards.jpg

**調査報告の高密度の図表 / Dense Research Report (Meeker 式)** `静か·再現92%`
- 参考:Mary Meeker『Internet Trends』(BOND)、CB Insights『State of AI』、McKinsey Global Institute『Year in Charts』、FT/Bloomberg のデータジャーナリズム
- 向いている:トレンドの調査報告、業界のデータの振り返り、高密度のデータの報告、マーケットマップ
- 視覚の DNA:配色=白い地 + ブランド色(BOND/CB Insights の明るい青 #0066FF)を段階的な単色でハイライトし残りは灰色に、ほぼ余白ゼロ。書体=結論の文の見出し、1 ページに 1 図の密度、ごく小さな出典の脚注。マスター=① 結論の文の見出し + ページいっぱいの 1 枚の図 ② logo のグリッドの market map ③ 大きな数字の KPI のカード ④ 高密度の複数図のグリッド + 脚注。看板=結論の文の見出し、余白ゼロの調査報告の感じ、単色の段階的なハイライト、logo のマーケットマップ、出典の脚注の作法
- HTML の実装:高密度の図表はすべて純粋な CSS/インラインの SVG で描く(棒/折れ線/積み上げ/散布)。logo の market map は Grid + 文字/SVG のプレースホルダーのマス。KPI のカードは CSS。脚注は小さな文字。極限の情報密度はまさに HTML の得意分野、素材ゼロ
- 書体:Inter + IBM Plex Sans + 数字は tabular の Geist Mono
- 見本:assets/style-specimens/ppt/19-dense-research-report.jpg

**純粋な文字の宣言のメモ / All-Text Manifesto (Netflix/Amazon 式)** `静か·再現97%`
- 参考:Netflix Culture Deck(2009、125 ページ)、Amazon の 6 ページの物語のメモ(Bezos)、Tufte の反 PowerPoint の主張、Matthew Carter の読み物級の組版
- 向いている:文化の宣言、価値観の説明、深いメモ、反 PPT の純粋な文書のプレゼン
- 視覚の DNA:配色=純白か純黒の地 + 単一の強調色(Netflix の赤 #E50914)を唯一のハイライトに、極限の控えめさ。書体=読み物級の組版、1 ページに 1 つの主張の名文句か純粋な散文、箇条書きゼロ、図ゼロ。マスター=① 全面の地 + 名文句の主張 ② 口語の率直な段落 ③ 制度の用語のハイライト(Keeper Test) ④ 6 ページの散文 + 付録の表。看板=純粋な文字で 1 ページ 1 主張、図ゼロ・箇条書きゼロ、単色でハイライトした名文句、口語の率直さ、silent-read の文書の感じ
- HTML の実装:純粋な組版。名文句は大きな文字の clamp() を左揃えで階層づけ。散文は max-width で行の幅を制御。唯一の強調色の span で鍵となる語句をハイライト。付録はミニマルな table。素材ゼロ・図ゼロ、純粋な文字は HTML で最も安定した再現
- 書体:Newsreader / Source Serif(読み物級)か Inter(宣言式)。見出しは Archivo の超太字も可
- 見本:assets/style-specimens/ppt/20-all-text-manifesto.jpg


---

## インフォグラフィックのスタイルのライブラリ(20 種)

> **2026-08 に追加**。以前このライブラリには Web と PPT の 2 区分しかなかったが、「インフォグラフィック/可視化」は SKILL の 4 大用途の 1 つ——インフォグラフィックを作るときルーレットは Web の区分にしか落ちず、引けるのはコミュニティサイト/ランディングページのスタイルで、無理に当てはめることになっていた。この区分はその穴を埋める。
> 判断の基準:**成果物がデータを主役にし、インタラクションなしで独立して読める 1 枚(か 1 組)の図**ならここ。クリックできるサイトは Web の区分、ページを送るものは PPT の区分。

#### 大胆派

**個人のデータの印刷の年次報告 / Personal Annual Report（Feltron 式）** `大胆·再現94%`
- 参考:Nicholas Felton『Feltron Annual Report』2005–2014(2006-2011 の巻は MoMA の永久収蔵)。Stefanie Posavec。Bloomberg Businessweek の年間特集
- 向いている:個人やチームの年間のまとめ、quantified-self、製品の年間の振り返り、Wrapped 系の振り返り、長期の自己監査
- 視覚の DNA:配色=非塗工紙の暖かい白の地 + 単一の朱色を貫く accent + スレートブルーを第 2 のデータ系列 + 第 3 の色は 1 つの意味だけに結びつけ決して使い回さない。書体=Helvetica 系を詰めて組む、巨大な数字が上を押さえ、小さな文字の脚注が密集。マスターの 4 点セット:① 巨大な数字のモジュールの帯 ② 極座標の周期の図(24h/12 か月) ③ カレンダーのヒートマップ ④ 全幅を貫く時間か地理の帯。看板=私的な細々したデータを企業の年次報告のように作る落差、モジュールの印刷のグリッド、1px の区切り線、白黒で印刷しても読める
- HTML の実装:CSS Grid でモジュールに分け + 1px の border でグリッドを切る。極座標の図はインラインの SVG で極角を手計算(図表ライブラリは入れない)。カレンダーは Grid + 子要素の高さで塗る。純粋な組版 + SVG、素材ゼロ、HTML の大得意
- 書体:Archivo / Helvetica Neue(詰めた巨大な数字) + Inter(小さな文字の脚注)
- 見本:assets/style-specimens/info/01-personal-annual-report.jpg

**解説の図解 / Explanation Graphics（Nigel Holmes 式）** `大胆·再現76%`
- 参考:Nigel Holmes(1978–1994 に TIME の図表ディレクター、1994 に Explanation Graphics を設立)。絵とユーモアで抽象的な数字を説明することを主張し、chartjunk 論争の標的でもある
- 向いている:科学の解説、複雑な概念を素人に伝える、大衆メディアのコラムの挿絵、子どもと教育向け
- 視覚の DNA:配色=高彩度のフラットな 3〜4 色 + 黒の縁取り。書体=丸いサンセリフ + 手書き風の注記。マスター=図表そのものを実物の比喩として描く(札束を積んで棒に、温度計を目盛りに、陸上トラックを進捗バーに)。看板=擬物化した図表、ユーモア、小さな人物、太い縁取り、グラデーションゼロ
- HTML の実装:図表の骨格は CSS/SVG で作れるが、**魂は手描きのイラスト**——純粋な HTML では幾何の色ブロックに格下げするしかなく、格下げを明示しなければならない。画像生成の能力があるなら画像生成でイラストの要素を作って合成する
- 書体:Nunito / Baloo 2(丸み) + Caveat(手書きの注記)
- 見本:assets/style-specimens/info/02-explanation-graphics.jpg

**巨大な断面の手描き / Cross-Section Epic（Arranz 式）** `大胆·再現55%`
- 参考:Adolfo Arranz(新聞社のシニア図表エディター、Malofiej 国際インフォグラフィック賞の金賞を多数受賞、代表作は巨大な城塞都市の断面図)。Malofiej はインフォグラフィック界のピュリツァー賞と呼ばれる
- 向いている:建築/歴史/器物の解剖、1 枚を 10 分かけて読む長巻、博物館級の科学の解説
- 視覚の DNA:配色=暗い地(深い墨/深い茶)+ 暖色のハイライト + 古びた紙の質感。構図=1 枚の巨大な図、等角か正断面の視点、密集した引き出し線の注記が主体を取り囲む。看板=手描きの細部、引き出し線の注記、断面の視点、1 枚の図で物語全体を語る
- HTML の実装:🔴 **純粋な HTML では手描きの断面は作れない**——このスタイルにはイラストの素材が必須で、素材がないときに作れるふりをしない。HTML が担うのは引き出し線の注記の層とズーム・スクロールのインタラクションだけ。素材が手に入らなければスタイルを替える
- 書体:Source Serif(見出し) + Inter(注記)
- 見本:assets/style-specimens/info/03-cross-section-epic.jpg

**雑誌の対比色のデータのページ / Magazine Pop Data（Businessweek 式）** `大胆·再現90%`
- 参考:Bloomberg Businessweek(Richard Turley の時期)、WIRED の図表のページ、The Economist の Graphic Detail のコラム
- 向いている:ビジネス/テックのメディアの図表、オピニオンのコラムの挿絵、SNS の正方形の画像、ブログ記事に埋め込むデータの図
- 視覚の DNA:配色=対比色の 2 つの主色(蛍光の黄 + 黒、マゼンタ + 濃紺)+ 紙の白の余白、第 3 の色で調和させない。書体=超太字の圧縮体の大見出し + ごく小さな説明の文字、文字サイズの対比は 10 倍以上。マスター=1 枚に 1 つの論点、図表そのものが版面の主役、見出しで結論を直接言う。看板=極端な文字サイズの対比、対比色、図表が版面の外へ裁ち落とし、結論の見出し
- HTML の実装:純粋な CSS で完全に再現できる。図表はインラインの SVG か CSS Grid の棒。裁ち落としは負の margin。素材ゼロ
- 書体:Archivo Black / Anton(圧縮の太字) + IBM Plex Sans(説明)
- 見本:assets/style-specimens/info/04-magazine-pop-data.jpg

**ISOTYPE の図形統計 / Neurath–Arntz** `大胆·再現88%`
- 参考:Otto Neurath と Gerd Arntz が 1920 年代のウィーンで作った ISOTYPE の国際図形教育の体系
- 向いている:人口/社会/公共政策のデータ、識字の敷居が低い人に向けた公共の伝達、教育のポスター
- 視覚の DNA:配色=限られた色数(黒 + 赤 + 青 + 黄土)のフラットな塗り、グラデーションなし影なし。マスター=同じアイコンを N 回繰り返して数量を表す——**アイコンを拡大して多さを表すのは誤り**で、これがこの体系の最も核心の決まり。看板=シルエットのアイコンの並び、横に並べる、左に文字のラベル、極めて強い秩序感
- HTML の実装:アイコンはインラインの SVG のシルエット + CSS の repeat の配置で、HTML に天然で合う。アイコンは幾何のシルエットを自分で描けて、外部の素材は要らない
- 書体:Jost / Archivo(Futura の代わり)
- 見本:assets/style-specimens/info/05-isotype.jpg

**データ・ヒューマニズムの手描きの図 / Data Humanism（Lupi 式）** `大胆·再現80%`
- 参考:Giorgia Lupi(Pentagram のパートナー)と Stefanie Posavec『Dear Data』。Lupi の Data Humanism の宣言は「データは数字ではなく人だ」と主張する
- 向いている:個人的で感情的なデータ、小さなサンプルの深い描写、私的な経験を読める図にする、量にできない次元の多い題材
- 視覚の DNA:配色=手帳のオフホワイトの地 + それぞれ意味に結びついた 4-5 の柔らかい色(コーラル/松の緑/からしの黄/墨の紫)、**装飾のための色は 1 つもない**。マスター=① まず視覚言語を 1 組決める(大きさ/形/とげ/しっぽがそれぞれ 1 つの次元を符号化) ② 読み手が解読できるよう凡例を必ず付ける ③ 要素はグリッドを使わず有機的な経路に沿って並べる。看板=解読できるカスタムの記号、必ず付く凡例、有機的な配置
- HTML の実装:記号はインラインの SVG でパラメータから生成(半径/とげの数/しっぽの長さをデータの項目に結びつける)。経路はベジェ曲線で点を通す。純粋な SVG で素材ゼロ、唯一作れないのは本物の手描きの筆致
- 書体:Georgia / Source Serif(見出し) + Inter(凡例)
- 見本:assets/style-specimens/info/06-data-humanism.jpg

**スクロールで語るデータの長巻 / Scrollytelling（The Pudding 式）** `大胆·再現85%`
- 参考:The Pudding(データジャーナリズムの雑誌)、NYT The Upshot、Reuters Graphics のスクロール特集
- 向いている:一歩ずつ明かす必要のある複雑な論証、長いデータの物語、Web の特集
- 視覚の DNA:配色は章ごとに替えるが単一の accent を貫く。マスター=左に文字が一歩ずつ進み、右の図形が scroll に応じて変形する。1 画面で進めるのは 1 つの変数だけ。看板=図形は替えずに変形させる、文字と図形を厳密に結びつける、章ごとの色の変化、最後に全体像を見せる
- HTML の実装:IntersectionObserver で状態の切り替えを起動 + CSS の transition か SVG の属性の補間、純粋なフロントエンドで完全に再現できる。⚠️ 納品の形は必ず Web ページで、**PDF/PNG に書き出すと物語がすべて失われる**——ユーザーが静止画を求めるときは選ばない
- 書体:Inter / Source Serif(長文の読みやすさを優先)
- 見本:assets/style-specimens/info/07-scrollytelling.jpg

**地図が主役 / Cartographic Lead（Stamen 式）** `大胆·再現65%`
- 参考:Stamen Design(2001 年に Eric Rodenbeck がサンフランシスコで設立、顧客に National Geographic を含む)、その Watercolor/Toner の地図タイルは公開された古典
- 向いている:地理的な分布のデータ、都市/交通/環境の題材、位置そのものが物語になる内容
- 視覚の DNA:配色=地図のベースマップが基調を決める(水彩か単色の Toner)+ データの層は高対比の点と線。マスター=地図が版面を満たし、データは点の密度か流線で重ね、凡例はごく小さく隅に置く。看板=ベースマップ自体に作家性がある、データの層は控えめ、地理の形がそのまま構図
- HTML の実装:🔴 **本物の地理データ(GeoJSON)とベースマップが要り**、純粋な HTML では正しい地形を何もないところから作れない——データが手に入らなければスタイルを替え、**偽の地図を手描きしない**。データがあればインラインの SVG で投影して描ける
- 書体:Inter / IBM Plex Sans(地名の注記に大量の小さな文字が要る)
- 見本:assets/style-specimens/info/08-cartographic-lead.jpg

#### 中性派

**データジャーナリズムの図表の規範 / Newsroom Chart System（FT 式）** `中性·再現96%`
- 参考:Financial Times の Chart Doctor チームと公開されている Visual Vocabulary(Deviation/Correlation/Ranking/Distribution/Change-over-Time/Part-to-Whole/Magnitude/Spatial で図表を選ぶ)
- 向いている:経済と業界のデータ、「正しい図表の種類を選ぶ」ことが「見た目の良さ」より大事な場面、連続する図表の規範を統一する必要があるとき
- 視覚の DNA:配色=看板のピンクがかったオレンジの新聞の地 + 秩序ある色の段階(単色のグラデーションで連続量、対比の 2 色で偏差)。マスター=① 見出しがそのまま結論 ② 副見出しで集計の定義を説明 ③ 図表本体は枠もグリッドも外す ④ 左下に必ずデータの出典を記す。看板=まずデータの関係で図の種類を選び美しさはその後、出典の記載は省けない、座標軸はミニマル
- HTML の実装:純粋な CSS/SVG で折れ線と棒を描く。鍵は**まず Visual Vocabulary を引いて正しい図の種類を選んでから**手を動かすこと。素材ゼロ
- 書体:Inter / Source Sans(本文) + 等幅の書体で数字
- 見本:assets/style-specimens/info/09-newsroom-chart.jpg

**計算によるデータの肖像 / Computational Portrait（Fathom 式）** `中性·再現78%`
- 参考:Ben Fry とボストンのスタジオ Fathom Information Design(Fry は Processing の共同創造者、『Visualizing Data』の著者、作品はホイットニー・ビエンナーレに出展)
- 向いている:超大規模のデータセット、「データ自身に形を育てさせる」必要のある題材、遺伝子/交通/時系列
- 視覚の DNA:配色=白か黒に近い地 + ごく細い線 + 単色の透明度を重ねて密度を出す。マスター=要約せず全量を見せ、膨大な細い要素の重なりの密度で図形を作る。看板=髪の毛のような線、透明度の積み重ね、装飾なし、形は版面ではなくアルゴリズムが決める
- HTML の実装:Canvas か大量の SVG path でプログラム的に描く、データ量が多いときは Canvas が必須。**本物の全量データが必要**で、小さなサンプルではこのスタイルの密度感は出ない
- 書体:Inter / Roboto Mono(データの注記)
- 見本:assets/style-specimens/info/10-computational-portrait.jpg

**美しい情報 / Beautiful Information（McCandless 式）** `中性·再現90%`
- 参考:David McCandless『Information is Beautiful』と同名のサイト、「大きなデータセットを一目で比べられるカラフルな図形にする」ことで知られる
- 向いている:科学の比較、ランキング、一般向けのデータの集約、SNS で広める図表
- 視覚の DNA:配色=多色だが同じ明度・同じ彩度の調和した色相環(ランダムな対比色ではない)。マスター=バブルチャート/ツリーマップ/サンキー図など「面積がそのまま量」の図の種類が主で、ラベルは色ブロックの上に直接置く。看板=面積の符号化、同じトーンの多色、凡例の内蔵、1 枚の図に数十の項目を収める
- HTML の実装:ツリーマップとバブルは CSS Grid か SVG でレイアウトを計算(簡単な詰め込みのアルゴリズムを自分で書く)。サンキー図は SVG のベジェ。素材ゼロ
- 書体:Nunito Sans / Inter
- 見本:assets/style-specimens/info/11-beautiful-information.jpg

**学術のオープンデータ / Open Research Data（Our World in Data 式）** `中性·再現94%`
- 参考:Our World in Data(オックスフォードの Global Change Data Lab)、指針は図表がインタラクティブであること、集計の定義をはっきり書くこと、データをダウンロードできること
- 向いている:厳密な議題、疑いに耐えるデータの提示、長期のトレンドの比較
- 視覚の DNA:配色=白い地 + 区別しやすいが目に刺さらない分類の色の組 + 灰色で重点でない系列。マスター=① 1 文の結論の見出し ② 集計の定義と期間を副見出しに ③ 図の中で線の端に直接ラベル(凡例を使わない) ④ 下部に出典とライセンスを注記。看板=線の端のラベルで凡例の代わり、重点でないものは灰色に、集計の定義の透明さ、控えめさ
- HTML の実装:純粋な SVG の折れ線 + 端の text の配置、HTML で最も安定した類型。素材ゼロ
- 書体:Inter / Lato
- 見本:assets/style-specimens/info/12-open-research-data.jpg

**東洋の思索的なテックの図 / Speculative Tech Diagram（Takram 式）** `中性·再現84%`
- 参考:Takram(東京とロンドンのデザインエンジニアリングのスタジオ、デザインとエンジニアリングを横断する speculative design の実践)
- 向いている:技術の概念図、未来のシナリオの推演、研究の白書の挿絵、製品のアーキテクチャの物語
- 視覚の DNA:配色=灰色がかった砂色の地 + 低い彩度の自然の色(苔の緑/陶土)+ 1 か所に金属の灰。書体=細いウェイト、大きな字間、和欧混植にこだわる。マスター=図表を美術品のように配置し、大量の余白、幾何の図形に精密感。看板=柔らかなテック感、精密な幾何、控えめな自然の色、インスタレーションのような図表
- HTML の実装:純粋な CSS/SVG で再現できる。鍵は余白の比率と線の太さの控えめさ(0.5-1px)。素材ゼロ
- 書体:Inter(細いウェイト) / Noto Sans JP + Cormorant(見出し、任意)
- 見本:assets/style-specimens/info/13-speculative-tech-diagram.jpg

**体系的なアイコンの図解 / Pictogram System（Otl Aicher 式）** `中性·再現92%`
- 参考:Otl Aicher が 1972 年ミュンヘン五輪のためにデザインしたアイコンの体系とウルム造形大学のグリッドの方法
- 向いている:フロー図、サインとガイドのインフォグラフィック、多言語の場面、一式のアイコンの一貫性を保つ必要があるとき
- 視覚の DNA:配色=限られたパレット(五輪版は淡い青/緑/銀)+ 黒。マスター=すべてのアイコンが同じグリッドと同じ画の角度(0/45/90° のみ)を共有し、アイコンと短いラベルが対になって現れる。看板=厳格な角度の制約、体系の一貫性、サンセリフの短いラベル、見えるグリッド
- HTML の実装:アイコンはインラインの SVG で 45° の制約に従って自分で描く。グリッドは CSS Grid。素材ゼロだが、角度の規律は自分で守る
- 書体:Jost / Archivo(Univers の代わり)
- 見本:assets/style-specimens/info/14-pictogram-system.jpg

#### 静か派

**Tufte のスモールマルチプルの行列 / Small Multiples** `静か·再現95%`
- 参考:Edward Tufte『Envisioning Information』の small multiples と sparkline の概念
- 向いている:多次元の横比較、時系列のグループ分け、1 つの変数の数十の切り口での振る舞い
- 視覚の DNA:配色=白い地 + 黒い線 + 強調色 1 つで異常な項目を示す。マスター=同じ小さな図を N 回繰り返してデータだけ替える、**座標軸の範囲を共有する——範囲がそろわないと比較できなくなり、これがこの流派の唯一の致命的な誤り**。ラベルはごく小さく図のそばに置く。看板=グリッド状に繰り返す小さな図、共有の目盛り、凡例ゼロ、グリッド線ゼロ、高いデータインク比
- HTML の実装:CSS Grid で小さな図を並べ + 各マスにインラインの SVG の折れ線。domain は必ずそろえる。素材ゼロ
- 書体:Source Serif(見出し) + Inter(小さなラベル)
- 見本:assets/style-specimens/info/15-small-multiples.jpg

**トポロジーで簡略化した路線図 / Topological Transit Map（Beck/Vignelli 式）** `静か·再現86%`
- 参考:Harry Beck の 1933 年のロンドン地下鉄の路線図、Massimo Vignelli の 1972 年のニューヨーク地下鉄の路線図
- 向いている:プロセスと関係のネットワーク、組織図、システムのトポロジー、「つながりが実際の距離より大事」なあらゆる図
- 視覚の DNA:配色=白か淡い地 + 線ごとに高彩度の純色 1 つ。マスター=すべての線分は 0/45/90° だけを通り、駅は等間隔——**地理の正確さを犠牲にして読みやすさを得る**のがこの流派の存在理由。乗り換え駅は白抜きの円。看板=8 方向の制約、等間隔のノード、純色の線、白抜きのノード
- HTML の実装:インラインの SVG の polyline で角度を厳密に制約。ノードは circle。純粋な幾何で、HTML に完璧に合う
- 書体:Jost / Inter(駅名は全大文字も可)
- 見本:assets/style-specimens/info/16-topological-transit-map.jpg

**白の余白のインフォグラフィック / Ma & Emptiness（原研哉式）** `静か·再現82%`
- 参考:原研哉『白』と無印良品の視覚の体系、「余白は空っぽではなく、想像を受け入れる器」
- 向いている:ブランドの年次報告、ゆっくりした物語、少ないが重要なデータ、荘重さが要る場面
- 視覚の DNA:配色=純白か和紙の白 + ごく淡い灰 + 1 か所にごく小さな墨か朱の点。マスター=1 画面に 1 つのデータ、巨大な余白、要素は縁か黄金の位置に置き、決して埋め尽くさない。看板=極端な余白、一点の強調、無いほど細い線、東洋の「間」
- HTML の実装:純粋な CSS の組版。🔴 **このライブラリで最もリスクが高いもの**——余白は構図でなければならず(明確な視覚のアンカーがある)、やりすぎると「ページのレンダリングが壊れた」ように見える。本文はそれでも ≥14px で、雰囲気のために文字を小さくしない
- 書体:Noto Serif JP / Source Han Serif + Inter
- 見本:assets/style-specimens/info/17-ma-emptiness.jpg

**本の水準の情報の組版 / Bookcraft Data（Irma Boom 式）** `静か·再現80%`
- 参考:Irma Boom(オランダのブックデザイナー、作品は MoMA の永久収蔵、極端な組版と素材の実験で知られる)
- 向いている:長いデータの報告書、出版物として収蔵される年次報告、図と文字を混ぜた深い内容
- 視覚の DNA:配色=紙の色 + 1〜2 色のインキ、色ブロックを広い面積で版面に。書体=組版そのものが主役、文字サイズの幅が極めて大きく、余白は非対称、文字は縦組みや回転も可。マスター=データを文章の流れに埋め込み、章のページは全面の色ブロックで区切る。看板=非対称の版面、極端な文字サイズの幅、組版の実験、出版物の質感
- HTML の実装:CSS の複数段 + writing-mode で縦組みができる。非対称の版面は Grid。**できないのは紙の素材と断裁**で、画面では組版の緊張感で補う
- 書体:Fraunces / EB Garamond + Archivo(対比)
- 見本:assets/style-specimens/info/18-bookcraft-data.jpg

**科学誌の図版 / Scientific Figure Plate** `静か·再現96%`
- 参考:Nature と Science の figure の規範、USGS と NASA の公開された科学の図版
- 向いている:研究の結論、手法の比較、査読の質感が要る厳密なデータ、複数の小図の組み合わせ
- 視覚の DNA:配色=白い地 + 色覚多様性に配慮したパレット(赤緑ではなく青とオレンジの対比)+ グレースケール。マスター=小図は (a)(b)(c) で番号、図の下に段落の図注、エラーバーとサンプル数は必ず記す、座標軸に目盛り線。看板=小図の番号、図の下の長い図注、エラーバー、色覚に安全、装飾ゼロ
- HTML の実装:CSS Grid で小図を並べ + SVG で図とエラーバーを描く。図注は小さな文字の段落。素材ゼロ、HTML で完全にこなせる
- 書体:Inter / Source Sans + Roboto Mono(数字)
- 見本:assets/style-specimens/info/19-scientific-figure-plate.jpg

**スイスのグリッドの年次報告 / Swiss Grid Report（Müller-Brockmann 式）** `静か·再現97%`
- 参考:Josef Müller-Brockmann『Grid Systems in Graphic Design』、ウルム造形大学、スイスのインターナショナル・スタイルの年次報告の伝統
- 向いている:企業の年次報告、機関の報告書、1 つの版面を長く使い続けるシリーズの文書
- 視覚の DNA:配色=白い地 + 黒 + 単一の強調色。マスター=厳格なモジュールのグリッド(多くは 12 段)、すべての要素が段の線に吸着、左揃えで右は不揃い、たっぷりの呼吸する余白だが空っぽではない。看板=見えるグリッドの論理、Helvetica 系、中央揃えでない組版、階層は装飾ではなく文字サイズと間隔で
- HTML の実装:CSS Grid が段のグリッドにそのまま対応し、このライブラリで HTML と最も同型なもの。素材ゼロ
- 書体:Inter / Archivo(Helvetica の代わり)
- 見本:assets/style-specimens/info/20-swiss-grid-report.jpg

---

## App のスタイルのライブラリ(12 種)

> 2026-10 に追加。App / モバイルのプロトタイプを作るときはこの区分を使う(以前は Web の区分から借りるしかなく、引けるのはランディングページのスタイルだった)。見本は展示ボードで、2〜3 台のスマホの画面を並べ、構図そのものも手本になっている(`references/app-prototype.md` の「展示ボード」を参照)。

#### 大胆派

**ハードウェアのパネル Hardware Panel（Teenage Engineering 式、OP-1 / EP-133 の画面の言語）** `大胆·再現85%`
- 参考:Teenage Engineering OP-1 / EP-133 K.O. II(オレンジ、黒、灰の配色、「super segment hybrid display」のドットと混合のディスプレイ、グリッドに並ぶ四角いキーとノブ、シルク印刷風の表記)
- 向いている:音声/制作のツール、サンプラー、メトロノーム、録音とハードウェアの付属 App、ギーク向けの小さなツール
- 視覚の DNA:配色は黒に近い #0B0B0B の画面 + 信号のオレンジ #FF5A1F + 灰色がかったオフホワイト #E9E9E4 のキー、淡い灰 #D8D8D4 の底板に細いグリッド線。書体はドット/等幅、数字は液晶の読み取り値のよう、ラベルはシルク印刷のよう(全大文字 + 広い字間)。レイアウトは厳格な方眼のグリッド、4×4 のキーの配列、単色の指針付きの丸いノブ、オレンジの目盛り線付きのフェーダー。キーは「押し込まれた厚み」(inset 4px の下辺の影)で物理感を表す。看板の要素:ドットの大きな読み取り値、四角いキー、シルク印刷の小さなラベル、1 画面に強調色はオレンジ 1 色だけ。
- HTML の実装:CSS Grid でキーの配列 + aspect-ratio:1。ノブは radial-gradient + 疑似要素の指針を rotate。フェーダーは絶対配置の横棒。ドットの書体は Doto、なければ Space Mono に戻す。展示ボードの背景は repeating のグリッド線でパネルを模す。オレンジは「現在アクティブ」にだけ与え、画面中に塗らないこと。
- 書体:Doto(ドットの読み取り値)+ Space Mono(ラベル)、日本語のラベルは Noto Sans JP
- 見本:assets/style-specimens/app/01-hardware-panel.jpg

**リキッドグラス Liquid Glass（Apple iOS 26 の新しいデザイン言語）** `大胆·再現70%`
- 参考:Apple Liquid Glass、WWDC 2025 で発表、iOS 26 / macOS Tahoe 26 などと同時に導入。Apple は周囲の内容を屈折させ、タッチに動的に反応する半透明の素材だと説明し、コントロール、ナビゲーション、アイコン、ウィジェットに使われる
- 向いている:天気/運動/メディアのネイティブ感のある App、システム風のツール、「内容が主役でコントロールが浮かぶ」画面、コンセプトのデモ
- 視覚の DNA:配色は背景の内容そのものが決める——高彩度のグラデーションの地(コーラルオレンジ→マゼンタ→インディゴ、か青緑→ミント)、コントロールは半透明の白いガラス。書体はシステムのサンセリフ、大きな数字は字間を詰める。レイアウトは内容が全画面を覆い、コントロール(戻るボタン、タブバー、下部のパネル)は角丸のカプセル/大きな角丸のパネルとして内容の上に「浮かぶ」。タブバーは下に貼り付いた帯ではなく浮かぶカプセル。看板の要素:白いグラデーションのハイライトの縁、上部の内側のハイライト、背景のぼかし + 彩度の引き上げ、丸/カプセル形のコントロール。
- HTML の実装:backdrop-filter:blur(22px) saturate(180%) + 半透明の白のグラデーションの背景 + 1px の白い縁 + inset のハイライトの影が核。背景は色の階層のあるグラデーションでなければガラスが見えず、単色の地の上のガラスは灰色のブロックと同じ。屈折と鏡面の光の効果は CSS では作れず、ハイライトの縁に格下げするしかないので、成果物でそれを説明すること。
- 書体:Inter(SF Pro の代わり)+ Noto Sans JP
- 見本:assets/style-specimens/app/02-liquid-glass.jpg

**遊び心のある 3D の素材 Playful Tactile（Not Boring シリーズ式、Andy Works）** `大胆·再現70%`
- 参考:(Not Boring) シリーズの App(Andy Works、創業者 Andy Allen と Mark Dawson。Weather、Calculator、Timer、Habits を含む)、(Not Boring) Habits は 2022 年の Apple Design Award を受賞。特徴は高彩度の配色、触覚フィードバックと 3D アニメーションで、平凡なツールを「大胆で派手な」体験にしたこと
- 向いている:タイマー/習慣/天気/電卓などの小さなツール、若者向けの軽いツール、1 つの機能を「スクショされるほど楽しく」したい App
- 視覚の DNA:1 画面に 1 つの全面の高彩度の主色(オレンジ #FF7A2D、ラベンダー #B6A2FF、酸っぱい緑 #D4FF3F)、黒に近い #1B1330 の文字と組み合わせる。書体は太く丸い大きな数字、字間を詰める。レイアウトは 1 画面に 1 つの主役(1 つの巨大な文字盤/温度計の管/スイッチ)、ほかの要素はそれを囲む。カードはわずかに回転し、画面どうしも互い違いに回転。看板の要素:厚みのあるボタン(下辺の単色の硬い影)、ハイライト付きの盛り上がった文字盤、「押し込める」スイッチ。
- HTML の実装:多層の box-shadow で厚みを重ねる(単色の下辺 + 内側のハイライト + 外側の柔らかい影)、radial-gradient で球面のハイライト、rotate で互い違いに。静止画で見せられるのは素材だけ。触覚フィードバックと動きは HTML では transition を書くだけで、正直に明記する。
- 書体:Bricolage Grotesque(800)+ Noto Sans JP(900)
- 見本:assets/style-specimens/app/03-playful-3d.jpg

**親しみやすい金融 Friendly Fintech（Monzo 式、高彩度のブランド色 + 大きな角丸）** `大胆·再現90%`
- 参考:Monzo(ブランドの主色は Hot Coral 約 #FF4F40、看板の半透明のコーラル色の銀行カードから。深いネイビー #091723〜#14233C と組み合わせ、丸い人文主義のサンセリフ、カプセル形のボタン、口語的なコピー)
- 向いている:個人の家計簿、貯金/予算、支払いと送金、若いユーザー向けの金融の製品、「真面目なお金」を親しみやすく語るあらゆる場面
- 視覚の DNA:配色はコーラルレッド #FF4F40 を上部の広い面積に + 白い角丸の下のパネル、ポット/分類はパステルの色ブロック(黄 #FFD66B、青 #9AD8FF、緑 #C8F0CE、ピンク #F9B9E8、紫 #D8CBFF)。書体は丸い幾何/人文主義のサンセリフ、残高は 58px 以上の太字。レイアウトは上部のカラーの区画に残高と 3 つのカプセルのアクション、下の白いパネルが引き出しのように持ち上がる。予算は 2 段の大きな角丸の四角の「ポット」。看板の要素:全面のブランド色、34px 以上の大きな角丸、カプセルのボタン、頭文字/色ブロックのアイコン、口語的な小見出し(「お金はどこへ行った?」)。
- HTML の実装:純粋な CSS で 1:1 に再現できる。border-radius:28〜34px、grid の 2 段、色ブロックは単色、進捗バーは 2 層の div。アイコンは具体的な図形を描かず、1 文字 + 同系色の濃淡の地で。
- 書体:Figtree(Monzo 自社の MonzoSans の代わり)+ Noto Sans JP
- 見本:assets/style-specimens/app/04-friendly-fintech.jpg

**プロのカメラのツール Pro Camera（Halide 式、暗い色 + 黄色の強調 + 密な目盛り）** `大胆·再現85%`
- 参考:Halide(Lux Optics、Apple Design Award を受賞。画面は片手操作のために設計され、プロのカメラ本体のコントロールに着想を得ている。カスタム書体 Ambrotype はフィルムカメラの本体に刻まれた文字を模している。ヒストグラム、波形、カラーのゼブラ(白飛びの警告)、フォーカスピーキングなどのプロの表示を提供)
- 向いている:カメラ/録音/測定/オシロスコープのプロのツール、「一目で読み取り、片手で調整する」必要のある画面、暗い環境で使う App
- 視覚の DNA:配色は純黒 #000 の地 + 明るい黄 #FFCC00 の強調(「現在選んでいるパラメータ」と中央の目盛り線にだけ)+ 灰色がかった白 #EDEDED の読み取り値。黄色はこのスタイルの方向づけで、Halide の配色についての断言ではない。書体は等幅の数字、パラメータのラベルは小さく字間は広い。レイアウトは上半分がファインダー、下半分は固定で「パラメータの行(シャッター/感度/露出/ホワイトバランス)+ 横の目盛りの定規 + シャッターボタン」。目盛りの定規は両端がフェードし、中央に黄色い線 1 本。看板の要素:密な目盛りの定規、ゼブラのハイライト警告、半透明のヒストグラム、1 画面に黄色の焦点は 1 つだけ。
- HTML の実装:repeating-linear-gradient で目盛りを描く(短い目盛り 2px/14px、長い目盛り 2px/70px の 2 層)、mask-image で両端をフェード。ゼブラは repeating-linear-gradient 135deg。ファインダーの区画はグラデーションのプレースホルダー + 「写真の位置」。黄色は 3 か所を超えないこと。
- 書体:JetBrains Mono(数字と目盛り)+ Noto Sans JP(ラベル)
- 見本:assets/style-specimens/app/05-pro-camera.jpg

#### 中性派

**アウトドアの地形のツール Topo Outdoor（Gaia GPS / AllTrails 式の等高線と軌跡）** `中性·再現90%`
- 参考:Gaia GPS(等高線、陰影起伏の Gaia Topo の地形図で知られる)。AllTrails(ルートのページで距離、難易度、累積標高を最前面に置く)
- 向いている:ハイキング/サイクリング/トレイルのルート、アウトドアの記録、キャンプと地図のツール、「地図が主役」のモバイルの画面
- 視覚の DNA:配色は羊皮紙のベージュ #EFEBDA の地 + 等高線の茶 #C09A68(5 本ごとに太くして計曲線)+ 林地の淡い緑 #D8E4C4 + 水域の淡い青 #BFDDE6、軌跡は高対比のオレンジ赤 #E4572E に白い縁取り。書体はコンデンスの数字(大きな読み取り値)+ 日本語のサンセリフ。レイアウトは地図が全面に広がり、下部の白いパネルに距離/累積標高/所要時間の 3 つの大きな数字と標高の断面。リストのページは各カードに小さな等高線のサムネイル + 難易度の色の印(黄/緑/赤)。看板の要素:等高線、白い縁取り付きの軌跡の線、標高の断面の面グラフ、難易度の色の印。
- HTML の実装:SVG の path で等高線を描く(入れ子の不規則な閉じた曲線、計曲線は stroke を太く)、軌跡は 2 層の path(白い太い線にオレンジの細い線を重ねる)。展示ボードの背景も同じ等高線を続ける。等高線は不規則な曲線でなければならず、正円/楕円の同心円は一目で偽物とわかる。
- 書体:Barlow Condensed(読み取り値)+ Noto Sans JP
- 見本:assets/style-specimens/app/06-topo-outdoor.jpg

**コンテンツの滝の流れ Feed Waterfall（2 段のカードの流れ）** `中性·再現92%`
- 参考:Pinterest、口コミ・レシピ系アプリの 2 段の滝の流れ(カードを実際の比率で互い違いに並べ、画像が上、見出し 2 行、作者といいねが下、上部にチャンネルのタブ、下部のナビゲーションの中央に赤いプラス)
- 向いている:コンテンツのコミュニティ、おすすめ/攻略/お店巡りの App、EC のコンテンツの流れ、「表紙の画像 + 見出し」を判断の入口にするあらゆる製品
- 視覚の DNA:配色は白いカード #FFF + 淡い灰の地 #F5F5F7、ブランド色(見本では赤)は選択中の下線、プラスボタン、フォロー、いいねの状態にだけ。書体はシステムのサンセリフ(日本語なら Noto Sans JP)、見出しは 15px/2 行で切る。レイアウトは 2 段、段の間隔 6px、カードの角丸 10px、表紙の比率はそれぞれ違い(約 1:1〜3:4)互い違いになる。カードの下部に作者のアバター + ニックネーム + いいね数の 1 行を固定。看板の要素:互い違いの表紙の高さ、2 行の見出し、アバター + ニックネーム + いいねの行、赤いプラス。
- HTML の実装:flex の 2 段、各段は flex-direction:column、カードは flex:none、表紙は高さの違うグラデーションのプレースホルダーで「写真の位置」と記す。見出しは -webkit-line-clamp:2。アバターは頭文字の丸で、人物は描かない。
- 書体:Noto Sans JP
- 見本:assets/style-specimens/app/07-feed-waterfall.jpg

**キーボード優先のコマンドパレット Command Palette（Raycast 式）** `中性·再現90%`
- 参考:Raycast(黒に近い地 約 #07080A、1px の髪の毛のような縁 約 #242728、Inter の本文に等幅のキーキャップ。色ブロックの小さなアイコンでコマンドを示し、右側にショートカットをそろえる。影ではなく色の段階で階層を区別する)
- 向いている:開発者ツール、効率化ツール、コマンドラインの付属 App、社内の運用パネル、「検索がそのまま操作」の製品
- 視覚の DNA:配色は黒に近い #07080A のキャンバス + パネル #121315 + 選択行 #202225、コマンドのアイコンは高彩度の小さな色ブロック(赤 #FF6363、青 #52A9FF、緑 #59D499、紫 #8A63F5、黄 #FFC531)。書体は Inter の本文 + 等幅のキーキャップ/ログ。レイアウトは上部に 1 行の入力欄(カーソルは赤い縦線)、その下に「候補/コマンド」でグループ分けした 1 行のリスト、各行は小さな色ブロックのアイコン + 名前 + 灰色の副題 + 右揃えのキーキャップ。下部に操作バーを固定(「コマンドを開く ↵」「その他の操作 ⌘K」)。看板の要素:グラデーションのキーキャップ、グループの小見出し、選択行の淡い灰のハイライト、下部の操作バー。Raycast 本体はデスクトップなので、見本は「デスクトップのパネルの一部 + スマホへの適合」の形で見せる。
- HTML の実装:flex の行 + border の髪の毛のような線。キーキャップはグラデーションの背景 + より濃い border-bottom + 0 2px 0 の影。全体に大きな影は使わず、外側の暗い投影 1 回だけ。
- 書体:Inter + JetBrains Mono(キーキャップとログ)+ Noto Sans JP
- 見本:assets/style-specimens/app/08-command-palette.jpg

**健康データの色の符号化 Health Color-Code（Apple ヘルスケア / Oura 式）** `中性·再現92%`
- 参考:Apple ヘルスケア/アクティビティリング(黒地に赤、緑、青の 3 色の同心のリング、それぞれムーブ、エクササイズ、スタンドに対応)。Oura(Readiness/Sleep/Activity の 3 つの 0–100 のスコア、青は達成、黄は普通、赤は要注意)
- 向いている:健康/睡眠/運動/バイタルのデータの製品、たくさんの指標を「今日はどう?」に圧縮するダッシュボード、ウェアラブル端末の付属 App
- 視覚の DNA:配色は純黒 #000 の地 + カード #1C1C1E、状態の意味の色(青 #3498FF 最良、黄 #FFCC00 普通、赤 #FF453A 注意)、リングの色(#FA114F、#92E82A、#1EEAEF)。書体は太字の大きなスコア(76px 以上)+ 小さな灰色のラベル。レイアウトは上部に 1 つの大きなリング/大きなスコアが主役、その下にカード:構成要素の棒、睡眠のステージの柱、正常範囲の色帯の上のトレンド線。各データの横に小さな状態のカプセル(良好/やや低い/やや多い)。看板の要素:リングの進捗、状態のカプセル、「正常範囲」の半透明の色帯、色がそのまま結論。
- HTML の実装:SVG の circle + stroke-dasharray でリング(軌道は同じ色の低い明度)、棒は 2 層の div、範囲の色帯は半透明の rect。状態のカプセル = 半透明の地 + 同じ色の文字。1 画面の中で状態の色とリングの色を分けて使い、虹の塊に混ぜないこと。
- 書体:Inter + Noto Sans JP
- 見本:assets/style-specimens/app/09-health-color-code.jpg

#### 静か派

**ネイティブの磨き込み Native Polish（Things 3 式、Cultured Code）** `静か·再現95%`
- 参考:Things 3(Cultured Code、ドイツ・シュトゥットガルト。Apple Design Award を 2 度受賞。公式サイトが引用するレビューでは画面が「清潔でぱりっとした 1 枚の紙のよう」と評される。「今日」の中に「今夜」の区分があり、リストに見出しの区切りを加えられ、タスクはカードに展開し、右下にドラッグできる Magic Plus ボタン)
- 向いている:タスク/ToDo/メモ/予定などの効率化のネイティブ App、ヘビーに使う個人のツール、「長く使っても疲れない」ことを目指す製品
- 視覚の DNA:配色は純白 #FFF + 黒に近い文字 #1D1D1F + 青 #3478F6 を 1 つ(チェック、リンク、プラスボタンにだけ)、黄色の星 #F6C21B を「今日」に、灰 #8A8F9B を副次的な情報に。書体はシステムのサンセリフ、大見出しは 32px の太字で字間を詰める。レイアウトはリストが主、行の間にインデントした髪の毛のような線 1 本(チェックボックスの右側から)、グループの見出しは小さな太字 + 下線。タスクは大きな影付きの浮き上がったカードに展開し、中にメモ、チェックリスト、タグと期限。看板の要素:角丸の四角のチェックボックス、インデントした髪の毛のような線、「今夜」の月の区分、浮き上がったタスクのカード、青い丸いプラス。
- HTML の実装:純粋な CSS で再現できる。チェックボックスは border:2px + border-radius:7px、完了状態は灰色の塗り + 疑似要素のチェック。行の区切り線は :after を左にインデント。タスクのカードは 2 層の影(0 2px 6px + 0 26px 60px)。動き(展開、チェック)は静止画では見せられず、構造だけ作る。
- 書体:Inter(iOS 風はシステムのスタックに格下げしてよい)+ Noto Sans JP
- 見本:assets/style-specimens/app/10-native-polish.jpg

**優しく励ます Gentle Encouragement（Gentler Streak 式、暗い色の変種）** `静か·再現80%`
- 参考:Gentler Streak(Gentler Stories、スロベニア。2024 年の Apple Design Award「社会的インパクト」部門の受賞作。他人との比較ではなく個人の進歩を重んじ、核の視覚は「Activity Path」——その日の状態を「休息」から「活動的」までの範囲として示す。色調は柔らかな青緑)。注:公式の説明では主画面は明るく透明感があり、この項目の深夜の青の地は、その柔らかな青緑、丸み、評価しない基調の上に作った暗い色の変種
- 向いている:フィットネス/リハビリ/睡眠/マインドフルネスの App、「すぐ諦めがち」な人向けの習慣の製品、「進捗の遅れ」を罪悪感から理解へ変えたいあらゆる場面
- 視覚の DNA:配色は深夜の青のグラデーション #18213A→#202C4A、カード #26335A、強調色は柔らかなミント #9BE0CC、ラベンダー #BAC3FA、ピーチ #F4D0A8(3 つともに低い彩度のパステル)。書体は丸いサンセリフ、大見出しは「今日は……に向いています」のような提案の文で、「X% 完了」は使わない。レイアウトはすべて 28px の大きな角丸のカードを縦に積む。核のカードは丸い端のグラデーションの曲線の経路 + 白い現在地の点 1 つ。月の表示は点のカレンダーで、休息日はピーチ色、途切れない。看板の要素:丸い端の曲線の経路、パステルの状態のカプセル、点の月のカレンダー、「途切れていません、休息も計画の一部です」式のコピー。
- HTML の実装:SVG の path で経路を作る(暗い下の軌道 + 上の層のグラデーションの縁取りを stroke-dasharray で切る)、点のカレンダーは grid + border-radius:50%。鍵はコピーの語調:終始叙述と提案で、赤なし、感嘆符なし、ランキングなし。
- 書体:Nunito(丸み)+ Noto Sans JP
- 見本:assets/style-specimens/app/11-gentle-encouraging.jpg

**編集式の読書 Editorial Reader（Matter / Readwise Reader 式）** `静か·再現90%`
- 参考:Matter(New York、Valkyrie、Lyon、Literata など約 10 の読書用の書体と複数のテーマを提供。キューのホームの間隔と文字サイズは控えめ。長押しでドラッグするとハイライト)。Readwise Reader(段落をダブルクリックでハイライト、ハイライトとメモを同期)
- 向いている:あとで読む、長文の読書、メモとハイライトの管理、ポッドキャスト/記事の集約、「読み終える」ことを目標にするコンテンツの製品
- 視覚の DNA:配色は暖かい紙の白 #FBF8F1 + 墨の黒 #26221C + 赭の赤 #B5532A を 1 つ(出典名、進捗バー、設定値)、ハイライトは蛍光の黄 #F4D35E。書体はセリフの本文(18px/行の高さ 1.85)、UI のラベルは小さなサンセリフ + 広い字間。レイアウトは未読のキューが純粋な文字の項目——出典/所要時間、セリフの見出し、2 行の要約、細い進捗線 1 本、サムネイルは置かない。読書のページは狭い段の中央の本文、文字を選ぶと暗い小さなツールバーが浮かぶ(ハイライト/メモ/コピー)。ハイライトは単独で拡大してメモ付きのカードにできる。看板の要素:セリフの見出し、蛍光ペンの下線式のハイライト、暗い選択のツールバー、細い進捗線。
- HTML の実装:mark に linear-gradient(transparent 12%, 黄 12%, 黄 92%, transparent 92%) で蛍光ペンを模し、単純な背景色より手で引いたように見える。ツールバーは white-space:nowrap で日本語が縦に折り返すのを防ぐ。日本語のセリフは Noto Serif JP。
- 書体:Literata + Noto Serif JP(本文)、Inter(ラベル)
- 見本:assets/style-specimens/app/12-editorial-reader.jpg

---

## ⚠️ AI 画像生成専用のスタイル(ユーザーに画像生成の能力があると確認したときだけ勧める、default では選べない)

以下のスタイルの魂は**動的に生成する視覚 / 3D / 粒子 / 映画級の光と影 / 手描きのイラスト**にあり、画像生成なしの純粋な HTML/CSS ではひどく劣化した mock しか作れないので、**default の推奨の池から外す**。ユーザーに明確に画像生成の能力(画像生成の skill か `scripts/gen_image.py`)があるときだけ候補にする:

| スタイル | 魂 | なぜ HTML では作れないか |
|------|------|------------------|
| Active Theory(WebGL の粒子) | 3D の粒子システム/リアルタイムレンダリング | 純粋な CSS では不可能 |
| Field.io(ジェネラティブアート) | アルゴリズムで生成する図形 | 静的な SVG では硬直した簡略版しか作れない |
| Resn(イラストのインタラクション) | キャラクターのイラスト + ゲーミフィケーション | 手描きの素材に依存 |
| Zach Lieberman(リアルタイム生成) | creative coding の筆致 | リアルタイムの生成に依存 |
| Raven Kwok(フラクタルのパラメータ) | 再帰的なフラクタル | CSS では複雑さが出せない |
| Ash Thorp(映画の光と影) | 映画級のボリュームライト/コンセプトアート | CSS の光と影は劣化版 |
| Territory Studio(FUI のホログラム) | SF のホログラムの画面 | 大量の発光の重ねの素材に依存 |
| 水墨のにじみのデジタルアート | 水墨の有機的なにじみ | CSS のグラデーション≠水墨 |
| Sagmeister & Walsh(色の爆発) | 手作りの実物 + 実験的な組版 | 対比色の骨格は作れる(Web の「メンフィス」と PPT の「単色の対比色ポスター」に統合済み)、手作りの質感は作れない |

> これらは「良くない」のではなく「媒体が違う」——本来の媒体は AI が直接出す画像で、ブラウザの DOM ではない。

---

## 既定の美的な禁止区域(ユーザーは自分のブランドで override できる)

- ❌ **GitHub-dark の手抜きの解**:均一な深い青の地(#0D1117)+ 汎用のシアン/紫のネオンの glow——禁じるのはこのありふれた組み合わせだけで、「暗い色は一律禁止」ではない
- ✅ **禁止区域ではない**:映画級のドラマチックな光と影、暖色のサイバー(Ash Thorp のオレンジ/シアン)、運動の詩学の暗い場面の物語——作者の意図のある暗い色は残す(このライブラリの「Linear の暗い発光」「黒地の数字の劇場」「CS50 のキャンディの舞台」はどれも正当な暗い色)
- ❌ 過激な紫のグラデーションの万能公式、絵文字をアイコンに、角丸のカード + 左の色付きの border の accent(ブランド自体が使う場合を除く)
- ❌ 表紙の画像に個人の署名/透かしを入れる

---

## 画像生成の能力があるときのプロンプトの心得(Mood, Not Layout)

> AI 画像生成の経路を通るときだけ当てはまる。HTML の経路では上の各スタイルの「HTML の実装」に従ってそのままコードを書く。

短いプロンプト > 長いプロンプト。雰囲気と内容を描くほうが、30 行のレイアウトの細部を積むより効く。

| 多様性を殺す書き方 | 創造性を引き出す書き方 |
|----------------|----------------|
| 色の比率を指定する(60%/25%/15%) | 雰囲気を描く("warm like Sunday morning") |
| レイアウトの位置を規定する | 具体的な美学を引く("Pentagram editorial feel") |
| 視覚の要素をすべて列挙する | 見る人が何を感じるべきかを描く |

AI 画像生成の出どころと呼び出し方 → `references/materials.md`。

---

**バージョン**:v3.2(2026-06 に HTML ネイティブのライブラリに再構成。2026-08 にインフォグラフィックの区分を補い 40 → 60 種に。2026-10 に App の区分を追加し、すべてに見本を付けた。nop-design で東アジア向けの区分と地域 SNS 向けの区分を外した)
**適用範囲**:Web/PPT/PDF/インフォグラフィック/表紙/App などすべての視覚デザインの default の HTML の経路
