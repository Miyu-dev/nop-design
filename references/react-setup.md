# React + Babel プロジェクトの規約

HTML+React+Babel でプロトタイプを作るときに必ず守る技術規約。守らないと壊れる。

## Pinned Script Tags（必ずこのバージョンを使う）

HTML の `<head>` にこの 3 つの script タグを置き、**固定バージョン+integrity hash** を使う：

```html
<script src="https://unpkg.com/react@18.3.1/umd/react.development.js" integrity="sha384-hD6/rw4ppMLGNu3tX5cjIb+uRZ7UkRJ6BPkLpg4hAu/6onKUg4lLsHAs9EBPT82L" crossorigin="anonymous"></script>
<script src="https://unpkg.com/react-dom@18.3.1/umd/react-dom.development.js" integrity="sha384-u6aeetuaXnQ38mYT8rp6sbXaQe3NL9t+IBXmnYxwkUI2Hw4bsp2Wvmx4yRQF1uAm" crossorigin="anonymous"></script>
<script src="https://unpkg.com/@babel/standalone@7.29.0/babel.min.js" integrity="sha384-m08KidiNqLdpJqLq95G/LEi8Qvjl/xUYll3QILypMoQ65QorJ9Lvtp2RXYGBFj1y" crossorigin="anonymous"></script>
```

`react@18` や `react@latest` のような pin していないバージョンは**使わない**——バージョンのずれやキャッシュの問題が起きる。

`integrity` を**省かない**——CDN が乗っ取られたり改ざんされたりしたときの防衛線になる。

## 渡す前に：オフラインでも開ける単一ファイルに変換する

CDN や Google Fonts はネットワークによってつながったり切れたりし、つながらなければ白画面かシステムフォントへの代替になる。その場で Babel がコンパイルすると開くのも 1〜2 秒遅くなる。**React、Babel、フォントを自分でインライン化しない**。書き終えて磨き込んだら、一度これを実行する：

```bash
python3 "$HD/scripts/offline.py" デザイン案.html            # → デザイン案.offline.html
python3 "$HD/scripts/offline.py" デザイン案.html --inline-local   # ローカルの画像まで埋め込み、1 ファイルだけを渡す
```

JSX を普通の JS に事前コンパイルし（3MB の Babel を外す）、React をスキル同梱の本番版に替え、Google Fonts はこのページで使う文字だけを埋め込み、そのうえでオフラインで開き直して元のページとスクリーンショットを比べる。ソースファイルはこれまでどおり残して編集に使う。人に見せる、送る、納品物に入れるのは `.offline.html`。

## ファイル構成

```
プロジェクト名/
├── index.html               # メインの HTML
├── components.jsx           # コンポーネントのファイル（type="text/babel" で読み込む）
├── data.js                  # データのファイル
└── styles.css               # 追加の CSS（任意）
```

HTML での読み込み方：

```html
<!-- まず React+Babel -->
<script src="https://unpkg.com/react@18.3.1/..."></script>
<script src="https://unpkg.com/react-dom@18.3.1/..."></script>
<script src="https://unpkg.com/@babel/standalone@7.29.0/..."></script>

<!-- 次にあなたのコンポーネントのファイル -->
<script type="text/babel" src="components.jsx"></script>
<script type="text/babel" src="pages.jsx"></script>

<!-- 最後にメインの入口 -->
<script type="text/babel">
  const root = ReactDOM.createRoot(document.getElementById('root'));
  root.render(<App />);
</script>
```

`type="module"` は**使わない**——Babel とぶつかる。

## 破ってはならない 3 つの決まり

### 決まり 1：styles オブジェクトには一意の名前を付ける

**誤り**（コンポーネントが複数あると必ず壊れる）：
```jsx
// components.jsx
const styles = { button: {...}, card: {...} };

// pages.jsx  ← 同じ名前で上書き！
const styles = { container: {...}, header: {...} };
```

**正しい**：コンポーネントのファイルごとに、styles に一意の接頭辞を付ける。

```jsx
// terminal.jsx
const terminalStyles = { 
  screen: {...}, 
  line: {...} 
};

// sidebar.jsx
const sidebarStyles = { 
  container: {...}, 
  item: {...} 
};
```

**またはインラインスタイルを使う**（小さなコンポーネントに推奨）：
```jsx
<div style={{ padding: 16, background: '#111' }}>...</div>
```

これは**交渉の余地がない**。`const styles = {...}` と書くたびに具体的な名前に置き換えること。さもないと複数のコンポーネントを読み込んだときに全体がエラーになる。

### 決まり 2：Scope は共有されないので、手動で export する

**重要な認識**：`<script type="text/babel">` はそれぞれ Babel が独立してコンパイルするので、互いの**scope はつながっていない**。`components.jsx` で定義した `Terminal` コンポーネントは、`pages.jsx` では**既定で undefined**。

**解決法**：各コンポーネントのファイルの末尾で、共有したいコンポーネント/ツールを `window` に export する：

```jsx
// components.jsx の末尾
function Terminal(props) { ... }
function Line(props) { ... }
const colors = { green: '#...', red: '#...' };

Object.assign(window, {
  Terminal, Line, colors,
  // 他の場所で使うものはすべてここに並べる
});
```

すると `pages.jsx` で `<Terminal />` をそのまま使える。JSX は `window.Terminal` を探しに行くから。

### 決まり 3：scrollIntoView を使わない

`scrollIntoView` は HTML のコンテナ全体を上に押し上げ、web harness のレイアウトを壊す。**決して使わない**。

代わりの方法：
```js
// コンテナ内のある位置までスクロール
container.scrollTop = targetElement.offsetTop;

// または element.scrollTo を使う
container.scrollTo({
  top: targetElement.offsetTop - 100,
  behavior: 'smooth'
});
```

## Claude API を呼ぶ（HTML 内で）

一部のネイティブな design-agent 環境（Claude.ai Artifacts など）には設定不要の `window.claude.complete` があるが、大半のエージェント環境（Claude Code / Codex / Cursor など）のローカルには**ない**。

HTML のプロトタイプで LLM を呼んでデモをしたい場合（例えばチャットのインターフェースを作る）、選択肢は 2 つ：

### 選択肢 A：本当には呼ばず、mock を使う

デモの場面に推奨。あらかじめ決めた response を返す偽の helper を書く：
```jsx
window.claude = {
  async complete(prompt) {
    await new Promise(r => setTimeout(r, 800)); // 遅延を模す
    return "これは mock の応答です。本番では実際の API に置き換えてください。";
  }
};
```

### 選択肢 B：本当に Anthropic API を呼ぶ（非推奨。ローカルのデモに限る）

API key が必要で、ユーザーが HTML に自分の key を入力しないと動かない。**key を決して HTML にハードコードしない**。

⚠️ 安全の境界：この方式はローカルの `file://` で開き、使い終わったら閉じるデモにしか向かない。key は DOM/メモリに残る——
**このページをデプロイしない。key を入力したページのスクリーンショットや画面録画を広めない**。本番ではすべてローカルの proxy バックエンドで中継し、
ブラウザ側では key に触れない。既定では選択肢 A/C（key がまったく要らない）を優先する。

```html
<input id="api-key" placeholder="自分の Anthropic API key を貼り付け" />
<script>
window.claude = {
  async complete(prompt) {
    const key = document.getElementById('api-key').value;
    const res = await fetch('https://api.anthropic.com/v1/messages', {
      method: 'POST',
      headers: {
        'x-api-key': key,
        'anthropic-version': '2023-06-01',
        'content-type': 'application/json',
      },
      body: JSON.stringify({
        model: 'claude-haiku-4-5',
        max_tokens: 1024,
        messages: [{ role: 'user', content: prompt }]
      })
    });
    const data = await res.json();
    return data.content[0].text;
  }
};
</script>
```

**注意**：ブラウザから直接 Anthropic API を呼ぶと CORS の問題に当たる。ユーザーが用意したプレビュー環境が CORS の回避に対応していなければ、この道は通れない。そのときは選択肢 A の mock を使うか、proxy バックエンドが必要だとユーザーに伝える。

### 選択肢 C：エージェント側の LLM の能力で mock データを生成する

ローカルのデモ用だけなら、今のエージェントのセッションでそのエージェントの LLM の能力（またはユーザーが入れたマルチモデル系のスキル）を一時的に使って mock の応答データを先に生成し、HTML にハードコードしてしまえばよい。そうすれば HTML は実行時にどの API にも依存しない。

## 典型的な HTML の書き出しのテンプレート

このテンプレートを React のプロトタイプの骨格としてコピーする：

```html
<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Your Prototype Name</title>

  <!-- React + Babel pinned -->
  <script src="https://unpkg.com/react@18.3.1/umd/react.development.js" integrity="sha384-hD6/rw4ppMLGNu3tX5cjIb+uRZ7UkRJ6BPkLpg4hAu/6onKUg4lLsHAs9EBPT82L" crossorigin="anonymous"></script>
  <script src="https://unpkg.com/react-dom@18.3.1/umd/react-dom.development.js" integrity="sha384-u6aeetuaXnQ38mYT8rp6sbXaQe3NL9t+IBXmnYxwkUI2Hw4bsp2Wvmx4yRQF1uAm" crossorigin="anonymous"></script>
  <script src="https://unpkg.com/@babel/standalone@7.29.0/babel.min.js" integrity="sha384-m08KidiNqLdpJqLq95G/LEi8Qvjl/xUYll3QILypMoQ65QorJ9Lvtp2RXYGBFj1y" crossorigin="anonymous"></script>

  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    html, body { height: 100%; width: 100%; }
    body { 
      font-family: -apple-system, 'SF Pro Text', sans-serif;
      background: #FAFAFA;
      color: #1A1A1A;
    }
    #root { min-height: 100vh; }
  </style>
</head>
<body>
  <div id="root"></div>

  <!-- あなたのコンポーネントのファイル -->
  <script type="text/babel" src="components.jsx"></script>

  <!-- メインの入口 -->
  <script type="text/babel">
    const { useState, useEffect } = React;

    function App() {
      return (
        <div style={{padding: 40}}>
          <h1>Hello</h1>
        </div>
      );
    }

    const root = ReactDOM.createRoot(document.getElementById('root'));
    root.render(<App />);
  </script>
</body>
</html>
```

## よくあるエラーと対処

**`styles is not defined` または `Cannot read property 'button' of undefined`**
→ あるファイルで `const styles` を定義し、別のファイルがそれを上書きした。それぞれ具体的な名前に変える。

**`Terminal is not defined`**
→ ファイルをまたいで参照したが scope がつながっていない。Terminal を定義したファイルの末尾に `Object.assign(window, {Terminal})` を加える。

**ページ全体が白画面で、コンソールにエラーがない**
→ たいていは JSX の構文エラーなのに Babel がコンソールに出していない。`babel.min.js` を一時的に非圧縮版の `babel.js` に替えると、エラーメッセージがはっきりする。

**ReactDOM.createRoot is not a function**
→ バージョンが違う。react-dom@18.3.1 を使っているか確認する（17 などではなく）。

**`Objects are not valid as a React child`**
→ JSX/文字列ではなくオブジェクトをレンダリングした。たいていは `{someObj.name}` と書くべきところを `{someObj}` と書いている。

## 大きなプロジェクトのファイルの分け方

**1000 行を超える単一ファイル**は保守しにくい。分け方の考え方：

```
プロジェクト/
├── index.html
├── src/
│   ├── primitives.jsx      # 基本要素：Button、Card、Badge...
│   ├── components.jsx      # 業務コンポーネント：UserCard、PostList...
│   ├── pages/
│   │   ├── home.jsx        # ホーム
│   │   ├── detail.jsx      # 詳細ページ
│   │   └── settings.jsx    # 設定ページ
│   ├── router.jsx          # 簡単なルーティング（React state で切り替え）
│   └── app.jsx             # 入口のコンポーネント
└── data.js                 # mock data
```

HTML では順に読み込む：
```html
<script type="text/babel" src="src/primitives.jsx"></script>
<script type="text/babel" src="src/components.jsx"></script>
<script type="text/babel" src="src/pages/home.jsx"></script>
<script type="text/babel" src="src/pages/detail.jsx"></script>
<script type="text/babel" src="src/pages/settings.jsx"></script>
<script type="text/babel" src="src/router.jsx"></script>
<script type="text/babel" src="src/app.jsx"></script>
```

**各ファイルの末尾**で `Object.assign(window, {...})` を使い、共有したいものを export すること。
