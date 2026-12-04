# Amostras de voz Fish, rodada 2 · lotr-fr/002-radagast · 04/12/2026

Mesmo hook da rodada 1 (N01–N04, 450 bytes, 87 palavras), **drama-3**, velocidade 1.0, 1 chamada por bloco (`tts_fish.py lotr-fr … --video 75 --bloco`), blocos unidos com 0,45 s de pausa. `canal.yaml` trocado só durante a geração e restaurado (continua Kokoro; `git status` limpo).
Filtros: biblioteca pública do Fish em francês (364 vozes listadas), fora clones de pessoas reais e de personagens de anime/jogo/filme, fora as 3 da rodada 1 e fora as de outros canais (conferido nos `canal.yaml`).
Whisper (small, fr): nenhuma palavra faltando, nenhuma tag falada. As trocas "maîtres→mètres", "textes→texte", "envers qui→enverquis" aparecem em **todas** as vozes (limite do Whisper small com homófonos, não da voz). Exceções anotadas abaixo.
ppm = 87 palavras ÷ duração (com as pausas do hook; no vídeo inteiro tende a ser um pouco maior).
Custo: 7 gerações × US$ 0,0225 = **US$ 0,1575** (6 + 1 troca), lançado em `financas.consumo`, ref 75, modelo drama-3 (o crédito do Fish atualiza com atraso; conferir no painel ~US$ 0,16).

| Arquivo | Voz (Fish) | id | Perfil | Duração | ppm | Prós e contras |
|---|---|---|---|---|---|---|
| `voz-4.mp3` | « Clyde » | `e93fc926cdcb4b0e983509743e07c726` | masculina velha, calma, tom de contador ("storytelling") | 32,5 s | 161 | Pró: o mais perto do "vieux conteur"; ritmo confortável. Contra: Whisper trocou "Radagast servait deux maîtres" como nas outras; sem teste de longa duração, pode soar monótono |
| `voz-5.mp3` | « Voix de documentaire » | `b6efa2e7896645c28589046c576ddb2e` | masculina grave, calma, documentário | 37,4 s | 140 | Pró: tom de documentário francês sem teatro. Contra: a mais lenta (vídeo de 12 min pediria velocidade ~1,1) |
| `voz-6.mp3` | « Lucas Dupont yt » | `13a86cbd38904d96b965282dd32b8113` | masculina jovem, clara, explicativa | 27,1 s | 192 | Pró: a mais próxima do YouTuber de lore; melhor Whisper (97,7%). Contra: a mais rápida, menos "conto antigo"; pode cansar em 12 min |
| `voz-7.mp3` | « Voix Féminine Chaleureuse » | `5efc335186f544808d99ad2ff7b0336d` | feminina calorosa, calma, narração | 33,6 s | 156 | Pró: cálida e humana. Contra: Whisper ouviu "on ouvre" em vez de "on rouvre" (possível "re-" engolido; ouvir o N04); menos grave que o pedido |
| `voz-8.mp3` | « Voix Narratrice Claire » | `0638c82cfa894e8fb71f42487f69e050` | feminina de documentário, clara, profissional | 30,1 s | 174 | Pró: dicção limpa, ritmo médio. Contra: mais "locutora" que contadora; Whisper ouviu "échoué" como "echoué" (sem importância) |
| `voz-9.mp3` | « motivv » (coringa) | `cb16719eac614d8bbc9d7913cc410552` | masculina madura, calma, calorosa, relaxada | 34,4 s | 152 | Pró: a mais conversada e natural na tag; transcrição limpa. Contra: perfil mais "podcast/motivacional" que lore |

**Descartada e trocada:** « Féminine » (`5567200c7d8341738f0892bbacd3be3c`, coringa original): Whisper ouviu "à la pluie" no lugar de "à l'appui" e "on verrit qui". Áudio guardado em `rejeitada-feminine/` (fora do git) por transparência. A troca custou US$ 0,0225.

## Recomendação (2 vozes)
1. **`voz-4` Clyde**: é a que mais cumpre o pedido ("vieux conteur"), ritmo de ~160 ppm que fecha ~12 min sem ajuste de velocidade.
2. **`voz-5` Voz de documentário**: contraponto sóbrio, sem teatro, bom para o tom de "dossiê de Tolkien"; se for a escolhida, usar velocidade ~1,1.
Reserva se quiser algo mais jovem: `voz-6` (Lucas Dupont yt).

Observação honesta: não "ouvi" os áudios; as notas de timbre vêm das tags da biblioteca do Fish + Whisper + duração. **Quem decide é o Rodrigo ao ouvir.** Depois: `canal.yaml` → `voz: {motor: fish, voz: <id>, modelo: drama-3, modo: bloco}` e medir o ppm real para o `PPM` do `roteiro.py`.
