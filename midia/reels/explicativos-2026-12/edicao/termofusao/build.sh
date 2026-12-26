#!/bin/sh
# One command: picture + sound -> termofusao.mp4. Needs the Lemo-Opuscar library (LIB, with its voice tier), earshot and ffmpeg 7+.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
export LIB=${LIB:-/root/lemo-opuscar} LEMO_ANGLE=${LEMO_ANGLE:-swiftshader}
EPY=${EPY:-$(uv tool dir)/earshot/bin/python}
mkdir -p "$HERE/out"
[ -f "$HERE/voz/dur.json" ] || (cd "$LIB" && .venv/bin/python core/tts/tts.py "$HERE/lines.json" "$HERE/voz")
node "$HERE/tools/events.mjs" "$HERE"
"$EPY" "$HERE/mix.py"
sh "$HERE/tools/master.sh" "$HERE/out/mix.wav" "$HERE/out/master.wav"
node "$HERE/tools/video_png.mjs" "$HERE" --fps 24 --workers 4 --size 1080x1920
ffmpeg -v error -y -i "$HERE/out/video.mp4" -i "$HERE/out/master.wav" -map 0:v -map 1:a -pix_fmt yuv420p -c:v libx264 -preset slow -crf 17 -c:a aac -b:a 256k -t 30 -movflags +faststart "$HERE/termofusao.mp4"
