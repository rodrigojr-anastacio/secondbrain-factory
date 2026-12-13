# QA · sensitive-en/002-giving-too-much · 12/12/2026
| item | resultado |
|---|---|
| specs | h264 + aac, 1920×1080, 30 fps, 38.604 quadros = 21:26,8 (1286,8 s) |
| loudness | −16,1 LUFS integrado, LRA 2,7, pico −4,1 dBFS (1º mux deu −14,7; refeito com −1,4 dB) |
| tela preta | só o fade final (21:26,5–21:26,8); 0 silêncios > 1,5 s |
| voz × roteiro | Whisper small bloco a bloco (`tools/qa_voz.py`, `qa/voz_blocos.json`): média 97,7%, mínimo N02 85.2; os 12 blocos < 93% são numerais/anos escritos por extenso ("Eleven forty", "nineteen ninety-seven") e nomes próprios; nenhuma tag falada |
| promessa paga (legendas.srt) | "That isn't healing. It's numb. It's stage three of four." em 0:32,9–0:36,8; "the sensitive one everyone leans on" 0:52; "four stages" 1:06; "That's how it breaks… With a switch going off." 8:43–8:49; "You're fading." 9:01 |
| planos reais | 18 (9 fotos + 9 vídeos, 8,7% do tempo; IA 77,6%, reuso 10,8%, parallax 1,5%, cartelas 1,4%); 1º minuto: vídeo 0:00, vídeo 0:06, foto 0:22; conferidos olhando 3 quadros cada (`planos-reais.md`) |
| pré-QA visual | `qa/PREQA-visual.md`: 51 quadros, bloqueante 0, alto 1 (legenda sobre névoa clara aos 16:02, atenuada pelo degradê do rodapé; mantido), médio 11, baixo 13 (caderno com escrita ilegível aos 19:48 e Mira dessaturada aos 13:58 = intencional, estágio 3) |
| imagens | 134 pelo Codex (0 Gemini); I074 e I126 refeitas (painéis/vinhetas → cena única); M01–M03 recortadas por chroma |
| render | Runpod em 7 partes de 6.000 quadros, SSIM ≥ 0,999 nas provas, nenhum Pod ligado no fim (API: 0 Pods, 0 volumes) |
| pacote | `youtube.txt` com A/B/C, capítulos desde 0:00, hashtags, créditos Pexels/fontes, sem menção a IA na descrição (regex: 0) |
| thumbs | A/B/C 1280×720, 196/197/270 KB, só JFIF (sem metadados de IA) |
