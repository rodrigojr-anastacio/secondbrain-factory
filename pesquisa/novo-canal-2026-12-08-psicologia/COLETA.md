# Canal novo de psicologia (subnicho) · COLETA · 08/12/2026

Só coleta, sem conclusão (análise é outro job). Custo pago US$ 0 (Data API só `videos`/`channels`/`playlistItems`, ~1,5 mil unidades; navegador Camoufox sem login via WARP; yt-dlp via WARP). Scripts em `scripts/` (reexecutáveis: `termos.py` → `nav.py busca` → `api.py` → `tabelas.py` → `palavras.py` → `thumbs.py` → `home.py`).

## Arquivos
| Arquivo | Conteúdo |
|---|---|
| `subnichos.csv` | 106 buscas (18 subnichos × en, es, pt, fr, de + ru/ar em 8 subnichos): vídeos longos achados, mediana/média/máx de views, nº > 100 mil, nº com VPH > 500, outliers, canais distintos, % do canal dominante, canais pequenos/novos com outlier, mediana de idade dos canais |
| `canais.csv` | 140 canais (os mais frequentes em vídeos longos das buscas): inscritos, idade (1º vídeo), nº de vídeos, posts/semana (90 d), longos 12 m, mediana 12 m, máx, nº e % de outliers, flag `pequeno_novo_com_outlier` (< 50 mil inscritos, ≤ 18 meses, ≥ 1 outlier) |
| `videos.csv` | 26.123 vídeos (achados nas buscas + uploads de 12 m dos 140 canais): views, VPH (`vph_gt_500`), mediana do canal, `x_mediana`, `outlier` (≥ 3× a mediana de 12 m do canal, só longos > 180 s), posição na busca (`termos_busca` = subnicho/idioma#posição) |
| `palavras.csv` | palavras e bigramas dos títulos de outliers × comuns (≥ 3 ocorrências por idioma, ≥ 4 em `todos`; lift com suavização) para todos, en, es, pt, fr, de, ru, ar |
| `thumbs.csv` + `thumbs/mosaico-1..4.jpg` | 48 thumbs de outliers (en 16, es 9, pt 9, fr 7, de 7; ≤ 2 por canal; ≤ 245 KB cada mosaico), texto transcrito **à mão** dos mosaicos e nº de palavras |
| `home-rodadas.md` / `.csv` | 3 rodadas da home + relacionados dos 10 assistidos |
| `visual/` | `NOTAS.md`, `cortes.csv`, `visual/<id>/contact-*.jpg` de 8 vídeos |
| `transcricoes/` | 8 transcrições (legenda automática do YouTube, não Whisper) |
| `docs/politicas.md`, `docs/rpm.md`, `docs/bancos-midia.md` | itens 4, 5 e 6 do brief, com URL, trecho e certeza |
| `bruto/` | busca.json, assistidos.json, home.json, respostas da API, termos.json |

## Números brutos
- **Busca:** filtro "este ano + vídeo" do YouTube (`sp=EgQIBRAB`), ~20 itens por termo, 3 rolagens, `hl/gl` por idioma (en-US, es-MX, pt-BR, fr-FR, de-DE, ru-RU, ar-SA). Os ~20 primeiros por relevância: não é amostra aleatória e a ordem de relevância vem de uma sessão sem login.
- **Por idioma (soma dos subnichos buscados)**: 

| idioma | longos | mediana das medianas de views do top | vídeos > 100 mil | VPH > 500 | outliers | canais peq./novos c/ outlier* |
|---|---|---|---|---|---|---|
| en | 357 | 69 mil | 160 | 38 | 56 | 10 |
| es | 356 | 93 mil | 160 | 11 | 69 | 13 |
| pt | 353 | 67 mil | 138 | 8 | 75 | 11 |
| fr | 353 | 24 mil | 91 | 10 | 74 | 20 |
| de | 353 | 22 mil | 96 | 19 | 63 | 25 |
| ru (8 buscas) | 157 | 35 mil | 64 | 3 | 24 | 1 |
| ar (8 buscas) | 155 | 29 mil | 46 | 5 | 12 | 5 |
\*soma por busca (canal pode repetir entre subnichos). Por canal (`canais.csv`, 140 canais; idioma = o da busca onde mais aparece): en 30 (6 peq./novos), es 23 (4), pt 23 (4), fr 22 (10), de 25 (12), ru 9 (1), ar 8 (3). Mediana de inscritos: en 340 mil, es 299 mil, pt 171 mil, fr 59 mil, de 41 mil, ru 215 mil, ar 56 mil. Posts/semana (mediana, 90 d): 0,9–2,2.
- **Subnichos com maior mediana de views no top** (en): linguagem corporal 436 mil, psicopatas/sociopatas 333 mil, depressão 125 mil, trauma 104 mil; (es) trauma 290 mil, relacionamentos 289 mil, ansiedade 248 mil, linguagem corporal 240 mil; (pt) trauma 275 mil, procrastinação/hábitos 196 mil, ansiedade 163 mil, estoicismo 145 mil; (fr) linguagem corporal 119 mil, relacionamentos 84 mil; (de) psicopatas 286 mil, relacionamentos 173 mil. Tudo em `subnichos.csv`. Grandes veículos (Big Think Clips, LADbible, ARTE, ZDF, BBVA) inflam alguns topos.
- **Outliers:** 2.430 vídeos longos (de 26.123) com ≥ 3× a mediana de 12 m do canal; 801 com VPH > 500. 40 dos 140 canais são pequenos/novos com outlier (en 6, es 4, pt 4, fr 10, de 12, ru 1, ar 3; nomes em `canais.csv`).
- **Títulos dos outliers (achados na busca):** mediana de 11 palavras, 25 min de duração. **"Carl Jung" está em 144 títulos de outliers en**, 41 es, 87 de, 39 fr (gênero "frases/estágio do despertar" em Jung); "psychology of" 79 (lift 2,06, en), "people who" 39 (lift 1,54), "psychologie" em 50 fr, "sinais" 32 pt (lift 1,86). `palavras.csv` tem os demais; **atenção**: nomes próprios de canais (Ana Beatriz, project, roca) aparecem nos títulos e distorcem o lift.
- **Assistidos:** 10 vídeos (mute, ~75 s; tocaram em todos: 74–76 s), 326 relacionados únicos, 209 com termos de psicologia. **Home:** R1 fria veio vazia; R2 (após os 10): 102 itens, 29% psicologia, 10 shorts; R3: 150 itens, 33% psicologia. Canais recorrentes na home e nos relacionados em `home-rodadas.md` (inclui Psychology Insight, Tom Phycology, Koo Psychology, Explorar la Mente del Universo).
- **Thumbs (48 outliers):** 5 sem texto, 19 com 1–3 palavras, 24 com > 3 palavras (rótulos de ícones não contam; ver `thumbs.csv`). Estilos vistos nos mosaicos: ilustração de bonequinho + frase em caixa amarela (en/es/pt), infográficos com 10–12 ícones rotulados ("EVERY SLEEP POSITION", "TRANSTORNOS MENTAIS"), entrevistas/podcasts com rosto + 2–4 palavras (es/pt/fr/de), pintura sombria com texto serifado ("You See Reality").
- **Estilo de edição:** ver `visual/NOTAS.md`. Dos 8 vídeos, só Dinguerie Psychologie (fr, 473 mil) mistura stock real (~40%) + IA (~35%) + texto (~25%); Jung Thoughts (en, 3,1 mi) usa pinturas/arquivo + clipes; os outros são ilustração/IA.
- **RPM, políticas, bancos:** `docs/`.

## Limitações
- **Não houve busca separada por tema de "formato IA + stock"**; só 1 exemplo claro entre os destaques (ver NOTAS). O brief pedia 4–5.
- **Transcrições:** 8 de 10 (YouTube devolveu 429 de legendas em 2 vídeos: ngLEMxVl1fI e UhxZFzeo0bA); legenda automática (erros e sem pontuação), não Whisper (CPU da VPS é lenta).
- **Idioma de cada canal** é o da busca onde mais aparece, não o declarado; alguns canais atendem 2 idiomas (ex.: Mentes Estóicas aparece em pt e es). ru/ar: só 8 buscas cada; o tokenizador de palavras é o mesmo para todos os alfabetos (ru/ar com poucos outliers: lista curta).
- **Outlier** usa a mediana de 12 m **do próprio canal** (só longos > 180 s, até ~300 vídeos por canal); canais com poucos longos têm mediana instável. Vídeos de veículos grandes (ARTE, ZDF, LADbible) entram porque aparecem na busca.
- **Contagem de cortes** por scene-detect (> 0.3) subestima fades; proporções stock × IA × texto são estimativa visual.
- **Texto das thumbs** foi lido pelos mosaicos (sem OCR); `palavras_thumb` exclui rótulos de ícones; 5 thumbs sem texto (rosto/cena).
- **RPM:** sem dado específico de psicologia por idioma (ver `docs/rpm.md`). Content ID dos bancos: não medido. Artgrid, Mixkit (termos), API do Envato e do Adobe: não verificados.
- O filtro de busca "este ano" restringe a 12 m, mas vídeos da aba dos canais cobrem os últimos 12 m também; vídeos > 12 m não entram.
