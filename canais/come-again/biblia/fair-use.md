# Política de vídeo real, fair use e créditos: Come Again?

Regra do Rodrigo de 29/11/2026 (RELATORIO §12), aplicada e medida na amostra B2 (`amostra-2min/FAIR-USE.md`, `licencas.md` §B2, `QA.md` §B2). Vale para todo vídeo do canal.

## Ordem de preferência do material
1. **Liberado primeiro:** CPSC no YouTube com licença **CC BY** (canal oficial "U.S. Consumer Product Safety Commission"; crédito obrigatório), NARA, domínio público (obra federal 17 U.S.C. §105 sem produtora contratada creditada), Prelinger/Internet Archive PD. Documentos: Federal Register, Congressional Record, relatórios CPSC/FDA.
2. **Terceiros (fair use)** só quando faltar liberado para aquele ponto: comerciais antigos, telejornal de arquivo de acervo universitário/museu.

## Regras para trecho de terceiro (todas, sempre)
- **≤ 5 s cada** (B2: maior 3,5 s).
- **Sem áudio original** (recorte sem faixa de áudio; o `Midia` do Remotion já usa `muted`).
- **Dentro de moldura**: desde 08/12/2026 a moldura fina do `VideoCheio` com `"moldura": true` (86% da tela; pedido do Rodrigo: "os vídeos ficam num tamanho muito pequeno"); `TVRetro`/`Polaroid` só como exceção. Nunca em tela cheia **sem** moldura (isso é só para material liberado).
- **Narração por cima**, comentando o que aparece (transformação + crítica/comentário).
- **Total de terceiros ≤ 15–20% da duração** do vídeo, **medido** (B2: 7,2%). Meta de vídeo real (liberado + terceiro): um trecho a cada ~10–15 s.
- Evitar acervos com Content ID ativo: **BBC, AP, Getty, British Pathé, Reuters** (B2: BBC 1971 e AP 1971 evitados).

## Nunca (em nenhum material)
Criança vítima ou família, ferimento/sangue, astro ou celebridade, música de terceiros, logo de marca como assinatura do vídeo. Marca real em quadro só quando é **o produto do caso** num material oficial e por poucos segundos (B2: caixa original do lawn dart na cartela da CPSC, 1,5 s e 3,1 s).

## Crédito
- **Na tela:** "Source: dono, ano" com o componente `Cred` (tarja escura, 25 px, filete amarelo, canto inferior direito), do 1º ao último quadro do trecho. Material moderno ilustrando fato antigo leva o **ano real** do material (ex.: "U.S. CPSC, 2018 (CC BY)").
- **Na descrição:** bloco "SOURCES & FOOTAGE CREDITS" com título, dono, ano, licença e link de cada trecho + documentos; modelo literal em `amostra-2min/entrega/descricao-fontes-B2.txt` (inclui as frases "Third-party clips are short excerpts used without their original audio, for commentary and criticism (fair use)." e o aviso da CPSC "archival footage may not reflect the current views of CPSC staff or the Commission.").

## Registro e medição (por vídeo)
- `licencas.md` do vídeo: plano, arquivo, o que mostra, in–out do original, link, dono/ano, tipo (liberado/terceiro), crédito em tela, data da consulta da licença.
- Medição automática (modelo `../remotion/gabarito-b2/tools/b2.py` → `*_medicao.json`): segundos e % de terceiros e de liberado, maior trecho, intervalos entre trechos. Resumo em `FAIR-USE.md` do vídeo; o QA reprova se passar de 20% ou houver trecho de terceiro > 5 s ou sem crédito.
- Download via WARP (`socks5://127.0.0.1:40000`); brutos fora do git; `.info.json` guardado com o bruto. O cpsc.gov bloqueia a VPS (também pelo WARP): use o canal da CPSC no YouTube.

## Antes de publicar (Rodrigo)
Subir **privado** e conferir **"Verificações"** (Content ID). Reivindicação num trecho → trocar o trecho e re-renderizar antes de abrir.
