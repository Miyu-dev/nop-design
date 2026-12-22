#!/usr/bin/env python3
"""App Store 上の実在アプリの公式スクリーンショットを取得して参考ボードにまとめる。手を動かす前に自分の目で見るため。

アプリのプロトタイプの「現実の参照」も、App Store 用プロモーション画像のスタイル準備も、ここから始める：
「Tiimo を参考に」と書くだけでは、それの平均的な印象しか作れない。6 枚の画像を目の前に並べて初めて、見出しの高さの割合や、
端末がどこで裁ち落としになっているか、どの 1 枚で画面が端末からはみ出しているかを測るようになる。

使い方：
  python3 scripts/appstore_shots.py 1480220328 "Not Boring Camera" --out refs/appstore [--country us] [--ipad] [--max 6]

  引数は App Store の数値 id（最も確実。references/app-paradigms.md の表にある）かアプリ名。
  アプリごとにコンタクトシート <名前>.jpg（公式スクリーンショットを掲載順に横に並べたもの）を保存し、一致した名前と開発元を表示する。

  ⚠ 名前で検索すると取り違えることがある（同名アプリ、同じ開発元の別アプリ）：表示された開発元を確かめ、違えば id に替える。
  スクリーンショットの著作権は各開発者にある：参考として見るだけにし、プロジェクトの refs/ に置く。納品物に入れたり、公開リポジトリにコミットしたりしない。

データは Apple の iTunes Search / Lookup 公開 API から取得し、ログインは不要。
"""

import argparse
import io
import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

UA = {'User-Agent': 'Mozilla/5.0 (appstore-shots)'}
API = 'https://itunes.apple.com'


def get(url, raw=False):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        body = r.read()
    return body if raw else json.loads(body)


def resolve(query, country, fetch=get):
    """id → lookup。名前 → iPhone / iPad / Mac / Apple TV のアプリを順に検索し、最初の 1 件を取る。"""
    if query.isdigit():
        hits = fetch(f'{API}/lookup?id={query}&country={country}').get('results', [])
        return hits[0] if hits else None
    for entity in ('software', 'iPadSoftware', 'macSoftware', 'tvSoftware'):
        q = urllib.parse.urlencode({'term': query, 'entity': entity, 'country': country, 'limit': 5})
        hits = fetch(f'{API}/search?{q}').get('results', [])
        if hits:
            return hits[0]
    return None


def pick(app, ipad=False):
    """どのスクリーンショット群を選ぶか：既定はスマートフォン。--ipad のとき、またはスマートフォン用がないときはタブレット、それもなければ Apple TV。"""
    order = ['ipadScreenshotUrls', 'screenshotUrls'] if ipad else ['screenshotUrls', 'ipadScreenshotUrls']
    for key in order + ['appletvScreenshotUrls']:
        if app.get(key):
            return app[key]
    return []


def bigger(url, side=1200):
    return re.sub(r'/\d+x\d+bb\.(jpg|png|webp)$', f'/{side}x{side}bb.jpg', url)


def slug(name):
    return re.sub(r'[^\w]+', '-', name, flags=re.UNICODE).strip('-')[:60] or 'app'


def sheet(images, height=1000, gap=14):
    from PIL import Image
    rs = [im.resize((max(1, round(im.width * height / im.height)), height)) for im in images]
    out = Image.new('RGB', (sum(i.width for i in rs) + gap * (len(rs) - 1), height), 'white')
    x = 0
    for im in rs:
        out.paste(im, (x, 0))
        x += im.width + gap
    return out


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding='utf-8')
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description='App Store の公式スクリーンショットを参考ボードにまとめる')
    ap.add_argument('apps', nargs='+', help='App Store の数値 id またはアプリ名')
    ap.add_argument('--out', default='refs/appstore')
    ap.add_argument('--country', default='us', help='ストアの地域。2 文字のコード。一部の地域でしか配信されていないアプリもある')
    ap.add_argument('--ipad', action='store_true', help='iPad のスクリーンショットを優先する')
    ap.add_argument('--max', type=int, default=6, help='アプリごとに取得する最大枚数（上限 10）')
    a = ap.parse_args(argv)
    try:
        from PIL import Image
    except ImportError:
        print('Pillow が必要：pip install pillow')
        return 2
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    failed = 0
    for q in a.apps:
        try:
            app = resolve(q, a.country)
        except Exception as e:
            print(f'✗ {q}：API に接続できなかった（{str(e).splitlines()[0]}）')
            failed += 1
            continue
        urls = pick(app, a.ipad)[:min(a.max, 10)] if app else []
        if not urls:
            print(f'✗ {q}：' + ('見つからなかった。id に替えるか、--country を変える' if not app else f'{app.get("trackName")} には取得できるスクリーンショットがない（Vision Pro や Apple Watch 専用のものによくある）'))
            failed += 1
            continue
        images = []
        for u in urls:
            try:
                images.append(Image.open(io.BytesIO(get(bigger(u), raw=True))).convert('RGB'))
            except Exception:
                pass
        if not images:
            print(f'✗ {q}：スクリーンショットのダウンロードに失敗')
            failed += 1
            continue
        path = out / f'{slug(app["trackName"])}.jpg'
        sheet(images).save(path, quality=86)
        print(f'✓ {path}  ←  {app["trackName"]}｜{app.get("sellerName", "?")}｜{len(images)} 枚｜{app.get("trackViewUrl", "").split("?")[0]}')
    print('\nコンタクトシートを 1 枚ずつ開いて見る。名前で検索した場合は、まず開発元が目当てのものか確かめる。')
    print('見るときは「何を借りるか」を具体的なルールとして書く：見出しが 1 枚の何割の高さか、何行何語か、端末がどの辺で裁ち落としになるか、どの 1 枚で画面が端末から離れるか、何枚で 1 つの絵になるか。')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
