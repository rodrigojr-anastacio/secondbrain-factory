# Voz: lotr-fr

Regra de canal: **prevalece** sobre `conhecimento/anti-padroes.md`. Configuração em `../canal.yaml` (`voz`).

## v2 (04/12/2026)
- **Fish Audio com voz francesa nova** (diferente das vozes dos outros canais). Fase 1: 3 amostras do hook do 002-radagast (masculina grave, masculina média, feminina) em `../videos/002-radagast/voz-amostras/` (`VOZES.md`); **o Rodrigo escolhe**. Até a escolha, o `canal.yaml` segue com Kokoro e a etapa 2 espera a decisão (ou usa a voz que ele indicar).
- Fallback se ele não gostar de nenhuma: Kokoro com o hook curto.

## v1 (histórico)
- **Kokoro local `ff_siwis`**, velocidade 0,92, sem custo (`~/tts/venv-kokoro/bin/python`, `KPipeline(lang_code="f", repo_id="hexgrad/Kokoro-82M")`, 24 kHz; exemplo em `~/tts/gen_kokoro.py`). Aprovada pelo Rodrigo; gerar por parágrafo. Nunca Piper nem Edge TTS. [canal.yaml; BRIEF.md 001]
- Avaliação: "aceitável, mas um pouco robótica". Trocar para Fish quando o Rodrigo escolher a voz (decisão dele; voz **diferente** das dos outros canais). [estilo.md antigo; canal.yaml]
- O áudio do 001 foi aprovado como estava na v2 ("não regere a narração"). [AJUSTES_V2.md 001]
