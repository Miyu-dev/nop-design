"""ローカルの HTML を撮る前に、本当にレンダリングされるまで待つ。

インライン React（Babel がその場でコンパイル）、大きな base64 埋め込み画像、Web フォントを使うページは、load の後も数百ミリ秒は白いままのことが多い。
固定時間待って撮った白いページはエラーにならず、後の目視や比較までだましてしまう。ここでは次の状態まで待つ：文書の読み込み完了、フォントの準備完了、
画像がすべて届き、ページに実際に文字か図形がある。待っても揃わなければ False を返し、呼び出し側が報告する。
"""

READY_JS = """() => {
  const b = document.body;
  if (!b || document.readyState !== 'complete') return false;
  if (document.fonts && document.fonts.status !== 'loaded') return false;
  if ([...document.images].some(i => !i.complete)) return false;
  return b.innerText.replace(/\\s+/g, '').length > 20 || b.querySelectorAll('img, svg, canvas, video').length > 0;
}"""

NOT_READY = 'ページが {s} 秒たってもまだ内容をレンダリングしていない（スクリプトが終わっていない、CDN やフォントが読み込めていない、画像がダウンロード中）。スクリーンショットは白紙かもしれないので開いて確認する'


def wait_ready(page, timeout=15000):
    """Playwright の同期 page。レンダリングされたら True を返す。"""
    try:
        page.wait_for_function(READY_JS, timeout=timeout)
        return True
    except Exception:
        return False


_VENDOR = __import__('pathlib').Path(__file__).resolve().parent.parent / 'assets' / 'vendor'
_PINNED = {   # react-setup.md で固定した 3 つのバージョン：ローカルのコピーと同じファイルで、integrity も一致する
    'react@18.3.1/umd/react.development.js': 'react.development.js',
    'react-dom@18.3.1/umd/react-dom.development.js': 'react-dom.development.js',
    'react@18.3.1/umd/react.production.min.js': 'react.production.min.js',
    'react-dom@18.3.1/umd/react-dom.production.min.js': 'react-dom.production.min.js',
    '@babel/standalone@7.29.0/babel.min.js': 'babel.min.js',
}


def use_vendor(page):
    """スクリーンショットや検査の前に呼ぶ：ページが CDN から取得する React／Babel（固定バージョン）をスキル同梱のコピーに置き換え、オフラインでも白画面にしない。"""
    def handle(route):
        url = route.request.url
        for tail, name in _PINNED.items():
            if url.split('?')[0].endswith(tail) and (_VENDOR / name).exists():
                route.fulfill(body=(_VENDOR / name).read_bytes(), content_type='application/javascript',
                              headers={'Access-Control-Allow-Origin': '*'})
                return
        route.fallback()
    import re
    page.route(re.compile(r'/(react|react-dom)@18\.3\.1/umd/|/@babel/standalone@7\.29\.0/'), handle)
