#!/usr/bin/env python3
"""参考カード：参考は「元画像＋測った数値」で取り込み、作り終えたら「横並び＋差分」で照らし合わせる。

なぜ必要か：良いデザインを一文に要約すると（「余白が大きく、抑えたアクセントカラー」）、情報の大半が失われる。
さらにモデルがその一文をページに戻すとき、補われるのはモデル自身の平均的な印象。両端で歪みが生じる。
だから参考は文章という経路を通さない：見るのは元画像、記録するのは測れる数値、作り終えたら自分の画像を元画像の横に置いてどこが違うかを見る。

2 つのコマンド：

  measure  1 枚または数枚の画像を測る（参考の元画像でも自分のスクリーンショットでもよい）
    python3 scripts/ref_card.py measure refs/appstore/Tiimo.jpg [他の画像…] [--json]
    出力：カラーパレット（色の値＋面積比）、地色の分類、最大の単色面積（余白または全面塗りの程度）、有彩色の面積、
        画面を上から下へ 10 段に分けたときの各段の内容量（どこが密でどこが空か）

  compare  参考と自分のものを横に並べて 1 枚のカードにし、差分を出す
    python3 scripts/ref_card.py compare --ref refs/board-1.jpg --mine shots/01.png --out refs/card-1.jpg
    出力：横並びの画像（上に 2 枚の元画像、下にそれぞれのカラーパレットの帯と 10 段の密度の帯）＋一組の差分

数値の使い方：
  - 手を動かす前：measure の出力を方向カードの「借りるもの」欄に写し、形容詞の代わりにする。「主色が 62%、アクセントカラーは 4% だけ」
    は「抑えた」より役に立つ。「上部 24% が見出しで、その下はすべて画面」は「見出しが目立つ」より役に立つ。
  - 作り終えたら：compare。数値が答えるのは「似ているか」だけで、「良いか」ではない。借りたかった項目が大きく違えば戻って直す。
    借りるつもりのなかった項目まで似ていたら、写しすぎ（形は借りても、皮は借りない）。
  - 測れないもの（書体の雰囲気、イラストのタッチ、動き）はやはり見るしかない：横並びの画像はそのためにある。

参考の元画像の著作権は原作者にある：参考カードはプロジェクトの refs/ に置き、納品物に入れず、公開リポジトリにコミットしない。
"""

import argparse
import io
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from design_lint import bg_class, corr, dist, layout_vector, lch, palette, palette_distance  # noqa: E402

BANDS = 10


def _png(im):
    buf = io.BytesIO()
    im.convert('RGB').save(buf, 'PNG')
    return buf.getvalue()


def bands(im, n=BANDS):
    """上から下へ n 段。各段のエッジ密度が全体に占める割合：どの段に内容が多く、どの段が空か。"""
    from PIL import ImageFilter
    g = im.convert('L').resize((120, 12 * n)).filter(ImageFilter.FIND_EDGES)
    px = list(g.tobytes())
    rows = [sum(px[r * 120:(r + 1) * 120]) for r in range(12 * n)]
    seg = [sum(rows[k * 12:(k + 1) * 12]) for k in range(n)]
    total = sum(seg) or 1
    return [round(s / total, 3) for s in seg]


def merged(pal, near=0.025):
    """量子化は同じ色を何色かに分けてしまう（グラデーション、アンチエイリアス）：目で区別できないものは 1 つにまとめ、面積を足す。"""
    out = []
    for c in pal:
        for o in out:
            if dist(c['rgb'], o['rgb']) < near:
                o['share'] = round(o['share'] + c['share'], 3)
                break
        else:
            out.append(dict(c))
    return sorted(out, key=lambda c: -c['share'])


def measure(im):
    """im は PIL 画像。事実だけを表す数値の組を返す。"""
    pal = merged(palette(_png(im), n=8))
    colourful = round(sum(c['share'] for c in pal if lch(c['rgb'])[1] > 0.02), 3)
    return {
        'size': list(im.size),
        'palette': [{'hex': c['hex'], 'share': c['share']} for c in pal],
        'background': bg_class(pal[0]['rgb']),
        'largest_colour_share': pal[0]['share'],
        'colourful_share': colourful,
        'bands': bands(im),
        '_pal': pal,
        '_layout': layout_vector(_png(im)),
    }


def diff(ref, mine):
    """2 組の測定値の差分。小さいほど似ている。似ていることと良いことは別。"""
    band_gap = [round(m - r, 3) for r, m in zip(ref['bands'], mine['bands'])]
    worst = max(range(len(band_gap)), key=lambda k: abs(band_gap[k]))
    return {
        'palette_distance': palette_distance(ref['_pal'], mine['_pal']),
        'largest_colour_share_gap': round(mine['largest_colour_share'] - ref['largest_colour_share'], 3),
        'colourful_share_gap': round(mine['colourful_share'] - ref['colourful_share'], 3),
        'layout_correlation': round(corr(ref['_layout'], mine['_layout']), 2),
        'band_gap': band_gap,
        'widest_band': worst + 1,
    }


def describe(name, m):
    pal = '  '.join(f'{c["hex"]} {c["share"] * 100:.0f}%' for c in m['palette'])
    dens = ' '.join(f'{b * 100:.0f}' for b in m['bands'])
    return (f'{name}（{m["size"][0]}×{m["size"][1]}）\n'
            f'  カラーパレット：{pal}\n'
            f'  地色：{m["background"]}。最大の単色が {m["largest_colour_share"] * 100:.0f}%。有彩色の面積 {m["colourful_share"] * 100:.0f}%\n'
            f'  上から下へ 10 段の内容の割合（%）：{dens}')


def card(ref_im, mine_im, ref, mine, height=900):
    """横並びの画像：上に 2 枚の元画像を同じ高さで、下にそれぞれカラーパレットの帯（面積に応じた幅）と 10 段の密度の帯。"""
    from PIL import Image, ImageDraw
    a = ref_im.convert('RGB').resize((max(1, round(ref_im.width * height / ref_im.height)), height))
    b = mine_im.convert('RGB').resize((max(1, round(mine_im.width * height / mine_im.height)), height))
    gap, strip = 24, 36
    out = Image.new('RGB', (a.width + b.width + gap * 3, height + strip * 2 + gap * 4), '#ECECEA')
    d = ImageDraw.Draw(out)
    for im, m, x in ((a, ref, gap), (b, mine, a.width + gap * 2)):
        out.paste(im, (x, gap))
        cx, y = x, height + gap * 2
        for c in m['palette']:
            w = round(im.width * c['share'])
            d.rectangle([cx, y, cx + w, y + strip], fill=c['hex'])
            cx += w
        y += strip + gap
        top = max(m['bands']) or 1
        bw = im.width / BANDS
        for k, v in enumerate(m['bands']):
            h = round(strip * v / top)
            d.rectangle([x + k * bw + 2, y + strip - h, x + (k + 1) * bw - 2, y + strip], fill='#222222')
    return out


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding='utf-8')
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description='参考カード：参考の元画像を測り、作り終えたら横に並べて照らし合わせる')
    sub = ap.add_subparsers(dest='cmd', required=True)
    m = sub.add_parser('measure', help='1 枚または数枚の画像を測る')
    m.add_argument('images', nargs='+')
    m.add_argument('--json', action='store_true')
    c = sub.add_parser('compare', help='参考と自分のものを横に並べて 1 枚のカードにする')
    c.add_argument('--ref', required=True, help='参考の元画像')
    c.add_argument('--mine', required=True, help='自分で作ったもののスクリーンショット')
    c.add_argument('--out', default='refs/card.jpg')
    c.add_argument('--json', action='store_true')
    a = ap.parse_args(argv)
    try:
        from PIL import Image
    except ImportError:
        print('Pillow が必要：pip install pillow')
        return 2

    def load(p):
        if not Path(p).exists():
            print(f'✗ {p} が見つからない')
            return None
        with Image.open(p) as im:
            return im.convert('RGB')

    def public(x):
        return {k: v for k, v in x.items() if not k.startswith('_')}

    if a.cmd == 'measure':
        out, bad = {}, 0
        for p in a.images:
            im = load(p)
            if im is None:
                bad += 1
                continue
            out[p] = measure(im)
            if not a.json:
                print(describe(p, out[p]))
        if a.json:
            print(json.dumps({k: public(v) for k, v in out.items()}, ensure_ascii=False, indent=2))
        else:
            print('\n使える数値を方向カードの「借りるもの」欄に写す。測れないもの（書体の雰囲気、タッチ、動き）は元画像を開いて見る。')
        return 1 if bad else 0

    ri, mi = load(a.ref), load(a.mine)
    if ri is None or mi is None:
        return 1
    r, mm = measure(ri), measure(mi)
    dd = diff(r, mm)
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    card(ri, mi, r, mm).save(out, quality=88)
    if a.json:
        print(json.dumps({'ref': public(r), 'mine': public(mm), 'diff': dd, 'card': str(out)}, ensure_ascii=False, indent=2))
        return 0
    print(describe('参考', r))
    print(describe('自分のもの', mm))
    print('差分（小さいほど似ている。似ていることと良いことは別）：')
    print(f'  カラーパレットの距離 {dd["palette_distance"]}（0.06 未満ならほぼ同じ配色）')
    print(f'  最大の単色面積の差 {dd["largest_colour_share_gap"] * 100:+.0f} ポイント。有彩色の面積の差 {dd["colourful_share_gap"] * 100:+.0f} ポイント')
    print(f'  レイアウトの骨格の相関 {dd["layout_correlation"]}（1 に近いほど同じ骨格）')
    print(f'  10 段のうち最も差が大きいのは上から {dd["widest_band"]} 段目：{dd["band_gap"][dd["widest_band"] - 1] * 100:+.0f} ポイント')
    print(f'→ {out}：左が参考、右が自分のもの。下はそれぞれのカラーパレットの帯と 10 段の密度。開いて見ること。')
    print('借りたかった項目が大きく違えば戻って直す。借りるつもりのなかったものまで似ていたら、写しすぎ。')
    return 0


if __name__ == '__main__':
    sys.exit(main())
