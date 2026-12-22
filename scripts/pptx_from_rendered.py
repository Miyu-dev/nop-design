#!/usr/bin/env python3
"""「書き上がったビジュアル HTML」をそのまま編集可能な PPTX に変換する。HTML に厳しい制約は課さない。

html2pptx.js との使い分け（混ぜないこと。references/editable-pptx.md 冒頭の判断表を参照）：

  html2pptx.js          HTML をまだ書いていない → 4 つの厳格な制約に沿って書く。出力のテキストボックス構造が最もきれい
  本スクリプト          HTML が書き上がっていて、見た目優先で組まれている（flex / 中央寄せ / 裸のテキスト / 背景画像）
                        → 手直しなしでそのまま変換。クライアント公式テンプレートのマスターを継承したいときもこちらしかない

4 つの制約を回避できる理由：読むのはソースではなく、**ブラウザがレンダリングした後**の
getBoundingClientRect。flex・中央寄せ・自動改行はブラウザがすべて絶対座標に計算済みなので、
「div 直下に裸のテキストがある」「flex を使っている」といった書き方はまったく問題にならない。

4 種類の要素を PowerPoint の 4 種類のオブジェクトに対応させる：
  text  → テキストボックス（<br> で段落に分け、段落ごとに 1 つ。各自の runs と行の高さを持つ）
  shape → 矩形 / 角丸矩形（カードの下地、カラーバー、区切り線、インラインの装飾ブロック）
  img   → 画像（CSS の角丸はアルファチャンネルに焼き込む）
  svg   → PNG に切り出した画像（グラフを何百個もの矩形に分解するとかえって編集できないので、画像のままが実用的）

使い方：
    python3 pptx_from_rendered.py deck.html -o deck.pptx
    python3 pptx_from_rendered.py deck.html -o deck.pptx \\
        --template クライアントテンプレート.pptx --layout "本文" --skip-class logo

依存：playwright（chromium を含む）、python-pptx、Pillow
"""
import argparse, asyncio, json, os, re, sys

from PIL import Image, ImageDraw
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Pt

EMU_PER_PT = 12700

# ─────────────────────────────────────────────────────────────
# 1. ブラウザで測る：レンダリング結果を要素リストに分解する
# ─────────────────────────────────────────────────────────────

JS = r"""
(selector) => {
  const INLINE = ['em','b','i','strong','span','small','br','sup','sub','a','code','mark'];
  const px = v => parseFloat(v) || 0;

  // ノード列を runs に分解する（同じスタイルが続く文字列ごとに 1 run）。
  //
  // ⚠️ HTML の空白の畳み込みは必ずここで行う。ソース中の改行とインデントは実際のテキストノードになり、
  // ブラウザは white-space:normal に従って畳み込む（連続空白→空白 1 つ、行頭行末は捨てる）が、
  // PPTX にはこの規則がない。そのまま持ち込むと、その \n は PowerPoint では本物の改行になり、
  // 後ろの内容が丸ごと次の行に押し出されて他の要素に重なる。
  const runsOf = (root, op) => {
    const out = [];
    let atLineStart = true, pendingSpace = false;
    const push = (node, styleEl) => {
      let t = node.textContent;
      if (!t) return;
      t = t.replace(/\s+/g, ' ');
      if (t === ' ') { if (!atLineStart) pendingSpace = true; return; }
      if (atLineStart) t = t.replace(/^ /, '');
      if (pendingSpace && !t.startsWith(' ')) t = ' ' + t;
      pendingSpace = false;
      if (!t) return;
      atLineStart = false;
      const cs = getComputedStyle(styleEl);
      // text-transform はレンダリングだけを変えて textContent は変えないので、自前で適用する。さもないと大文字のラベルがソースの大小文字に戻る
      const tt = cs.textTransform;
      if (tt === 'uppercase') t = t.toUpperCase();
      else if (tt === 'lowercase') t = t.toLowerCase();
      else if (tt === 'capitalize') t = t.replace(/(^|\s)(\S)/g, (_, a, b) => a + b.toUpperCase());
      out.push({
        t, op, fs: px(cs.fontSize), fw: cs.fontWeight, color: cs.color,
        ls: cs.letterSpacing === 'normal' ? 0 : px(cs.letterSpacing),
        italic: cs.fontStyle === 'italic',
        under: cs.textDecorationLine.includes('underline'),
      });
    };
    const walk = (node, styleEl) => {
      for (const n of node.childNodes) {
        if (n.nodeType === 3) push(n, styleEl);
        else if (n.tagName && n.tagName.toLowerCase() === 'br') {
          out.push({br: true}); atLineStart = true; pendingSpace = false;
        } else if (n.nodeType === 1) walk(n, n);
      }
    };
    walk(root, root);
    for (let i = out.length - 1; i >= 0 && !out[i].br; i--) {
      if (out[i].t) { out[i].t = out[i].t.replace(/ $/, ''); break; }
    }
    return out.filter(r => r.br || r.t);
  };

  // ノード群が占める位置と行数を測る。
  // 行数は各矩形の top の重複除去では数えられない——同じ行でフォントサイズが違う run（132px の数字の隣に
  // 62px の説明）はベースライン揃えで上端が大きくずれ、2 行と誤認される。y 区間が重なるかでクラスタリングする。
  const measure = (nodes) => {
    const rng = document.createRange();
    rng.setStartBefore(nodes[0]);
    rng.setEndAfter(nodes[nodes.length - 1]);
    const bb = rng.getBoundingClientRect();
    const rects = [...rng.getClientRects()]
                    .filter(q => q.width > 0.5 && q.height > 0.5)
                    .sort((a, b) => a.top - b.top);
    const rows = [];
    for (const q of rects) {
      const last = rows[rows.length - 1];
      if (last && q.top < last.bottom - 2) last.bottom = Math.max(last.bottom, q.bottom);
      else rows.push({top: q.top, bottom: q.bottom});
    }
    return {bb, lines: Math.max(1, rows.length)};
  };

  const pages = [...document.querySelectorAll(selector)];
  return pages.map((pg) => {
    const pb = pg.getBoundingClientRect();
    const out = [];

    // 隣接するノード群 → 1 つのテキスト要素。own=true は「ブロック子要素の間にある裸のテキスト」で、
    // 位置は文字自身のバウンディングボックスを使う。コンテナの x/w を当てると隣のアイコンに被る。
    const emitText = (el, cs, base, g, op, own) => {
      const nodes = g.filter(n => n.nodeType !== 3 || n.textContent.trim());
      if (!nodes.length) return;
      const {bb, lines} = measure(nodes);
      if (!bb.height) return;
      const tmp = document.createElement('div');
      for (const n of g) tmp.appendChild(n.cloneNode(true));
      tmp.style.cssText = 'position:absolute;visibility:hidden';
      el.appendChild(tmp);
      const rs = runsOf(tmp, op);
      tmp.remove();
      if (!rs.length) return;
      const fsMax = Math.max(px(cs.fontSize), ...rs.filter(r => !r.br).map(r => r.fs));
      out.push({
        tag: base.tag, cls: base.cls, kind: 'text',
        // x/w はコンテナのものを使う：中央寄せの段落はコンテナ幅で中央寄せの意味を保つ必要があり、
        // 段落自身の縮んだ幅を使うとフォントを替えたときに左右にずれる。
        x: own ? bb.left - pb.left : base.x, w: own ? bb.width : base.w,
        y: bb.top - pb.top, h: bb.height,
        fs: px(cs.fontSize), fsMax, fw: cs.fontWeight, color: cs.color,
        ls: cs.letterSpacing === 'normal' ? 0 : px(cs.letterSpacing),
        ta: own ? 'left' : cs.textAlign,
        lhEff: bb.height / lines, lines,
        wrap: lines > 1,
        runs: rs,
      });
    };

    // op：祖先チェーン上の opacity の累積積（CSS の opacity はサブツリー全体に効く）
    const walk = (el, parentOp = 1) => {
      const cs = getComputedStyle(el);
      const r = el.getBoundingClientRect();
      const tag = el.tagName.toLowerCase();
      const op = parentOp * (parseFloat(cs.opacity) || 0);
      if (cs.display === 'none' || cs.visibility === 'hidden' || op === 0) return;

      const cls = (typeof el.className === 'string' ? el.className : '');
      const base = {tag, cls, x: r.left - pb.left, y: r.top - pb.top, w: r.width, h: r.height};

      if (tag === 'img') {
        out.push({...base, kind: 'img', src: el.getAttribute('src'),
                  radius: px(cs.borderRadius), shadow: cs.boxShadow});
        return;
      }
      if (tag === 'svg' || tag === 'canvas') {
        const seq = [...pg.querySelectorAll(tag)].indexOf(el);
        out.push({...base, kind: 'svg', seq, tagName: tag});
        return;
      }

      const hasText = el.innerText && el.innerText.trim().length > 0;
      const onlyInline = [...el.children].every(c => INLINE.includes(c.tagName.toLowerCase()));

      const bg = cs.backgroundColor;
      const painted = (bg !== 'rgba(0, 0, 0, 0)' && bg !== 'transparent');
      const bdw = px(cs.borderTopWidth);
      if (painted || bdw > 0) {          // 背景/枠線を先に矩形として出し、文字の下に描く
        out.push({...base, kind: 'shape', bg, bdw, bdc: cs.borderTopColor, op,
                  radius: px(cs.borderRadius), shadow: cs.boxShadow, rot: 0});
      }

      if (hasText && onlyInline) {
        // <br> で段落に分け、段落ごとに別のテキストボックスにする。
        //
        // ブロックまるごと 1 つの枠にしない理由：PowerPoint の行間は段落単位だが、ビジュアル HTML はサイズの違う行を
        // 同じ div に入れることがよくある。ブロック全体に 1 つの行間を当てると、小さい行は広がり大きい行は詰まり、
        // 実測で隣り合う 2 行がそのまま重なることがある。段落ごとに実際の行の高さを使えば互いに影響しない。
        const groups = [[]];
        for (const n of el.childNodes) {
          if (n.nodeType === 1 && n.tagName.toLowerCase() === 'br') groups.push([]);
          else groups[groups.length - 1].push(n);
        }
        for (const g of groups) emitText(el, cs, base, g, op, false);

        // インラインの純粋な装飾ブロック（文字に重なる取り消し線、ハイライトバー）は文字と一緒に飲み込ませず、
        // 別の図形として出し、文字の上に描く。
        for (const c of el.children) {
          const ccs = getComputedStyle(c);
          const cbg = ccs.backgroundColor;
          if (c.textContent.trim() === '' &&
              cbg !== 'rgba(0, 0, 0, 0)' && cbg !== 'transparent') {
            const cr = c.getBoundingClientRect();
            let rot = 0;
            const m = ccs.transform.match(/matrix\(([^)]+)\)/);
            if (m) {
              const [a, b] = m[1].split(',').map(parseFloat);
              rot = Math.round(Math.atan2(b, a) * 180 / Math.PI * 10) / 10;
            }
            out.push({tag: c.tagName.toLowerCase(), cls: '', kind: 'shape',
                      x: cr.left - pb.left, y: cr.top - pb.top, w: cr.width, h: cr.height,
                      bg: cbg, bdw: px(ccs.borderTopWidth), bdc: ccs.borderTopColor,
                      radius: px(ccs.borderRadius), shadow: ccs.boxShadow, rot});
          }
        }
        return;
      }
      // 混在コンテンツ：インラインでない子要素（svg/div…）と裸のテキストが両方ある。el.children ではテキストノードが見えないので、
      // 必ず childNodes をたどる。さもないと裸のテキストが黙って捨てられる（issue #56）。
      let run = [];
      const flush = () => { emitText(el, cs, base, run, op, true); run = []; };
      for (const n of el.childNodes) {
        if (n.nodeType === 3) run.push(n);
        else if (n.nodeType === 1) { flush(); walk(n, op); }
      }
      flush();
    };

    for (const c of pg.children) walk(c);
    // ref：ブラウザ自身がレンダリングした innerText。上の抽出ロジックを一切通らないので、
    // 欠落チェックの唯一の独立した照合元になる（text-transform 適用済み）。
    // svg/canvas は丸ごと画像として切り出すので中の文字はもともとテキストボックスに入らない。照合前に隠しておく。
    const hid = [...pg.querySelectorAll('svg,canvas')].map(n => [n, n.style.display]);
    hid.forEach(([n]) => { n.style.display = 'none'; });
    const ref = pg.innerText;
    hid.forEach(([n, d]) => { n.style.display = d; });
    return {w: pb.width, h: pb.height, els: out, ref};
  });
}
"""


async def render(html, selector, asset_dir, scale):
    from playwright.async_api import async_playwright
    os.makedirs(asset_dir, exist_ok=True)
    async with async_playwright() as p:
        br = await p.chromium.launch()
        pg = await br.new_page(viewport={"width": 1920, "height": 1080},
                               device_scale_factor=scale)
        await pg.goto("file://" + os.path.abspath(html))
        await pg.wait_for_timeout(2500)
        pages = await pg.evaluate(JS, selector)
        for pi, page in enumerate(pages):          # SVG / canvas は別途 PNG に切り出す
            for e in page["els"]:
                if e["kind"] == "svg":
                    name = f"p{pi+1:02d}_{e['tagName']}{e['seq']}.png"
                    await pg.locator(selector).nth(pi).locator(e["tagName"]).nth(e["seq"]) \
                            .screenshot(path=os.path.join(asset_dir, name), omit_background=True)
                    e["file"] = os.path.join(asset_dir, name)
        await br.close()
    return pages


# ─────────────────────────────────────────────────────────────
# 2. PowerPoint のオブジェクトに変換する
# ─────────────────────────────────────────────────────────────

ALIGN = {"left": PP_ALIGN.LEFT, "center": PP_ALIGN.CENTER, "start": PP_ALIGN.LEFT,
         "right": PP_ALIGN.RIGHT, "end": PP_ALIGN.RIGHT, "justify": PP_ALIGN.JUSTIFY}


def parse_color(css):
    """'rgb(r,g,b)' / 'rgba(r,g,b,a)' → (RGBColor, alpha)。"""
    m = re.findall(r"[\d.]+", css or "")
    if len(m) < 3:
        return None, 0.0
    r, g, b = (int(float(v)) for v in m[:3])
    return RGBColor(r, g, b), (float(m[3]) if len(m) > 3 else 1.0)


def _alpha(clr_el, alpha):
    a = clr_el.makeelement(qn("a:alpha"), {})
    a.set("val", str(int(alpha * 100000)))
    clr_el.append(a)


class Builder:
    def __init__(self, cfg):
        self.cfg = cfg
        self.round_dir = os.path.join(cfg.asset_dir, "_round")

    # ── テキスト ──────────────────────────────────────────────
    def set_run_font(self, run, r):
        f = run.font
        f.size = Pt(r["fs"] * self.k)
        fw = str(r["fw"])
        f.bold = int(fw) >= 600 if fw.isdigit() else fw in ("bold", "bolder")
        f.italic = r.get("italic", False)
        f.underline = r.get("under", False)
        f.name = self.cfg.font_latin           # latin だけ設定される。和文は別途指定が必要
        col, alpha = parse_color(r["color"])
        if col:
            f.color.rgb = col
        rPr = run._r.get_or_add_rPr()
        for tag, val in (("a:ea", self.cfg.font_ea), ("a:cs", self.cfg.font_latin)):
            el = rPr.find(qn(tag))
            if el is None:
                el = rPr.makeelement(qn(tag), {})
                rPr.append(el)
            el.set("typeface", val)
        if r.get("ls"):
            rPr.set("spc", str(int(round(r["ls"] * self.k * 100))))   # 単位は 1/100 pt
        alpha *= r.get("op", 1)              # 祖先チェーンで累積した CSS opacity
        if col and alpha < 1:
            solid = rPr.find(qn("a:solidFill"))
            if solid is not None and solid.find(qn("a:srgbClr")) is not None:
                _alpha(solid.find(qn("a:srgbClr")), alpha)

    def add_text(self, slide, e):
        """1 段落 → 1 テキストボックス。

        幅には余裕を持たせる：ビジュアル HTML のこうした枠は flex で縮んで包まれていることが多く、幅が文字幅とぴったり同じ。
        PowerPoint に移るとフォントのメトリクスがわずかに違うだけで最後の 1 文字が次の行に押し出される。
        もともと 1 行の段落は自動折り返しを切り、根本から折り返しを起こさないようにする。
        """
        k = self.k
        wrap = e.get("wrap", True)
        fs = e.get("fsMax") or e["fs"]     # コンテナのフォントサイズは継承された小さい値のことが多いので、余裕は最大の文字で計算する
        pad = (fs * 0.25) if wrap else max(12.0, fs * 0.8)
        x, w = e["x"], e["w"] + pad
        ta = e.get("ta")
        if ta in ("center",):
            x -= pad / 2                   # 中央寄せの枠は両側に同じだけ広げ、視覚的な中心を動かさない
        elif ta in ("right", "end"):
            x -= pad

        box = slide.shapes.add_textbox(Pt(x * k), Pt(e["y"] * k), Pt(w * k), Pt(e["h"] * k))
        tf = box.text_frame
        tf.word_wrap = wrap
        tf.auto_size = None
        tf.vertical_anchor = MSO_ANCHOR.TOP
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

        paras = [[]]
        for r in e["runs"]:
            paras.append([]) if r.get("br") else paras[-1].append(r)
        paras = [p for p in paras if p] or [[]]

        for i, runs in enumerate(paras):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = ALIGN.get(ta, PP_ALIGN.LEFT)
            # 行間は「この段落自体が折り返している」枠にだけ設定する。1 行の段落は設定しない：測った行ボックスの高さは実際の行間より
            # 大きい（それはフォントの行ボックスで CSS の行間ではない）。それを正確な行間として使うと文字全体が下に押される。
            # 1 行のときは PowerPoint にフォントサイズなりに自然に組ませると、文字が枠の上端に沿い、位置が最も正確になる。
            if e.get("lines", 1) > 1 and e.get("lhEff"):
                p.line_spacing = Pt(e["lhEff"] * k)
            for r in runs:
                run = p.add_run()
                run.text = r["t"]
                self.set_run_font(run, r)
        return box

    # ── 図形 ──────────────────────────────────────────────
    def add_shape(self, slide, e):
        k = self.k
        rounded = e.get("radius", 0) >= 4
        shp = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE,
            Pt(e["x"] * k), Pt(e["y"] * k), Pt(e["w"] * k), Pt(e["h"] * k))
        shp.shadow.inherit = False
        op = e.get("op", 1)                # 祖先チェーンで累積した CSS opacity
        col, alpha = parse_color(e.get("bg"))
        alpha *= op
        if col and alpha > 0:
            shp.fill.solid()
            shp.fill.fore_color.rgb = col
            if alpha < 1:
                sf = shp.fill._xPr.find(qn("a:solidFill"))
                _alpha(sf.find(qn("a:srgbClr")), alpha)
        else:
            shp.fill.background()

        bcol, balpha = parse_color(e.get("bdc"))
        balpha *= op
        if e.get("bdw", 0) > 0 and bcol and balpha > 0:
            shp.line.color.rgb = bcol
            if balpha < 1:
                ln = shp.line._get_or_add_ln().find(qn("a:solidFill"))
                _alpha(ln.find(qn("a:srgbClr")), balpha)
            shp.line.width = Pt(e["bdw"] * k)
        else:
            shp.line.fill.background()

        if e.get("rot"):
            shp.rotation = -e["rot"]       # CSS は反時計回りが負、PowerPoint は時計回りが正
        if rounded and e["w"] and e["h"]:
            # PowerPoint の角丸は「短辺に対する割合」。CSS の px 半径に換算し直す
            shp.adjustments[0] = min(0.5, e["radius"] / min(e["w"], e["h"]))
        return shp

    # ── 画像 ──────────────────────────────────────────────
    def round_corners(self, path, radius_px, box_w):
        """PowerPoint の画像には角丸がないので、角丸を PNG のアルファチャンネルに焼き込む。"""
        os.makedirs(self.round_dir, exist_ok=True)
        out = os.path.join(self.round_dir, f"{abs(hash((path, radius_px, box_w))) % 10**10}.png")
        if os.path.exists(out):
            return out
        im = Image.open(path).convert("RGBA")
        scale = im.width / box_w if box_w else 1
        r = int(min(radius_px * scale, min(im.size) / 2))
        mask = Image.new("L", im.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, im.width - 1, im.height - 1],
                                               radius=r, fill=255)
        im.putalpha(mask)
        im.save(out)
        return out

    def add_img(self, slide, e):
        k = self.k
        src = e.get("file") or e["src"]
        if not src or src.startswith("data:"):
            return None
        path = src if os.path.isabs(src) else os.path.normpath(os.path.join(self.html_dir, src))
        if not os.path.exists(path):
            print(f"   ⚠️ 画像が見つからない {src}")
            return None
        if e.get("radius", 0) >= 2:
            path = self.round_corners(path, e["radius"], e["w"])
        pic = slide.shapes.add_picture(path, Pt(e["x"] * k), Pt(e["y"] * k),
                                       Pt(e["w"] * k), Pt(e["h"] * k))
        # box-shadow: rgba(...) 0 0 0 Npx はビジュアル HTML ではたいてい硬い枠線なので、画像の枠線に変換する
        m = re.match(r"rgba?\(([^)]+)\)\s+0px\s+0px\s+0px\s+([\d.]+)px", e.get("shadow") or "")
        if m:
            col, alpha = parse_color("rgba(" + m.group(1) + ")")
            if col and alpha > 0:
                pic.line.color.rgb = col
                pic.line.width = Pt(float(m.group(2)) * k)
        return pic

    # ── 組み立て ──────────────────────────────────────────────
    def run(self, pages):
        cfg = self.cfg
        self.html_dir = os.path.dirname(os.path.abspath(cfg.html))

        if cfg.template:
            prs = Presentation(cfg.template)
            strip_slides(prs)                       # テンプレート付属のサンプルスライドは削除。マスター/レイアウトは一切触らない
        else:
            prs = Presentation()
            pw, ph = pages[0]["w"], pages[0]["h"]
            prs.slide_width, prs.slide_height = Pt(pw), Pt(ph)   # 1 CSS px = 1 pt

        # HTML キャンバス幅 → スライド幅 の比率。キャンバス 1920px に 26.667in(=1920pt) を合わせるとちょうど 1.0。
        self.k = (prs.slide_width / EMU_PER_PT) / pages[0]["w"]

        if cfg.layout:
            layout = next((l for l in prs.slide_layouts if l.name == cfg.layout), None)
            if layout is None:
                names = " / ".join(l.name for l in prs.slide_layouts)
                sys.exit(f"❌ テンプレートにレイアウト「{cfg.layout}」がない。候補：{names}")
            killed = unblock_layout(layout, prs.slide_width, prs.slide_height)
        else:
            layout = prs.slide_layouts[6] if len(prs.slide_layouts) > 6 else prs.slide_layouts[0]
            killed = []

        n_text = n_shape = n_img = 0
        for page in pages:
            slide = prs.slides.add_slide(layout)
            for sh in list(slide.shapes):           # レイアウト由来の空のプレースホルダーはページに残さない
                sh._element.getparent().remove(sh._element)
            if cfg.bg:
                set_bg(slide, cfg.bg)
            for e in page["els"]:
                if cfg.skip_class and cfg.skip_class in (e.get("cls") or "").split():
                    continue
                if e["kind"] == "shape":
                    self.add_shape(slide, e); n_shape += 1
                elif e["kind"] == "text":
                    self.add_text(slide, e); n_text += 1
                else:
                    if self.add_img(slide, e) is not None:
                        n_img += 1

        prs.save(cfg.out)
        mb = os.path.getsize(cfg.out) / 1024 / 1024
        print(f"✅ {len(prs.slides)} 枚 → {os.path.basename(cfg.out)}（{mb:.1f}MB）")
        print(f"   テキストボックス {n_text} · 図形 {n_shape} · 画像 {n_img}"
              + (f" · レイアウトのマスクを除去 {killed}" if killed else ""))
        print(f"   キャンバス {prs.slide_width/914400:.3f}×{prs.slide_height/914400:.3f} inch"
              f"（倍率 {self.k:.4f}）")


# ─────────────────────────────────────────────────────────────
# 2.5 文字欠落チェック（照合元 = ブラウザがレンダリングした innerText）
# ─────────────────────────────────────────────────────────────

def _norm(t):
    # 空白をすべて除き大小文字を揃える：innerText は text-transform 適用済み、PPTX はソースの大小文字のままという事情のため
    return re.sub(r"\s+", "", t or "").lower()


def verify_text(refs, pptx_path):
    """ページごとに比較：レンダリング後の innerText（refs[i]）にあって、PPTX の i 枚目のテキストボックスにない断片。

    [[欠落した断片, ...], ...] を返す。1 ページに 1 リスト。すべて空 = 欠落なし。
    照合元は抽出ロジックから独立していなければならない——--dump-json のリストと比べると、抽出段階で落ちた文字はどちらにもなく、
    必ず見逃す。
    """
    import difflib
    prs = Presentation(pptx_path)
    res = []
    for i, ref in enumerate(refs):
        slide = prs.slides[i] if i < len(prs.slides) else None
        got = _norm("".join(sh.text_frame.text for sh in slide.shapes if sh.has_text_frame)) if slide is not None else ""
        want = _norm(ref)
        sm = difflib.SequenceMatcher(None, want, got, autojunk=False)
        res.append([want[i1:i2] for tag, i1, i2, _, _ in sm.get_opcodes()
                    if tag in ("delete", "replace")])
    return res


def report_missing(missing):
    n = sum(len(m) for m in missing)
    if not n:
        print("🔍 文字欠落チェック：レンダリング後のページの文字はすべて PPTX にある。欠落なし")
        return
    print(f"⚠️ 文字欠落チェック：ブラウザでは見えるが PPTX にない文字が {n} か所（空白を除いて比較）")
    for pi, segs in enumerate(missing):
        for sg in segs:
            print(f"   {pi+1} 枚目に欠落：{sg[:60]}{'…' if len(sg) > 60 else ''}")
    print("   （--skip-class で飛ばした要素はここに出るが想定どおり。それ以外は調査すること）")


# ─────────────────────────────────────────────────────────────
# 3. テンプレートまわりの 3 つの小手術
# ─────────────────────────────────────────────────────────────

def strip_slides(prs):
    """テンプレート付属のサンプルスライドを削除する。マスター、レイアウト、テーマ、カラーパレットは一切触らない。"""
    lst = prs.slides._sldIdLst
    for sld in list(lst):
        prs.part.drop_rel(sld.rId)
        lst.remove(sld)


def unblock_layout(layout, W, H):
    """レイアウト内の全画面を覆う単色の矩形を削除する。

    公式テンプレートの中には、レイアウトの下地と同色・同サイズの全画面矩形（冗長なマスク）を置いているものがある。
    残しておくと、その下に置いたものがすべて隠れる。削除してもレイアウトの見た目は変わらない。
    """
    killed = []
    for sp in list(layout.shapes):
        full = (sp.left == 0 and sp.top == 0 and sp.width and sp.height
                and sp.width >= W and sp.height >= H)
        if full and b"<a:solidFill>" in sp._element.xml.encode():
            sp._element.getparent().remove(sp._element)
            killed.append(sp.name)
    return killed


def set_bg(slide, rgb_hex):
    bg = slide._element.makeelement(qn("p:bg"), {})
    pr = slide._element.makeelement(qn("p:bgPr"), {})
    fill = slide._element.makeelement(qn("a:solidFill"), {})
    clr = slide._element.makeelement(qn("a:srgbClr"), {"val": rgb_hex.lstrip("#").upper()})
    fill.append(clr); pr.append(fill)
    pr.append(slide._element.makeelement(qn("a:effectLst"), {}))
    bg.append(pr)
    slide._element.find(qn("p:cSld")).insert(0, bg)


# ─────────────────────────────────────────────────────────────

def main():
    ap = argparse.ArgumentParser(description="ビジュアル HTML → 編集可能な PPTX（レンダリング後の座標を読む。HTML は変更しない）")
    ap.add_argument("html")
    ap.add_argument("-o", "--out", required=True, help="出力する .pptx")
    ap.add_argument("--selector", default=".slide, .s, section",
                    help="各ページの CSS セレクター（既定 '.slide, .s, section'）")
    ap.add_argument("--template", help="この .pptx を土台にし、マスター/レイアウト/テーマ/カラーパレットを継承する")
    ap.add_argument("--layout", help="各ページに適用するレイアウト名（--template と併用）")
    ap.add_argument("--skip-class", help="この class を持つ要素を飛ばす。例：ロゴをレイアウト側が持つなら logo")
    ap.add_argument("--font-latin", default="Segoe UI", help="欧文フォント名")
    ap.add_argument("--font-ea", default="Yu Gothic", help="和文（東アジア）フォント名。既定は Office 標準の游ゴシック")
    ap.add_argument("--bg", help="各ページの下地色。例 05070B。省略時はレイアウトの下地色")
    ap.add_argument("--asset-dir", help="SVG/角丸画像の出力先（既定は出力と同じ階層の _pptx_assets/）")
    ap.add_argument("--scale", type=int, default=3, help="SVG 切り出しの倍率（既定 3）")
    ap.add_argument("--dump-json", help="測った要素リストを書き出す。調査用")
    cfg = ap.parse_args()

    cfg.out = os.path.abspath(cfg.out)
    cfg.asset_dir = cfg.asset_dir or os.path.join(os.path.dirname(cfg.out), "_pptx_assets")
    if cfg.layout and not cfg.template:
        sys.exit("❌ --layout は --template と併用すること")

    pages = asyncio.run(render(cfg.html, cfg.selector, cfg.asset_dir, cfg.scale))
    if not pages:
        sys.exit(f"❌ セレクター '{cfg.selector}' に一致するページが 1 つもない")
    if cfg.dump_json:
        json.dump(pages, open(cfg.dump_json, "w"), ensure_ascii=False, indent=1)

    kinds = {}
    for p in pages:
        for e in p["els"]:
            kinds[e["kind"]] = kinds.get(e["kind"], 0) + 1
    print(f"📐 {len(pages)} ページを計測　{kinds}")
    Builder(cfg).run(pages)
    report_missing(verify_text([p["ref"] for p in pages], cfg.out))


if __name__ == "__main__":
    for _s in (sys.stdout, sys.stderr):   # Windows の端末（cp932）でも ✓ ✗ などの記号で落ちないように
        try:
            _s.reconfigure(encoding='utf-8', errors='replace')
        except Exception:
            pass
    main()
