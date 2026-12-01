# QA · come-again/002-vintage-candy · 30/11/2026

**Veredito: APROVADO para subir PRIVADO** (conferir "Verificações" antes de publicar). Ressalva: a promessa fecha em 0:13,3, não nos 10 s do brief (ver abaixo).

| item | resultado |
|---|---|
| Render | 1920×1080, 30 fps, 30.615 quadros = **17:00,5**; H.264 + AAC 192k; 9 partes no Runpod, SSIM por bloco ok em todas (mín. 0,99) |
| Áudio | −15 LUFS integrado (LRA 2,8), pico −3,5 dBFS; sem áudio original em trecho real |
| Voz | Fish Verity s2.1-pro por frase, `--pausa-frase 0.14`, **`--velocidade 0.93`** (sem ela a Verity dava ~185 ppm; com ela **173 ppm** no teste de 60 s, faixa 165–175). 92 blocos, 975 s de fala, Whisper small: nenhuma tag falada; diferenças = números em dígito e grafia do Whisper (Hobby, coumarin, Larrick, Hethmon, erythrosine); piores blocos P7 0,78 / T2 0,85 / Q2 0,85 por numeral ("196", "225") |
| **Terceiros (fair use)** | **54,3 s = 5,32%** (14 trechos únicos; maior **2,67 s**; teto 20% e 5 s). Liberado 75,4 s = 7,4%; documentos 98,6 s = 9,7%. Medido em `src/timeline.json` × `midia/clips.json` |
| Crédito em tela | 62 planos de vídeo real e 29 de documento, **0 sem `cred`** |
| Pré-QA visual | 102 quadros, US$ 0,344: 0 bloqueantes, 4 altos. **Reais e corrigidos:** (1) Blueprint "DROP TEST" no item do chocolate com cumarina → trocado por texto "COUMARIN: TOXIC IN LAB ANIMALS"; (2) rótulo da TV coberto pela tarja de crédito (`TVRetro`: rótulo sobe quando há crédito); (3) texto branco sobre fundo amarelo no `Datilo` (agora escuro em fundo claro); (4) o recorte `rv_popcorn` abria com uma criança identificada na tela → recortado (ver `licencas.md`). Médios/baixos: falsos positivos de estilo (digitação em andamento, bandeiras genéricas, faixa do componente de foto) |
| Telas pretas | blackdetect achou 22 trechos de 0,7–3,6 s: todos são `Datilo` em fundo carvão (texto digitando; mesmo padrão do 001), não tela preta |
| Contact sheet | `stills/GRADE.jpg`, `stills/clips.jpg`, `preqa/` (1 quadro / 10 s) |
| Thumbs | 6 arquivos 1280×720, 186–261 KB (< 2 MB); texto igual nas duas versões; `entrega/thumbs-comparativo.jpg` |

## Promessa paga (`legendas.srt`)
- Hook: 0:00,0 "From gumball machines loaded with metal toys kids could swallow, to popcorn that made a hundred and ninety-six people sick…" · **0:07,9–0:11,3 "this is the most dangerous vintage candy ever sold."** · **0:11,6–0:13,3 "Each one changed a rule."** · 0:13,8 "But first, we're starting with the yellow candy." Bala amarela no 1º plano desde 0:00.
- **Desvio:** o brief pedia a promessa nos primeiros 10 s; a frase-título começa em 0:07,9 mas só termina em 0:11,3, e "Each one changed a rule" fecha em **0:13,3** (a `--velocidade 0.93` alongou o hook de ~12 s estimados para 13,3 s). Só refazendo o H1 a 1,0 e re-renderizando tudo; deixei para o Rodrigo decidir (hook de 13 s ainda está < 15 s).
- Lei de 1906 ("The fix came in 1906…", 1:22,6; "It named chrome yellow, right there in the text", **1:28,7** ≤ 1:45 ✓). Item 2 (porquinho com a moeda) começa em **1:53** (≤ 2:30 ✓, condição do crivo r3).
- Capítulos em `entrega/capitulos.json` (sem "No. N").

## Regras REGRAS-002 aplicadas na montagem
- §6.19: `CartaoItem` sem `num` mostra os anos grandes; selo do overlay sem "No. N". §6.20: `NextUp` com objeto + palavra (≤ 2,6 s). §6.21: `CartaoVideo` (thumb do 001 + WATCH NEXT) no fecho.
