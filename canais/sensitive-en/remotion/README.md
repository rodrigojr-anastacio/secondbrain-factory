# sensitive-en: projeto Remotion base do canal

Biblioteca de movimento calmo (tinta + aquarela escura, Mira de cardigã mostarda). Criada em 09/12/2026 com a
`AmostraMovimento` (25 s, um exemplo de cada técnica). Regra do Rodrigo: **mais movimento de 0:00 até ~2:30**
(prender sem virar carnaval), depois calmo. **Nenhum SFX**: textos e cartelas entram em silêncio; o áudio é a voz + piano.

## Montar e renderizar
```bash
ln -s ../../come-again/remotion/node_modules node_modules   # mesmas versões (Remotion 4.0.539, React 19.3.1); ou npm ci
../../../tools/.venv/bin/python tools/texturas.py            # public/tex/papel.png, nevoa-a/b.png, public/mask/tempo.png
../../../tools/.venv/bin/python tools/chroma.py <mira_verde.jpg> public/img/<nome>.png   # recorte chroma #00B140 → PNG alfa
../../../tools/.venv/bin/python tools/piano.py --saida public/audio/piano.wav --duracao 25.5 [--seed 3 --tonalidade A --modo menor --bpm 64 --lufs -19]
TMPDIR=$HOME/cache/tmp npx remotion render src/index.jsx AmostraMovimento $TMPDIR/x.mp4 --concurrency=2 --gl=swangle
```
`public/` fica fora do git (imagens, Pexels, fontes, texturas, áudio). Fontes locais: Cormorant Garamond (SIL OFL 1.1,
google/fonts, licença em `public/fonts/`); o Pod de render não tem `@remotion/google-fonts`.
Na VPS (2 vCPU) a amostra de 750 quadros renderiza em ~2,5 min (`--concurrency=2`, swangle).

## Componentes (`src/componentes/`, todos exportados em `index.js`)
| Componente | Props principais | Quando usar |
|---|---|---|
| `Parallax` | `fundo`, `camadas[{src,x,y,altura,fator≤1.15,estilo}]`, `zoomDe/zoomAte` (≤1,15), `panX`, children presos ao fundo | Abertura e momentos-chave com a Mira: fundo + personagem recortada em camadas. Mais vivo que Ken Burns sem parecer animação. Personagem recortada: escurecer (`brightness ~0.55`) para casar com a luz da cena; cabeça/cabelo que tocam a borda da imagem-fonte têm de sair do quadro (y negativo), senão aparece corte reto. |
| `KenBurns` | `src`, `zoomDe/zoomAte` (1→1,08), `derivaX/derivaY`, `origem`, children presos à imagem | Padrão do corpo do vídeo (depois de ~2:30) e de toda ilustração sem camada recortada. Calmo; com `Poeira`/`LuzRespira` dentro não parece foto parada. |
| `VideoReal` | `src`, `inicio`, `zoomDe/zoomAte`, `grade` (props da GradeAquarela) | Plano real curto (4–6 s) de textura/ambiente (chuva no vidro, mãos, xícara). Clipe ≥ duração do plano (sem loop). Prefira clipe com textura em todo o quadro; clipe quase todo preto com 3–4 luzes fica "foto de celular". |
| `FotoReal` | `src`, `zoomDe/zoomAte`, `derivaX`, `origem`, `grade` (`brilho` 0.6–0.7 para foto clara) | Detalhe humano real (mãos, objeto) por 3–4 s, entre ilustrações. |
| `GradeAquarela` | `brilho`, `saturacao` (0.6), `contraste` (0.82), `sombra` (#1E2A3A, blend lighten), `alto` (#E9D6AE, multiply), `grao`, `vinheta` | Envolve qualquer real para casar com a aquarela (sombras ardósia, altos ocre, contraste baixo, papel, vinheta). Só CSS: barato. |
| `Cartela` | `rotulo` ("SIGN 1"), `frase`, `entrada` (18 q = 0,6 s fade+blur-in), `saida` | Abre cada sinal/capítulo. Silenciosa. Número com `lnum` (o Cormorant tem algarismo antigo: "1" parecia "ı"). |
| `Legenda` | `falas[{de,ate,texto}]` em segundos, `tamanho` (40), `baixo` (92) | Sempre, 2–5 palavras por vez, serif creme com sombra, sem caixa. Pausa durante a cartela. |
| `Chuva` | `areas[{x,y,w,h}]` (só os vidros), `n`, `angulo`, `velocidade`, `opacidade` | Dentro de `Parallax`/`KenBurns` quando a cena tem janela com chuva. Dá vida sem mexer a câmera. |
| `LuzRespira` | `x,y,raio,cor,periodo` (5–6 s), `min/max` | Abajur, lâmpada, lanterna: brilho que "respira" (blend screen). Quase imperceptível de propósito. |
| `Poeira` | `cx,cy,rx,ry` (cone de luz), `n` (~70), `tamanho`, `opacidade` | Cenas internas com luz forte e quieta (lâmpada, janela de sol). Melhor complemento do Ken Burns. |
| `Nevoa` | `opacidade`, `velocidade`, `inicio/entrada`, `topo`, `mascara` (gradiente CSS) | Cenas externas calmas (lago, campo, amanhecer). Use `mascara` para não cobrir a personagem (névoa sobre o corpo vira leite). |
| `PintaAquarela` | `src`, `quadros` (66 ≈ 2,2 s), `suave`, `forcaPigmento` (~0.3), `pigmento`, `zoomDe/zoomAte`, children | Transição de virada (mudança de sinal/emoção, ou fecho). A imagem nova se espalha como tinta molhada sobre a anterior (que precisa seguir visível por baixo até o fim da pintura). Usar com parcimônia (1 por bloco). Canvas síncrono a partir de `mask/tempo.png`; não troque por CSS `mask-image: url()` (carrega assíncrono e pisca no render). |

Transições entre trechos: dissolve de 12–24 quadros (o `Trecho` da `AmostraMovimento`), a cena anterior continua por baixo até o fim do dissolve.

## Ferramentas (`tools/`)
- `chroma.py`: chroma key verde → PNG alfa (verdice relativa + erosão 1 px + pena + despill + borda puxada para a cor do objeto). Conferir sobre fundo magenta.
- `texturas.py`: papel, névoa (2 camadas emendáveis 3840 px) e mapa da `PintaAquarela` (`--origem x,y` muda de onde a tinta nasce).
- `piano.py`: piano aditivo em numpy (2 cordas, inarmonicidade, decaimento em 2 estágios, pedal), progressão i–VI–III–VII (menor) ou I–V–vi–IV (maior), reverb por convolução com IR sintética, fade e loudness medido com ffmpeg ebur128 (padrão −19 LUFS).
