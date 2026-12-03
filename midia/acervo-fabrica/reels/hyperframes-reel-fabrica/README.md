# Reel "Por dentro da fábrica MYB" (HyperFrames)

Fonte editável do Reel `../reel_fabrica_myb.mp4` (1080x1920, 30,5 s, sem áudio: adicione o som em alta no próprio Instagram/TikTok).

- `index.html`: sequência de fotos e vídeos
- `compositions/overlays.html`: textos de cada cena (edite as frases aqui)
- `compositions/endcard.html`: cena final com marca e chamada

Para editar ou renderizar de novo:

```bash
./pegar_assets.sh
npx hyperframes preview      # abre o editor no navegador
npx hyperframes render -o ../reel_fabrica_myb.mp4
```
