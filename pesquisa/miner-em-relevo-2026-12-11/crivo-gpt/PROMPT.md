# Tarefa: crivo independente de 5 ideias de vídeo (canal Em Relevo) e parecer sobre o diagnóstico

Você é um revisor cético e independente. Escreva tudo em **português do Brasil**, direto, legível no celular.

## Entradas (pasta `entrada/`, só leitura)
`BACKLOG.md` (5 vídeos propostos), `RELATORIO.md` (análise que gerou o backlog e aponta o gargalo), `CRIVO.md` (regras), `politicas-youtube.md`, `biblia/` (bíblia do canal Em Relevo), `dados/` (CSVs) e `thumbs/` (mosaicos).

## O que fazer
1. Aplique o `CRIVO.md` **item a item** em cada um dos 5 vídeos do `BACKLOG.md` (título + thumb + ângulo), com evidência concreta dos CSVs e mosaicos (ids, views, × mediana). Marque cada vídeo como **APROVADO**, **AJUSTAR** (traga a versão ajustada de título e thumb) ou **REPROVADO** (motivo em 1 linha).
2. Cheque se cada vídeo respeita a bíblia do canal e as políticas do YouTube, e se é ângulo próprio (não clone de concorrente).
3. Julgue o **diagnóstico** do `RELATORIO.md`: os dados sustentam o gargalo apontado? Há explicação melhor nos dados?
4. Para cada REPROVADO, proponha 1 substituto com evidência dos CSVs.
5. Não aceite por default; procure falhas. Pode usar internet pública para conferir fatos.

## Saída
Escreva **somente** em `saida/CRIVO-GPT.md`: tabela final (vídeo | título | veredito | motivo/ajuste), detalhe por vídeo, e parecer do diagnóstico em 5 linhas.

Restrições: escreva só em `saida/`; não leia credenciais nem arquivos fora desta pasta (exceto internet pública).
