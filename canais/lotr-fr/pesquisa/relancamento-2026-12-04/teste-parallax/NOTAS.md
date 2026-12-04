# Teste de parallax 2.5D · Le Gardien de Valinor (04/12/2026)

Pedido do Rodrigo: "gera esse parallax para eu ver um exemplo" (sem vídeo de IA). Trecho de 20 s, 3 planos de 7 s com dissolve de 0,5 s, sem voz nem música, 1920×1080, 30 fps.

| Arquivo | O que é |
|---|---|
| `A-ken-burns.mp4` (8,8 MB) | controle: zoom/pan 2D na imagem inteira, a mesma câmera |
| `B-parallax.mp4` (8,6 MB) | camadas por profundidade em velocidades diferentes + atmosfera no código |
| `comparativo.mp4` (5,3 MB) | A em cima, B embaixo |
| `preview.gif` (7,5 MB, 480 px) | só a B |
| `frames.jpg` | 3 quadros por plano da B (início, meio, fim): repare o sujeito descolando do fundo |
| `camadas/*_labels.jpg`, `depth_*_vis.jpg` | recorte em camadas e mapas de profundidade dos planos 1, 2 e 4 (os PNG das camadas e de profundidade ficam fora do git) |

mp4 fora do git (o orquestrador sobe ao Drive).

## Método
1. **Profundidade:** Depth Anything V2 **Small** (ONNX, licença Apache-2.0, 99 MB em `~/cache/depth/model.onnx`) no `onnxruntime` do `tools/.venv`, em CPU: **~1 s por imagem** na VPS. `scripts/depth.py`. Separou muito bem sujeito × fundo nas 5 imagens (Radagast, Gwaihir, Orthanc, casa).
2. **Camadas:** `scripts/camadas.py` corta por limiares de profundidade (3–4 camadas: fundo, meio, frente, sujeito). O sujeito é o componente conexo de uma semente (Radagast, Gwaihir); caixas `forcar` corrigem o que o mapa separa errado (Gandalf ia ficar numa camada atrás da própria torre; o falcão no ombro, separado do Radagast). Alfa = região dilatada 4 px (engole a franja da borda) com feather de 1,3 px; atrás de cada camada, **inpainting Telea** (OpenCV, em 1/3 da resolução) só na área que a camada de cima cobre. Conferido: as camadas paradas recompõem o original (erro médio 0,02–0,04 de 255).
3. **Animação:** Remotion (`remotion/src/Trecho.jsx`, `node_modules` emprestado do em-relevo/009 por symlink). Base 1,08× de sobra de borda; câmera com dolly-in/pan/tilt lentos (bezier), a camada mais próxima anda 100% e o fundo 20%. Sujeito com microdeslocamento (Radagast "respira" ±1,6 px; Gwaihir plana: sobe/desce 5 px e gira 0,35° num ciclo de 3,2 s).
4. **Atmosfera (vetorial, determinística, entre as camadas):** Rhosgobel: folhas caindo (20 atrás da cerca, 6 na frente desfocadas), névoa no vale e brilho do sol. Mirkwood: névoa esverdeada no túnel, névoa rente ao chão e poeira na luz. Isengard: nuvens escuras correndo, halo da lua, vapor subindo da cratera (verde perto do fogo verde), sombra da asa de Gwaihir passando no alto da torre.

## Tempo e custo
| Etapa | Tempo (VPS, 2 vCPU) |
|---|---|
| Profundidade, 5 imagens | ~6 s |
| Camadas (inpainting), 3 imagens | ~10 s cada |
| Render A (20 s) | 52 s |
| Render B (20 s) | 77 s (~26 s por plano; ~1,5× o Ken Burns) |

**Custo: US$ 0** (tudo local; Runpod não foi usado).

## O que ficou bom / ruim
- **Bom:** o descolamento do sujeito é claro e continua parecendo pintura (o Radagast e a águia "saltam" do fundo sem virar videogame); folhas, névoa e vapor dão vida sem chamar atenção; zero buraco nas bordas do quadro.
- **Ruim/limite:** onde a camada da frente corta uma superfície contínua (tronco à direita no plano do Radagast) aparece uma faixa borrada do inpainting quando o movimento é maior; reduzi o zoom (0,085 → 0,07) e o fator da camada (0,7 → 0,55) e quase sumiu. Regra: **limiar só onde há quebra real de profundidade** (contorno de personagem, torre × céu), nunca no meio de chão ou tronco. Telea borra textura; com movimento sutil não aparece, com movimento grande apareceria (aí: LaMa no Runpod).
- Cada imagem pede 1–2 minutos de olho humano/agente nos limiares e na semente (as caixas `forcar`). Dá para automatizar com um juiz de visão (still do fim do plano + labels) e um padrão de limiar por tipo de plano.

## Como encaixar no pipeline (proposta, aguarda aprovação)
- **Onde:** passo novo no **e2**, depois do portão de lore das imagens e antes do `build.py`: `depth.py` em todas as imagens → `camadas.py` só nos planos marcados `parallax: true` no storyboard (o e1 marca, com o sujeito e a atmosfera).
- **Em quais planos usar:** personagem/criatura em primeiro plano contra paisagem; torre/cidade contra céu; planos de abertura de capítulo e o hook. Uns **20–30% dos planos** (15–25 de ~85).
- **Em quais não:** cartões de citação, mapas (esses ganham motion próprio: rota se desenhando), multidões/batalhas emaranhadas, planos sem quebra de profundidade (chão contínuo, interiores chapados), planos < 4 s.
- **Custo/tempo por vídeo de 12 min:** profundidade + camadas ~1 min de CPU por imagem com conferência → ~25 min de e2 a mais; render ~1,5× nos planos com parallax → +3–5 min de GPU no Runpod (~US$ 0,05). Imagens e modelo: US$ 0.

## Reproduzir
```bash
P=~/workspace/fabrica-youtube/tools/.venv/bin/python
$P scripts/depth.py ~/cache/depth/model.onnx <img.jpg> camadas/depth_N.png
$P scripts/camadas.py <img.jpg> camadas/depth_N.png camadas pN '{"limiares":[0.2,0.45],"sujeito":{"semente":[0.3,0.65],"limiar":0.6}}'
cp camadas/p*_L* remotion/public/; cd remotion && npx remotion render src/index.js B out.mp4
```
Configurações usadas: p1 `{"limiares":[0.12,0.5]}`; p2 `{"limiares":[0.2,0.45],"sujeito":{"semente":[0.3,0.65],"limiar":0.6},"forcar":[{"box":[0.08,0.28,0.44,1.0],"min_d":0.5,"label":-1}]}`; p4 `{"limiares":[0.25,0.55],"sujeito":{"semente":[0.4,0.18],"limiar":0.55},"forcar":[{"box":[0.70,0.25,0.88,0.62],"min_d":0.25,"label":2}]}`.
