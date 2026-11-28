---
name: voz
description: Use para gerar a narração de um vídeo da fábrica do YouTube a partir do blocos.json - Fish Audio (tools/tts_fish.py, pago, com custo por vídeo) ou Kokoro local conforme o canal.yaml - e conferir com Whisper, bloco a bloco, que nenhuma frase faltou e nenhuma tag foi falada.
---

# voz: blocos.json → audio/<id>.mp3

Raiz do repo: `~/workspace/fabrica-youtube`. Pasta do vídeo: `$V = canais/<slug>/videos/NNN-slug/`. Python: `tools/.venv/bin/python`.
Procedimento-base: `playbooks/produzir-video.md` §3. Modelo recomendado: **sonnet** (etapa `voz` ou `producao`).

## Antes de agir
0. **Primeiro a bíblia do canal** (caixinha): `canais/<slug>/biblia/README.md` (canal-modelo e "o que NÃO fazer aqui") e `biblia/voz.md` (voz, tom, pausas, tags, pronúncia e o estado atual das decisões do Rodrigo). A bíblia **prevalece** sobre `conhecimento/` (só regras gerais). Nunca aplique padrão de outro canal.
   **Ramo da bíblia (28/11/2026):** se `<pasta do vídeo>/RAMO.txt` existir, ou o brief/ângulo do vídeo disser `RAMO: <pasta>` (ex.: `biblia-ingreso`), a bíblia do vídeo é `canais/<slug>/<pasta>/`: leia o README do ramo primeiro; o que o ramo define prevalece; o que ele não define herda de `biblia/`. Avalie o vídeo pelas regras do ramo, nunca pelas regras do padrão que o ramo substitui. Sem ramo = `biblia/`. Onde este texto diz `biblia/`, leia "a bíblia do vídeo".
1. Leia `canais/<slug>/canal.yaml` (bloco `voz`: `motor`, `voz`, `modelo`, `velocidade`, `modo`).
2. Leia `conhecimento/anti-padroes.md` (comportamento geral do Fish: narração corrida, frase curta cortada depois de `[break]`).
3. Leia `$V/BRIEF.md` (teto) e confira que `$V/blocos.json` é o gerado pela versão final do `roteiro.py`.
4. Saldo: `psql -d vida -c "SELECT * FROM financas.saldo_pre_pago WHERE fornecedor='Fish Audio'"`. Sem saldo para o vídeo (~US$ 0,7 num de 17 min) = pare e escreva `$V/BLOQUEIO.md`.

## Passos
1. **Fish** (`motor: fish`), da raiz do repo, no modo que o `canal.yaml`/`biblia/voz.md` mandar (hoje `voz.modo: por_frase` nos dois canais Fish; no historia-ptbr essa escolha está em revisão, veja a bíblia):
   `tools/.venv/bin/python tools/tts_fish.py <slug> $V/blocos.json $V/audio --video <id> --por-frase`
   (usa voz, modelo e velocidade do canal; uma chamada por frase, 0,32 s de silêncio entre frases, um mp3 por bloco; cache em `$V/audio/frases/` com `mapa.json`; grava o custo em `financas.consumo` mesmo se cair no meio).
   Por quê: no A/B (`canais/historia-ptbr/videos/003-ira/amostras-voz/LEIA.md`), texto escrito para a fala + geração por frase teve a menor "repetição melódica" (0,09 × 0,14 do jeito do 002) e Whisper ≥ 95%; tags de direção e velocidade 0,97 pioraram; temperature/top_p não mudaram nada (fica 0,7/0,7).
   **Antes do vídeo inteiro**, gere só o hook e confira (ouça ou meça com `amostras-voz/melodia.py`); só então rode o resto.
   **Kokoro** (`motor: kokoro`, sem custo): `~/tts/venv-kokoro/bin/python`, seguindo `~/tts/gen_kokoro.py`. Nunca Piper nem Edge TTS.
2. Com `--por-frase`, rodar de novo **só gera (e cobra) frases novas ou alteradas**. Para regerar uma frase ruim sem mudar o texto, apague o mp3 dela em `$V/audio/frases/` (procure no `mapa.json`) e rode de novo. Sem `--por-frase`, a tool regera e cobra todos os blocos da entrada (use um `blocos-refazer.json` só com os ruins).
3. **QA por bloco:** transcreva os mp3 com Whisper (modelo em `canais/historia-ptbr/videos/002-india/tools/transcrever.py`; o faster-whisper do venv falha ao abrir arquivo: decodifique com ffmpeg para numpy) e compare com o texto do bloco sem tags (lógica de `canais/historia-ptbr/videos/002-india/tools/compara_voz.py`).
4. Status: `psql -d vida -c "UPDATE youtube.videos SET status='producao', atualizado_em=now() WHERE id=<id>"`.

## Critérios de pronto (avaliar)
- 1 mp3 por bloco de `blocos.json`, nenhum vazio (`ls $V/audio | wc -l` = nº de blocos).
- Voz, modelo e tom = os da `biblia/voz.md` do canal (nunca a voz de outro canal).
- Concordância Whisper × roteiro ≥ ~93% **em cada bloco** (ou o mínimo da bíblia, ex.: ≥ 95% no dossie-es); nenhuma tag (`[break]`, `[emphasis]`...) falada; nenhuma frase faltando no fim de bloco.
- Custo registrado: `psql -d vida -c "SELECT * FROM financas.custo_por_video WHERE id=<id>"` (ou `financas.consumo` com `ref_id=<id>`), dentro do teto.
- Relatório da etapa em `$V/ETAPA2.md` (blocos, duração total do áudio, custo, blocos regerados).

## Loop de melhoria
1. **Avaliar:** liste a % por bloco; marque os < 93% e o motivo (tag falada, corte, palavra trocada).
2. **Corrigir:** até 2 rodadas: ajuste o texto do bloco no `roteiro.py` (ex.: juntar frase curta, trocar tag), rode `python3 roteiro.py` e regenere só os afetados via `blocos-refazer.json`. Resto = pendência no `ETAPA2.md`.
3. **Registrar:** voz, tom, pronúncia e decisão do Rodrigo vão para **`canais/<slug>/biblia/voz.md`**; comportamento do motor que vale para qualquer voz (tag lida, corte) vai para `conhecimento/anti-padroes.md`. Sempre com **data e fonte** (bloco e vídeo); sem medição = **Hipótese**.
4. **Commitar:** `git add $V/ETAPA2.md $V/roteiro.py $V/blocos.json` (+ conhecimento; áudio fica fora do git) e
   `git commit -m "<canal>/<NNN>: voz Fish (B blocos, US$ X, Whisper min Y%)"`.
