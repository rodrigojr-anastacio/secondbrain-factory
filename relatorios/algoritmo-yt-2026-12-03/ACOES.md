# Ações · algoritmo do YouTube × nossos canais · 03/12/2026

Ordem: impacto ÷ esforço. Nenhuma bíblia foi editada: cada ação é uma proposta para o Rodrigo aprovar. Números de `dados/analise_saida.txt`; mecanismos em `RELATORIO.md` (refs. 1–15). Força do dado: **forte / sugestivo / anedótico**.

## 1. Portão de 72 h: CTR + retenção 30 s → troca de embalagem
- **Mecanismo:** pilha de conteúdo novo testa o vídeo com impressões e mede o "bom clique" (clique + ≥ 10 s) [7]; ranking por tempo por impressão [1]; CTR alto com duração baixa é rebaixado [13].
- **Nosso dado:** retenção 30 s × views ρ = +0,83 (n = 16, **forte**); os 6 vídeos do Dossier com > 1 mil views têm CTR ≥ 3,0% e retenção 30 s ≥ 0,86. Yakuza com CTR ~1,3% por 4 dias: impressões 3.125/dia → 9/dia (**anedótico**, n = 1). Medellín: retenção 0,88, CTR 1,3% → 302 views.
- **Regra:** 72 h após publicar (ou ao passar de 1.000 impressões, o que vier depois), ler CTR (Reporting/Studio) e retenção 30 s.
  - CTR < 2,5% e retenção 30 s ≥ 0,85 → **trocar título+thumb** pela próxima variante (embalagem do problema).
  - Retenção 30 s < 0,80 → o problema é o **hook/promessa**: trocar título para casar com o que os 30 s entregam (não refazer o vídeo).
  - Os dois bons → não mexer.
  - Limiares (2,5% / 0,80 / 0,85) são **Hipótese** tirada de n = 16 (CTR × views no Dossier sozinho é anedótico); recalibrar com a medição. Nos outros canais usar a mediana do próprio canal até ter n ≥ 10.
- **Onde:** `skills/pacote-youtube` + rotina `vigia`/métricas (alerta), bíblia de cada canal (limiar).
- **Medir em 2–4 semanas:** nos vídeos trocados, CTR dos 3 dias depois da troca vs. 3 dias antes e se as impressões/dia voltam a subir. **Sucesso:** ≥ 50% dos trocados com CTR +1 ponto e impressões/dia não caindo.
- **Canais:** todos.

## 2. "Testar e comparar" em todo vídeo novo, com vencedora gravada
- **Mecanismo:** o teste do Studio decide por participação no tempo assistido, não por CTR [14]; o sistema otimiza tempo + satisfação [1][2].
- **Nosso dado:** a embalagem já produz 3 pares por vídeo (90 linhas em `embalagem_variantes`), mas **0 vencedoras marcadas**: padrão de thumb/título × CTR hoje é **não testável**.
- **Regra:** subir com A e abrir o teste com A/B/C no dia da publicação; quando o Studio der Winner/Performed same/Inconclusive, o Rodrigo informa e `embalagem_variantes.py` grava. Vale também para a troca da ação 1 (se o teste já estiver rodando, deixar terminar).
- **Onde:** checklist de publicação (`entrega/`), `embalagem_variantes.py`.
- **Medir:** em 4 semanas, ≥ 8 vídeos do Dossier com resultado; primeiro placar em `padrao_thumb_placar`. **Sucesso:** placar com n ≥ 8 por canal (aí sim dá para dizer qual padrão ganha).
- **Canais:** todos (Studio exige variantes; esforço quase zero, já existem).

## 3. Hook: promessa do título visível/dita em ≤ 15 s; QA olha os primeiros 30 s
- **Mecanismo:** "bom clique" = ≥ 10 s [7]; "clicar e não gostar" é punido pelo termo de satisfação [2]; dispensa reduz o criador [8].
- **Nosso dado:** retenção 30 s é o melhor preditor de views no Dossier (ρ = +0,83, **forte**); os piores (Yakuza 0,72; GRU 0,67; "vídeo errado" 0,55) são títulos que prometem uma coisa e abrem com outra (diagnóstico da reembalagem de 30/11). Segundo exato da promessa: n = 5, **não testável**; por isso a regra é de processo, não de número calibrado.
- **Regra:** no QA, marcar na `legendas.srt` o segundo em que a palavra-chave do título é dita/mostrada; > 15 s = reprova o hook (corrige roteiro ou título). Sem "bem-vindo", sem contexto antes da promessa.
- **Onde:** `skills/qa`, `skills/roteiro` (bíblia de cada canal define a forma do hook; a regra é só o prazo).
- **Medir:** retenção 30 s dos próximos 8 vídeos por canal. **Sucesso:** mediana do Dossier ≥ 0,86 (hoje 0,86 com os ruins puxando; meta = nenhum < 0,80).
- **Canais:** todos.

## 4. Pauta em agrupamentos dos hits + tela final/playlist para o vizinho
- **Mecanismo:** o "a seguir" depende do vídeo atual [12][10]; itens do slate competem e o valor é de sessão [4][3].
- **Nosso dado:** % sugerido × views ρ = +0,77 (Dossier, **forte**); 41–94% do sugerido dos vídeos com > 1 mil views vem de **vídeos nossos** (30–42% só da Cosa Nostra); entre as fontes externas, as maiores são do Archivo en Minutos; os vizinhos de tema subiram junto com a Cosa Nostra (ρ diário +0,62 a +0,94, **sugestivo**: tendência comum confunde). Tela final trouxe 0,2% das views e cards 0 (mentoria, 28/11).
- **Regra:** no Dossier, ≥ 2 de cada 4 vídeos novos no agrupamento de um vídeo com > 5 mil views (hoje: máfias/crime organizado; nazismo/polícias secretas; serviços secretos). Tela final sempre para o vídeo **mais parecido** (não o mais novo) + playlist por agrupamento. Tema no agrupamento ≠ copiar título.
- **Onde:** backlog vivo (`backlog.py`: bônus de encaixe), `skills/pacote-youtube` (tela final/playlist).
- **Medir:** % das views vindas de sugerido de vídeos nossos e views de tela final/playlist (`analytics_trafego_detalhe`). **Sucesso:** vídeos novos do agrupamento com mediana de views 7 d ≥ 2× a dos fora dele (n ≥ 4 de cada) e tela final > 1%.
- **Canais:** Dossier agora; nos outros quando houver um vídeo > 5 mil views.

## 5. Conferir o arquivo antes de publicar; erro = privado na hora
- **Mecanismo:** dislike/dispensa reduzem recomendações do **mesmo criador** (−9,6%) [8]; satisfação entra no score [2].
- **Nosso dado:** "vídeo errado" (GRU com título de Yakuza): CTR 1,0%, retenção 30 s 0,55, público 5 dias. No dia 25/11 as views do canal sem a Cosa Nostra caíram de 3.790 para 1.324 (**anedótico**: coincide com o fim natural da onda).
- **Regra:** antes de publicar, abrir o vídeo enviado no Studio e conferir 0:00–0:30 contra título/thumb (30 s de esforço). Se publicar errado: privado em minutos, nunca deixar público.
- **Onde:** checklist de entrega/upload (o upload é do Rodrigo).
- **Medir:** zero vídeos trocados em 4 semanas. **Sucesso:** 0 incidentes.
- **Canais:** todos.

## 6. PARAR: julgar, apagar ou re-subir vídeo por views de 48 h
- **Mecanismo:** exploração de conteúdo novo é gradual e por incerteza [7]; [I] vídeo re-subido ganha ID novo e começa sem histórico de interações (inferência a partir de [1][6]; nenhum texto oficial lido diz isso).
- **Nosso dado:** Cosa Nostra: 153 impressões e ~0 views/dia na 1ª semana, 48,5 mil depois (explodiu do 8º ao 15º dia). CTR 48 h × views no Dossier: ρ = +0,42, IC cruza 0 (**anedótico**).
- **Regra:** a decisão de 72 h é só a da ação 1 (embalagem). Nunca apagar/re-subir vídeo com retenção 30 s ≥ 0,85; views baixas na 1ª semana não são sinal.
- **Onde:** bíblias (nota), `playbooks/revisar-metricas.md`.
- **Medir:** nenhum vídeo apagado/re-subido em 4 semanas; registrar views do 8º–15º dia de cada vídeo. **Sucesso:** temos a curva do dia 8–15 de ≥ 10 vídeos.
- **Canais:** todos.

## 7. Medição certa: SUBSCRIBER = home; CTR diário automático
- **Mecanismo:** documentação da Analytics API [15]; Reporting API já coletada.
- **Nosso dado:** relatórios anteriores (mentoria 28/11, coleta) leram `SUBSCRIBER` como "inscritos"; é **home + feed de inscrições**. A Cosa Nostra teve 107 mil de 177 mil impressões na home. `alcance_diario` tem CTR diário por vídeo e por origem até 01/12 e não era usado nas análises.
- **Regra:** renomear no `report.py`/relatórios ("Home/Inscrições"); a rotina diária gera CTR 72 h e retenção 30 s por vídeo novo (insumo da ação 1).
- **Onde:** `tools/report.py`, `tools/rotinas/`.
- **Medir:** o alerta da ação 1 chega sozinho. **Sucesso:** 100% dos vídeos novos com CTR 72 h no banco.
- **Canais:** fábrica.

## 8. PARAR: mexer em WPM, duração, horário, Shorts e "pedir like" em nome do algoritmo
- **Mecanismo:** nenhum paper/texto oficial lido liga horário, cadência, Shorts ou pedido de like à distribuição; é **folclore**.
- **Nosso dado:** WPM × retenção 60 s só aparece entre canais (confundido; no Dossier n = 10, sem sinal); duração do Dossier quase constante (13–15 min) → não testável; o único Short do Dossier: CTR 0,6%, 353 views; cadência sempre ~1/dia → não testável.
- **Regra:** essas variáveis só mudam por motivo de produto (ex.: ritmo do Come Again, análise de 30/11) ou com teste explícito, nunca "porque o algoritmo gosta".
- **Onde:** bíblias (nota), `conhecimento/anti-padroes.md` (Hipótese).
- **Medir/Sucesso:** n/a (economia de esforço).
- **Canais:** todos.
