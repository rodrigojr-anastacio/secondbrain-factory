# 3 vozes alternativas (29/11/2026)
Trecho: blocos H1+L1 do `blocos.json` (~17 s), Fish `s2.1-pro`, `voz_pfs.py` (mesmas configurações, pausa 0,32 s). Cobrança: 268 bytes/voz, US$ 0,004 cada.
F0 = mediana por autocorrelação (voz falada). Sibilância = % da energia acima de 5 kHz (menor = menos estridente); "HF" = quanto o nível médio cai ao filtrar >5 kHz (maior = menos agudo).

| Arquivo | Voz (id) | F0 | >5 kHz | HF (dB) | Descrição |
|---|---|---|---|---|---|
| 0-verity-atual.mp3 | Verity 8d21b053e2804e2a890e1cf62f267b6f | 238 Hz | 0,21% | 19,5 | Referência: jovem, animada, brilhante. |
| 1-adam.mp3 | "adam adam" 9259a7392c454a1eb6436141abb5a558 | 154 Hz | 0,68% | 19,9 | Influencer amigável e claro; **mesmo ritmo da Verity** (16,0 s vs 17,7 s), timbre bem mais cheio. |
| 2-tom-pearl.mp3 | Tom Pearl f4923bed889f48c79ebb455e6c45e9f5 | 128 Hz | 2,46% | 14,8 | Contador de histórias relaxado, levemente rouco, mais grave; **o mais sibilante dos 3** (a rouquidão traz chiado), ritmo mais lento (20,6 s). |
| 3-ethan.mp3 | Ethan 536d3a5e000945adb7038665781a4aca | 104 Hz | 1,06% | 17,7 | Mais grave e encorpado, calmo/documental (Fish Official); mais sério que a Verity, ritmo igual (17,6 s). |

Pré-selecionadas (8, frase de teste de 1 linha): Slax ×2, Adrian, Ethan, adam, Sukuna, Tom Pearl, Verity alt. Descartadas: Slax (sibilância 1,9%), Sukuna (sibilância, ritmo rápido demais), Adrian (lento e dramático), Verity alt (aguda, 158 Hz). A voz do lugares-guerra-en (0327fdb5) foi excluída.
Observação: a métrica de F0 da Verity (238 Hz) é de fala animada; vozes ouvidas pelo Rodrigo decidem. Recomendação: **adam** (ritmo e tom mais próximos) ou **Ethan** (mais grave).
