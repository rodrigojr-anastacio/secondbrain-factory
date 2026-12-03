# Tarefa: algoritmo do YouTube × métricas de 3 canais (análise independente)

Você é um analista de dados e de sistemas de recomendação. O dono dos canais (Rodrigo) quer uma **segunda opinião independente**. Outra IA já fez esta análise. Você **não** vai ver as conclusões dela; trabalhe só com os dados brutos e as fontes.
Escreva tudo em **português do Brasil**, direto, para leitura no celular.

## Contexto
3 canais "dark" (narração + ilustração, sem rosto), todos com menos de 2 meses:
- `dossie-es` (Dossier en Minutos, espanhol): organizações secretas, máfias, serviços secretos. Um vídeo viralizou (Cosa Nostra, ~49 mil views).
- `em-relevo` (português): geografia e clima do Brasil com mapas e satélite.
- `come-again` (inglês): produtos perigosos retirados do mercado. Só 1 vídeo publicado.

## Entradas (tudo em `entrada/`, só leitura)
- `db/*.csv`: exportações do banco (YouTube Analytics/Reporting API + Data API).
  - `alcance_diario`: impressões e CTR por origem e por dia.
  - `analytics_video_dia`: views, watch time, duração média por dia.
  - `analytics_retencao`: curva de retenção por vídeo.
  - `analytics_trafego(_detalhe)`: origem do tráfego e de qual vídeo vem o sugerido.
  - `analytics_publico`.
  - `videos`: catálogo nosso (título, canal, youtube_id, datas).
  - `studio_video`, `metricas_video`, `embalagem_variantes`: pares título+thumb gerados e testados.
  - Descubra o significado das colunas pelos nomes e pelos dados. Atenção: na Reporting API, a origem `SUBSCRIBER` significa home + feed de inscrições (browse), não "inscritos".
- `studio-csv/*.csv`: exportações manuais do YouTube Studio, com CTR e impressões por vídeo em várias datas. Identifique canal e data de cada uma pelo conteúdo.
- `videos_coleta_claude.csv`: tabela por vídeo montada pela outra IA. É **dado** (pode usar e conferir), não conclusão. Desconfie e cheque contra o banco.
- `videos/<canal>/<NNN>/`: `EMBALAGEM.md` (títulos e thumbs propostos, padrão de cada um) e `legendas.srt` (para medir em que segundo a promessa do título e da thumb é dita).
- `biblias/<canal>/*.md`: regras atuais de roteiro, título, thumb e visual de cada canal.
- `papers/`: PDFs (Covington 2016, Chen 2019, SlateQ 2019) e `resumos.md` (resumo de outros papers feito pela coleta). Confira o que puder na fonte.

## Perguntas
1. **Literatura:** o que o sistema de recomendação do YouTube otimiza hoje, com fontes primárias.
   - Leia os PDFs. Se tiver acesso à internet, confira Zhao et al. RecSys 2019, Wang et al. KDD 2022, Singh et al. (Semantic IDs), Hosseinmardi et al. PNAS 2024, a Central de Ajuda e o blog do YouTube.
   - Cubra: vídeo novo / canal pequeno, CTR × tempo assistido × satisfação, viés de posição, sessão, feedback negativo.
   - Separe **fato publicado**, **inferência** e **folclore de criador**.
2. **Dados:** quais métricas mais acompanham o desempenho (views, impressões ao longo do tempo) em cada canal e entre canais?
   - Teste, entre outras: CTR, retenção em 30 s/1 min/50%, % assistido, duração, origem do tráfego, sugerido vindo dos nossos vídeos × de terceiros, padrão de título/thumb, tema conhecido × nichado, segundo em que a promessa é paga, dia/hora de publicação, cadência, efeito de um hit sobre os vídeos vizinhos, inscritos por mil views.
   - n é pequeno: mostre o n, use Spearman com IC por bootstrap e casos extremos, e marque a força (forte/sugestivo/anedótico). **Nada de causalidade sem base.**
   - Procure também padrões que ninguém pediu.
3. **Ações:** no máximo 10, em ordem de impacto ÷ esforço. Cada uma com:
   - o mecanismo (fonte);
   - o dado nosso que apoia;
   - a regra concreta (número + onde aplicar: título, thumb, roteiro, QA, publicação, pauta);
   - como medir em 2–4 semanas e o critério de sucesso;
   - a qual canal se aplica.
   - Inclua o que **parar** de fazer.
4. **Autocrítica:** antes de entregar, revise cada ação. Ela tem mecanismo + dado? Ou é folclore ou viés? Corte o que não se sustenta e registre o que cortou.

## Saída (em `saida/`)
- `RELATORIO.md`:
  - resumo em 5 linhas;
  - modelo mental com fontes;
  - tabela de correlações (cruzamento, canal, n, ρ e IC, força);
  - ações;
  - limitações e lacunas de dado;
  - referências com link.
- `ACOES.md`: só as ações.
- `analise.py` (o script que gerou os números, reproduzível) + `saida_analise.txt`.

## Regras
- Escreva **só** dentro de `saida/`. Não altere `entrada/`. Não acesse nada fora desta pasta além da internet pública para fontes.
- Não procure nem leia credenciais, tokens ou chaves. Não acesse nenhuma API do YouTube nem o banco: use os CSVs.
- Termine com uma mensagem curta: os 3 achados mais fortes e as 5 ações principais.
