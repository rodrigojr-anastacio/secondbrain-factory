# ETAPA1-PRONTA — dossie-es 024 · El Outfit de Chicago (06/12/2026)

`CRIVO.md` APROVADO (r3) e `CRIVO-ANGULO.md` APROVADO (r2). Pares registrados no banco (`embalagem_variantes.py registrar --video 79`: "vídeo 79: A/B/C registradas (objeto-simbolo, cena-acao, documento-evidencia)").

## Ângulo
"La mafia que siguió sin Capone", contada por papéis datados: cada expediente abre num documento (crônica do enterro de 1920, depoimento de Schenck, carta do diretor de Atlanta, transcrição Kefauver, declaração de impostos, suplemento *Parade*, citação do Comitê Church, cadernos de DeLuna, depoimento de Glick, Livro Negro de Nevada, aviso de Lombardo).

- **Detector de cópia:** 2/100 (17 transcrições da manada; limite 30).
- **Crivo de ângulo:** aprovado na **rodada 2** (a r1 reprovou o esqueleto, igual ao do clone Fuse Room; reescrita estrutural).

## Os 3 pares (crivo da embalagem: aprovado na r3, 3/3)
| Par | Título | Thumb (padrão · conceito · texto) | Rodada |
|---|---|---|---|
| A | LA MAFIA DE AL CAPONE: los 70 años que siguió sin él | `objeto-simbolo` · estojo de violino visto de cima, o vão da Thompson cheio de fichas de cassino · carimbo "MAFIA DE CHICAGO" vermelho com letras cor papel, na tampa de couro (fora do veludo) | aprovado já na r1 |
| B | Cómo la mafia de Al Capone llegó a Hollywood, a la CIA y a Las Vegas | `cena-acao` · duas mãos em mangas anos 30 passando envelope grosso de dinheiro, letreiro de Hollywood nas colinas ao entardecer, céu claro · "SIN CAPONE" em letras soltas cor papel no céu | r2 (r1 reprovou o título "se metió en la CIA" e a thumb com rosto de Capone + tira, que repetia a 021 C) |
| C | TODA la historia de la mafia de Chicago en 14 minutos \| Después de Capone | `documento-evidencia` · ficha policial de Capone em tinta, frente + perfil, sem chapéu, régua de altura · "CHICAGO 1931" em letras brancas na placa preta | r3 (r1: página de caderno = 016 C; r2: duto com cadernos lia como A) |

A/B/C = T1/T2/T3. **3 thumbs, uma por conceito**, nunca variações do mesmo.

## Promessa e onde o roteiro paga
Promessa: a máfia de Al Capone não acabou com Capone: o Outfit seguiu mais de 70 anos sem ele, entrou em Hollywood, na CIA e em Las Vegas, e seus chefes caíram, várias vezes, por um papel com números (o roteiro suavizou "cada chefe" para "várias vezes" por exigência da checagem: Nitti, Giancana e Spilotro não caíram por papel).
- **Hook:** N003 (~0:17) "Capone llevaba treinta y dos años muerto. Su organización seguía cobrando." + N004 (~0:22) "Esta es TODA la historia del Outfit de Chicago, la mafia de Al Capone. Y de cómo, sin él, llegó a Hollywood, a la CIA y a Las Vegas."
- **1º minuto:** N005–N009 (0:34–1:31) o funeral de 1920: a empresa existia antes de Capone; Capone sai de cena no N008 (~1:12).
- **Hollywood:** El Paquete, N010–N014 (1:31–2:39).
- **CIA:** La Revista, N030–N034 (5:55–7:10), dita como a CIA que procura a máfia (Church); La Citación N035–N039 (7:10–8:20).
- **Las Vegas:** Los Cuadernos N041–N045 (8:28; os cadernos do hook voltam aqui), El Testimonio, El Libro Negro (até ~11:56).
- **"70 años":** N060 (~13:10) "Setenta y seis años después de la condena de Capone…" e cierre N062 (~13:28) o Outfit em 2025 segundo o FBI de Chicago.

## O que a etapa 2 precisa saber
- **Duração** ~13:58 (1.979 palavras). O N do T3 ("en 14 minutos") = duração real.
- **202 cenas** (`cenas.json`): 199 do vídeo + `thumb-A/B/C` (bases sem texto; texto no `src/Thumbnail.jsx`). Codex (`canal.yaml`), um processo por pasta.
- **Thumbs:** A carimbo "MAFIA DE CHICAGO" inclinado e menor, letras cor papel, no couro da tampa; B letras do letreiro compostas no código e legíveis a 320×180, "SIN CAPONE" no céu claro; C placa ≥ 35% da largura, letras ≥ 1/8 da altura, **ano/cidade = ficha real** (HistoryNet credita ao Bureau of Prisons uma ficha de jun/1931; FBI tem uma de 1939: conferir e, se não for 1931, a placa leva o ano da ficha real), rosto reconhecível (cicatrizes na face esquerda).
- **Planos-thumb no vídeo:** `duct_notebooks` (N002, N061), `capone_mug` (N008, N060: expediente 1, não 2), `envelope_hands` (N013), `violin_case_chips` (N044, N045, N064).
- **TTS (testar na amostra):** Outfit, Schenck, Waldorf Astoria, Leavenworth, Kostelanetz, Kefauver, Tubbo, Humphreys, Ogilvie, O'Connell, Parade, Giancana, Trafficante, Roselli, Maheu, Cuernavaca, Oak Park, Ouseley, Aiuppa, Cerone, «Crazy», «Genius», Stardust, Teamsters, Glick, Spilotro, LaPietra, Lombardo, Calabrese, Binder. "Crazy/Genius" já vêm traduzidos na fala ("el loco", "el genio").
- **CTA de inscrição:** N040 (~8:20–8:37, 60,5%), botão no canto superior direito; os 2 planos do bloco são reusos calmos.
- Copiar `Video.jsx`/`labels.jsx`/`Thumbnail.jsx` do vídeo anterior: **trocar os textos fixos herdados** (placa de capítulo "… Nº 024"; lição do 008 e do 020).

## Pendências
- Texto exato do aviso de Lombardo (dez/1992) não obtido: o roteiro parafraseia pela UPI (11/12/1992). Não pôr aspas.
- Confirmar a ficha de Capone de 1931 (placa da Thumb C).
- Fontes "média" atribuídas no texto (Russo: carta de 1945, frase da junta, placa de Humphreys, Cuernavaca/O'Hare; Cosa Nostra News: código 22/21/Crazy/Genius). Se a etapa 2 achar contradição, cortar a frase, não inventar.
- A transcrição da manada voltou a funcionar às ~22:30 de 06/12 (17 transcrições em `ref/`, fora do git): pendência da manada resolvida; o detector já rodou contra todas.
