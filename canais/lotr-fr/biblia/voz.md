# Voz: lotr-fr

Regra de canal: **prevalece** sobre `conhecimento/anti-padroes.md`. Configuração em `../canal.yaml` (`voz`).

## v2 (04/12/2026)
- **Fish Audio com voz francesa nova** (diferente das vozes dos outros canais). Fase 1: 3 amostras do hook do 002-radagast (masculina grave, masculina média, feminina) em `../videos/002-radagast/voz-amostras/` (`VOZES.md`); **o Rodrigo escolhe**. Até a escolha, o `canal.yaml` segue com Kokoro e a etapa 2 espera a decisão (ou usa a voz que ele indicar).
- Fallback se ele não gostar de nenhuma: Kokoro com o hook curto.

## v1 (histórico)
- **Kokoro local `ff_siwis`**, velocidade 0,92, sem custo (`~/tts/venv-kokoro/bin/python`, `KPipeline(lang_code="f", repo_id="hexgrad/Kokoro-82M")`, 24 kHz; exemplo em `~/tts/gen_kokoro.py`). Aprovada pelo Rodrigo; gerar por parágrafo. Nunca Piper nem Edge TTS. [canal.yaml; BRIEF.md 001]
- Avaliação: "aceitável, mas um pouco robótica". Trocar para Fish quando o Rodrigo escolher a voz (decisão dele; voz **diferente** das dos outros canais). [estilo.md antigo; canal.yaml]
- O áudio do 001 foi aprovado como estava na v2 ("não regere a narração"). [AJUSTES_V2.md 001]

## Decisão do Rodrigo (04/12/2026): voz do 002 em diante
- **Fish « Clyde » `e93fc926cdcb4b0e983509743e07c726`, drama-3, modo bloco** (amostra `videos/002-radagast/voz-amostras/r2/voz-4.mp3`; ele disse ser a mesma voz que já usava no canal). `canal.yaml` atualizado (`voz.motor: fish`).
- Medição no 002 (68 blocos, 1.830 palavras): 10.728 bytes = US$ 0,54; 11:42 de voz; **164,9 ppm só fala, ~156 ppm com pausas** de 0,35/0,9/1,5 s (`PPM = 156`). Whisper: nenhuma frase faltando, nenhuma tag falada; nomes (Manwë, Yavanna, Saroumane) são mal grafados pelo Whisper, não pela voz.

## Aprendizados do 003-gandalf (13/12/2026, vídeo longo de 24 min)
- Clyde/drama-3 em modo bloco aguenta 126 blocos e 22 mil bytes sem tag falada nem bloco faltando; US$ 1,10 para 24 min. ppm real: 166,2 só fala, ~157,6 com pausas (o `PPM = 156` do roteiro errou por ~1%: duração real 24:05 contra 24:18 estimada). Whisper small abaixo de 93% só em nomes e números (Sauron→"Soron", 2851). [QA.md do 003]
