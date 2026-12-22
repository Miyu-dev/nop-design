#!/usr/bin/env python3
"""App Store 用プロモーション画像の HTML を、そのままアップロードできる画像に切り出し、ついでに審査やサムネイルで問題になる箇所を調べる。

HTML の約束事（assets/appstore/template.html に倣って書く）：
  <section class="as-panel">               1 枚。CSS サイズは 440×956（= 1320×2868 の 3 分の 1）
  <section class="as-strip" style="--n:3">  複数枚にまたがる連続画像。幅 440×N で、N 枚に切る
文書の順に 01.png 02.png … を出力し（RGB、透明チャンネルなし）、さらに確認用の画像を 2 枚出す：
  sheet.jpg            全画像を横に並べたもの。リズムをひと目で見る
  search-preview.jpg   最初の 3 枚を検索結果での大きさに縮めたもの——ユーザーはたいていこれしか見ない

次の点を調べる（事実だけを報告し、直すかどうかはあなたが決める）：
  ✗ 10 枚を超える：App Store は端末の種類ごとに最大 10 枚
  ✗ 文字が画面外に出ている：切れてしまう文字
  ✗ 文字が継ぎ目をまたぐ：連続画像で 1 行の文字が 2 枚の継ぎ目をまたぎ、1 枚ずつ見ると切れている
  ! この 1 枚の最大の文字が小さすぎる：検索結果の大きさに縮めると読めない（既定では 40px 未満で報告）
  ! この 1 枚に文字がない：意図的なら気にしなくてよい（全面の作品、全面の画面）
  ✗ がなくても納品できるとは限らない。sheet.jpg と search-preview.jpg も 1 枚ずつ見ること。

使い方：
  python3 scripts/appstore_render.py プロモーション画像.html --out appstore-out/ [--size 1320x2868] [--min-headline 40]
  --size は各画像のピクセルサイズ。iPad 13 インチは 2064x2752 にし、テンプレートの --w / --h を 1032 / 1376 に変える。
終了コード：✗ があれば 1。
"""

import argparse
import os
import sys
from _ready import wait_ready, NOT_READY, use_vendor
import tempfile
from pathlib import Path

PROBE = r'''() => {
  const out = [];
  document.querySelectorAll('.as-panel, .as-strip').forEach(sec => {
    window.scrollTo(0, 0);
    const sr = sec.getBoundingClientRect();
    const n = sec.classList.contains('as-strip') ? Math.max(1, Math.round(parseFloat(getComputedStyle(sec).getPropertyValue('--n')) || 1)) : 1;
    const pw = sr.width / n, items = [];
    const walk = document.createTreeWalker(sec, NodeFilter.SHOW_TEXT);
    let node;
    while ((node = walk.nextNode())) {
      const t = node.textContent.replace(/\s+/g, ' ').trim();
      if (!t) continue;
      const el = node.parentElement, cs = getComputedStyle(el);
      if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity < 0.05) continue;
      const range = document.createRange(); range.selectNodeContents(node);
      for (const r of range.getClientRects()) {
        if (r.width < 2 || r.height < 2) continue;
        items.push({t: t.slice(0, 18), size: parseFloat(cs.fontSize), ui: !!el.closest('[data-ui]'),
                    x0: r.left - sr.left, x1: r.right - sr.left, y0: r.top - sr.top, y1: r.bottom - sr.top});
      }
    }
    out.push({n, w: sr.width, h: sr.height, pw, items});
  });
  return out;
}'''


def check(sec, min_headline):
    """[(レベル, 何枚目(0 から), 説明)] を返す。画面内の文字（data-ui の中）は見出しに数えず、端末の枠や画面の端で切れてもよい。"""
    found = []
    cap = [i for i in sec['items'] if not i['ui']]
    for i in cap:
        if i['x0'] < -1 or i['x1'] > sec['w'] + 1 or i['y0'] < -1 or i['y1'] > sec['h'] + 1:
            found.append(('✗', min(sec['n'] - 1, max(0, int(i['x0'] // sec['pw']))), f'文字が画面外に出ている：「{i["t"]}」'))
        elif sec['n'] > 1 and int((i['x0'] + 1) // sec['pw']) != int((i['x1'] - 1) // sec['pw']):
            found.append(('✗', int((i['x0'] + 1) // sec['pw']), f'文字が継ぎ目をまたぐ：「{i["t"]}」'))
    for k in range(sec['n']):
        mine = [i['size'] for i in cap if k * sec['pw'] <= (i['x0'] + i['x1']) / 2 < (k + 1) * sec['pw']]
        if not mine:
            found.append(('!', k, 'この 1 枚に文字がない'))
        elif max(mine) < min_headline:
            found.append(('!', k, f'この 1 枚の最大の文字が {max(mine):.0f}px しかなく、検索結果の大きさでは読めない'))
    return found


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('file')
    ap.add_argument('--out', default='appstore-out', help='出力ディレクトリ')
    ap.add_argument('--size', default='1320x2868', help='各画像のピクセルサイズ')
    ap.add_argument('--min-headline', type=float, default=40, help='各画像の最大の文字の下限（CSS px、幅 440 のキャンバス基準）')
    a = ap.parse_args(argv)
    try:
        from playwright.sync_api import sync_playwright
        from PIL import Image
    except ImportError:
        print('Playwright と Pillow が必要：pip install playwright pillow && python3 -m playwright install chromium')
        return 2
    W, H = (int(v) for v in a.size.lower().split('x'))
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    src = Path(a.file).resolve()
    made, bad = [], 0
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch()
        except Exception as e:
            print(f'Chromium の起動に失敗：{str(e).splitlines()[0]}\nインストール：python3 -m playwright install chromium')
            return 2
        probe = browser.new_page()
        use_vendor(probe)
        probe.goto(src.as_uri(), wait_until='load')
        first = probe.locator('.as-panel, .as-strip').first
        if first.count() == 0:
            print(f'✗ {src.name}：.as-panel / .as-strip がない')
            return 1
        box = first.bounding_box()
        n0 = probe.evaluate(PROBE)[0]['n']
        scale = W / (box['width'] / n0)
        probe.close()
        page = browser.new_page(device_scale_factor=scale)
        use_vendor(page)
        try:
            page.goto(src.as_uri(), wait_until='networkidle', timeout=30000)
        except Exception:
            print(f'  ! {src.name}：30 秒以内にネットワーク資源を読み込めなかった（たいていは外部フォント）。システムフォントで代用して出力を続ける')
        page.evaluate('document.fonts.ready')
        page.wait_for_timeout(400)
        if not wait_ready(page):
            print(f'  ! {src.name}：' + NOT_READY.format(s=15))
        report = page.evaluate(PROBE)
        secs = page.locator('.as-panel, .as-strip')
        for si in range(secs.count()):
            fd, tmp = tempfile.mkstemp(suffix='.png', prefix='as-')
            os.close(fd)
            secs.nth(si).screenshot(path=tmp)
            im = Image.open(tmp).convert('RGB')   # 透明チャンネルを除く：App Store はアルファ付きの画像を受け付けない
            os.unlink(tmp)
            n = report[si]['n']
            base = len(made)
            for k in range(n):
                piece = im.crop((round(k * im.width / n), 0, round((k + 1) * im.width / n), im.height))
                if piece.size != (W, H):
                    piece = piece.resize((W, H), Image.LANCZOS)
                path = out / f'{len(made) + 1:02d}.png'
                piece.save(path)
                made.append(path)
            for level, k, msg in check(report[si], a.min_headline):
                print(f'{level} {base + k + 1} 枚目：{msg}')
                bad += level == '✗'
        browser.close()
    if len(made) > 10:
        print(f'✗ 合計 {len(made)} 枚：App Store は端末の種類ごとに最大 10 枚')
        bad += 1
    th = 560
    tiles = [Image.open(m).resize((round(W * th / H), th)) for m in made]
    sheet = Image.new('RGB', (sum(t.width for t in tiles) + 10 * (len(tiles) - 1), th), '#d9d9d6')
    x = 0
    for t in tiles:
        sheet.paste(t, (x, 0))
        x += t.width + 10
    sheet.save(out / 'sheet.jpg', quality=88)
    # 検索結果：幅 390pt のスマートフォンで 1 行に 3 枚、1 枚あたり約 112pt 幅
    sw = 112 * 2
    sh = round(sw * H / W)
    prev = Image.new('RGB', (390 * 2, sh + 96), 'white')
    for k, m in enumerate(made[:3]):
        prev.paste(Image.open(m).resize((sw, sh), Image.LANCZOS), (32 + k * (sw + 16), 48))
    prev.save(out / 'search-preview.jpg', quality=90)
    print(f'{"✗ 問題あり" if bad else "✓"} {len(made)} 枚 {W}×{H} → {out}/。sheet.jpg を 1 枚ずつ見て、search-preview.jpg で最初の 3 枚が読めるかも見る')
    return 1 if bad else 0


if __name__ == '__main__':
    for _s in (sys.stdout, sys.stderr):   # Windows の端末（cp932）でも ✓ ✗ などの記号で落ちないように
        try:
            _s.reconfigure(encoding='utf-8', errors='replace')
        except Exception:
            pass
    sys.exit(main())
