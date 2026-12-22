#!/usr/bin/env python3
"""
polish.py — 見て磨き込むための目：ページを一画面ずつ原寸のスクリーンショットに切り、ついでに確かめられる事実をいくつか測る。

ページ全体の長いスクリーンショットを 1 枚に縮めると文字も余白も見えず、問題も見つからない。このスクリプトはビューポートの高さで一画面ずつ撮り、
ユーザーがスクロールするときと同じように一画面ずつ見られるようにする。同時に各画面の図形の数、文字数、余白の量を数え、
プロジェクトに磨き込みの記録を 1 件残す。測るのは事実だけで、見た目の良し悪しは判断しない。

使い方：
  python3 scripts/polish.py shot page.html [--viewport 1440x900] [--mobile] [--max 12]
      一画面ずつ撮り、<page と同じディレクトリ>/polish/<ファイル名>/round-N/ に保存する。N は自動で増える。
      --mobile で 390x844 も撮る。各画面の事実を表示し、polish-log.md にこの周の余白の記録を追記する
  python3 scripts/polish.py log <ディレクトリ>
      このディレクトリの polish-log.md を調べる：各ページを何周磨いたか、撮ったのに見たことを書いていない周がないか

依存：pip install playwright pillow && playwright install chromium（ない場合は説明して終了する。失敗扱いにはしない）
"""

from _ready import wait_ready, NOT_READY, use_vendor
import argparse
import io
import re
import sys
from datetime import date
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

# 一画面の中で地色がこの割合以上を占め、しかも図形がないときだけ「ほぼ空の画面」と知らせる：静かな余白のデザインは 80% 以上が地色のことも多く、誤検知すべきでない
BLANK_RATIO = 0.93

TILE_JS = r"""
([top, h]) => {
  const vis = (e) => {
    const r = e.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return null;
    const y0 = r.top + window.scrollY, y1 = y0 + r.height;
    if (y1 <= top || y0 >= top + h) return null;
    const cs = getComputedStyle(e);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) return null;
    return r;
  };
  let graphics = 0, chars = 0, big = 0;
  for (const e of document.querySelectorAll('img,svg,canvas,video,picture')) {
    const r = vis(e); if (!r) continue;
    if (e.closest('svg') && e.tagName.toLowerCase() !== 'svg') continue;
    if (r.width * r.height >= 48 * 48) graphics++;          // 48px 四方未満はアイコンとみなし、図形に数えない
  }
  for (const e of document.querySelectorAll('body *')) {
    const r = vis(e); if (!r) continue;
    const cs = getComputedStyle(e);
    // 背景が実画像（url）なら <img> と同じしきい値。グラデーションなどは十分大きいときだけ図形に数える
    if (cs.backgroundImage && cs.backgroundImage !== 'none'
        && r.width * r.height >= (cs.backgroundImage.includes('url(') ? 48 * 48 : 200 * 120)) graphics++;
    for (const n of e.childNodes) if (n.nodeType === 3) {
      const t = n.textContent.trim(); if (!t) continue;
      chars += t.length;
      if (parseFloat(cs.fontSize) >= 64) big = Math.max(big, parseFloat(cs.fontSize));
    }
  }
  return { graphics, chars, big };
}
"""


def need_playwright():
    try:
        from playwright.sync_api import sync_playwright  # noqa: F401
        from PIL import Image  # noqa: F401
        return True
    except ImportError:
        print("Python 版の playwright または pillow がないので、この手順は飛ばす。インストール：pip install playwright pillow && playwright install chromium")
        print("飛ばす場合は手持ちのスクリーンショット手段で一画面ずつ撮り（1 画面 1 枚。ページ全体を 1 枚に縮めない）、references/polish-loop.md の問いに沿って自分で見る。")
        return False


def blank_ratio(img):
    """最も多い色が画面に占める割合（先に縮小して量子化し、アンチエイリアスのノイズを消す）。"""
    small = img.convert("RGB").resize((96, 60))
    q = small.quantize(colors=24)
    counts = sorted(q.getcolors(), reverse=True)
    return counts[0][0] / (96 * 60)


def next_round(base):
    n = 1
    while (base / f"round-{n}").exists():
        n += 1
    return n


def unfilled_rounds(log, page_name):
    """磨き込みの記録のうち、このページの「最も痛い 3 か所」が 1 件も書かれていない周。"""
    if not log.exists():
        return []
    out = []
    for block in re.split(r"^## ", log.read_text(encoding="utf-8"), flags=re.MULTILINE)[1:]:
        m = re.match(re.escape(page_name) + r" · 第 (\d+) 周", block)
        if not m:
            continue
        seg = block.split("最も痛い 3 か所", 1)[-1].split("この周で変えたこと", 1)[0]
        if not any(re.sub(r"^\d+\.\s*", "", ln).strip() for ln in seg.split("\n") if re.match(r"^\d+\.", ln)):
            out.append(int(m.group(1)))
    return out


def cmd_log(a):
    """作業を終える前に確認する：ディレクトリ内の各ページの各周で、見たことを書いたか。"""
    log = Path(a.dir).resolve() / "polish-log.md"
    if not log.exists():
        print(f"✗ {log} が存在しない：まだ磨き込みのループを回していない（polish.py shot <ページ.html>）。")
        return 1
    text = log.read_text(encoding="utf-8")
    pages = sorted(set(re.findall(r"^## (.+?) · 第 \d+ 周", text, re.MULTILINE)))
    bad = 0
    for pg in pages:
        rounds = len(re.findall(r"^## " + re.escape(pg) + r" · 第 \d+ 周", text, re.MULTILINE))
        empty = unfilled_rounds(log, pg)
        bad += bool(empty)
        print(f"  {'✗' if empty else '✓'} {pg}：{rounds} 周" + (f"、第 {'、'.join(map(str, empty))} 周で「最も痛い 3 か所」が未記入" if empty else ""))
    if bad:
        print("\n空のままの周がある：その周のスクリーンショットを 1 枚ずつ開いて見て、最も痛い 3 か所と変えたことを書き足す。")
    return 1 if bad else 0


def cmd_shot(a):
    if not need_playwright():
        return 0
    from playwright.sync_api import sync_playwright
    from PIL import Image

    page_path = Path(a.file).resolve()
    if not page_path.exists():
        print(f"ファイルが見つからない：{page_path}")
        return 2
    base = page_path.parent / "polish" / page_path.stem
    rnd = next_round(base)
    out = base / f"round-{rnd}"
    out.mkdir(parents=True, exist_ok=True)

    views = [("desktop", a.viewport)]
    if a.mobile:
        views.append(("mobile", (390, 844)))

    lines, errors = [], []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for label, (w, h) in views:
            pg = browser.new_page(viewport={"width": w, "height": h})
            use_vendor(pg)
            pg.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
            pg.on("pageerror", lambda e: errors.append(str(e)))
            pg.goto(page_path.as_uri(), wait_until="domcontentloaded")
            try:
                pg.wait_for_load_state("networkidle", timeout=8000)
            except Exception:
                pass
            pg.wait_for_timeout(a.wait)
            if not wait_ready(pg):
                errors.append(f"{label}：" + NOT_READY.format(s=15))
            total = pg.evaluate("Math.max(document.documentElement.scrollHeight, document.body.scrollHeight)")
            n = max(1, min(a.max, -(-total // h)))
            full = Image.open(io.BytesIO(pg.screenshot(full_page=True)))
            scale = full.width / w
            thin_run = 0
            lines.append(f"{label} {w}x{h}：ページ全体 {total}px、全 {-(-total // h)} 画面" + (f"（先頭 {n} 画面だけ撮影）" if n < -(-total // h) else ""))
            for i in range(n):
                top = i * h
                box = (0, int(top * scale), full.width, int(min(total, top + h) * scale))
                tile = full.crop(box)
                name = f"{label}-{i + 1:02d}.png"
                tile.save(out / name)
                facts = pg.evaluate(TILE_JS, [top, h])
                br = blank_ratio(tile)
                notes = []
                if br >= BLANK_RATIO and facts["graphics"] == 0:
                    notes.append("ほぼ空の画面")
                if facts["graphics"] == 0 and not facts["big"]:
                    thin_run += 1
                    if thin_run >= 2:
                        notes.append(f"{thin_run} 画面続けて文字と枠だけで、図形も大きな文字もない")
                else:
                    thin_run = 0
                lines.append(f"  {name}  図形 {facts['graphics']}  文字 {facts['chars']} 字  地色 {br:.0%}"
                             + (f"  最大文字サイズ {facts['big']:.0f}px" if facts["big"] else "")
                             + ("  ← " + "；".join(notes) if notes else ""))
            pg.close()
        browser.close()

    print(f"第 {rnd} 周のスクリーンショット：{out}")
    print("\n".join(lines))
    if errors:
        print(f"コンソールのエラー {len(errors)} 件。先に直す：")
        for e in errors[:5]:
            print("  " + e[:160])
    if any("画面続けて" in x for x in lines):
        print("\n文字と枠だけの画面が何画面か続いている：これらの画面はまだデザインされていない。references/steady-track.md 第 3 節に沿って画面ごとの構成案を書き、"
              "画面ごとに別の形式（製品画面＋注釈、データそのものを図にする、前後比較、触れるデモ……）にして、作り直す。")
    print("\n上のスクリーンショットを 1 枚ずつ開いて原寸で見る（この数字だけを見ない）。references/polish-loop.md の問いに沿って最も痛い 3 か所を書き、直したらもう 1 周回す。")

    log = page_path.parent / "polish-log.md"
    unfilled = unfilled_rounds(log, page_path.name)
    if unfilled:
        print(f"\n⚠ {page_path.name} の第 {'、'.join(map(str, unfilled))} 周の「最も痛い 3 か所」がまだ空。撮ったのに見たことを書いていないのは、見ていないのと同じ："
              "まずその周のスクリーンショットを開き、3 か所と変更を書き足す。")
    head = "" if log.exists() else "# 磨き込みの記録\n\n毎周：原寸のスクリーンショットを一画面ずつ見て、最も痛い 3 か所を書き、直し、また撮る。\n"
    with log.open("a", encoding="utf-8") as f:
        f.write(f"{head}\n## {page_path.name} · 第 {rnd} 周 · {date.today().isoformat()}\n\n"
                f"スクリーンショット：`polish/{page_path.stem}/round-{rnd}/`\n\n" + "\n".join("    " + x for x in lines) + "\n\n"
                "最も痛い 3 か所（どの画面の、どの要素か）：\n1. \n2. \n3. \n\nこの周で変えたこと：\n\n")
    print(f"{log} にこの周の記録を追記した。「最も痛い 3 か所」と「変えたこと」を埋めること。")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("shot")
    s.add_argument("file")
    s.add_argument("--viewport", default="1440x900", type=lambda v: tuple(int(x) for x in v.lower().split("x")))
    s.add_argument("--mobile", action="store_true", help="390x844 も撮る")
    s.add_argument("--max", type=int, default=12, help="ビューポートごとに撮る最大画面数")
    s.add_argument("--wait", type=int, default=1200, help="読み込み後、撮るまで待つミリ秒（フォントと登場アニメーションを待つ）")
    g = sub.add_parser("log")
    g.add_argument("dir", help="polish-log.md があるディレクトリ")
    a = ap.parse_args(argv)
    return {"shot": cmd_shot, "log": cmd_log}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
