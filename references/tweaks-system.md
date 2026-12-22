# Tweaks：デザインのバリエーションをリアルタイムに調整する

Tweaks はこのスキルの中核的な機能の 1 つ——ユーザーがコードを変えずに、バリエーションの切り替えやパラメーターの調整をリアルタイムで行える。

**エージェント環境をまたいだ対応**：一部の design-agent のネイティブ環境（Claude.ai Artifacts など）は、host の postMessage で tweak の値をソースに書き戻して永続化する。このスキルは**純粋なフロントエンドの localStorage 方式**を採る——効果は同じ（再読み込みしても状態が残る）だが、永続化される場所はソースファイルではなくブラウザの localStorage。この方式はどのエージェント環境（Claude Code / Codex / Cursor など）でも動く。

## いつ Tweaks を加えるか

- ユーザーが「パラメーターを調整したい」「複数の版を切り替えたい」と明確に求めたとき
- デザインに比べるべきバリエーションが複数あるとき
- ユーザーは明言していないが、**示唆に富む tweak をいくつか加えればユーザーが可能性を見られる**と自分で判断したとき

既定の推奨：ユーザーに求められていなくても、**どのデザインにも tweak を 2〜3 個加える**（カラーテーマ/文字サイズ/レイアウトの変種）——可能性の広がりをユーザーに見せることもデザインの仕事のうち。

## 実装方法（純粋なフロントエンド版）

### 基本の構造

```jsx
const TWEAK_DEFAULTS = {
  "primaryColor": "#2F6F5E",
  "fontSize": 16,
  "density": "comfortable",
  "dark": false
};

function useTweaks() {
  const [tweaks, setTweaks] = React.useState(() => {
    try {
      const stored = localStorage.getItem('design-tweaks');
      return stored ? { ...TWEAK_DEFAULTS, ...JSON.parse(stored) } : TWEAK_DEFAULTS;
    } catch {
      return TWEAK_DEFAULTS;
    }
  });

  const update = (patch) => {
    const next = { ...tweaks, ...patch };
    setTweaks(next);
    try {
      localStorage.setItem('design-tweaks', JSON.stringify(next));
    } catch {}
  };

  const reset = () => {
    setTweaks(TWEAK_DEFAULTS);
    try {
      localStorage.removeItem('design-tweaks');
    } catch {}
  };

  return { tweaks, update, reset };
}
```

### Tweaks パネルの UI

右下に浮かぶパネル。折りたためる：

```jsx
function TweaksPanel() {
  const { tweaks, update, reset } = useTweaks();
  const [open, setOpen] = React.useState(false);

  return (
    <div style={{
      position: 'fixed',
      bottom: 20,
      right: 20,
      zIndex: 9999,
    }}>
      {open ? (
        <div style={{
          background: 'white',
          border: '1px solid #e5e5e5',
          borderRadius: 12,
          padding: 20,
          boxShadow: '0 10px 40px rgba(0,0,0,0.12)',
          width: 280,
          fontFamily: 'system-ui',
          fontSize: 13,
        }}>
          <div style={{ 
            display: 'flex', 
            justifyContent: 'space-between', 
            alignItems: 'center',
            marginBottom: 16,
          }}>
            <strong>Tweaks</strong>
            <button onClick={() => setOpen(false)} style={{
              border: 'none', background: 'none', cursor: 'pointer', fontSize: 16,
            }}>×</button>
          </div>

          {/* 色 */}
          <label style={{ display: 'block', marginBottom: 12 }}>
            <div style={{ marginBottom: 4, color: '#666' }}>主色</div>
            <input 
              type="color" 
              value={tweaks.primaryColor} 
              onChange={e => update({ primaryColor: e.target.value })}
              style={{ width: '100%', height: 32 }}
            />
          </label>

          {/* 文字サイズのスライダー */}
          <label style={{ display: 'block', marginBottom: 12 }}>
            <div style={{ marginBottom: 4, color: '#666' }}>文字サイズ ({tweaks.fontSize}px)</div>
            <input 
              type="range" 
              min={12} max={24} step={1}
              value={tweaks.fontSize}
              onChange={e => update({ fontSize: +e.target.value })}
              style={{ width: '100%' }}
            />
          </label>

          {/* 密度の選択肢 */}
          <label style={{ display: 'block', marginBottom: 12 }}>
            <div style={{ marginBottom: 4, color: '#666' }}>密度</div>
            <select 
              value={tweaks.density}
              onChange={e => update({ density: e.target.value })}
              style={{ width: '100%', padding: 6 }}
            >
              <option value="compact">詰める</option>
              <option value="comfortable">ふつう</option>
              <option value="spacious">ゆったり</option>
            </select>
          </label>

          {/* ダークモードの切り替え */}
          <label style={{ 
            display: 'flex', 
            alignItems: 'center',
            gap: 8,
            marginBottom: 16,
          }}>
            <input 
              type="checkbox" 
              checked={tweaks.dark}
              onChange={e => update({ dark: e.target.checked })}
            />
            <span>ダークモード</span>
          </label>

          <button onClick={reset} style={{
            width: '100%',
            padding: '8px 12px',
            background: '#f5f5f5',
            border: 'none',
            borderRadius: 6,
            cursor: 'pointer',
            fontSize: 12,
          }}>リセット</button>
        </div>
      ) : (
        <button 
          onClick={() => setOpen(true)}
          style={{
            background: '#1A1A1A',
            color: 'white',
            border: 'none',
            borderRadius: 999,
            padding: '10px 16px',
            fontSize: 12,
            cursor: 'pointer',
            boxShadow: '0 4px 12px rgba(0,0,0,0.15)',
          }}
        >⚙ Tweaks</button>
      )}
    </div>
  );
}
```

### Tweaks を適用する

メインのコンポーネントで Tweaks を使う：

```jsx
function App() {
  const { tweaks } = useTweaks();

  return (
    <div style={{
      '--primary': tweaks.primaryColor,
      '--font-size': `${tweaks.fontSize}px`,
      background: tweaks.dark ? '#0A0A0A' : '#FAFAFA',
      color: tweaks.dark ? '#FAFAFA' : '#1A1A1A',
    }}>
      {/* あなたの内容 */}
      <TweaksPanel />
    </div>
  );
}
```

CSS で変数を使う：

```css
button.cta {
  background: var(--primary);
  color: white;
  font-size: var(--font-size);
}
```

## 典型的な Tweak の選択肢

デザインの種類ごとに加える tweak：

### 共通
- 主色（color picker）
- 文字サイズ（slider 12-24px）
- 書体（select：display font vs body font）
- ダークモード（toggle）

### スライドの deck
- テーマ（light/dark/brand）
- 背景のスタイル（solid/gradient/image）
- 書体の対比（装飾寄り vs 抑制寄り）
- 情報の密度（minimal/standard/dense）

### 製品のプロトタイプ
- レイアウトの変種（layout A / B / C）
- インタラクションの速さ（animation speed 0.5x-2x）
- データ量（mock データの件数 5/20/100）
- 状態（empty/loading/success/error）

### アニメーション
- 速さ（0.5x-2x）
- ループ（once/loop/ping-pong）
- Easing（linear/easeOut/spring）

### Landing page
- Hero のスタイル（image/gradient/pattern/solid）
- CTA の文言（いくつかの変種）
- 構造（single column / two column / sidebar）

## Tweaks の設計原則

### 1. 意味のある選択肢にし、人を振り回さない

どの tweak も**本物のデザインの選択肢**を見せること。誰も本気で切り替えない tweak は加えない（例えば border-radius 0-50px のスライダー——動かしてみると中間の値はどれも醜い）。

良い tweak は**離散的で、考え抜かれたバリエーション**を見せる：
- 「角丸のスタイル」：角丸なし / わずかな角丸 / 大きな角丸（3 つの選択肢）
- ではなく：「角丸」：0-50px のスライダー

### 2. 少ないほど良い

1 つのデザインの Tweaks パネルの選択肢は**最大 5〜6 個**。それ以上は「設定ページ」になり、バリエーションを素早く探るという意味を失う。

### 3. 既定値が完成したデザイン

Tweaks は**おまけ**。既定値はそれ自体が完全で公開できるデザインでなければならない。ユーザーが Tweaks パネルを閉じて見るものが成果物になる。

### 4. 筋の通ったグループ分け

選択肢が多いときはグループに分けて表示する：

```
---- 見た目 ----
主色 | 文字サイズ | ダークモード

---- レイアウト ----
密度 | サイドバーの位置

---- 内容 ----
表示するデータ量 | 状態
```

## ソースレベルで永続化する host との前方互換

後でデザインをソースレベルの tweaks に対応した環境（Claude.ai Artifacts など）に載せても動くようにしたいなら、**EDITMODE のマーカーブロック**を残しておく：

```jsx
const TWEAK_DEFAULTS = /*EDITMODE-BEGIN*/{
  "primaryColor": "#2F6F5E",
  "fontSize": 16,
  "density": "comfortable",
  "dark": false
}/*EDITMODE-END*/;
```

マーカーブロックは localStorage 方式では**何の働きもしない**（ただのコメント）が、ソースへの書き戻しに対応した host では読み取られ、ソースレベルの永続化が実現する。今の環境には無害で、前方互換も保てる。

## よくある問題

**Tweaks パネルがデザインの内容を隠す**
→ 閉じられるようにする。既定では閉じて小さなボタンだけを表示し、ユーザーが押したときだけ開く。

**ユーザーが tweaks を切り替えた後、また設定し直す必要がある**
→ すでに localStorage を使っている。再読み込みで残らないなら、localStorage が使えるかを確認する（シークレットモードでは失敗するので catch が必要）。

**複数の HTML ページで tweaks を共有したい**
→ localStorage の key にプロジェクト名を付ける：`design-tweaks-[projectName]`。

**tweak 同士を連動させたい**
→ `update` にロジックを加える：

```jsx
const update = (patch) => {
  let next = { ...tweaks, ...patch };
  // 連動：dark mode を選んだら文字の配色を自動で切り替える
  if (patch.dark === true && !patch.textColor) {
    next.textColor = '#F0EEE6';
  }
  setTweaks(next);
  localStorage.setItem(...);
};
```
