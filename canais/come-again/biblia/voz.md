# Voz: Come Again?

- **Fish Audio "Verity"** `8d21b053e2804e2a890e1cf62f267b6f`, modelo **s2.1-pro**, **por frase** (1 chamada por frase + 0,32 s de pausa), **~158 ppm** (amostra de 29/11/2026; Hipótese até o 1º vídeo). Config em `../canal.yaml` (`tools/tts_fish.py --canal come-again --video <id>`).
- **Reserva: "Ethan"** `536d3a5e000945adb7038665781a4aca` (Fish Official; mais grave e encorpado, mesmo ritmo). O Rodrigo preferiu o Ethan entre as alternativas, mas quer **testar primeiro com a Verity**; troca se a Verity não performar (retenção/comentários) ou se ele pedir.
- Comparativo das vozes (F0, sibilância): `pesquisa/novo-canal-2026-11-28-produtos-vs-golpes/amostra-2min/entrega/vozes/VOZES.md`. A voz do antigo Clearance ("Narrator" 0327fdb5…) **não** é usada aqui.
- Tom: casual, curioso, seco-espirituoso. Nunca trailer, nunca sensacionalista. O comentário seco de cada item é dito sem pausa dramática.
- Feedback do Rodrigo (29/11/2026): Verity com "tom e ritmo bons, mas um pouco estridente". Se o QA de áudio achar sibilância incômoda, de-esser leve no mix antes de pensar em trocar a voz.
- Conferência: Whisper bloco a bloco (skill `voz`), nenhuma frase faltando, nenhum número lido errado (números por extenso no texto).
- Custo de referência: ~US$ 15/M bytes (s2.1-pro); 2.600 palavras ≈ 15 mil bytes ≈ US$ 0,25. Conferir o modelo cobrado (armadilha do header em `conhecimento/anti-padroes.md`).
