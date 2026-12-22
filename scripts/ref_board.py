#!/usr/bin/env python3
"""参考作品をスクリーンショットして 1 枚の参考ボードにし、エージェントが手を動かす前に本当に「見た」状態にする。

「Stripe Press を参考に」と書くだけでは、モデルが作るのは Stripe Press の平均的な印象にすぎない。
スクリーンショットを目の前に置いて初めて、グリッドを測り、文字サイズを比べ、色を拾うようになる。

使い方：
  python3 scripts/ref_board.py <URL または画像> [<URL または画像> …] --out refs/board.jpg [--full]

  URL：ヘッドレスブラウザで開き、最初の画面を撮る（--full はページ全体。最大 4000px の高さ）
  画像：ローカルのパスまたは画像の URL（.jpg/.png/.webp/.gif）。そのままボードに入れる
  取得元ごとに 1 枚ずつ保存し（board-1.jpg …。全体ボードと同じ名前に番号を付けるので、自分で refs/ に入れたスクリーンショットは上書きしない）、さらに全体ボードを 1 枚まとめる。
  開けなかったもの、ほぼ単色のスクリーンショットになったもの（WebGL サイトによくある）はすべて一覧にし、途中で止めない。

画像を得たら画像を見る能力で全体ボードを開き、「何を借りるか」を具体的なルールとして書く（グリッドの段数、見出しと本文の文字サイズの比、
主色の割合、図と文の関係）。「そのスタイルを参考にした」とは書かない。
"""

import os, sys  # noqa: E401
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import argparse
import html
import sys
from pathlib import Path

IMG_EXT = ('.jpg', '.jpeg', '.png', '.webp', '.gif')


def shoot(page, src, out, full):
    if Path(src).exists():
        src = Path(src).resolve().as_uri()
    if src.lower().split('?')[0].endswith(IMG_EXT):
        page.set_viewport_size({'width': 1440, 'height': 900})
        r = page.goto(src, wait_until='load', timeout=30000)   # ブラウザが画像を直接開き、自前で <img> を 1 枚かぶせる
        if (r and not r.ok) or not page.evaluate('document.images[0] && document.images[0].naturalWidth'):
            raise RuntimeError(f'画像の読み込みに失敗（HTTP {r.status if r else "?"}）')
        page.locator('img').first.screenshot(path=str(out), type='jpeg', quality=82)
        return
    page.set_viewport_size({'width': 1440, 'height': 900})
    page.goto(src, wait_until='domcontentloaded', timeout=30000)
    try:
        page.wait_for_load_state('networkidle', timeout=8000)
    except Exception:
        pass  # 長時間接続を保つサイトは networkidle にならないが、最初の画面はたいてい揃っている
    page.wait_for_timeout(800)
    if full:
        h = min(page.evaluate('document.documentElement.scrollHeight'), 4000)
        page.set_viewport_size({'width': 1440, 'height': h})
        page.wait_for_timeout(400)
    page.screenshot(path=str(out), type='jpeg', quality=82)


def mostly_blank(path):
    """スクリーンショットがほぼ 1 色：WebGL サイトはヘッドレスブラウザでは黒くなりやすく、遅延読み込みのページは白い。

    判定基準：最も多い色と明らかに違う（輝度差 >24）ピクセルが 0.8% 未満。実測では WebGL の黒画面は約 0.4%、
    最も空っぽのミニマルデザイン（数字 1 つと細線 1 列）は約 1.5%。Pillow がないときは None を返し、判定できないことを示す。
    """
    try:
        from PIL import Image
    except ImportError:
        return None
    from collections import Counter
    px = Image.open(path).convert('L').resize((360, 225)).tobytes()
    mode = Counter(px).most_common(1)[0][0]
    return sum(1 for v in px if abs(v - mode) > 24) / len(px) < 0.008


def board(page, shots, out):
    cells = ''.join(
        f'<figure><img src="{p.resolve().as_uri()}"><figcaption>{html.escape(s)}</figcaption></figure>'
        for p, s in shots)
    page.set_viewport_size({'width': 1500, 'height': 600})
    tmp = out.parent / '.board.html'
    tmp.write_text(f'''<!doctype html><meta charset="utf-8"><style>
body{{margin:0;padding:20px;background:#ddd;font:13px/1.3 -apple-system,"Hiragino Sans","Noto Sans JP",sans-serif}}
.g{{display:grid;grid-template-columns:repeat(2,720px);gap:16px;align-items:start}}
figure{{margin:0}} img{{width:720px;display:block;max-height:1100px;object-fit:cover;object-position:top}}
figcaption{{margin-top:4px;word-break:break-all;color:#333}}</style><div class="g">{cells}</div>''', encoding='utf-8')
    page.goto(tmp.resolve().as_uri(), wait_until='load', timeout=30000)   # ローカル画像は file:// のページからしか参照できない
    page.screenshot(path=str(out), full_page=True, type='jpeg', quality=80)
    tmp.unlink()


def main(argv):
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding='utf-8')
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description='参考作品をスクリーンショットして参考ボードにする')
    ap.add_argument('sources', nargs='+')
    ap.add_argument('--out', default='refs/board.jpg')
    ap.add_argument('--full', action='store_true', help='Web ページ全体を撮る（最大 4000px）')
    a = ap.parse_args(argv)
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print('Playwright が必要：pip install playwright && python3 -m playwright install chromium')
        print('ない場合：WebSearch の画像結果を使うかユーザーにスクリーンショットを送ってもらい、refs/ に保存して画像を見る能力で直接開く。')
        return 2
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    shots, failed, unchecked = [], [], False
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch()
        except Exception as e:
            print('Chromium の起動に失敗：', str(e).splitlines()[0])
            print('インストール：python3 -m playwright install chromium')
            return 2
        page = browser.new_page()
        for i, src in enumerate(a.sources, 1):
            one = out.with_name(f'{out.stem}-{i}.jpg')
            if Path(src).exists() and Path(src).resolve() == one.resolve():
                one = out.with_name(f'{out.stem}-{i}-shot.jpg')
            try:
                shoot(page, src, one, a.full)
                blank = mostly_blank(one)
                unchecked = unchecked or blank is None
                if blank:
                    failed.append(src)
                    print('✗', src, '：スクリーンショットがほぼ単色（WebGL/3D サイトまたは遅延読み込み）。見ていないのと同じ')
                    continue
                shots.append((one, src))
                print('✓', one, '←', src)
            except Exception as e:
                failed.append(src)
                print('✗', src, '：', str(e).splitlines()[0])
        if shots:
            board(page, shots, out)
            print('参考ボード →', out)
        elif out.exists():
            out.unlink()   # 前回の古いボード。残すと今回のものと誤認される
        browser.close()
    if unchecked:
        print('\nPillow がない（pip install pillow）ので、スクリーンショットが単色かどうかを自動判定できない：1 枚ずつ開いて確かめてから使う。')
    if failed:
        print('\n開けなかった取得元（よくある原因：クローラー対策、ログインが必要、地域制限）。同じ作品の紹介ページや画像の URL に替えるか、'
              'ユーザーにスクリーンショットを送ってもらう。印象だけで見たふりをしない。')
    return 0 if shots else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
