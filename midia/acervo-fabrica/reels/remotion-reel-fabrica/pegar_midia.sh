#!/bin/sh
# Copia fotos e vídeos do acervo para public/media e gera os fundos desfocados dos vídeos horizontais.
set -e
cd "$(dirname "$0")"
A=../..
M=public/media
mkdir -p $M
cp $A/fotos/linha_montagem_vista_aerea.jpg $A/fotos/kits_ppr_verde_02.jpg $A/fotos/kits_registros_estoque_01.jpg \
   $A/fotos/carga_caminhao_kits_azuis_placa_borrada.jpg $A/fotos/carga_quadros_galvanizados.jpg $A/fotos/kit_instalado_obra_laser.jpg $M/
cp $A/videos/2026-11-24_fabrica_conexoes_bancada.mp4 $M/conexoes.mp4
cp $A/videos/2026-11-24_montagem_kit_pex_bancada.mp4 $M/montagem_pex.mp4
cp $A/videos/2026-11-27_montagem_kit_ppr_quadro.mp4 $M/ppr_quadro.mp4
cp $A/videos/2026-11-27_kit_ppr_pronto.mp4 $M/ppr_pronto.mp4
BG="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.18:saturation=1.2"
ffmpeg -v error -y -ss 3 -i $M/ppr_quadro.mp4 -frames:v 1 -vf "$BG" -q:v 3 $M/ppr_quadro_bg.jpg
ffmpeg -v error -y -ss 4 -i $M/ppr_pronto.mp4 -frames:v 1 -vf "$BG" -q:v 3 $M/ppr_pronto_bg.jpg
echo "mídia pronta"
