# Amostras de voz Fish · lotr-fr/002-radagast · 04/12/2026

Texto: o hook final (N01–N04, 453 bytes), 1 chamada por bloco, **drama-3** (a técnica que o Rodrigo aprovou no historia-ptbr), velocidade 1.0, `tools/tts_fish.py lotr-fr … --video 75 --bloco` com o `canal.yaml` trocado só durante a geração (restaurado: o canal continua em Kokoro até a escolha). Custo: 3 × US$ 0,0227 = **US$ 0,068** (`financas.consumo`, ref 75).
Critério de escolha das candidatas: biblioteca pública do Fish filtrada em francês e ordenada por uso; **fora** clones de pessoas reais (Macron, Mbappé, Le Pen…) e de personagens de anime/jogo (Sukuna, Hunter x Hunter, Smash Bros); nenhuma é usada por outro canal da fábrica (conferido nos `canal.yaml`). Whisper (small, fr) transcreveu as 3 amostras inteiras, sem palavra faltando.

| Arquivo | Voz (Fish) | id | Perfil | Uma linha |
|---|---|---|---|---|
| `voz-1.mp3` (29,6 s) | « Le narrateur » | `4f2a0684dd0247dda68f339738c780e6` | masculina **grave** | grave e cinematográfica, tom de documentário épico; a mais "conto antigo" |
| `voz-2.mp3` (26,3 s) | « Arnold » | `d704cf8f1216490cbfbed89955f0e938` | masculina **média** | suave e confiante, de contador de histórias; a mais rápida e próxima do YouTube francês atual |
| `voz-3.mp3` (37,7 s) | « Clémence » | `a288bdc744da4ad194921adad6863175` | **feminina** | calma e clara, narradora de histórias; a mais lenta (≈ 15 min no vídeo inteiro a esse ritmo: pedir velocidade ~1,15 se for a escolhida) |

- **Quem escolhe é o Rodrigo.** Depois: `canal.yaml` → `voz: {motor: fish, voz: <id>, modelo: drama-3, modo: bloco}` e medir o ppm real para o `PPM` do `roteiro.py`.
- **Modelo cobrado:** o crédito do Fish não mudou na leitura logo após a geração (40,65124 antes e depois; o saldo atualiza com atraso). Conferir no painel que caíram ~US$ 0,07 no preço do drama-3, e não no do s2.1-pro (armadilha do header, `conhecimento/anti-padroes.md`).

**Escolha do Rodrigo (04/12/2026): « Clyde » (`voz-4`, r2) → `canal.yaml`.**
