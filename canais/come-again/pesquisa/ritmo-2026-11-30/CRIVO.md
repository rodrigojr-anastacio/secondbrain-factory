# CRIVO · ANALISE / PROPOSTA-BIBLIA / REGRAS-002 · 30/11/2026

**Como foi feito:** o brief pedia um Task separado; esta execução roda sem subagentes (regra do job pela API), então o crivo foi uma **passada adversarial separada na mesma sessão**, refazendo as contas a partir de `dados/` e conferindo as ferramentas citadas. Limite: não é uma leitura independente de verdade; se o Rodrigo quiser, rodar um crivo cego antes de aprovar a bíblia.
Perguntas: (1) cada regra tem dado por trás e a certeza certa? (2) estamos copiando o concorrente (frase, anedota, item) ou só a forma? (3) a regra é executável com as ferramentas da fábrica?

## Rodada 1 · REPROVADO (5 problemas)
| # | onde | problema | correção |
|---|---|---|---|
| 1 | REGRAS 2 / PROPOSTA C | Prometia ~+10 WPM só baixando a pausa. Recalculado: 2.431 ÷ (955 − 256×0,18 s) = **~160 WPM**, não 165. A regra não chegava à meta. | Texto corrigido: pausa 0,14 + frases mais longas + `--velocidade` 1,03–1,05, com teste de 60 s. Conferido que `tts_fish.py` tem `--pausa-frase` (padrão 0,32) e `--velocidade` (prosody.speed). |
| 2 | REGRAS 9, 15 / PROPOSTA A3, A5 | **Cópia de frase:** os exemplos usavam bordões literais do Steve ("Sounds fake, right?", "click this video right here"). | Trocados por frases nossas; proibição explícita de bordões literais + grep no checklist. |
| 3 | ANALISE §0/§2.4 | Contagem de picos errada (S2 "3/5", S3 "1/5"; "~2/3"). Recontado: S1 1/1, S2 3/6, S3 1/6, S4 4/4, S6 5/6 = **14/23 (61%)**; vales 18–36 s antes do item: **25/33 (76%)**. Faltava dizer que o segmento do heatmap tem ~8,5–11 s (resolução). | Números e ressalva corrigidos. |
| 4 | REGRAS 7 | "Objeto da thumb = item 1" apresentado como medido. Os **tempos** são medidos; o **efeito** no CTR/retenção não (sem dado por par). | Marcado [M] tempos / [P] efeito. |
| 5 | REGRAS 9, 19 | "Sem número" sem dado. | Dado acrescentado: nenhum modelo usa contagem crescente [M]; que tirar o número ajude segue [H] (teste no 002). Regras 10–11 ganharam a fonte. |

## Rodada 2 · APROVADO
- **Dado por trás:** todas as 24 regras do REGRAS-002 têm [M], [P], [H] ou [O]; as 2 sem etiqueta (23, 24) são regras de ângulo da bíblia/fábrica (eixo "o que mudou", detector de cópia), não de ritmo. Hipóteses declaradas: sem número falado (19), palavra de dano no NextUp (20), efeito do objeto-da-thumb no item 1 (7). São poucas e testáveis no 002 contra o 001.
- **Cópia vs. forma:** a forma modelada (hook de extremos, "But first", laço aberto pago no meio, item de ~90 s, CTA no fim) é **mecânica** medida em 8 vídeos de 2 canais, não texto. O conteúdo fica nosso: regra 22 veta os 9 itens do S1 e os 2 de doce do S2 (inclui Bradford 1858 e Pixy Stix 1974, os únicos "vintage" do Steve); regra 23 mantém o eixo "o que mudou" + documento real em todo item (que nenhum modelo tem); regra 24 manda rodar `tools/similaridade_roteiro.py` com `--refs` nas transcrições do S1/S2 (conferido: a ferramenta aceita `--refs`) além da manada. O recorte 1900–1970 não colide com o S1 (quase todo pós-2000).
- **Risco que fica (registrado, não bloqueia):** muitas mudanças de uma vez no 002 (fala, ordem, número, CTA) → se a retenção melhorar, não saberemos qual pesou mais. Aceitável no teste de 4 vídeos; isolar variáveis do 003 em diante com a curva real.
- **Pendência de dado:** a curva real do 001 (02–03/12) pode derrubar o diagnóstico 3 da ANALISE (onde perdemos gente). Reconsultar antes de aprovar a bíblia.
