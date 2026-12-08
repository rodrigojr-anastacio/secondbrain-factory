# Voz: Come Again?

- **Desde o 003 (pedido do Rodrigo, 08/12/2026): Fish Audio "Ethan"** `536d3a5e000945adb7038665781a4aca` (Fish Official; mais grave e encorpado), modelo **s2.1-pro**, **por frase**. Config em `../canal.yaml` (`tools/tts_fish.py come-again <blocos.json> <saida> --video <id>`).
  - **A/B de 08/12/2026** (hook + 1º bloco do 002, 77 palavras, mesmo modelo s2.1-pro e mesmos parâmetros do 002: `--por-frase --pausa-frase 0.14 --velocidade 0.93`, US$ 0,0064 cada): `../pesquisa/ajustes-2026-12-08/voz-verity.mp3` (27,0 s, **175 ppm**) × `voz-ethan.mp3` (26,5 s, **178 ppm**). O Ethan sai um pouco mais rápido com os mesmos parâmetros: no teste de 60 s do 003, mire 165–175 ppm (provável `--velocidade 0.90–0.92`; Hipótese).
  - **Teste de "performa melhor"** (registrar aqui quando houver dado): comparar a **retenção aos 30 s** e o **% médio assistido** do 003 em diante (Ethan) com o 001 e o 002 (Verity), no Studio/Analytics, com 7 e 28 dias. Ressalva: o 003+ também muda o visual (ajustes de 08/12) e o título; a voz não fica isolada. Se a diferença for pequena, vale o gosto do Rodrigo (ele prefere o Ethan).
- **Reserva: "Verity"** `8d21b053e2804e2a890e1cf62f267b6f` (biblioteca Fish): a voz do 001 e do 002 (amostra de 29/11/2026; a `velocidade` 1.0 dava ~185 ppm, o 002 usou 0,93 → 173 ppm).
- Comparativo das vozes (F0, sibilância): `pesquisa/novo-canal-2026-11-28-produtos-vs-golpes/amostra-2min/entrega/vozes/VOZES.md`. A voz do antigo Clearance ("Narrator" 0327fdb5…) **não** é usada aqui.
- Tom: casual, curioso, seco-espirituoso. Nunca trailer, nunca sensacionalista. O comentário seco de cada item é dito sem pausa dramática.
- Feedback do Rodrigo (29/11/2026, histórico): Verity com "tom e ritmo bons, mas um pouco estridente". Se o QA de áudio achar sibilância incômoda, de-esser leve no mix antes de pensar em trocar a voz.
- Conferência: Whisper bloco a bloco (skill `voz`), nenhuma frase faltando, nenhum número lido errado (números por extenso no texto).
- Custo de referência: ~US$ 15/M bytes (s2.1-pro); 2.600 palavras ≈ 15 mil bytes ≈ US$ 0,25. Conferir o modelo cobrado (armadilha do header em `conhecimento/anti-padroes.md`).
