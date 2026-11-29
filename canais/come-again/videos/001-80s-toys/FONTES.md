# Fontes tipográficas do projeto PFS (28/11/2026)

Todas locais em `public/fonts/` (o Pod de render não tem `@remotion/google-fonts`). `.ttf` não vai para o git (regra da raiz); para refazer, copie/baixe de novo.

| Família | Arquivo | Uso | Licença | Origem |
|---|---|---|---|---|
| Anton | Anton-Regular.ttf | números, cartão, rótulos que pulam | SIL OFL 1.1 | copiada de `canais/lugares-guerra-en/videos/006-chernobyl/public/fonts/` |
| Barlow Condensed | BarlowCondensed-SemiBold/Bold.ttf | rótulos, selos, legendas de dado | SIL OFL 1.1 | idem |
| IBM Plex Mono | IBMPlexMono-Medium/Bold.ttf | máquina de escrever, fichas, créditos | SIL OFL 1.1 | idem |
| Permanent Marker | PermanentMarker-Regular.ttf | legenda manuscrita da Polaroid | **Apache License 2.0** (Font Diner, 2010) | `https://github.com/google/fonts/raw/main/apache/permanentmarker/PermanentMarker-Regular.ttf`; licença salva em `public/fonts/LICENSE-PermanentMarker-Apache2.txt` |

Todas permitem uso comercial e embutir em vídeo. Glifos ausentes no Anton (ex. ✦) viram quadradinho: use formas em CSS/SVG (o Letreiro usa um losango em CSS).
