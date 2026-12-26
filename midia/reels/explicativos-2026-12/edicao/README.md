# Edição dos reels explicativos (PPR termofusão e PEX crimpagem)

| Pasta | O que é |
|---|---|
| `termofusao/`, `crimpagem/` | Os filmes de 30 s, em código. `*.mp4` é a versão pronta **sem logo** |
| `marca/` | Logo de canto, cartão final com WhatsApp e capas |

## O que editar
| Para mudar | Arquivo |
|---|---|
| Texto da narração | `lines.json` (apague os arquivos dentro de `voz/` para gravar de novo) |
| Textos do quadro, legendas e tempos | `film.js` |
| Peças 3D e cores | `scene3d.js` |
| Música e efeitos | `mix.py` |
| Telefone, frase final, logo e títulos das capas | `marca/marca.js` |

Ao mudar a narração, confira os tempos (`VO`) no `film.js`: as cenas seguem as palavras.

## Como gerar
1. **Só logo, cartão ou capas:** em `marca/`, rode `node marca.js` e depois `sh montar.sh`. Precisa de Node com Playwright e ffmpeg 7 ou mais novo.
2. **O filme:** em `termofusao/` ou `crimpagem/`, rode `LIB=/caminho/lemo-opuscar sh build.sh`, e depois o passo 1. Precisa também de:
   - [lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar), com as dependências e a voz (feito na versão `439b98a`)
   - [earshot](https://github.com/Leonxlnx/earshot): `uv tool install "earshot[mcp] @ git+https://github.com/Leonxlnx/earshot"`

O `montar.sh` gera reels de 33 s **sem** a capa nos últimos 0,6 s; esse ajuste foi feito depois, direto nos vídeos publicados na pasta acima.

Fontes, voz, licenças e dados técnicos: arquivo `CREDITS` de cada filme.
