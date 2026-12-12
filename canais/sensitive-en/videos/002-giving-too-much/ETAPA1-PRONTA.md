# ETAPA 1 PRONTA · sensitive-en/002-giving-too-much · 12/12/2026 (Opus)
`youtube.videos` id **84** · status `roteiro` · pago na etapa 1: **US$ 0** (bases de thumb no Codex; Pexels grátis). Pedido avulso do Rodrigo (12/12: "produz o próximo vídeo de Psico hoje"), na **linha apelativa** (`pesquisa/apelativo-2026-12-12/MANUAL.md`).

## Embalagem: crivo da casa r3, 3/3 aprovados (`EMBALAGEM.md`, `CRIVO.md`, `embalagem/variantes.json`; registrada em `youtube.embalagem_variantes`)
| par | título (gatilho) | thumb (padrão) |
|---|---|---|
| **A** | A Sensitive Person's 10 Years of Giving Too Much, in 20 Minutes (tempo comprimido) | `thumbs/thumb-A.jpg` · rosto-emocao: Mira entorpecida, lágrima seca, iluminada pelo celular tocando (círculo vermelho); "NOT HEALED. NUMB." |
| **B** | If You're the Sensitive One Everyone Leans On, Beware Stage 3 (identidade + alerta) | `thumbs/thumb-B.jpg` · cena-acao: Mira grande vergando sob uma torre de silhuetas pretas com contorno vermelho, fundo azul-ardósia; "UNTIL YOU BREAK." |
| **C** | How Highly Sensitive People Lose Themselves by Giving Too Much (perda nomeada) | `thumbs/thumb-C.jpg` · antes-depois: YEAR 1 (Mira quente dando a caneca) × YEAR 10 (mesma pose sem cor, caneca vazia, lágrima); "YOU'RE FADING." |

**Promessa e onde é paga** (tempos do `storyboard.json`, estimados a 139 ppm):
- "10 anos / numb / stage three of four": N01–N04, âncora "That isn't healing. It's numb. It's stage three of four." em **~0:33**.
- "the sensitive one everyone leans on" (B): N06, **~0:51**. Rota "ten years, four stages": N07, **~1:03**.
- "break" (B): N29–N30, **~8:32–9:00** ("That's how it breaks. Not with a scream. With a switch going off.").
- "fading" (C): N31, **~9:02**, na passagem do estágio 2 para o 3 (com a lágrima).
- Estágio 4, o que "quase ninguém conta": 15:21. Lado escuro (static + armadilha): 9:22–15:21 (43–70% do vídeo).
- **O pacote troca "20 Minutes" do título A pela duração real** (se o vídeo final passar de 21 min, "in 20 Minutes" continua honesto; se ficar abaixo de 20, use "in 19 Minutes" etc.).

## Roteiro (`roteiro.py` = fonte única → `SCRIPT.md`, `blocos.json`)
- **2.892 palavras → ~21:48** a 139 ppm (Emily drama-3 na **velocidade 1.0**, a do 001: 3.022 palavras → 22:53 reais), cartelas incluídas. Meta do brief: 18–22 min.
- Forma da bíblia: cena reconhecível + virada até ~0:30; "não é diagnóstico" em N08; 4 estágios com cartela (The Yes / The Ledger / The Static / The Return) + A ARMADILHA + 3 regras (o "sim" de dez minutos; presente ou dívida; um dia por semana, "nobody's emergency is yours"); fecho aforístico; CTA de 1 frase.
- **Ângulo** (`ANGULO.md`): a manada (9 vídeos transcritos) chama o entorpecimento de "estágio final/despertar"; o nosso diz que é o **estágio 3 de 4**, o lugar mais convincente para ficar preso.
- **Detector de cópia: 1/100** (`SIMILARIDADE.md`).
- **Crivo de ângulo:** r1 REPROVADO (gesto do celular virado = H6y; quebra e "You've changed" = wDAQ; N11b sem fonte; curto) → reescrita → **r2 APROVADO** (`CRIVO-ANGULO.md` = `roteiro-crivo/crivo-angulo-r2.md`; anedotas próprias 95%). Notas da r2 aplicadas: N31 sem o eco do wDAQ; N38b sem afirmar que PAS sofre mais (fica na 2ª pessoa).
- YMYL: sem diagnóstico; N36 "the pattern rhymes" (não diz que é burnout; OMS: "not classified as a medical condition"); N46b encaminha a médico/terapeuta se durar meses ou vier com desesperança.

## Storyboard (`STORYBOARD.md`, `storyboard.json`): 173 planos, 0 avisos de ritmo
| tipo | planos | tempo |
|---|---|---|
| IA (Codex, estilo D2) | 128 | 17:01 |
| parallax 2.5D (fundo + Mira recortada) | 3 | 0:17 |
| reuso (só depois de 3:00) | 18 | 2:20 |
| **foto real Pexels** | 9 | 1:03 |
| **vídeo real Pexels** | 9 | 0:45 |
| cartela (silenciosa) | 6 | 0:18 |

Ritmo: até 1:00 planos ≤ 5 s; de 1:00 a 2:30 ≤ 8 s; depois de 2:30, entre 6 e 15 s. **Imagens novas para o e2: 134** (`cenas.json` 105 com a Mira, inclui 3 recortes de parallax · `cenas_sem_mira.json` 29 com `--sem-refs`, inclui 3 fundos).
**Planos reais: 18 já baixados e conferidos olhando** (3 quadros por vídeo), cada um casando com a frase narrada; 9 reprovados olhando e trocados na r1 (`planos-reais.md`, `stock/`, `stock/CREDITOS.json`, `cenas_stock.json`, `stock-usados.json`). 1º minuto: S01 vídeo (celular acendendo, 0:00), S02 vídeo (mãos digitando), S03 foto (celular na mesa). Nada esotérico/religioso.

## Fontes (`SOURCES.md` + `fontes-checadas.md`, conferidas por DOI/PubMed)
Aron & Aron 1997 (JPSP) · Helgeson & Fritz 1998 (PSPR) e Fritz & Helgeson 1998 (JPSP 75(1)) · Impett et al. 2012 (sacrifício e supressão) · Hochschild 1983 (*The Managed Heart*) · Maslach & Leiter (burnout) + OMS CID-11 2019 · Singer & Klimecki 2014 (Current Biology) · Klimecki et al. 2014 (SCAN; só mulheres, ~25 × 28) · Grant 2013 (*Give and Take*, "otherish"; sem o "60%" da HBR).

## Para o e2 (Sonnet)
1. **Voz:** `tts_fish.py` Emily `drama-3`, **velocidade 1.0** (como o 001; o `canal.yaml` ainda diz 0,92, pendência do Rodrigo), `--video 84`, por frase; Whisper bloco a bloco. Se a duração real ficar < 20:00, avisar no pacote para o título A usar a duração real.
2. **Imagens:** `img_codex.py sensitive-en cenas.json imagens --video 84` e `cenas_sem_mira.json --sem-refs` (ver "Como gerar" no `STORYBOARD.md`); chroma dos `M*` (parallax); conferir anatomia ("exactly two arms") e uma Mira por cena; refazer molduras/painéis.
3. **Montagem** com tempos reais, planos reais com a grade aquarela (push ≤ 1,06), cartelas **sem SFX**; render no Runpod; QA; pacote (`stock_pexels.py creditos` na descrição; capítulos pelos estágios).
4. **Thumbs já prontas** em `thumbs/thumb-A/B/C.jpg` (fora do git; composição em `thumbs/compor.py`). Registrar a vencedora depois do "Testar e comparar".
5. Antes da voz (menor, opcional): conferir no texto original o "empathic distress" (Singer & Klimecki, N37–N39) e o "otherish" (Grant, N52); hoje vêm de resumo/fontes secundárias. Nenhum número depende disso.
6. Entrega: `tools/entregar_drive.sh sensitive-en 002-giving-too-much`.
