# QA · come-again/001-80s-toys · 29/11/2026

**Veredito: APROVADO para subir PRIVADO** (conferir "Verificações" antes de publicar).

| item | resultado |
|---|---|
| Render | 1920×1080, 30 fps, 28.644 quadros = **15:54,8**; H.264 + AAC 192k; 8 partes (Runpod), conferência SSIM por bloco ok em todas |
| Áudio | −15,4 LUFS, pico −3,4 dBTP, LRA 2,8; sem silêncio ≥ 2 s; sem áudio original em nenhum trecho real |
| Telas pretas | 0 (1 achado no 1º render, 4,6–6,2 s: pistola minúscula em fundo escuro; corrigido, re-renderizado) |
| Voz × roteiro | 87 blocos Whisper small; sem tag falada, nenhuma frase faltando; diferenças restantes = números em dígito e "lawn dart" ouvido como "laundart" pelo Whisper (não da voz) |
| **Terceiros (fair use)** | **15,5 s = 1,62%** (7 planos; maior **3,63 s**; teto 20% e 5 s). Liberado (CPSC CC BY/domínio público) 153,1 s = 16,0%. Medido na `timeline.json` × `midia/clips.json` |
| Crédito em tela | todo plano com vídeo real ou documento tem `cred` (0 sem crédito), do 1º ao último quadro do plano (componente `Cred`) |
| Pré-QA visual | 1ª rodada: 3 bloqueantes + 12 altos (placeholder em Polaroid com clipe, "%" duplicado nos rótulos do Numero, contadores sem decimais, rótulos sobre ícones/crédito, pistola minúscula em fundo escuro). Corrigidos (Polaroid aceita `clip`; `Numero` com `decimais`; rótulos; `ObjetoAnimado` com proporção real). 2ª rodada: **0 bloqueantes**, 5 altos = falsos positivos/intencionais (cavalinho de puxar no item do robô-leão = teste de Connecticut; "LIFT PARTWAY"; "NO SHRAPNEL"; contador de preço mostrado no fim) |
| Contact sheet | `logs/contact.jpg` (1 quadro/20 s): identidade B2 mantida, sem rosto de criança, sem logo/texto gerado, créditos legíveis |

## Promessa (EMBALAGEM.md) paga, timestamps na `legendas.srt`
- Hook: **"Each one left a rule behind."** em **0:09,2–0:12,2** (bloco H1; 0:00–0:12).
- Item 1 (arma de brinquedo): começa **0:12,9**; lei de 1988 + energia, regra de **05/05/1989** ("a blaze-orange plug", **1:31,2–1:39,2**) e "that little orange tip you've seen your whole life?" (linha 155 do .srt); item 2 abre em **2:15,6**. Paga também a Thumb C (WHY ORANGE?).
- "Too late" dito nos itens 1, 3, 4 e 6 conforme o roteiro (T2); capítulos: ver `qa/capitulos.json`.

## Thumbs (3 conceitos, 1280×720, < 200 KB, texto composto em código)
A `still-life-palavra` ("too late." + 3 etiquetas BANNED 1988 / WARNING 1994 / SEIZED 1985) · B `grade-produtos` (6 objetos em papel claro, pares de anos, baú circulado) · C `antes-depois` ("WHY ORANGE?", pistola 1987 × TODAY, sem mão, cano de lado). São visualmente distintas entre si. `out/thumbnail.jpg` = A.

## Pendências / avisos
- Legendas por frase usam a duração real de cada frase (voz por frase); cues em ≤ 70 caracteres.
- Os recortes de terceiros dependem de fair use: subir **privado** e conferir "Verificações".
- `rv_toystore_80s` (oficina do Papai Noel, FDA) entra só como "brinquedos, anos 70"; ATVs de 2018 com o ano no crédito (como pede o ETAPA1-PRONTA).
