#!/usr/bin/env python3
"""SNS 用の画像セット（Instagram カルーセル、X、note の見出し画像など）を HTML から書き出し、スマホで問題になる箇所を診断する。

HTML の約束（共通部品は assets/sns-kit/）：
  <section class="sns-page">                 1 枚。既定 1080×1350（--size で変更）
  <section class="sns-strip" style="--n:3">  つながった絵巻。幅 W×N を N 枚に切る
文書順に 01.png 02.png … を出力し、全体を一覧できる sheet.jpg も作る。

診断（事実だけを報告する。直すかどうかは判断する）：
  ✗ 文字サイズが下限未満：どの文字も < --min-label、2 行以上の段落は < --min-body
  ✗ 文字がページからはみ出す
  ✗ 文字が継ぎ目をまたぐ：絵巻で 1 行が 2 枚の境目にかかり、スワイプで切れる
  ✗ 文字同士が重なる
  ! 文字が隠れる：文字の左・中・右の 3 点の上に別の要素（切り抜き画像、色ブロック）がある
  ! 文字と図形が近すぎる：文字の箱が文字を含まない小さな色ブロック（グリッドのマス、点）に触れている
  意図して重ねた要素には data-overlap-ok を付ける。✗ がなくても納品可能ではない。1 枚ずつと sheet.jpg を目で見る。
  （診断メッセージは scripts/tests/test_sns_render.py が文言を確認している。変えるときは両方そろえる）

使い方：
  python3 scripts/sns_render.py 投稿.html [他.html] --out 出力/ [--jpg]
  媒体ごとの例：Instagram 4:5 は既定のまま。X 16:9 は --size 1600x900 --max-pages 4、
  note 見出し画像は --size 1280x670 --max-pages 1 --min-body 28 --min-label 22。
  ページの CSS でも :root の --W / --H を同じサイズにすること。
終了コード：✗ があれば 1。
"""

import argparse
import os
import sys
from _ready import wait_ready, NOT_READY, use_vendor
import tempfile
from pathlib import Path

W, H = 1080, 1350

PROBE = r'''([minBody, minLabel, W]) => {
  const secs = [...document.querySelectorAll('.sns-page, .sns-strip')];
  const out = [];
  secs.forEach((sec, si) => {
    window.scrollTo(0, 0);   // sr はスクロールしていない状態で取るので、そのままページ座標になる
    const sr = sec.getBoundingClientRect();
    const n = sec.classList.contains('sns-strip') ? Math.round(sr.width / W) : 1;
    const items = [];
    const walk = document.createTreeWalker(sec, NodeFilter.SHOW_TEXT);
    let node;
    while ((node = walk.nextNode())) {
      const t = node.textContent.replace(/\s+/g, ' ').trim();
      if (!t) continue;
      const el = node.parentElement, cs = getComputedStyle(el);
      if (cs.visibility === 'hidden' || cs.display === 'none' || parseFloat(cs.opacity) === 0) continue;
      const range = document.createRange(); range.selectNodeContents(node);
      const rects = [...range.getClientRects()].filter(r => r.width > 1 && r.height > 1);
      if (!rects.length) continue;
      // 文字サイズは実際の表示で数える：祖先の scale も含める
      let k = 1, p = el; while (p && p !== sec) { const tf = getComputedStyle(p).transform; if (tf && tf !== 'none') { const d = new DOMMatrix(tf); k *= Math.hypot(d.a, d.b); } p = p.parentElement; }
      const px = parseFloat(cs.fontSize) * k;
      const lines = new Set(rects.map(r => Math.round(r.top / (px * 0.6)))).size;
      items.push({ el, t: t.slice(0, 24), len: t.length, lines, px: Math.round(px * 10) / 10, ok: !!el.closest('[data-overlap-ok]'),
                   rects: rects.map(r => [r.left - sr.left, r.top - sr.top, r.right - sr.left, r.bottom - sr.top]) });
    }
    const issues = [];
    for (const it of items) {
      if (it.px < minLabel) issues.push(['✗', `文字サイズ ${it.px}px < ラベルの下限 ${minLabel}px`, it.t]);
      else if (it.lines >= 2 && it.len >= 16 && it.px < minBody) issues.push(['✗', `段落の文字サイズ ${it.px}px < 本文の下限 ${minBody}px`, it.t]);
      for (const [l, t, r, b] of it.rects) {
        if (l < -2 || t < -2 || r > sr.width + 2 || b > sr.height + 2) { issues.push(['✗', '文字がページからはみ出している', it.t]); break; }
      }
      if (n > 1) for (const [l, t, r, b] of it.rects) {
        const seam = [...Array(n - 1)].map((_, j) => (j + 1) * W).find(x => l < x - 4 && r > x + 4);
        if (seam) { issues.push(['✗', `文字が ${seam / W} 本目の継ぎ目をまたいでいる`, it.t]); break; }
      }
    }
    // 文字の箱は字面より高い（行間の上下の余白を含む）。上下を 20% ずつ縮めてから比べ、同じ段落の隣り合う 2 行を重なりと数えない
    const core = ([l, t, r, b]) => { const d = (b - t) * 0.2; return [l + 2, t + d, r - 2, b - d]; };
    const hit = (a, b) => { a = core(a); b = core(b); return a[0] < b[2] && b[0] < a[2] && a[1] < b[3] && b[1] < a[3]; };
    for (let i = 0; i < items.length; i++) for (let j = i + 1; j < items.length; j++) {
      const a = items[i], b = items[j];
      if (a.ok || b.ok || a.el.contains(b.el) || b.el.contains(a.el)) continue;  // 同じ段落の中のインライン片は数えない
      if (a.rects.some(x => b.rects.some(y => hit(x, y)))) issues.push(['✗', '文字同士が重なっている', `${a.t} ／ ${b.t}`]);
    }
    // 文字が隠れている：各行の左・中・右の 3 点までスクロールし、最上層がその文字自身かを見る
    for (const it of items) {
      if (it.ok) continue;
      let found = null;
      for (const [l, t, r, b] of it.rects) {
        const w = r - l, h = b - t, vert = h > w * 1.5;   // 縦書きの文字は長辺に沿って点を取る
        const pts = vert ? [t + w * 0.3, (t + b) / 2, b - w * 0.3].map(y => [sr.left + (l + r) / 2, sr.top + y])
                         : [l + h * 0.3, (l + r) / 2, r - h * 0.3].map(x => [sr.left + x, sr.top + (t + b) / 2]);
        for (const [cx, cy] of pts) {
          window.scrollTo(cx - innerWidth / 2, cy - innerHeight / 2);
          const px = cx - window.scrollX, py = cy - window.scrollY, hitEl = document.elementFromPoint(px, py);
          if (!hitEl || hitEl === it.el || it.el.contains(hitEl) || hitEl.contains(it.el) || hitEl.closest('[data-overlap-ok]')) continue;
          // 大きな文字は line-height:1 だと字形が箱からはみ出し、ヒットテストもそれを拾う。点が相手の箱の中になければ数えない（重なりは別のチェックで見る）
          const hb = hitEl.getBoundingClientRect();
          if (px < hb.left || px > hb.right || py < hb.top || py > hb.bottom) continue;
          found = hitEl; break;
        }
        if (found) break;
      }
      if (found) issues.push(['!', found.tagName === 'IMG' ? '文字が画像の枠の中にある（透明な縁も含む。一度目で見る）' : '文字がほかの要素に隠れている', it.t]);
    }
    // 文字と図形が近すぎる：どちらが上かに関係なく、文字の箱が文字を含まない小さな色ブロック（グリッドのマス、点、マーカー。長辺 < 120px）に触れている。
    // グリッドが 1 列に崩れたときや、グラフがはみ出したときに多い。大きな下地は文字の兄弟要素であることが多いので数えない。
    const shapes = [...sec.querySelectorAll('*')].filter(e => {
      if (e.closest('[data-overlap-ok]') || e.textContent.trim() || e.children.length || e.closest('svg')) return false;
      const q = e.getBoundingClientRect();
      if (Math.max(q.width, q.height) >= 120) return false;
      const bg = getComputedStyle(e).backgroundColor;
      return bg && !/rgba\(.*,\s*0\)$/.test(bg) && bg !== 'transparent';
    });
    window.scrollTo(0, 0);
    for (const it of items) {
      if (it.ok) continue;
      const hitShape = shapes.find(e => {
        const q = e.getBoundingClientRect(), g = [q.left - sr.left, q.top - sr.top, q.right - sr.left, q.bottom - sr.top];
        return q.width > 0 && q.height > 0 && it.rects.some(x => hit(x, g));
      });
      if (hitShape) issues.push(['!', '文字と図形が近すぎる', it.t]);
    }
    out.push({ index: si, n, w: Math.round(sr.width), h: Math.round(sr.height), issues });
  });
  return out;
}'''


def main():
    global W, H
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('files', nargs='+')
    ap.add_argument('--out', default='sns-out', help='出力ディレクトリ')
    ap.add_argument('--jpg', action='store_true', help='jpg も保存する（品質 92。アップロードが速い）')
    ap.add_argument('--min-body', type=float, default=36, help='本文の下限 px（1080 幅のキャンバス基準）')
    ap.add_argument('--min-label', type=float, default=28, help='ラベルの下限 px（1080 幅のキャンバス基準）')
    ap.add_argument('--no-check', action='store_true')
    ap.add_argument('--size', default=f'{W}x{H}', help='1 枚のピクセルサイズ 幅x高さ（既定 1080x1350、Instagram 4:5）')
    ap.add_argument('--max-pages', type=int, default=20, help='枚数の上限。超えたら警告（既定 20、Instagram のアプリ投稿）')
    a = ap.parse_args()
    try:
        W, H = (int(v) for v in a.size.lower().split('x'))
        assert W > 0 and H > 0
    except (ValueError, AssertionError):
        sys.exit(f'✗ --size は 幅x高さ で指定する。例 1080x1350（受け取った値：{a.size}）')
    try:
        from playwright.sync_api import sync_playwright
        from PIL import Image
    except ImportError:
        sys.exit('Playwright と Pillow が必要：pip install playwright pillow && python3 -m playwright install chromium')

    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    made, bad = [], 0
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch()
        except Exception as e:
            sys.exit(f'Chromium を起動できない：{str(e).splitlines()[0]}\nインストール：python3 -m playwright install chromium')
        page = browser.new_page(viewport={'width': W, 'height': H})
        use_vendor(page)
        for f in a.files:
            src = Path(f).resolve()
            try:
                page.goto(src.as_uri(), wait_until='networkidle', timeout=30000)
            except Exception:   # たいていは外部リンクのフォントが遅い回線や切断で戻らなかった。読み込めた状態で続ける
                print(f'  ! {src.name}：30 秒以内にネットワーク上の資源が読み込み終わらなかった（たいていは外部フォント）。システムフォントで代用して書き出しを続ける')
            page.evaluate('document.fonts.ready')
            page.wait_for_timeout(400)
            if not wait_ready(page):
                print(f'  ! {src.name}：' + NOT_READY.format(s=15))
            secs = page.locator('.sns-page, .sns-strip')
            if secs.count() == 0:
                print(f'✗ {src.name}：.sns-page / .sns-strip がない'); bad += 1; continue
            report = [] if a.no_check else page.evaluate(PROBE, [a.min_body, a.min_label, W])
            for i in range(secs.count()):
                fd, tmp = tempfile.mkstemp(suffix='.png', prefix='sns-strip-')   # 中間画像はシステムの一時ディレクトリに置き、プロセスごとに別にする
                os.close(fd); tmp = Path(tmp)
                secs.nth(i).screenshot(path=str(tmp))
                im = Image.open(tmp).convert('RGB')
                n = max(1, round(im.width / W))
                first = len(made) + 1
                for k in range(n):
                    piece = im.crop((k * W, 0, (k + 1) * W, H))
                    name = out / f'{len(made) + 1:02d}.png'
                    piece.save(name)
                    if a.jpg:
                        piece.save(name.with_suffix('.jpg'), quality=92)
                    made.append(name)
                tmp.unlink()
                label = f'{first:02d}' if n == 1 else f'{first:02d}–{len(made):02d}'
                for lvl, what, txt in (report[i]['issues'] if report else []):
                    print(f'  {lvl} {label}枚目  {what}：{txt}')
                    bad += lvl == '✗'
        browser.close()

    if made:
        cols, tw = 6, 300
        th = tw * H // W
        rows = (len(made) + cols - 1) // cols
        sheet = Image.new('RGB', (cols * (tw + 12) + 12, rows * (th + 12) + 12), (217, 217, 214))
        for k, f in enumerate(made):
            sheet.paste(Image.open(f).convert('RGB').resize((tw, th)), (12 + (k % cols) * (tw + 12), 12 + (k // cols) * (th + 12)))
        sheet.save(out / 'sheet.jpg', quality=85)
    print(f'{"✓" if not bad else "✗"} {len(made)} 枚 → {out}/（一覧 sheet.jpg）' + (f'、要修正 {bad} か所' if bad else ''))
    if len(made) > a.max_pages:
        print(f'  ! 枚数の上限 {a.max_pages} 枚を超えている（媒体の上限に合わせて --max-pages を指定）')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    for _s in (sys.stdout, sys.stderr):   # Windows の端末（cp932）でも ✓ ✗ などの記号で落ちないように
        try:
            _s.reconfigure(encoding='utf-8', errors='replace')
        except Exception:
            pass
    main()
