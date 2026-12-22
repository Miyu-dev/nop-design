#!/usr/bin/env python3
"""
verify.py — Playwright のラッパー。nop-design が作った HTML の検証に使う

Usage:
    python verify.py path/to/design.html                    # 基本：開く＋スクリーンショット＋コンソールエラーの取得
    python verify.py design.html --viewports 1920x1080,375x667  # 複数のビューポート
    python verify.py deck.html --slides 10                  # スライドを 1 枚ずつ撮る（先頭 10 枚）
    python verify.py design.html --output ./screenshots/   # 出力ディレクトリ
    python verify.py design.html --show                    # ヘッドレスにせず、実際のブラウザを開く

依存：
    pip install playwright
    playwright install chromium
"""

import argparse
import sys
from _ready import wait_ready, NOT_READY, use_vendor
import os
import time
from pathlib import Path


def parse_viewport(s):
    w, h = s.split('x')
    return {'width': int(w), 'height': int(h)}


def verify_html(html_path, viewports=None, slides=0, output_dir=None, show=False, wait=2000):
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("ERROR: playwright がインストールされていない。")
        print("実行: pip install playwright && playwright install chromium")
        sys.exit(1)

    html_path = Path(html_path).resolve()
    if not html_path.exists():
        print(f"ERROR: ファイルが存在しない: {html_path}")
        sys.exit(1)

    if output_dir is None:
        output_dir = html_path.parent / 'screenshots'
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    file_url = html_path.as_uri()
    stem = html_path.stem

    if viewports is None:
        viewports = [{'width': 1440, 'height': 900}]

    console_errors = []
    page_errors = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=not show)

        for viewport in viewports:
            context = browser.new_context(viewport=viewport, device_scale_factor=2)
            page = context.new_page()
            use_vendor(page)

            page.on("console", lambda msg: console_errors.append(f"[{msg.type}] {msg.text}") if msg.type in ("error", "warning") else None)
            page.on("pageerror", lambda err: page_errors.append(str(err)))

            print(f"\n→ {file_url} を開く @ {viewport['width']}x{viewport['height']}")
            page.goto(file_url, wait_until='networkidle')
            page.wait_for_timeout(wait)
            if not wait_ready(page):
                print('  ⚠️ ' + NOT_READY.format(s=15))

            if slides > 0:
                for i in range(slides):
                    screenshot_path = output_dir / f"{stem}-slide-{str(i + 1).zfill(2)}.png"
                    page.screenshot(path=str(screenshot_path), full_page=False)
                    print(f"  ✓ slide {i+1} → {screenshot_path.name}")

                    if i < slides - 1:
                        page.keyboard.press('ArrowRight')
                        page.wait_for_timeout(500)
            else:
                suffix = f"-{viewport['width']}x{viewport['height']}" if len(viewports) > 1 else ""
                screenshot_path = output_dir / f"{stem}{suffix}.png"
                page.screenshot(path=str(screenshot_path), full_page=False)
                print(f"  ✓ スクリーンショット → {screenshot_path.name}")

                full_path = output_dir / f"{stem}{suffix}-full.png"
                page.screenshot(path=str(full_path), full_page=True)
                print(f"  ✓ ページ全体 → {full_path.name}")

            if show:
                print("  (ブラウザのウィンドウを開いたままにしている。Enter で閉じる...)")
                input()

            context.close()

        browser.close()

    print("\n" + "=" * 50)
    print("検証レポート")
    print("=" * 50)

    if page_errors:
        print(f"\n❌ Page Errors ({len(page_errors)}):")
        for e in page_errors:
            print(f"  - {e}")
    else:
        print("\n✅ JavaScript エラーなし")

    if console_errors:
        print(f"\n⚠️  Console Errors/Warnings ({len(console_errors)}):")
        for e in console_errors[:20]:
            print(f"  - {e}")
        if len(console_errors) > 20:
            print(f"  ... ほかに {len(console_errors) - 20} 件")
    else:
        print("✅ コンソールはきれい")

    print(f"\n📸 スクリーンショットの保存先: {output_dir}")

    return 0 if not page_errors else 1


def main():
    parser = argparse.ArgumentParser(
        description="Verify HTML design outputs with Playwright",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("html_path", help="HTML file path")
    parser.add_argument("--viewports", default="1440x900",
                        help="カンマ区切りのビューポート一覧。形式は WxH（既定 1440x900）")
    parser.add_argument("--slides", type=int, default=0,
                        help="スライドモード：先頭 N 枚を撮る（HTML が ArrowRight でのページ送りに対応している必要がある）")
    parser.add_argument("--output", default=None,
                        help="出力ディレクトリ（既定は HTML と同じディレクトリの screenshots/）")
    parser.add_argument("--show", action="store_true",
                        help="ヘッドレスにせず、実際のブラウザウィンドウを開く")
    parser.add_argument("--wait", type=int, default=2000,
                        help="ページを開いてから待つミリ秒（既定 2000）")

    args = parser.parse_args()

    viewports = [parse_viewport(v) for v in args.viewports.split(",")]

    return verify_html(
        html_path=args.html_path,
        viewports=viewports,
        slides=args.slides,
        output_dir=args.output,
        show=args.show,
        wait=args.wait,
    )


if __name__ == "__main__":
    for _s in (sys.stdout, sys.stderr):   # Windows の端末（cp932）でも ✓ ✗ などの記号で落ちないように
        try:
            _s.reconfigure(encoding='utf-8', errors='replace')
        except Exception:
            pass
    sys.exit(main())
