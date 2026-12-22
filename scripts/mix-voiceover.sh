#!/usr/bin/env bash
# mix-voiceover.sh · Mix voiceover (main voice track) + optional BGM into an MP4
#
# Usage:
#   bash mix-voiceover.sh <video.mp4> --voiceover=<voice.mp3> [options]
#
# Required:
#   --voiceover=<path>    Path to voiceover mp3 (main voice track, from narrate-pipeline.mjs)
#
# Optional:
#   --bgm=<path>          BGM mp3 path (overrides --bgm-mood)
#   --bgm-mood=<name>     Pick bgm-<name>.mp3 from $NOP_DESIGN_AUDIO_DIR (default assets/audio/; nop-design ships no audio)
#   --bgm-volume=<0-1>    BGM の固定音量。既定 0.18（ナレーションに対する比）
#   --no-ducking          sidechain ducking を切る（既定は有効：ナレーションが鳴っている間は BGM が自動で下がる）
#   --voice-volume=<0-2>  ナレーションの音量倍率。既定 1.0
#   --out=<path>          出力パス。既定 <input>-voiced.mp4
#
# Behavior:
#   - 映像ストリームは stream copy（再エンコードしないので速い）
#   - ナレーションは常に主トラックで必須。BGM は任意
#   - 既定で ducking 有効：ナレーション中は BGM を約 -10dB 下げ、止まると戻す
#   - 出力の長さ = 映像の長さ（ナレーション/BGM が短ければ末尾を無音で埋め、長ければ切る）
#
# Examples:
#   bash mix-voiceover.sh anim.mp4 --voiceover=narration/voiceover.mp3
#   bash mix-voiceover.sh anim.mp4 --voiceover=v.mp3 --bgm-mood=educational
#   bash mix-voiceover.sh anim.mp4 --voiceover=v.mp3 --bgm=~/Music/song.mp3 --bgm-volume=0.12
#   bash mix-voiceover.sh anim.mp4 --voiceover=v.mp3 --bgm-mood=tech --no-ducking
#
set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
ASSETS_DIR="${NOP_DESIGN_AUDIO_DIR:-$SCRIPT_DIR/../assets/audio}"

INPUT=""
VOICEOVER=""
BGM=""
BGM_MOOD=""
BGM_VOLUME="0.18"
VOICE_VOLUME="1.0"
DUCKING="1"
OUTPUT=""

for arg in "$@"; do
  case "$arg" in
    --voiceover=*)    VOICEOVER="${arg#*=}" ;;
    --bgm=*)          BGM="${arg#*=}" ;;
    --bgm-mood=*)     BGM_MOOD="${arg#*=}" ;;
    --bgm-volume=*)   BGM_VOLUME="${arg#*=}" ;;
    --voice-volume=*) VOICE_VOLUME="${arg#*=}" ;;
    --no-ducking)     DUCKING="0" ;;
    --out=*)          OUTPUT="${arg#*=}" ;;
    -*)               echo "不明な引数：$arg" >&2; exit 1 ;;
    *)                INPUT="$arg" ;;
  esac
done

if [ -z "$INPUT" ] || [ ! -f "$INPUT" ]; then
  echo "Usage: bash mix-voiceover.sh <video.mp4> --voiceover=<v.mp3> [--bgm=<b.mp3> | --bgm-mood=<name>]" >&2
  exit 1
fi
if [ -z "$VOICEOVER" ] || [ ! -f "$VOICEOVER" ]; then
  echo "✗ --voiceover=<path> がない" >&2
  exit 1
fi

# BGM の取得元を解決
if [ -z "$BGM" ] && [ -n "$BGM_MOOD" ]; then
  BGM="$ASSETS_DIR/bgm-${BGM_MOOD}.mp3"
fi
if [ -n "$BGM" ] && [ ! -f "$BGM" ]; then
  echo "✗ BGM ファイルが存在しない: $BGM" >&2
  echo "  nop-design は BGM を同梱しない：--bgm=<自分のファイル> を使うか、bgm-<mood>.mp3 を $ASSETS_DIR に置く（assets/audio/README.md を参照）" >&2
  echo "  使える mood: $(ls "$ASSETS_DIR" 2>/dev/null | grep -E '^bgm-.*\.mp3$' | sed 's/^bgm-//;s/\.mp3$//' | tr '\n' ' ')" >&2
  exit 1
fi

# 出力パス
if [ -z "$OUTPUT" ]; then
  base="${INPUT%.*}"
  OUTPUT="${base}-voiced.mp4"
fi

# 映像の長さ（apad による末尾の無音埋めと終わりのフェードアウトの両方で使う）
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$INPUT") || {
  echo "✗ 映像の長さを読めない（ffprobe が必要）: $INPUT" >&2
  exit 1
}
FADE_ST=$(awk -v d="$DUR" 'BEGIN{printf "%.3f", d-0.5}')

echo "─ mix-voiceover ──────────────"
echo "  映像:     $INPUT"
echo "  ナレーション: $VOICEOVER (vol=$VOICE_VOLUME)"
if [ -n "$BGM" ]; then
  echo "  BGM:      $BGM (vol=$BGM_VOLUME, ducking=$DUCKING)"
else
  echo "  BGM:      （なし）"
fi
echo "  出力:     $OUTPUT"
echo "──────────────────────────────"

# ── ffmpeg filter graph ─────────────────────────────────────
if [ -z "$BGM" ]; then
  # ナレーションのみ（ナレーションが映像より短ければ末尾を映像の長さまで無音で埋める）
  ffmpeg -y -i "$INPUT" -i "$VOICEOVER" \
    -filter_complex "[1:a]volume=${VOICE_VOLUME},apad=whole_dur=${DUR}[a]" \
    -map 0:v -map "[a]" \
    -c:v copy -c:a aac -b:a 192k -shortest \
    "$OUTPUT"
elif [ "$DUCKING" = "1" ]; then
  # ナレーション + BGM + sidechain ducking
  # 注意 1：[voice] は asplit で 2 系統に分ける——sidechaincompress と amix がそれぞれ 1 系統ずつ消費する。
  #   1 つの label は 1 回しか消費できず、使い回すとそのまま Invalid argument になる。
  # 注意 2：ナレーションは先に apad で映像の長さまで伸ばしてから amix に入れる（duration=first は 1 系統目が基準）。
  #   そうしないとナレーションが止まった瞬間に BGM も切られ、動画の後半が無音になる。
  ffmpeg -y -i "$INPUT" -i "$VOICEOVER" -i "$BGM" \
    -filter_complex "
      [1:a]volume=${VOICE_VOLUME},apad=whole_dur=${DUR},asplit=2[voice_sc][voice_mix];
      [2:a]volume=${BGM_VOLUME},aloop=loop=-1:size=2e9[bgm_lo];
      [bgm_lo][voice_sc]sidechaincompress=threshold=0.04:ratio=8:attack=5:release=300:makeup=1[bgm_ducked];
      [voice_mix][bgm_ducked]amix=inputs=2:duration=first:dropout_transition=0,apad=whole_dur=${DUR},afade=t=out:st=${FADE_ST}:d=0.5:curve=tri[a]
    " \
    -map 0:v -map "[a]" \
    -c:v copy -c:a aac -b:a 192k -shortest \
    "$OUTPUT"
else
  # ナレーション + BGM の固定ミックス（ナレーションは先に映像の長さまで埋め、BGM は aloop で全編を満たす）
  ffmpeg -y -i "$INPUT" -i "$VOICEOVER" -i "$BGM" \
    -filter_complex "
      [1:a]volume=${VOICE_VOLUME},apad=whole_dur=${DUR}[voice];
      [2:a]volume=${BGM_VOLUME},aloop=loop=-1:size=2e9[bgm];
      [voice][bgm]amix=inputs=2:duration=first:dropout_transition=0,apad=whole_dur=${DUR}[a]
    " \
    -map 0:v -map "[a]" \
    -c:v copy -c:a aac -b:a 192k -shortest \
    "$OUTPUT"
fi

echo "✓ 完了：$OUTPUT"
