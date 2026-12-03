#!/bin/sh
# Copia as fotos e vídeos do acervo para assets/ antes de abrir ou renderizar no HyperFrames.
set -e
cd "$(dirname "$0")"
A=../..
mkdir -p assets
cp $A/fotos/linha_montagem_vista_aerea.jpg $A/fotos/kits_ppr_verde_02.jpg $A/fotos/kits_registros_estoque_01.jpg \
   $A/fotos/carga_caminhao_kits_azuis_placa_borrada.jpg $A/fotos/carga_quadros_galvanizados.jpg $A/fotos/kit_instalado_obra_laser.jpg assets/
cp $A/videos/2026-11-24_fabrica_conexoes_bancada.mp4 assets/conexoes.mp4
cp $A/videos/2026-11-24_montagem_kit_pex_bancada.mp4 assets/montagem_pex.mp4
cp $A/videos/2026-11-27_montagem_kit_ppr_quadro.mp4 assets/ppr_quadro.mp4
cp $A/videos/2026-11-27_kit_ppr_pronto.mp4 assets/ppr_pronto.mp4
echo "assets prontos"
