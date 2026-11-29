# ETAPA 1 PRONTA: amostra ~2 min "Pulled From Shelves" (en), itens Lawn Darts + Clackers (29/11/2026)

Brief: `~/workspace/referencias/BRIEF-pfs-amostra-e1.md`. Gasto pago na etapa: **US$ 0**. Nada foi criado em `canais/`, no banco ou no backlog (o canal ainda não foi decidido).

## Pronto
| Item | Arquivo | Estado |
|---|---|---|
| Fatos | `SOURCES.md` | Lawn darts e clackers conferidos em fonte primária: Federal Register/CFR (govinfo), releases da CPSC (via Wayback, porque o cpsc.gov bloqueia a VPS), Public Law 100-613, Congressional Record de 1988, 413 F. Supp. 1281, 59 FR 9076. Tem as listas "frases seguras" e "não usar" |
| Roteiro | `roteiro.py` (fonte única) → `SCRIPT.md`, `blocos.json` | **320 palavras, ~2:05** estimado a 159 ppm (Hipótese até ter a voz), 13 blocos. Hook de 10,9 s no padrão dos modelos (§12). Item 1 ~56 s, ponte, item 2 ~47 s, NEXT UP seco |
| Storyboard | `STORYBOARD.md`, `storyboard.json` (A e B), `cenas.json`, `cenas-foto.json`, `clipes-ia.json` | **48 planos, 23,0 trocas/min, algo novo a cada 1,9 s** (planos + 18 rótulos que pulam). Só 1 plano acima de 4 s (o NEXT UP final, 4,1 s). Fonte marcada em cada plano |
| Variantes | `remotion/src/timeline-A.json` / `timeline-B.json` | **A:** 4 clipes image-to-video de 5 s (V01–V04, rótulo "AI RECREATION"). **B:** idêntica, com os 4 clipes trocados pelo mesmo still fotográfico com Ken Burns + parallax (`StillParallax`, rótulo "ILLUSTRATION") |
| Remotion "PFS" | `remotion/` (README, FONTES.md) | 20 tipos de plano + overlays (letreiro, selo do item, rótulo que pula) + whip; `tools/sfx_hooks.mjs` gera os ganchos de SFX (`sfx.json`) a partir do timeline. Copiado do lugares-guerra-en sem editar nada lá: KenBurns, DocGrifo, Numero, Mapa2D, LinhaTempo/EntaoAgora, Datilo, fontes |
| Teste | `remotion/stills/GRADE.jpg` (41 stills da Demo + 5) e `remotion/stills/GRADE-VIDEO.jpg` (48 planos da A + 4 da B) | Renderizado na VPS no `$TMPDIR`, sem erro; mídia que falta aparece como placeholder desenhado |
| Filme real | `licencas.md`, `midia/filme/` (fora do git) | 2 trechos do canal oficial da CPSC (**CC BY**, obra federal): parquinho de 1979 (5 s, C1) e pêndulo estilhaçando vidro no laboratório da CPSC (7 s, C3). **Crédito obrigatório:** "U.S. Consumer Product Safety Commission" na tela e na descrição |

## Decisões tomadas (editoriais menores)
1. **Por que Clackers está numa lista dos anos 80:** a própria CPSC chama o clacker de brinquedo do começo dos anos 70. O roteiro assume isso no ar ("Here's why it's on an eighties list") e se ancora num fato de 1985: US Marshals apreenderam ~4.600 unidades em Phoenix, numa caixa que dizia "SHATTERPROOF", e elas estilhaçaram no teste da CPSC (Release 85-065). A ponte planta o "shatterproof" e o fim do item paga. **No vídeo inteiro, ou isso basta ou o clacker sai da lista "80s"**: decisão do Rodrigo, que não trava a amostra.
2. **Correções que a checagem impôs ao rascunho do §5:**
   - nada de "half a pound of steel": a regra diz "up to half a pound, metal-tipped";
   - para 1978–1986 são **6.100 e pelo menos 8 em 10 abaixo de 15 anos** (o "3 em 4" vale para outra série);
   - sem "in her own yard" (não há fonte primária) e sem o nome da criança;
   - "plastic", não "acrylic";
   - a regra de 1971 **não proibiu** o clacker: proibiu o que não passasse no teste de 10 quedas de um peso de 5 lb de 48 pol. Isso virou o eixo "o que mudou" do item 2: "it didn't ban the toy, it banned the bad ones".
3. **Fora do roteiro de propósito (consenso da manada):** "US v. 50,000 Cardboard Boxes", o teste inglês de 17 marcas e "4 feridos + 2 incêndios", que estão no ToyAutopsy, e o "Not restricted, not age gated" do Crunchy. Também saiu o "23.000 psi" (sem fonte).
4. **1 comentário seco por item:** "Turns out a warning label can't argue with gravity." no item 1 e "The box said shatterproof. In the government's test, they shattered." no item 2.
5. **Os stills dos clipes IA são fotográficos** (`cenas-foto.json` + `visual-pfs-foto.yaml`, mãos e objetos sem rosto); o resto é cartoon chapado (`cenas.json` + `visual-pfs.yaml`). Motivo: o "movimento real" que falta para chegar ao ToyAutopsy (ANALISE-VISUAL §4) pede cara de filmagem.
6. **O NEXT UP é vago de propósito** ("the one parents thought was the safe choice"): não promete vídeo e não afirma fato sem fonte.

## O que a etapa 2 precisa fazer (Sonnet)
1. **Voz Fish en:** voz masculina americana casual, **diferente da "Narrator" do lugares-guerra-en**. Escolher na biblioteca e, se houver dúvida, gerar 2 vozes curtas para o Rodrigo. Rodar `tools/tts_fish.py` por bloco do `blocos.json` (sem `--video`, porque não há linha em `youtube.videos`; lançar o custo à mão em `financas.consumo` com nota "amostra PFS"). Conferir com Whisper e recalcular os tempos dos planos pelas palavras (os timelines atuais são estimados: `"estimado": true`).
2. **Imagens Codex (US$ 0), 10 cartoon + 4 fotográficas.** O `img_codex.py` exige um canal existente: usar `lugares-guerra-en` só como casca, com `--visual visual-pfs.yaml` (ou `visual-pfs-foto.yaml` para `cenas-foto.json`) `--sem-refs --sem-fallback --ignorar-portao --tamanho 1536x864`, saída em `remotion/public/img/`. Os objetos O01/O02 vêm em fundo liso: recortar para PNG com alfa (sem PNG, o componente desenha o objeto em SVG).
3. **Documentos PD em `remotion/public/img/`:** recortes dos PDFs do govinfo: 35 FR 19267 (exceção de 1970), 53 FR 46839 (16 CFR 1306, "banned hazardous product"), 36 FR 22059–22061 (teste do clacker) e Congressional Record de 18/05/1988 (**recortar sem o nome da criança**). Passar a posição do grifo (`docs_pos`); sem ela, o DocGrifo grifa uma faixa genérica.
4. **Variante A:** 4 clipes image-to-video de 5 s a partir dos stills V01–V04 (`clipes-ia.json`), no fal com Kling 2.5 Turbo Pro ou 2.6 Pro sem áudio. **Conferir o preço no fal antes.**
5. **SFX:** `node remotion/tools/sfx_hooks.mjs` (pop, whoosh, ding, stamp) com biblioteca CC0 ou sintetizados, trilha leve, mix a −15 LUFS.
6. **Pré-QA:** stills e `preqa_visual.py`. Depois, **render das 2 variantes no Runpod** (`tools/render_runpod.sh`; o `node_modules` do projeto é symlink para o do 017-gulag: no Pod, `cp -a` ou `npm ci` com remotion 4.0.539). Entrega A × B no Drive.

## Custo previsto da etapa 2
| Item | US$ |
|---|---|
| Fish ~2 min (+ amostras de voz) | ~0,15–0,30 |
| Codex, 14 stills | 0 |
| 4 clipes IA (A), ~US$ 0,35 cada + 1 refação | ~1,40–1,75 |
| Runpod, 2 renders de ~2 min | ~0,10–0,20 |
| Pré-QA visual (API) | ~0,02 |
| **Total** | **~US$ 1,70–2,30** (a B sozinha sai por ~US$ 0,30) |

## Riscos abertos
- **Década do clacker** (decisão 1).
- **Licença dos filmes:** obra federal + CC BY da CPSC, mas filmes dos anos 70 às vezes eram de produtora contratada; nos 2 trechos não há crédito de terceiro. O risco de Content ID é baixo, não zero.
- **Componentes:** o Mapa2D só tem a Califórnia (por isso Phoenix entrou como cartão datilografado), não há anticolisão de rótulos e o grifo é genérico enquanto não houver `docs_pos`.
- **Ritmo da voz:** os 159 ppm são Hipótese. Se a voz sair mais lenta, a amostra passa de 2:10: cortar o L1 ("Americans bought about a million a year") ou a frase da Riverside.
