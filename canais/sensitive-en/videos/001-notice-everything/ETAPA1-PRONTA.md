# ETAPA 1 PRONTA · sensitive-en/001-notice-everything · 09/12/2026 (Opus)
`youtube.videos` id **83** · status `roteiro` · pago na etapa 1: **US$ 0** (bases de thumb no Codex; Pexels grátis).

## Embalagem (crivo da casa r3 + 2º parecer GPT)
| par | título | thumb | crivo casa r3 | GPT (gpt-6.2-sol) |
|---|---|---|---|---|
| **A** ✅ | What Happens When a Sensitive Person Hears "I'm Fine" | `thumbs/thumb-A.jpg`: Mira chorando, mãos no colarinho, fundo escuro; "SENSITIVE / PEOPLE / HEAR IT" (Anton branco/amarelo) | APROVADO | APROVADO |
| **C** ✅ | 8 Things Highly Sensitive People Notice Before Anyone Else | `thumbs/thumb-C.jpg`: Mira encolhida no chão ao luar (silhueta); "THEY / NOTICE / FIRST" | APROVADO | AJUSTAR (sugere "IT HITS LATER" = `thumbs/thumb-C-alt.jpg`) |
| B ❌ | A Sensitive Person Hears "I'm Fine." What Happens Next? | `thumb-B.jpg` "“I'M FINE.”" | REPROVADO | REPROVADO |

Regra de 07/12: r3 com ≥ 2 aprovados → segue com **A e C**. **Para o Rodrigo decidir:** (1) se quer a C com "IT HITS LATER" (`thumb-C-alt.jpg`); (2) se quer recuperar a B com `thumb-B-alt.jpg` ("SHE'S NOT.", GPT: AJUSTAR), o que exige nova rodada de crivo. Detalhes: `EMBALAGEM.md`, `CRIVO.md`, `crivo-gpt-r2/saida/CRIVO-GPT.md`.

## Roteiro
- **3.022 palavras → ~26:00** a 122 ppm (Emily drama-3, velocidade 0,92; pausas e cartelas incluídas). Fonte única `roteiro.py` → `SCRIPT.md`, `blocos.json`.
- Gancho de cena + virada ≤ 0:30 (título A pago em ~0:05); 1ª fonte nomeada em ~1:27 (N08); N07 = "não é diagnóstico"; 8 coisas (2 por letra DOES); a conta em ~3/4 (~19:08 de ~26:00); 3 hábitos próprios; fecho aforístico; CTA de 1 frase.
- **Detector de cópia: 1/100** (`SIMILARIDADE.md`).
- **Crivo de ângulo:** r1 REPROVADO (cenas e arco da Kati Morton/Freyia/Canaries) → reescrita → **r2 APROVADO** (`CRIVO-ANGULO.md` = `roteiro-crivo/crivo-angulo-r2.md`; anedotas próprias 86%). Ajustes pontuais da r2 aplicados (N03, N45, PISTAS, ANGULO).

## Storyboard (`STORYBOARD.md`, `storyboard.json`): 196 planos, 0 avisos de ritmo
| tipo | planos | tempo |
|---|---|---|
| IA (Codex, estilo D2) | 138 | 19:42 |
| parallax 2.5D (fundo + Mira recortada) | 9 | 1:04 |
| reuso (só depois de 3:00) | 13 | 1:57 |
| **foto real Pexels** | 13 | 1:43 |
| **vídeo real Pexels** | 13 | 1:05 |
| cartela (silenciosa) | 10 | 0:30 |

**Imagens novas para o e2: 156** (`cenas.json` 117 com a Mira, inclui 9 recortes de parallax · `cenas_sem_mira.json` 39 com `--sem-refs`, inclui 9 fundos). Planos reais: **26 já baixados e conferidos** olhando 3 quadros, cada um casando com a frase narrada (`planos-reais.md`, `stock/`, `stock/CREDITOS.json`, `cenas_stock.json`); nada esotérico/espiritual/religioso.

## Fontes (`SOURCES.md`, todas conferidas na fonte primária)
Aron & Aron 1997 (JPSP) · Aron 1996 (livro) · Aron 2010 (livro) + ensaio Aeon (DOES) · Jagiellowicz 2011 (SCAN) · Acevedo 2014 (Brain & Behavior) · Pluess 2018 (Dev Psych) · Lionetti 2018 (Transl Psychiatry) · Belsky & Pluess 2009 (Psych Bull) · Aron, Aron & Jagiellowicz 2012 (PSPR) · Wolf et al. 2008 (PNAS) · Greven 2019 (Neurosci Biobehav Rev).

## Também feito
- `canal.yaml`: voz Emily `a325095a7cc049cebf39b1de9464fc73`, `drama-3`, velocidade 0,92, ppm 122, palavras 2.900–3.300; `biblia/voz.md` e `biblia/roteiro.md` atualizadas (meta de palavras = minutos × ppm).
- `biblia/thumb.md` e `biblia/visual.md` §8: lição das thumbs vencedoras; `biblia/visual.md` §6: regra dos planos reais.
- Aviso do `sensitive-en` no README da bíblia dos outros 6 canais.

## Para o e2 (Sonnet)
Voz (`tts_fish.py`, drama-3 ≈ US$ 1) → imagens (`img_codex.py`, ver "Como gerar" em `STORYBOARD.md`; chroma dos `M*`) → montagem com tempos reais → render Runpod → QA → pacote (registrar variantes A e C em `youtube.embalagem_variantes`) → Drive. Sem SFX de texto (cartelas em silêncio).
