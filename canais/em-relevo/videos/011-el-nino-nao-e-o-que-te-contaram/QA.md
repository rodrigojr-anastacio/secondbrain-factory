# QA · Em Relevo 011 · 09/12/2026
- Render: 7 partes no Runpod (RTX 3090), SSIM das provas ≥ 0,985; 19.447 quadros; `out/video.mp4` 1920×1080 30 fps, 10:48, 312 MB, −15,1 LUFS, pico −1,4 dBFS, 0 telas pretas, 7 cortes no 1º minuto. `entrega/video.mp4` = hardlink.
- Voz: ElevenLabs Fernanda v3, 36 blocos; Whisper × roteiro ponderado 0,956; 1 retake (b17: "o mesmo é uninho"); demais abaixo de 0,95 são grafia/numerais ("Noa", "Elninho", "2 ,73"). Nenhuma tag falada.
- Pré-QA visual (US$ 0,41): 2 bloqueantes e 23 altos; corrigidos: faixas navy no Pacífico (zoom), marcas das réguas animando fora do eixo, fichas sobre réguas, título duplicado, título do doc coberto, borda do mapa. Reconferido por stills. Médios/baixos não tratados um a um.
- 6b SIMILARIDADE 26/100 (< 30; roteiro inalterado). 6c CRIVO-ANGULO aprovado (r2).
- Promessa (EMBALAGEM): paga em 0:09–0:33 na `legendas.srt` (frase-âncora 0:09–0:23; "a própria NOAA diz que este ainda não é o maior" 0:24; 1º "você" 0:27). ONI 2,73 em ~1:22.
- Thumbs: A (conflito-xvy, "QUAL RÉGUA?") e C (mapa-lugar, "E A CHEIA?", gradiente IMERG real e simétrico); B fora (crivo r3). Padrões diferentes. A = T1, C = T3.
## Desvios / pendências
- Fotos de chão de Porto Alegre 2023 e do Amazonas 2026 não achadas com licença: usados recortes do Sentinel-2 (a imagem do Commons traz anotações "flooded area" e nomes de bairros) e o mapa IMERG do AM. Painel El Niño nº 6 e artigos entram como cartões de texto, sem imagem do documento.
- b05: pico de 01/12 (3,80) mantido; OISST vai até 07/12 (3,78). Boletim NOAA de 10/12 sai depois: se mudar 79%/~60%, atualizar b25, b26, b33 (voz) antes de publicar.
- `embalagem_variantes.py registrar` exige A/B/C; os 2 pares seguem gravados por SQL.
- Whisper final do mp4 (`whisper_final.py`) não rodado.
