#!/usr/bin/env python3
"""
learn.py — プロジェクトを 1 つこなすたびに、nop-design がこのユーザーを少しずつ理解していくための道具。

経験は 2 層：
  スキルと一緒に配布  references/experience.md —— 汎用的な発見（2 つのプロジェクトで再現した、または測定した）。誰にでも当てはまる。
                      リポジトリで手で編集する。このコマンドは書き込まない。
  このマシン専用      ~/.nop-design/experience.md（NOP_DESIGN_HOME で場所を変更可）—— このマシンのユーザーについて：
                      本人の言葉、好み、1 つのプロジェクトでしか見ていない観察。決して配布しない。

使い方：
  python3 scripts/learn.py [トピック…]           着手前：このユーザーの好み＋トピックに関係する経験を読む
  python3 scripts/learn.py add "…" --kind preference|observed|verified|superseded \
          --topics deck,color --evidence "本人の言葉／プロジェクト／ファイル／測定" [--do "次はどうするか"] [--project 名前]
  python3 scripts/learn.py harvest <プロジェクトディレクトリ>   完了後：証拠になるものと、記録すべきかの判断基準を一覧する
  python3 scripts/learn.py status
  python3 scripts/learn.py -- status            トピック名がちょうど add/harvest/status のときは -- で区切る

元の作者の別ツールにある `om learn`（MIT）から移植し、studio のコメントへの依存を外した。
"""

import argparse
import json
import os
import re
import sys
from datetime import date
from pathlib import Path

KINDS = {
    'preference': 'ユーザー本人が言ったこと——必ず本人の言葉を引用する。本人が撤回するまでこのユーザーには有効',
    'observed': '1 つのプロジェクトでしか見ていない——手がかりであって規則ではない',
    'verified': '2 つ以上のプロジェクトで再現した、または測定した——汎用的なものは最終的に references/experience.md へ',
    'superseded': 'もう成り立たない——項目は残し、何に置き換わったかを書く',
}

SKILL_ROOT = Path(__file__).resolve().parent.parent
SHIPPED = SKILL_ROOT / 'references' / 'experience.md'

HEAD = """# このマシンの経験（nop-design）

このマシンのプロジェクトから学んだこと。`learn.py add` が書き込み、手で直してもよい：項目が間違っていればその場で直し、
成り立たなくなったら kind を superseded に変えて理由を書く。スキルと一緒には配布しない。
"""


def home() -> Path:
    return Path(os.environ.get('NOP_DESIGN_HOME') or Path.home() / '.nop-design')


def local_file() -> Path:
    return home() / 'experience.md'


class LearnError(Exception):
    pass


def entries(path: Path, layer: str):
    """markdown ファイルの「## …」見出しとその本文で 1 項目。"""
    if not path.exists():
        return []
    out = []
    for block in re.split(r'\n(?=## )', path.read_text(encoding='utf-8')):
        if not block.startswith('## '):
            continue
        head = block.split('\n', 1)[0][3:].strip()
        m = re.search(r'·\s*(preference|observed|verified|superseded)\b', head)   # 手で直して末尾の「·」が抜けていても認識する
        kind = m.group(1) if m else ('shipped' if layer == 'shipped' else 'observed')
        t = re.search(r'topics?:\s*([^\n·]+)', head, re.I)
        tags = [x for x in re.split(r'[,，\s]+', t.group(1) if t else '') if x]
        idm = re.match(r'(L\d+)', head)
        out.append({'layer': layer, 'head': head, 'kind': kind, 'tags': tags,
                    'body': block.strip(), 'id': idm.group(1) if idm else None})
    return out


def recall(topics):
    want = [t.lower() for t in topics]

    def match(e):
        return not want or any(t in [x.lower() for x in e['tags']] or t in e['body'].lower() for t in want)

    local = entries(local_file(), 'local')
    shipped = entries(SHIPPED, 'shipped')
    prefs = [e for e in local if e['kind'] == 'preference']
    rest = [e for e in local if e['kind'] not in ('preference', 'superseded') and match(e)] + \
           [e for e in shipped if match(e)]
    on = f'（{"、".join(want)}）' if want else ''
    parts = []
    if prefs:
        parts.append(f'## このユーザーの好み（{len(prefs)} 件）——本人の言葉。撤回されるまで有効。'
                     f'注意：好みには適用範囲がある。特定の制作物だけと書かれたものを、すべてのデザインの既定に広げない\n\n'
                     + '\n\n'.join(e['body'] for e in prefs))
    else:
        parts.append(f'## このユーザーの好み：まだ記録がない（{local_file()}）')
    if rest:
        parts.append(f'## 過去のプロジェクトの経験{on}（{len(rest)} 件）——目の前のプロジェクトと項目が食い違えばプロジェクトを優先し、項目を直す\n\n'
                     + '\n\n'.join(('[このマシン] ' if e['layer'] == 'local' else '') + e['body'] for e in rest))
    else:
        parts.append(f'## 過去のプロジェクトの経験{on}：該当なし')
    return '\n\n'.join(parts)


def add_entry(kind, topics, text, evidence, todo=None, project=None):
    if kind not in KINDS:
        raise LearnError('learn.py add には --kind が必要：' + '|'.join(KINDS) + '\n' +
                         '\n'.join(f'  {k:<11} {v}' for k, v in KINDS.items()))
    tags = [x for x in re.split(r'[,，\s]+', topics or '') if x]
    if not tags:
        raise LearnError('learn.py add には --topics が必要（例 deck,color,direction）。ないと次に見つけられない')
    if not (text or '').strip():
        raise LearnError('learn.py add には発見を文章で書く必要がある：learn.py add "…" --kind … --topics … --evidence …')
    if not (evidence or '').strip():
        raise LearnError('learn.py add には --evidence が必要：本人の言葉、プロジェクトとファイル、測定結果——誰も確かめられない項目はただの噂')
    if kind == 'preference' and not re.search(r'[「“"]', text):
        raise LearnError('preference はユーザー本人の言葉を引用すること：「…」か "…" で囲む')
    f = local_file()
    f.parent.mkdir(parents=True, exist_ok=True)
    prev = f.read_text(encoding='utf-8') if f.exists() else HEAD
    n = 1 + max([0] + [int(e['id'][1:]) for e in entries(f, 'local') if e['id']])
    block = [f'## L{n} · {date.today().isoformat()} · {kind} · topics: {", ".join(tags)}', '',
             f'- {"本人の言葉" if kind == "preference" else "発見"}：{text.strip()}']
    if todo:
        block.append(f'- 次は：{todo.strip()}')
    block.append(f'- 証拠：{evidence.strip()}' + (f'（{project}）' if project else ''))
    f.write_text(prev.rstrip() + '\n\n' + '\n'.join(block) + '\n', encoding='utf-8')
    return f'記録した  L{n} → {f}'


def harvest(project: Path):
    if not project.is_dir():
        raise LearnError(f'ディレクトリではない：{project}')
    lines = [f'収穫  {project}']
    approved = project / 'direction-approved.md'
    if approved.exists():
        lines += ['', 'direction-approved.md（三方向性で本人が何を選び、どう言ったか——好みの最も直接的な証拠）：',
                  approved.read_text(encoding='utf-8').strip()[:3000]]
    directions = project / 'directions.md'
    if directions.exists():
        lines += ['', f'directions.md：{directions}（方向性カード。本人の選択と照らし、色だけでなく、どのロジック・どの強さに寄っているかを見る）']
    demos = sorted((project / 'design-demos').glob('dir-*.html')) if (project / 'design-demos').is_dir() else []
    if demos:
        lines.append(f'design-demos：完全な方向性 {len(demos)} 案' + ('（ほかにサムネイル thumbs.html あり）' if (project / 'design-demos' / 'thumbs.html').exists() else ''))
    ledger = home() / 'ledger.jsonl'
    if ledger.exists():
        mine = [l for l in ledger.read_text(encoding='utf-8').splitlines()
                if l.strip() and json.loads(l).get('project_dir') == str(project.resolve())]
        lines.append(f'外観台帳：このプロジェクト {len(mine)} 件' + ('' if mine else '——納品したのに記録していない？ design_lint.py ledger add を実行'))
    lines += ['', '会話で本人が言ったことも探す——一字一句そのまま引用する。', '',
              '3 つが同時に成り立つときだけ記録する：自明でない、次のプロジェクトで時間か回り道を減らせる、このプロジェクトで証拠が出た。そのうえで順に：',
              '  1. 反対のことを言っている項目はあるか？ まずそれを直す（learn.py が一覧する。ファイルを直接編集）。',
              '  2. 道具で捕まえられるか（design_lint.py のチェック 1 項目）？ 書き留めるのではなく、道具とそのテストを直す。',
              '  3. そうでなければ：learn.py add "…" --kind preference|observed --topics … --evidence "…" [--do "…"]。',
              '     本人の言葉は preference で、適用範囲を書く（「本人のカバーだけ」）。あなたが 1 つのプロジェクトで見たものは observed。',
              '  4. 2 つのプロジェクトで見た、または測定した、かつ誰にでも当てはまる（このユーザーの好みではない）？ 開発マシンで',
              '     スキルと一緒に配布する references/experience.md に書き、安定した部分は該当する reference に統合する。',
              f'このマシンの経験：{local_file()}']
    return '\n'.join(lines)


def status():
    f = local_file()
    local = entries(f, 'local')
    shipped = entries(SHIPPED, 'shipped')
    by = {k: sum(1 for e in local if e['kind'] == k) for k in KINDS}
    s = (f'このマシン {f}' + (f'（{len(local)} 件：好み {by["preference"]}、観察 {by["observed"]}、'
                        f'検証済み {by["verified"]}、置換済み {by["superseded"]}）' if f.exists() else '（まだない）'))
    return s + f'\nスキルと一緒に配布 {len(shipped)} 件、references/experience.md'


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):   # Windows の端末は既定で UTF-8 ではない
        try:
            stream.reconfigure(encoding='utf-8', errors='replace')
        except Exception:
            pass
    argv = list(sys.argv[1:] if argv is None else argv)
    try:
        if argv and argv[0] == '--':
            print(recall(argv[1:]))
        elif argv and argv[0] == 'add':
            p = argparse.ArgumentParser(prog='learn.py add')
            p.add_argument('text')
            p.add_argument('--kind', required=True)
            p.add_argument('--topics', required=True)
            p.add_argument('--evidence', default='')
            p.add_argument('--do', dest='todo')
            p.add_argument('--project')
            a = p.parse_args(argv[1:])
            print(add_entry(a.kind, a.topics, a.text, a.evidence, a.todo, a.project))
        elif argv and argv[0] == 'harvest':
            if len(argv) < 2:
                raise LearnError('使い方：learn.py harvest <プロジェクトディレクトリ>')
            print(harvest(Path(argv[1])))
        elif argv and argv[0] == 'status':
            print(status())
        else:
            print(recall(argv))
    except LearnError as e:
        print(str(e), file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
