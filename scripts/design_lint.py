#!/usr/bin/env python3
"""
design_lint.py — 事実だけを測るデザイン診断と「外観の指紋」：三方向性が似通っていないか、最近のプロジェクトと被っていないか。

良し悪しは判定しない（好みはユーザーが決める）。確かめられることだけに答える：
  赤信号  画像切れ、読めないほど小さい文字、コントラスト不足、コンソールエラー——納品前に必ず直す
  黄信号  テンプレ装飾：全大文字の小ラベル、「A · B · C」、末尾の矢印、1 語だけ色を変える……つい出る小技。直すコストはほぼゼロ
  参考    外観ファミリー：温かい紙＋セリフ、暗い地＋一点アクセント、細線の新聞、カードキット。ファミリー自体は問題ではなく、良いデザインもよくここにある。
          3 案が同じファミリーに入ったとき、または外観台帳の最近のプロジェクトと被ったときだけ変える
  指紋    背景色、主要パレット、書体、レイアウトの骨格——compare と ledger が使う

使い方：
  python3 scripts/design_lint.py check a.html [b.html …] [--min-body 14] [--viewport 1440x900] [--json]
  python3 scripts/design_lint.py compare dir-1.html dir-2.html dir-3.html     三方向性がただの色替えになっていないか
  python3 scripts/design_lint.py ledger [--last 8]                           最近納品したものの見た目
  python3 scripts/design_lint.py ledger add final.html --project 名前 [--note "…"]
  python3 scripts/design_lint.py ledger check dir-1.html dir-2.html …        新しい方向性が最近のプロジェクトと被っていないか

外観台帳は ~/.nop-design/ledger.jsonl（NOP_DESIGN_HOME で変更可）。このマシンにだけあり、スキルと一緒には配布されない。
依存：pip install playwright pillow && playwright install chromium
"""

from _ready import wait_ready, NOT_READY, use_vendor
import argparse
import glob
import io
import json
import math
import os
import sys
from datetime import date
from pathlib import Path

# 2026 年の AI 生成ページに共通する特徴。出典：Anthropic 公式の frontend-design スキル（2026）
# https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md
CREAM = (0xF4, 0xF1, 0xEA)
CLAY = (0xD9, 0x77, 0x57)

COLLECT_JS = r"""
() => {
  const cv = document.createElement('canvas'); cv.width = cv.height = 1;
  const cx = cv.getContext('2d', { willReadFrequently: true });
  const cache = {};
  // どんな CSS カラー（oklch / color-mix を含む）も [r,g,b,a] に。1 ピクセル描いて読み戻す。自前では解析しない
  const rgba = (s) => {
    if (!s || s === 'transparent') return [0, 0, 0, 0];
    if (cache[s]) return cache[s];
    cx.clearRect(0, 0, 1, 1); cx.fillStyle = '#000'; cx.fillStyle = s; cx.fillRect(0, 0, 1, 1);
    const d = cx.getImageData(0, 0, 1, 1).data;
    // alpha は「4 番目の成分」か「/ の後ろ」にしかない：rgb(187,187,187) の最後の数は alpha ではない
    let a = 1; const inner = (/\(([^)]*)\)/.exec(s) || [])[1] || '';
    const parts = inner.split(/[\s,/]+/).filter(Boolean);
    const raw = inner.includes('/') ? parts[parts.length - 1] : (/^(rgba|hsla)\(/.test(s) && parts.length === 4 ? parts[3] : null);
    if (raw) a = raw.endsWith('%') ? parseFloat(raw) / 100 : parseFloat(raw);
    return (cache[s] = [d[0], d[1], d[2], a]);
  };
  const lum = ([r, g, b]) => { const f = (c) => { c /= 255; return c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4; }; return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
  const contrast = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  const opaqueBg = (e) => {   // [r,g,b,1]、null（画像／グラデーション／canvas で計算不能）、undefined（透明。さらに親を見る）を返す
    if (/^(IMG|VIDEO|CANVAS|PICTURE|IFRAME)$/.test(e.tagName) || e instanceof SVGElement) return null;
    const cs = getComputedStyle(e);
    if (cs.backgroundImage && cs.backgroundImage !== 'none') return null;
    const c = rgba(cs.backgroundColor); return c[3] > 0.9 ? c : undefined;
  };
  const bgOf = (el) => {
    const own = opaqueBg(el); if (own !== undefined) return own;   // ボタンやタグ自身の背景色を先に見る
    const r = el.getBoundingClientRect(); const x = r.left + r.width / 2, y = r.top + r.height / 2;
    if (x >= 0 && y >= 0 && x < innerWidth && y < innerHeight) {
      for (const e of document.elementsFromPoint(x, y)) {
        if (e === el || el.contains(e)) continue;
        const b = opaqueBg(e); if (b !== undefined) return b;
      }
      return [255, 255, 255, 1];
    }
    for (let e = el.parentElement; e && e.nodeType === 1; e = e.parentElement) { const b = opaqueBg(e); if (b !== undefined) return b; }
    return [255, 255, 255, 1];
  };
  const opacityOf = (el) => { let o = 1; for (let e = el; e && e.nodeType === 1; e = e.parentElement) o *= parseFloat(getComputedStyle(e).opacity); return o; };
  // SVG 内の文字はレンダリング後の大きさで数える（viewBox で拡大縮小される）
  // SVG 内の文字は viewBox の倍率を掛けたものが描かれた大きさ。ただし外側の CSS transform（展示ボードで 0.8 倍に縮めたスマホなど）は除く。
  // HTML の文字もこの層は数えないので、両者の基準をそろえる
  const scaleOf = (el) => {
    if (!(el instanceof SVGElement) || !el.getScreenCTM) return 1;
    const m = el.getScreenCTM(); if (!m) return 1;
    const root = el.ownerSVGElement ? (function r(n) { return n.ownerSVGElement ? r(n.ownerSVGElement) : n; })(el) : el;
    const css = root.clientWidth ? root.getBoundingClientRect().width / root.clientWidth : 1;
    return (Math.hypot(m.a, m.b) || 1) / (css || 1);
  };
  const CAPTION = 'figcaption, footer, small, caption, aside, sup, sub, [class*=caption], [class*=credit], [class*=footnote], [class*=meta]';
  const visible = (el) => { const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none' && parseFloat(cs.opacity) > 0.05; };
  const ownText = (el) => Array.from(el.childNodes).filter((n) => n.nodeType === 3).map((n) => n.textContent).join('').trim();
  const fam = (s) => (s || '').split(',')[0].replace(/["']/g, '').trim();

  const out = { small: [], lowContrast: [], eyebrows: [], dots: 0, emDashLabels: 0, arrows: 0, numbered: [],
                accentWord: [], cardKit: 0, hairlines: 0, radiusZero: 0, radiusTotal: 0, monoSmall: 0,
                broken: [], fonts: {}, display: null, body: null, headlineSerif: false, textColors: {}, bg: null,
                bodySmall: [], relImgs: [], textTotal: 0, devices: [] };

  const all = Array.from(document.body ? document.body.querySelectorAll('*') : []);
  const cardSig = {};
  let displayEl = null, maxFs = 0;   // 見出し書体 = ページで最も大きい文字が使っている書体
  for (const el of all) {
    if (!visible(el)) continue;
    if (el.closest('[data-lint-skip]')) continue;   // 端末の外枠、LINE のヘッダー、ネイティブの tabBar のようなデザイン対象外のもの
    const cs = getComputedStyle(el);
    const t = ownText(el);
    const fs = parseFloat(cs.fontSize) * scaleOf(el);
    if (t.length > 1) {
      out.textTotal += t.length;
      if (fs > maxFs) { maxFs = fs; displayEl = el; }
      const f = fam(cs.fontFamily); out.fonts[f] = (out.fonts[f] || 0) + t.length;
      const col = rgba(cs.color); const key = col.slice(0, 3).join(',');
      out.textColors[key] = (out.textColors[key] || 0) + t.length * fs;
      if (fs < (window.__MIN_LABEL || 12)) out.small.push({ text: t.slice(0, 30), px: Math.round(fs) });
      // 本文らしい文字：28 字を超える段落で、キャプションやフッターでなければ本文の下限で数える（p、li、div を問わない）
      if (t.length >= 28 && !el.closest(CAPTION) && fs < (window.__MIN_BODY || 14)) out.bodySmall.push({ text: t.slice(0, 30), px: Math.round(fs) });
      const bg = bgOf(el);
      if (bg) { const a = col[3] * opacityOf(el);   // 半透明の文字は背景色と合成してからコントラストを計算する
        const fg = [0, 1, 2].map((i) => col[i] * a + bg[i] * (1 - a));
        const c = contrast(fg, bg); const large = fs >= 24 || (fs >= 18.66 && parseInt(cs.fontWeight) >= 700);
        if (c < (large ? 3 : 4.5)) out.lowContrast.push({ text: t.slice(0, 30), ratio: Math.round(c * 100) / 100, px: fs }); }
      const latin = t.replace(/[^A-Za-z]/g, '');
      const caps = cs.textTransform === 'uppercase' || (latin.length >= 3 && latin === latin.toUpperCase());
      const ls = cs.letterSpacing === 'normal' ? 0 : parseFloat(cs.letterSpacing) / fs;
      if (caps && latin.length >= 2 && ls >= 0.06 && fs <= 15) out.eyebrows.push(t.slice(0, 30));
      if (/\s·\s/.test(t)) out.dots += (t.match(/\s·\s/g) || []).length;
      if (/^[A-Z][A-Z\s]{1,20}\s—\s\S/.test(t)) out.emDashLabels++;
      if (/→\s*$/.test(t) && (el.closest('a,button') || cs.cursor === 'pointer')) out.arrows++;
      if (/^0\d([\s./—-]|$)/.test(t) && t.length <= 6) out.numbered.push(t);
      if (/mono/i.test(cs.fontFamily) && fs <= 14) out.monoSmall++;
    }
    // カードキット：同じ角丸＋同じ影が繰り返し現れる
    const r = el.getBoundingClientRect();
    // スマホ本体は数えない：展示ボードにスマホが 4 台並ぶと同じ角丸と影が 4 回出るが、それは端末でありカードではない
    const device = r.width >= 160 && r.height / r.width >= 1.7 && r.height / r.width <= 2.4 && parseFloat(cs.borderRadius) >= 24;
    if (device && !out.devices.some((d) => d.el.contains(el))) out.devices.push({ el, x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height });
    if (cs.boxShadow !== 'none' && parseFloat(cs.borderRadius) > 0 && !device) {
      const sig = cs.borderRadius + '|' + cs.boxShadow; cardSig[sig] = (cardSig[sig] || 0) + 1;
    }
    if (r.width > 200 && ['Top', 'Bottom', 'Left', 'Right'].some((s) => cs['border' + s + 'Style'] !== 'none' && parseFloat(cs['border' + s + 'Width']) > 0 && parseFloat(cs['border' + s + 'Width']) <= 1)) out.hairlines++;
    if (r.width > 120 && r.height > 60 && (cs.backgroundColor !== 'rgba(0, 0, 0, 0)' || cs.borderStyle !== 'none')) {
      out.radiusTotal++; if (parseFloat(cs.borderRadius) === 0) out.radiusZero++;
    }
  }
  out.cardKit = Math.max(0, ...Object.values(cardSig));
  out.devices = out.devices.map(({ x, y, w, h }) => ({ x: Math.round(x), y: Math.round(y), w: Math.round(w), h: Math.round(h) }));

  // 見出しで 1 語だけ色やイタリックを変える
  for (const h of document.querySelectorAll('h1, h2')) {
    if (!visible(h)) continue;
    const hs = getComputedStyle(h); const total = h.textContent.trim().length;
    for (const c of h.querySelectorAll('em, i, span, strong, b, mark')) {
      const cs = getComputedStyle(c); const n = c.textContent.trim().length;
      if (n > 0 && n <= total * 0.4 && (cs.color !== hs.color || cs.fontStyle !== hs.fontStyle || cs.fontFamily !== hs.fontFamily)) { out.accentWord.push(h.textContent.trim().slice(0, 40)); break; }
    }
  }
  const h = displayEl;
  if (h) { const cs = getComputedStyle(h); out.display = fam(cs.fontFamily);
    // 実際に使われる最初の書体だけを見る：「Inter, sans-serif」の sans-serif を serif と取り違えない
    const first = cs.fontFamily.split(',').map((x) => x.replace(/["']/g, '').trim()).find((x) => document.fonts.check(`16px "${x}"`) || /^(serif|sans-serif|monospace)$/.test(x)) || out.display;
    out.headlineSerif = !/sans/i.test(first) && /(^serif$|garamond|newsreader|serif|caslon|playfair|fraunces|cormorant|tiempos|lora|baskerville|didot|bodoni|georgia|times|songti|mincho|\u660e\u671d)/i.test(first); }
  const p = Array.from(document.querySelectorAll('p, li')).find((e) => visible(e) && e.textContent.trim().length > 20);
  if (p) { const cs = getComputedStyle(p); out.body = fam(cs.fontFamily); out.bodyPx = parseFloat(cs.fontSize); }
  for (const img of document.images) {
    const src = img.getAttribute('src') || '';
    if (img.complete && img.naturalWidth === 0 && visible(img)) out.broken.push(src.slice(0, 80) || '(src なし)');
    else if (src && !/^(data:|https?:|blob:)/.test(src)) out.relImgs.push(src.slice(0, 60));
  }
  out.bg = rgba(getComputedStyle(document.body).backgroundColor)[3] > 0.5 ? rgba(getComputedStyle(document.body).backgroundColor) : rgba(getComputedStyle(document.documentElement).backgroundColor);
  // App Store のプロモ画像：ページのグレー地はプレビュー用の余白で、見た目は数枚の画像で判断する。背景色は 1 枚目から、見出し書体は 1 枚目の最大の文字から取る
  const panels = [...document.querySelectorAll('.as-panel,.as-strip')];
  if (panels.length) {
    out.panels = Math.min(panels.length, 3);
    const pb = rgba(getComputedStyle(panels[0]).backgroundColor); if (pb[3] > 0.5) out.bg = pb;
    let top = null, px = 0;
    for (const el of panels[0].querySelectorAll('*')) {
      if (el.closest('[data-ui]') || ![...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim())) continue;
      const f = parseFloat(getComputedStyle(el).fontSize); if (f > px) { px = f; top = el; }
    }
    if (top) { const cs = getComputedStyle(top); const first = fam(cs.fontFamily); out.display = first;
      out.headlineSerif = !/sans/i.test(first) && /(^serif$|garamond|newsreader|serif|caslon|playfair|fraunces|cormorant|tiempos|lora|baskerville|didot|bodoni|georgia|times|songti|mincho|\u660e\u671d)/i.test(first); }
  }
  return out;
}
"""


# ---------- 色 ----------

def _lin(c):
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def oklab(rgb):
    r, g, b = (_lin(x) for x in rgb[:3])
    l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    s = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    return (0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s,
            1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s,
            0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s)


def dist(a, b):
    return math.dist(oklab(a), oklab(b))


def lch(rgb):
    L, a, b = oklab(rgb)
    return L, math.hypot(a, b), (math.degrees(math.atan2(b, a)) + 360) % 360


def hexs(rgb):
    return '#%02X%02X%02X' % tuple(int(x) for x in rgb[:3])


def bg_class(rgb):
    L, C, H = lch(rgb)
    if L > 0.9:
        if C < 0.003:
            return '明・ニュートラル白'
        return '明・暖かい紙' if 40 <= H <= 110 else '明・有彩色'
    if L < 0.28:
        return '暗・ほぼ黒' if C < 0.03 else '暗・有彩色'
    if L < 0.42 and C > 0.025:   # 深緑、紺、ワインレッドのような暗い地：ほぼ黒より少し明るく彩度も低いが、一目で暗い有彩色
        return '暗・有彩色'
    return '中明度・有彩色' if C > 0.04 else '中明度・グレー'


def palette(png_bytes, n=6):
    from PIL import Image
    im = Image.open(io.BytesIO(png_bytes)).convert('RGB')
    im.thumbnail((240, 240))
    q = im.quantize(colors=n, method=Image.Quantize.MEDIANCUT)
    pal = q.getpalette()
    counts = sorted(q.getcolors(), reverse=True)
    total = sum(c for c, _ in counts)
    return [{'hex': hexs(pal[i * 3:i * 3 + 3]), 'rgb': pal[i * 3:i * 3 + 3], 'share': round(c / total, 3)} for c, i in counts]


def layout_vector(png_bytes, w=32, h=20):
    """レイアウトの骨格：色を捨てて明暗の構造だけを残し、標準化する——色だけ替えて骨格を替えていない 2 案は強く相関する。"""
    from PIL import Image, ImageFilter
    im = Image.open(io.BytesIO(png_bytes)).convert('L').filter(ImageFilter.FIND_EDGES).resize((w, h), Image.BILINEAR)
    v = list(im.tobytes())
    mu = sum(v) / len(v)
    sd = math.sqrt(sum((x - mu) ** 2 for x in v) / len(v)) or 1
    return [round((x - mu) / sd, 3) for x in v]


def corr(a, b):
    return sum(x * y for x, y in zip(a, b)) / len(a)


def palette_distance(p, q):
    """2 つのパレットの平均最近距離（面積で重み付け、対称）。0.06 未満ならほぼ同じ配色。"""
    def one(x, y):
        return sum(c['share'] * min(dist(c['rgb'], d['rgb']) for d in y) for c in x) / (sum(c['share'] for c in x) or 1)
    return round((one(p, q) + one(q, p)) / 2, 3)


# ---------- 収集 ----------

def expand(paths):
    """ワイルドカードを自分で展開する：PowerShell や引用符付きの引数では展開されない。"""
    out = []
    for p in paths:
        hits = sorted(glob.glob(p)) if any(c in p for c in '*?[') else [p]
        out += hits or [p]
    return out


def panels_shot(page, n):
    """App Store のプロモ画像：先頭 n 枚（検索結果で一目で見える分）をそれぞれ切り出して横に並べ、プレビューページのグレーの縁は含めない。"""
    from PIL import Image
    ims = [Image.open(io.BytesIO(el.screenshot())).convert('RGB') for el in page.query_selector_all('.as-panel,.as-strip')[:n]]
    h = min(im.height for im in ims)
    ims = [im.resize((max(1, round(im.width * h / im.height)), h)) for im in ims]
    out = Image.new('RGB', (sum(im.width for im in ims), h))
    x = 0
    for im in ims:
        out.paste(im, (x, 0))
        x += im.width
    buf = io.BytesIO()
    out.save(buf, 'PNG')
    return buf.getvalue()


def collect(paths, viewport=(1440, 900), min_body=14, min_label=12):
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print('診断をスキップ：Python 版 playwright がない。入れてから再実行：pip install playwright pillow && playwright install chromium',
              file=sys.stderr)
        sys.exit(0)
    results = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for path in expand(paths):
            page = browser.new_page(viewport={'width': viewport[0], 'height': viewport[1]})
            use_vendor(page)
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)[:160]))
            page.on('console', lambda m: errors.append(m.text[:160]) if m.type == 'error' else None)
            page.add_init_script(f'window.__MIN_BODY = {min_body}; window.__MIN_LABEL = {min_label};')
            try:
                page.goto(Path(path).resolve().as_uri(), wait_until='domcontentloaded', timeout=20000)
                try:   # 外部のフォント／CDN につながらなくても全体を止めない。最大 8 秒だけ待つ
                    page.wait_for_load_state('load', timeout=8000)
                except Exception:
                    errors.append('ページの load がタイムアウト（たいてい外部フォントか CDN につながらない）。読み込めた分で診断する')
                try:
                    page.evaluate('document.fonts.ready')
                except Exception:
                    pass
                page.wait_for_timeout(800)
                if not wait_ready(page):
                    errors.append(NOT_READY.format(s=15) + '。以下のパレットと骨格は白紙のページから測った可能性がある')
                facts = page.evaluate(COLLECT_JS)
                shot = panels_shot(page, facts['panels']) if facts.get('panels') else page.screenshot()
                facts['palette'] = palette(shot)
                if facts['palette'] and facts['palette'][0]['share'] > 0.97:
                    errors.append('スクリーンショットがほぼ単色：ページがまだ描画されていない可能性。パレットの比較は無効なので、まずページを開いて確認する')
                    facts['blank'] = True
                facts['layout'] = layout_vector(shot)
            except Exception as e:
                facts = {'fatal': str(e).split('\n')[0][:200]}
            facts['errors'] = errors
            facts['path'] = str(Path(path).resolve())
            results.append(facts)
            page.close()
        browser.close()
    return results


def fingerprint(f):
    """この案の見た目を一文で表し、比較できる数値を添える。"""
    bg = f['bg'] if f['bg'] and f['bg'][3] > 0.5 else f['palette'][0]['rgb']
    accents = [c for c in f['palette'] if lch(c['rgb'])[1] > 0.06 and c['share'] > 0.004][:2]
    serif = 'セリフ見出し' if f['headlineSerif'] else 'サンセリフ見出し'
    desc = f'{bg_class(bg)}の地 {hexs(bg)}、{serif}（{f["display"] or "?"}）、本文 {f["body"] or "?"}'
    if accents:
        desc += '、主色 ' + '/'.join(c['hex'] for c in accents)
    return {'bg': hexs(bg), 'bg_class': bg_class(bg), 'display': f['display'], 'body': f['body'],
            'serif': f['headlineSerif'], 'palette': f['palette'], 'layout': f['layout'], 'desc': desc}


def judge(f):
    red, yellow = [], []
    if f.get('fatal'):
        return [f'開けない：{f["fatal"]}'], []
    if not f['textTotal']:
        yellow.append('ページに検出できる文字がない（すべて画像／canvas？）——以下の結論はスクリーンショットのパレットだけに基づく')
    if f['broken']:
        red.append(f'画像切れ {len(f["broken"])} 枚：{f["broken"][:3]}')
    if f['errors']:
        red.append(f'コンソールエラー {len(f["errors"])} 件：{f["errors"][:2]}')
    if f['bodySmall']:
        red.append(f'本文の文字サイズが下限未満 {len(f["bodySmall"])} か所、例 {f["bodySmall"][:2]}')
    if len(f['small']) >= 3:
        red.append(f'ラベルの下限未満の文字 {len(f["small"])} か所、例 {[(s["text"], s["px"]) for s in f["small"][:3]]}')
    if f['relImgs']:
        yellow.append(f'相対パスの画像 {len(f["relImgs"])} 枚（{f["relImgs"][:2]}）：ダブルクリックで開く単一ファイル納品では、フォルダを移すと全部切れる。base64 で埋め込む')
    if f['lowContrast']:
        red.append(f'コントラスト不足 {len(f["lowContrast"])} か所、例 {f["lowContrast"][:3]}')

    chrome = []
    if len(f['eyebrows']) >= 3:
        chrome.append(f'全大文字で字間を広げた小ラベル {len(f["eyebrows"])} 個（{f["eyebrows"][:3]}）')
    if f['dots'] >= 2:
        chrome.append(f'「A · B · C」の中黒つなぎ {f["dots"]} か所')
    if f['emDashLabels']:
        chrome.append(f'「WORD — 断片」のラベル {f["emDashLabels"]} か所')
    if f['arrows'] >= 2:
        chrome.append(f'リンク／ボタン末尾の「→」{f["arrows"]} か所')
    if f['monoSmall'] >= 4:
        chrome.append(f'等幅の小さなラベル {f["monoSmall"]} か所')
    if chrome:
        yellow.append('テンプレ装飾：' + '；'.join(chrome))
    if f['accentWord']:
        yellow.append(f'見出しで 1 語だけ色／イタリックを変える {len(f["accentWord"])} か所（{f["accentWord"][:2]}）')
    if len(f['numbered']) >= 3:
        yellow.append(f'01/02/03 の番号 {len(f["numbered"])} 個——内容は本当に順序を持つか？')
    row = device_row(f.get('devices') or [])
    if row:
        yellow.append(f'展示ボード：同じ大きさのスマホ {row} 台が一列に並んでいる——ポスターではなく表に見える。主従（主画面を大きく、他をずらして配置）、'
                      '流れでつなぐ、部分の拡大に変える。references/app-prototype.md「展示ボード」参照。出発点に assets/showboard.jsx を使える。三方向性の構図もそれぞれ変える')
    if f['display'] and f['display'].lower() in ('inter', 'roboto', 'arial', 'helvetica', 'system-ui', '-apple-system'):
        yellow.append(f'見出し書体が {f["display"]}（UI 用の小さな文字の書体を display に使っている）')
    return red, yellow


def device_row(devs):
    """同じ大きさで上端がそろったスマホが 4 台以上：台数を返す。そうでなければ 0。"""
    if len(devs) < 4:
        return 0
    ws = sorted(d['w'] for d in devs)
    med = ws[len(ws) // 2]
    same = [d for d in devs if abs(d['w'] - med) <= med * 0.04]
    rows = {}
    for d in same:
        k = next((y for y in rows if abs(y - d['y']) <= 24), d['y'])
        rows.setdefault(k, []).append(d)
    best = max((len(v) for v in rows.values()), default=0)
    return best if best >= 4 and best >= len(devs) * 0.6 else 0


def families(f):
    """この案がどのよくある外観ファミリーに入るか。描写であって欠点ではない：3 案の比較と台帳の比較に使う。"""
    if f.get('fatal') or not f.get('palette'):
        return []
    out = []
    bg = f['bg'] if f['bg'] and f['bg'][3] > 0.5 else f['palette'][0]['rgb']
    cream = bg_class(bg) == '明・暖かい紙'   # 暖色の色相が必須：明るい寒色グレー（#DFEBE5 など）も数値上はクリーム色に近いが、この類ではない
    clay = any(dist(c['rgb'], CLAY) < 0.07 for c in f['palette']) or \
        any(dist([int(x) for x in k.split(',')], CLAY) < 0.07 for k in f['textColors'])
    if cream and (clay or f['headlineSerif']):
        parts = ['暖かいクリームの地'] + (['テラコッタ／素焼き色のアクセント'] if clay else []) + (['セリフの大見出し'] if f['headlineSerif'] else [])
        out.append('温かい紙＋セリフ・' + '＋'.join(parts) + '（Claude 自身の配色でもある）')
    L, C, _ = lch(bg)
    vivid = [c for c in f['palette'] if lch(c['rgb'])[1] > 0.15]
    if L < 0.2 and len(vivid) == 1:
        out.append(f'暗い地＋一点アクセント・ほぼ黒の地＋単一の鮮やかな色（{vivid[0]["hex"]}）')
    if f['hairlines'] >= 8 and f['radiusTotal'] and f['radiusZero'] / f['radiusTotal'] > 0.9:
        out.append(f'細線の新聞・1px の細線 {f["hairlines"]} か所、角丸ゼロ')
    if f['cardKit'] >= 4:
        out.append(f'カードキット・同じ角丸＋同じ影の繰り返し {f["cardKit"]} 回')
    return out


# ---------- 外観台帳 ----------

def ledger_file():
    return Path(os.environ.get('NOP_DESIGN_HOME') or Path.home() / '.nop-design') / 'ledger.jsonl'


def ledger_read(last=None):
    f = ledger_file()
    rows = [json.loads(l) for l in f.read_text(encoding='utf-8').splitlines() if l.strip()] if f.exists() else []
    return rows[-last:] if last else rows


def ledger_summary(rows):
    if not rows:
        return f'外観台帳は空（{ledger_file()}）。納品後に ledger add で記録すると、次から意識して避けられる。'
    lines = [f'最近の納品 {len(rows)} 件の見た目（新しいプロジェクトでは繰り返し出てくるものを意識して避ける）：']
    for r in rows:
        lines.append(f'  {r["date"]} {r["project"]}：{r["desc"]}' + (f'　// {r["note"]}' if r.get('note') else ''))
    n = len(rows)
    tally = {}
    for r in rows:
        for k in (r['bg_class'] + 'の地', 'セリフ見出し' if r['serif'] else 'サンセリフ見出し', '書体 ' + (r['display'] or '?')):
            tally[k] = tally.get(k, 0) + 1
    rep = [f'{k} {v}/{n}' for k, v in sorted(tally.items(), key=lambda x: -x[1]) if v >= max(2, n * 0.5)]
    if rep:
        lines.append('繰り返し出てくる：' + '、'.join(rep) + '——今回は少なくとも 1 つの方向性をここから外す')
    return '\n'.join(lines)


def accents_differ(p, q):
    """全体のパレットが近いのは、両案とも明るい地の大きな面（またはアプリの展示ボード＋黒い本体）で占められているだけのことが多い。
    そのときは彩度のある部分を見る：一方にまとまった彩色があり他方にない、または両方の彩色自体が大きく違えば、同じ配色ではない。"""
    def acc(x):
        return [c for c in x if lch(c['rgb'])[1] > 0.04 and c['share'] >= 0.02]
    ap, aq = acc(p), acc(q)
    sp, sq = sum(c['share'] for c in ap), sum(c['share'] for c in aq)
    if bool(ap) != bool(aq):
        return max(sp, sq) >= 0.08
    return bool(ap) and palette_distance(ap, aq) >= 0.08


def similar(a, b, brand=False, ignore_layout=False):
    """2 案がどこで被っているかを返す（空なら被っていない）。brand=色と書体がブランドで決まっているので骨格だけ比べる。ignore_layout=アプリの複数台並びのように骨格が本来同じになる形態。"""
    hits = []
    if a.get('blank') or b.get('blank'):
        return ['片方のスクリーンショットが白紙で比較できない（まずページが描画されるか確認する）'], 1.0, 0.0
    pd = palette_distance(a['palette'], b['palette'])
    lc = corr(a['layout'], b['layout'])
    if pd < 0.06 and not brand and not accents_differ(a['palette'], b['palette']):
        hits.append(f'パレットがほぼ同じ（距離 {pd}）')
    if lc > 0.55 and not ignore_layout:
        hits.append(f'レイアウトの骨格がよく似ている（相関 {lc:.2f}）')
    def hue(fp):
        h = fp.get('bg') or ''
        return lch(tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)))[2] if len(h) == 7 else None
    ha, hb = hue(a), hue(b)
    # 「有彩色」は大きな括り：赤い地も黄色い地も入る。有彩色の地は色相も近い（40° 以内）ときだけ同じ地とみなす
    far_hue = '有彩色' in (a['bg_class'] or '') and ha is not None and hb is not None and min(abs(ha - hb), 360 - abs(ha - hb)) > 40
    if not brand and not far_hue and a['bg_class'] == b['bg_class'] and a['serif'] == b['serif'] and (a['display'] or '').lower() == (b['display'] or '').lower():
        hits.append(f'同じ地の種類＋同じ見出し書体（{a["bg_class"]}、{a["display"]}）')
    return hits, pd, lc


# ---------- コマンド ----------

def cmd_check(a):
    res = collect(a.files, a.viewport, a.min_body, a.min_label)
    worst = 0
    out = []
    for f in res:
        red, yellow = judge(f)
        fp = fingerprint(f) if not f.get('fatal') else {'desc': '（開けない）'}
        worst = max(worst, 1 if red else 0)
        out.append({'path': f['path'], 'red': red, 'yellow': yellow, 'families': families(f), 'look': fp['desc']})
        if not a.json:
            print(f'\n■ {f["path"]}\n  見た目：{fp["desc"]}')
            for r in red:
                print(f'  🔴 {r}')
            for y in yellow:
                print(f'  🟡 {y}')
            for i in families(f):
                print(f'  ℹ️  外観ファミリー {i}')
            if not red and not yellow:
                print('  ✓ 赤信号もテンプレ装飾もない')
    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
    elif any(o['yellow'] for o in out):
        print('\n🟡 テンプレ装飾はつい出る小技：brief がそれを求めているならそのまま、そうでなければその構造（行全体の小ラベルなど）を消す。記号を替えて検出を逃れるのは直したことにならない。'
              '\nℹ️  外観ファミリーは直さなくてよい。compare / ledger check の中でだけ意味がある。')
    return worst


def cmd_compare(a):
    res = collect(a.files, a.viewport, a.min_body, a.min_label)
    failed = [f for f in res if f.get('fatal')]
    if failed:
        for f in failed:
            print(f'開けないため比較できない：{f["path"]}：{f["fatal"]}')
        return 2
    fps = [fingerprint(f) for f in res]
    names = [Path(f['path']).name for f in res]
    print('三方向性の外観：')
    for n, fp in zip(names, fps):
        print(f'  {n}：{fp["desc"]}')
    bad = 0
    for i in range(len(fps)):
        for j in range(i + 1, len(fps)):
            hits, pd, lc = similar(fps[i], fps[j], a.brand, a.ignore_layout)
            print(f'  {names[i]} ↔ {names[j]}：パレット距離 {pd}、骨格の相関 {lc:.2f}' + (f' → 被り：{"；".join(hits)}' if hits else ''))
            bad += bool(hits)
    if len(fps) >= 3 and len({fp['bg_class'] for fp in fps}) == 1 and not a.brand:
        print(f'  🟡 3 案の地が同じ種類（{fps[0]["bg_class"]}）——ユーザーには同じ雰囲気の 3 つの変種に見える')
        bad += 1
    fams = [{x.split('·')[0] for x in families(f)} for f in res]
    shared = set.intersection(*fams) if len(fams) >= 3 else set()
    if shared and not a.brand:
        print(f'  🟡 3 案が同じ外観ファミリー（{"、".join(sorted(shared))}）——1〜2 案が入るのは構わないが、3 案すべてなら同じ雰囲気の 3 変種')
        bad += 1
    print('  ✓ 3 案は十分に離れている' if not bad else '  → 被った案は方向性カードに戻ってやり直す：色ではなく、骨格か参照元を替える')
    return 1 if bad else 0


def cmd_ledger(a):
    if a.action == 'add':
        if not a.files or not a.project:
            print('使い方：design_lint.py ledger add final.html --project 名前 [--note "…"]', file=sys.stderr)
            return 2
        f = collect(a.files[:1], a.viewport, a.min_body, a.min_label)[0]
        if f.get('fatal'):
            print(f'開けないため記録しなかった：{f["fatal"]}', file=sys.stderr)
            return 2
        fp = fingerprint(f)
        p = Path(a.files[0]).resolve().parent
        if p.name == 'design-demos':
            p = p.parent
        row = {'date': date.today().isoformat(), 'project': a.project, 'project_dir': str(p), 'file': f['path'],
               'note': a.note or '', **{k: fp[k] for k in ('desc', 'bg', 'bg_class', 'display', 'body', 'serif', 'palette', 'layout')}}
        ledger_file().parent.mkdir(parents=True, exist_ok=True)
        with ledger_file().open('a', encoding='utf-8') as fh:
            fh.write(json.dumps(row, ensure_ascii=False) + '\n')
        print(f'記録した → {ledger_file()}\n  {a.project}：{fp["desc"]}')
        return 0
    rows = ledger_read(a.last)
    if a.action == 'check':
        if not rows:
            print(ledger_summary(rows))
            return 0
        collected = collect(a.files, a.viewport, a.min_body, a.min_label)
        failed = [f for f in collected if f.get('fatal')]
        if failed:
            for f in failed:
                print(f'開けないため台帳と照合できない：{f["path"]}：{f["fatal"]}')
            return 2
        res = collected
        if not res:
            print('比較できるファイルがない', file=sys.stderr)
            return 2
        bad = 0
        for f in res:
            fp = fingerprint(f)
            clash = [(r, similar(fp, r)[0]) for r in rows]
            clash = [(r, h) for r, h in clash if h]
            print(f'■ {Path(f["path"]).name}：{fp["desc"]}')
            for r, h in clash:
                print(f'  🟡 {r["date"]} {r["project"]} と被り：{"；".join(h)}')
            bad += bool(clash)
        if bad == len(res):
            print('→ すべての方向性が最近のプロジェクトと被っている：少なくとも 1 つは最近繰り返し出てくる見た目から完全に離す')
        return 1 if bad == len(res) else 0
    print(ledger_summary(rows))
    return 0


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):   # Windows の端末は既定で UTF-8 ではない。絵文字 1 つで診断を落とさない
        try:
            stream.reconfigure(encoding='utf-8', errors='replace')
        except Exception:
            pass
    p = argparse.ArgumentParser(description='事実だけを測るデザイン診断＋外観の指紋')
    sub = p.add_subparsers(dest='cmd', required=True)

    def common(sp):
        sp.add_argument('--viewport', default='1440x900', type=lambda s: tuple(int(x) for x in s.lower().split('x')))
        sp.add_argument('--min-body', type=float, default=14, help='本文の最小文字サイズ。deck は 24、スマホで見る 1080 幅の縦長画像は 36')
        sp.add_argument('--min-label', type=float, default=12, help='ラベル・注記の最小文字サイズ。deck は 16、スマホで見る 1080 幅の縦長画像は 28')
        sp.add_argument('--brand', action='store_true', help='compare：色と書体がブランドで決まっているので骨格だけ比べる')
        sp.add_argument('--ignore-layout', action='store_true', help='compare：アプリの複数台並びのように骨格が本来同じになる形態')
        sp.add_argument('--json', action='store_true')
    c = sub.add_parser('check')
    c.add_argument('files', nargs='+')
    common(c)
    c = sub.add_parser('compare')
    c.add_argument('files', nargs='+')
    common(c)
    c = sub.add_parser('ledger')
    c.add_argument('action', nargs='?', choices=['list', 'add', 'check'], default='list')
    c.add_argument('files', nargs='*')
    c.add_argument('--project')
    c.add_argument('--note')
    c.add_argument('--last', type=int, default=8)
    common(c)
    a = p.parse_args(argv)
    return {'check': cmd_check, 'compare': cmd_compare, 'ledger': cmd_ledger}[a.cmd](a)


if __name__ == '__main__':
    sys.exit(main())
