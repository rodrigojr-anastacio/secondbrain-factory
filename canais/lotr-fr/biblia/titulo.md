# Título: lotr-fr

Regra de canal: **prevalece** sobre `conhecimento/titulos.md`.

## v2 (04/12/2026, aprovada pelo Rodrigo)
- Família **"Qu'est devenu / Pourquoi / Qui étaient"** com **personagem conhecido** no título (o público francês conhece Radagast, Bombadil, Nazgûl pelos filmes ou pelo livro). Fonte: nossos 2 maiores são "Que s'est-il passé avec les orcs après…" (16 mil) e "Pourquoi Frodon a-t-il dû quitter…" (7,4 mil, 1.613 de busca, CTR 5,74%); D.C. Arthur 333 mil e 330 mil com "Pourquoi…" e "ce qui arrive après…" (`../pesquisa/relancamento-2026-12-04/ANALISE.md`).
- Evitar tema sem vilão, sem Anel e sem mistério (lição do 001, "cidades": CTR 2,05%).
- 3 títulos de padrões diferentes por vídeo (skill `embalagem`), sem palavras proibidas.

## Fórmula (v1)
- **Pergunta curiosa:** "Pourquoi…?", "Que s'est-il passé…?", "Quelles étaient…?". [canal.yaml]
- A fórmula "L'HISTOIRE COMPLÈTE de X" (do `historia-ptbr`) **não foi testada** aqui; só com decisão do Rodrigo (ideia de 02/11 em `../backlog.md`).

## Dados do canal (`youtube.metricas_video`, 2026-11-04; títulos pelo oEmbed; duração ≈ média assistida ÷ % assistido)
| Título | Views | ~Duração | % assistido |
|---|---|---|---|
| Que s'est il passé avec les orcs après que l'Anneau a été détruit | 16.301 | ~15 min | 33,99% |
| Pourquoi Frodon a-t-il dû quitter la Terre du Milieu ? | 7.096 | ~8,5 min | 48,19% |
| L'histoire de l'anneau de pouvoir | 1.979 | ~7,7 min | 47,06% |
| L'histoire complète des Nazgûl \| J.R.R Tolkien | 1.741 | ~8,8 min | 48,23% |
| L'Histoire De La Moria (Khazad-Dûm) - Le royaume des nains | 526 | ~12,9 min | 43,71% |
| L'histoire complète de Legolas | 408 | ~15,3 min | 41,31% |
| Les voyages complets de Legolas | 80 | ~15,3 min | 30,00% |
| **Quelles étaient les plus grandes villes de la Terre du Milieu ?** (nosso 001) | 54 | 8,3 min | 49,74% |
- Fato: o maior volume de views é de um título em pergunta (16 mil), apesar da retenção de 34%.
- **Hipótese:** pergunta curiosa + ~8 min é a melhor combinação para o canal. Não é causal (idade dos vídeos e algoritmo).

## Não faça
- Biografia longa ("L'histoire complète de Legolas", 15 min: 408 views, 41%).
- Capítulos fora de ordem na descrição: no `out/description.txt` do 001, "6:38 La plus grande ville" veio antes de "6:23 Récapitulatif". O YouTube exige ordem crescente desde 0:00.

## Métricas 2026-11-09
- "Pergunta curiosa + ~8 min" no 001: 61 views e 16% assistido em 7 dias; a Hipótese fica **em xeque** (não derrubada: falta CTR). No acervo 2024, o maior é "Que s'est il passé avec les orcs…" (16.302 views, 160 inscritos, 34% assistido): estrutura "o que aconteceu depois" a testar. Fonte: `report.py lotr-fr`, 2026-11-09.

## Políticas do YouTube (14/11/2026, `conhecimento/politicas-youtube.md`)
Título (e os 3 do "Testar e comparar"), descrição e tags **sem** morte/morreu/morto/assassinado/assassinato (es: muerte/murió/muerto/asesinado/asesinato; en: death/died/dead/killed/murdered/assassinated/murder) nem massacre/chacina/"chocante"/"perturbador"/"nojento". Troque por vítimas, baixas, atentado, golpe, caso. Na narração pode, com contexto factual.

## Embalagem antes do roteiro (14/11/2026)
Todo vídeo novo do canal passa pela skill `embalagem` + crivo independente (`skills/embalagem/`) antes do roteiro (decisão do Rodrigo, 14/11/2026): 2 títulos, 1 conceito de thumb e a promessa que o hook paga. A pergunta curiosa e a pintura desta bíblia continuam valendo; o canal não entrou na reembalagem dos 15 vídeos, então não há lições de outros canais aqui.
