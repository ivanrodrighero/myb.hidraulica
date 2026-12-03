# Reel "Por dentro da fábrica MYB" (Remotion)

Fonte do `../reel_fabrica_myb_remotion.mp4`: 1080x1920, 31 s, 30 fps, áudio normalizado em -14 LUFS (pico -1,5 dB).

## Estrutura
- `src/Reel.tsx`: sequência das cenas (cortes no tempo da música, 120 BPM) e toda a mixagem de som
- `src/parts.tsx`: foto com zoom lento, vídeo vertical, vídeo horizontal com fundo desfocado, título, varredura de laser
- `src/EndCard.tsx`: encerramento com marca e "Peça seu orçamento"

## Som
- `public/music.wav`: trilha original sintetizada por `audio-src/synth.py` (sem direitos de terceiros)
- whoosh em cada corte, tique metálico quando o título entra, subida + impacto na cena da obra, batida final no encerramento
- impactos metálicos: Kenney Impact Sounds (CC0, uso comercial livre)
- som real da bancada no trecho da montagem

## Editar e renderizar
```bash
./pegar_midia.sh
npm i
npx remotion studio
npx remotion render ReelFabricaMYB out/reel.mp4
```
`remotion.config.ts` usa o Chrome do sistema (`/usr/bin/google-chrome`); ajuste o caminho na sua máquina ou apague a linha.
