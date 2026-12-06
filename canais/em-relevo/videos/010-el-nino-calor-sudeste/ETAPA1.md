# ETAPA 1 · Em Relevo 010 · Por que o calor do Super El Niño parou antes de São Paulo (05/12/2026)

`youtube.videos` id 77 (status `roteiro`, título = T1). Custo pago da etapa 1: **US$ 0** (yt-dlp via WARP; Data API só leitura, `search.list` 0; NOAA/NASA/Copernicus grátis; detector sem tradução paga; crivos na cota do Max).

## Pesquisa e ângulo
- **A pauta mudou com os dados:** o candidato "a frente fria que não chega" é falso em 2026 (as frentes chegaram e pararam sobre SP/PR/MS; SP teve setembro recorde). Ângulo (`ANGULO.md`): **a linha do calor** — a faixa de chuva do El Niño separa a primavera fresca e chuvosa (SP capital −0,7 °C, Campo Grande −1,6) do lado quente (Goiânia +1,3, Palmas +2,5); em 2023 a faixa ficou no RS e SP teve +3,3; 44 verões ERA5 dão o dobro de dias de calor em El Niño forte, com 1983 (chuvoso, fresco) × 2024 (seco, recorde de calor).
- Manada: 7 vídeos transcritos (Jubilut, Olá Ciência, Fatos Desconhecidos, O POVO, CNN, Metrópoles, Prof. Bruno Barros).
- Dados próprios (`pesquisa/FATOS.md`, `dados/`): NOAA CPC Tmax (set–nov 2026, nov/2026, 2023, 2015), NASA IMERG set–nov/2026, ERA5 de 9 cidades (44 verões, dias ≥ p90), OISST Niño 3.4 (+3,68 °C em 03/12). **Correção:** a série ERA5 tem 44 verões (1981/82–2024/25), não 46 como nos rascunhos (corrigido em BRIEF/ANGULO/EMBALAGEM/FATOS antes do roteiro; não toca título nem thumb).

## Embalagem (crivo r3 aprovado, 3 de 3)
r1 1/3 (A mapa laranja repetia o 009-A/008-B e mostrava o calor entrando no estado de SP; B era o mesmo mapa da A com máscara chapada) → r2 2/3 (A foto de SP na chuva + "FRIO NO EL NIÑO?": "frio" maior que o dado e mesmo herói da B) → r3 3/3 (A = Brasília no dia mais quente do ano, "AQUI, SIM"). Detalhes em `ETAPA1-PRONTA.md` e `EMBALAGEM.md`.

## Roteiro
- `shared/roteiro.py` → `shared/blocos.json`, `SCRIPT.md`/`ROTEIRO.md`: **40 blocos, 1.973 palavras, 10.298 caracteres no TTS, ~11:30 estimados** (hook ~198 pal/min, corpo ~173). Faixa do BRIEF: 1.750–2.000 palavras, ≤ 11.000 caracteres.
- Fio condutor: **a linha no mapa** (a isolinha da Tmax medida e a borda norte da faixa de chuva) — onde parou em 2026, onde estava em 2023 e 2015, e de que lado pode ficar no verão.
- Loops: (1) "no fim eu mostro para qual verão os números apontam, 1983 ou 2024, em São Paulo, Goiânia e Cuiabá" (b04, 0:43 → pago em b38–b39, ~10:15–10:38); (2) "por que justo 1983 foi tão fresco?" (b31 → b32).
- **Detector de cópia: 12/100** (`SIMILARIDADE.md`; maior = nosso 002, 12,5; nossos 008/009 ~4; manada ≤ 0,4).
- **Crivo de ângulo: r1 APROVADO** (`CRIVO-ANGULO.md`; cota 21 de 25 = 84%, meta 40%). Recomendações aplicadas depois do parecer (sem mudar o ângulo; detector seguiu 12/100): b12 amarrado à faixa medida (as frentes lentas como "rastro" no satélite, longe da fala do Jubilut); b01 com fonte INMET para Brasília (F9b: 33,0 °C em 30/08 e 33,6 °C em 31/08, as duas tardes mais quentes do ano até então); b35 com verbo; b40 com abertura nova; SOURCES/ANGULO corrigidos (CNN JSk e Olá Ciência IGg citam o contraste sem número = "parcial").

### Checklist da bíblia (`biblia/roteiro.md`, temporada)
- [x] Hook com lugar + data + número + cena física (Rondonópolis 31/08, 42,3 °C; Brasília; SP setembro recorde) — b01–b02 (0:00–0:28).
- [x] "Você"/consequência até 0:30 (b03, ~0:28: "Se você mora no Centro-Oeste… Se mora em São Paulo…"); uma por capítulo (b20, b22, b26, b40).
- [x] Pergunta do título + loop adiado até ~0:50 (b04, 0:43).
- [x] 1ª peça da resposta com número até 1:30 (b07, 1:29: Goiânia +1,3 × SP −0,7).
- [x] Mecanismo ≤ 75 s amarrado a lugar (b12–b13, ~35 s, faixa sobre SP/PR/MS) + card para o 008.
- [x] Termômetro do Pacífico no 1º capítulo (b09, ~1:58: +3,68 °C em 03/12).
- [x] CTA ponte ~4:00 (b20, ~4:48; um pouco depois por causa do capítulo 2023 × 2026 em degraus).
- [x] Região por região com consequência (SP, Rio, Campo Grande, Goiânia/Brasília/Cuiabá, BH, Palmas/Cuiabá); exceção dita (BH na borda).
- [x] Título fechado só na RESPOSTA (b37, ~9:52 ≈ 86%); sem cardápio, sem "mas antes", sem anunciar o fim.
- [x] Sem alarmismo: previsão com probabilidade e fonte (Painel El Niño nº 6: 79%; "tendência, não certeza"; Grimm como tendência; 2014 = calor sem El Niño).
- [x] Sem "frio" no hook (crivo r2/r3): "o calor da estação não veio", "abaixo do normal", "mais fresca".
- [x] Sem "morte"; sem vítimas; sem TV; sem anunciar próximo vídeo; callback só ao 008 (publicado).
- [x] `ANGULO.md`; `SIMILARIDADE.md` < 30; `CRIVO-ANGULO.md` APROVADO; ≥ 40% fora da manada.

## Storyboard
`shared/storyboard.py` → `shared/storyboard.json`, `shared/cenas.json` (cópias na raiz), `STORYBOARD.md`: 40 blocos, **~204 eventos (~18/min)**, 33 mídias/dados, **zero IA**, custo de imagem US$ 0. Imagem real a cada ≤ 62 s. Assinaturas: a linha (Tmax CPC), a faixa de chuva (IMERG), o termômetro do Pacífico, os dois verões (grade ERA5).

## Pendências (não bloqueiam)
- Fotos a baixar com licença conferida (lista em `STORYBOARD.md`, cada uma com plano B): Rondonópolis, Cuiabá, Goiânia, Palmas, Campo Grande (dez/2026), BH, Rio, SP 13/11/2023, Porto Alegre 2023, enchente de 1983, Cantareira 2014; Painel El Niño nº 6 (PDF).
- IMERG set–nov/2023 com o RS (para o morph 2023 → 2026) e chuva DJF por verão na grade (os números da fala já estão em `dados/era5/`).
- Niño 3.4 do dia da voz; totais finais de set/nov em SP (a fala usa só posições no ranking).
