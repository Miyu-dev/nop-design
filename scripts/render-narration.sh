#!/usr/bin/env bash
# render-narration.sh · 一括処理：HTML の解説アニメーション → 最終 MP4（ナレーション付き）
#
# パイプライン：
#   1. render-video.js  無音の MP4 を録画（timeline.totalDuration に従う）
#   2. mix-voiceover.sh voiceover.mp3 をミックス（BGM は任意）
#   3. <basename>-narrated.mp4 を出力
#
# Usage:
#   bash render-narration.sh <html> --timeline=<path> [options]
#
# Required:
#   <html>                解説アニメーションの HTML（NarrationStage を埋め込み、recording モードで rAF が自走すること）
#   --timeline=<path>     timeline.json のパス（totalDuration と voiceover.mp3 のパスを自動で読む）
#
# Optional:
#   --bgm-mood=<name>     BGM プリセット：$NOP_DESIGN_AUDIO_DIR/bgm-<name>.mp3 を読む（既定 assets/audio/。nop-design は音源を同梱しない）
#   --bgm=<path>          任意の BGM ファイル
#   --bgm-volume=<0-1>    BGM の固定音量。既定 0.18
#   --no-ducking          sidechain ducking を切る
#   --keep-silent         中間生成物（無音 MP4）を残す。デバッグ用
#   --seek                render-video-seek.js でフレームごとに seek してレンダリング（本物の 60fps・決定的・黒フレームなし）
#   --seek-fps=<n>        seek レンダリングのフレームレート。既定 60。--seek と併用
#   --out=<path>          出力パス。既定 <html-basename>-narrated.mp4
#   --width=<px>          動画の幅（既定 1920）
#   --height=<px>         動画の高さ（既定 1080）
#
# Examples:
#   bash render-narration.sh demo.html --timeline=_narration/timeline.json
#   bash render-narration.sh demo.html --timeline=_narration/timeline.json --bgm-mood=educational
#
set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SKILL_ROOT="$SCRIPT_DIR/.."

HTML=""
TIMELINE=""
BGM_MOOD=""
BGM=""
BGM_VOLUME="0.18"
NO_DUCKING=""
KEEP_SILENT=""
USE_SEEK=""
SEEK_FPS="60"
OUT=""
WIDTH="1920"
HEIGHT="1080"

for arg in "$@"; do
  case "$arg" in
    --timeline=*)    TIMELINE="${arg#*=}" ;;
    --bgm-mood=*)    BGM_MOOD="${arg#*=}" ;;
    --bgm=*)         BGM="${arg#*=}" ;;
    --bgm-volume=*)  BGM_VOLUME="${arg#*=}" ;;
    --no-ducking)    NO_DUCKING="--no-ducking" ;;
    --keep-silent)   KEEP_SILENT="1" ;;
    --seek)          USE_SEEK="1" ;;
    --seek-fps=*)    SEEK_FPS="${arg#*=}" ;;
    --out=*)         OUT="${arg#*=}" ;;
    --width=*)       WIDTH="${arg#*=}" ;;
    --height=*)      HEIGHT="${arg#*=}" ;;
    -*)              echo "不明な引数：$arg" >&2; exit 1 ;;
    *)               HTML="$arg" ;;
  esac
done

if [ -z "$HTML" ] || [ ! -f "$HTML" ]; then
  echo "Usage: bash render-narration.sh <html> --timeline=<path> [options]" >&2
  exit 1
fi
if [ -z "$TIMELINE" ] || [ ! -f "$TIMELINE" ]; then
  echo "✗ --timeline=<path> がない（timeline.json は narrate-pipeline.mjs が生成する）" >&2
  exit 1
fi

# ── timeline.json から totalDuration と voiceover のパスを読む ──
TIMELINE_DIR="$(cd "$(dirname "$TIMELINE")" && pwd)"
TOTAL_DURATION=$(node -e "console.log(JSON.parse(require('fs').readFileSync('$TIMELINE','utf8')).totalDuration)")
VOICEOVER_REL=$(node -e "console.log(JSON.parse(require('fs').readFileSync('$TIMELINE','utf8')).voiceover || 'voiceover.mp3')")
VOICEOVER="$TIMELINE_DIR/$VOICEOVER_REL"

if [ ! -f "$VOICEOVER" ]; then
  echo "✗ voiceover.mp3 が存在しない: $VOICEOVER" >&2
  exit 1
fi

# 録画時間 = 総時間 + 1s の安全マージン
RECORD_DURATION=$(node -e "console.log(Math.ceil($TOTAL_DURATION + 1))")

HTML_ABS="$(cd "$(dirname "$HTML")" && pwd)/$(basename "$HTML")"
HTML_DIR="$(dirname "$HTML_ABS")"
HTML_BASE="$(basename "$HTML" .html)"
SILENT_MP4="$HTML_DIR/$HTML_BASE.mp4"

if [ -z "$OUT" ]; then
  OUT="$HTML_DIR/$HTML_BASE-narrated.mp4"
fi

echo "═══ render-narration ═══════════════════"
echo "  HTML:        $HTML_ABS"
echo "  Timeline:    $TIMELINE"
echo "  Voiceover:   $VOICEOVER"
echo "  Total dur:   ${TOTAL_DURATION}s (録画 ${RECORD_DURATION}s)"
echo "  サイズ:      ${WIDTH}×${HEIGHT}"
[ -n "$BGM_MOOD" ] && echo "  BGM mood:    $BGM_MOOD"
[ -n "$BGM" ] && echo "  BGM:         $BGM"
echo "  最終出力:    $OUT"
echo "════════════════════════════════════════"

# ── Step 1: 無音 MP4 を録画 ──────────────────────
echo ""
if [ -n "$USE_SEEK" ]; then
  echo "▸ Step 1/2 · HTML アニメーションをフレームごとに seek してレンダリング (無音 · ${SEEK_FPS}fps 決定的)"
  NODE_PATH=$(npm root -g) node "$SCRIPT_DIR/render-video-seek.js" "$HTML_ABS" \
    --duration="$RECORD_DURATION" \
    --fps="$SEEK_FPS" \
    --width="$WIDTH" \
    --height="$HEIGHT"
else
  echo "▸ Step 1/2 · HTML アニメーションを録画 (無音)"
  NODE_PATH=$(npm root -g) node "$SCRIPT_DIR/render-video.js" "$HTML_ABS" \
    --duration="$RECORD_DURATION" \
    --width="$WIDTH" \
    --height="$HEIGHT"
fi

if [ ! -f "$SILENT_MP4" ]; then
  echo "✗ 無音 MP4 が生成されなかった: $SILENT_MP4" >&2
  exit 1
fi

# ── Step 2: ナレーションをミックス ──────────────────────
echo ""
echo "▸ Step 2/2 · ナレーションをミックス"
MIX_ARGS=("$SILENT_MP4" "--voiceover=$VOICEOVER" "--out=$OUT")
[ -n "$BGM_MOOD" ] && MIX_ARGS+=("--bgm-mood=$BGM_MOOD")
[ -n "$BGM" ]      && MIX_ARGS+=("--bgm=$BGM")
[ -n "$BGM_MOOD$BGM" ] && MIX_ARGS+=("--bgm-volume=$BGM_VOLUME")
[ -n "$NO_DUCKING" ] && MIX_ARGS+=("$NO_DUCKING")

bash "$SCRIPT_DIR/mix-voiceover.sh" "${MIX_ARGS[@]}"

# 中間生成物を片付ける
if [ -z "$KEEP_SILENT" ]; then
  rm -f "$SILENT_MP4"
fi

echo ""
echo "✓ 完了: $OUT"
[ -n "$KEEP_SILENT" ] && echo "  (中間生成物を保持: $SILENT_MP4)"
