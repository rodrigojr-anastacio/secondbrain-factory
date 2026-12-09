# Tarefa: crivo independente de 8 ideias de vídeo e parecer sobre a recomendação de nicho

Você é um revisor cético e independente. Não viu as conclusões de quem propôs, além da proposta em si. Escreva tudo em **português do Brasil**, direto, legível no celular.

## Entradas (pasta `entrada/`, só leitura; leia `entrada/LEIA-ME.md` primeiro)
`PROPOSTA.md` (8 ideias), `RELATORIO.md` (análise que gerou a proposta), `CRIVO.md` (regras, itens 0–8), `politicas-youtube.md`, dados (`videos.csv`, `canais.csv`, `palavras.csv`, `thumbs.csv`, `evidencia-extra.csv`, `home-rodadas.md`, `autocomplete.json`) e `thumbs/mosaico-*.jpg`.

## O que fazer
1. Aplique o `CRIVO.md` **item a item** (itens 0–7; o item 8 e as checagens de variantes/grade de canal não se aplicam) a cada uma das 8 ideias (título + thumb), com evidência concreta dos CSVs e dos mosaicos (cite ids, views, × mediana). Marque cada ideia como **APROVADO**, **AJUSTAR** (traga a versão ajustada de título e thumb) ou **REPROVADO** (motivo em 1 linha).
2. Julgue a **recomendação de nicho** do `RELATORIO.md`: os dados sustentam? Há nicho melhor nos dados? Riscos: YMYL (conteúdo de saúde/psicologia), conteúdo reutilizado/inautêntico (política do YouTube para canais com narração + imagens), saturação. Confira estudos citados na internet pública quando puder.
3. Não aceite a proposta por default; procure falhas.

## Saída
Escreva **somente** em `saida/CRIVO-GPT.md`:
- tabela final (ideia | título | veredito | motivo/ajuste);
- detalhe por ideia (itens do crivo com evidência);
- parecer do nicho em 5 linhas.

Restrições: escreva só em `saida/`; não leia credenciais nem arquivos fora desta pasta (exceto internet pública).
