#!/bin/bash
# sheet.sh out.jpg t1 t2 ... : review stills side by side (3 browsers at once)
OUT=$1; shift; HERE=$(cd "$(dirname "$0")/.." && pwd); LIB=${LIB:-/root/lemo-opuscar}; T=$(mktemp -d); export LEMO_ANGLE=swiftshader
A=("$@"); for w in 0 1 2; do S=(); for ((i=w;i<${#A[@]};i+=3)); do S+=("${A[i]}"); done; [ ${#S[@]} -gt 0 ] && (cd "$LIB" && node core/render/still.mjs "$HERE" "${S[@]}" --size 1080x1920 --out "$T" 2>&1 | grep -vE 'ms$|WebGL|GL Driver') & done; wait
I=(); F=""; n=0; for t in "${A[@]}"; do I+=(-i "$T/t_$t.jpg"); F+="[$n]scale=${W:-480}:-1[v$n];"; n=$((n+1)); done; for ((i=0;i<n;i++)); do F+="[v$i]"; done
if [ $n -gt 1 ]; then ffmpeg -v error -y "${I[@]}" -filter_complex "${F}hstack=$n" "$OUT"; else cp "$T/t_${A[0]}.jpg" "$OUT"; fi
