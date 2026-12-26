#!/bin/sh
# master.sh mix.wav master.wav : gain to -14 LUFS with a 4x oversampled limiter that keeps true peaks under about -2 dBTP
set -e
lufs() { ffmpeg -hide_banner -nostats -i "$1" -af ebur128 -f null - 2>&1 | grep -E '^ +I:' | tail -1 | awk '{print $2}'; }
G=$(lufs "$1" | awk '{print -14-$1}')
for i in 1 2 3; do
  ffmpeg -v error -y -i "$1" -af "volume=${G}dB,aresample=192000,alimiter=limit=0.64:attack=2:release=60:level=false:latency=true,aresample=48000" -c:a pcm_s24le "$2"
  G=$(echo "$G $(lufs "$2")" | awk '{print $1-14-$2}')
done
