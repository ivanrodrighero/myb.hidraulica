#!/bin/sh
# filme (30 s) + logo de canto + cartão final (3 s) -> reel de 33 s. Rode antes: node marca.js
# Usa ../<filme>/out/ se o filme foi refeito com build.sh; senão, o mp4 sem logo guardado na pasta do filme.
set -e; cd "$(dirname "$0")"
um() { V=../$1/$1.mp4; A=$V; [ -f ../$1/out/video.mp4 ] && [ -f ../$1/out/master.wav ] && V=../$1/out/video.mp4 && A=../$1/out/master.wav
ffmpeg -v error -y -i "$V" -loop 1 -t 30 -framerate 24 -i tmp/canto.png -framerate 24 -i tmp/c_%03d.png -i "$A" -i tmp/card.wav -filter_complex \
"[1]format=rgba,fade=in:st=0.1:d=0.4:alpha=1,fade=out:st=27.5:d=0.3:alpha=1[l];[0:v][l]overlay=0:0:shortest=0,trim=0:30,setpts=PTS-STARTPTS,fade=out:st=29.8:d=0.2:color=0x0b1d38,format=yuv420p,setsar=1,fps=24[a];[2]format=yuv420p,setsar=1,fps=24[b];[a][b]concat=n=2:v=1[v];[3:a]atrim=0:30,asetpts=PTS-STARTPTS,aresample=48000[x];[x][4]concat=n=2:v=0:a=1[s]" \
-map '[v]' -map '[s]' -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -threads 2 -c:a aac -b:a 256k -movflags +faststart $2.mp4; ffmpeg -v error -y -i tmp/capa_$3.png -q:v 2 ${2}_capa.jpg; }
um termofusao MYB_Reel_PPR_Termofusao ppr & P=$!; um crimpagem MYB_Reel_PEX_Crimpagem pex; wait $P
