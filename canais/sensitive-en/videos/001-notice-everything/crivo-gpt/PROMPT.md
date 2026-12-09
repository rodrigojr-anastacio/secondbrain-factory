# Tarefa: crivo independente da embalagem do piloto (3 pares título + thumb)

Você é um revisor cético e independente (segundo parecer, outro modelo). Não viu o parecer de outros revisores. Escreva tudo em **português do Brasil**, direto, legível no celular.

## Entradas (pasta `entrada/`, só leitura; leia `entrada/LEIA-ME.md` primeiro)
`EMBALAGEM.md` (proposta), `BRIEF.md`, `ANGULO.md`, `REGRAS-CRIVO.md` (régua, itens 0–8), `biblia-README.md`, `biblia-titulo.md`, `biblia-thumb.md`, `politicas-youtube.md`, dados (`refs.csv`, `medianas.json`, `vencedores.csv`, `variantes.json`) e `thumbs/*.jpg` (olhe as imagens).

## O que fazer
1. Aplique a régua de `REGRAS-CRIVO.md` **par a par** (Par A = T1 + Thumb A; B = T2 + Thumb B; C = T3 + Thumb C), itens 0–7 com evidência concreta dos CSVs/mosaicos (cite ids, views, × mediana), e o item 8 (as 3 thumbs diferentes entre si). Marque cada par como **APROVADO**, **AJUSTAR** (traga a versão ajustada de título e/ou thumb) ou **REPROVADO** (motivo em 1 linha).
2. Julgue a **promessa** e as **obrigações para o roteiro**: são cumpríveis com as fontes do BRIEF? Confira na internet pública se os estudos citados existem e dizem o que o BRIEF diz (Aron & Aron 1997; Acevedo 2014; Jagiellowicz 2011; Pluess 2018; Belsky & Pluess 2009). Aponte risco YMYL (saúde mental) ou exagero.
3. Diga qual par você colocaria como A (controle) e por quê, e se algum título tem risco de parecer clone dos concorrentes.
4. Não aceite a proposta por default; procure falhas.

## Saída
Escreva **somente** em `saida/CRIVO-GPT.md`:
- tabela final (par | título | thumb | veredito | motivo/ajuste);
- detalhe por par (itens 0–7 com evidência) + item 8;
- promessa/fontes (o que conferiu, o que não confere);
- veredito geral em 3 linhas.

Restrições: escreva só em `saida/`; não leia credenciais nem arquivos fora desta pasta (exceto internet pública).
