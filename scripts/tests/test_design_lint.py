"""design_lint.py と learn.py のテスト：検査ツールはわざと壊した入力を必ず捕まえ、きれいな入力を誤って咎めない。

実行：python3 -m unittest scripts/tests/test_design_lint.py -v
"""

import os
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

import design_lint as dl  # noqa: E402
import learn  # noqa: E402
import ref_board  # noqa: E402

FX = HERE / 'fixtures'


class LintFacts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        names = ['lint_slop.html', 'lint_reskin.html', 'lint_clean.html', 'lint_broken.html']
        cls.f = dict(zip(names, dl.collect([str(FX / n) for n in names])))

    def test_slop_hits_the_2026_clusters(self):
        red, yellow = dl.judge(self.f['lint_slop.html'])
        text = '\n'.join(yellow)
        fams = '\n'.join(dl.families(self.f['lint_slop.html']))
        self.assertIn('温かい紙＋セリフ', fams)       # 暖かいクリーム＋素焼き色＋セリフ：描写のみ
        self.assertIn('カードキット', fams)       # 同じ角丸・同じ影のカード：描写のみ
        self.assertNotIn('温かい紙＋セリフ', text)    # ファミリーはもう黄信号にしない
        self.assertIn('テンプレ装飾', text)       # 全大文字の小ラベル、中黒、矢印
        self.assertIn('1 語だけ色', text)
        self.assertIn('01/02/03', text)

    def test_clean_page_is_not_accused(self):
        red, yellow = dl.judge(self.f['lint_clean.html'])
        self.assertEqual(red, [])
        self.assertEqual(yellow, [])

    def test_broken_page_goes_red(self):
        red, _ = dl.judge(self.f['lint_broken.html'])
        text = '\n'.join(red)
        self.assertIn('画像切れ', text)
        self.assertIn('本文の文字サイズ', text)
        self.assertIn('コントラスト', text)

    def test_reskin_is_caught_by_layout_not_colour(self):
        a = dl.fingerprint(self.f['lint_slop.html'])
        b = dl.fingerprint(self.f['lint_reskin.html'])
        c = dl.fingerprint(self.f['lint_clean.html'])
        hits, pd, lc = dl.similar(a, b)
        self.assertGreater(pd, 0.06)          # 色は確かに替わっている
        self.assertTrue(any('骨格' in h for h in hits), hits)   # しかし骨格は替わっていない
        self.assertFalse(dl.similar(a, c)[0])  # 本当に違う 2 案は報告しない

    def test_warm_cream_is_classified_warm(self):
        self.assertEqual(dl.bg_class((0xF4, 0xF1, 0xEA)), '明・暖かい紙')
        self.assertEqual(dl.bg_class((0xFA, 0xF8, 0xF4)), '明・暖かい紙')
        self.assertEqual(dl.bg_class((0xFA, 0xFA, 0xFA)), '明・ニュートラル白')
        self.assertNotEqual(dl.bg_class((0xDF, 0xEB, 0xE5)), '明・暖かい紙')   # 冷たい青磁グレーは暖かいクリームではない
        self.assertEqual(dl.bg_class((0x26, 0x38, 0x2F)), '暗・有彩色')       # 深緑は暗い有彩色の地で、中明度のグレーではない

    def test_same_class_needs_close_hue_when_coloured(self):
        # 実測の誤検知：赤い地と黄色い地の 2 組のプロモ画像が、どちらも「中明度・有彩色」で同じ見出し書体だったため被りと判定された
        pal = [{'rgb': (226, 67, 42), 'share': 1.0, 'hex': '#E2432A'}]
        pal2 = [{'rgb': (244, 194, 31), 'share': 1.0, 'hex': '#F4C21F'}]
        a = {'palette': pal, 'layout': [1, 0, 0, 1], 'bg': '#E2432A', 'bg_class': '中明度・有彩色', 'serif': False, 'display': 'Noto Sans JP'}
        b = {'palette': pal2, 'layout': [0, 1, 1, 0], 'bg': '#F4C21F', 'bg_class': '中明度・有彩色', 'serif': False, 'display': 'Noto Sans JP'}
        self.assertEqual(dl.similar(a, b)[0], [])
        c = dict(b, bg='#E8552F', palette=[{'rgb': (120, 200, 90), 'share': 1.0, 'hex': '#78C85A'}])
        self.assertTrue(any('同じ地の種類' in h for h in dl.similar(a, c)[0]))


    def test_neutral_board_does_not_hide_different_accents(self):
        # 3.5 実測の誤検知：家計簿アプリの 2 つの方向性（薄い緑灰の帳簿 vs ベージュの地に緑のスマホ）は、どちらも最初の画面が明るい展示ボードで占められ、
        # 全体のパレット距離 0.054 で「パレットがほぼ同じ」と判定された。一方にまとまった彩色があり他方にないなら同じ配色ではない
        P = lambda *cs: [{'rgb': rgb, 'share': sh, 'hex': '#000000'} for rgb, sh in cs]
        ledger = P(((226, 233, 219), 0.32), ((215, 221, 209), 0.26), ((224, 231, 218), 0.18), ((136, 138, 133), 0.12), ((229, 236, 223), 0.12))
        coins = P(((239, 230, 214), 0.25), ((68, 134, 105), 0.21), ((226, 220, 203), 0.17), ((191, 176, 153), 0.14), ((80, 71, 73), 0.14), ((251, 244, 228), 0.09))
        base = {'layout': [1, 0, 0, 1], 'bg': '#E2E9DB', 'bg_class': '明・ニュートラル白', 'serif': True, 'display': 'A'}
        a, b = dict(base, palette=ledger), dict(base, palette=coins, serif=False, display='B')
        self.assertLess(dl.palette_distance(ledger, coins), 0.06)
        self.assertEqual([h for h in dl.similar(a, b)[0] if 'パレット' in h], [])
        # 両案ともニュートラルな色だけ：それでも報告する
        c = dict(base, palette=P(((227, 234, 220), 0.6), ((214, 220, 208), 0.4)), serif=False, display='B')
        self.assertTrue(any('パレット' in h for h in dl.similar(a, c)[0]))

    def test_blank_shot_is_not_compared(self):
        a = {'blank': True, 'palette': [], 'layout': []}
        self.assertIn('白紙', dl.similar(a, a)[0][0])


class DeviceRow(unittest.TestCase):
    def test_row_of_equal_phones_is_flagged(self):
        # 3.5 実測：Hy4 の 3 つの方向性がどれも「見出し＋同じ大きさのスマホ 4 台の列」だった
        row = [{'x': 40 + i * 382, 'y': 377, 'w': 324, 'h': 682} for i in range(4)]
        self.assertEqual(dl.device_row(row), 4)
        hero = [{'x': 56, 'y': 250, 'w': 375, 'h': 790}] + [{'x': 487 + (i % 2) * 336, 'y': 210 + (i % 2) * 140 + (i // 2) * 720, 'w': 300, 'h': 632} for i in range(4)]
        self.assertEqual(dl.device_row(hero), 0)
        self.assertEqual(dl.device_row(row[:3]), 0)


class SvgScale(unittest.TestCase):
    def test_css_scaled_phone_is_not_small_text(self):
        # 3.5 実測の誤検知：展示ボードで 0.8 倍に縮めたスマホの中で、13px の SVG 座標の文字が 10px と測られ赤信号になった。
        # HTML の文字は外側の CSS 縮小を数えないので、SVG も数えるべきではない。viewBox で本当に縮んだ文字は引き続き報告する
        f = dl.collect([str(FX / 'lint_svg_scaled.html')])[0]
        small = [x['text'] for x in f.get('bodySmall', [])]
        self.assertFalse(any('復習したばかり' in t for t in small), small)
        self.assertTrue(any('縮小された座標軸' in t for t in small), small)


class LintEdgeCases(unittest.TestCase):
    """独立レビューで報告された誤検知と見逃しを、1 件ずつ回帰テストとして固定する。"""

    def test_no_false_red_on_svg_sibling_plate_and_caption(self):
        f = dl.collect([str(FX / 'lint_tricky_ok.html')])[0]
        red, _ = dl.judge(f)
        self.assertEqual(red, [])   # 拡大した SVG の文字、兄弟要素の暗い地の上の白文字、13px のキャプションはどれも赤信号にしない

    def test_deck_div_body_and_ghost_text_go_red(self):
        f = dl.collect([str(FX / 'lint_tricky_bad.html')], viewport=(1920, 1080), min_body=24, min_label=16)[0]
        red, yellow = dl.judge(f)
        text = '\n'.join(red)
        self.assertIn('本文の文字サイズが下限未満', text)   # div で書いた 16px の本文
        self.assertIn('コントラスト不足', text)          # 不透明度 8% の白文字
        self.assertTrue(any('相対パスの画像' in y for y in yellow))

    def test_unreachable_stylesheet_does_not_kill_the_batch(self):
        res = dl.collect([str(FX / 'lint_offline.html'), str(FX / 'lint_clean.html')])
        self.assertEqual(len(res), 2)
        self.assertNotIn('fatal', res[1])
        self.assertEqual(dl.judge(res[1])[0], [])

    def test_glob_is_expanded_by_the_script(self):
        self.assertIn(str(FX / 'lint_clean.html'), dl.expand([str(FX / 'lint_c*.html')]))

    def test_brand_mode_only_compares_skeleton(self):
        f = dl.collect([str(FX / 'lint_slop.html')])[0]
        a = dl.fingerprint(f)
        self.assertTrue(dl.similar(a, a)[0])
        b = dict(a, layout=[-x for x in a['layout']])   # 同じ色・同じ書体で、骨格はまったく違う
        self.assertFalse(dl.similar(a, b, brand=True)[0])


class Ledger(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        os.environ['NOP_DESIGN_HOME'] = self.tmp.name

    def tearDown(self):
        os.environ.pop('NOP_DESIGN_HOME', None)
        self.tmp.cleanup()

    def test_add_then_check_flags_the_same_look(self):
        self.assertEqual(dl.main(['ledger', 'add', str(FX / 'lint_slop.html'), '--project', 'テストプロジェクト']), 0)
        rows = dl.ledger_read()
        self.assertEqual(len(rows), 1)
        self.assertIn('暖かい', rows[0]['desc'])
        # 同じ見た目をもう一度：必ず被りを報告する
        self.assertEqual(dl.main(['ledger', 'check', str(FX / 'lint_slop.html')]), 1)
        # まったく違う見た目：報告しない
        self.assertEqual(dl.main(['ledger', 'check', str(FX / 'lint_clean.html')]), 0)


class Learn(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        os.environ['NOP_DESIGN_HOME'] = self.tmp.name

    def tearDown(self):
        os.environ.pop('NOP_DESIGN_HOME', None)
        self.tmp.cleanup()

    def test_refuses_entries_nobody_can_check(self):
        with self.assertRaises(learn.LearnError):
            learn.add_entry('guess', 'deck', '適当', '証拠')
        with self.assertRaises(learn.LearnError):
            learn.add_entry('observed', '', 'トピックなし', '証拠')
        with self.assertRaises(learn.LearnError):
            learn.add_entry('observed', 'deck', '証拠なし', '')
        with self.assertRaises(learn.LearnError):
            learn.add_entry('preference', 'color', '暖色が好きらしい', '会話')  # 好みは本人の言葉でなければならない

    def test_roundtrip(self):
        learn.add_entry('preference', 'color,cover', '「カバーは暖かい紙の地で」——本人のカバーだけ', '2026-10-17 会話')
        learn.add_entry('observed', 'deck', '3 案とも同じ骨格だったのを一目で見抜かれた', 'B2 基準')
        out = learn.recall(['deck'])
        self.assertIn('カバーは暖かい紙の地で', out)      # 好みは常に出てくる
        self.assertIn('同じ骨格', out)
        self.assertIn('L2', learn.local_file().read_text(encoding='utf-8'))
        self.assertNotIn('同じ骨格', learn.recall(['motion']).split('## 過去のプロジェクトの経験')[1])

    def test_hand_edited_heading_without_trailing_dot_keeps_its_kind(self):
        learn.local_file().parent.mkdir(parents=True, exist_ok=True)
        learn.local_file().write_text('# x\n\n## 手書き · preference\n\n- 本人の言葉：「大胆に」\n', encoding='utf-8')
        self.assertEqual(learn.entries(learn.local_file(), 'local')[0]['kind'], 'preference')

    def test_topic_named_like_a_subcommand_can_be_recalled(self):
        self.assertIn('過去のプロジェクトの経験', learn.recall(['status']))
        self.assertEqual(learn.main(['--', 'status']), 0)


class RefBoard(unittest.TestCase):
    def test_blank_screenshot_counts_as_not_seen(self):
        from PIL import Image, ImageDraw
        with tempfile.TemporaryDirectory() as d:
            blank, real = Path(d) / 'blank.jpg', Path(d) / 'real.jpg'
            Image.new('RGB', (1440, 900), (32, 26, 28)).save(blank)   # WebGL サイトをヘッドレスブラウザで見たときの姿
            im = Image.new('RGB', (1440, 900), 'white')
            ImageDraw.Draw(im).rectangle([100, 100, 900, 600], fill=(20, 60, 200))
            im.save(real)
            self.assertTrue(ref_board.mostly_blank(blank))
            self.assertFalse(ref_board.mostly_blank(real))
            # ミニマルなデザインを「見ていない」と誤判定してはならない
            sparse = HERE.parent.parent / 'assets' / 'style-specimens' / 'info' / '17-ma-emptiness.jpg'
            self.assertFalse(ref_board.mostly_blank(sparse))

    def test_local_image_goes_on_the_board(self):
        from PIL import Image, ImageDraw
        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / 'src.png'
            im = Image.new('RGB', (800, 500), (240, 236, 228))
            ImageDraw.Draw(im).rectangle([60, 60, 420, 440], fill=(200, 40, 40))
            im.save(src)
            out = Path(d) / 'refs' / 'board.jpg'
            self.assertEqual(ref_board.main([str(src), '--out', str(out)]), 0)
            self.assertTrue(out.exists() and (out.parent / 'board-1.jpg').exists())


if __name__ == '__main__':
    unittest.main()
