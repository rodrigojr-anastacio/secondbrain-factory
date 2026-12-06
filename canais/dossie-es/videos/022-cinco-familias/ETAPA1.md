# ETAPA 1 · dossie-es/022-cinco-familias · id 76 · 05/12/2026

## Números (estimados, `roteiro.py`)
- **1.947 palavras**, 62 blocos, hook + **11 expedientes** + cierre, **~13:44** de voz a WPS 2,38 (~14:01 com o CTA da HQ). Hook ~0:35 (frase-âncora N004 em ~0:26).
- Storyboard: **265 planos**, **177 imagens** no vídeo + 3 bases de thumb (**180** no `cenas.json`), reuso 33,2% (43,3% depois de 3:00; 0% antes), plano médio 3,11 s, 24 cortes no 1º minuto, 26 rótulos, **0 avisos**. Custo previsto das imagens: US$ 0 (Codex).

## Fio, ângulo e loops
- **Ângulo** (`ANGULO.md`): "El impuesto de la mafia". Hook = a fita de Scopo de 1983 ("Tienes que ver a cada Familia. Y te van a decir que no.").
- **Ordem final:** Hook → 1 El Club (0:35) → 2 La Ley (1:42) → 3 El Jaguar (2:56) → 4 La Acusación (4:02) → 5 El Libro (5:11) → 6 La Admisión (6:15) → 7 Los Cien Años (7:06) + CTA de inscrição (8:11) → 8 Las Ventanas (8:18) → 9 La Ropa (9:37) → 10 El Pescado (10:42) → 11 La Basura (11:48) → Cierre "La Frase" (12:55).
- **Loops pagos:** "cada Familia" (hook) → El Club e cierre; "cien años" (hook/thumb A) → N035; "el hombre de la cinta" (Scopo) volta em Club, Ley, Acusación e Cien Años; "la cúpula cayó, el impuesto siguió" (N037) → 4 negócios do último terço; cierre volta à frase da fita.
- **Mudanças em relação ao plano do ANGULO.md** (pedidas no crivo de ângulo r1): saíram "El Piquete" (Colombo) e "El Apartamento" (Gotti), por serem cenas da manada; entrou "Las Ventanas" (caso das janelas da Housing Authority, 1990–91; Gotti só como 1 frase); La Ley abre na Operação Genus, La Acusación na prisão de Scopo, El Libro na audiência de Tucson.

## Checagens
- **Revisão de fatos + nativa** (subagente Sonnet, `roteiro-crivo/REVISAO-fatos-nativa.md`): 3 altas e ~16 médias aplicadas (tese absoluta do cierre trocada, "juicio sobre concreto" com "en buena medida", Avellino = conspiração em 1994, licenças do Fulton como "medidas" antes do incêndio, "sospechas" em vez de "nunca se probó", cachorro atribuído à Fortune, tarifa como "casi a la mitad", 17–19 pessoas = "casi veinte", hook sem calco "de dos millones para arriba").
- **Detector de cópia** (`SIMILARIDADE.md`): **8/100** (máx. Fuse Room `3iSo73JX9j8`); r1 tinha dado 10/100.
- **Crivo de ângulo:** r1 REPROVADO (cota 42%, ordem do Fuse Room em Ley/Acusación/Cien Años/Apartamento, Piquete = Relato/Pioneros) → reescrita → **r2 APROVADO** (`CRIVO-ANGULO.md`; cota 8 de 11 = 73%). Ressalvas r2 aplicadas (piquete de Colombo fora de N013; "estaba en las librerías" trocado; janelas "según la fiscalía"; cierre sem "siguen existiendo").
- **CTA de inscrição** (`inscricao.py roteiro`):
```
CTA de inscrição · duração estimada 14:01.2 (CTA da HQ ATIVO antes de N025 em ~5:28.1)
  frase: {"bloco": "N038", "capitulo": "7. Los Cien Años", "ini_est": "8:27.6", "pct_est": 60.3, "dist_hq_est_s": 179.5, "duracao_est": "14:01.2"}
  lugares válidos (fim de capítulo → CTA): nenhum
  APROVADO
```
  Re-hook no bloco anterior (N037: "el impuesto se seguía cobrando en la calle…"). Bloco do CTA com 2 planos de reuso calmos, sem rótulo nem cartão.

## Checklist da bíblia
- Hook-anedota ≤ 35 s + "Esta es TODA la historia de…" ✔ · expedientes com título-objeto falado ✔ · cada expediente puxa o próximo (último bloco `ideia=True`) ✔ · presente histórico, números por extenso ✔ · acusações atribuídas ("según la acusación/la fiscalía") ✔ · vocabulário sem glamour ("asesinar") e o custo humano (Kubecka e o cunhado, N019) ✔ · lendas fora (Rico/*Little Caesar*, citação de Giuliani sobre o livro, Gigante de roupão) ✔ · cierre volta ao objeto do hook + aforismo + pergunta "Y tú…" + expediente da Cosa Nostra ✔ · sem América Latina (desvio declarado no `ANGULO.md`: sem fato com fonte) · título/descrição sem "asesinato/muerte" (títulos aprovados ok).

## Pendências para a etapa 2
- **Confirmar antes da voz, se possível:** "al menos un dólar por ventana / más de un millón de ventanas" e "dos consejeros (Genovese e Colombo)" (N040/N043) vêm de resumos de busca da UPI 24/09/1991 e Deseret/AP 19/10/1991 (páginas não abertas). Se não confirmar, trocar por "uno o dos dólares por ventana, según el analista Steven Malanga" e "dos jefes".
- Soltura de Bonanno ("en noviembre de 1986") só via Wikipedia/BOP.
- **Pronúncias (Fish):** Scopo, Salerno, Corallo, Avellino, Kubecka (KIU-bé-ka), Langella, Persico, Rastelli, Bonanno, Pistone, Dellacroce (não aparece), Morgenthau (MÓR-guen-tau), Giuliani (yu-li-Á-ni), Browning-Ferris, Tin Building, S&A Concrete ("ese y a"), Transit-Mix, RICO (RÍ-co), Genus (YÍ-nus), Blakey (BLÉI-ki), Webster, Cowan (KÁ-uan), Benedetto, Savino, Gotti, Fulton, Raab (RAB), Jacobs (YÉI-cobs). Testar o bloco do hook primeiro.
- Mapas: nenhum. Rótulos com nomes de pessoas (26) no código.
- Thumbs: prévias 320×180 da A ("MAFIA" ≥ ~18 px; cadeira presa, não pedestal) e da B (5 prédios visíveis, ilha reconhecível), exigência do crivo r3.
