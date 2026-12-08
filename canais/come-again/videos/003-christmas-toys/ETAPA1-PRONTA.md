# ETAPA 1 PRONTA · come-again/003-christmas-toys · 08/12/2026

`youtube.videos` id **80** (status `roteiro`) · backlog id 83 (`em_producao`) · custo da etapa 1: **US$ 0** (437 unidades da API do YouTube, 0 `search.list`).

## Embalagem (crivo r3: 2 pares aprovados; o vídeo segue com A e C)
| par | título | thumb (padrão visual) | texto da thumb |
|---|---|---|---|
| **A** | The Most Controversial Christmas Toys Ever Made | still-life-palavra: presente aberto no carvão, kit atômico genérico brilhando (símbolo de radiação legível a 320×180), pote de contas, carrinho elétrico vermelho; tag "recalled 2007" | **naughty list.** |
| **C** | 10 Christmas Toys That Went Horribly Wrong | rosto-emocao: Papai Noel cartoon fazendo careta, boneca de pano de perfil 3/4 mordendo a barba dele (Snacktime), sala de Natal | **WHO WRAPPED THIS?** |
| B | ~~Christmas Toys That Were Pulled From Shelves Too Late~~ + prova-carimbo | reprovado na r3 (promessa paga tarde; a thumb repetia o título) | — |

Registrados em `youtube.embalagem_variantes` (video 80: A e C, gravados direto no banco como no Dossier 023, porque o `embalagem_variantes.py registrar` exige A, B e C). Detalhes: `EMBALAGEM.md` (seção "Exceção registrada") e `CRIVO.md`.

**Avisar o Rodrigo:** o T1 que ele fixou ("…Ever **Sold**") existe idêntico no canal Recalled (E2LgRXI7r5U, 168 views). O crivo r1 reprovou por colisão e o título virou "…Ever **Made**". A Thumb A ("naughty list.") ficou como ele pediu. A Thumb C usa o padrão rosto-emocao, que é desvio da bíblia de thumb e está registrado no EMBALAGEM.md. Sinal contra: "Deadliest Christmas Gifts" do ToyAutopsy teve 0,4× a mediana do canal.

## Promessa e onde ela é paga (tempos estimados a 170 ppm; a etapa 2 confere no Whisper/`legendas.srt`)
Promessa: dez brinquedos de Natal que os americanos compraram de verdade, do kit de 1950 com urânio de verdade às contas retiradas sete semanas antes do Natal de 2007. Cada um traz o escândalo e o que mudou depois (às vezes nada), e o vídeo fecha na lei de 2008 que obriga todo brinquedo debaixo da árvore de hoje a passar por teste de laboratório.
- **0:00–0:10** hook: "From a science kit with real uranium inside, to craft beads that became a knockout drug when swallowed… these are the most controversial Christmas toys ever made." O kit real (rv_gilbert_1) entra no plano 0:00.
- **0:10–1:39** item 1, Gilbert (o caso fecha às 1:39; o gancho do livreto vai até 1:48).
- **6:48** item 5, Snacktime ("hair" aos ~7:00). **11:38** Aqua Dots: "November 7th, 2007" e "four point two million". **15:05** CPSIA, 14/08/2008. **15:47** CTA para o 002.
- Ordem: 1 Gilbert (1950) → 2 corrida da Cabbage Patch (1983) → 3 Battlestar (1978–79) → 4 Elmo (1996) → 5 Snacktime (1996) → 6 Furby/NSA (1998) → 7 Power Wheels (1998–2001) → 8 Aqua Dots (2007) → 9 Magnetix (2005–07) → 10 chumbo → CPSIA (2007–08).

## Ângulo
"Cada Natal deixou uma conta, e o que mudou depois de cada brinquedo" (às vezes nada). O fio é o livreto do governo que vinha no kit de 1950 e volta na lei de 2008, quando a papelada de Washington passa a ir dentro de toda caixa. Recorte de 1950 a 2008: entram 2006–2008 porque é ali que o "o que mudou" finalmente vira lei (motivo no `BRIEF.md`). A manada (7 vídeos transcritos, `ANGULO.md`) não usa a CPSIA, o chumbo de 2007 nem o Natal como fio.

## Roteiro
- `roteiro.py` é a fonte única → `SCRIPT.md` e `blocos.json`: **2.591 palavras, ~15:56, 90 blocos**, 10 itens de 58–98 s (o Furby tem 58 s, abaixo do teto de 80).
- **Detector de cópia: nota máxima 3/100** (ok; o limite de cópia é 30), rodado de novo depois dos ajustes. Saída em `SIMILARIDADE.md`.
- **Crivo de ângulo r1: APROVADO**, com 41 de 50 anedotas próprias (82%; meta 80%). Saída em `CRIVO-ANGULO.md`. Ajustes a–e e i aplicados; f, g, h e j ficaram registrados para o QA (`SOURCES.md`, última seção).
- Fatos conferidos na fonte primária: `pesquisa/fatos.md`. Cada fato do roteiro aponta para a sua fonte em `SOURCES.md`.

## Storyboard (`storyboard_plan.py` → `STORYBOARD.md`, `storyboard.json`, `src/timeline-est.json`)
| medida | previsto | regra |
|---|---|---|
| planos | 351 (22/min; minuto 0: 34 trocas) | ≥ 28 no min 0; 22–25/min |
| **assets distintos** | **347 = 21,8/min** | piso 12, meta 18–23 |
| repetições | **0** (1 callback: rv_gilbert_6 em L7) | 0 + 1 callback |
| planos de mídia em tela cheia | 85% | ≥ 80% |
| tempo com mídia | 89% | ≥ 75% |
| **terceiros (fair use)** | **101 s = 10,6%** (maior trecho 2,95 s) | ≤ 15–20%, ≤ 5 s cada |
| planos > 4 s | 0 | 0 |

`checar_midia.py` rodou sobre o timeline estimado: **APROVADO** (`midia/checar_midia-previsto.json`). Ressalva: os arquivos do Codex ainda não existem, então a etapa 2 roda de novo com as imagens.

## O que a etapa 2 precisa
1. **Voz Verity s2.1-pro**, com os parâmetros do 002 (`--por-frase --pausa-frase 0.14 --velocidade 0.93`; `canal.yaml`). Confira o modelo cobrado. Primeiro um teste de 60 s; se der fora de 165–175 ppm, ajuste a velocidade. Depois o Whisper e a reancoragem dos tempos (`roteiro.py` → `storyboard_plan.gerar` com os tempos reais).
2. **Imagens Codex (US$ 0): 211 stills + 5 de reserva.** São 121 cartoons + 42 objetos para recorte (`cenas.json`, estilo do `canal.yaml`) e 48 fotos vintage (`cenas-foto.json`, `--visual canais/come-again/biblia/visual-foto.yaml`). É mais de 1 janela do Codex (190–260 por dia): no 429 o `img_codex.py` espera o reset. Prompts sem marca, sem letras e sem rosto de criança. Confira o recorte dos `O*`.
3. **5 documentos a capturar** na fonte primária (`STORYBOARD.md`, seção "Documentos a capturar"): release CPSC #79-001 (Battlestar), 44 FR 34892 (peças pequenas, 1979), aviso CPSC + Mattel de 31/12/1996, 66 FR 32328 (multa Power Wheels) e 76 FR 68167 (multa Spin Master). Se algum falhar, use o still RESERVA do mesmo plano; nunca repita outro asset. Grifo exato em `midia/docs_pos.json`.
4. Copie `../002-vintage-candy/thumbs/thumb-A.jpg` para `public/img/thumb_002_A.jpg` (CartaoVideo do fecho).
5. **Alertas de mídia** (`licencas.md`, fim):
   - Content ID provável nos clipes da WTOL (Elmo), da KFMB (Furby, Power Wheels) e do telejornal de 1983.
   - Marca d'água Retropolis em rv_cpk83_7, rv_cpk83_8 e no comercial do Snacktime: cortar com `foco` ou cobrir.
   - Rosto de criança nos comerciais (rv_furby_2, rv_pw_5, rv_pw_7): conferir quadro a quadro e recortar com `foco`.
   - "A Is for Atom": não usar o letreiro final com a logo da GE.
   - rv_mag_4 e rv_mag_5 mostram ímãs da CPSC de 2021: o rótulo diz "SMALL MAGNETS", não Magnetix.
   - Fotos CC BY/BY-SA: crédito em tela + link da licença na descrição.
6. Remotion: a pasta já é cópia de `../../remotion/` (base de 08/12), não do 002. Os componentes recebem `num: null` (CartaoItem e selo sem "No."), `NextUp` com `img` + `palavra`, `VideoCheio` com `moldura` nos terceiros e `inicio` em quadros.
7. QA: rode `checar_midia.py` sobre o `src/timeline.json` real. Pendências do crivo de ângulo: f (o extremo A do hook é o item 1), g (Battlestar sem adulto com fala), h (números falados nos itens 7, 8 e 10), j (viradas repetidas).
8. Teto do vídeo: **US$ 4** (Fish ~0,30 + Runpod ~0,10–0,80).
