# Crivo das ações · 03/12/2026

**Como foi feito:** esta execução roda sem subagentes (regra do job pela API), então o crivo foi uma **passada separada e adversarial** do próprio analista, depois de escrito o `ACOES.md`, com 3 perguntas por ação: (1) há mecanismo com fonte primária? (2) há dado nosso, com n e força? (3) a regra é folclore disfarçado? Limite reconhecido: não é um olhar independente; se o Rodrigo quiser, um crivo por outro agente pode ser rodado na fila.

## Rodada 1
| # | Mecanismo | Dado nosso | Folclore? | Veredito | Ajuste |
|---|---|---|---|---|---|
| 1 | [7][1][13] ok | ret 30 s forte; CTR só anedótico/sugestivo | não | **aprovada com ressalva** | limiares 2,5% / 0,80 / 0,85 marcados como Hipótese (n = 16) |
| 2 | [14] ok | 0 vencedoras: a ação é justamente gerar o dado | não | **aprovada** | — |
| 3 | [7][2][8] ok | ret 30 s forte; segundo da promessa n = 5 | o "15 s" é escolha de processo, não número calibrado | **aprovada** | texto já diz isso |
| 4 | [12][10][4][3] ok | sugerido forte; onda sugestiva (confundida) | não | **aprovada com ressalva** | "o resto vem do Archivo" era exagero → "maiores fontes externas" |
| 5 | [8] ok (plataforma não nomeada) | anedótico (1 evento, confundido) | não; esforço quase zero | **aprovada** | — |
| 6 | [7] ok; "re-subir perde histórico" **sem fonte** | Cosa Nostra (anedótico, mas extremo) | parte era inferência apresentada como fato | **aprovada após ajuste** | marcado [I] |
| 7 | doc oficial [15] (conferida em 03/12) | 107 mil de 177 mil impressões na home | não | **aprovada** | — |
| 8 | ausência de fonte é o próprio argumento | WPM confundido, duração/cadência sem variação | é a ação anti-folclore | **aprovada** | — |

## Rodada 2 (após os ajustes)
Todas as 8 com mecanismo + dado (ou explicitamente "gera o dado") e força marcada. Nenhuma reprovada. Pontos que continuam frágeis e devem ser lidos assim: limiares da ação 1, efeito "onda" (ação 4) e queda de 25/11 (ação 5): todos sem causalidade.
