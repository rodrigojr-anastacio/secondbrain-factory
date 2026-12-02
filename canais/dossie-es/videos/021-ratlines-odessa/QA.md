# QA · dossie-es/021-ratlines-odessa (id 73) · 02/12/2026
Render Runpod RTX A4000 Community (US$ 0,094, 15 blocos, 0 refeitos, SSIM 480p mín. 0,9937, 27.100 quadros = esperado). `tools/qa.sh` (`logs/qa.log`):
| item | resultado |
|---|---|
| Specs | 1920×1080, 30 fps, H.264 + AAC 48 kHz, 15:03,3 (903,3 s) |
| Loudness | −15,2 LUFS, LRA 3,4, pico −3,4 dBFS |
| Telas pretas ≥ 0,2 s | 0 |
| Silêncios > 1,5 s | 0 |
| Cortes no 1º minuto (detector scene > 0,3) | 14 (o storyboard planeja 23 planos no 1º min; imagens parecidas entre si não disparam o detector) |
| Voz × roteiro (Whisper por bloco, `qa/voz_blocos.json`) | média 96,1%; 15 blocos < 93% por grafia dos nomes respelados (Ustachas→"sustachas", Pavelić, Draganović, Hudal "Houdal", Stangl "Stangel") e numerais ("mil"→"cero"); 0 tags faladas, 0 frases faltando. Conferir de ouvido, não regerar (bíblia) |
| Pré-QA (148 stills a cada ~10 s + mapas/cartões/CTA; `PREQA-visual.md`) | bloqueante 0; alto 5: mapas corrigidos (Roma/Bolzano/Génova reposicionados), bandeira inventada em I022 regenerada sem bandeira, bandeira dos EUA em I035 (escritório do CIC em Roma) mantida por ser plausível, legenda "LUGAR Y FECHA" em fade (falso positivo) |
| 6b Similaridade | `SIMILARIDADE.md` 2/100 (< 30); roteiro não mudou depois |
| 6c Crivo de ângulo | `CRIVO-ANGULO.md` r1 APROVADO |
| CTA da HQ | 5:37–5:53 (37,3%); CTA de inscrição N045 9:36,7–9:44,2 (63,8%) |

## Promessa do EMBALAGEM.md na `legendas.srt` (conferido)
- Carta a Perón com cinco mil visados "para soldados": 0:09,3–0:14,7 (legendas 3–5).
- Cruz Roja + apátrida + endereço do obispo: 0:15,0–0:25,0.
- Frase-âncora "Esta es TODA la historia de la ODESSA, la red nazi…": 0:27,8–0:33,9; "Y de quién firmó cada papel": 0:33,9–0:35,7.
- Passaporte argentino (Thumb B), exp. 1 "El Cónsul": 0:37,2 em diante. Carta de Hudal (T3) já no hook e desenvolvida no exp. 7 (7:01).
**Promessa paga aos 0:09 (primeira assinatura) e a âncora aos 0:28, ≤ 1:00.**

## Thumbs × conceito (conferidas a olho, 1280×720, `thumbs/grade.jpg`)
A = maleta com etiqueta Cruz Roja + celeste-branca, sello "APÁTRIDA" (único com sello vermelho) = T1. B = página de passaporte com escudo dominante (sem janela de foto), "Nacido en: BUENOS AIRES" e "RED NAZI" cor papel = T2. C = Perón de uniforme branco + tira datilografada preta «SOLDADOS» = T3. As 3 seguem diferentes (objeto / documento / rosto); sem suástica, águia ou runas; escudo e etiquetas sem letras inventadas.
