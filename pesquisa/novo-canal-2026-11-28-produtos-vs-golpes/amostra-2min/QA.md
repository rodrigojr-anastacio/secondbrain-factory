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
