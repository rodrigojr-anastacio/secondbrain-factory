---
name: roteiro
description: Use para escrever ou revisar o roteiro de um vídeo da fábrica do YouTube a partir do BRIEF.md - segue a bíblia do canal (canais/<slug>/biblia/roteiro.md, que define estrutura, hook, capítulos, transições, fecho e tamanho), edita o roteiro.py (fonte única) e gera SCRIPT.md, blocos.json e SOURCES.md, com loops pagos e fatos com fonte.
---

# roteiro: roteiro.py → SCRIPT.md, blocos.json, SOURCES.md

Raiz do repo: `~/workspace/fabrica-youtube`. Pasta do vídeo: `canais/<slug>/videos/NNN-slug/` (abaixo, `$V`).
Procedimento-base: `playbooks/produzir-video.md` §2. Modelo recomendado: **opus** (etapa `roteiro` ou `roteiro-storyboard` do `tools/claude_run.py`).

**Caixinha do canal:** a estrutura do roteiro **não é da fábrica, é do canal.** Cada canal tem a sua em `canais/<slug>/biblia/roteiro.md`, e ela prevalece sobre `conhecimento/`. Nunca use estrutura, hook ou tom de outro canal. Ex.: `historia-ptbr` = narrativa contínua com eras ligadas (History in Minutes); `dossie-es` = EXPEDIENTES curtos encadeados (Archive in Minutes); `lotr-fr` = do familiar à pergunta, cronológico com payoff no fim. O erro de 04/11/2026 (capítulos-objeto do Archive no Irã do historia-ptbr) está em `conhecimento/anti-padroes.md` §8.
**Ramo da bíblia (28/11/2026):** se `<pasta do vídeo>/RAMO.txt` existir, ou o brief/ângulo do vídeo disser `RAMO: <pasta>` (ex.: `biblia-ingreso`), a bíblia do vídeo é `canais/<slug>/<pasta>/`: leia o README do ramo primeiro; o que o ramo define prevalece; o que ele não define herda de `biblia/`. Avalie o vídeo pelas regras do ramo, nunca pelas regras do padrão que o ramo substitui. Sem ramo = `biblia/`. Onde este texto diz `biblia/`, leia "a bíblia do vídeo".

**historia-ptbr, versão da bíblia (desde 07/11/2026):** **v2 vale a partir do 006; vídeos 001–005 seguem a v1 em `canais/historia-ptbr/biblia/roteiro-v1.md`.** Em vídeo ≥ 006: (a) declare a `Pergunta central: …?` no topo do `SCRIPT.md` (o `roteiro.py` escreve a linha); (b) rode o checklist v2 (passo 6b); (c) grave `biblia_versao='v2'` no banco (passo 7). Em 001–005, não use a v2 nem o checklist v2. Outros canais: ignore este parágrafo.

## Antes de agir
1. **Primeiro a bíblia:** `canais/<slug>/biblia/README.md` (canal-modelo e "o que NÃO fazer aqui") e `biblia/roteiro.md` inteiro (estrutura, hook, transições, fecho, tamanho, tom, checklist). Para o título de trabalho, `biblia/titulo.md`; para a voz (tags, pausas), `biblia/voz.md`.
2. Leia `$V/BRIEF.md` (referência, duração-alvo, loops, teto) e, se houver, `$V/ref/*.txt`.
2b. **Leia `$V/EMBALAGEM.md` e `$V/CRIVO.md`** (desde 14/11/2026, todo vídeo novo). Sem `CRIVO.md` **APROVADO**, não escreva o roteiro: rode antes a skill `embalagem`. A seção **Obrigações** é contrato: o **hook e o 1º minuto pagam a promessa aprovada** (frase-âncora), e o capítulo/expediente que paga o T2 entra até o tempo indicado.
3. Leia `canais/<slug>/canal.yaml` e as regras gerais: `conhecimento/roteiros.md`, `conhecimento/hooks.md` e `conhecimento/anti-padroes.md`.
4. Use como modelo o `roteiro.py` do **vídeo anterior do mesmo canal** (nunca de outro canal), exceto onde a bíblia revogou algo depois dele.

## Passos
0. **Forma da referência, conteúdo nosso (16/11/2026).** Leia o `$V/ANGULO.md` (skill `pesquisa-referencia`, passo 7; sem ele, faça-o antes). A transcrição do canal-modelo (`$V/ref/`) serve **só para a forma** que a seção "Forma (modelada)" da bíblia descreve (tempo até a promessa, transições, loops, fecho). **Proibido:** reescrever/traduzir a transcrição, seguir a ordem de beats dela, usar a anedota-hook ou as anedotas/números que o `ANGULO.md` marcou como consenso da manada como cena principal. **Fatos vêm de pesquisa própria** (livros, artigos acadêmicos, enciclopédias, arquivos, dados oficiais) e vão para o `SOURCES.md` com a fonte de verdade; transcrição de concorrente **nunca** é fonte de fato nem de sequência. Cumpra a **cota de anedotas/dados próprios** da seção "Conteúdo (nosso)" da bíblia do canal (fora de todas as transcrições da manada) e marque no `SOURCES.md` quais são.
1. **Estrutura:** monte o esqueleto exatamente como `biblia/roteiro.md` define (hook, nº e tipo de capítulo, ligação entre capítulos, fecho). Defina o **fio condutor** e os **loops** e onde cada um é pago.
2. **Hook:** o molde da bíblia, **pagando a promessa do `EMBALAGEM.md`** (o espectador que clicou pelo T1/T2 + thumb reconhece nos primeiros 30–60 s o que foi prometido). Modele a técnica da referência; **nunca traduza nem copie** o texto, e a anedota do hook **não** pode ser a de nenhum vídeo da manada (`ANGULO.md`). Se, ao escrever, a promessa se mostrar incumprível com os fatos, **não mude o título por conta própria**: registre em `ETAPA1.md` e volte à skill `embalagem` (nova rodada de crivo).
3. **Escreva no `roteiro.py`** (nunca nos arquivos gerados): um bloco `N...` = um arquivo de áudio (2–4 frases); marque `IDEIA` nos blocos que abrem ideia nova (vira `"ideia": true`, usado nas pausas do `build.py`).
   **Escreva para a fala** (regra geral em `conhecimento/roteiros.md`): frases de 4–14 palavras, vírgula onde se respira, "…" só na virada, números por extenso. Tags de tom, `[break]` e pausas: siga `biblia/voz.md` do canal.
   **Texto na tela** (rótulos, cartões de data, placas de capítulo): siga `biblia/visual.md` do canal. Mapas sem texto + rótulos em `src/labels.jsx`.
4. **Fatos:** cada número/data com fonte em `SOURCES.md`; estimativa dita como estimativa; fato não confirmado como `[PENDENTE]` com versão alternativa (não trave).
5. **Gere e valide:** `cd $V && python3 roteiro.py` (gera `SCRIPT.md`, `blocos.json` e, se o storyboard já estiver no arquivo, `cenas.json`/`STORYBOARD.md`/`storyboard.json`).
6. Conte as palavras: `python3 -c "import json,re;b=json.load(open('blocos.json'));print(sum(len(re.sub(r'\[[^]]*\]','',x['texto']).split()) for x in b))"` e compare com a tabela "Tamanho" da bíblia (ritmo medido da voz do canal).
6b. **Só historia-ptbr ≥ 006 (checklist v2):** `python3 ~/workspace/fabrica-youtube/canais/historia-ptbr/tools/checklist_roteiro_v2.py $V` (estima os tempos a 130 ppm antes da voz). Código 1 = reprovou: corrija e rode de novo (vale o limite de 2 rodadas do loop). Cole a saída no `ETAPA1.md`; os 3 itens MANUAL (cena por capítulo, humor, teste da troca) você confere lendo.
6c. **Detector de cópia + crivo de ângulo (todo vídeo novo, desde 16/11/2026; antes do storyboard e da voz):**
   ```bash
   tools/.venv/bin/python tools/similaridade_roteiro.py $V --video <id>     # refs = $V/ref/manada-*.txt (+ outras .txt/.vtt de ref/)
   ```
   Grava `$V/SIMILARIDADE.md/.json`: nota 0–100 por referência (cobertura de blocos "gêmeos" × mesma ordem × trigramas; referência em outro idioma é traduzida pelo Haiku com cache, ~US$ 0,01). Código 0 = ok, 2 = atenção, 3 = **cópia**. Depois, dispare o **crivo de ângulo** num Task separado, em primeiro plano, com o prompt de [`CRIVO-ANGULO.md`](CRIVO-ANGULO.md) (revisor sem o seu contexto: recebe só os arquivos). Ele grava `$V/roteiro-crivo/crivo-angulo-r<n>.md` e copia a última rodada para `$V/CRIVO-ANGULO.md`.
   - **Cópia (código 3) = reprovado automático**; atenção = o crivo decide olhando os trechos. Reprovado → reescreva os blocos/capítulos apontados (troque cena, ordem, anedota; nunca só sinônimos), rode o detector de novo e chame um revisor **novo**. **Máx. 2 rodadas de reescrita**; ainda reprovado → `$V/BLOQUEIO.md` (com a palavra "ângulo") e pare a etapa.
6d. **Só dossie-es: CTA de inscrição (27/11/2026).** A frase é fixa e vem de `canais/dossie-es/cta/inscricao/inscricao.py` (`TEXTO`; nunca redigite nem acrescente "Porque…"), como último bloco de um expediente forte, ~60% (55–70%), ≥ 2 min do CTA da HQ, com o re-hook no bloco anterior (`canais/dossie-es/biblia/roteiro.md`, Estrutura item 6). Depois do `roteiro.py`: `tools/.venv/bin/python canais/dossie-es/cta/inscricao/inscricao.py roteiro $V` → APROVADO (código 1 = reprovado: ele lista os lugares válidos). Cole a saída no `ETAPA1.md`. O crivo de ângulo não julga esse bloco.
7. Atualize o status: `psql -d vida -c "UPDATE youtube.videos SET status='roteiro', atualizado_em=now() WHERE id=<id>"`. No historia-ptbr ≥ 006, junto: `biblia_versao='v2'` (versões em `canais/historia-ptbr/biblia/README.md`).

## Critérios de pronto (avaliar)
- **Passa no checklist de `canais/<slug>/biblia/roteiro.md`** item por item (marque cada um no `ETAPA1.md`).
- **Promessa da embalagem paga:** cite no `ETAPA1.md` o bloco e o tempo estimado em que o hook/1º minuto pagam a promessa do `EMBALAGEM.md` (frase-âncora) e onde o T2 é pago; o `SCRIPT.md` leva no topo `Promessa: …` e `Títulos: T1 … / T2 …`.
- Nada da lista "O que NÃO fazer aqui" do `biblia/README.md` (ex.: no historia-ptbr, nenhum capítulo-objeto; no dossie-es, nenhuma narrativa sem expedientes).
- Título (e os 3 do `youtube.txt`) sem morte/morreu/morto/assassinado e equivalentes es/en, nem "chocante/perturbador/massacre" (`conhecimento/politicas-youtube.md`); na narração a morte entra com contexto factual (quem, quando, onde, por quê), sem adjetivo chocante.
- Tamanho dentro da faixa da bíblia para a duração-alvo.
- Todo loop aberto é pago; todo fato tem fonte em `SOURCES.md` (fonte própria; transcrição de concorrente não conta); `[PENDENTE]` sempre com alternativa.
- **Ângulo próprio:** `SIMILARIDADE.md` abaixo do limite de cópia, `CRIVO-ANGULO.md` APROVADO, cota de anedotas próprias da bíblia cumprida (lista no `SOURCES.md`); nota e rodada anotadas no `ETAPA1.md`.
- `python3 roteiro.py` roda sem erro e `blocos.json` tem `ideia` nos blocos certos.
- Escreva o resumo da etapa em `$V/ETAPA1.md` (palavras, duração estimada, fio condutor, loops, checklist da bíblia, pendências).

## Loop de melhoria
1. **Avaliar:** checklist da bíblia + palavras, duração estimada do hook e loops pagos/abertos.
2. **Corrigir:** até 2 rodadas (cortar, reescrever hook, ligar capítulos, pagar loop). O resto vira pendência no `ETAPA1.md`.
3. **Registrar:** aprendizado de estrutura, hook ou tom vai para **`canais/<slug>/biblia/roteiro.md`** (do canal deste vídeo) com **data e fonte**; sem retenção medida = **Hipótese**. Só sobe para `conhecimento/roteiros.md` o que for **comprovadamente geral** (vale para qualquer canal: escrita para a fala, ferramenta, processo).
4. **Commitar:** `git add $V/roteiro.py $V/SCRIPT.md $V/SOURCES.md $V/blocos.json $V/ETAPA1.md` (+ bíblia/conhecimento tocados) e
   `git commit -m "<canal>/<NNN>: roteiro v1 (N palavras, hook X s)"`.
