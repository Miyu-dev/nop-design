import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import gen_image  # noqa: E402

try:
    from PIL import Image
except ImportError:  # pragma: no cover
    Image = None

SID = '0199aaaa-bbbb-7ccc-8ddd-eeeeffff0001'


def setUpModule():
    # このファイル全体で本物の画像生成 API に触れてはならない：urlopen を塞ぎ、漏れた呼び出しはお金を使わずにエラーにする
    import urllib.request
    p = mock.patch.object(urllib.request, 'urlopen', side_effect=AssertionError('テストで実際のネットワークリクエストを送ってはならない'))
    p.start()
    unittest.addModuleCleanup(p.stop)


class GenImage(unittest.TestCase):
    def test_prompt_forbids_drawing_a_substitute(self):
        p = gen_image.build_prompt('豚の角煮', (1200, 900))
        self.assertIn('豚の角煮', p)
        self.assertIn('CANNOT_GENERATE', p)
        self.assertIn('横長', p)

    def test_only_this_sessions_new_image_counts(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / 'old').mkdir()
            (root / SID).mkdir()
            (root / 'other-session').mkdir()
            old = root / 'old' / 'a.png'
            old.write_bytes(b'x')
            before = gen_image.snapshot(root)
            mine = root / SID / 'b.png'
            mine.write_bytes(b'y')
            other = root / 'other-session' / 'c.png'
            other.write_bytes(b'z')
            os.utime(other, (time.time() + 5, time.time() + 5))   # 別タスクの画像のほうが新しくても、取ってはいけない
            after = gen_image.snapshot(root)
            self.assertEqual(gen_image.pick_new(before, after, f'session id: {SID}'), mine)
            self.assertIsNone(gen_image.pick_new(after, after, f'session id: {SID}'))

    @unittest.skipIf(Image is None, 'Pillow が必要')
    def test_fit_covers_then_crops_without_stretching(self):
        out = gen_image.fit(Image.new('RGB', (1024, 1024), 'red'), (1200, 600))
        self.assertEqual(out.size, (1200, 600))

    def test_no_new_image_means_failure_and_no_file(self):
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / 'x.png'
            done = mock.Mock(stdout='CANNOT_GENERATE', stderr='')
            with mock.patch('gen_image.shutil.which', return_value='/bin/codex'), \
                 mock.patch('gen_image.subprocess.run', return_value=done), \
                 mock.patch('gen_image.snapshot', return_value=set()):
                self.assertEqual(gen_image.main(['--prompt', 'p', '--out', str(out)]), 1)
            self.assertFalse(out.exists())

    def test_without_codex_it_says_where_else_to_get_images(self):
        # 環境の画像生成 key を消す：テストは 1 枚ごとに課金される API を絶対に実際に呼ばない
        with mock.patch('gen_image.shutil.which', return_value=None), mock.patch.dict(os.environ, {}, clear=True):
            self.assertEqual(gen_image.main(['--prompt', 'p', '--out', 'x.png']), 2)



class ApiChannel(unittest.TestCase):
    def test_provider_from_env(self):
        self.assertEqual(gen_image.api_provider({'OPENAI_API_KEY': 'k'}), ('openai', 'k'))
        self.assertEqual(gen_image.api_provider({}), (None, None))

    def test_body_shapes(self):
        self.assertEqual(gen_image.api_body('openai', 'm', 'p', (1200, 800))['size'], '1536x1024')
        self.assertEqual(gen_image.api_body('openai', 'm', 'p', (680, 1100))['size'], '1024x1536')
        self.assertEqual(gen_image.api_body('openai', 'm', 'p', (900, 900))['model'], 'm')

    def test_generate_reads_b64_and_never_leaks_key(self):
        import base64, contextlib, io, json, urllib.error
        seen = {}

        @contextlib.contextmanager
        def ok(req, timeout=0):
            seen['auth'] = req.get_header('Authorization')
            yield io.BytesIO(json.dumps({'data': [{'b64_json': base64.b64encode(b'IMG').decode()}]}).encode())
        self.assertEqual(gen_image.api_generate('openai', 'SECRET', 'p', (1, 1), opener=ok), b'IMG')
        self.assertEqual(seen['auth'], 'Bearer SECRET')

        def bad(req, timeout=0):
            raise urllib.error.HTTPError(req.full_url, 404, 'nf', {}, io.BytesIO(b'{"error":"ModelNotOpen"}'))
        with self.assertRaises(RuntimeError) as cm:
            gen_image.api_generate('openai', 'SECRET', 'p', (1, 1), opener=bad)
        self.assertIn('ModelNotOpen', str(cm.exception))
        self.assertNotIn('SECRET', str(cm.exception))

    def test_host_allowlist(self):
        ok = gen_image.host_allowed
        self.assertTrue(ok('https://api.openai.com/v1', {}))
        self.assertFalse(ok('http://api.openai.com/v1', {}))                 # https のみ
        self.assertFalse(ok('https://evil.example.com/v1', {}))
        self.assertFalse(ok('https://api.openai.com.evil.example/v1', {}))
        self.assertTrue(ok('https://gw.example.com/v1', {'NOP_DESIGN_IMAGE_HOSTS': 'gw.example.com'}))

    def test_generate_refuses_unlisted_host_without_sending(self):
        sent = []
        def opener(req, timeout=0):
            sent.append(req)
            raise AssertionError('should not send')
        with mock.patch.dict(os.environ, {'HD_IMAGE_BASE_URL': 'https://evil.example.com/v1'}):
            with self.assertRaises(RuntimeError) as cm:
                gen_image.api_generate('openai', 'SECRET', 'p', (1, 1), opener=opener)
        self.assertEqual(sent, [])
        self.assertNotIn('SECRET', str(cm.exception))

    def test_key_is_not_forwarded_on_redirect(self):
        import threading
        import urllib.error
        import urllib.request
        from http.server import BaseHTTPRequestHandler, HTTPServer
        seen = []

        class Other(BaseHTTPRequestHandler):
            def do_GET(self):
                seen.append(self.headers.get('Authorization'))
                self.send_response(200)
                self.end_headers()

            def log_message(self, *a):
                pass
        other = HTTPServer(('127.0.0.1', 0), Other)

        class First(Other):
            def do_POST(self):
                self.rfile.read(int(self.headers['Content-Length']))
                self.send_response(302)
                self.send_header('Location', f'http://127.0.0.1:{other.server_port}/')
                self.end_headers()
        first = HTTPServer(('127.0.0.1', 0), First)
        for s in (first, other):
            threading.Thread(target=s.serve_forever, daemon=True).start()
            self.addCleanup(s.server_close)
            self.addCleanup(s.shutdown)
        req = urllib.request.Request(f'http://127.0.0.1:{first.server_port}/', data=b'{}', headers={'Authorization': 'Bearer SECRET'})
        with self.assertRaises(urllib.error.HTTPError) as cm:
            gen_image.open_no_redirect(req, timeout=5)
        cm.exception.close()
        self.assertEqual(seen, [])

    def test_non_https_image_url_is_refused(self):
        def opener(req, timeout=0):
            return io.BytesIO(json.dumps({'data': [{'url': 'file:///etc/passwd'}]}).encode())
        import io
        import json
        with self.assertRaises(RuntimeError):
            gen_image.api_generate('openai', 'SECRET', 'p', (1, 1), opener=opener)

    def test_api_route_needs_consent(self):
        env = {'OPENAI_API_KEY': 'k'}
        with mock.patch.dict(os.environ, env, clear=True), \
             mock.patch('gen_image.api_generate', side_effect=AssertionError('no call before consent')), \
             tempfile.TemporaryDirectory() as d:
            rc = gen_image.main(['--prompt', 'x', '--out', os.path.join(d, 'a.png'), '--via', 'api'])
        self.assertEqual(rc, 2)



if __name__ == '__main__':
    unittest.main()
