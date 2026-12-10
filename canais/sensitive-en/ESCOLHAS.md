# Escolhas para o Rodrigo · canal sensitive-en · 09/12/2026

Pronto: bíblia completa (`biblia/`), design system das imagens (`biblia/visual.md` + `biblia/refs/`), Remotion-base com 12 componentes de movimento (`remotion/`), backlog de 20 temas, embalagem do piloto aprovada no crivo. **Faltam 2 decisões suas para rodar o piloto: voz e título.** Nome do canal: depois do piloto (slug provisório `sensitive-en`). **Decidido em 10/12/2026: Feels Too Deeply (@FeelsTooDeeply)**; identidade em `identidade/`.

## 1. Voz (mesmo trecho de ~30 s do gancho do piloto)
Arquivos em `canais/sensitive-en/amostras/` (fora do git; 650–950 KB cada).
| # | voz Fish (biblioteca) | sexo | s2.1-pro | drama-3 |
|---|---|---|---|---|
| 1 | **Abby** (audiobook US) `f6a19fe5…` | F | `voz-abby-s2.1-pro.mp3` · 29 s · 165 ppm | `voz-abby-drama-3.mp3` · 36 s · 133 ppm |
| 2 | **Emily** (meditação) `a325095a…` | F | `voz-emily-s2.1-pro.mp3` · 31 s · 154 ppm | `voz-emily-drama-3.mp3` · 39 s · 122 ppm |
| 3 | **Deep Calm Narrator** `319010b7…` | M | `voz-deepcalm-s2.1-pro.mp3` · 28 s · 173 ppm | `voz-deepcalm-drama-3.mp3` · 34 s · 143 ppm |
- Custo das 6 amostras: **US$ 0,08** (s2.1-pro US$ 0,006 cada; drama-3 US$ 0,020 cada), em `financas.consumo`. Whisper confere o texto completo nas 6. O crédito do Fish não mudou na leitura logo depois (atraso do painel), mas a diferença de ritmo (drama-3 ~20% mais lento) mostra que os modelos foram trocados de fato.
- Por vídeo de 25 min: s2.1-pro ≈ US$ 0,32 · drama-3 ≈ US$ 1,05.
- Minha leitura: o alvo do canal é 140–155 ppm. **Emily s2.1-pro (154)** e **Deep Calm drama-3 (143)** já estão no ritmo; Abby precisa de velocidade ~0,85 no s2.1-pro.

## 2. Título + thumb do piloto ("por que a pessoa sensível nota tudo, e quanto isso custa")
Prévia das 3 thumbs com texto (base Codex, texto no código, longe do rosto): `biblia/refs/thumb-layouts.jpg`.
| par | título (crivo da casa: aprovado r2) | thumb | parecer GPT (2º crivo) |
|---|---|---|---|
| **A** (controle) | What Happens When a Sensitive Person Hears "I'm Fine" (53) | close da Mira marejada, olhar de lado · "NOBODY ELSE NOTICED" | AJUSTAR → "A Sensitive Person Hears 'I'm Fine.' What Happens Next?" · thumb "THAT PAUSE" |
| **B** | Why Highly Sensitive People Hear What Isn't Said (48) | Mira de costas na chuva sob um poste · "HOURS LATER…" | AJUSTAR → "Why Small Social Cues Can Stay With Sensitive People" |
| **C** | 8 Things Highly Sensitive People Notice Before Anyone Else (58) | vista de cima, Mira acordada na cama · "“Was it me?”" | AJUSTAR → "8 Subtle Cues Highly Sensitive People May Notice" (risco de clone mais alto) |
- **Crivo da casa (Claude):** r1 reprovou B e C só porque as duas thumbs tinham a mesma composição; Thumb C foi refeita (vista de cima) e a r2 **aprovou os 3 pares**. Pareceres: `videos/001-notice-everything/embalagem/crivo-r1.md`, `crivo-r2.md`.
- **Crivo GPT** (`codex exec -m gpt-6.2-sol`, pasta `videos/001-notice-everything/crivo-gpt/`): AJUSTAR nos 3, 0 liberados como estão. Concorda com as 3 thumbs diferentes e com A como controle. Acertou **3 pontos factuais, que já entraram no contrato do roteiro**: Jagiellowicz 2011 mediu respostas **mais lentas** (então "faster" sai); a prevalência precisa de fonte e contexto; e "nobody else caught it" é a percepção da Mira, não um fato. Parecer: `crivo-gpt/saida/CRIVO-GPT.md`.
- **Minha recomendação:** manter **A original** como controle; testar **A versão GPT** no lugar de B ("A Sensitive Person Hears 'I'm Fine.' What Happens Next?" põe o assunto na frente); manter C original só se o roteiro fechar 8 pistas com fonte (já é obrigação). As versões com "may/can" do GPT ficam mais seguras e mais fracas no clique.
- **Você escolhe:** (a) os 3 originais, (b) a mistura que recomendo, ou (c) as versões do GPT.

## 3. Movimento ("só zoom in/out ou outro tipo?")
**Não só zoom.** Amostra de 25 s: `canais/sensitive-en/amostras/movimento.mp4` (21 MB, fora do git; quadros em `amostras/movimento-quadros.jpg`). Ela tem parallax 2.5D (fundo + Mira recortada), chuva animada no código, luz que respira, vídeo real Pexels gradado para parecer aquarela, cartela silenciosa, Ken Burns com poeira na luz, foto real gradada, transição de "aquarela que pinta" e névoa. Trilha: piano sintetizado, sem SFX.
- **Proposta:** de 0:00 a 2:30, parallax + reais + planos de 3–5 s (sem flash nem zoom rápido); depois, Ken Burns lento + partículas, parallax só em planos-chave e "aquarela que pinta" 1× por bloco. Regras e tabela "quando usar" em `biblia/visual.md` §7.

## Depois das escolhas (job seguinte)
Gravo a voz no `canal.yaml`, crio a linha do piloto em `youtube.videos` (o canal entra no banco nessa hora) e rodo e1 (roteiro, Opus) + e2 (voz, imagens, render no Runpod, Sonnet). Custo previsto: ~US$ 2–3.

## Pendências (não bloqueiam)
- Uma linha sobre este canal nas bíblias dos outros canais (risco de mistura): fica para o job do piloto, porque este brief só permitia escrever em `canais/sensitive-en/` e `pesquisa/psico-sensivel-2026-12-09/`.
- A skill `montagem-render` não foi editada (mesmo motivo). O procedimento de movimento do canal está em `remotion/README.md` + `biblia/visual.md` §7.
