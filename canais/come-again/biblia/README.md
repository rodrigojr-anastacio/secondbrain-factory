# Bíblia: Come Again? (`come-again`) · série "Pulled From Shelves"

**Canal:** **Come Again?**, handle **@ComeAgainFiles**, inglês americano. Reaproveita o canal do YouTube do antigo *Clearance Required* (`lugares-guerra-en`, mesmo channel id `UCou1N3ySJ_9mX6NY_pIM0Aw`), renomeado pelo Rodrigo em 29/11/2026; os vídeos antigos vão para privado (ele faz). Configuração técnica em `../canal.yaml`; identidade (avatar, banner) em `../identidade/`; montagem do canal em `../SETUP.md`.
**Marca:** genérica de curiosidade/espanto ("come again?": a reação de quem ouve que isso foi vendido de verdade). **1ª série = Pulled From Shelves:** produtos que foram **vendidos de verdade, machucaram gente de verdade e mudaram uma lei**. "Pulled From Shelves" é **o nome da série/ângulo** (letreiro do vídeo), não o nome do canal, e não entra no título.
**Eixo do canal: "o que mudou depois"** (lei, recall, norma, aviso na embalagem). É o fecho de **todo** item.
**Canais-modelo (RELATORIO §8):** Steve Talks Food (estrutura, hook, ponte, título) · ToyAutopsy (vídeo real, motion sem parar, asset novo a cada corte) · Crunchy History (grade de produtos na thumb). Diferença nossa: o "o que mudou depois", foco retrô 1950–2000, provas reais na tela (CPSC, Federal Register), sem clipe de TV inteiro, sem logo na thumb, sem "deadliest".
**Gabarito:** a **amostra B2** (ritmo e identidade) **+ os ajustes de 08/12/2026** (`visual.md` topo: tela cheia, sem borrão, sem repetição; Remotion-base `../remotion/` atualizado) (29/11/2026, o Rodrigo: "é esse o padrão que quero"): `pesquisa/novo-canal-2026-11-28-produtos-vs-golpes/amostra-2min/` (`SCRIPT.md`, `STORYBOARD.md`, `storyboard.json`, `remotion/src/timeline-B2.json`, `FAIR-USE.md`, `licencas.md`, `QA.md`, `entrega/descricao-fontes-B2.txt`). Na dúvida, faça como a B2.

**Arquivos:** [`roteiro.md`](roteiro.md) · [`titulo.md`](titulo.md) · [`thumb.md`](thumb.md) · [`visual.md`](visual.md) · [`voz.md`](voz.md) · [`fair-use.md`](fair-use.md) (política de vídeo real e créditos) · [`visual-foto.yaml`](visual-foto.yaml). Projeto Remotion base: [`../remotion/`](../remotion/README.md). Esta bíblia **prevalece** sobre `conhecimento/` (só regras gerais).

## O que NÃO fazer aqui
- **Clipe de IA** (image-to-video) em qualquer plano: o Rodrigo escolheu a variante B (still com parallax + motion) em 29/11/2026. `ClipeIA` está fora do Remotion do canal.
- **Bonequinhos** de cabeça redonda, eras ligadas por "mas… então…", "guarde isso": é o `historia-ptbr`.
- **EXPEDIENTES**, pasta parda, graphic novel em tinta, "TODA la historia de…": é o `dossie-es`. (Aqui o carimbo é só o do documento real/da etiqueta "BANNED", não estética de dossiê.)
- **Lugar de guerra + documento** como tema, "Why Can't You Visit…?": era o Clearance (`lugares-guerra-en`); o canal mudou de tema. Não reaproveitar roteiro, título nem thumb de lá.
- Mapa 3D/relevo (`em-relevo`), pintura a óleo (`lotr-fr`).
- **Criança vítima ou família em imagem**, ferimento, sangue, astro/celebridade, música de terceiros, logo de marca como assinatura do vídeo, "deadliest" no título.
- Remédio e bebê fora da 1ª leva (YMYL / pesado demais para "nada apelativo"; RELATORIO §8).
- **Borrão e mídia pequena (08/12/2026):** cópia desfocada no `StillParallax`, objeto girando rápido, whip com blur, zoom > 1,3×; vídeo/foto pequenos em TV/polaroid/moldura como regra; **asset repetido** (1 callback marcado, no máximo). Regras em `visual.md` §Ajustes de 08/12/2026.
- Fingir biografia ("when I was a kid in Ohio…"): a personalidade é 1 comentário seco por item, escrito, não vida inventada.
- Nome do canal no título; marca viva como alvo (foco em casos históricos e produtos genéricos).

## Políticas (vale `conhecimento/politicas-youtube.md` + o daqui)
- Título, descrição e tags sem "died/killed/death/deadly/deadliest" e sem "shocking/disturbing"; morte, se precisar, só na narração e sem detalhe ("She died three days later." é o teto, como na B2).
- `youtube.txt` sem menção a IA; voz sintética declarada onde o YouTube pede (marcar no upload).
- Antes de publicar: **subir privado e conferir "Verificações"** (Content ID) (regra do Rodrigo, 29/11/2026). O upload é do Rodrigo.

## Teste (RELATORIO §8)
4 vídeos (temas 1–4 do backlog), 1 por semana, US$ 2–4 cada. Corte 30 dias depois do 4º: **continua** se mediana ≥ 40 mil **e** ≥ 1 vídeo com ≥ 150 mil; **ajusta a embalagem** se mediana 15–40 mil; **para** abaixo de 15 mil. Cadência na fábrica noturna = decisão do Rodrigo.

## Aprendizados (com data e fonte)
- 29/11/2026 (Rodrigo, amostra 2 min): variante **B** (sem clipe de IA); carimbos (SFX stamp) estavam altos → **stamp 0.45**; quer **mais vídeo real** como o ToyAutopsy (regra em `fair-use.md`); voz Verity no teste, Ethan reserva.
- **08/12/2026 (Rodrigo, assistindo ao 001 e ao 002):** (1) "numa tentativa de colocar animação nas imagens, fica com um borrão" → era a cópia desfocada do `StillParallax` + o `girar` de 180°/s + o blur do whip: saíram; Ken Burns limpo, zoom ≤ 1,3×. (2) "as imagens e os vídeos ficam num tamanho muito pequeno" → mídia ocupava 47–54% da tela quando havia mídia (TV = 27%): agora **≥ 80% dos planos de mídia em tela cheia** (≥ 85% da área), `VideoCheio` para vídeo real, moldura só como exceção. (3) "pouco ainda imagens e vídeos, e por vezes repetindo… fica maçante" → 6,2–6,8 assets distintos/min e 36–40% do tempo com asset repetido (ToyAutopsy 23,3/min, 3,4%): agora **nada repetido** (1 callback) e **piso 12, meta 18–23 assets/min**, checado por `../remotion/tools/checar_midia.py` no pré-QA. (4) voz → **Ethan a partir do 003** (`voz.md`). Diagnóstico: `../pesquisa/ajustes-2026-12-08/DIAGNOSTICO.md`.
- **08/12/2026 (pesquisa de palavras-chave, `pesquisa/come-again-palavras-chave-2026-12-08/RELATORIO.md`):** "Deadliest/Most Dangerous … Ever Sold" virou fórmula de clones; o que decide é a **categoria estreita**; "Most Controversial", "Ever Made" e "don't exist anymore" com lift alto (`titulo.md`, `thumb.md`). 4 temas aprovados pelo Rodrigo no backlog vivo (Christmas Toys, Mail-Order, Soda Ingredients, 70s Playgrounds).
- 09/12/2026 (Rodrigo): **texto na tela entra sem SFX** (o apito pop/ding a cada rótulo/número era chato). Só whoosh de capítulo e stamp em carimbo real. Detalhe: `visual.md` (Som) e `AUDIO-sfx-2026-12-09.md`.

> **Aviso (09/12/2026):** o canal `sensitive-en` (psicologia em inglês, pessoas altamente sensíveis; estilo tinta+aquarela com a personagem Mira, texto Anton branco/amarelo, planos reais Pexels, voz Emily drama-3) é outra caixinha: nada do molde, do visual, da voz ou dos crivos dele vale aqui, e nada daqui vale lá.
