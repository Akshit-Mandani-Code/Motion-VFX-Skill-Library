#!/usr/bin/env sh
# Usage: sh examples/ffmpeg/process_video.sh input.mp4 output.mp4
# Creates a scaled, gently graded output with a fade-in and fade-out.
set -eu
if [ "$#" -ne 2 ]; then
  echo "Usage: $0 INPUT_VIDEO OUTPUT_VIDEO" >&2
  exit 2
fi
INPUT=$1
OUTPUT=$2
if [ ! -f "$INPUT" ]; then
  echo "Input file not found: $INPUT" >&2
  exit 1
fi
ffmpeg -hide_banner -y -i "$INPUT" \
  -vf "scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,eq=contrast=1.04:saturation=1.08,fade=t=in:st=0:d=0.6,fade=t=out:st=4:d=0.6" \
  -af "afade=t=in:st=0:d=0.25,afade=t=out:st=4:d=0.5" \
  -c:v libx264 -pix_fmt yuv420p -crf 20 -preset medium \
  -c:a aac -b:a 192k -movflags +faststart "$OUTPUT"
