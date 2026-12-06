# ETAPA1-PRONTA · Em Relevo 010 · Por que o calor do Super El Niño parou antes de São Paulo (05/12/2026)

Vídeo id 77 · pasta `canais/em-relevo/videos/010-el-nino-calor-sudeste/` · `CRIVO.md` APROVADO (r3) · `CRIVO-ANGULO.md` APROVADO (r1) · pares registrados em `youtube.embalagem_variantes`.

## Ângulo (1 linha)
A linha do calor: o Super El Niño segura uma faixa de chuva no Centro-Sul; em 2026 ela parou sobre São Paulo (chuva recorde, máxima abaixo do normal na capital) e o calor ficou ao norte (GO/DF/TO/MG); em 2023 estava no RS; 44 verões mostram o dobro de dias de calor, com dois finais (1983 × 2024).
**Detector de cópia: 12/100** (máx. contra o nosso 002; manada ≤ 0,4) · **crivo de ângulo: r1 aprovado** (84% de dados/cenas próprios).

## Os 3 pares aprovados (crivo r3, 3 de 3)
| par | título | padrão do título | thumb (padrão) | texto da thumb |
|---|---|---|---|---|
| A | Por que o calor do Super El Niño parou antes de São Paulo (57) | Por que [lugar] [anomalia] | `cena-acao`: foto Agência Brasil (Fabio Rodrigues-Pozzebom, CC BY 3.0 BR) de Brasília no dia mais quente do ano, 30/08/2026: esplanada seca ao sol, Catedral e Museu Nacional, pedestre protegendo os olhos; tom quente | "AQUI, SIM" + selo "BRASÍLIA · AGO 2026" |
| B | A faixa de chuva que segurou o calor do Super El Niño (53) | O/A [coisa concreta] que [faz algo] | `documento-evidencia`: mapa de chuva NASA IMERG set–nov/2026 em gradiente azul real, papel claro, recorte amplo 62–38°W/27–13,5°S, faixa MS–PR–SP, SP contornado em navy | "SÃO PAULO" + selo "CHUVA · SET–NOV 2026 · NASA" |
| C | Super El Niño: o verão do Sudeste pode repetir 1983 ou 2024 (59) | Super El Niño + marcador de tempo | `numero-estatistica`: "2×" gigante amarelo sobre foto real de céu de onda de calor (Commons, HVL, CC BY 4.0, 14/11/2023) | "2×" + "DIAS QUENTES?" |
Histórico do crivo: r1 reprovou as thumbs A (mapa laranja = 009-A/008-B; calor entrando no estado de SP) e B (mesmo mapa da A, máscara chapada, buraco no centro); r2 reprovou a A (foto de SP na chuva + "FRIO NO EL NIÑO?": "frio" maior que o dado, mesmo herói da B, foto de guarda-chuva igual à da TV) e aprovou B (com ajustes aplicados) e C; r3 aprovou tudo. Títulos aprovados desde a r1.

## A promessa e onde o roteiro paga
Promessa: o Super El Niño não esquenta o Sudeste por igual — segura uma faixa de chuva no Centro-Sul; nesta primavera ela parou em cima de São Paulo e o calor ficou do outro lado da linha; com 44 verões de série, o verão do El Niño forte tem em média o dobro de dias de calor, com dois finais: 1982/83 chuvoso e 2023/24 seco.
| obrigação | bloco | tempo est. |
|---|---|---|
| Brasília / lado quente (Thumb A) + SP setembro recorde | b01–b02 | 0:00–0:28 |
| Frase-âncora ("…o calor da estação não veio. Ficou do outro lado de uma linha, em Brasília, Goiânia e Palmas.") | b03 | ~0:28 |
| Pergunta do T1 + loop 1983 × 2024 | b04 | ~0:43 |
| O que foi cada verão (T3 cedo) | b05 | ~1:02 |
| A linha no mapa com número (T1/Thumb A): capital −0,7 × Goiânia +1,3; noroeste paulista do lado quente; novembro com dias quentes | b06–b08 | 1:16–1:58 |
| "Faixa de chuva" nomeada + mapa NASA (T2/Thumb B) | b10–b11 | ~2:15–2:32 |
| Bloqueio mais forte no inverno–primavera; verão variável | b14 | ~3:15 |
| 2023 × 2026 (SP +3,3; 37,7 °C; faixa no RS; ~850 km) | b15–b19 | 3:31–4:35 |
| O dobro de dias de calor ("2×", T3/Thumb C) | b29 | ~7:27 |
| 2024 recorde × 1983 fresco + por quê | b30–b32 | 7:39–8:30 |
| Probabilidade oficial dez–fev (Painel nº 6) | b34–b35 | ~8:50 |
| Título fechado (A RESPOSTA) + loop pago lugar por lugar | b37–b39 | 9:52–10:58 |

## O que a etapa 2 precisa saber
- **3 thumbs, uma por conceito** (A/B/C = T1/T2/T3), compostas em código (`embalagem/kit/previas_r2.py` A e B; `embalagem/kit/previas.py` C); prévias aprovadas em `embalagem/previa-{a,b,c}-1280.jpg`. Ressalvas do crivo r3: testar `dl/abr2/pzzb5391.jpg` contra `pzzb5237.jpg` na A (menos máscara, mais sol); na C, se achar foto real de céu com sol/brilho de calor do Sudeste/Centro-Oeste com licença, pode trocar; o texto aprovado é "DIAS QUENTES?". Na B, selo legível a 320 e contorno navy (desvio declarado).
- Fotos da Thumb A e da Ibirapuera estão em `dl/abr*/` (fora do git): crédito Agência Brasil na descrição.
- Voz conforme `canal.yaml`/bíblia; o `fala_tts` já vem por extenso; o 40199 vai em dígitos falados (tts_extra do b40).
- Storyboard: `STORYBOARD.md` (peças novas: campo Tmax CPC + isolinha; faixa IMERG em azul; grade de 44 verões; GOES-19 26/11–05/12 em `dl/goes/`). Imagem real a cada ≤ 62 s.
- Teto da etapa 2: US$ 3 (BRIEF). Card e tela final: vídeo 008 (`1BDzrSF9Xic`).

## Pendências
- Fotos a baixar (lista com plano B no `STORYBOARD.md`); Painel El Niño nº 6 em PDF; IMERG set–nov/2023 com o RS.
- Antes da voz: Niño 3.4 do dia (b09); conferir 42,3 °C de Rondonópolis no INMET (a fala não diz "do país").
- A foto de Brasília é de 30/08: nunca legendar como setembro (crivo r3).
