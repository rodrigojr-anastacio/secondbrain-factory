# QA · lotr-fr/003-gandalf · 13/12/2026

**Resultado: aprovado para entrega** (sem bloqueante; ressalvas no fim).

| Critério | Medido |
|---|---|
| Duração / formato | **24:04,96** (1.444,96 s; 43.349 quadros) · 1920×1080 · 30 fps · H.264 + AAC · 712 MB (meta 20–25 min: ok) |
| Loudness | −15,0 LUFS integrado, pico −0,9 dBFS, LRA 3,9 LU |
| Tela preta | só o fade final intencional (1.444,2–1.444,8 s); 0 no corpo |
| Silêncio > 2,5 s | 0 |
| Voz × roteiro (Whisper small, por bloco) | 126/126 blocos; nenhuma frase faltando, nenhuma tag falada; média 92,0%; os 55 blocos < 93% são nomes próprios e números mal transcritos pelo Whisper (Sauron→"Soron", Saroumane→"Saruman", Utumno→"Tumnot", "2851", "1954"); N061/N119 trocaram uma palavra curta ("il gagne"→"ils gagnent", "cet intendant"→"c'est attendant") — `qa/whisper_blocos.json` |
| Voz Fish | modelo cobrado drama-3 (22.080 bytes × US$ 50/M = US$ 1,104; confere); ppm real 166,2 só fala, ~157,6 com pausas (PPM do roteiro: 156) |
| Render | Runpod, 5 partes (5.000 + 3 × 9.588 + 9.585 quadros), SSIM 480p conferido por bloco, nenhum bloco refeito; API: Pods 0, volumes 0 no fim |
| Pré-QA visual | 169 stills (um por plano), 2 rodadas, bloqueante 0 (`PREQA-visual.md`); altos tratados: subtítulos "deuxième ligne…" (rótulo interno) trocados por "victoire n° 2…", rótulos do mapa Dol Guldur → Mordor sob a placa (nolabels), crédito do mapa movido para a direita, mar do mapa estendido; os demais "altos" são falso positivo (digitação do cartão, vinheta do mapa) ou contraste de legenda sobre espuma |
| Lore das imagens | `imagens/LORE-IMAGENS.md`: **112 de 114 passam** (Haiku, 3 rodadas); 23 refeitas na rodada 2 e 5 na 3; I007 e I078 (Númenor vista do mar) ficam "refaz": o juiz exige o contorno de estrela visto de cima, que uma vista lateral não mostra; aceitas com ressalva (montanha isolada, cidade, frota e onda corretas) |
| Thumbs | A e C, 1280×720, ~230 KB cada, 2 padrões distintos (conflito-xvy × antes-depois); lore das bases: passa (C após a 2ª geração: a 1ª tinha colunatas gregas e cidade tipo Minas Tirith) |

## Promessa paga (timestamps na `out/legendas.srt`, tempo proporcional por bloco)
- A ordem + « envoyé faible » : « Gandalf. Le plus grand des cinq mages… Envoyé faible. Exprès. Avec un ordre : ne jamais opposer sa puissance à celle de Sauron. » 0:00–0:12.
- « Trois fois, la force a vaincu le Mal. Et trois fois, le monde s'est brisé. » 0:13; Númenor, « l'Atlantide de Tolkien » 0:18.
- Citação do Apêndice B (« Il leur était interdit d'opposer… ») 1:29; Utumno 4:13.
- **A razão no texto de Tolkien: « …en désirant réparer les erreurs d'autrefois » 12:41**; « Alors, pour la quatrième fois, les Valar essaient autre chose » 13:20.
- Fecho: « …la quatrième fois » ~23:30 (cap. « Après l'Anneau » 23:32).
- Tempos reais vs. estimados a 156 ppm: o "erreurs d'autrefois" saiu em 12:41 (estimado 12:49–13:30); diferença < 1 min.

## Ressalvas
- `legendas.srt` tem tempo proporcional por bloco (não por palavra): erro típico < 0,5 s.
- Numeração do contêiner: `nb_frames` = 43.346 no mp4 final contra 43.349 pedidos (a duração, 1.444,96 s, confere; é arredondamento do concat).
- Partes 2–5: 3 renders rodaram em paralelo (p4 demorou 15 min só para enviar o bundle a uma 4090 lenta); nenhum Pod sobrou.
