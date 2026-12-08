# Psicologia (subnicho) · ANÁLISE · 08/12/2026

**Resumo**
1. **TESTAR** um canal **en** de **comportamento humano e vieses** no formato **"Every X Explained"**, com o ângulo **"o estudo por trás de cada item"** (selo *se sustenta / frágil / mito*). Proposta em `PROPOSTA.md`.
2. Melhor sinal da coleta: títulos "Every/Todos… Explained" têm a **maior mediana de views em todos os idiomas** (en 101 mil, es 50 mil, fr 45 mil, pt 41 mil, de 37 mil) com pouca oferta (37 vídeos en) e canais novos pegando (Cérebro em Pauta pt: 4,5 meses, 1,15 mi; Insomniac Explains en: 6,7 meses, 380 mil).
3. Idioma pela matriz: **en 7,05**, es 6,70, pt 6,05, de 5,90, fr 5,80; o en vence nas 2 sensibilidades.
4. Visual: o único caso misto (Dinguerie, fr) usa ~40% stock + ~35% IA + ~25% texto; o nosso molde: stock (Pexels API) ~35%, IA ~40%, texto ~25%. Custo **~US$ 1,5–2/vídeo** (R$ 8–11).
5. Maior risco: "conteúdo inautêntico" (CEOzoned foi desmonetizado com "The ENTIRE History of X") + YMYL; mitigação: estudo citado em cada item, nada clínico nos 20 primeiros, 2 vídeos/semana.

Fonte de tudo: arquivos desta pasta (coleta de 08/12/2026). [O] = observado nos dados; [I] = inferência minha.

## 1. Subnicho
Mediana de views do top ~20 da busca "este ano" (mil) e nº de outliers (o):

| Subnicho | en | es | pt | fr | de | Risco de política | Encaixe (stock+IA) |
|---|---|---|---|---|---|---|---|
| Linguagem corporal | **436** (0o, 9 VPH>500) | 240 | 77 | 119 (10o) | 8 | baixo | alto (stock de gente) |
| Psicopatas/sociopatas | **333** (8 VPH>500) | 124 (7o) | 6 | 25 | **286** | baixo-médio | alto |
| Trauma (infância) | 104 | **290** | **275** | 40 | 110 | **alto (YMYL)** | médio |
| Relacionamentos | 76 | **289** (8o) | 98 | 84 | 173 (11o) | baixo | alto |
| Ansiedade | 33 | 248 | 163 | 58 | 19 | alto (YMYL) | médio |
| Procrastinação/hábitos | 99 (5 VPH>500) | 163 | 196 | 3 | 42 | baixo | alto |
| Estoicismo | 66 | 145 | 145 | 21 | 21 | baixo | médio (dono: 45% en) |
| Narcisismo | 58 | 92 (7o) | 64 (7o) | 58 | 34 (8o) | baixo-médio | médio |
| Personalidade | 1 | 93 | 112 | 53 | 114 | baixo | médio |
| Depressão | 125 | 35 | 17 | 21 | 23 | **alto** | baixo |
| Manipulação/dark | 68 | 27 | 13 | 4 | 6 | médio | alto |
| Introvertidos, autoestima, empatas, $ | ≤ 96 | baixo | baixo | baixo | baixo | baixo | — |

Atenção: veículos grandes (Big Think, LADbible, ARTE, ZDF) inflam alguns topos (ex.: linguagem corporal en, 45% de um só canal).

**Top 3 (para nós)** [I]:
1. **Comportamento e vieses** (linguagem corporal + manipulação + tríade sombria + procrastinação): demanda en alta (436/333/99 mil), risco baixo, stock de pessoas encaixa. Evidência: Dinguerie "Chaque technique de manipulation" 473 mil; Duo "Todas as técnicas de manipulação" 877 mil; EverythingProfessor "Every Negotiation Tactic" 811 mil.
2. **Relacionamentos/apego**: es 289 mil e de 173 mil, 11 outliers em de; canais novos de "apego evitativo" com muitos outliers (Psyché Évitante 2,5 mil inscritos, 37 outliers; Vermeidende Seele 4,8 meses, 25; L'Esprit Évitant 1,4 mês). Sinal de onda, mas já clonado em fr/de.
3. **Trauma/ansiedade**: maior demanda em es/pt (290/275 mil), mas YMYL alto, dominado por terapeutas com rosto (Lukas Klaschinski, Andréa Vermont, Ana Beatriz). Só depois do YPP e com muito cuidado.

Formato que atravessa os subnichos [O]:

| Padrão de título | en: mediana (vídeos/outliers) | es | pt |
|---|---|---|---|
| **Every/Todos… Explained** | **101 mil** (37/9) | **50 mil** (26/2) | **41 mil** (24/7) |
| People who… / personas que | 11 mil (155/39) | 28 mil (92/26) | 18 mil (39/11) |
| Signs / señales / sinais | 16 mil (137/25) | 3 mil | 9 mil (141/32) |
| Carl Jung | 11 mil (771/149) | ~0 | 16 mil |

Jung está **saturado** (771 vídeos en; "carl jung" aparece em 24% dos outliers **e** em 23% dos comuns: lift 1,07). "Every X Explained" é o mais forte por vídeo e o menos ofertado.

Canais pequenos/novos que deram certo (de `canais.csv`) [O]:

| Canal | Idioma | Idade | Inscritos | Maior vídeo |
|---|---|---|---|---|
| Cérebro em Pauta | pt | 4,5 m | 31 mil | Todos os Transtornos Mentais Explicados (1,15 mi; 47× a mediana) |
| Insomniac Explains | en | 6,7 m | 6,7 mil | The Dark Side of Every Personality Type (380 mil) |
| Inner Lens | en | 6,7 m | 12,7 mil | 10 Innocent Behaviors… Childhood Trauma (596 mil) |
| ProfundaMente | es | 12 m | 16,6 mil | Señales de que Eres ATRACTIVO… (1,2 mi) |
| Espera, Te Explico | es | 5,8 m | 7,5 mil | Todos los Trastornos… Explicados (167 mil) |
| The Psychology of Mindset | fr | 10 m | 28 mil | SI TU VIS SEUL… (409 mil) |

O "dono" do formato em en é o EverythingProfessor (725 mil inscritos, 16,7 meses, mediana 166 mil, máx 6,7 mi "Every Mental Disorder"); Apex (162 mil), Mindfo e Zayn Arts copiam com 89–325 mil. Há espaço, mas não é vazio.

## 2. Idioma (matriz do playbook: D 30%, C 25%, RPM 20%, V 15%, R 10%)
Dados [O]: mediana das medianas en 69 mil, es 93 mil, pt 67 mil, fr 24 mil, de 22 mil; VPH > 500: en 38, es 11, pt 8, fr 10, de 19; mediana de inscritos dos canais: en 340 mil, es 299 mil, pt 171 mil, fr 59 mil, de 41 mil; canais peq./novos com outlier: en 6, es 4, pt 4, fr 10, de 12.

| Idioma | Demanda | Concorrência | RPM | Viabilidade | Risco | **Total** | Pesos iguais | RPM 30/D 20 |
|---|---|---|---|---|---|---|---|---|
| **en** | 7 | 4 | 10 | 9 | 6 | **7,05** | 7,2 | 7,35 |
| es | 9 | 5 | 4 | 9 | 6 | 6,70 | 6,6 | 6,20 |
| pt | 7 | 5 | 3 | 10 | 6 | 6,05 | 6,2 | 5,65 |
| de | 4 | 7 | 8 | 5 | 6 | 5,90 | 6,0 | 6,30 |
| fr | 4 | 7 | 6 | 7 | 6 | 5,80 | 6,0 | 6,00 |

Notas: demanda = medianas + VPH (es tem a maior mediana, en a maior velocidade); concorrência = tamanho dos donos × canais novos com outlier (en 4 por EverythingProfessor/PsychToons/Psychology Simplified, mas sem trava: há clones pequenos com tração); RPM psicologia EUA US$ 3,6–9,6 (vidIQ, certeza média), fator es/pt ~0,3×, fr ~0,6×, de ~0,8× (certeza **baixa**, `docs/rpm.md`); viabilidade = voz Fish + o Rodrigo lê (de: revisão fraca); risco igual (mesmas políticas). **Nenhuma trava** acionada. ru/ar: sem RPM utilizável → fora.
**Por que en:** RPM 2–3× maior e a maior velocidade (38 vídeos com VPH > 500); perde em mediana para o es, mas ganha nas 3 somas. **2º: es** (versão reescrita do mesmo conteúdo se o en provar). Com RPM a 30% o de (6,30) passa o es (6,20), mas fica atrás pela revisão (o Rodrigo não lê alemão).

## 3. Estilo
Dos 8 assistidos (contact sheets em `visual/`, estimativa visual) [O]:

| Canal | Views | Duração | Cortes/min | Stock × IA × texto |
|---|---|---|---|---|
| Dinguerie (fr) | 473 mil | 20 min | 29 | **40 / 35 / 25** (stock de pessoas, mascote IA, infográfico de ícones, cartões de frase) |
| PsychToons (en) | 5,8 mi | 15 min | 17 | 0 / 100 / cartões |
| Mentes Estóicas (es/pt) | 255 mil | 21 min | 17 | 0 / 100 (doodle) / palavras |
| Psychology of Mindset (fr) | 409 mil | 18 min | 8 | 0 / 95 / 5 |
| Inner Lens (en) | 596 mil | 15 min | 4 | 0 / 100 (vetor) / legenda |
| Jung Thoughts (en) | 3,1 mi | 22 min | 12 | 15 / 25 / 10 + 50% pinturas |

Padrão: 14–25 min (mediana 25 min nos outliers), voz contínua calma, **legenda queimada grande**, quase todos 100% ilustração. Stock real é raro → **diferencial** [I].
**Nosso molde** (por bloco de item, ~70–90 s):
- **Abertura do item:** ícone da grade (IA) faz zoom → título do item (texto).
- **Cena do comportamento:** stock real de pessoas (Pexels) ~35%: é onde o "isso acontece com você" convence.
- **O estudo:** ficha em Remotion (autor, ano, amostra, resultado, selo) + recriação IA do experimento (nunca foto de arquivo com direito) ~25%.
- **Explicação/mecanismo:** mascote IA próprio (Codex) ~40%.
- Ritmo: corte a cada 3–5 s nos 90 s iniciais, 6–8 s depois.

**Stock (licença e automação), `docs/bancos-midia.md`:** **Pexels** = grátis, API oficial (200 req/h, 20 mil/mês), uso comercial; proíbe pessoa identificável "em má luz" (atenção em manipulação/psicopatia: usar planos sem rosto ou IA). **Pixabay** proíbe uso automatizado em massa → só manual. Storyblocks (API só via parceria), Envato (proíbe bots), Adobe (caro) → fora. Content ID do Pexels **não medido** (certeza baixa): registrar id/autor de cada clipe e usar só o vídeo, sem áudio.
**Custo por vídeo** [I, base nos custos da casa]: voz Fish ~US$ 1–1,3; imagens Codex US$ 0 (60–80 imagens; fallback fal até ~US$ 4); Pexels US$ 0; Runpod ~US$ 0,10–0,20 → **~US$ 1,5–2** (pior caso ~US$ 6). Claude Max no fixo.

## 4. Embalagem
**Palavras que bombam (`palavras.csv`, lift = % em outliers ÷ % em comuns):** en "psychology of" 2,06, "empath" 1,74, "of people" 1,58, "people who" 1,54, "explained" 1,45; es "las personas" 1,80, "personas que" 1,57, "señales" 1,51; pt "sinais" 1,86. O "vida" do subnicho = **"Every … Explained"** + **"psychology of people who"**.
**Fórmulas de título:**
- `Every [categoria] & [o que faz com você], Explained` (EverythingProfessor: 6,7 mi; 4,2 mi; 2,6 mi)
- `Every [categoria] Explained in [N] Minutes` (Apex "Every Dream Type…" 325 mil)
- `The Psychology of People Who [comportamento banal]` (Psychology Simplified 3,2 mi; La Psicología Invisible 3,65 mi)
- `[N] "Normal" Things … That Signal …` (Inner Lens 404–596 mil)
**Thumb:** 2 padrões vencedores nos mosaicos: (a) **grade de 10–12 ícones rotulados** com título de 2–3 palavras em cima (EverythingProfessor, Cérebro em Pauta); (b) **bonequinho + frase em caixa amarela** (Psychology Simplified, La Psicología Invisible). Para "Every X": (a), fundo claro, ícones redondos coloridos do nosso mascote, ≤ 3 palavras (rótulos não contam). 19 de 48 thumbs de outliers têm 1–3 palavras.

## 5. Roteiro
Estrutura dos maiores [O, transcrições]:
- **Hook (0–50 s):** frase de identificação ("Tu te fais manipuler tous les jours…"; "Every morning, there are about 40 seconds…") → promessa numérica ("Eu vou explicar 12 transtornos um por um") → **gancho para o fim** ("deixei para o final aquele que o cinema mais distorceu", Cérebro em Pauta).
- **Corpo:** lista de 10–14 itens, ~1–1,5 min cada, do conhecido ao surpreendente; cada item = definição → exemplo do dia a dia → mecanismo.
- **Aviso** cedo (Dinguerie: "não é para você usar nos outros, é para reconhecer").
- CTA leve no meio/fim; 15–21 min.
**Nosso ângulo (não clonar):** a lista é o molde; o conteúdo é **o estudo**: cada item tem autor, ano, amostra, resultado e **se replicou** (selo). Itens desmentidos entram como "mito" (ex.: Stanford Prison, power posing): é o que a manada não faz. Fontes primárias (artigo, meta-análise) na descrição; passa no detector de cópia e no crivo de ângulo da casa.

## 6. Riscos e regras para o roteiro
| Risco | Política (`docs/politicas.md`) | Mitigação |
|---|---|---|
| Inautêntico / produção em massa | YPP: inelegível "AI-generated content made with generic or unoriginal templates" (página oficial); CEOzoned desmonetizado ~27/11 | estudo próprio por item, mascote e fichas próprios, stock real, voz com intenção, **2/semana**, títulos variados (não só "Every X") |
| IA como "especialista em saúde" | Tubefilter 13/07/2026 (certeza média): IA que "presents itself as a human expert providing advice… on health" | narrador nunca se diz psicólogo; nada de conselho clínico; rótulo de conteúdo sintético quando aplicável |
| Desinformação médica | 13813322: proibido contrariar autoridade de saúde sobre tratamento | nada de tratamento/remédio; citar meta-análises |
| Suicídio/autolesão | 2802245 e 6162278: descritivo não gráfico = anúncio pleno; cicatriz/sangue = sem anúncio | **fora dos 20 primeiros temas**; se tocar: findahelpline.com na descrição, sem imagem gráfica |
| YMYL (RPM perto de zero) | blog FluxNote (certeza baixa) | subnicho comportamental, não clínico |
| Pessoa identificável "em má luz" | licença Pexels | stock sem rosto nas cenas negativas ou IA |
| Content ID do stock | não medido | log de id/autor; só vídeo sem áudio; teste na fase 1 |
**Regras fixas do roteiro:** nunca diagnosticar ("se você tem X, você é Y"); frase de aviso no 1º minuto ("isto é educação, não diagnóstico; se algo pesar, procure um profissional"); toda afirmação com estudo e ano; separar "o estudo mostrou" de "dá a entender"; nada de transtorno como xingamento ("ele é psicopata").

## Limitações
RPM por idioma sem fonte boa (certeza baixa: usar o Studio do Dossier como âncora); EverythingProfessor e Insomniac Explains **não foram assistidos** (o formato vem de títulos, thumbs e da transcrição do Cérebro em Pauta); só 1 exemplo de stock + IA; Content ID do Pexels não medido; busca = top ~20 de relevância numa sessão sem login; handle do nome não conferido.
