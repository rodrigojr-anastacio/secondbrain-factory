# MANADA-RESUMO (024-outfit-chicago) — FALHA NA COLETA

Data: 2026-12-06. Nenhuma transcrição foi obtida; nenhum arquivo `ref/manada-<ID>.txt` foi gravado. Não há análise de hook, beats, anedotas nem consenso, porque não inventei conteúdo sem o texto.

## Serviços testados via WebFetch (vídeo de teste t4wcmo46lmI, e OhjnzcwXkjk)
| Serviço | Resultado |
|---|---|
| youtubetotranscript.com (com e sem current_language_code) | HTTP 403 |
| youtube-transcript.io/videos/<ID> | devolve só a landing page (transcrição carregada por JS) |
| downsub.com/?url= | só landing page |
| tactiq.io (tools/run/youtube_transcript?yt=) | só landing page, sem texto |
| kome.ai | HTTP 429 |
| youtubetranscript.com/?server_vid2= | só o título |
| notegpt.io | só landing page |
| tubetranscript.com | 404 |
| glasp.co/youtube-summary | só marketing, exige conta |
| Invidious yewtu.be | desafio de navegador; inv.nadeko.net 502 |
| yt.lemnoslife.com | timeout |

Causa provável: todos exigem JavaScript/XHR (ou API key) para carregar a transcrição, e o WebFetch só lê HTML estático.

## Archive in Minutes (WebSearch)
Busca por "Archive in Minutes" + Al Capone / Chicago Outfit: nenhum vídeo ou canal encontrado (a busca só trouxe documentários genéricos). Não confirmado; checar manualmente no YouTube.

## Alternativas sugeridas
- Rodrigo ou outro ambiente com IP livre rodar `yt-dlp --write-auto-subs --skip-download` (ou `tools/transcrever.py`) e colocar os .txt em `ref/`.
- Whisper sobre áudio só é possível com download, que também depende do YouTube (WARP proxy `socks5://127.0.0.1:40000` conforme MAPA; a tarefa proibiu acesso direto).
- API paga de transcrição (ex.: Supadata) com chave em `~/.segredos/`, se o Rodrigo autorizar.
