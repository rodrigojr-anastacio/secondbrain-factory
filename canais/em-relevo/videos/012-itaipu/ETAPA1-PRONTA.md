# ETAPA 1 PRONTA · Em Relevo 012 · E se Itaipu se rompesse? (hipótese) · 19/12/2026

Vídeo `youtube.videos` id **89** (título no banco = T1). Avulso experimental pedido pelo Rodrigo; **não publicar, não agendar**. Custo pago da etapa 1: **US$ 0** (Whisper local, Terrain Tiles, `videos.list`; search.list 0; detector local).

## Ângulo
**Seguir a água no mapa até o fim do cânion**, com a régua da água real como espinha (`ANGULO.md`). Hook do corpo: 15/06/1983, 39.790 m³/s, a maior vazão diária da série da Itaipu e a cheia que molda a única conta pública de ruptura (Levis & Palú, UFPR, 2024). O cânion é medido por nós: 14 perfis do relevo real (`dados/perfis_vale.json`), 135 m abaixo da barragem e 15 m em Posadas–Encarnación, onde ele acaba. Depois disso vem o trecho que ninguém calculou, contado pela cheia real de 1982–83 na Argentina.

## Embalagem (crivo independente, 3 rodadas; segue com 2 pares pela regra da r3)
| par | título | thumb (padrão) | rodada |
|---|---|---|---|
| **A** | O cânion que receberia a água se Itaipu rompesse | `mapa-lugar`: mapa **de cima, plano**, o lago afunilando no fio do cânion, rótulo ITAIPU, "ATÉ ONDE?" (`embalagem/previa-a.jpg`) | aprovado em r1, r2 e r3 |
| **C** | Se a barragem de Itaipu rompesse, para onde iria toda essa água? | `numero-estatistica`: bloco 3D de relevo real cortado, V do cânion com o rio ciano no fundo, o lago no alto, régua "+100 m" (`embalagem/previa-c-r3.jpg`) | aprovado em r3 |
| ~~B~~ | Quanto de Foz do Iguaçu ficaria embaixo d'água se Itaipu rompesse? | `cena-acao` IA (foto de Itaipu + água sobre casas, o teste pedido) | **reprovado** r1, r2 e r3 |

Reprovado antes:
- **r1, Thumb B:** "29 BILHÕES DE m³" copiava a etiqueta da referência, e o lago aparecia sobre a cidade.
- **r1, Thumb C:** "E SE?" repetia o título e a brecha nas comportas era inventada.
- **r2, Thumb B:** Itaipu e Foz no mesmo quadro (geografia falsa), marrom sobre marrom.
- **r2, Thumb C:** o lado "HOJE" já mostrava o vertedouro aberto, "10 MIL ANOS" lia como data e o desenho mostrava galgamento do concreto.
- **r3, Thumb B:** "QUAIS RUAS?" promete uma resolução de rua que o estudo não tem.

Detalhes em `embalagem/crivo-r{1,2,3}.md` e `CRIVO.md`.

Condições do crivo r3 para a etapa 2:
- A fica plana, vista de cima, nunca oblíqua.
- O texto de A e C fica em posições e estilos diferentes.
- O "+100 m" da C é dito como profundidade.
- Na arte final da C, o terreno fica limpo (sem pixel) e o lago lê como lago.

Variantes A e C estão em `youtube.embalagem_variantes`, gravadas por SQL porque `embalagem_variantes.py registrar` exige A, B e C (mesmo caso do 011).

## Promessa e onde é paga
Promessa: se Itaipu se rompesse (hipótese, sem risco anunciado), para onde iria a água? No mapa:
- o cânion de mais de 100 m;
- quanto de Foz, Ciudad del Este e Puerto Iguazú o único estudo público calcula que alagaria;
- onde o cânion acaba;
- o trecho que ninguém calculou.

| obrigação | bloco | tempo est. |
|---|---|---|
| hipótese dita em ≤ 10 s | b01 | 0:00 |
| trailer: "cânion de mais de cem metros", "Foz 338 ha a mais; CDE 469", "é ali que o cânion acaba" | b06, b05, b07 | 0:26–0:42 |
| volta "Vamos do começo." | b08 | ~0:45 |
| pergunta do T3 + "você" + "a resposta está no mapa" + loop | b11–b12 | 1:13–1:23 |
| "10 mil anos" = uma vez a cada dez mil anos, em média | b20 | ~3:10 |
| modo de ruptura como o estudo diz (escolha do cenário; outros modos não avaliados) | b21 | ~3:31 |
| hectares por cidade (Foz 23 → 361, +338 ≈ 3,4 km²; CDE +469; PI +144) | b23–b24 | ~4:16–4:36 |
| cânion medido (135/133/109 m; "+100 m" da Thumb C) | b27–b29 | ~5:18–5:42 |
| onde o cânion acaba (Posadas–Encarnación, ~340 km) | b33–b34 | ~6:32–6:40 |
| loop pago (o trecho que ninguém calculou) + título fechado | b36, b42–b44 | ~7:10, ~8:41–9:15 |

## Roteiro
- **Volume:** `shared/roteiro.py` gera `SCRIPT.md`, `ROTEIRO.md`, `shared/blocos.json` e `SOURCES.md`. São 46 blocos, **1.695 palavras** (trailer 127), 9.202 caracteres de TTS e **~10:05 estimados**.
- **Trailer:** 0:00–0:46, com 7 flashes mapeados a blocos do corpo (tabela no `SCRIPT.md` e no `STORYBOARD.md`).
- **Detector:** `SIMILARIDADE.md`, nota **10/100** (referência `-wqRWnZ8q6A` 10,4; os outros ≤ 1,3).
- **Crivo de ângulo:** **APROVADO na r1** (`CRIVO-ANGULO.md`, `roteiro-crivo/crivo-angulo-r1.md`).
  - Cota própria: 14 de 22 = 64% (meta 40%).
  - Sugestões não obrigatórias:
    - b22: abrir pela comparação "5,6× 1983" antes do 221.149.
    - b39: manter instrumentos e drenos em 1 frase.
- **Segurança:**
  - Sem tempo de chegada.
  - Sem mancha.
  - Sem apontar ponto fraco: o trecho de terra é dito como a escolha do cenário do estudo.
  - Sem detalhe operacional.
  - "Isto não aconteceu" e "sem risco anunciado" no trailer e no corpo.

## Storyboard
`STORYBOARD.md`, `storyboard.json` e `cenas.json` (fonte `shared/storyboard.py`):
- 46 blocos, ~194 eventos (~19/min).
- **Zero IA no corpo.**
- 4 assinaturas: a régua da água, os cortes do cânion, o caminho da água e as colunas por cidade.
- O cenário do estudo só aparece como número, com o selo fixo "HIPÓTESE · ESTUDO UFPR 2024". O único esquema de água (b30) é rotulado "ESQUEMA · SEM COTA".
- Imagem real a cada ≤ 77 s.

## Notas para a etapa 2
- **Voz:** conforme `canal.yaml` e `biblia/voz.md` (ElevenLabs, como no 011), dentro do teto de **US$ 3** no total. Sem recarga.
- **Montagem do trailer:** montar os flashes por último, com os planos reais dos blocos de origem. No QA, conferir na `legendas.srt` o tempo de cada flash (b01–b08), o corte de volta (≤ ~0:50) e os prazos da tabela acima.
- **Fotos:** baixar as fotos do Commons e reconferir a licença de cada arquivo (`pesquisa/MIDIAS-candidatas.md`). Créditos completos na descrição.
  - Foto do vertedouro sempre com o **ano da foto**.
  - O J06 baixado em 19/12 veio como HTML: baixar de novo.
  - Faltam buscar: Posadas–Encarnación, Puerto Iguazú, Landsat 1983 (Itaipu e Corrientes; USGS, domínio público), o PDF do estudo, a nota da Itaipu de 29/09/2026 e o recorte do Chequeado.
- **Vídeo real com licença:** refazer a busca (Commons, Pexels, Pixabay, NASA/USGS) e registrar o resultado. Se houver vídeo, ele entra em b17 e b29.
- **Thumbs:** A e C em código, US$ 0 (`embalagem/kit/previa_a.py`, `previa_c.py` como base). A arte final vai para Remotion com satélite claro e terreno limpo.

## Pendências (para o gestor)
1. **Thumb com IA pedida pelo Rodrigo** (foto licenciada de Itaipu + dramatização IA da água avançando sobre casas): o crivo reprovou em 3 rodadas e nenhuma das 2 thumbs aprovadas usa IA. Se ele quiser o teste mesmo assim, a decisão fica fora do portão. A cota do Codex não foi usada.
2. `embalagem_variantes.py registrar` não aceita 2 pares (exceção da r3). Como no 011, os pares foram gravados por SQL; vale ajustar a ferramenta.
3. A área urbanizada de Foz sozinha não foi achada com fonte segura, então o roteiro não dá fração da cidade, só os hectares.
