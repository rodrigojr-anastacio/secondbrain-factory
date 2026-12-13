# LORE-PROMPTS · 003 Gandalf (lotr-fr, vídeo 85)

Portão de lore dos 114 prompts de imagem do `cenas.json` (gerado por `storyboard.py` via `roteiro.py`). Juiz = `tools/lore_check.py prompts` pela API (chave qa), contra as fichas de `biblia/canon/`. Data: 12/12/2026.

## Rodadas

| Rodada | Modelo | Cenas | passa | corrigir | bloqueio |
|---|---|---|---|---|---|
| r1 | Haiku | 114 | 23 | 84 | 7 |
| r2 | Haiku | 96 | 27 | 64 | 5 |
| r3 | Haiku | 69 | 19 | 45 | 5 |
| r4s | Sonnet | 50 | 10 | 33 | 7 |
| r5 | Sonnet 12 + Haiku 28 | 40 | 7 | 25 | 8 |
| r6 | Sonnet | 8 | 2 | 2 | 4 |

Entre as rodadas: fichas novas, reescritas do juiz aceitas (em `lore/prompts_lore.json`, aplicadas por `aplicar_lore()` no `storyboard.py`) e revisões manuais (`R1`, contexto `CTX`/`SIMB` no `storyboard.py`). Resultados brutos em `lore/r*-todos.json` e `lore/r*-N/`.

## Resultado final (último veredito de cada cena)

- **passa: 83** · **corrigir: 27** · **bloqueio: 4** (os 4 são falsos bloqueios: entidade COM ficha que o juiz lista como sem ficha).
- Reescritas do juiz aceitas/ajustes manuais gravados: 58 prompts em `lore/prompts_lore.json`.
- Os 27 corrigir restantes são excesso do juiz (pedir todos os itens de todas as fichas num plano distante, cena que já tem plano próprio, ou "many colours" de Saruman antes de 3018). Cada um está justificado abaixo e foi aceito como está. Haiku oscila muito (mesma cena de 4 a 8 entre rodadas sem mudança relevante).

## Fichas criadas (29) em `biblia/canon/`

numenor, ar-pharazon, sauron, barad-dur, utumno, beleriand, guerre-colere, earendil, tol-morwen, nienna, ulmo, tulkas, valar, cuivienen, dol-guldur, minas-tirith, denethor, bag-end, conseil-blanc, derniere-alliance, galadriel, anneau-unique, champs-aux-iris, palantir, elfes, anduin, umbar, dard, monts-brumeux. `INDICE.md` atualizado.

## Cenas que não fecharam em passa (justificativa)

| Cena | Histórico | Por que fica |
|---|---|---|
| I003 | r1:c4 r2:c7 r3:c7 r4s:c6 r5:c6 | excesso: pede todos os itens das fichas de Barad-dûr/Orodruin num plano aberto; Barad-dûr colossal e Olho só como presença já estão no prompt. |
| I004 | r1:c5 r2:c6 r3:b5 r4s:c6 r5:c6 | excesso: quer Vanyar/Noldor nomeados e águias detalhadas num plano de batalha distante; hoste branca, Ancalagon e picos caindo estão no prompt. |
| I015 | r1:c6 r2:c7 r3:c6 r4s:c5 r5:c5 | rejeitado: o juiz troca a cena por Mithlond/Círdan; o plano ilustra a frase narrada (Gandalf entre elfos, discreto), sem contradizer o UT. |
| I022 | r1:c3 r2:c6 r3:c6 r4s:c7 r5:b9 r6:c6 | falso bloqueio/excesso: Telperion, Laurelin, Valmar e Pelóri estão na ficha valinor (apelidos); r5 deu 9/10. |
| I026 | r1:c5 r2:c4 r3:c5 r4s:c5 r5:c4 | rejeitado: pede Saruman "many colours"/Círdan; a cena é c. TA 1000 (Saruman de branco, cabelo negro): "many colours" só em 3018. |
| I035 | r1:c7 r2:c6 r3:c7 r4s:c6 r5:c6 | excesso: pede Aulë em cena; a narração diz "pas Aulë" e o plano mostra Tulkas de propósito. |
| I036 | r1:c7 r2:c6 r3:c6 r4s:c6 r5:c5 | excesso: mistura Utumno com a forja de Aulë; o plano é a forja de Aulë (anões), não Utumno. |
| I046 | r1:c6 r2:c7 r3:c8 r4s:c7 r5:c8 | nota 8 (passa pela nota); pedidos de fundo (Ered Engrin, Ard-galen) já descritos visualmente. |
| I049 | r1:c6 r2:c7 r3:c7 r4s:c7 r5:c7 | nota 7; Vingilot com remos dourados e velas de lua já está no prompt; resto é estilo. |
| I051 | r1:c6 r2:b5 r3:b7 r4s:b6 r5:b6 r6:b6 | falso bloqueio: Ancalagon e Vingilot têm ficha (guerre-colere, earendil) com esses apelidos; o juiz os lista mesmo assim. |
| I052 | r1:c8 r2:b6 r3:c6 r4s:b6 r5:b6 r6:b6 | falso bloqueio: Ancalagon, Thorondor (gwaihir) e Vingilot têm ficha; idem I051. |
| I053 | r1:c6 r2:c7 r3:c7 r4s:b7 r5:b6 r6:b6 | falso bloqueio: "Door of Night", "Void" são apelidos da ficha guerre-colere. Silmarils na coroa rejeitado: na queda a coroa foi feita colar e as joias tiradas. |
| I054 | r1:c6 r2:c8 r3:c6 r4s:c6 r5:c6 | excesso: quer Ancalagon e Thangorodrim de novo no plano seguinte (reuso de cena); plano é o rescaldo. |
| I055 | r1:c5 r2:c6 r3:b6 r4s:c6 r5:c6 | excesso: Tol Morwen tem plano próprio; este é a floresta afundando. |
| I063 | r1:c6 r2:b6 r3:b6 r4s:c6 r5:b5 r6:c7 | falso bloqueio→corrigir 7: Armenelos e Meneltarma têm ficha (numenor); Meneltarma já na janela atrás do trono. |
| I065 | r1:p8 r2:c7 r3:c6 r4s:c6 r5:c6 | excesso: quer Ar-Pharazôn e Sauron no plano da frota; eles têm planos próprios (I067, I071). |
| I071 | r1:p9 r2:c7 r3:c6 r4s:c6 r5:c6 | rejeitado: confunde a viagem de volta a Númenor (Sauron refém a bordo, correto) com Umbar. |
| I077 | r1:p9 r2:c6 r3:c7 r4s:c7 r5:c6 | excesso: olhos de fogo azul num plano de costas e distante; Taniquetil/Ilmarin já nomeados. |
| I079 | r1:b7 r2:c7 r3:c7 r4s:b6 r5:b6 r6:b6 | falso bloqueio: Meneltarma e túmulos estão na ficha numenor; contorno em estrela não cabe num plano da onda subindo a montanha. |
| I084 | r1:b5 r2:c6 r3:c6 r4s:c5 r5:c5 | rejeitado: pede cinco navios com cores dos Istari; o plano é simbólico das chegadas (cores ficam em I0xx dedicado), e cinco navios juntos foi trocado por chegadas separadas. |
| I085 | r1:c4 r2:c4 r3:c4 r4s:c7 r5:c7 | rejeitado: o plural "les mages débarquent" é da narração; o prompt mostra só a chegada de Gandalf e Círdan, fiel ao UT. |
| I087 | r1:c7 r2:c6 r3:c6 r4s:c6 r5:c5 | intencional: plano simbólico (mãos e brilho escondido) sem contexto, para não revelar Narya antes de N121. |
| I088 | r1:c7 r2:c7 r3:b6 r4s:c5 r5:c7 | nota 7; Mithlond com firth e cais já está no prompt; sobrancelhas não aparecem de costas. |
| I092 | r1:c6 r2:c7 r3:c4 r4s:b6 r5:c7 | nota 7; Dol Guldur nomeado e covas descritas; resto é detalhe de fundo. |
| I095 | r1:c4 r2:c7 r3:c6 r4s:c6 r5:c6 | rejeitado: pede "many colours" antes de 3018; mantido branco com mechas negras. |
| I097 | r1:c7 r2:c7 r3:c7 r4s:c7 r5:c7 | nota 7; o juiz não aponta erro (Sauron sem forma, Olho como presença). |
| I102 | r1:c6 r2:c6 r3:c7 r4s:c7 r5:c5 | excesso: porta redonda verde não está no enquadramento da sala escurecida; venezianas e sala escura já estão. |
| I109 | r1:c6 r2:c6 r3:c6 r4s:c7 r5:c6 | excesso: quer a fachada da toca; o prompt já tem porta redonda verde com maçaneta de latão no centro. |
| I112 | r1:p8 r2:c6 r3:c6 r4s:c5 r5:c5 | rejeitado: "many colours"; a cena é anterior a 3018 (Saruman estuda o Anel). |
| I116 | r1:b4 r2:c6 r3:c7 r4s:c6 r5:c6 | excesso: Dol Guldur com fortaleza e nuvem negra já está; Montanhas Sombrias agora com ficha (monts-brumeux). |
| I123 | r1:c5 r2:c7 r3:c6 r4s:c8 r5:c6 | nota 6; Scadufax não é nomeado na cena (cavalo cinzento genérico ao lado, fiel ao RotK); resto é estilo. |

## Sugestões do juiz rejeitadas (resumo)

- **Saruman "many colours"** (I026, I095, I112): só a partir de 3018; as cenas são anteriores.
- **Gandalf sem chapéu azul / cavalo** (I085, I086): o chapéu azul é do livro (ficha gandalf).
- **Várias cenas espremidas em um plano** (I004, I006, I010, I035, I036, I049, I050, I055, I079, I080, I084): cada momento já tem seu plano.
- **Direção/lugar errado** (I065 frota indo para o oeste, I063 trocado para Umbar, I071 viagem de volta confundida com Umbar).
- **Silmarils na coroa na expulsão** (I053): a coroa foi feita colar e as joias tiradas antes.

## Histórico completo por cena

| Cena | Rodadas (p/c/b + nota) | Final |
|---|---|---|
| I001 | r1:c7 r2:p9 | passa 9 |
| I002 | r1:c7 r2:p8 | passa 8 |
| I003 | r1:c4 r2:c7 r3:c7 r4s:c6 r5:c6 | corrigir 6 |
| I004 | r1:c5 r2:c6 r3:b5 r4s:c6 r5:c6 | corrigir 6 |
| I005 | r1:c5 r2:c8 r3:p9 | passa 9 |
| I006 | r1:c6 r2:c7 r3:c6 r4s:p8 | passa 8 |
| I007 | r1:c7 r2:c7 r3:p9 | passa 9 |
| I008 | r1:c8 r2:c8 r3:c8 r4s:p8 | passa 8 |
| I009 | r1:c3 r2:p9 | passa 9 |
| I010 | r1:c6 r2:c7 r3:c7 r4s:c7 r5:p8 | passa 8 |
| I011 | r1:p9 | passa 9 |
| I012 | r1:c5 r2:p9 | passa 9 |
| I013 | r1:p7 | passa 7 |
| I014 | r1:c4 r2:c5 r3:c6 r4s:c6 r5:p9 | passa 9 |
| I015 | r1:c6 r2:c7 r3:c6 r4s:c5 r5:c5 | corrigir 5 |
| I016 | r1:p8 | passa 8 |
| I017 | r1:p8 | passa 8 |
| I018 | r1:c4 r2:c5 r3:c5 r4s:p8 | passa 8 |
| I019 | r1:c5 r2:p9 | passa 9 |
| I021 | r1:p9 r2:p8 | passa 8 |
| I022 | r1:c3 r2:c6 r3:c6 r4s:c7 r5:b9 r6:c6 | corrigir 6 |
| I024 | r1:c5 r2:p9 | passa 9 |
| I026 | r1:c5 r2:c4 r3:c5 r4s:c5 r5:c4 | corrigir 4 |
| I029 | r1:b3 r2:c4 r3:c7 r4s:c7 r5:p9 | passa 9 |
| I030 | r1:p7 | passa 7 |
| I031 | r1:c7 r2:p9 | passa 9 |
| I032 | r1:c8 r2:c8 r3:p8 | passa 8 |
| I033 | r1:p8 | passa 8 |
| I034 | r1:c6 r2:c6 r3:p9 | passa 9 |
| I035 | r1:c7 r2:c6 r3:c7 r4s:c6 r5:c6 | corrigir 6 |
| I036 | r1:c7 r2:c6 r3:c6 r4s:c6 r5:c5 | corrigir 5 |
| I037 | r1:c6 r2:c8 r3:c8 r4s:p8 | passa 8 |
| I039 | r1:c7 r2:c8 r3:c8 r4s:c6 r5:p9 | passa 9 |
| I041 | r1:p9 | passa 9 |
| I042 | r1:c5 r2:p8 | passa 8 |
| I043 | r1:b6 r2:c7 r3:p8 | passa 8 |
| I044 | r1:b7 r2:c7 r3:c8 r4s:p8 | passa 8 |
| I045 | r1:c5 r2:c6 r3:p7 | passa 7 |
| I046 | r1:c6 r2:c7 r3:c8 r4s:c7 r5:c8 | corrigir 8 |
| I047 | r1:c4 r2:c6 r3:p9 | passa 9 |
| I049 | r1:c6 r2:c7 r3:c7 r4s:c7 r5:c7 | corrigir 7 |
| I050 | r1:c5 r2:c6 r3:p8 | passa 8 |
| I051 | r1:c6 r2:b5 r3:b7 r4s:b6 r5:b6 r6:b6 | bloqueio 6 |
| I052 | r1:c8 r2:b6 r3:c6 r4s:b6 r5:b6 r6:b6 | bloqueio 6 |
| I053 | r1:c6 r2:c7 r3:c7 r4s:b7 r5:b6 r6:b6 | bloqueio 6 |
| I054 | r1:c6 r2:c8 r3:c6 r4s:c6 r5:c6 | corrigir 6 |
| I055 | r1:c5 r2:c6 r3:b6 r4s:c6 r5:c6 | corrigir 6 |
| I056 | r1:p9 | passa 9 |
| I058 | r1:c4 r2:p9 | passa 9 |
| I059 | r1:p9 | passa 9 |
| I060 | r1:p8 | passa 8 |
| I061 | r1:c4 r2:c6 r3:p9 | passa 9 |
| I062 | r1:c5 r2:p8 | passa 8 |
| I063 | r1:c6 r2:b6 r3:b6 r4s:c6 r5:b5 r6:c7 | corrigir 7 |
| I065 | r1:p8 r2:c7 r3:c6 r4s:c6 r5:c6 | corrigir 6 |
| I067 | r1:c5 r2:c7 r3:c8 r4s:b7 r5:b6 r6:p8 | passa 8 |
| I069 | r1:c6 r2:c7 r3:p9 | passa 9 |
| I070 | r1:c8 r2:c7 r3:c8 r4s:p8 | passa 8 |
| I071 | r1:p9 r2:c7 r3:c6 r4s:c6 r5:c6 | corrigir 6 |
| I072 | r1:c5 r2:c7 r3:c7 r4s:c6 r5:p9 | passa 9 |
| I073 | r1:c4 r2:p9 | passa 9 |
| I074 | r1:c6 r2:p8 | passa 8 |
| I075 | r1:c6 r2:p8 | passa 8 |
| I076 | r1:c5 r2:p8 | passa 8 |
| I077 | r1:p9 r2:c6 r3:c7 r4s:c7 r5:c6 | corrigir 6 |
| I078 | r1:c4 r2:c5 r3:p9 | passa 9 |
| I079 | r1:b7 r2:c7 r3:c7 r4s:b6 r5:b6 r6:b6 | bloqueio 6 |
| I080 | r1:c7 r2:c6 r3:p9 | passa 9 |
| I081 | r1:c6 r2:c6 r3:c6 r4s:c6 r5:p8 | passa 8 |
| I082 | r1:p8 | passa 8 |
| I083 | r1:c7 r2:b7 r3:p9 | passa 9 |
| I084 | r1:b5 r2:c6 r3:c6 r4s:c5 r5:c5 | corrigir 5 |
| I085 | r1:c4 r2:c4 r3:c4 r4s:c7 r5:c7 | corrigir 7 |
| I086 | r1:c5 r2:c4 r3:c4 r4s:p8 | passa 8 |
| I087 | r1:c7 r2:c6 r3:c6 r4s:c6 r5:c5 | corrigir 5 |
| I088 | r1:c7 r2:c7 r3:b6 r4s:c5 r5:c7 | corrigir 7 |
| I089 | r1:p8 | passa 8 |
| I090 | r1:c5 r2:c7 r3:c8 r4s:p8 | passa 8 |
| I091 | r1:c7 r2:c6 r3:p9 | passa 9 |
| I092 | r1:c6 r2:c7 r3:c4 r4s:b6 r5:c7 | corrigir 7 |
| I093 | r1:c7 r2:p9 | passa 9 |
| I094 | r1:c5 r2:p9 | passa 9 |
| I095 | r1:c4 r2:c7 r3:c6 r4s:c6 r5:c6 | corrigir 6 |
| I096 | r1:c3 r2:c6 r3:p9 | passa 9 |
| I097 | r1:c7 r2:c7 r3:c7 r4s:c7 r5:c7 | corrigir 7 |
| I098 | r1:c7 r2:p9 | passa 9 |
| I100 | r1:c3 r2:b6 r3:c7 r4s:b7 r5:b6 r6:p8 | passa 8 |
| I101 | r1:c6 r2:p8 | passa 8 |
| I102 | r1:c6 r2:c6 r3:c7 r4s:c7 r5:c5 | corrigir 5 |
| I103 | r1:c8 r2:p9 | passa 9 |
| I104 | r1:p8 | passa 8 |
| I105 | r1:p9 | passa 9 |
| I107 | r1:p8 | passa 8 |
| I108 | r1:c7 r2:c7 r3:p9 | passa 9 |
| I109 | r1:c6 r2:c6 r3:c6 r4s:c7 r5:c6 | corrigir 6 |
| I110 | r1:c4 r2:p8 | passa 8 |
| I111 | r1:b3 r2:c7 r3:c6 r4s:c6 r5:p9 | passa 9 |
| I112 | r1:p8 r2:c6 r3:c6 r4s:c5 r5:c5 | corrigir 5 |
| I113 | r1:c6 r2:p9 | passa 9 |
| I115 | r1:p8 | passa 8 |
| I116 | r1:b4 r2:c6 r3:c7 r4s:c6 r5:c6 | corrigir 6 |
| I117 | r1:c7 r2:p9 | passa 9 |
| I118 | r1:c8 r2:p9 | passa 9 |
| I119 | r1:c6 r2:p8 | passa 8 |
| I120 | r1:p8 | passa 8 |
| I122 | r1:c6 r2:c6 r3:p9 | passa 9 |
| I123 | r1:c5 r2:c7 r3:c6 r4s:c8 r5:c6 | corrigir 6 |
| I124 | r1:c6 r2:c6 r3:p9 | passa 9 |
| I125 | r1:p9 | passa 9 |
| I126 | r1:c7 r2:p9 | passa 9 |
| I127 | r1:c6 r2:c6 r3:p8 | passa 8 |
| I128 | r1:c6 r2:p8 | passa 8 |
| I129 | r1:c5 r2:c7 r3:c7 r4s:p8 | passa 8 |
| I130 | r1:c7 r2:c7 r3:c8 r4s:p9 | passa 9 |

## Custo do juiz

- Registrado em `financas.consumo` (preqa-lore, ref 85): **US$ 2,252**.
- Não registrado (lotes mortos por timeout em r1, sem gravação de custo): ~US$ 0,15. **Total ~US$ 2,40** (teto US$ 3).

## Pendências para a etapa 2

- Portão de **imagens** (`lore_check.py imagens`): conferir sobretudo Narya escondido antes de N121, chapéu azul de Gandalf, Valar/Maiar só luz ou silhueta, Olho só presença, nada de rosto em close.
- `MapBase.jsx`: mapas novos (Arda antes do Sol, Númenor, Beleriand afundando, rota de Erebor, Dol Guldur→Mordor).
- `Atmos.jsx`: a lista de imagens "escuras" é do 002; refazer para os ids deste vídeo.
- `Telas.jsx`: HUD "VICTOIRES PAR LA FORCE / LE PRIX" e contadores de ano (N085 2063→2850, N090 2851→2941).
- Lote rejeitado aqui pode reaparecer no juiz de imagens: usar as justificativas acima.
