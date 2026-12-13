# ETAPA 1 PRONTA · lotr-fr/003-gandalf · `youtube.videos` id 85 · 12/12/2026

Bíblia **v2**. **Exceções (pedido do Rodrigo, 12/12/2026):**
- Teste de vídeo **LONGO (20–25 min)**; o teto de 11–13 min da v2 não vale aqui.
- **Linha apelativa** (`pesquisa/apelativo-2026-12-12/MANUAL.md`), que prevalece sobre a bíblia em título e thumb.
- Produzido fora da janela das 20:00.

## Embalagem (crivo: 0/3 na r1 e na r2, 2/3 na r3; segue com A e C)
| Par | Título | Thumb (padrão visual) |
|---|---|---|
| A | **Pourquoi Gandalf N'a PAS LE DROIT de Vaincre Sauron par la Force ?** | `conflito-xvy`: Gandalf **minúsculo**, de costas, cajado baixo, sob um Olho de fogo gigante; cena única vermelho/preto; « ORDRE DES DIEUX » |
| C | **Gandalf, le Plus Grand des Mages… Envoyé Faible par les Dieux** | `antes-depois`: ser de luz dourada gigante, sem rosto → velho curvado de manto cinza e chapéu azul (de perfil, **maior**); divisão ouro/cinza nítida, seta vermelha; « RÉDUIT À ÇA » |

- O par B (« l'Atlantide de Tolkien ») foi reprovado na r3.
- A e C estão registrados em `youtube.embalagem_variantes`.
- Nenhum mort/tué/massacre nos títulos.

**Promessa:** Gandalf, o maior dos magos, foi enviado fraco de propósito, com a ordem de nunca opor seu poder ao de Sauron. O vídeo mostra:
- de onde vem a ordem: três vitórias pela força (Utumno, Guerra da Cólera, Númenor), e três vezes o mundo se partiu;
- o que Gandalf fez no lugar.

**Onde é paga** (156 ppm, tempos estimados):

| Momento | Tempo |
|---|---|
| Ordem + "envoyé faible" (N001) | 0:00 |
| "Trois fois la force… le monde s'est brisé" | 0:11 |
| Númenor | 0:16 |
| Utumno | cap. 2, 4:08 |
| Guerra da Cólera e o preço | 6:52–7:45 |
| Númenor | 8:59–12:39 |
| A razão no texto de Tolkien ("erreurs d'autrefois", UT) | 12:49–13:30 |
| "Pour la quatrième fois" (o método de Gandalf) | 13:30 |
| Dol Guldur | 14:53 |
| A tentação do Anel | 17:50 |
| Saroumane | 19:29 |
| Narya revelado | 22:15 |
| Fecho | 23:47 |

## Ângulo e roteiro
- **Ângulo « Les erreurs des Valar »:** três vitórias pela força quebraram o mundo, e Gandalf é o 4º método. Isso é leitura nossa, dita como tal; Númenor nunca é apresentado como "a" razão.
- **Roteiro em francês nativo, com os nomes do Lauzon:** 126 blocos, 3.783 palavras, **~24:18** a 156 ppm (voz Clyde, drama-3).
- **Estrutura:**
  - 10 capítulos;
  - 5 loops numerados: L1 N004→N074, L2 N006→N094, L3 N023→N100, L4 N078→N109, L5 N007→N121;
  - mini-clímax a cada ~4 min e re-hook antes de cada capítulo;
  - 15 cartões de citação "(trad. libre)", conferidos no texto inglês.
- **Detector de cópia: 4/100 (ok).**
- **Crivo de ângulo:** REPROVADO na r1 e na r2, **APROVADO na r3** (`CRIVO-ANGULO.md`). São 12 de 21 anedotas próprias (57%; meta 50%). Ajustes finos aplicados: N001, N018, N099.

## Storyboard (`STORYBOARD.md`, `storyboard.json`, `cenas.json`)
- **169 planos:**
  - 125 pinturas, 16 citações, 10 capítulos, 10 números, 8 mapas;
  - todos os mapas e números têm movimento.
- **114 imagens únicas**, com 21 reusos (15,6%).
- **Ritmo:** hook 13,5 cortes/min; corpo 6,7/min.
- Atmosfera em código por plano. Sem parallax, sem vídeo de IA, sem close de rosto.
- Gandalf como no livro (chapéu azul). Narya só aparece em N121.

## Portão de lore (`LORE-PROMPTS.md`, rodadas em `lore/`)
- **29 fichas novas** em `biblia/canon/`, todas com citação conferida.
- **Juiz** (Haiku, com Sonnet nas cenas fracas; 6 rodadas):
  - 83 passam;
  - 27 ficam em "corrigir" e 4 em "bloqueio". Todos foram aceitos com justificativa cena a cena.
- **Os 4 bloqueios são falsos:** Ancalagon, Vingilot, Door of Night e Meneltarma já são apelidos das fichas guerre-colere, earendil e numenor.
- **Os "corrigir"** pedem tudo de cada ficha num plano distante, ou o Saroumane "many colours" antes de 3018 (anacrônico). Revisei a lista e não há erro de livro.
- 58 prompts corrigidos já estão no `cenas.json`.
- **Custo do juiz:** ~US$ 2,40 (US$ 2,25 lançados + ~US$ 0,15 de lotes que caíram por timeout); teto de US$ 3.

## Notas para o e2 (Sonnet)
1. **Voz:** Fish Clyde, drama-3, modo bloco (`canal.yaml`). Medir o ppm real e acertar o `PPM` do `roteiro.py`; a meta é ficar entre 20 e 25 min.
2. **Imagens:** pelo Codex (um vídeo por vez) a partir do `cenas.json`. Depois rodar `tools/lore_check.py imagens … --video 85`, conferindo:
   - Narya escondido antes de N121;
   - o chapéu azul;
   - Valar e Maiar só como luz ou silhueta;
   - o Olho só como presença;
   - nenhum rosto em close.

   As justificativas do `LORE-PROMPTS.md` valem para as mesmas cenas.
3. **Código:**
   - **Mapas novos no `MapBase.jsx`:** Arda antes do Sol, Númenor, Beleriand afundando, rota de Erebor, Dol Guldur→Mordor.
   - **No `Telas.jsx`:** o HUD « VICTOIRES PAR LA FORCE / LE PRIX » e os contadores de ano (N085 2063→2850, N090 2851→2941).
   - **No `Atmos.jsx`:** a lista de imagens escuras ainda é a do 002 e precisa ser refeita.
4. **Ritmo:** 8 planos passam de 14 s (P024, P027, P028, P040, P042, P072, P073, P139). Cortar se o ritmo cair.
5. **Thumbs** (notas do crivo r3):
   - A: cena única vermelho/preto, Gandalf minúsculo;
   - C: divisão ouro/cinza nítida, Gandalf de perfil e maior.

   Sem rosto de ator; Gandalf reconhecível em menos de 1 s.
6. **Render:** no Runpod, em partes (vídeo de ~24 min). Nada em `/tmp`.
7. **Pacote:** só os pares A e C. Nenhum mort/tué/massacre na descrição nem nas tags.
