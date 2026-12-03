# Auditoria dos planos de satélite, mapa e raster · Em Relevo 009 (03/12/2026)

Pedido do Rodrigo (03/12): o satélite do gancho (Boa Vista) "tá bem ruim" (print em `print-rodrigo-boa-vista.webp`); revisar todos os planos parecidos.
Contact sheet com 1 quadro por plano raster, tirado do render de 02/12 no zoom máximo de cada cena: `contact-sheet-auditoria.jpg` (quadros em `antes/`). Antes × depois dos planos trocados: `antes-depois.jpg` (quadros novos em `depois/`).

**Escala efetiva** = pixels de saída 1080p por pixel nativo do dado, no zoom máximo do Ken Burns ou da câmera (cobertura `object-fit: cover` × zoom × ampliação que o arquivo já tinha sobre o dado). Reprova se > 1,3×.
Reprova também: nuvem/sombra sobre o assunto, máscara ou overlay serrilhado, borda de tile, faixa sem dado, cor lavada, ponto principal ilegível em 1 s.

## Resultado
- **43 planos raster** auditados: 31 cenas do mapa-base (`br.jpg`, com focos/IMERG por cima), 8 fotos/satélites em tela cheia, 1 tela dividida, 2 cenas do Pacífico, 1 inserto.
- **20 reprovados, 20 corrigidos.** Nenhuma narração, roteiro ou duração mudou (cues: mesmos tempos; só zoom, rótulo e imagem).

| # | bloco · tempo | arquivo (antes) | escala antes | problemas | correção | escala depois |
|---|---|---|---|---|---|---|
| 1 | b01 gancho · 0:00–0:12 | `rio-nov.jpg` NASA HLS 30 m (recorte de ~10 km em 1.920 px) | **7,5×** | pixelado, máscara OPERA ciano chapada e serrilhada, nuvens e sombras no quadro, rótulo com 26/11 (cena era de 25/11) | Sentinel-2 L2A 10 m de **25/11/2026** (S2C_20NQJ_20261125), cor natural com realce leve; recorte de 20 × 11 km sem nuvem sobre o rio (bancos de areia à mostra); Ken Burns 1,02→1,20; rótulo **"RIO BRANCO · BOA VISTA (RR) · SATÉLITE 25 NOV 2026 · SENTINEL-2"** | 1,15× |
| 2 | b25 · 5:33–5:51 | `rio-jun.jpg` × `rio-nov.jpg` (HLS + máscara) | **6,2×** | idem + máscara ciano nos dois lados | antes/depois com cortina (já era a peça): Sentinel-2 de **18/06/2026** (cheia, rio largo e marrom, sem nuvem sobre o rio) × **25/11/2026**, mesmo recorte e mesmo estiramento; rótulo "SENTINEL-2 · 18 JUN × 25 NOV 2026" (a fala diz "junho" e "novembro") | 1,02× |
| 3 | b27 · 6:08–6:10 | `rio-nov.jpg` | **6,4×** | idem gancho | mesma cena de 25/11 | 1,06× |
| 4 | b39 inserto · 9:29 | `hls-nov.jpg` (520 px) | **1,56×** | HLS ampliado | `s2-nov-inset.jpg` (recorte Sentinel-2 de 25/11 nos bancos de areia) | 0,52× |
| 5 | b17 · 4:03–4:06 | `modis-pa.jpg` 1.600 px (MODIS, origem sem bbox) | **1,92×** do arquivo | ampliado para esconder a cunha preta da faixa | MODIS Aqua 24/11/2026 pedido ao GIBS na resolução nativa (250 m ≈ 444 px/grau), foz do Amazonas e Marajó, sem cunha; zoom 1,00→1,12 | 0,74× |
| 6 | b28 foto · 6:29–6:33 | `lavrado.jpg` 1.600 × 719 em tela cheia | **1,65×** | foto pequena esticada | foto a 1.600 px (sem ampliar) sobre fundo desfocado da própria foto (`lavrado-bg.jpg`) | 1,06× |
| 7 | b32 · 7:10–7:21 | `s2-wide.jpg` 5.200 px (Sentinel-2 P. Markuse, fonte 9.930 px) | **1,31×** do arquivo | fim do zoom 3,4× acima do limite | `s2-wide.jpg` regerado com 7.600 px da mesma fonte, mesmo enquadramento | 0,90× (0,69× da fonte) |
| 8–14 | b02 (0:12, z 1,5), b21 (4:58 e 5:01, z 1,5), b23 (5:13, z 1,35), b28 (6:19–6:29, z 1,9), b29 (6:34, z 1,45), b34 (7:40–7:59, z 1,5) | `br.jpg` 120 px/grau (GIBS Blue Marble com relevo) | **1,35–1,9×** | mapa borrado nos zooms de Roraima e Amapá | camada de detalhe `br-n.jpg`: mesma camada GIBS (BlueMarble_ShadedRelief_Bathymetry) a 240 px/grau (nativo ~500 m) em lon −67…−45, lat 6…−4,5, por cima do `br.jpg`, mesmo filtro, média de cor igualada (diferença medida 0,4/255; sem emenda visível no zoom 0,5) | ≤ 0,95× (≤ 1,03× do nativo) |
| 15–20 | b03 (0:41), b13 (3:01), b35 (7:59), b36 (8:13), b37 (8:33), b39 (9:09) | `imerg-NORTE.png`, `imerg-AM.png` (NASA GPM IMERG, células de 0,1°) | dado de 0,1° (n/a) | células em escada: overlay serrilhado com cara de erro | suavização gaussiana em alfa pré-multiplicado (σ ≈ 0,45 célula; equivale a interpolar o dado), originais guardados em `dados/nasa/imerg-*-orig.png`; o número da fala não muda | — |

## Aprovados (sem mudança)
- 18 cenas do mapa-base com zoom ≤ 1,3× e sem IMERG (b04, b05, b07, b08, b10, b11, b12, b14, b16, b17 ×2, b19, b20, b22, b30 com 1,30×, b38, b40, b41).
- b09/b13 Pacífico (`pac_anom.jpg`, 20 px/grau, zoom ≤ 1,05×).
- b18 MODIS de 12/10 (NASA Earth Observatory 2.400 px: 1,0×; nuvens e fumaça são o assunto).
- b21 foto do Marco Zero (3.840 px: 0,56×).
- b31 Landsat 9 NASA EO de 23/02/2024 (2.400 px: 1,0×; cor falsa já dita no rótulo).

## Observações
- Novembro em Boa Vista teve nuvem em todas as passagens do Sentinel-2 (05, 10, 15, 17, 20, 25, 27 e 30/11; SCL no recorte: 14% a 100%). A de 25/11 tem o rio limpo; sobram nuvens pequenas nas bordas do quadro, fora do leito. Junho: 18/06 é a única com o rio sem nuvem (03, 08, 10, 13, 20, 23, 28 e 30/06 com 40–100%).
- A Thumb B (rio jun × nov com máscara OPERA, HLS) não fazia parte do pedido e ficou como estava.
- Ferramentas: `tools/s2_busca.py` (nuvem/sombra no recorte pelo SCL), `tools/s2_recorte.py` (cor natural B04/B03/B02, 10 m, Earth Search AWS), `tools/gera_ajuste.py` (todos os rasters novos), `tools/render_ajuste.sh`. Python isolado em `~/cache/tmp/venv-s2` (rasterio, scipy).
