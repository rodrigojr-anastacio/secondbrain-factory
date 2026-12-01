# QA · dossie-es/020-mafia-rusa · 30/11/2026 · APROVADO
- Specs: 1920×1080, 30 fps, H.264 + AAC, 13:47,7, -15,2 LUFS, pico -3,3 dBFS, 0 telas pretas, 0 silêncios > 1,5 s. Quadros 24830 = esperado; SSIM Runpod × VPS mín. 0,993 (14 blocos, 0 refeitos).
- 6b `SIMILARIDADE.md` 4/100 (< 30); 6c `CRIVO-ANGULO.md` APROVADO (r1); roteiro não mudou na etapa 2 (detector não repetido).
- **Promessa paga (legendas.srt):** tribunal de Moscou, nota "hermano" e peritaje das tatuagens em 0:00–0:14 (Ozmanov, "Once años de cárcel" 0:12,8); frase-âncora "Esta es TODA la historia de la mafia rusa: …" em **0:21,4**; Gulag/Solovki no exp. 1 (0:31,8), Espanha nos exp. 11–12 (9:59–12:04), tribunal de volta no cierre (12:53).
- Thumbs A/B/C = T1/T2/T3, 3 padrões (objeto-simbolo, antes-depois, cena-acao), cada uma o seu conceito do crivo r3 (B: ushanka com estrela vermelha × paletó branco no iate, "1948 → 2008"; C: jaula de vidro, águia + bandeira, rótulo no vidro).
- CTA de inscrição: `inscricao.py qa` APROVADO (N045 em 8:04,8 = 58,6%, 161 s da HQ, Whisper 100%). CTA da HQ 5:07–5:23.
- Voz: média 96,9%; 12 blocos < 93% só por nomes próprios e "del hampa" (elisão); sem tag falada; não regerados.
- Pré-QA (119 stills): bloqueante 0; achado real: placa de capítulo e `Thumbnail.jsx` herdavam "MAFIA ITALIANA Nº 019" do 019 → corrigido em `Video.jsx`; mapas refeitos (`labels.jsx`: URSS, Espanha, Europa do Leste) e conferidos em still.
- Ressalva: 15 cortes por detector de cena no 1º minuto (< ~21; storyboard tem 24), igual ao 018/019 (imagens de paleta parecida).
- Capítulos do `youtube.txt` conferidos na `legendas.srt` (±1 s).
