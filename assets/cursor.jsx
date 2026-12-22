/**
 * Cursor — 製品 UI デモ用のカーソルのコンポーネント集
 *
 * browser_window.jsx / macos_window.jsx と組み合わせて使う。レシピとパラメータの出典は
 * references/ui-demo-animation.md 8 つの型の④（軌跡のアルゴリズム：animation-best-practices §3.5、
 * ripple のパラメータ：ショット作法·type-and-filter + 分離のレシピ、seek の安全規則：gsap-recipes §6）。
 *
 * フレームの決定性：ファイル全体で Math.random / Date.now を禁止し、ランダム感はすべて mulberry32 のシードから導く。
 * 同じフレームは何度 seek しても画面が完全に一致する。
 *
 * ── 使い方 A · Stage の時計（animations.jsx）─────────────────────────
 *
 *   const { Stage, Sprite } = window.Animations;
 *   const { CursorSprite, ClickRipple, HoverHighlight } = window;
 *
 *   <Stage duration={8}>
 *     <Sprite start={1} end={2.2}>   {/* カーソルが弧を描いてボタンへ、終盤で手ぶれが収まる *\/}
 *       <CursorSprite points={[[220, 480], [860, 300]]} seed={7} clickAt={0.96} />
 *     </Sprite>
 *     <Sprite start={2.1} end={3.0}> {/* クリックの波紋：二重の輪を分離 *\/}
 *       <ClickRipple x={860} y={300} color="#D97757" duration={0.9} />
 *     </Sprite>
 *   </Stage>
 *
 *   hover の連動ハイライト（時間駆動の当たり判定で、イベント駆動ではない）：
 *     const sampler = window.CursorKit.buildCursorSampler(points, { seed: 7 });
 *     const hovered = window.CursorKit.hoverIndexAt(sampler, easedU, [
 *       { id: 'save', rect: { x: 820, y: 270, w: 96, h: 44 } },
 *     ]);
 *     <HoverHighlight rect={{...}} intensity={hovered === 'save' ? 1 : 0} />
 *
 *   ドラッグ：カーソルに dragRange={[0.2, 0.8]} を渡す（区間内でつかむ手の形 + わずかに縮小に切り替え）、
 *   ドラッグされる要素は同じ sampler でサンプルしてつかんだ点のずれを引いて動かすので、カーソルと要素は常に同期する。
 *
 * ── 使い方 B · GSAP timeline（HyperFrames でのレンダリング）───────────────────
 *
 *   const K = window.CursorKit;
 *   const sampler = K.buildCursorSampler([[220, 480], [860, 300]], { seed: 7 });
 *   K.attachCursorTween(tl, '#cursor', sampler, { duration: 1.1, position: 's1+=0.5' });
 *   K.attachClickTween(tl, '#cursor', { position: '>' });
 *   K.attachRippleTween(tl, '#rip1', '#rip2', { position: '<' });
 *   // gsap-recipes §6.3 の先頭フレームの保険を忘れずに：timeline を登録したあと手動で初期の set を 1 回補う
 *
 * カーソルの形：arrow（macOS の矢印、既定）/ hand（クリックできる手の形）/ grab（ドラッグ中）/ text（I-beam）
 */

/* ══════════════ ツールの層（純粋関数、2 つの駆動方式で共用）══════════════ */

function mulberry32(seed) {
  return function () {
    seed |= 0; seed = (seed + 0x6d2b79f5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

const CursorEasing = {
  outCubic: (t) => 1 - Math.pow(1 - t, 3),
  inOutQuad: (t) => (t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2),
  inQuad: (t) => t * t,
};

// Catmull-Rom の 1 区間の補間（p1→p2、p0/p3 は隣の制御点）
function catmullRom(p0, p1, p2, p3, t) {
  const t2 = t * t, t3 = t2 * t;
  return [
    0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t +
      (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 +
      (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3),
    0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t +
      (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 +
      (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3),
  ];
}

/**
 * buildCursorSampler(points, opts) → sample(u) → {x, y}
 *
 * - points が 2 つだけのときは中点からずれた制御点を自動で 1 つ挿入して弧にする
 *   （本物の人のマウスは直線を進まない、best-practices §3.5）。ずれの向きは seed で決まる
 * - 3 つ以上の点は Catmull-Rom でなめらかに（運鏡システムのカーソル平滑化と同じ補間）
 * - 手ぶれ：通約できない 2 つの周波数のサイン波を重ねる、振幅 ±wobble px、
 *   u→1 につれて 0 に収束（目標に近づくと人の手は安定する）
 */
function buildCursorSampler(points, opts) {
  const o = Object.assign({ seed: 7, wobble: 2, arc: 0.18 }, opts);
  const rand = mulberry32(o.seed);
  const ph1 = rand() * 6.283, ph2 = rand() * 6.283;
  const side = rand() < 0.5 ? -1 : 1;

  let pts = points.map((p) => [p[0], p[1]]);
  if (pts.length === 2) {
    const [a, b] = pts;
    const dx = b[0] - a[0], dy = b[1] - a[1];
    const mid = [a[0] + dx * 0.5 - dy * o.arc * side, a[1] + dy * 0.5 + dx * o.arc * side];
    pts = [a, mid, b];
  }
  // 先頭と末尾に仮想の点を補い、Catmull-Rom が全行程をカバーするようにする
  const ext = [pts[0], ...pts, pts[pts.length - 1]];
  const segs = pts.length - 1;

  return function sample(u) {
    const uu = Math.max(0, Math.min(1, u));
    const f = uu * segs;
    const i = Math.min(segs - 1, Math.floor(f));
    const lt = f - i;
    const [x0, y0] = catmullRom(ext[i], ext[i + 1], ext[i + 2], ext[i + 3], lt);
    const damp = o.wobble * (1 - uu);            // 目標に近づくと収束
    return {
      x: x0 + Math.sin(uu * 47.13 + ph1) * damp, // 47.13 / 33.7 は通約できない
      y: y0 + Math.sin(uu * 33.7 + ph2) * damp,
    };
  };
}

// hover の当たり判定：時間駆動の決定的な hit test（イベントリスナーではない）
function hoverIndexAt(sampler, u, targets, pad) {
  const p = sampler(u);
  const m = pad || 0;
  for (const t of targets) {
    const r = t.rect;
    if (p.x >= r.x - m && p.x <= r.x + r.w + m && p.y >= r.y - m && p.y <= r.y + r.h + m) return t.id;
  }
  return null;
}

/**
 * rippleRingState(tSec, opts) → { scale, opacity }
 * 二重の輪の ripple の 1 つの輪の状態。広がりと消えを分離（ショット作法で実測したレシピ）：
 *   広がりは out-cubic で EXPAND フレーム（勢い）、消えは線形で FADE フレーム（一定）、FADE > EXPAND。
 * 既定は 22f/26f@30fps。詰まった場面（type-and-filter）ではそれぞれ 10f まで縮めてよい。
 */
function rippleRingState(tSec, opts) {
  const o = Object.assign({ delayF: 0, expandF: 22, fadeF: 26, r0: 14, r1: 54, fps: 30 }, opts);
  const t = tSec - o.delayF / o.fps;
  if (t < 0) return { scale: o.r0 / o.r1, opacity: 0 };
  const pe = Math.min(1, t / (o.expandF / o.fps));
  const pf = Math.min(1, t / (o.fadeF / o.fps));
  return {
    scale: (o.r0 + (o.r1 - o.r0) * CursorEasing.outCubic(pe)) / o.r1,
    opacity: 1 - pf,
  };
}

/* ══════════════ カーソルの形（SVG、黒い本体に白い縁取り、paintOrder で正確な輪郭を保つ）══════════════ */

const CURSOR_PATHS = {
  // macOS の矢印：左辺は垂直、斜辺が右の翼へ、クリックの尾付き。ホットスポットは (0,0)
  arrow: {
    viewBox: '0 0 17 22',
    d: 'M1.5 1.5 L1.5 18.6 L6.4 13.9 L9.1 20.3 L11.9 19.1 L9.2 12.8 L14.5 12.8 Z',
    hotspot: [1.5, 1.5],
  },
  // クリックできる手の形（簡略化した人差し指の手）。ホットスポットは指先
  hand: {
    viewBox: '0 0 22 24',
    d: 'M9.2 1.9 c1 0 1.5 .7 1.5 1.6 v6.1 l1 .1 v-4.4 c0-1.9 2.8-1.9 2.8 0 v4.7 l.9 .1 v-3.2 c0-1.8 2.6-1.8 2.6 0 v3.6 l.9 .2 v-1.6 c0-1.6 2.3-1.6 2.3 0 v5.6 c0 4.3-2.9 7.3-7.3 7.3 h-2.1 c-2.9 0-4.5-1.3-5.9-3.7 L3.1 13.4 c-.7-1.2 .8-2.4 1.9-1.5 l2.7 2.3 V3.5 c0-.9 .6-1.6 1.5-1.6 Z',
    hotspot: [9.9, 1.9],
  },
  // ドラッグ中（握りこぶし）：hand の指を曲げた変種
  grab: {
    viewBox: '0 0 22 22',
    d: 'M5.4 7.2 c0-1.7 2.5-1.7 2.5 0 v2.1 l.9 0 v-3.3 c0-1.8 2.7-1.8 2.7 0 v3.3 l.9 0 v-2.9 c0-1.8 2.6-1.8 2.6 0 v3 l.9 .1 v-1.7 c0-1.6 2.3-1.6 2.3 0 v5.1 c0 4.2-2.8 7-7.1 7 h-1.9 c-2.8 0-4.4-1.2-5.7-3.6 L2.5 13.1 c-.6-1.2 .8-2.3 1.8-1.4 l1.1 .9 Z',
    hotspot: [10, 8],
  },
  // テキストの I-beam。ホットスポットは中央
  text: {
    viewBox: '0 0 10 22',
    d: 'M1 1.5 h3 v0 c.4 0 .7 .2 1 .5 c.3-.3 .6-.5 1-.5 h3 v2 h-2.6 c-.2 0-.4 .2-.4 .4 v14.2 c0 .2 .2 .4 .4 .4 H9 v2 H6 c-.4 0-.7-.2-1-.5 c-.3 .3-.6 .5-1 .5 H1 v-2 h2.6 c.2 0 .4-.2 .4-.4 V3.9 c0-.2-.2-.4-.4-.4 H1 Z',
    hotspot: [5, 11],
  },
};

function CursorIcon({ variant = 'arrow', size = 22 }) {
  const s = CURSOR_PATHS[variant] || CURSOR_PATHS.arrow;
  return (
    <svg width={size} height={size * 1.25} viewBox={s.viewBox}
      style={{ display: 'block', overflow: 'visible' }}>
      <path d={s.d} fill="#111" stroke="#fff" strokeWidth="1.4"
        strokeLinejoin="round" style={{ paintOrder: 'stroke' }} />
    </svg>
  );
}

/* ══════════════ Stage の時計のコンポーネント（animations.jsx と組み合わせる）══════════════ */

/**
 * CursorSprite — <Sprite> の中に置く、経路に沿って動くカーソル
 *
 * props:
 *   points     [[x,y],...] 経路の点（舞台の座標）。2 点なら自動で弧になる
 *   seed       乱数のシード（seed を替える = 弧と手ぶれの版を替える）
 *   wobble     手ぶれの振幅 px（既定 2、best-practices §3.5 の ±2px）
 *   ease       進捗の easing、既定は inOutQuad（出だしで加速 + 到着で減速の対称な人の手の感じ）
 *   clickAt    0-1、この進捗でクリックの押し込み（scale 0.85 の dip + 跳ね返り、Anticipation）
 *   dragRange  [u0,u1]、区間内で grab の手の形 + scale 0.94 に切り替え
 *   variant    基本の形、既定は 'arrow'
 *   size       カーソルの幅 px、既定は 22
 */
function CursorSprite({
  points, seed = 7, wobble = 2, ease = CursorEasing.inOutQuad,
  clickAt = null, dragRange = null, variant = 'arrow', size = 22, style,
}) {
  const { useSprite } = window.Animations;
  const { t } = useSprite();
  const sampler = React.useMemo(
    () => buildCursorSampler(points, { seed, wobble }),
    [JSON.stringify(points), seed, wobble]
  );
  const u = ease(t);
  const p = sampler(u);

  let scale = 1;
  let shape = variant;
  if (dragRange && u >= dragRange[0] && u <= dragRange[1]) {
    shape = 'grab';
    scale = 0.94;
  }
  if (clickAt !== null) {
    const d = (u - clickAt) / 0.05;              // クリックの窓は進捗の ±5%
    if (d >= 0 && d < 1) scale *= 0.85 + 0.15 * CursorEasing.outCubic(d);      // 跳ね返り
    else if (d >= -0.6 && d < 0) scale *= 1 - 0.15 * CursorEasing.inQuad(1 + d / 0.6); // 押し込み
  }

  const hs = (CURSOR_PATHS[shape] || CURSOR_PATHS.arrow).hotspot;
  const k = size / 17;                            // 見た目のサイズを正規化
  return (
    <div style={{
      position: 'absolute', left: 0, top: 0, zIndex: 999, pointerEvents: 'none',
      transform: `translate(${p.x - hs[0] * k}px, ${p.y - hs[1] * k}px) scale(${scale})`,
      transformOrigin: `${hs[0] * k}px ${hs[1] * k}px`,
      filter: 'drop-shadow(0 1px 2px rgba(0,0,0,0.35))',
      ...style,
    }}>
      <CursorIcon variant={shape} size={size} />
    </div>
  );
}

/**
 * ClickRipple — 二重の同心の波紋（独立した <Sprite> に置き、クリックのフレームから始める）
 * 2 つの輪の開始の差は 3f。半径 14→54 / 14→78。広がりは out-cubic 22f、消えは線形 26f で分離。
 * duration = 置いた Sprite の長さ（秒）。ローカルの進捗を秒に換算し直すのに使う。
 */
function ClickRipple({ x, y, color = '#D97757', r1 = 54, r2 = 78, duration = 0.9, fps = 30 }) {
  const { useSprite } = window.Animations;
  const { t } = useSprite();
  const tSec = t * duration;
  const rings = [
    { rMax: r1, st: rippleRingState(tSec, { delayF: 0, r1, fps }) },
    { rMax: r2, st: rippleRingState(tSec, { delayF: 3, r1: r2, fps }) },
  ];
  return (
    <div style={{ position: 'absolute', left: x, top: y, zIndex: 998, pointerEvents: 'none' }}>
      {rings.map((r, i) => (
        <div key={i} style={{
          position: 'absolute',
          left: -r.rMax, top: -r.rMax, width: r.rMax * 2, height: r.rMax * 2,
          borderRadius: '50%',
          border: `3px solid ${color}`,
          boxShadow: `0 0 40px ${color}55`,
          transform: `scale(${r.st.scale})`,      // 固定サイズ + scale、幅と高さは tween しない
          opacity: r.st.opacity,
        }} />
      ))}
    </div>
  );
}

/**
 * HoverHighlight — カーソルが hover した対象の連動ハイライト
 * intensity 0→1 は呼び出し側が時間から導き（hoverIndexAt と組み合わせる）、このコンポーネントは描画だけを受け持つ：
 * hairline の縁取りが浮かび + わずかに明るく、カーソルが離れたらすぐ消える。
 */
function HoverHighlight({ rect, intensity = 0, color = '#D97757', radius = 8 }) {
  if (intensity <= 0) return null;
  return (
    <div style={{
      position: 'absolute', left: rect.x - 3, top: rect.y - 3,
      width: rect.w + 6, height: rect.h + 6,
      borderRadius: radius, pointerEvents: 'none',
      border: `1.5px solid ${color}`,
      boxShadow: `0 0 0 3px ${color}22`,
      opacity: intensity,
      backdropFilter: `brightness(${1 + 0.06 * intensity})`,
    }} />
  );
}

/* ══════════════ GSAP の駆動の層（HyperFrames のレンダリングのパイプライン）══════════════ */

/**
 * attachCursorTween — proxy tween でカーソルの DOM 要素を sampler の経路に沿って動かす
 * （gsap-recipes §3.5 をコンポーネントにまとめたもの。すべて proxy.u から導くので seek-safe）
 */
function attachCursorTween(tl, target, sampler, opts) {
  const o = Object.assign({ duration: 1.1, ease: 'power1.inOut', position: '>' }, opts);
  const proxy = { u: 0 };
  tl.to(proxy, {
    u: 1, duration: o.duration, ease: o.ease,
    onUpdate: () => {
      const p = sampler(proxy.u);
      gsap.set(target, { x: p.x, y: p.y });
    },
  }, o.position);
  return proxy;
}

/** attachClickTween — クリックの Anticipation：0.85 に押し込んでから back.out で跳ね返る */
function attachClickTween(tl, target, opts) {
  const o = Object.assign({ position: '>' }, opts);
  tl.to(target, { scale: 0.85, duration: 0.08, ease: 'power1.in' }, o.position);
  tl.to(target, { scale: 1, duration: 0.25, ease: 'back.out' }, '>');
}

/**
 * attachRippleTween — 二重の輪の ripple。ring1/ring2 は固定サイズの 2 つの輪の要素
 * （直径 = 2× 最終の半径、初期の scale = r0/r1）、tween するのは scale と opacity だけ。
 */
function attachRippleTween(tl, ring1, ring2, opts) {
  const o = Object.assign({ r0: 14, r1: 54, r2: 78, fps: 30, position: '>' }, opts);
  const F = (n) => n / o.fps;
  [[ring1, o.r1, 0], [ring2, o.r2, 3]].forEach(([el, rMax, delayF]) => {
    const at = delayF === 0 ? o.position : '<+=' + F(delayF);
    tl.fromTo(el, { scale: o.r0 / rMax, autoAlpha: 1 },
      { scale: 1, duration: F(22), ease: 'power3.out' }, at);          // 広がり：勢い
    tl.to(el, { autoAlpha: 0, duration: F(26), ease: 'none' }, '<');   // 消え：一定、分離
  });
}

/* ══════════════ エクスポート ══════════════ */

if (typeof window !== 'undefined') {
  window.CursorIcon = CursorIcon;
  window.CursorSprite = CursorSprite;
  window.ClickRipple = ClickRipple;
  window.HoverHighlight = HoverHighlight;
  window.CursorKit = {
    mulberry32,
    CursorEasing,
    buildCursorSampler,
    hoverIndexAt,
    rippleRingState,
    attachCursorTween,
    attachClickTween,
    attachRippleTween,
    CURSOR_PATHS,
  };
}
