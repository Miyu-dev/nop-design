"""polish.py：一画面ずつのスクリーンショットを保存し、磨き込みの記録を書き始めること。

Python 版の playwright と pillow が必要。ない場合はまとめてスキップする。
python3 -m unittest discover -s scripts/tests -p test_polish.py -v
"""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import polish  # noqa: E402

try:
    import playwright  # noqa: F401
    import PIL  # noqa: F401
    HAVE = True
except ImportError:
    HAVE = False

def run(argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = polish.main(argv)
    return code, out.getvalue()


@unittest.skipUnless(HAVE, "playwright と pillow が必要")
class Polish(unittest.TestCase):
    def test_shot_writes_tiles_and_log_and_counts_rounds(self):
        page = ("<!doctype html><meta charset='utf-8'><body style='margin:0'>"
                "<section style='height:900px'><h1 style='font-size:96px'>最初の画面</h1><svg width='300' height='200'><rect width='300' height='200' fill='#c33'/></svg></section>"
                "<section style='height:900px'><p>文字だけ</p></section><section style='height:900px'><p>まだ文字だけ</p></section></body>")
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "page.html"
            f.write_text(page, encoding="utf-8")
            code, out = run(["shot", str(f)])
            self.assertEqual(code, 0, out)
            self.assertTrue((Path(d) / "polish" / "page" / "round-1" / "desktop-01.png").exists())
            self.assertIn("2 画面続けて文字と枠だけ", out)
            code, out = run(["shot", str(f)])
            self.assertTrue((Path(d) / "polish" / "page" / "round-2" / "desktop-03.png").exists())
            log = (Path(d) / "polish-log.md").read_text(encoding="utf-8")
            self.assertEqual(log.count("最も痛い 3 か所"), 3)   # ファイル冒頭の 1 文 + 2 周それぞれに 1 つ
            self.assertIn("第 2 周", log)
            # 撮ったのに見たことを書いていない：次の周で注意され、log チェックは通らないこと
            self.assertIn("第 1 周の「最も痛い 3 か所」がまだ空", out)
            code, out = run(["log", d])
            self.assertEqual(code, 1)
            self.assertIn("✗ page.html：2 周", out)
            p = Path(d) / "polish-log.md"
            p.write_text(p.read_text(encoding="utf-8").replace("1. \n", "1. 最初の画面のタイトルと図形が主役を取り合っている\n"), encoding="utf-8")
            code, out = run(["log", d])
            self.assertEqual(code, 0, out)


if __name__ == "__main__":
    unittest.main()
