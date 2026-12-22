#!/bin/bash
# verify-video.sh — レンダリング成果物側の厳格なチェック（PASS/FAIL。エージェントの目視に頼らない）
#
# チェック項目：解像度/fps、長さの誤差、audio stream の有無、先頭と末尾の黒フレーム、LUFS ラウドネス、ファイルサイズ
# 合成側のチェック（lint/layout/motion/contrast）は別の手段で行う。このスクリプトは成果物だけを見る。
#
# Usage:
#   bash verify-video.sh video.mp4 [--duration=10] [--fps=60] [--width=1920] [--height=1080]
#                        [--no-audio]        # 音声がないと明示された中間生成物。audio とラウドネスのチェックを飛ばす
#                        [--allow-black-open] # 冒頭を意図的に黒で始めるとき、冒頭の黒フレームチェックを飛ばす
#
# Exit code: 0 = すべて PASS；1 = FAIL あり

set -u
FILE="${1:-}"
if [ -z "$FILE" ] || [ ! -f "$FILE" ]; then
  echo "Usage: bash verify-video.sh video.mp4 [--duration=N] [--fps=N] [--width=N] [--height=N] [--no-audio] [--allow-black-open]"
  exit 1
fi
shift || true

EXP_DURATION=""; EXP_FPS=""; EXP_W=""; EXP_H=""; NO_AUDIO=0; ALLOW_BLACK_OPEN=0
for a in "$@"; do
  case "$a" in
    --duration=*) EXP_DURATION="${a#*=}" ;;
    --fps=*)      EXP_FPS="${a#*=}" ;;
    --width=*)    EXP_W="${a#*=}" ;;
    --height=*)   EXP_H="${a#*=}" ;;
    --no-audio)   NO_AUDIO=1 ;;
    --allow-black-open) ALLOW_BLACK_OPEN=1 ;;
  esac
done

FAILS=0
pass() { echo "  ✓ PASS  $1"; }
fail() { echo "  ✗ FAIL  $1"; FAILS=$((FAILS+1)); }
warn() { echo "  ⚠ WARN  $1"; }

echo "▸ verify-video: $FILE"

# ---------- 基本のストリーム情報 ----------
INFO=$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height,avg_frame_rate -show_entries format=duration,size -of default=noprint_wrappers=1 "$FILE" 2>/dev/null)
W=$(echo "$INFO" | grep '^width=' | cut -d= -f2)
H=$(echo "$INFO" | grep '^height=' | cut -d= -f2)
FPS_RAW=$(echo "$INFO" | grep '^avg_frame_rate=' | cut -d= -f2)
DUR=$(echo "$INFO" | grep '^duration=' | cut -d= -f2)
SIZE=$(echo "$INFO" | grep '^size=' | cut -d= -f2)
# ffprobe の値（例 "60/1"）を eval せず、数値の割り算だけで計算する
FPS=$(printf '%s' "${FPS_RAW:-0}" | awk -F/ '/^[0-9.]+(\/[0-9.]+)?$/ { if (NF==2 && $2+0==0) { print 0 } else if (NF==2) { printf "%.2f", $1/$2 } else { printf "%.2f", $1 } ; ok=1 } END { if (!ok) print "?" }')

[ -z "$W" ] && { fail "映像ストリームを読めない（ファイル破損または動画ではない）"; echo "✗ FAIL 1 件"; exit 1; }
echo "  info: ${W}x${H} · ${FPS}fps · ${DUR%.*}s · $((SIZE/1024))KB"

# ---------- 解像度 / fps ----------
if [ -n "$EXP_W" ]; then
  [ "$W" = "$EXP_W" ] && [ "$H" = "$EXP_H" ] && pass "解像度 ${W}x${H}" || fail "解像度 ${W}x${H}、期待値 ${EXP_W}x${EXP_H}"
fi
if [ -n "$EXP_FPS" ]; then
  python3 -c "import sys; a,b=map(float,sys.argv[1:]); sys.exit(0 if abs(a-b)<=0.5 else 1)" "$FPS" "$EXP_FPS" 2>/dev/null && pass "フレームレート ${FPS}fps" || fail "フレームレート ${FPS}fps、期待値 ${EXP_FPS}fps"
fi

# ---------- 長さの誤差（±2% と ±0.2s の大きい方）----------
if [ -n "$EXP_DURATION" ]; then
  python3 -c "
import sys
d,e=map(float,sys.argv[1:])
tol=max(e*0.02,0.2)
sys.exit(0 if abs(d-e)<=tol else 1)" "$DUR" "$EXP_DURATION" 2>/dev/null && pass "長さ ${DUR%.*}s（期待値 ${EXP_DURATION}s）" || fail "長さ ${DUR}s、期待値 ${EXP_DURATION}s（許容 2%）"
fi

# ---------- audio stream ----------
HAS_AUDIO=$(ffprobe -v error -select_streams a -show_entries stream=codec_type -of csv=p=0 "$FILE" 2>/dev/null | head -1)
if [ "$NO_AUDIO" = "1" ]; then
  [ -z "$HAS_AUDIO" ] && pass "音声トラックなし（--no-audio の中間生成物）" || warn "--no-audio と宣言したが音声トラックがある"
else
  if [ -n "$HAS_AUDIO" ]; then
    pass "audio stream あり"
    # ---------- LUFS ラウドネス（完成品の目安 -14 LUFS ±4）----------
    LUFS=$(ffmpeg -i "$FILE" -af loudnorm=print_format=summary -f null - 2>&1 | grep 'Input Integrated' | grep -oE '\-?[0-9]+\.?[0-9]*')
    if [ -n "$LUFS" ]; then
      python3 -c "import sys; sys.exit(0 if -18<=float(sys.argv[1])<=-10 else 1)" "$LUFS" 2>/dev/null \
        && pass "ラウドネス ${LUFS} LUFS（目標範囲 -18~-10）" \
        || warn "ラウドネス ${LUFS} LUFS が -14±4 の範囲から外れている。ミックスのゲインを確認"
    fi
  else
    fail "audio stream なし——動画の既定の納品形態は音声付きの MP4。無音は半製品（意図的に無音なら --no-audio）"
  fi
fi

# ---------- 先頭と末尾の黒フレーム ----------
BLACK=$(ffmpeg -i "$FILE" -vf "blackdetect=d=0.1:pix_th=0.10" -an -f null - 2>&1 | grep -oE 'black_start:[0-9.]+ black_end:[0-9.]+' )
if [ -n "$BLACK" ]; then
  HEAD_BLACK=$(echo "$BLACK" | awk -F'[: ]' '$2<0.3{print}' | head -1)
  TOTAL=${DUR%.*}
  TAIL_BLACK=$(echo "$BLACK" | awk -F'[: ]' -v t="$TOTAL" '$4>t-0.3{print}' | head -1)
  if [ -n "$HEAD_BLACK" ] && [ "$ALLOW_BLACK_OPEN" = "0" ]; then
    fail "冒頭に黒フレーム（$HEAD_BLACK）——録画開始位置のずれの典型的な症状。意図的に黒で始めるなら --allow-black-open"
  else
    [ -n "$HEAD_BLACK" ] && pass "冒頭の黒（--allow-black-open で宣言済み）"
  fi
  [ -n "$TAIL_BLACK" ] && fail "末尾に黒フレーム（$TAIL_BLACK)——ループの巻き戻りや録画しすぎの典型的な症状"
  [ -z "$HEAD_BLACK" ] && [ -z "$TAIL_BLACK" ] && warn "途中に黒フレームの区間がある（意図的なトランジションなら無視してよい）：$(echo "$BLACK" | head -2 | tr '\n' ' ')"
else
  pass "黒フレームなし"
fi

# ---------- 集計 ----------
echo ""
if [ "$FAILS" = "0" ]; then
  echo "◇ verify-video: すべて PASS"
  exit 0
else
  echo "✗ verify-video: FAIL ${FAILS} 件"
  exit 1
fi
