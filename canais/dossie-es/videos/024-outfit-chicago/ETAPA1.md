# ETAPA 1 — dossie-es 024 · El Outfit de Chicago (06/12/2026)

Job `dossie-024-outfit-chicago-e1` (Opus). Fonte única: `roteiro.py` (gera SCRIPT.md, blocos.json, cenas.json, STORYBOARD.md, storyboard.json). Custo pago: US$ 0.

## Números
- **1.979 palavras · ~13:58** (WPS 2,38; o `inscricao.py` estima 14:15). Hook 34,4 s. 11 expedientes + cierre.
- **272 planos · 199 imagens de vídeo + 3 bases de thumb = 202 cenas** (`cenas.json`). Reuso 26,8% no total, **34,9% depois de 3:00**, 0% antes de 3:00. 23 cortes no 1º minuto. 30 rótulos `@@`. Validador sem avisos.
- Tempos estimados: Hook 0:00 · 1 El Funeral 0:34 · 2 El Paquete 1:31 · 3 La Carta 2:39 · 4 El Capitán 3:53 · 5 El Mercedes 4:54 · 6 La Revista 5:55 · 7 La Citación 7:10 · CTA 8:20 · 8 Los Cuadernos 8:28 · 9 El Testimonio 9:43 · 10 El Libro Negro 10:47 · 11 El Anuncio 11:56 · Cierre 13:16.

## Portões
| Portão | Resultado |
|---|---|
| Crivo da embalagem | APROVADO na r3 (3/3) — `CRIVO.md`, `embalagem/crivo-r1..r3.md` |
| Checagem de fatos + revisão nativa (Sonnet) | v1: 10 ERRO, 30 RISCO, 10 ESTILO → todos aplicados ou atribuídos (`roteiro-crivo/REVISAO-fatos-nativa.md`). Principais: Nicholas × Joseph Schenck, papéis trocados na cena da CIA (Plaza × Miami; quem leu o *Parade*), livro "de apostas" → livro de contas, os US$ 3.994 do Mercedes eram a dedução, ameaça a Glick veio do depoimento |
| Detector de cópia | **2/100** contra 17 transcrições (v1 deu 7) — `SIMILARIDADE.md` |
| Crivo de ângulo | r1 REPROVADO (esqueleto igual ao do clone Fuse Room `C_HzoqE9KTw`; fecho "o papel derrubou o chefe" = tese da manada) → reescrita estrutural (v1 guardada em `roteiro-crivo/v1/`) → **r2 APROVADO** (`CRIVO-ANGULO.md`; 10 de 11 âncoras próprias = 91%) + 2 ajustes recomendados aplicados (N039 gancho para os cadernos; N063 sem "rostro/no fue un rostro") |
| CTA de inscrição | `inscricao.py roteiro` → **APROVADO**: `{"bloco": "N040", "capitulo": "7. La Citación", "ini_est": "8:37.4", "pct_est": 60.5, "dist_hq_est_s": 206.5, "duracao_est": "14:14.8"}`. Storyboard do N040: 2 reusos calmos (`biscayne#detalhe-baixo`, `capitol_1975#detalhe-baixo`), sem `@@` nem cartão |

## Checklist da bíblia (roteiro.md)
- [x] Hook-anedota ≤ 35 s (34,4) com data e lugar (Kansas City, 14/02/1979), desfecho seco e "Esta es TODA la historia…".
- [x] Expedientes com título-objeto falado ("El Funeral.", "La Carta."…), cada um abrindo num papel datado (o fio do ângulo) e puxando o próximo.
- [x] Anedota do hook paga em "Los Cuadernos" (8:28) e no cierre (13:16).
- [x] Cierre volta ao objeto do hook + aforismo próprio ("Los jefes cambiaron, cayeron o desaparecieron. La cuenta nunca dejó de llevarse.") + pergunta ("Y tú, ¿crees que en Chicago alguien todavía lleva esa cuenta? Déjalo en los comentarios.").
- [x] Presente histórico, seco; acusações e números atribuídos ("según Russo", "según la revista Time", "según el Comité Church").
- [x] Espanhol neutro (tú), números por extenso, "asesinar" (sem glamour).
- [x] ≥ 50% de expedientes com cena fora da manada (91%).
- [x] CTA de inscrição de texto fixo a ~60%.
- [x] Títulos/descrição sem as palavras proibidas (a narração usa "asesinar"/"muerto", permitido; pacote-youtube confere o texto público).

## Storyboard (para a etapa 2)
- Planos das thumbs no vídeo: duto com cadernos (`duct_notebooks`, hook N002 e cierre N061); ficha de Capone (`capone_mug`, **expediente 1** N008 e N060 — o EMBALAGEM previa o exp. 2, que deixou de ser o de Capone na v2); mãos com envelope (`envelope_hands`, El Paquete N013); estojo com fichas (`violin_case_chips`, Los Cuadernos N044/N045 e a pergunta final N064).
- Violência só de longe (`FAR`): vestíbulo do café (N005), trilhos de Nitti (N014), prisão no México (N037), viaturas em Oak Park (N038), tambor na baía (N039), carro em chamas (N053), milharal (N054). Nenhum corpo, nenhum sangue.
- Mapas: nenhum.
- Pessoas reais como "resembling" (30 rótulos `@@`); conferir rosto/época com visão.
