# ETAPA 1 pronta · dossie-es/025-calvi-banco-vaticano (youtube.videos id 81) · 08/12/2026

Custo pago da etapa 1: US$ 0 (sem voz/imagens/render). Status no banco: `producao`, título = T1.

## Embalagem (crivo independente, aprovada 3/3 na r3; variantes registradas em `youtube.embalagem_variantes`)
| | Título | Padrão título | Thumb (padrão visual · texto) | Rodada |
|---|---|---|---|---|
| A/T1 | MAFIA SICILIANA: los dos banqueros que llevaron su dinero al Vaticano | TEMA: aposto (69 car.) | objeto-simbolo: cofre cinza-médio com o brasão vaticano esmaltado + coppola preta em cima · "MAFIA SICILIANA" cor papel sobre ardósia | r2 (r1: livro repetia o 006 A) |
| B/T2 | Cómo la mafia siciliana escondió su dinero en el banco del Papa | Cómo + revelação (63) | documento-evidencia: ação ao portador com brasão chapado em oval verde-escuro (≥ 40% da altura) · "AL PORTADOR" impresso pequeno + "MAFIA SICILIANA" manuscrito grosso (≥ 1/5 da altura) | r3 (r1 = tira recortada do 018 A; r2 = selo dourado + cabeçalho = 017 B) |
| C/T3 | La Mafia Siciliana Escondió al Banquero del Papa \| Expedientes del Banco Vaticano | caso + série (81) | cena-acao: Palermo 1979 de dia, homem grande de coppola segura a porta e olha por cima do ombro; banqueiro de terno cinza entra com pasta com o brasão · "MAFIA SICILIANA" preto no céu claro + sello vermelho "1979" | r3 (r1 ferida/rosto; r2 figurinhas de costas em S. Pedro + "¿SOCIOS?") |

## Promessa e onde é paga
"Como o dinheiro da mafia siciliana entrou no banco do Vaticano pelas mãos de Sindona e Calvi, e quem foi cobrá-lo."
- Hook 0:00–0:34 (N001–N004): Sindona "sequestrado" em NY estava escondido pela máfia em Palermo → "Esta es TODA la historia… el dinero de la mafia siciliana, y quién fue a cobrarlo."
- ~1:01 sentença de Roma 2010 (máfia lavava no Ambrosiano e no IOR); Calvi entra em ~1:40 (exp 2).
- Mecanismo: exp 3–4 e 7 (Manágua 2:25, ações ao portador 3:22, Lima 7:02–8:27).
- "Quem foi cobrar": exp 11 La Frente (11:33) + Cierre (12:39–13:19).

## Roteiro
- 1.888 palavras, ~13:19 (est. WPS 2,38); 11 expedientes + hook + cierre (aforismo + pergunta).
- Ângulo: o dinheiro da mafia siciliana no banco do Vaticano contado por papéis datados (revista, cheque, decreto, ações, maletas, heroína, banco de Lima, envelope, pasta, resgate, testa), com núcleo LatAm (Manágua/Lima/Malvinas) que a manada não abre.
- SIMILARIDADE: **8/100** (`SIMILARIDADE.md`).
- Crivo de ângulo: **aprovado na r3** (r1 e r2 reprovadas por sequência de pontes do yW/F2); cota 9/11 = 82% (`CRIVO-ANGULO.md`, `roteiro-crivo/`).
- Revisão nativa + de fatos aplicada (`REVISAO-roteiro.md`); fontes por bloco em `SOURCES.md`.
- CTA de inscrição: N036 (fim do exp 7), ~8:19 / 63%, 233 s depois do CTA da HQ → **APROVADO** (saída em `ETAPA1.md`).

## Storyboard
253 planos, 204 imagens novas no vídeo + 3 thumbs-base (207), reuso 19,4% (25,7% após 3 min; 0% antes), plano médio 3,16 s, 23 cortes no 1º min, 23 rótulos, 0 avisos. Bloco do CTA = 2 reusos calmos abertos, sem rótulo.

## O que a etapa 2 precisa
1. Voz (Fish, voz do canal) a partir de `blocos.json`; imagens dos 207 prompts de `cenas.json` (Codex, um vídeo de cada vez); teto US$ 12, tudo com `--video 81`.
2. **3 thumbs, uma por conceito: A/B/C = T1/T2/T3.** `src/Thumbnail.jsx` ainda tem o corpo de composição do 024 (MAFIA DE CHICAGO / SIN CAPONE / CHICAGO 1931): reescrever com os textos do 025 (ver comentário no topo). Notas do crivo r3 em `CRIVO.md` (A: cofre cinza-médio com rim light, coppola separada; B: brasão chapado, sem brilho dourado, manuscrito em fonte ≠ 023 C; C: nada no ombro, céu claro livre no terço sup. direito).
3. Textos herdados de Video.jsx/labels.jsx já trocados para Nº 025. Sem mapas (labels.jsx vazio).
4. Conferir na montagem a cronologia dos cartões de data (nota opcional do crivo r3) e os rótulos de nome (só "resembling" para figuras públicas; violência sempre de longe, sem corpos).

## Pendências menores
- Backlog: item 62 já `em_producao` na seção gerada (não editada).
