# Tarefa: crivo independente de 5 ideias de vídeo e parecer sobre o diagnóstico (canal História em Minutos, `historia-ptbr`)

Você é um revisor cético e independente. Escreva tudo em **português do Brasil**, direto, legível no celular. Títulos e thumbs em português do Brasil.

## Entradas (pasta `entrada/`, só leitura)
`BACKLOG.md` (5 vídeos propostos), `RELATORIO.md` (análise e diagnóstico), `COLETA.md`, `CRIVO.md` (regras), `politicas-youtube.md`, `biblia/` (bíblia do canal), `coleta/` (CSVs) e `thumbs/mosaico-*.jpg`.

## O que fazer
1. Aplique o `CRIVO.md` **item a item** a cada um dos 5 vídeos do `BACKLOG.md` (título + thumb + ângulo), com evidência concreta dos CSVs e mosaicos (ids, views, × mediana). Marque **APROVADO**, **AJUSTAR** (traga a versão ajustada de título e thumb) ou **REPROVADO** (motivo em 1 linha).
2. Cheque se cada vídeo respeita a bíblia do canal (`biblia/`) e as políticas do YouTube, e se é ângulo próprio (não clone dos vídeos de referência).
3. Julgue o **diagnóstico** do `RELATORIO.md` (gargalo distribuição/embalagem): os dados sustentam? Há explicação melhor nos dados?
4. Para cada REPROVADO, proponha 1 substituto com evidência dos CSVs.
5. Não aceite por default; procure falhas. Pode usar internet pública para conferir fatos.

## Saída
Escreva **somente** em `saida/CRIVO-GPT.md`: tabela final (vídeo | título | veredito | motivo/ajuste), detalhe por vídeo (itens do crivo com evidência), substitutos, e parecer do diagnóstico em 5 linhas.

Restrições: escreva só em `saida/`; não leia credenciais nem arquivos fora desta pasta (exceto internet pública).
