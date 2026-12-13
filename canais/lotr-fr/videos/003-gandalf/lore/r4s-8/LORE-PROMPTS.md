# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/003-gandalf/cenas.json` · canal `lotr-fr` · 62 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-sonnet-5-5` (API) · custo US$ 0.042 · 12/12/2026 21:39 · `tools/lore_check.py prompts`
- Resultado: passa 0 · corrigir 1 · bloqueio 0
- Fichas recomendadas (entidade só de fundo, não bloqueia): Scadufax (Gripoil)

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I123 | 8 | corrigir | cirdan, gandalf, hobbits, mithlond | Círdan: olhos brilhantes como estrelas ("keen as stars"), aparência velha e grisalha, e que ele recebe a comitiva nos portões e a conduz ao cais; Mithlond: montanhas ao redor do firth descritas de forma visível; outros navios élficos cinzentos ancorados; Hobbits: Frodo com a mão ferida, dedo perdido, mão escondida ou sem destaque; aparência cansada pós-guerra; Sam presente (comitiva); Gandalf: olhos penetrantes sob sobrancelhas fundas (livre, mas o prompt cobre só o geral); Frodo "curly brown hair", "plain waistcoat and breeches" sem marca de ferimento: a ficha exige a mão ferida (dedo perdido) após o Orodruin; Frodo caminhando "toward him" sozinho sem Sam e sem comitiva: no livro Frodo chega com Sam, Merry e Pippin, que o acompanham aos Portos, e Bilbo também; Narya não deve aparecer em destaque (acerto do prompt: mãos escondidas nas mangas, coerente com N120/N121); a ficha de Mithlond pede Narya visível na mão, mas a narração manda adiar para N121, então manter escondido; Gandalf "holding a staff" com cavalo ao lado: tudo bem, mas o texto diz de pé ao lado do cavalo, ok; risco de induzir cajado de filme, evitar torcido |

## Cena I123 · corrigir (8/10)

O prompt acerta o essencial da ficha de Mithlond (firth estreito, cinza, crepúsculo de outono, navio branco, Gandalf de pé ao lado do grande cavalo cinzento) e de Gandalf (branco, cabelo de neve, mãos escondidas para não revelar Narya antes de N121). Falta descrever os olhos de Círdan e a condução da comitiva, a mão ferida de Frodo (hobbits), e incluir Sam e os companheiros que chegam juntos, além do cais com outros grey ships.

**Falta do obrigatório:**
- Círdan: olhos brilhantes como estrelas ("keen as stars"), aparência velha e grisalha, e que ele recebe a comitiva nos portões e a conduz ao cais
- Mithlond: montanhas ao redor do firth descritas de forma visível; outros navios élficos cinzentos ancorados
- Hobbits: Frodo com a mão ferida, dedo perdido, mão escondida ou sem destaque; aparência cansada pós-guerra; Sam presente (comitiva)
- Gandalf: olhos penetrantes sob sobrancelhas fundas (livre, mas o prompt cobre só o geral)

**Induz ao proibido / contradiz o livro:**
- Frodo "curly brown hair", "plain waistcoat and breeches" sem marca de ferimento: a ficha exige a mão ferida (dedo perdido) após o Orodruin
- Frodo caminhando "toward him" sozinho sem Sam e sem comitiva: no livro Frodo chega com Sam, Merry e Pippin, que o acompanham aos Portos, e Bilbo também
- Narya não deve aparecer em destaque (acerto do prompt: mãos escondidas nas mangas, coerente com N120/N121); a ficha de Mithlond pede Narya visível na mão, mas a narração manda adiar para N121, então manter escondido
- Gandalf "holding a staff" com cavalo ao lado: tudo bem, mas o texto diz de pé ao lado do cavalo, ok; risco de induzir cajado de filme, evitar torcido

**Sem ficha:** Scadufax (Gripoil) (fundo)

Prompt original:
```
the Grey Havens: a grey stone quay at the head of a long narrow firth enclosed by grey hills, grey ships, pale grey-silver light at the twilight of autumn: a white ship at the quay; Círdan, very tall with a long grey beard, leads the way; beside a great grey horse waits Gandalf the White, an old man in gleaming white robes with snow-white hair and a white cloak, holding a staff, seen small and from behind, face not visible, his hands hidden in his sleeves; Frodo, a small hobbit about three feet tall with curly brown hair and bare hairy feet, plain waistcoat and breeches, seen from behind, walks toward him; all small; no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
Prompt corrigido sugerido:
```
the Grey Havens at the twilight of autumn: a grey stone quay at the head of a long narrow firth enclosed by steep grey hills, several elven grey ships lying at anchor, pale grey-silver light, melancholy mood; a single white ship moored at the quay; Círdan, the Elven shipwright, very tall, old and grey with a long grey beard and keen star-bright eyes, in long grey robes, walks ahead leading a small company of travellers down to the quay from the havens' gates; beside a great grey horse stands Gandalf the White on foot, an old man in gleaming white robes with snow-white hair and a white cloak, leaning on a plain wooden staff, seen small and from behind, face not visible, his hands hidden in his sleeves; Frodo, a small hobbit about three feet tall with curly brown hair, bare large hairy feet, in a worn plain travelling cloak, thin and weary, his injured left hand held against his chest and hidden in his cloak, walks toward the white ship from behind, with Sam, a sturdy small hobbit, close beside him, and two more small hobbits following; all figures small in the landscape; no close-up of any face, faces generic; romantic 19th-century oil painting, no text, no letters, no frame, no blood, no film or actor likeness
```
