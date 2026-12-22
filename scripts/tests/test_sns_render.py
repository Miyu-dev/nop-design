"""sns_render.py のテスト：わざと壊したページは捕まえ、きれいなページは咎めず、絵巻は正しい枚数に切る。

実行：python3 -m unittest scripts/tests/test_sns_render.py -v
"""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / 'sns_render.py'
FX = HERE / 'fixtures'

try:
    import playwright  # noqa: F401
    HAVE = True
except ImportError:
    HAVE = False


def run(name, out):
    # フィクスチャは 1242×1660 で作られているので、その寸法と下限を明示する
    p = subprocess.run([sys.executable, str(SCRIPT), str(FX / name), '--out', out,
                        '--size', '1242x1660', '--min-body', '42', '--min-label', '32'],
                       capture_output=True, text=True, encoding="utf-8", timeout=180)
    return p.returncode, p.stdout + p.stderr


@unittest.skipUnless(HAVE, 'playwright がない')
class SnsRender(unittest.TestCase):
    def test_bad_page_is_caught(self):
        with tempfile.TemporaryDirectory() as d:
            code, out = run('sns_bad.html', d)
            self.assertEqual(code, 1, out)
            self.assertIn('ラベルの下限', out)            # 24px のラベル
            self.assertIn('本文の下限', out)            # 34px の複数行の段落
            self.assertIn('文字がページからはみ出している', out)
            self.assertIn('1 本目の継ぎ目をまたいでいる', out)
            self.assertIn('文字同士が重なっている', out)
            self.assertIn('文字がほかの要素に隠れている', out)
            self.assertIn('✗ 01枚目  文字同士が重なっている', out)
            pngs = sorted(Path(d).glob('*.png'))
            self.assertIn('文字と図形が近すぎる', out)    # グリッドが 1 列に崩れて文字に重なる
            self.assertEqual(len(pngs), 4)            # 2 ページ＋絵巻を 2 枚に切る
            self.assertTrue((Path(d) / 'sheet.jpg').exists())

    def test_clean_page_passes(self):
        with tempfile.TemporaryDirectory() as d:
            code, out = run('sns_ok.html', d)
            self.assertEqual(code, 0, out)
            self.assertNotIn('重なっている', out)
            self.assertNotIn('隠れている', out)
            self.assertEqual(sorted(p.name for p in Path(d).iterdir()), ['01.png', 'sheet.jpg'])   # 中間画像を残さない


if __name__ == '__main__':
    unittest.main()
