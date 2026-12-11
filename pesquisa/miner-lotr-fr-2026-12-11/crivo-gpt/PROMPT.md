# Tarefa: crivo independente de 5 vídeos do canal lotr-fr (Le Gardien de Valinor) e parecer do diagnóstico

Você é um revisor cético e independente. Escreva tudo em **português do Brasil**, direto, legível no celular.

## Entradas (pasta `entrada/`, só leitura)
`BACKLOG.md` (5 vídeos propostos), `RELATORIO.md` (análise/diagnóstico), `CRIVO.md` (regras), `politicas-youtube.md`, `biblia/` (bíblia do canal), `csv/` (dados) e `thumbs/` (mosaicos).

## O que fazer
1. Aplique o `CRIVO.md` **item a item** a cada um dos 5 vídeos do `BACKLOG.md` (título + thumb + ângulo), com evidência dos CSVs e mosaicos (ids, views, × mediana). Marque APROVADO / AJUSTAR (traga a versão ajustada de título e thumb) / REPROVADO (motivo em 1 linha).
2. Cheque se cada vídeo respeita a bíblia do canal e as políticas do YouTube, e se é ângulo próprio (não clone).
3. Julgue o **diagnóstico** do `RELATORIO.md`: os dados sustentam o gargalo apontado? Há explicação melhor nos dados?
4. Para cada REPROVADO, proponha 1 substituto com evidência dos CSVs.
5. Não aceite por default; procure falhas.

## Saída
Escreva **somente** em `saida/CRIVO-GPT.md`: tabela final (vídeo | título | veredito | motivo/ajuste), detalhe por vídeo, e parecer do diagnóstico em 5 linhas.

Restrições: escreva só em `saida/`; não leia credenciais nem arquivos fora desta pasta (exceto internet pública).
