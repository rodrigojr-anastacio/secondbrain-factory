# QA — amostra de 2 min "Pulled From Shelves" (A × B), 29/11/2026

Arquivos: `entrega/amostra-A.mp4` (clipes IA) e `entrega/amostra-B.mp4` (still com parallax), contact sheets `entrega/contact-sheet-{A,B}.jpg` (1 quadro a cada 3 s).

| Checagem | A | B | Meta / nota |
|---|---|---|---|
| Duração | **2:06,33** (126,33 s, 3.790 quadros) | **2:06,33** | amostra ~2 min |
| Formato | 1920×1080, 30 fps, H.264 + AAC 48 kHz estéreo | igual | |
| Quadros no vídeo × esperado | 3.790 × 3.790 | 3.790 × 3.790 | script do Runpod |
| Conferência SSIM (Pod × VPS, 14 amostras) | mín. 0,9906 | mín. 0,9906 | ≥ 0,95 |
| Loudness integrado / pico | −15,4 LUFS / −3,5 dBFS | −15,4 / −3,5 | −15 LUFS |
| Quadros pretos (`blackdetect`) | 0 | 0 | |
| Trecho congelado ≥ 3 s (`freezedetect`) | 0 | 0 | |
| Planos | 48 | 48 | |
| **Trocas de plano/min** | **22,8** | **22,8** | meta 22–25 ✓ (com os 18 rótulos que pulam: algo novo a cada **1,9 s**) |
| Maior plano | L4-1 (contador 6.100), 3,97 s | idem | ≤ 4 s ✓ (nenhum acima) |
| Cortes de cena detectados no vídeo (`scene > 0,35`) | 38 | 37 | piso: parte das trocas é entre fundos escuros parecidos |

## Voz × roteiro (Whisper small, em/ bloco e no mp4 final)
- Por bloco (`audio/qa_whisper.json`): 13 blocos, **9 com similaridade ≥ 0,93**; os 4 abaixo (L4 0,75, C3 0,92, C4 0,88, N1 0,86) são só **numerais e contrações** ("6 100" × "six thousand, one hundred", "it s" × "it's", "parent s"): lidos corretamente, nenhuma frase faltando nem tag falada.
- No mp4 final (voz + SFX + trilha): 0,925 no total; as divergências são do Whisper com a música ("adults only" → "that's only", "chip" → "ship"). Texto do roteiro inalterado.
- Duração real da voz: 121,8 s em 13 blocos (**≈ 158 palavras/min**, a Hipótese de 159 ppm do roteiro estava certa); blocos com 0,35 s de respiro.

## Sincronia (limite conhecido)
Os tempos dos planos vêm da **duração real de cada bloco**, repartida pelos pesos do storyboard dentro do bloco: não há alinhamento palavra a palavra (não usei os timestamps de palavra do Whisper). Os blocos têm 2–4 frases, então um plano pode entrar ±1 s fora da palavra exata. Para a fase de produção do canal, vale alinhar por palavra.

## Ajustes feitos nesta etapa (sem mexer em roteiro nem storyboard)
- `roteiro.py` agora lê `audio/qa_whisper.json` e usa a duração real da voz (antes: estimada); `estimado` = false nos timelines.
- Pesos do bloco L4 ajustados (1,3/0,8/1,2 → 1,1/1,0/1,0) porque a voz leu os números mais devagar e dois planos passariam de 4 s.
- Cartão do item: bolha mostra o objeto recortado (antes "?"). CheckX: ícones quadrados (o recorte largo era cortado).
- C03 e C04 refeitos pelo Codex: as pessoas saíram de costas, sem rosto de criança.

## Conferências de conteúdo
- Nenhuma logo/marca real nos stills (prompts com "no brand/logo/lettering"; conferi a grade). Nenhum rosto de criança (cartoon de costas/longe; filme CPSC de 1979 com crianças pequenas ao fundo, não identificáveis).
- Documentos: recortes do govinfo (35 FR 19267, 36 FR 22060, 53 FR 46839, Congressional Record de 18/05/1988). **O recorte do Congressional Record termina antes da linha que cita o nome da menina.**
- **Crédito obrigatório (CC BY, CPSC):** aparece na tela nos dois trechos de filme ("Source: U.S. Consumer Product Safety Commission…") e **precisa ir na descrição** do vídeo.
- Rótulo "AI RECREATION" nos 4 clipes da A; "ILLUSTRATION" nos 4 stills da B.

## Pendências / atenção do Rodrigo
1. **A voz é uma escolha minha** (Fish "Verity" 8d21b053…, masculina, amigável, `s2.1-pro`, diferente da "Narrator" do lugares-guerra-en). Não houve audição com ele; se não gostar, regerar custa ~US$ 0,03 (`tools/voz_pfs.py <voz> blocos.json audio`, depois `roteiro.py`, `ancorar.py`, `sfx_hooks`, `mix.py`, render).
2. SFX e trilha são **sintetizados por mim em numpy** (sem licença externa). Não consegui ouvir o mix: conferi só nível e picos. 29 "stamps" nos ganchos (batidas dos blueprints) podem estar pesados; ajuste de ganho em `tools/mix.py` (`GAIN`).
3. Decisão aberta herdada da etapa 1: clacker numa lista "anos 80".
4. A B é indistinguível da A nos planos sem clipe; a diferença está só em L1-4, L2-2, C1-2 e C2-1 (clipe × still com parallax).

---

# QA — amostra **B2** (B + trechos de vídeo real), 29/11/2026

`entrega/amostra-B2.mp4`, contact sheet `entrega/contact-sheet-B2.jpg` (1 quadro a cada 3 s; o rótulo de tempo da grade está ~1,5 s adiantado em relação ao quadro, efeito do `fps=1/3`). Mesma voz (Verity), mesmo roteiro e mesmos tempos da B; só 9 planos trocados (`tools/b2.py`) + crédito em tela novo (`Cred` em `remotion/src/pfs/base.jsx`: tarja escura, fonte 25 px, filete amarelo).

| Checagem | B2 | Meta |
|---|---|---|
| Duração / formato | 2:06,33 (3.790 quadros = esperado), 1920×1080, 30 fps, H.264 + AAC 48 kHz estéreo | |
| SSIM Pod × VPS | provas 0,999–1,000; 14 amostras 480p mín. 0,9816 | ≥ 0,95 |
| Loudness / pico | **−15,3 LUFS** / −4,1 dBFS | −15 |
| Quadros pretos (`blackdetect` 0,5 s) | 0 | 0 |
| Congelado ≥ 3 s / ≥ 4 s (`freezedetect`) | 0 / 0 | nenhum plano parado > 4 s |
| Maior plano | 3,97 s (L4-1); nenhum > 4 s; 48 planos | ≤ 4 s |
| Trechos reais | 11 (7 liberados CPSC CC BY + 4 terceiros) | um a cada ~10–15 s (média 11,5 s; buraco de 23,5 s no trecho da vítima, de propósito) |
| % terceiros | **7,2%** (9,1 s; maior 3,5 s) | ≤ 15–20%, ≤ 5 s cada |
| Crédito em tela | presente no 1º e no último quadro de **todos os 11 trechos** (recorte do canto inferior direito do mp4) | 100% |
| Áudio original vazando | nenhum: os 11 recortes não têm faixa de áudio; áudio do mp4 × `audio-mix/mix-B2.wav`: correlação 0,9998 | 0 |
| SFX | 80 ganchos (`remotion/sfx-B2.json`), ganho do mix.py atual (stamp 0,45) via `tools/mix_b2.py` (não altera o mix.py) | |

Observações:
- Revisei as 11 telas (stills de teste + contact sheet): nenhum rosto de criança vítima, nenhum ferimento, nenhum astro. Adultos: repórter da WFAA ao longe não entrou no recorte; enfermeira de 1974 (CPSC); investigador de costas.
- **Marca real**: a cartela da CPSC mostra a caixa original do lawn dart (L1-2, L6-2): vídeo oficial liberado, uso informativo. Ver riscos em `licencas.md`.
- Imagens modernas de CPSC (2018, 2022) ilustram fatos de 1971/1985; o ano no crédito evita sugerir que são da época.
- Reproduzir: `python3 tools/b2.py` → `node remotion/tools/sfx_hooks.mjs src/timeline-B2.json sfx-B2.json` (em `remotion/`) → `tools/.venv python tools/mix_b2.py` → `cd remotion && ENTRY=src/index.jsx AUDIO=../audio-mix/mix-B2.wav PROJETO=pfs-amostra tools/render_runpod.sh . VideoB2 ../entrega/amostra-B2.mp4`.
