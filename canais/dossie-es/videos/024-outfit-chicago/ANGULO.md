# Ângulo dossie-es/024-outfit-chicago · 06/12/2026

Manada levantada com `tools/manada.py buscar` (via WARP, custo 0): 2 buscas (es+en 7 termos, `ref/manada.json`, 36 vídeos ≥ 5 min; es 7 termos, `ref/es/manada.json`, 29 vídeos) + a busca da embalagem (8 termos es, `embalagem/refs.csv`, 195 vídeos).

**Transcrição barrada (06/12/2026, 21:05–22:10):** o YouTube respondeu "Sign in to confirm you're not a bot" a todo pedido de legenda/áudio pelo WARP: `manada.py transcrever` falhou nos 11 vídeos (2 tentativas), yt-dlp com 6 player clients (web_safari, mweb, android_vr, tv_simply, web_embedded, ios), `youtube-transcript-api` e 11 serviços web de transcrição (agente via WebFetch: 403/429/JS). Às 20h o 023 ainda conseguiu transcrever: o bloqueio é intermitente. Por isso:
- o consenso abaixo usa **títulos, descrições e capítulos** (Data API `videos.list`, `ref/descricoes.json`) dos vídeos de Capone/Outfit + **5 transcrições já existentes no repo** que cobrem Capone/Chicago (copiadas para `ref/manada-*.txt`): o canal-modelo Archive in Minutes "ENTIRE History of the Mafia" (`EQaNals3Czw`, capítulo "The Thirst"), Era in Minutes (`iDcInc6Ncjc`), Fuse Room American Mafia (`3iSo73JX9j8`), Academia Play (`QhTjI9PjqPI`), Historia Incomprendida (`nz9qFhy9MnA`);
- é **provisório**: quando o bloqueio cair, a etapa 2 transcreve Fusgo, PERSONAJES, Fuse Room Outfit, Underworld Archives, La Era del Hampa e Rastrivo e roda o `tools/similaridade_roteiro.py` de novo **antes da voz** (pendência no `ETAPA1-PRONTA.md`).

## A manada
| id | canal | views | idioma | hook (1 linha) | fio condutor / capítulos |
|---|---|---|---|---|---|
| OhjnzcwXkjk | Fusgo | 2,58 mi | es | (sem transcrição) "Scarface", o gánster definitivo | biografia de Capone: império → inimigo público nº 1 (descrição) |
| L3ruWHue12o | PERSONAJES. | 1,14 mi | es | (sem transcrição) | "inicio, auge y caída de Al Capone"; fonte declarada: Wikipedia |
| _6A5i9MTpns | Explorist | 1,36 mi | en | (sem transcrição) Capone aos 26 | biografia; São Valentim, "prefeito de fato" (descrição) |
| BBHRPwH7kI0 | La Era del Hampa | 305 mil | es | Alcatraz, 22/08/1934: "el número 85" | biografia em 16 capítulos: Brooklyn, Torrio, Lei Seca, Cicero/O'Banion, São Valentim, "el cerco del Tesoro", Ness, juízo 1931, Atlanta→Alcatraz, morte |
| ChNGH1G2fo4 | Relato Mafioso | 310 mil | es | a sífilis e as netas | a família Capone hoje (Sonny, o leilão) |
| 3S6qWYWTpNU | Rastrivo | 164 | es | **outono de 1930: a linha do livro-caixa "Frank pagó 17 500 dólares por Al"** | capítulos "El libro de cuentas / De Brooklyn a Chicago / El rey de Chicago / El contador / Once años"; testemunha escondida no Uruguai |
| 3dOmstCYy-A | Cruzada Hostil | 61 mil | es | (sem transcrição) | biografia de Eliot Ness / Los Intocables |
| 9JLSJgt_51k | History Latinoamérica | 65 mil | es | (sem transcrição) | "orígenes en Big Jim Colosimo" (descrição) |
| 2OOTaiIJZxM | Cruzada Hostil | 95 mil | es | (sem transcrição) | Giancana: Kennedy, Sinatra, a CIA |
| C_HzoqE9KTw | Fuse Room (clone do molde) | 6,9 mil | en | (sem transcrição) | Outfit inteiro: Lei Seca/Capone → chefes discretos → Las Vegas → FBI e julgamentos (descrição) |
| t4wcmo46lmI | Underworld Archives (clone do molde) | 493 | en | (sem transcrição) | Capone → jogo, sindicatos, cassinos de Las Vegas → FBI (descrição) |
| 00ip8dhuD44 / qDi6FyK9pZQ | APRENDE CON JAVI / Life Through Time | 266 mil / 257 mil | es / en | — | Las Vegas: Siegel/Flamingo, "el desnatado", Hughes; Stardust, Glick, Rosenthal, Roselli × Hughes |
| EQaNals3Czw (transcrito) | Archive in Minutes (canal-modelo) | 53 mil | en | Hoover nega a máfia + Apalachin | "The Thirst": Capone do Brooklyn, Atlantic City 1929, São Valentim, preso por impostos → "o governo aprendeu a pegar o chefe pelo dinheiro" |
| iDcInc6Ncjc (transcrito) | Era in Minutes (clone) | 197 mil | en | limões, 1872 | Torrio constrói, Capone é "a cara", sala 430 do Lexington, US$ 100 mi/ano, O'Banion na floricultura, São Valentim (2122 N Clark, 70 balas), impostos 1931, Alcatraz, morte 1947 |
| 3iSo73JX9j8 (transcrito) | Fuse Room American Mafia | 20 mil | en | Sparks 1985 | Torrio emboscado 24/01/1925 → Capone 26 anos → São Valentim → "o governo segue o dinheiro" → 11 anos |

## Consenso da manada (o que NÃO fazer)
- **Hooks repetidos/ocupados:** São Valentim 1929 (a abertura citada na pauta para Fusgo e PERSONAJES; capítulo em todos), Alcatraz/"preso 85" (La Era del Hampa), **a linha do livro-caixa decifrada em 1930** (hook e capítulo de Rastrivo; "el cerco del Tesoro" em La Era del Hampa) → o hook candidato da pauta (o livro decifrado por Frank Wilson) **cai**.
- **Sequência de beats comum (biografia):** Brooklyn → Torrio/Five Points → Lei Seca → Cicero/O'Banion → São Valentim → Inimigo Público nº 1 → Ness/Intocáveis → impostos 1931 → Atlanta/Alcatraz → sífilis/morte 1947. Nos clones do Outfit: Capone → Nitti → Accardo/Giancana → Las Vegas/Spilotro → Family Secrets.
- **Anedotas/números que 2+ repetem:** São Valentim (2122 N Clark, 7 mortos, "policiais falsos"), Torrio emboscado em 1925 e Capone aos 26, O'Banion na floricultura, Lexington/sala 430, US$ 100 milhões por ano, "preso por não pagar impostos" + 11 anos, Eliot Ness, Alcatraz, sífilis; Las Vegas: Siegel/Flamingo, Rosenthal e o Stardust, Spilotro no milharal (filme *Casino*); Giancana: Sinatra/Kennedy/Exner.
- **Tese da manada a não usar como fecho:** "o governo aprendeu a pegar o chefe pelo dinheiro / impostos" (Archive, Fuse Room, Era) e "Capone, o gánster mais famoso". O nosso fio usa papéis de dinheiro como **objetos de cada expediente**, mas o fecho não é "o fisco venceu": é "a empresa sobreviveu ao rosto".

## Ângulos propostos
1. **"La mafia que siguió sin Capone" (Outfit 1931–2007 por papéis de dinheiro)** — paga a demanda porque Capone abre o vídeo como o rosto que todos buscam (es: 2,6 mi, 1,1 mi, 305 mil) e o Outfit é "a mafia de Al Capone" · cabe na forma porque cada expediente é **um papel/objeto datado** (o funeral de 1920, a troca do júri, o pacote do Waldorf, a liberdade de 1947, o patrimônio do capitão Gilbert, a declaração do Mercedes, o suplemento *Parade*, o rancho de Cuernavaca, o empréstimo de US$ 62,75 mi, os cadernos de DeLuna, o Livro Negro de Nevada, o anúncio de Lombardo, as fitas de Milan) · fontes: Comitê Church 1975, TIME 1941/1960/1986, US v. DeLuna 1985, DOJ N.D. Ill. 2005–2009, Mob Museum, Russo *The Outfit*, Prologue/NARA · ninguém da manada faz porque a manada es é 100% biografia de Capone que termina em 1947; os clones en do Outfit (6,9 mil e 493 views) contam chefes e tiros, e não aparecem para o público es.
2. **"Capone en América Latina"** (Havana 1928, Palm Island, a testemunha no Uruguai) — fonte fraca (Havana só fontes secundárias média-baixa) e o Uruguai é de Rastrivo.
3. **"El jefe que nunca durmió en una celda" (Accardo como fio)** — forte, mas a tese já é de Franzese ("Why Tony Accardo Survived…", 469 mil) e Chicago Mob Stories ("…Without Ever Being Seen").

## Escolhido: 1 — justificativa
É o único que bate a cota com fontes primárias sólidas (Church, TIME, decisões judiciais), cumpre o recorte da pauta ("o Outfit como ORGANIZAÇÃO que durou 70 anos além de Capone") e dá um hook que nenhum vídeo da manada usa (Kansas City, 14/02/1979: cadernos do skim com destino Chicago, 50 anos exatos depois de São Valentim). O ângulo América Latina entra em 2 expedientes com fonte (Cuba/CIA 1960–63 e o exílio de Giancana em Cuernavaca 1966–74): é desvio consciente do "fio AL" da bíblia, que pede AL "sempre que houver fato real com fonte" (precedente: 022).

## Anedotas e dados próprios previstos (fora da manada) — meta da bíblia: ≥ 50% dos expedientes
| anedota/dado | fonte | aparece em alguma transcrição/descrição da manada? |
|---|---|---|
| Hook: cadernos de DeLuna nos dutos (14/02/1979), chefes em código, destino Chicago | US v. DeLuna 1985; Time 03/02/1986; LVRJ | não |
| Funeral de Colosimo: 5.000 pessoas, 3 juízes, 8 vereadores e 1 deputado no caixão (1920) | Chicago Tribune 1987 (via Wikipedia); Bergreen | não (Colosimo só como "origem" na descrição de History Latinoamérica) |
| Troca do painel de jurados pelo juiz Wilkerson (06/10/1931) | Prologue/NARA 2011; Mob Museum | não confirmado (o "juicio de 1931" é capítulo de La Era del Hampa: abrir pela troca do júri, não pelo livro) |
| Pacote de US$ 50 mil de Schenck no Waldorf-Astoria; estúdios pagam US$ 50 mil/ano | TIME 1941; Mob Museum | não |
| Liberdade condicional de 13/08/1947 e o prefeito mandando-os ficar fora da cidade | Mob Museum; inquérito do Congresso 1947 | não |
| Capitão "Tubbo" Gilbert no Kefauver (1950): "no, no es legal" + patrimônio | Relatório Kefauver 1951 | não |
| Mercedes SL 300 de Accardo e as 3.500 tavernas (1960–62) | TIME 21/11/1960; 298 F.2d 133 | não |
| "Sam Gold" descoberto pelo suplemento *Parade*; grampo de Las Vegas 31/10/1960; pílulas | Comitê Church 1975 | não confirmado (CIA/Giancana em Cruzada Hostil, sem transcrição: abrir pela revista) |
| Cuernavaca 1966–74 e a deportação noturna de jul/1974 | Russo; Mob Museum; FBI | não |
| Empréstimo de US$ 62,75 mi do fundo dos Teamsters à Argent (1974) | Pileggi; Senado; LVRJ | não confirmado (Life Through Time cita Glick como "straw man") |
| Livro Negro de Nevada: Spilotro entra em 02/12/1978 e sai em 21/10/1986 | Nevada Gaming Commission; LVRJ | não (o milharal é consenso: 1 frase) |
| Anúncio de Lombardo nos jornais (dez/1992) | Chicago Tribune 1992 | não |
| Fitas de Milan (Frank Jr. grava o pai) e Lombardo preso ao ir ao dentista (13/01/2006) | DOJ N.D. Ill.; Coen *Family Secrets* | não confirmado (Family Secrets nos clones en, sem transcrição) |

## Ordem prevista dos capítulos (≠ da manada) e onde o ângulo aparece no hook
Hook (Kansas City 1979: os cadernos; "Capone llevaba treinta y dos años muerto. Su organización seguía cobrando."; "Esta es TODA la historia del Outfit de Chicago, la mafia de Al Capone. Y de cómo, sin él, llegó a Hollywood, a la CIA y a Las Vegas.") → 1 El Funeral (1920; Torrio herda; Capone em 1925 em 1 frase) → 2 El Jurado (1931: a troca do júri; livro e 11 anos em 2 frases; Nitti assume) → 3 El Paquete (Hollywood) → 4 La Estación? / El Tren (Nitti, 19/03/1943) → 5 La Libertad (1947) → 6 El Capitán (Kefauver 1950) → 7 El Mercedes (Accardo) → 8 La Revista (CIA/Cuba) → 9 El Rancho (Cuernavaca; Giancana 1975; Roselli 1976) + CTA → 10 El Préstamo (Teamsters/Argent) → 11 Los Cuadernos (volta ao hook; Strawman 1986) → 12 El Libro Negro (Spilotro) → 13 El Anuncio / Las Cintas (Lombardo 1992 → Family Secrets 2007) → Cierre "La Cuenta" (o Outfit segundo a Chicago Crime Commission/NBC Chicago 2026; os cadernos).
Próprios previstos: hook + exp. 1, 3, 5, 6, 7, 9, 10, 11, 12, 13 = **≥ 10 de 13 (77%)** (consenso inevitável comprimido: Capone em 1931, Nitti 1943, a CIA abre pela revista).

## Adendo (06/12/2026, ~22:30): transcrições obtidas e lição do crivo de ângulo
- O `manada.py transcrever` voltou a funcionar: 17 transcrições em `ref/manada-*.txt` (es + en, incluindo os clones do Outfit `C_HzoqE9KTw` e `t4wcmo46lmI` e o Rastrivo `3S6qWYWTpNU`). O detector rodou contra todas (v2: 2/100).
- As transcrições mostraram que os clones en **também** contam a sobrevivência do Outfit (Capone → Nitti → Accardo/Giancana → Las Vegas → Family Secrets): o recorte "70 anos sem Capone" não basta como ângulo. O que diferencia é o fio dos **papéis datados** (cada expediente abre num documento) e as cenas próprias; ver `roteiro-crivo/crivo-angulo-r1.md` (reprovado) e `-r2.md` (aprovado).
