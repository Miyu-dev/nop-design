#!/usr/bin/env python3
"""デザインに素材として入れる画像を 1 枚生成する：ローカルの Codex CLI を借りるか、ユーザーが用意した画像生成 API を使う。

使う場面：画面やページに画像が必要な箇所（料理、部屋、人物、製品シーン、イラスト、質感）があり、今いる環境が
自分では画像を生成できないとき（例：Claude Code）。環境に画像生成ツールが備わっているなら（Codex の image_gen など）
それを直接使い、このスクリプトは経由しない。どちらの道もないときに初めて、オープンライセンスの実写画像を探す（scripts/fetch_images.py）。
どの道でも、本来あるべき画像を絵文字・手描き SVG・グレーのプレースホルダーで代用しない。

使い方：
  python3 scripts/gen_image.py --prompt "できたての豚の角煮、真上から、濃い色の粗い陶器の器、自然な窓の光、背景は古い木のテーブル" \\
      --out プロジェクト/assets/img/braised-pork.png [--size 1200x900] [--ref 参考画像.png …] [--timeout 420]

  1 回に 1 枚、直列で実行する：Codex は画像をまず自分のディレクトリに保存するので、2 つのタスクを同時に走らせると互いの画像を取り違える。
  候補が何枚か欲しければその回数だけ実行して --out を変え、開いて見比べ、最も合う 1 枚を使う。

画像が本当に生成されたことの確認方法（肯定的な証拠だけを認める）：
  Codex が生成した画像はまず ~/.codex/generated_images/<今回のセッション>/ に置かれる。スクリプトはそこから今回のセッションで新しく現れた画像だけを取り、
  --size に切り抜く。そこに新しい画像がない = 今回は生成に失敗した。スクリプトは ✗ を報告し、ファイルを残さない。
  こうするのは、画像生成能力を持たないエージェントが自分でコードを使って画像を「組み立てて」済ませることがあり、ファイルの有無では判断できないから。

2 つの経路（--via、既定は auto：Codex があれば Codex、なければ API）：
  codex  codex がインストール済みでログイン済み（codex login）。Codex のサブスクリプションの枠を使う。枠切れと言われたら少し待つか、経路を変える。
  api    環境変数に画像生成 API の key がある（nop-design は OpenAI のみ対応）：
           OPENAI_API_KEY                      → OpenAI GPT-Image 2.6（既定のモデル名 gpt-image-2.6-sunburst）
         モデル名はバージョンによって変わる：「モデルが存在しない」と言われたら --model か HD_IMAGE_MODEL でコンソール上の名前に変える。
         互換ゲートウェイを使うときは HD_IMAGE_BASE_URL を設定する。1 枚ごとの課金で、使うのはユーザーのお金：1 か所につきまず 1 枚、合わなければ 2 枚目を出す。
  どちらもない（画像生成のない環境で、ローカルにも Codex がない）：ユーザーに上記の key の用意を頼むか、
  オープンライセンスの実写画像に切り替える。key は環境変数からだけ読む。ユーザーに key を会話に貼らせたり、プロジェクトのファイルに書かせたりしない。

終了コード：0 成功、1 生成できなかった、2 環境が整っていない。
"""

import argparse
import io
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

GEN_DIR = Path.home() / '.codex' / 'generated_images'
IMG_EXT = ('.png', '.jpg', '.jpeg', '.webp')


def build_prompt(prompt, size=None, api=False):
    """api=True なら画像生成 API 向け（Codex への指示文を含めない）。"""
    lines = [] if api else ['内蔵の画像生成機能で画像を 1 枚生成してください。']
    lines.append(f'画像の内容：{prompt}')
    if size:
        w, h = size
        lines.append(f'画面比はおよそ {w}:{h}（{"横長" if w > h else "縦長" if h > w else "正方形"}の構図）。')
    lines.append('画面に文字、透かし、ロゴ、UI 要素を一切入れないこと。')
    if not api:
        lines += ['この 1 枚だけを生成し、生成したらそのまま終了すること。質問を返さず、ファイルも書かないこと。',
                  '画像生成機能がない場合は CANNOT_GENERATE とだけ返答し、コード・SVG・描画ライブラリで代わりに描かないこと。']
    return '\n'.join(lines)


API = {   # 名前, エンドポイント, 既定モデル（GPT-Image 2.6 の ID は実際の key で照合できていない）
    'openai': ('OpenAI GPT-Image', 'https://api.openai.com/v1', 'gpt-image-2.6-sunburst'),
}


# 送信先ホストの許可リスト：API key は Bearer で送られるので、HD_IMAGE_BASE_URL が書き換えられても
# 許可していないホストには送らない。互換ゲートウェイを使う場合は NOP_DESIGN_IMAGE_HOSTS（カンマ区切り）で明示的に追加する。
ALLOWED_API_HOSTS = ('api.openai.com',)


def host_allowed(base, env=None):
    """base URL が https で、許可リスト（または NOP_DESIGN_IMAGE_HOSTS）に入っているか。"""
    from urllib.parse import urlparse
    env = os.environ if env is None else env
    u = urlparse(base)
    host = (u.hostname or '').lower()
    if u.scheme != 'https' or not host:
        return False
    extra = tuple(h.strip().lower() for h in env.get('NOP_DESIGN_IMAGE_HOSTS', '').split(',') if h.strip())
    for rule in ALLOWED_API_HOSTS + extra:
        if rule.startswith('.') and (host.endswith(rule) or host == rule[1:]):
            return True
        if host == rule:
            return True
    return False


def open_no_redirect(req, timeout=None):
    """key 付きのリクエスト用。urllib は既定でリダイレクト先にも Authorization を送るので、リダイレクトは追わずにエラーにする。"""
    import urllib.request

    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *args, **kwargs):
            return None
    return urllib.request.build_opener(NoRedirect).open(req, timeout=timeout)


def api_provider(env=None):
    """環境変数にどの事業者の key があるか。(provider, key) か (None, None) を返す。"""
    env = os.environ if env is None else env
    if env.get('OPENAI_API_KEY'):
        return 'openai', env['OPENAI_API_KEY']
    return None, None


def api_body(provider, model, prompt, size):
    """リクエスト本体。サイズはおおよその画面比だけ渡し、出来上がった画像を fit() で正確なピクセルに切り抜く。"""
    w, h = size or (1, 1)
    shape = '1536x1024' if w > h * 1.15 else '1024x1536' if h > w * 1.15 else '1024x1024'
    return {'model': model, 'prompt': prompt, 'size': shape, 'n': 1}


def api_generate(provider, key, prompt, size, model=None, base=None, timeout=240, opener=None):
    """画像生成 API を 1 回呼び、画像のバイト列を返す。エラー時は RuntimeError を投げる（サーバーの原文付き、key は含まない）。"""
    import base64
    import json
    import urllib.error
    import urllib.request
    name, default_base, default_model = API[provider]
    base = (base or os.environ.get('HD_IMAGE_BASE_URL') or default_base).rstrip('/')
    model = model or os.environ.get('HD_IMAGE_MODEL') or default_model
    if not host_allowed(base):
        raise RuntimeError(f'送信先 {base} は許可リストにないため、API key を送らずに中止しました'
                           f'（許可：{", ".join(ALLOWED_API_HOSTS)}。互換ゲートウェイは NOP_DESIGN_IMAGE_HOSTS で明示的に追加）')
    req = urllib.request.Request(base + '/images/generations', data=json.dumps(api_body(provider, model, prompt, size)).encode(),
                                 headers={'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json'})
    try:
        with (opener or open_no_redirect)(req, timeout=timeout) as r:
            data = json.loads(r.read())
    except urllib.error.HTTPError as e:
        raise RuntimeError(f'{name} が {e.code} を返した（モデル {model}）：{e.read().decode("utf-8", "replace")[:240]}')
    except (urllib.error.URLError, OSError) as e:
        raise RuntimeError(f'{name} に接続できない：{e}')
    item = (data.get('data') or [{}])[0]
    if item.get('b64_json'):
        return base64.b64decode(item['b64_json'])
    if item.get('url'):
        if not item['url'].lower().startswith('https://'):   # file:// などを開かせない
            raise RuntimeError(f'{name} が https 以外の画像 URL を返したので中止した')
        with (opener or urllib.request.urlopen)(urllib.request.Request(item['url']), timeout=timeout) as r:
            return r.read()
    raise RuntimeError(f'{name} が画像を返さなかった：{json.dumps(data, ensure_ascii=False)[:240]}')


def snapshot(root=None):
    root = root or GEN_DIR
    return {p for p in root.rglob('*') if p.suffix.lower() in IMG_EXT} if root.exists() else set()


def pick_new(before, after, log=''):
    """今回のセッションで新しく現れた画像のうち最新の 1 枚。なければ None。ログにセッション id があればそのセッションのディレクトリだけを認める。"""
    new = after - before
    sid = re.search(r'session id:\s*([0-9a-f-]{36})', log or '')
    if sid:
        new = {p for p in new if sid.group(1) in p.parts}
    return max(new, key=lambda p: p.stat().st_mtime) if new else None


def fit(im, size):
    """目標サイズを覆うまで縦横比を保って拡大し、中央で切り抜く：引き伸ばして歪ませない。"""
    w, h = size
    k = max(w / im.width, h / im.height)
    im = im.resize((max(w, round(im.width * k)), max(h, round(im.height * k))))
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding='utf-8')
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description='ローカルの Codex CLI などで素材画像を 1 枚生成する')
    ap.add_argument('--prompt', required=True, help='画面の内容：主題、角度、光、質感、背景を具体的に')
    ap.add_argument('--out', required=True)
    ap.add_argument('--size', help='出来上がりのピクセルサイズ。例 1200x900。省略時は元画像のまま')
    ap.add_argument('--ref', action='append', default=[], help='参考画像。複数回指定できる')
    ap.add_argument('--timeout', type=int, default=420)
    ap.add_argument('--via', choices=('auto', 'codex', 'api'), default='auto', help='経路：Codex を借りるか、環境変数の画像生成 API key を使う')
    ap.add_argument('--model', help='API 経路のモデル名。既定はファイル冒頭を参照')
    ap.add_argument('--yes', action='store_true', help='API 経路：プロンプトと key を画像生成事業者に送ることを確認する（または NOP_DESIGN_CLOUD_OK=1）')
    a = ap.parse_args(argv)
    provider, key = api_provider()
    has_codex = bool(shutil.which('codex'))
    via = a.via if a.via != 'auto' else ('codex' if has_codex else 'api')
    if (via == 'codex' and not has_codex) or (via == 'api' and not provider):
        print('✗ このマシン' + ('には codex コマンドがない' if via == 'codex' else 'の環境変数に画像生成 API の key がない') + '。取れる道：')
        print('  · 今いる環境に備わった画像生成ツール、インストール済みの画像生成スキル')
        print('  · ユーザーに画像生成 API の key を用意してもらう（環境変数に入れ、会話には貼らない）：OPENAI_API_KEY（GPT-Image 2.6）')
        print('  · scripts/fetch_images.py でオープンライセンスの実写画像を取得する')
        return 2
    size = None
    if a.size:
        try:
            size = tuple(int(v) for v in a.size.lower().split('x'))
            assert len(size) == 2 and min(size) > 0
        except (ValueError, AssertionError):
            print(f'✗ --size は 幅x高さ で書く。例 1200x900（受け取った値 {a.size}）')
            return 2
    for r in a.ref:
        if not Path(r).exists():
            print(f'✗ 参考画像が存在しない：{r}')
            return 2
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    if via == 'api' and not a.yes and os.environ.get('NOP_DESIGN_CLOUD_OK') != '1':
        name, default_base, _ = API[provider]
        base = (os.environ.get('HD_IMAGE_BASE_URL') or default_base).rstrip('/')
        print(f'[クラウド利用の確認] 今回、プロンプト（約 {len(a.prompt)} 文字）をあなたの key で {base} に送信します（{name}、1 枚ごとに課金）。')
        print('  問題なければ --yes を付けて再実行するか、環境変数 NOP_DESIGN_CLOUD_OK=1 を設定する。データの流れは SECURITY.md を参照。')
        return 2
    if via == 'api':
        if a.ref:
            print('  （API 経路は今のところ参考画像を送らない。--ref は無視した。参考画像を使うなら --via codex）')
        t0 = time.time()
        try:
            raw = api_generate(provider, key, build_prompt(a.prompt, size, api=True), size, a.model, timeout=min(a.timeout, 300))
        except RuntimeError as e:
            print(f'✗ {e}')
            print('  モデル名が違うなら --model でコンソール上の名前に変える。枠や残高の問題はユーザーに対応してもらう。絵文字・手描き SVG・プレースホルダーで代用しない')
            return 1
        try:
            from PIL import Image
            im = Image.open(io.BytesIO(raw)).convert('RGB')
            if size:
                im = fit(im, size)
            im.save(out)
            dims = f'{im.width}×{im.height}'
        except ImportError:
            out.write_bytes(raw)
            dims = '切り抜きなし（Pillow 未インストール）'
        print(f'✓ {out}  {dims}  {time.time() - t0:.0f} 秒  （{API[provider][0]}、1 枚ごとに課金）')
        print('  開いて確認：主題は合っているか、余計な指や文字が出ていないか、ページの色と合うか。合わなければプロンプトを直してもう 1 枚')
        return 0
    cmd = ['codex', 'exec', '--skip-git-repo-check', '-s', 'read-only']
    for r in a.ref:
        cmd += ['-i', str(Path(r).resolve())]
    cmd += ['-']   # プロンプトは標準入力から読む：-i は可変長引数で、後ろに続くプロンプトを飲み込んでしまう
    before, t0 = snapshot(), time.time()
    try:
        r = subprocess.run(cmd, input=build_prompt(a.prompt, size), capture_output=True, text=True, timeout=a.timeout)
    except subprocess.TimeoutExpired:
        print(f'✗ {a.timeout} 秒たっても画像が出なかった。後で再試行するか、取得元を変える')
        return 1
    log = (r.stderr or '') + (r.stdout or '')
    src = pick_new(before, snapshot(), log)
    if src is None:
        why = '画像生成能力がないと返答した' if 'CANNOT_GENERATE' in log else ('枠切れまたはレート制限' if re.search(r'429|quota|rate.?limit', log, re.I) else '画像が生成されなかった')
        print(f'✗ {why}（{time.time() - t0:.0f} 秒）。Codex の末尾の出力：{log.strip()[-240:]}')
        print('  取得元を変える：インストール済みの画像生成スキル、または scripts/fetch_images.py でオープンライセンスの実写画像。絵文字・手描き SVG・プレースホルダーで代用しない')
        return 1
    try:
        from PIL import Image
        with Image.open(src) as im:
            im = im.convert('RGB')
            if size:
                im = fit(im, size)
            im.save(out)
            dims = f'{im.width}×{im.height}'
    except ImportError:
        shutil.copyfile(src, out)
        dims = '切り抜きなし（Pillow 未インストール）'
    print(f'✓ {out}  {dims}  {time.time() - t0:.0f} 秒')
    print('  開いて確認：主題は合っているか、余計な指や文字が出ていないか、ページの色と合うか。合わなければプロンプトを直して再生成し、最も良いものを使う')
    return 0


if __name__ == '__main__':
    sys.exit(main())
