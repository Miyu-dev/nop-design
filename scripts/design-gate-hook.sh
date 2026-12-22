#!/bin/bash
# design-gate-hook.sh — PreToolUse(Bash) hook：長尺レンダリングの前にデザインの手順の gate ファイルを確認する
#
# 鉄則の背景（2026-07-17 に確立）：nop-design はデザインの前に必ず ① 資産プロトコル（brand-spec.md）
# ② 3 方向の実際のビジュアルをユーザーに選んでもらう（direction-approved.md に選択または免除の理由を記録）。
# B00（210 秒）の実測：方向の確認を飛ばして全編をレンダリング → 全編やり直し。この hook は教訓を機械的な制約にする：
# **長さ 45 秒以上の合成で direction-approved.md がなければレンダリングさせない**——長尺のやり直しの代償は、一度止まる手間よりはるかに大きい。
#
# 通す条件（いずれか）：
#   - 合成の長さが 45s 未満、または判定できない（短尺/実験は摩擦を小さく。SKILL.md の gate の約束事で縛る）
#   - プロジェクトのディレクトリ（または 2 つ上まで）に direction-approved.md がある
#   - コマンドに SKIP_DESIGN_GATE=1 を明示している（ユーザーが飛ばすと明言したときに使う。監査可能）
#
# 安全上の宣言：この hook は**スキルが自動でインストールすることはない**——SKILL.md/README には settings.json に書き込む
# 指示は一切なく、あなたが手動で settings.json に設定したときだけ有効になる。振る舞いの上限：該当する長尺のレンダリングコマンドを exit 2 で
# 止めて理由を表示するだけ。ネットワーク通信、ファイルの書き込み、削除はしない。リポジトリ直下の SECURITY.md を参照。
#
# settings.json の設定：PreToolUse / matcher "Bash" / command にこのスクリプトを指定

INPUT=$(cat)
CMD=$(printf '%s' "$INPUT" | python3 -c "import json,sys;print(json.load(sys.stdin).get('tool_input',{}).get('command',''))" 2>/dev/null)
CWD=$(printf '%s' "$INPUT" | python3 -c "import json,sys;print(json.load(sys.stdin).get('cwd',''))" 2>/dev/null)

# コマンドについて話すだけのコマンド（echo/grep など）はそのまま通す。ただのテキストでの誤爆を防ぐ（QA Bug1）
FIRST=$(echo "$CMD" | sed -E 's/^[[:space:]]*//' | cut -d' ' -f1)
case "$FIRST" in echo|printf|grep|cat|ls|head|tail|wc|sed|awk) exit 0;; esac
# レンダリングコマンドだけを対象にする（npm run render と長尺の解説動画のレンダリングを含む）
echo "$CMD" | grep -qE "hyperframes(@[0-9.]+)? +render|render-video(-seek)?\.js|render-narration\.sh|npm +run +render\b" || exit 0
# 明示的なスキップ（監査可能な非常口）
echo "$CMD" | grep -q "SKIP_DESIGN_GATE=1" && exit 0

# プロジェクトのディレクトリを特定：コマンド中の cd の行き先 > hook の cwd
DIR="$CWD"
CDDIR=$(echo "$CMD" | grep -oE 'cd +"[^"]+"|cd +[^ &;]+' | head -1 | sed -E 's/^cd +//; s/"//g')
[ -n "$CDDIR" ] && [ -d "$CDDIR" ] && DIR="$CDDIR"

# 合成の長さを取る：index.html の data-duration を読む。render-video-seek は --duration 引数を読む
DUR=""
D_ARG=$(echo "$CMD" | grep -oE '\-\-duration=[0-9]+' | head -1 | cut -d= -f2)
[ -n "$D_ARG" ] && DUR="$D_ARG"
if [ -z "$DUR" ] && [ -f "$DIR/index.html" ]; then
  DUR=$(grep -oE 'data-duration="[0-9.]+"' "$DIR/index.html" | head -1 | grep -oE '[0-9.]+' | cut -d. -f1)
fi
# 長さを判定できない、または短尺 → 通す
[ -z "$DUR" ] && exit 0
[ "$DUR" -lt 45 ] 2>/dev/null && exit 0

# 長尺：gate ファイルを探す（プロジェクトのディレクトリと 2 つ上まで）
for d in "$DIR" "$DIR/.." "$DIR/../.."; do
  [ -f "$d/direction-approved.md" ] && exit 0
done

cat >&2 << EOF
🛑 デザイン手順の gate：この合成の長さは ${DUR}s（45s 以上の長尺）だが、プロジェクト内に direction-approved.md が見つからない。
nop-design の鉄則：長尺のレンダリング前に「3 方向の実際のビジュアルをユーザーに選んでもらう」ことを済ませ（またはユーザーが明示的に免除し）、選択/免除の記録をプロジェクトのディレクトリの direction-approved.md に書くこと（内容：どの案を見せたか、スクリーンショットのパス、ユーザーが選んだときの言葉そのまま）。
揃えてから再レンダリングする。ユーザーがその場で飛ばすと明言したときは、コマンドの前に SKIP_DESIGN_GATE=1 を付けて明示的に通す。
（根拠：2026-07-17 の B00 の実測。方向の確認を飛ばして 210s の全編をレンダリング → 全編のビジュアルをやり直し）
EOF
exit 2
