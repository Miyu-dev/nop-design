#!/usr/bin/env python3
"""
capabilities.py — ユーザーの手元に実際に何があるかを見て、素材をどの段階で用意するかを決める（references/materials.md を参照）。

読み取りのみ：スキルのディレクトリ、環境変数に key があるか（有無だけを見て値は表示しない）、いくつかのコマンドがあるかを調べる。
検出できなくても無いとは限らない（例：Codex には image_gen が内蔵されている）。ユーザーがあると言えばユーザーの言葉を優先する。

使い方：python3 scripts/capabilities.py [--json]
"""

import os, sys  # noqa: E401
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

SKILL_DIRS = ['~/.claude/skills', '~/.agents/skills', '~/.codex/skills', '~/.cursor/skills',
              '.claude/skills', '.agents/skills']
def _env_list(name):
    return [s.strip() for s in os.environ.get(name, '').split(',') if s.strip()]


# 画像生成スキルと関連（兄弟）スキル：nop-design は特定の作者のスキル名を内蔵しない。必要なら環境変数で指定する（カンマ区切り）
IMAGE_SKILLS = ['nano-banana-pro'] + _env_list('NOP_DESIGN_IMAGE_SKILLS')
SIBLINGS = {s: None for s in _env_list('NOP_DESIGN_SIBLING_SKILLS')}
IMAGE_KEYS = ['OPENAI_API_KEY', 'GEMINI_API_KEY']   # 有無だけを報告する。key があっても画像を生成できるとは限らない


def installed_skills():
    found = {}
    for d in SKILL_DIRS:
        p = Path(d).expanduser()
        if p.is_dir():
            for s in p.iterdir():
                if (s / 'SKILL.md').exists():
                    found.setdefault(s.name, str(s))
    return found


RUNTIMES = {   # 名前, 画像生成ツールを内蔵しているか
    'codex': ('Codex', True),
    'claude': ('Claude Code', False),
}


def classify(comm, args=''):
    """あるプロセスが、あるエージェントの本体かどうか。実行ファイル名だけを見る（node で動くものはスクリプト名）。コマンドライン全体は見ない：
    コマンドラインに通りすがりで現れるパス（~/.claude/…、~/.codex/…）は数えない。"""
    name = Path(comm.strip()).name.lower()
    if name in ('node', 'bun', 'deno'):
        script = next((t for t in args.split()[1:] if not t.startswith('-')), '')
        name = Path(script).name.lower()
    low = comm.lower()
    if name.startswith('codex'):
        return 'codex'
    if name.startswith('claude'):
        return 'claude'
    return None


def from_ancestors(ps=None):
    """親プロセスをさかのぼり、最も近いエージェントを今いる環境とみなす。
    あるエージェントの中から別のエージェントを起動すると（例：Claude Code の中で Codex を借りる）、内側は外側の環境変数を継承するので、
    環境変数だけを見ると取り違える。親プロセスの連鎖なら取り違えない。"""
    def default_ps(pid):
        out = []
        for col in ('ppid=', 'comm=', 'args='):
            r = subprocess.run(['ps', '-o', col, '-p', str(pid)], capture_output=True, text=True, timeout=5)
            out.append(r.stdout.strip())
        return out
    ps = ps or default_ps
    pid = os.getppid()
    try:
        for _ in range(16):
            if pid <= 1:
                break
            ppid, comm, args = ps(pid)
            if not comm:
                break
            kind = classify(comm, args)
            if kind:
                return kind
            pid = int(ppid)
    except (OSError, ValueError, subprocess.SubprocessError):
        pass
    return None


def from_env(env=None):
    """親プロセスの連鎖を調べられないとき（例：Windows）の代替。複数の目印が同時にある = 一方が他方の中から起動されており、どちらが内側かは区別できない。
    各エージェントが実際に設定する変数（2026-11 に確認）：Codex は実行するコマンドに CODEX_THREAD_ID、CODEX_SANDBOX などを設定する。
    Claude Code は CLAUDECODE=1 を設定する。"""
    env = os.environ if env is None else env
    if env.get('CODEX_SANDBOX'):   # このコマンドは Codex のサンドボックスに包まれている（サンドボックス内では ps も動かない）：最も内側は Codex
        return ['codex']
    found = []
    if any(k in env for k in ('CODEX_THREAD_ID', 'CODEX_SESSION_ID', 'CODEX_SANDBOX', 'CODEX_TOOL_CALL_ID')):
        found.append('codex')
    if env.get('CLAUDECODE') or env.get('CLAUDE_CODE_ENTRYPOINT'):
        found.append('claude')
    return found


def runtime_hint(ps=None, env=None):
    """今どのエージェント環境にいるか。（名前, 画像生成を内蔵しているか, 根拠）を返す。手がかりにすぎない：自分のツール一覧に画像生成ツールがあるかどうかを優先する。"""
    kind = from_ancestors(ps)
    if kind:
        return RUNTIMES[kind] + ('親プロセス',)
    found = from_env(env)
    if len(found) == 1:
        return RUNTIMES[found[0]] + ('環境変数',)
    if len(found) > 1:
        names = '、'.join(RUNTIMES[k][0] for k in found)
        return f'判別できない（環境変数に {names} の目印が同時にある）', None, '環境変数'
    return None, None, None


def codex_cli():
    """画像生成に借りられる Codex CLI がローカルにあるか：コマンドがあり、ログイン済みであること。"""
    return bool(shutil.which('codex')) and (Path(os.environ.get('CODEX_HOME', '~/.codex')).expanduser() / 'auth.json').exists()


def image_route(native, borrow, image_skills, api=None):
    """画面に画像が必要なとき、この順で取得元を探す。"""
    route = []
    if native:
        route.append('今いる環境に内蔵された画像生成ツール（直接生成し、何枚か出して最も合うものを選ぶ。画像にプラットフォームの透かしが入るなら次の取得元に切り替える）')
    if borrow:
        route.append('ローカルの Codex を借りて生成：python3 "$HD/scripts/gen_image.py" --prompt … --out …')
    route += [f'画像生成スキル：{s}' for s in image_skills]
    if api:
        route.append(f'環境変数の画像生成 API（{api}、1 枚ごとに課金）：python3 "$HD/scripts/gen_image.py" --via api --prompt … --out …')
    elif not (native or borrow or image_skills):
        route.append('ユーザーに画像生成 API の key を用意してもらう（環境変数 OPENAI_API_KEY に入れ、会話には貼らない）：'
                     'OpenAI GPT-Image 2.6。用意できたら gen_image.py --via api を使う')
    route.append('オープンライセンスの実写画像：python3 "$HD/scripts/fetch_images.py" --query …')
    return route


def detect():
    skills = installed_skills()
    keys = [k for k in IMAGE_KEYS if os.environ.get(k)]
    image = [s for s in IMAGE_SKILLS if s in skills]
    tools = {t: bool(shutil.which(t)) for t in ('node', 'ffmpeg', 'npx')}
    tools['playwright(py)'] = False
    try:   # パッケージだけでは足りず、chromium も必要
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            tools['playwright(py)'] = Path(p.chromium.executable_path).exists()
    except Exception:
        pass
    siblings = {s: skills.get(s) for s in SIBLINGS}
    runtime, native, basis = runtime_hint()
    borrow = codex_cli() and runtime != 'Codex'
    api = 'OpenAI GPT-Image' if os.environ.get('OPENAI_API_KEY') else None
    # 段階は階段ではない：T0 は常にある。画像を生成できる（環境に内蔵、Codex を借りられる、画像生成スキルがある）なら T1 を加え、兄弟スキルがあれば T2 を加える
    tier = ['T0'] + (['T1'] if (image or native or borrow or api) else []) + (['T2'] if any(siblings.values()) else [])
    return {'tier': '＋'.join(tier), 'runtime': runtime, 'runtime_basis': basis, 'native_image': native, 'codex_cli': borrow,
            'image_api': api, 'image_route': image_route(native, borrow, image, api),
            'image_skills': image, 'image_keys': keys, 'siblings': siblings, 'tools': tools}


def main():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding='utf-8', errors='replace')
        except Exception:
            pass
    r = detect()
    if '--json' in sys.argv:
        print(json.dumps(r, ensure_ascii=False, indent=2))
        return 0
    print(f'素材の段階：{r["tier"]}（T0 は誰でも。T1 は画像生成が可能。T2 は兄弟スキルあり。references/materials.md を参照）')
    print('今いる環境：' + (f'{r["runtime"]}（根拠：{r["runtime_basis"]}）' if r['runtime'] else '識別できず')
          + '。画像生成ツールを内蔵しているかは自分のツール一覧を優先する。ユーザーがあると言えばそれも数える')
    print('画面に画像が必要なとき、この順で取得元を探す（前のものがだめなら次へ）：')
    for k, line in enumerate(r['image_route'], 1):
        print(f'  {k}. {line}')
    print('  どれもだめならユーザーに何が足りないかを伝える。絵文字、手描き SVG、グレーのプレースホルダーは画像に数えない')
    if r['image_keys'] and not r['image_skills']:
        print(f'  環境に {"、".join(r["image_keys"])} があるが、本スキルは画像生成 API を直接は呼ばない。gen_image.py --via api を使える（--yes が必要）')
    have = [s for s, p in r['siblings'].items() if p]
    print('兄弟スキル：' + ('、'.join(have) if have else 'なし'))
    print('ツール：' + '  '.join(f'{k} {"✓" if v else "✗"}' for k, v in r['tools'].items()))
    missing = [(s, cmd) for s, cmd in SIBLINGS.items() if cmd and not r['siblings'][s]]
    if missing:
        print('足りなくても作業は止めない。今回の作業に関係するときは、納品時に 1 つ勧めれば十分：')
        for s, cmd in missing:
            print(f'  {s}：{cmd}')
    if not r['tools']['playwright(py)']:
        print('スクリーンショットと検査に必要：pip install playwright pillow && playwright install chromium')
    return 0


if __name__ == '__main__':
    sys.exit(main())
