# Voz e áudio: canal sensitive-en

## Voz (escolhida pelo Rodrigo em 09/12/2026; amostras em `../ESCOLHAS.md`)
- **Escolha do Rodrigo (09/12/2026): Emily (`a325095a7cc049cebf39b1de9464fc73`) em drama-3, ~122 ppm** (amostra `../amostras/voz-emily-drama-3.mp3`). Gravado no `canal.yaml`. Roteiro dimensionado por esse ppm (~2.900–3.300 palavras para 24–26 min).
- 3 candidatas Fish (biblioteca, en, calmas; 2 femininas + 1 masculina), cada uma em **s2.1-pro** e **drama-3**, lendo o mesmo gancho do piloto (409 bytes, 75 palavras), velocidade 0,92: `../amostras/voz-<nome>-<modelo>.mp3` (09/12/2026).
- Até a escolha: `canal.yaml` sem voz. Depois de escolhida: gravar id + modelo + velocidade no `canal.yaml` e aqui.
- **Ritmo-alvo 140–155 ppm** (vencedores narrados sem rosto: 120–157; RELATORIO §2). O drama-3 sai ~20% mais lento que o s2.1-pro com a mesma velocidade (medido nas amostras: 122–143 × 154–173 ppm).
- Tom: calmo, próximo, quente, sem pressa; nunca trailer, nunca "guru", nunca ASMR sussurrado.
- Conferência: Whisper bloco a bloco (skill `voz`); números por extenso; conferir o modelo cobrado (armadilha do header em `conhecimento/anti-padroes.md`).
- Custo: s2.1-pro US$ 15/M bytes (~3.800 palavras ≈ 21 mil bytes ≈ **US$ 0,32**); drama-3 US$ 50/M (≈ **US$ 1,05**). Preços em `tools/tts_fish.py`.

## Áudio (Rodrigo, 09/12/2026: "canal tranquilo, para quem quer escutar e relaxar")
- **Trilha:** piano calmo **contínuo** do começo ao fim, com **ducking** sob a voz (piano ~−20 dB sob a fala, sobe ~6 dB nas pausas e cartelas), fade in 2 s / fade out 4 s. Andamento 60–70 bpm, tonalidade menor suave ou maior calma, progressões longas sem batida.
- **Origem da trilha (licença):** sintetizada pelo `../remotion/tools/piano.py` (numpy, sem licença de terceiros; parâmetros `--seed --tonalidade --modo --bpm --lufs`), **ou** domínio público / biblioteca livre com a licença registrada em `<vídeo>/LICENCAS.md` (link + tipo). Nada de música comercial, nada de "royalty free" sem licença escrita, nada de faixa que gere Content ID.
- **PROIBIDO SFX de texto/informação** (Rodrigo, 09/12/2026): **nenhum** ding, pop, apito, "pin", whoosh de impacto, carimbo, riser, glitch, clique de máquina de escrever. Cartelas, legendas, nomes de fonte e números **entram em silêncio**, só com a música. (É o oposto do `dossie-es` e do `come-again`: não copiar o mix deles.)
- Ambiente opcional e raríssimo: chuva baixíssima contínua numa cena de chuva longa (≤ −35 dB), nunca como "efeito" pontual. Vídeos reais entram **mudos**.
- **Loudness:** mix final −16 LUFS integrado (voz ~−17, piano −19 a −20 sozinho; amostra de movimento mediu −19,0 LUFS só com piano, LRA 4,5, pico −7,2 dBFS). True peak ≤ −1,5 dBTP.
- QA: ouvir/medir que só há voz + piano; nenhum transiente de SFX (pico isolado) nas entradas de cartela.

## Aprendizados
- 09/12/2026 (amostra de movimento): o `piano.py` acumula notas sustentadas no acorde de G em ~12–14 s (leve inchaço): na trilha longa, encurtar o pedal ou abaixar a dinâmica nesse acorde. Hipótese até ouvir no piloto.
