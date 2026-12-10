# ETAPA 2 · sensitive-en/001-notice-everything · 09–10/12/2026 (Sonnet)
`youtube.videos` id **83** · status `pronto` · **22:53** (1.373 s), 1920×1080 30 fps, −16,1 LUFS, pico −4,0 dBFS.

## Voz
Fish Emily `drama-3`, **velocidade 1.0** (pedido do Rodrigo; o canal.yaml continua 0,92 → ver pendência), por frase: 101 blocos, 16.623 bytes = **US$ 0,83**. Whisper bloco a bloco: média 98,2%; os < 93% eram só numerais/nomes próprios escritos por extenso (Aron/Aaron, 1997) e 1 alucinação de repetição do Whisper (N74, áudio de 8,5 s normal). Nenhuma tag falada. Áudio real 21,7 min + pausas e cartelas = 22:53 (o roteiro estimava 26 min a 0,92).

## Imagens
156 do `cenas.json`/`cenas_sem_mira.json` pelo Codex (1 caiu no Gemini, US$ 0,05) + 3 refeitas (I072, I118 = Mira duplicada em "dois painéis"; I075 = vestido) → I072/I118/I075 por prompt reescrito "uma única cena". 9 parallax (fundo + Mira por chroma). Pré-QA visual (`PREQA-visual.md`): bloqueante 0, alto 5 (3 de legenda ilegível sobre fundo claro → corrigido com degradê escuro no rodapé; 1 foto real de duas mulheres de blazer vermelho = vídeo real S01 exigido no 1º minuto, mantido; 1 foto de homem na floresta = vídeo real S25 do bloco "A walk", mantido).

## Montagem (`tools/build.py`, `tools/prep.py`, `src/Video.jsx`)
Blocos aparados; pausas 0,35/0,9 s; cartelas silenciosas de 3 s; planos do storyboard redimensionados ao tempo real do bloco; piano sintetizado (15 pedaços de 100 s com crossfade; 1 pedaço longo estourava a RAM, OOM), ducking −9 dB sob a voz; **nenhum SFX**; legenda 2–5 palavras com degradê no rodapé; nome do estudo no canto (7 fontes, só depois de 1:00). Render Runpod RTX 3090 em 7 partes de 6.000 quadros, SSIM ok em todas, nenhum Pod ligado no fim (conferido pela API). Runpod ≈ US$ 0,35 (inclui 2 partes que o meu timeout matou e refiz).

## QA
| item | resultado |
|---|---|
| specs | h264 + aac, 1920×1080, 30 fps, 41.189 quadros = 22:52,97 |
| loudness | −16,1 LUFS integrado, LRA 2,7, pico −4,0 dBFS |
| tela preta | só o fade final (22:52,7–22:52,9); 0 silêncios > 1,5 s |
| promessa paga | "I'm fine" em 0:02,3 (`legendas.srt` #2); virada "It's a brain processing deeper, and it sends you the bill later" em 0:19–0:24 |
| planos reais | 26 = 13 fotos + 13 vídeos (10,7% do tempo; ilustração IA 75,9%, reuso 7,5%, parallax 3,8%, cartelas 2,2%); 1º min: vídeo 0:02 e foto 0:24; depois: 1:30 F, 1:56 V, 3:34 F, 4:49 V, 5:00 F, 5:20 V, 6:31 F, 7:31 V, 8:35 V, 9:01 F, 10:43 V, 11:15 V, 12:28 V, 13:02 V, 14:01 V, 15:42 F, 16:35 F, 16:48 V, 18:19 F, 19:29 F, 19:37 F, 20:11 F, 21:35 V, 21:54 F (ids Pexels e o que se vê em `planos-reais.md`) |
| S26 (celular na cama) | a foto mostrava uma caixa com "1997" legível: no render a foto entra ampliada no celular (sem texto) |
| ritmo | 1º min: 18 planos, máx. 4,3 s; 15 planos IA < 6 s depois de 2:30 (consequência da voz 8% mais rápida que o estimado; mínimo 5 s) |
| voz × roteiro | ver Voz |
| sem menção a IA no `youtube.txt` | ok (regex de proibidas: 0) |

## Pacote e entrega
`out/youtube.txt` = `entrega/pacote/youtube.txt`; `entrega/video.mp4`, `entrega/thumb-A.jpg`, `thumb-C.jpg`, `thumb-C-alt.jpg`, `legendas.srt`; `out/thumbnail.jpg` = A. Thumbs 1280×720 < 2 MB, texto composto no código (Anton), feitas na etapa 1. Variantes A/B/C em `youtube.embalagem_variantes` (B = reprovada no crivo, fora do teste; **teste A × C**).

## Custo (teto US$ 4)
Fish US$ 0,83 · Gemini US$ 0,05 · Runpod ≈ US$ 0,35 · pré-QA visual US$ 0,27 (créditos API) · Codex US$ 0. **≈ US$ 1,5.**

## Pendências
- Rodrigo: thumb C × C-alt ("IT HITS LATER"); recuperar a B?; declarar "Uso de IA = Sim" no Studio.
- Velocidade 1.0 em vez de 0,92 (canal.yaml e roteiro dimensionados para 0,92 → 26 min): confirmar se é a escolha final para os próximos.
- Subir ao Drive: o vigia/orquestrador.

## Ajuste 10/12 (feedback do Rodrigo depois de assistir o vídeo inteiro)
**Erro apontado:** 3:23 ("sweetheart" on the phone), a Mira na cozinha com **3 braços** (mão no telefone, mão na chaleira e um braço no bolso). Foi o único erro; ele aprovou a constância da Mira, o piano e a virada de capítulo com silêncio + banner (registrado na bíblia).
| item | resultado |
|---|---|
| plano | **I034** (bloco N16b), 198,65–206,40 s = quadros 5.960–6.192; único uso da imagem (nenhum outro plano a reusa) |
| imagem nova | Codex, 2 tentativas na 1ª rodada com anatomia explícita ("exactly two arms… one hand holds the phone to her ear, the other hand holds the kettle; no third arm"); **I034a escolhida**: conferida olhando e com recorte do tronco: 2 braços, 2 mãos (telefone + chaleira). Original guardada fora do git (`$TMPDIR/s001-aj/I034-3bracos-original.jpg`). Prompt atualizado em `roteiro.py`, `cenas.json`, `storyboard.json`, `STORYBOARD.md` |
| re-render (Runpod) | o plano começa em 3:18,6, ainda na parte 1: **parte 2 inteira** (quadros 6.000–11.999, RTX A4500, SSIM 480p mín. 0,990) + **trecho 5.900–5.999** da parte 1 (a partir do keyframe de 196,67 s; RTX 3090; 100/100 quadros). Stills de referência velhos do I034 (5994, 6015) tirados do cache antes. Nenhum Pod ligado no fim (conferido pela API nos 2 renders) |
| junção | concat **sem recodificar**: original 0–5.899 (`-frames:v 5900`, GOP fechado) + 5.900–5.999 novo + parte 2 nova + original 12.000–fim; áudio do original copiado |
| duração | **41.189 quadros = 1.372,967 s**, igual ao original (Δ 0 s); h264 High 1920×1080 30 fps + aac |
| QA rápido | pts contínuos (nenhum salto ≠ 1 quadro); decodificação 190–410 s sem erro; blackdetect 190–410 s: nenhuma tela preta; **áudio idêntico** (md5 do stream igual ao do original); quadros 196,6 / 196,7 / 198,7 / 199,9 / 200,05 / 203 / 400,1 s conferidos olhando: emendas limpas e o quadro de 3:23 com 2 braços |
| arquivos | `out/video.mp4` = `entrega/video.mp4` (cmp igual). **Não subido ao Drive** (o orquestrador sobe) |
| custo | Runpod US$ 0,0165 + US$ 0,0243; Codex US$ 0 |

### Thumb D (10/12)
`entrega/thumb-D.jpg` (1280×720, 150 KB): silhueta contraluz da Mira à mesa, cabeça na mão; "YOU REPLAY IT ALL NIGHT"; casa com T2 "A Sensitive Person Hears "I'm Fine." What Happens Next?" (pago em 0:29 e 16:57). Conceito `thumbs/D-CONCEITO.md`; crivo `thumbs/D/CRIVO-D.md` (D1 aprovada, D2 reprovada). `youtube.txt`: teste **A × C × D**. Custo Codex US$ 0.
**Custo total do ajuste: ≈ US$ 0,04** (Runpod; teto US$ 1,5).
