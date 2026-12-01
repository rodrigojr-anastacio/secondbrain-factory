# ETAPA1 · dossie-es/020-mafia-rusa · id 71 · 30/11/2026

Etapa 1 (Opus) completa: pesquisa → ângulo → embalagem + crivo (r3) → roteiro → checagem de fatos + revisão nativa → detector + crivo de ângulo (r1) → storyboard. Custo pago: **US$ 0** (pesquisa via yt-dlp/WARP; Data API ~250 unidades, `search.list` 0).

## Pesquisa e ângulo
- Manada: 17 transcrições (`ref/`, fora do git), resumo e matriz em `pesquisa/MANADA-RESUMO.md`. Clones do molde: Era Span "Toda la historia de la Bratva en 14 minutos" (es) e Animated Documentary (en).
- Fatos próprios: `pesquisa/FATOS-A.md` (vory até 1991: Varese 1998/GARF, Likhachev, Shalámov, Glonti 2004, Alonso 2014), `FATOS-B.md` (Espanha, EUA, AL, Tesouro, lei de 2019), `FATOS-C.md` (Ozmanov, Komissarov, Ruano), `FATOS-D.md` (Casso, Fainberg, Kalashov, Petrov, cable, Shalámov original, Baldaev).
- **Ângulo escolhido:** "una ley que ellos nunca quisieron poner en un papel" (vivia na palavra e na pele) × os papéis do Estado (decreto 1947, ordem 1950, circular 1985, sumários espanhóis, Tesouro 2017, lei de 2019), com fio hispânico em 5 expedientes. O hook da pauta (dicionário de tatuagens, "estrelas nos joelhos") era consenso da manada: a tatuagem entrou como **prova num tribunal real** (Ozmanov, 2020).

## Embalagem (crivo r3 APROVADO; `CRIVO.md`, `embalagem/crivo-r1..r3.md`)
- r1 1/3: Thumb B (dois lugares sem foco, 4 textos), T3 ("llega a juicio por sus tatuajes" = tatuagens como causa) e Thumb C (Rússia ilegível) reprovados.
- r2 2/3: só a Thumb B (cabide sem ícone russo; paletó branco sobre fundo branco).
- r3 3/3: B com ushanka de estrela vermelha + telogreika × paletó branco contra o casco escuro.
- Registrado em `youtube.embalagem_variantes` (objeto-simbolo / antes-depois / cena-acao). `youtube.videos.titulo` = T1.

## Roteiro
- **1.912 palavras, 74 blocos, hook + 13 expedientes + cierre, ~13:31 estimados (WPS 2,38; ~13:48 com o CTA da HQ).** Hook 34,9 s (N001–N004).
- Expedientes: 1 El Teatro (Solovki 1928) · 2 El Decreto (1947) · 3 La Fila (Vanino 1948) · 4 La Orden (Serov 1950, Obra 508) · 5 El Balde (Ruano em Járkov) · 6 La Carta (Bulátov 1955) · 7 El Velorio (Tiflis 1979) · 8 La Circular (MVD 324, 1985) · 9 El Galón (Casso no Senado, 1996) · 10 El Submarino (Hialeah/Cali) · 11 La Fiesta (Alicante 2003, Avispa) · 12 El Icono (Troika 2008, Grinda) · 13 La Ley (Tesouro 2017, lei de 2019) · Cierre La Piel (Ozmanov, Baldáiev).
- **Promessa paga:** tribunal de Moscou 2020 + tatuagens como prova no hook (N001–N003, 0:00–0:22); frase-âncora no N004 (0:22–0:35); "nacieron en el Gulag" no exp. 1 (0:35–1:28) e exp. 2–6 (até ~6:12); a URSS nos exp. 7–8 (6:12–8:01); a justiça espanhola nos exp. 11–12 (9:42–11:46, Kalashov condenado **e** 17 absolvidos); T3 no hook e no cierre (12:34–13:30); tatuagem como identificação/prova em N002, N017 (Vanino), N069, N071–N073.
- Frase-âncora ajustada na checagem de fatos: "…Y de una ley que ellos nunca quisieron poner en un papel" (a versão "nunca estuvo escrita en un papel" contradizia o ofício de 1955 e os bilhetes de Krasnoyarsk). `EMBALAGEM.md` atualizado.
- **CTA de inscrição:** N045, fim do exp. 8, ~59,3% (`inscricao.py roteiro` → **APROVADO**; HQ antes de N030 em ~5:29, distância 161 s). Saída:
  ```
  CTA de inscrição · duração estimada 13:47.7 (CTA da HQ ATIVO antes de N030 em ~5:29.5)
    frase: {"bloco": "N045", "capitulo": "8. La Circular", "ini_est": "8:10.6", "pct_est": 59.3, "dist_hq_est_s": 161.2}
    APROVADO
  ```
- **Checagem de fatos** (`pesquisa/REVISAO.md`, Sonnet independente): ~25 correções aplicadas; padrões: "jaula de vidrio" sem fonte para esse julgamento (saiu da narração), art. 210.1 resumido com cuidado, "rey de los urkas **de Solovki**", "carnicería consentida" era "todas las mañanas" num campo **a centenas de km** de Magadán (não "cada noche", não "tránsito de Magadán"), Krasnoyarsk é **antes** da carta de 1955 (cronologia por transição), Casso falou de empresários russos da gasolina de **Brooklyn** (não "ladrones de Brighton Beach"), Porky's em Hialeah (não "cerca del aeropuerto"), Petrov voltou da 1ª viagem e sumiu na 2ª (dito só "se fue con permiso y no volvió") e **nunca foi julgado**, absolvição = não se provou que sabiam da origem do dinheiro, "más rango preso fuera de Rusia" é do **redator do cable**, Grinda "en la práctica, estados mafiosos" (resumo do diplomata), "por primera vez" retirado (N069), "noventa años sin papel" reescrito ("Durante décadas… Ninguna ley del Estado castigaba ser un ladrón en ley. Hasta 2019").
- **Revisão nativa** (`pesquisa/REVISAO-NATIVA.md`, nota 7,5): "barreño" → "balde" (título "El Balde"), "perras" → "suki: en ruso, perras", "blanqueo" → "lavado de dinero", "bloqueadas" → "congeladas", "parte" → "informe", "Georgia, en el Cáucaso", "Funeral" → "Velorio", "tira" → "agarra la oreja", "Uno de abril" → "Primero de abril", "empresas de papel" → "fantasma", Komissárov → **Komisárov**, Lermontov → **Lérmontov**, Kaláshov → **Kalashov** (aguda), "sobrino nieto" → "nieto de un hermano", URSS → "la Unión Soviética" na fala.
- **Detector de cópia:** **4/100** (máx. DaJDIyl8224: cobertura 4%; os trechos são a lei de 2019 e a Espanha ditos com palavras nossas).
- **Crivo de ângulo:** **APROVADO na r1** (`CRIVO-ANGULO.md`): 15 de 21 anedotas próprias (71%; meta 50%); 11–12 de 13 expedientes com cena fora da manada. Ressalva aplicada: a cauda Troika → Tesouro → lei lembra o DaJ; cortei "ver a su madre enferma" e mantive aberturas nossas (o ícone, o cable de Grinda, Tesouro 2017, Ozmanov).

### Checklist da bíblia (`biblia/roteiro.md`)
- [x] Hook ≤ 35 s com anedota própria (tribunal de Moscou 2020, ausente das 17 transcrições), desfecho seco ("Nueve, por un delito nuevo") e "Esta es TODA la historia de la mafia rusa".
- [x] 13 expedientes de 45–75 s, cada um cena/objeto datado, título falado; o fim de cada um puxa o próximo.
- [x] Anedota paga (exp. 13 + cierre volta ao tribunal; Kalashov ↔ Ozmanov); cierre "La Piel" + aforismo + pergunta.
- [x] Toda acusação atribuída (Fiscalía, ProPublica, cable, Tesouro, "según Shalámov", "relatos nunca probados"); desfecho judicial dito (Kalashov condenado; Troika absolvida; Petrov nunca julgado).
- [x] Ângulo hispânico/AL presente (Ruano, Cali, Alicante, Mallorca, Grinda) — 5 expedientes.
- [x] Revisão nativa feita; nenhuma palavra em português.
- [x] CTA de inscrição: frase fixa, N045, 59,3%, `inscricao.py roteiro` APROVADO, nenhum CTA antigo.
- [x] Ângulo próprio: SIMILARIDADE 4 < 30, CRIVO-ANGULO APROVADO, ≥ 50% fora da manada (lista no `SOURCES.md`).

## Storyboard
- **272 planos, 195 imagens novas + 4 bases de thumb (`cenas.json`, 199 ids)**, média 2,98 s/plano, 24 cortes no 1º minuto, reuso 28,3% total e **37,0% depois de 3:00** (0% antes), 32 rótulos, **0 avisos**. Custo previsto das imagens: US$ 0 (Codex); fallback Gemini só em falha pontual.
- Mapas com pinos no código: `ussr_map` (Solovki, Moscú, Járkov, Krasnoyarsk, Vanino, Kolimá), `spain_map` (Madrid, Alicante, Mallorca/Calviá, Marbella), `east_map` (Moscú, Minsk, Grozni).
- Violência só sugerida: Vanino de longe (faca como objeto), Obra 508 vista da torre, velório com caixão fechado (a mão chega à borda do caixão).
- Rostos genéricos (sem "resembling"): Ozmanov (pessoa privada, rosto na sombra), Komisárov, o "Rey", Ruano, Bulátov, o jefe de Rostov, Baldáiev. Reais com "resembling": Lijachov, Shalámov, Serov, Varese, Stalin (retrato), Casso, Ivankov, Fainberg, Kalashov, Petrov, Grinda, Putin (N068, assinando papel em branco).
- `tambov_city` trocado por `stpete_canal` (a organização de Tambov operava em São Petersburgo).

## Pendências (nenhuma bloqueante)
- O tribunal do hook/cierre é desenhado com **jaula de vidro** (padrão dos tribunais russos e Thumb C aprovada), mas não há fonte de que Ozmanov ouviu a sentença numa jaula: a narração não afirma isso; tratar a imagem como ilustração genérica.
- Pré-QA visual: conferir letras inventadas em `secret_folder`, fachada do Porky's, casco do submarino (sem número), documentos/cable/lista; a ushanka da thumb-B (estrela vermelha ok, sem texto).
- Voz (Fish): respellings sugeridos pela revisão nativa só no `blocos-voz.json` se a 1ª amostra ler mal: "Lucchese" → "Luquesi", "Porky's" → "Pórkis", "Solovetski" → "Solovétski", "blanóis"; "URSS" só aparece no cartão "URSS, 1955" (na fala é "la Unión Soviética").
- Data exata da sentença de Ozmanov (07 × 08/10/2020): narrado só "octubre de dos mil veinte".
