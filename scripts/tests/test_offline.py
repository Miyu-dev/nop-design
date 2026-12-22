"""offline.py：CDN の React＋Babel のページを、オフラインで開ける単一ファイルにできること（テスト自体はネットに出ない：ライブラリはスキル同梱の複製を使う）。"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / 'offline.py'


class Offline(unittest.TestCase):
    def test_babel_page_goes_offline(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / 'o.html'
            r = subprocess.run([sys.executable, str(SCRIPT), str(HERE / 'fixtures' / 'offline_jsx.html'), '-o', str(out)],
                               capture_output=True, text=True, encoding="utf-8", timeout=180)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            html = out.read_text(encoding='utf-8')
            self.assertNotIn('text/babel', html)
            self.assertNotIn('unpkg.com', html)
            self.assertNotIn('Babel.transform', html)      # Babel 本体が持ち込まれていない
            self.assertLess(out.stat().st_size, 400 * 1024)
            self.assertIn('ピクセル差', r.stdout)
            from playwright.sync_api import sync_playwright
            with sync_playwright() as pw:
                b = pw.chromium.launch()
                pg = b.new_page()
                pg.route('**/*', lambda x: x.abort() if x.request.url.startswith('http') else x.continue_())
                pg.goto(out.as_uri())
                pg.wait_for_selector('text=今日はあと 12 杯')
                pg.click('text=今日はあと 12 杯')
                pg.wait_for_selector('text=今日はあと 11 杯')
                b.close()


if __name__ == '__main__':
    unittest.main()
