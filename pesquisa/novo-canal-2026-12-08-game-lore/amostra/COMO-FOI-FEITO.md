# Amostra game lore: take de 22 s com personagem em movimento (08/12/2026)

Fase 1 de canal novo (só estilo, para o Rodrigo aprovar). Especificação: `../PROPOSTA-AMOSTRA.md`. Decisão do relatório: TESTAR (en).

| Arquivo | O que é |
|---|---|
| `take-20s.mp4` (9,3 MB, 22,4 s, 1080p30) | **versão principal, inglês** (voz "Narrator", Fish s2.1-pro) |
| `take-20s-es.mp4` (10,8 MB, 26,6 s) | as mesmas imagens com voz em espanhol (voz do Dossier): teste do "dublar barato" |
| `quadros.jpg` | contact sheet, 1 quadro a cada 1,6 s |
| `img/`, `chars/` | as 13 imagens geradas (cenários e folhas de pose), JPG |
| `cut/grade-*.jpg` | conferências (poses, olhos, porta, quadros de teste) |
| `remotion/src/Take.jsx` | a montagem (rig, parallax, contador, porta) |
| `scripts/` | `recorte.py` (chroma → alfa + alinhamento), `olhos.py`, `depth.py`/`camadas.py` (do teste do lotr-fr), `audio.py` |

mp4/wav e PNGs grandes ficam fora do git. Não subiu ao Drive (o brief pediu assim).

## Roteiro (en, 62 palavras; fatos de *Halo: The Fall of Reach*, Nylund, 2001)
> In twenty years of games, we've almost never seen the face under this helmet. It once belonged to a six-year-old. In twenty-five seventeen, a scientist named Halsey picks him out of a schoolyard on Eridanus Two. That night, a copy sleeps in his bed. It won't live long. Remember that copy. And the boy becomes a number. One. One. Seven.

Mudanças em relação à proposta: "never taken off on camera" saiu porque é falso (a série da Paramount mostra o rosto, e o Halo 4 mostra os olhos); "built to die" virou "won't live long" (o clone *flash* morria por defeito do processo, não por projeto). O Whisper transcreveu as duas vozes inteiras, sem palavra faltando.

## Técnica: rig *cutout* no Remotion (a principal funcionou; o i2v não foi necessário)
| Plano | Tempo | Movimento |
|---|---|---|
| 1 Capacete | 0–4,1 s | parallax 2.5D (Depth Anything, 2 camadas) + reflexo de luz correndo no visor (máscara do visor tirada pela cor) + poeira no facho de luz |
| 2a John, perto | 4,1–6,1 s | **troca de pose**: piscada (J1 → J1C, 4 quadros), respiração; contador "AGE 6" entra com "pop" e tique |
| 2b Pátio, aberto | 6,1–11,7 s | **Halsey entra andando** (ciclo H1/H2 a cada 6 quadros + sobe e desce), para e **aponta** (H3, na palavra "picks"); **John vira a cabeça** (J1 → J2) quando ela aparece; rótulo "ERIDANUS II · 2517" datilografado |
| 3 Quarto | 11,7–17,2 s | parallax (3 camadas) + empurrão de câmera; **o clone abre os olhos** em "Remember" (troca do rosto alinhado, 3 quadros) com sacudida de zoom e impacto grave |
| 4 Porta | 17,2–22,4 s | menino de costas (J3); o contador **rola de "AGE 6" para "No. 117"** e a porta se abre em duas folhas com luz; a placa ganha "117"; o menino vira silhueta |

Como foi feito:
1. **Imagens: Codex (`tools/img_codex.py`, US$ 0), 13 imagens.** O estilo veio de um `--visual` próprio (2D chapado, contorno fino, cabeças um pouco grandes sem ser chibi, paleta verde-oliva/aço/laranja, textura de papel), sem refs de outro canal. Personagens em fundo magenta chapado, **retrato 1024×1536** (em 16:9 a ferramenta corta o centro e decepa o personagem: aconteceu na 1ª tentativa).
2. **Consistência das poses:** cada pose nova foi gerada com a pose-base como referência ("o mesmo menino, só mude X"). Resultado: mesmo rosto e roupa, e as edições da mesma pose (piscada, cabeça virada, olhos abertos do clone) saem **quase no mesmo pixel** (ECC mediu desvio de 0,1–0,9 px). Por isso a troca de pose não precisa de tween nem de peça separada (braço em pivô): bastam 2–3 poses por ação.
3. **Recorte:** chroma magenta → alfa, só o fundo ligado à borda, franja sem magenta (0 pixels magenta nos quadros do vídeo). `meta.json` guarda os pés e o centro de cada pose: o personagem é posicionado pelos pés, com sombra de contato.
4. **Montagem:** Remotion; tempos tirados das palavras do Whisper (o contador vira no "One", os olhos abrem no "Remember", a Halsey aponta no "picks").
5. **Áudio:** voz acelerada 7% e aparada, pausas de 0,3–0,45 s; trilha **original sintetizada no código** (drone Ré/Lá, acordes Dm–B♭–F–C, vento, pulso grave), ducking sob a voz, SFX gerados (whoosh nos cortes, tiques do contador, impacto, chiado da porta). Nada de áudio do jogo. −15 LUFS, pico −1,4 dBTP.
6. **Render na VPS** (`TMPDIR=$HOME/cache/tmp`): 63 s (en) e 72 s (es).

## Tempo e custo
| Item | US$ |
|---|---|
| Imagens: Codex, 13 imagens (cota do Plus; janela em 65/~200) | 0 |
| Voz Fish s2.1-pro: en 329 bytes + es 363 bytes | 0,01 |
| Profundidade, recorte, render (VPS) | 0 |
| Image-to-video (Kling): não usado | 0 |
| **Total** | **≈ 0,01** (teto 3) |

Tempo de relógio: ~20 min, da leitura do brief ao mp4 (imagens ~4 min; o resto foi montagem e conferência).

## Direitos (o que o relatório pediu)
Arte toda gerada por nós; nenhum quadro, arte, layout, trilha ou cinematic do jogo nem do vídeo de referência. O traço não é o chibi do Born in Lore nem o vetor do Story of X. Aviso "FAN-MADE · NOT AFFILIATED WITH MICROSOFT OR 343" no canto. **Atenção:** o capacete saiu muito parecido com o Mark VI original (é o que torna o personagem reconhecível). Para o canal, a regra deve ser "silhueta e cores, sem copiar o desenho dos painéis"; Microsoft é a editora certa para começar (Game Content Usage Rules).

## O que escalaria para 12 min
- **Biblioteca de personagem por vídeo:** 3–5 personagens × 6–8 poses (andar A/B, apontar, braços cruzados, de costas, piscada, susto) ≈ 30–40 imagens, reaproveitadas no vídeo todo. Mais ~30 cenários vazios e ~20 objetos/cartões. **≈ 90–110 imagens Codex por vídeo** (a noite já usa ~200 para Dossier + História: o canal novo teria de entrar em outra noite ou numa janela de dia).
- **Peças a construir (1 job de desenvolvimento):** componente `Rig` genérico (pose por palavra, andar de A até B, piscada automática, virar a cabeça), storyboard com `chao_y` e "vagas" por cenário, recorte automático de todas as poses, parallax nos planos marcados (já existe), contador/placar como componente fixo do canal.
- **Ritmo:** ~12 planos/min (como o Story of X) = ~145 planos, mas com ~60% sendo os mesmos cenários com outra pose ou outro enquadramento.
- **Custo direto por vídeo de 12 min:** imagens US$ 0 (Codex; se cair no pago, Gemini/fal ~US$ 4–5), voz en ~US$ 0,20 (+0,20 por faixa de áudio em es), render Runpod ~US$ 0,10–0,20. **Total ≈ US$ 0,30–0,60** com Codex (≈ US$ 5 sem). Claude na cota do Max (e1 Opus + e2 Sonnet), como os outros canais.
- **Riscos:** o ciclo de caminhada de 2 poses é duro (lê como "animação limitada", igual aos concorrentes, mas não é fluido); ação (tiro, luta) precisaria de 3–4 poses ou de 1–2 planos de i2v por vídeo (Kling ~US$ 0,35 por 5 s).

## O que o Rodrigo decide olhando
1. O rig convence como "personagem se mexendo" (Halsey andando e apontando, John virando a cabeça, clone abrindo os olhos, porta)?
2. O traço é próprio o bastante?
3. en ou es soa melhor?
