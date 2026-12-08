# Levantamento de material real: 003-christmas-toys (08/12/2026)

Fontes: canal oficial da CPSC no YouTube (CC BY conferido no `.info.json` de cada vídeo), Internet Archive (Prelinger, AEC, NARA, Universal Newsreel), govinfo (PL 110-314, audiências do Congresso, Federal Register 1977), comunicados da CPSC pelo Wayback (cpsc.gov bloqueia a VPS), Wikimedia Commons. Custo: US$ 0.
Detalhe por recorte em `midia/clips.json` e `licencas.md`; documentos em `midia/DOCS.md` + `midia/docs_pos.json`. Grade de conferência: `midia/qa_clips/_grade.jpg`. Scripts: `tools/cortar_clips.py`, `tools/docs.py`, `tools/relatorios_midia.py`.

## Por item

| item | recortes liberado | recortes terceiro (s) | docs + fotos | falta (stills do Codex) |
|---|---|---|---|---|
| 1 Gilbert U-238 (1950) | 24 (A Is for Atom, Atomic Blast 1946, Bikini AEC 1949, Oak Ridge NARA 1947, Controlling Atomic Energy, laboratório de química) | 6 (17.9 s, kit no WWII Museum) | 4 fotos do kit (Commons) | manual/catálogo 1950–51, criança com o kit, contador Geiger em casa |
| 2 Cabbage Patch 1983 | 0 | 8 (23.4 s: telejornal 1983 + anúncio Coleco) | 0 | jornal de 1983, fila/tumulto na loja (o vídeo é terceiro) |
| 3 Snacktime CPK (1996–97) | 1 (Ann Brown, CPSC) | 3 (7.5 s, anúncio) | 2 (CPSC 97-055) | boneca comendo cabelo (ilustrativo, sem criança real) |
| 4 Tickle Me Elmo 1996 | 1 (loja Times Square, 2009) | 8 (21.9 s: anúncio Tyco + WTOL 1996) | 0 | documento/jornal 1996, revenda por preço alto |
| 5 Furby / NSA (1999) | 1 (cartaz "Protect your country's secrets", Oak Ridge) | 4 (8.5 s: anúncio Tiger + KFMB 1999) | 2 fotos (Furbies 2006, sede da NSA) | memorando da NSA (não achado em fonte livre; Washington Post 1999 é terceiro) |
| 6 Power Wheels 1998 | 1 (newsreel 1945, carrinhos de pedal) | 7 (19.0 s: anúncios 1992/1999 + KFMB) | 2 (CPSC 99-012) | fiação/superaquecimento (ilustrativo) |
| 7 Magnetix (2006) | 3 (CPSC ímãs pequenos 2021 ×2, Stratton) | 3 (8.5 s, anúncio RoseArt 2005) | 3 (CPSC 06-127, 07-164, S.Hrg 110-1184) | raio-X/ímãs no corpo (não usar real; diagrama) |
| 8 Aqua Dots (nov/2007) | 3 (cartela de recall da CPSC, recortada) | 3 (9.0 s, anúncio 2007) | 2 (CPSC 08-074) | molécula GHB/1,4-butanodiol (diagrama) |
| 9 Chumbo 2007 → CPSIA | 17 (portos/contêineres, laboratório CPSC 2011, cartela CPSIA, town hall 2009) | 0 | 10 (CPSC 07-257, 07-270, 42 FR 1977, audiências Senado e Câmara 2007, PL 110-314 capa/600 ppm/100 ppm) | fábrica chinesa/tinta (ilustrativo) |
| geral Natal | 15 (newsreels/filmes PD de Natal, lojas, árvores) | 0 | — | — |
| geral CPSC | 12 (laboratório, testes, sede) | 0 | — | — |
| **total** | **78 (208.4 s)** | **42 (115.7 s)** | **19 docs + 6 fotos = 25** | |

Reservas (Sky Dancers, Teen Talk Barbie, Creepy Crawlers, mísseis de mola 1978 / 16 CFR 1501): não levantadas (tempo); se entrarem, vão de still do Codex + o 16 CFR 1501 no govinfo.

## Terceiro: orçamento
115.7 s disponíveis, todos ≤ 5 s e sem áudio. Teto da bíblia ~150 s (15–20%), meta ≤ 90 s: o storyboard escolhe ~30 dos 42. Sugestão de corte primeiro: duplicatas de anúncio do mesmo item (Elmo, Power Wheels).

## Alertas de licença e conteúdo
- **Content ID provável:** WTOL 11 (Elmo 1996) e KFMB/Tegna (Furby, Power Wheels). `QRVhdrU1joA` (Retropond, CPK 1983): emissora de origem desconhecida.
- **Marca d'água Retropolis** em `rv_cpk83_7`, `rv_cpk83_8` e no Snacktime: recortar ou cobrir.
- **A Is for Atom** é patrocinado pela GE: não usar o fim com o logo. **Controlling Atomic Energy** tem aviso MCMLX (PD não confirmado; marcado como liberado pelo item do IA, usar com parcimônia).
- **Logotipo Toys"R"Us** aparece no town hall 2009 (fundo, não assinatura).
- **Rostos de criança:** comerciais (Furby close de menina em `rv_furby_2`, Elmo, Snacktime, `rv_pw_5`) e meninos no newsreel (`rv_natal_13/14`). Nenhuma criança vítima, nenhum ferimento. Preferir planos sem close.
- **Fotos CC BY-SA 4.0 / CC BY 2.0:** crédito em tela e na descrição (ver `licencas.md`).
- **CPSC ímãs 2021** são Zen/ímãs pequenos, não Magnetix: narrar como "ímãs pequenos", não como o produto.
- Webcams de Ann Brown/Stratton (1280) têm qualidade baixa.
- Baixados e não usados (fora do git, `midia/terceiros/`): WNEP `qR0aVHlXpvM` (CPK 1983, 617 s, não revisado), `h-CnvFwnciI`, `NcNeO37UmkA`, `VXl-qn2-PDY`.
- Descartados: "50 Years in the News" da CPSC (imagens de rede ABC/GMA), Periscope Film, Disney, ABC7/CBS/CBC, clipes 480 px (Furby, Power Wheels, KB Toys/FAO).
