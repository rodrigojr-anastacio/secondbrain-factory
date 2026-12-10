# Thumbs v2 · crivo da casa · 10/12/2026

Conceitos aprovados pelo Rodrigo a partir das refs dele (`refs/`). Revisor independente (subagente, não propôs). Critérios: padrão das refs sem cópia · texto a 168 px · metáfora < 1 s · casa com título/vídeo · nada esotérico · anatomia/texto fora do rosto/sem texto gerado/sem moldura.

## Rodada 1
| | resultado | o que o crivo pediu |
|---|---|---|
| T1 "you can tell" (base T1-3) | aprovada com ajuste | a silhueta-testemunha some a 168 px (risco preto): aumentar ~1,5× e recortar com luz atrás |
| T2 "I'M FINE." (base T2-1) | **aprovada** | opcional: dar mais peso à sombra |
| T3 "you feel too much" (base T3-3) | aprovada com ajustes | ondas finas não leem a 168 px; faixa espremendo o cabelo da Mira; risco: texto a 1 palavra de "you see too much" |
Descartado por mim antes do crivo: ondas desenhadas no código (`r1/T3-ondas.jpg`), pareciam risco/chuva.

## Rodada 2
- T1: base nova `base/T1-4.jpg` (silhueta ~55% da altura + halo vermelho), base reduzida a 86% para abrir o topo → **APROVADA** ("o só ela vê lê na hora").
- T3: base nova `base/T3-5.jpg` (ondas rosa-claro saindo de bocas e taças, convergindo dos dois lados, nada em volta da cabeça), faixa menor → **APROVADA** (ondas aparecem a 168 px; nota leve: um feixe se curva em volta da dançarina da direita, sem chegar a aura).
- Ordem de preferência do crivo: **T2 > T1 > T3** (T3 casa com "sente tudo", mas não traz o "I'm fine").
- Anatomia conferida em recorte: gigante da T1 com 2 mãos (máscara + peito); Mira da T3 com 2 mãos no peito; figuras da T2 com 2 braços cada.

## Arquivos e metadados
- Finais: `T1.jpg`, `T2.jpg`, `T3.jpg` (1280×720; 146/102/222 KB) = `../../entrega/thumb-T{1,2,3}.jpg`; prévias `-168.jpg`; `PRANCHA.jpg` (= `entrega/thumbs-v2-PRANCHA.jpg`).
- Metadados de IA: `grep -a -ciE 'c2pa|jumbf|openai|google|exif'` = 0 nas 3; PIL: só JFIF, sem EXIF (exiftool não instalado). Composição em Pillow regrava o JPG limpo.
- Bases: `base/` (Codex, 12 imagens, US$ 0; prompts em `bases-*.json`, sobreposições de estilo `visual-*.yaml`). Composição: `compor.py`; prancha: `prancha.py`.
- Texto composto em Pillow (`compor.py`), como as A/C/D (`remotion/tools/thumb_texto.py`), não em Remotion.
- Não registradas em `youtube.embalagem_variantes`: as vagas A/B/C do vídeo 83 já estão ocupadas (A, D, C) e o CHECK só aceita A/B/C.

## T4 "duas mentes" (brief BRIEF-sensitive-001-thumb-t4, 10/12/2026)
Modelada em "The Rarest Kind of Brains on Earth" (Pursuit of Wonder, `refs/ref-pursuit-duas-mentes.png`). 3 bases Codex (`base/T4-1..3.jpg`, prompts `bases-t4.json`, US$ 0); escolhida **T4-2** (mancha na nuca, fio entra na têmpora dela; T4-1 o fio saía da boca, T4-3 nuvem de desenho animado e nada escondida). Composição: `compor_t4.py` (reusa `marca()` de `compor.py`, sem alterá-lo).
| rodada | resultado | o que o crivo pediu |
|---|---|---|
| r1 | aprovada com ajuste | "i'm fine" no meio dos dois (ambíguo quem fala); fio de ~2 px some a 168 px; faixas na ordem do arco-íris podem ler como bandeira |
| r2 | aprovada com ajuste | fio redesenhado com 8 px + brilho: passa; texto ainda no meio → levar para a frente do queixo dele |
| r3 | **final** | texto logo abaixo do queixo dele (Cormorant itálico 64), ajuste de coordenada liberado pelo crivo sem nova rodada |
- Pendente para o A/B (não bloqueia; brief limita a 3 bases): ordem quase arco-íris na cabeça dela; o fio cruza o rosto dele na altura do olho.
- Final `T4.jpg` (1280×720, 238 KB) = `../../entrega/thumb-T4.jpg`; `PRANCHA.jpg` refeita com as 4 (= `entrega/thumbs-v2-PRANCHA.jpg`). Metadados de IA: `grep -a -ciE 'c2pa|jumbf|openai|google|exif'` = 0; PIL só JFIF, EXIF vazio.
