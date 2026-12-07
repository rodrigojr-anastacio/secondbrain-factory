# ETAPA 1 — dossie-es 023 · Provenzano (07/12/2026, retomada)

## Números
- **1.689 palavras · ~11:56** (WPS 2,38); o `inscricao.py` estima **12:13** com o CTA da HQ. Hook 34,5 s (N001–N005). 11 expedientes + cierre.
- **236 planos · 193 imagens de vídeo + 2 bases de thumb (A e C) = 195 cenas** (`cenas.json`). Reuso 18,2% no total, 25,0% depois de 3:00, 0% antes de 3:00. 23 cortes no 1º minuto. 26 rótulos `@@`. Validador sem avisos.

## Portões
- **Embalagem:** crivo r3 reprovou o par B (Thumb B) e aprovou A e C → regra de 07/12/2026 (r3 com ≥ 2 pares segue): **2 pares, A e C** (`CRIVO.md`, `EMBALAGEM.md`; o BLOQUEIO antigo foi para `embalagem/BLOQUEIO-r3.md`).
- **Detector de cópia:** **14/100 ok** (máx. A1W; atenção ≥ 18, cópia ≥ 30). `SIMILARIDADE.md`.
- **Crivo de ângulo:** **APROVADO na rodada 3** (r1 e r2 reprovaram a 2ª metade, que seguia a espinha do 0xJ: Mezzojuso → Giuffrè → saúde → Marselha → operação 2005 → captura → CEDU). Reescrita: exp. 3 abre na sentença de Bari (1969), exp. 7 no padeiro Troia, exp. 9 nas cartas do covo, exp. 11 na fala do arcebispo Lorefice; saíram "La Celda", "El Corral" e a ponte Giuffrè→saúde. `roteiro-crivo/crivo-angulo-r1..r3.md`.
- **Cota da bíblia:** 7 de 11 expedientes com cena de abertura fora da manada (64%, meta 50%); com hook e cierre, 9 de 13 (contagem do crivo r3; `SOURCES.md`).
- **CTA de inscrição** (`inscricao.py roteiro`): N046, fim de "8. Las Sillas", ~8:17, 67,8% → **APROVADO** (aviso: alvo ~60%; o lugar alternativo seria depois de N041, 62,2%).

## Fio e loops
- Fio: Corleone sabia fazer gente desaparecer (Rizzotto, 1948); o chefe fez desaparecer a si mesmo (1963) e foi achado a poucos km de casa (2006). "Visto / não visto" amarra os expedientes (dalla Chiesa vê Liggio; Navarra; o mapa; Obinu; as câmeras; o nome do padeiro; as cadeiras; as cartas; o nome emprestado de Bonafede; o funeral sem público).
- Loops pagos: Rizzotto (hook → exp. 1 ossos 2009 → cierre urna × cinzas); "a pocos kilómetros de casa" (hook → exp. 9); "el nombre de otro hombre" (fim exp. 6 → exp. 7 → exp. 10 Bonafede); "las sillas" (exp. 8 → exp. 9 carta de MMD → exp. 10).

## Checklist da bíblia (roteiro.md)
- [x] hook-anedota ≤ 35 s + "Esta es TODA la historia de…" (frase-âncora com "joven" em vez de "muchacho": desvio leve)
- [x] 11 expedientes com título-objeto falado e card de lugar/data na abertura
- [x] transições "ideia" no fim de cada expediente puxando o próximo
- [x] cierre volta ao hook (Rizzotto) + aforismo + ponte para o vídeo da Cosa Nostra + pergunta
- [x] espanhol neutro, "tú"; números por extenso; fatos atribuídos ("según los investigadores")
- [x] CTA de inscrição de texto fixo entre 55–70%

## Custo previsto (etapa 2)
Imagens pelo Codex (US$ 0, ~195), voz Fish ~US$ 1, render Runpod ~US$ 0,10–0,20. Etapa 1: US$ 0 pago.
