# QA · lotr-fr/002-radagast · 04/12/2026

**Resultado: aprovado para entrega** (sem bloqueante; ressalvas no fim).

| Critério | Medido |
|---|---|
| Duração / formato | 11:46,4 · 1920×1080 · 30 fps · H.264 + AAC (21.191 quadros; N do título = 12 min) |
| Loudness | −15,0 LUFS integrado, pico −1,0 dBFS, LRA 3,8 LU |
| Tela preta | só o fade final intencional (705,8–706,4 s); 0 no corpo |
| Silêncio > 1,5 s | 0 |
| Voz × roteiro (Whisper small, por bloco) | 68/68 blocos, nenhuma frase faltando nem tag falada; abaixo de 93% só por nome próprio mal grafado pelo Whisper (Manwë→"manouet", Yavanna, Saroumane, 3018→"3018") — `qa/whisper_blocos.json` |
| Render | Runpod, 3 partes, SSIM 480p mín. 0,972, 0 bloco refeito, 0 Pod ligado (API: Pods 0, volumes 0) |
| Pré-QA visual | 91 quadros, bloqueante 0 (`PREQA-visual.md`); altos tratados: legenda sobre moldura (moldura dos HUDs encurtada), rótulos de mapa sob a placa (view e posições mudadas), linha GANDALF vazia (removida: a narração só cobre 3 linhas); falso positivo: "Barad-dûr do filme" em I037 (lore check o aprovou, nota 7) |
| Lore | `LORE-IMAGENS.md`: 51 de 53 passam; I004 (nota 5) e I046 (nota 6) aceitas com ressalva (plano aberto; detalhe do topo de Orthanc/chapéu de Gandalf pequenos) |
| Thumbs | A/B/C, 1280×720, < 300 KB; 3 padrões distintos; lore das bases: passa (A após 3 rodadas) |

## Promessa paga (timestamps conferidos na `out/legendas.srt`)
- « Radagast le Brun a échoué » 0:00 · « Radagast servait deux maîtres » 0:09 · « c'est à son appel que l'Aigle est venu sauver Gandalf… pas un hasard » 0:14 · « un pacte, conclu avant le premier lever du Soleil » 0:19 (hook paga até 0:20).
- T2: « Selon la règle de Manwë… Radagast a échoué » 0:57 · T1: « Choisi par Yavanna » ~1:30 e « la vraie mission de Radagast » 2:04.
- T3: resgate/chamado 7:45–8:01 (« des nouvelles, pas des fardeaux » 8:01) · payoff « le serviteur de Yavanna appelle, le serviteur de Manwë est sauvé » 8:40 · veredito nas duas colunas 9:07 em diante · « Voilà l'ironie » 10:23.
- Tempos reais diferem ~±15 s dos estimados a 155 ppm (ppm real 156 com pausas).

## Ressalvas
- Legendas.srt têm tempo proporcional por bloco (não por palavra); erro típico < 0,5 s.
- Cartões de citação ficam 3,3–11 s (os curtos, P020 e P011, saem de blocos curtos; digitação acelera).
- Conferir no Lauzon as formas francesas dos cartões ("trad. libre" mantido).
