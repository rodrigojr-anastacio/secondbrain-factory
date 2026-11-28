# ETAPA 1 PRONTA · dossie-es/018-asi-era-mafia-siciliana-1962 · id 66 · 28/11/2026
RAMO: biblia-ingreso (`RAMO.txt`) — a etapa 2, o pré-QA e o QA julgam por `canais/dossie-es/biblia-ingreso/` (roteiro/título/thumb) + `biblia/` (visual, voz, CTAs).

## Pares aprovados (crivo da embalagem, **rodada 3**, APROVADO 3/3; registrados em `youtube.embalagem_variantes`)
| par | título | thumb (padrão) | texto da thumb |
|---|---|---|---|
| A = T1 | Así era formar parte de la MAFIA SICILIANA (Catania, 1962) | ficha de ingreso amarelada, foto 3×4 grande, carimbo vermelho cruzando; Etna e cúpula barroca pela janela (`documento-evidencia`, controle do ramo) | "ACEPTADO" (carimbo) + cabeçalho "MAFIA SICILIANA" legível |
| B = T2 | Cómo te reclutaba la mafia siciliana en 1962, según uno que dijo que sí | mão enrugada de um velho de coppola (rosto na sombra) estende uma rosa vermelha com espinhos apontados para a câmera, como aviso; Etna e Catania barroca nítidos (`objeto-simbolo`) | "DILE QUE NO" (máquina) + sello pequeno "MAFIA · SICILIA" |
| C = T3 | Las reglas de la mafia siciliana que te dictaban al entrar (Catania, 1962) | velho de pé ditando, rosto e mão erguida na luz, sem papel; 3 sentados à sombra; ombro do recluta de costas (`cena-acao`) | "MAFIA SICILIANA" (carimbo) |
Antes do r3: r1 reprovou B e C (T2 "dos únicas maneras de salir" sem fonte; thumb B lia como romance; T3 lista+castigo; thumb C cheia); r2 reprovou C ("leían": as regras eram ditas, sem papel).

## Promessa e onde é paga
"Entras en una familia de la mafia siciliana en 1962 y recorres, con lo que contaron dos hombres que estuvieron dentro (Antonino Calderone y Leonardo Vitale), cada etapa: cómo te eligen, el juramento, las reglas, el dinero, la casa, lo que pasaba si fallabas y cómo se salía."
- Hook N001–N004 (0:00–0:35): Milán 1962, a rosa do tio, 2 regras ditas ao pé do Etna, a agulha, "Dijiste que sí", **"Este es el expediente de lo que era formar parte de la mafia siciliana, de la entrada a la salida"**, Calderone.
- T2: EXP. 1–3 (0:35–4:38). T3: hook N003 + EXP. 4 (4:38–6:19). Saída: EXP. 8 (10:27–12:17). A rosa volta no cierre (12:17).

## Ângulo · detector · crivo de ângulo
- Ângulo: Catania/Palermo 1962–1987 por dois homens que estiveram dentro (Calderone no livro de Arlacchi; Vitale na ordinanza do maxiprocesso), contra uma manada 100% americana e em escada de patentes.
- `SIMILARIDADE.md`: **1/100** (ok).
- `CRIVO-ANGULO.md`: **APROVADO na r1** (cota 81%, 10/10 blocos fora da manada).

## Para a etapa 2
- **3 thumbs, uma por conceito** (A/B/C = T1/T2/T3), prompts em `cenas.json` (`thumb-A/B/C`) e texto composto no `Thumbnail.jsx`; condições do crivo em `ETAPA1.md` (Pendências).
- Roteiro 1.879 palavras, ~13:15 estimados; 51 blocos (`blocos.json`); voz Fish do `canal.yaml`.
- Storyboard: 253 planos, 179 imagens novas + 3 thumbs (`cenas.json`, 182 entradas); Codex (US$ 0), um processo só.
- **Ficha de ingreso** no código (campo por expediente em `storyboard.json` → `ficha`; carimbos `ACEPTADO` no fim do EXP. 3 e `BAJA` no fim do EXP. 8 → `carimbo`). Componente novo, texto no código, nunca na IA.
- CTA de inscrição: N032 (fim do EXP. 5, ~59%), `inscricao.py montar` depois do `build.py`; CTA da HQ estimado antes de N021 (~4:57).
- Referência de código: só `videos/016-mkultra` e `017-gulag` deste canal (atenção: o 017 ainda tem o CTA antigo "Si te interesan…": aqui o CTA é o fixo de 27/11, já no `roteiro.py`).

## Pendências
- Nenhuma que bloqueie. Desvio do ramo registrado: CTA de inscrição no fim do EXP. 5 (59%) em vez do 6/7 (lá dava 69–70%, no limite do `montar`).
