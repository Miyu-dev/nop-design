#!/bin/bash
# sfx-cues.sh — cue 表に従って無音の動画に SFX を打つ（B00 の b-roll の実戦から得たもの、2026-07-17）
#
# 使い方：bash sfx-cues.sh <無音の動画.mp4> <cue 表.tsv> <出力.mp4> [--dur=秒]
#
# cue 表の形式（TSV。# で始まる行はコメント）：
#   秒数<TAB>sfx のパス（絶対パス、または $NOP_DESIGN_SFX_DIR からの相対。既定 assets/audio/sfx/）<TAB>音量 dB
#   nop-design は効果音ファイルを同梱しない：使用許諾のある自分の音源を置くこと（assets/audio/README.md を参照）
#   例：63.0	impact/brand-stamp.mp3	-13
#
# 音量の目安（ナレーションの下に軽い SFX を敷く場合）：whoosh 系 -16 / tick 系 -15 / impact 系 -12。アニメーションだけの完成品なら全体を +4dB してよい
# cue の密度は audio-design-rules.md のレシピを参照（b-roll の下敷きなら ≈1 個/9s。構造上の節目にだけ打つ）

set -e
SFX_DIR="${NOP_DESIGN_SFX_DIR:-$(cd "$(dirname "$0")/.." && pwd)/assets/audio/sfx}"
IN="${1:?使い方: bash sfx-cues.sh in.mp4 cues.tsv out.mp4 [--dur=210]}"
TABLE="${2:?cue 表がない}"
OUT="${3:?出力パスがない}"
DUR=""
for a in "$@"; do case "$a" in --dur=*) DUR="${a#*=}";; esac; done
[ -z "$DUR" ] && DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN" | cut -d. -f1)

INPUTS=(-i "$IN")
FILTER=""; MIX=""; i=1
while IFS=$'\t' read -r t f db || [ -n "$t" ]; do
  [ -z "$t" ] && continue
  case "$t" in \#*) continue;; esac
  case "$f" in /*|[A-Za-z]:*) SRC="$f";; *) SRC="$SFX_DIR/$f";; esac
  [ ! -f "$SRC" ] && { echo "✗ SFX が存在しない: $SRC（nop-design は効果音を同梱しない。assets/audio/README.md を参照）"; exit 1; }
  INPUTS+=(-i "$SRC")
  case "$t" in *[!0-9.]*) echo "✗ 秒数が数値ではない: $t"; exit 1;; esac
  ms=$(awk -v t="$t" 'BEGIN { printf "%d", t*1000 }')
  FILTER+="[$i:a]adelay=${ms}:all=1,volume=${db}dB[s$i];"
  MIX+="[s$i]"
  i=$((i+1))
done < "$TABLE"
N=$((i-1))
[ "$N" = "0" ] && { echo "✗ cue 表が空"; exit 1; }

ffmpeg -y -loglevel error "${INPUTS[@]}" \
  -filter_complex "${FILTER}${MIX}amix=inputs=${N}:normalize=0,apad=whole_dur=${DUR}[aout]" \
  -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 192k -shortest "$OUT"

echo "✓ ${N} 個の cue → $OUT"
