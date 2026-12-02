# ETAPA 1 · dossie-es/021-ratlines-odessa · id 73 · 02/12/2026

## Resumo
- **Ângulo** (`ANGULO.md`): "la red de papeles" — a ODESSA das novelas não teve organização central comprovada; a rede sim, feita de papéis assinados por instituições respeitáveis (bispo, Cruz Vermelha, CIC americano, governo de Perón). Manada de 13 transcritas; nenhum clone do molde no tema.
- **Embalagem:** crivo **r2 APROVADO** (r1 reprovou a Thumb B-mapa = receita da 019 A/013 C/Hispanoria, e o sello vermelho da C = igual à A e à 015 B/012 B).
- **Roteiro:** 2.092 palavras, 68 blocos, hook (~34 s) + 12 expedientes + cierre; ~14:46 estimados (WPS 2,38; ~15:03 com o CTA da HQ). Acima do alvo de ~1.850 palavras da bíblia, dentro de 11–16 min.
- **Detector de cópia:** 2/100 (máx. Guerra en Tinta 2,3). **Crivo de ângulo:** r1 APROVADO (12 de 12 expedientes próprios = 100%; 4 sugestões não bloqueantes aplicadas: Perón × Félix Luna no lugar do "infamia" que a Hispanoria usa, exp. 3 abre direto no formulário, a delegada fala "de un obispo", Pavelić mantido).
- **Checagem de fatos + revisão nativa:** `pesquisa/REVISAO.md` — 31 itens (20 fato/cronologia, 6 atribuição, 5 idioma) aplicados, salvo o hook ("la red nazi" mantido: frase-âncora do `EMBALAGEM.md` e T2; o exp. 10 trata ODESSA como nome × arquivo, sem dizer "nunca existió").
- **Storyboard:** 284 planos, 208 imagens novas + 3 bases de thumb (211 no `cenas.json`), reuso 26,8% (33,9% após 3:00; 0% antes), 23 cortes no 1º minuto, 36 rótulos, 0 avisos. Custo previsto: Codex US$ 0 (fallback Gemini só pontual, ~US$ 0,05/img) + voz Fish ~US$ 0,2 + render ~US$ 0,1–0,2 ≪ teto US$ 12.

## Promessa e onde é paga
- Promessa: "Papel por papel, quién firmó la salida de los criminales nazis hacia la Argentina: un obispo en Roma, la Cruz Roja y el gobierno de Perón (y hasta el Ejército de EE. UU.), y por qué la 'ODESSA' de las novelas nunca hizo falta."
- Hook N001–N004 (0:00–0:34): carta do bispo a **Perón** com **5.000 visados** para "soldados" + pedido à **Cruz Roja** como **apátrida** com o endereço do bispo; frase-âncora N004 (~0:24).
- Thumb B (passaporte argentino): exp. 1 "El Cónsul", N005–N009 (~0:34–1:35).
- T3 (carta de Hudal a Perón): hook + exp. 7 "La Carta", N035–N039 (~6:40–8:20). Perón em hook, exp. 1, 4–5, 7, 8 e cierre.
- CIC "Rat Line" (EE. UU.): exp. 9 (~9:50). ODESSA nome × arquivo: exp. 10 (~10:55).

## Checklist da bíblia (roteiro.md)
- [x] Hook ≤ 35 s com anedota própria (carta de Hudal + formulário de Stangl; nenhuma transcrição a usa), desfecho seco ("Había dirigido Treblinka"), "Esta es TODA la historia de…".
- [x] 12 expedientes, cada um um papel/cena datado com título falado; o fim de cada um puxa o próximo.
- [x] Anedota paga (exp. 6 El Puente, exp. 7 La Carta); cierre volta à carta ("La Respuesta") + aforismo + pergunta.
- [x] Toda acusação atribuída ("según Steinacher", "según Goñi", "según el agente", "según Sereny"); ângulo América Latina (todo papel termina num porto/escritório argentino).
- [x] Revisão nativa feita (`pesquisa/REVISAO.md`); nenhuma palavra em português.
- [x] CTA de inscrição: `inscricao.py roteiro` **APROVADO** — N045, fim de "8. El Húngaro", ~9:38 (64,0%), 231,8 s depois do CTA da HQ (~5:46).
- [x] Ângulo próprio: SIMILARIDADE 2/100, CRIVO-ANGULO r1 APROVADO, 12/12 fora da manada (`SOURCES.md`).
- [x] Canibalização: Mengele, Priebke, Eichmann e Barbie 1 menção cada (exp. 9 e 11), Rauff 0; nenhuma cena do 002/007/009/013.

## Saída do inscricao.py roteiro
```
CTA de inscrição · duração estimada 15:02.7 (CTA da HQ ATIVO antes de N030 em ~5:46.3)
  frase: {"bloco": "N045", "capitulo": "8. El Húngaro", "ini_est": "9:38.0", "pct_est": 64.0, "dist_hq_est_s": 231.8, "duracao_est": "15:02.7"}
  APROVADO
```

## Para a etapa 2
- 3 thumbs, uma por conceito: A = T1 maleta (etiquetas grandes, sello "APÁTRIDA"), B = T2 página de passaporte argentino com escudo dominante e "RED NAZI" cor papel sobre ardósia (sem janela de foto; ressalva do crivo), C = T3 Perón + tira datilografada "«SOLDADOS»". Conferir de perto escudo/etiquetas (letras inventadas) e semelhança de Perón.
- Mapas (`odessa_map`, `croatia_map`, `italy_map`, `europe_east_map`): pinos/setas no `labels.jsx` (anotados nos comentários do SB). Trocar textos herdados do 020 em `Video.jsx`/`labels.jsx`/`Thumbnail.jsx` (placa de capítulo, "MAFIA RUSA Nº 020").
- Pronúncia a conferir no Fish: "Pál Aranyos", "Draganović", "Sestriere", "Ánima", "Rat Line", "Ludwigsburg", "Goñi". Uniforme alemão só de longe; nenhum símbolo nazista.
- Prompt `hudal_desk` pede "warm lamp light": o `estilo_prompt` do Codex evita brilho quente; aceitável ou trocar por luz fria.

## Pendências (menores)
- Roteiro com ~2.090 palavras (~15 min com o CTA da HQ): se a voz passar de 15:30, cortar N012 (Jasenovac, 1 frase) e N043 (Câmara 1949).
- Data exata da fala de Wiesenthal: "marzo de 1967" (JTA diz "este fin de semana", 4–5/03).
