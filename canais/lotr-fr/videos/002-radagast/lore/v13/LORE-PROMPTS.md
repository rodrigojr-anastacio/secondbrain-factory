# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/002-radagast/cenas.json` · canal `lotr-fr` · 36 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-sonnet-5-5` (API) · custo US$ 0.043 · 04/12/2026 18:08 · `tools/lore_check.py prompts`
- Resultado: passa 0 · corrigir 1 · bloqueio 0
- Fichas recomendadas (entidade só de fundo, não bloqueia): Ard-galen (planície de Anfauglith), Ered Engrin (Montanhas de Ferro)

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I032 | 7 | corrigir | angband, beren, carcharoth, luthien, silmarils, thangorodrim | Beren: Silmaril levado na mão direita (o prompt o esconde sob a capa, mas a ficha pede a mão direita com a joia brilhando através da carne; a mão ainda existe nesse momento, então 'braço escondido' é aceitável, mas a luz deve vir da mão fechada e não de 'um ponto no peito'); Lúthien: o traje deve ser azul como o céu limpo com manto bordado de flores douradas; o prompt cobre o azul e as flores, mas o 'dark mantle' por cima apaga o bordado, que é o traço central do traje; Angband: guarda do portão por Carcharoth e orcs, com ferro e escuridão, e interior em escadas labirínticas (só o portão basta em plano aberto); Beren: 'right arm hidden under his cloak held against chest' combinado com 'no severed hand' pode sugerir ferimento antes da hora; o ferimento deve ficar apenas sugerido por manga rasgada, e a mão ainda está inteira na fuga; Lúthien: o 'dark mantle' cobrindo o vestido apaga as flores douradas da ficha; ele deve ser aberto ou curto, para as flores aparecerem; Thangorodrim: 'a great dark iron gateway' dentro de um paredão é aceitável, mas 'sheer black cliff face' precisa ser a face do rochedo sob os picos, e não deve ser descrito como cume de neve ou vulcão; o fogo vermelho do portão é fraco e aceitável |

## Cena I032 · corrigir (7/10)

Thangorodrim está muito bem descrito (três picos de cinza e escória, fumaça densa, céu do norte escurecido, sem neve nem cone de lava) e a planície de Ard-galen devastada aparece, assim como Carcharoth no limiar, enorme, à distância e sem mordida, como pede a ficha. Os problemas são pequenos: Lúthien perde o bordado de flores douradas sob um manto escuro e o Silmaril de Beren precisa brilhar através da mão fechada (ficha silmarils), sem ser um ponto no peito. Corrijo também o gesto de fuga de Beren para sugerir cansaço sem ferida.

**Falta do obrigatório:**
- Beren: Silmaril levado na mão direita (o prompt o esconde sob a capa, mas a ficha pede a mão direita com a joia brilhando através da carne; a mão ainda existe nesse momento, então 'braço escondido' é aceitável, mas a luz deve vir da mão fechada e não de 'um ponto no peito')
- Lúthien: o traje deve ser azul como o céu limpo com manto bordado de flores douradas; o prompt cobre o azul e as flores, mas o 'dark mantle' por cima apaga o bordado, que é o traço central do traje
- Angband: guarda do portão por Carcharoth e orcs, com ferro e escuridão, e interior em escadas labirínticas (só o portão basta em plano aberto)

**Induz ao proibido / contradiz o livro:**
- Beren: 'right arm hidden under his cloak held against chest' combinado com 'no severed hand' pode sugerir ferimento antes da hora; o ferimento deve ficar apenas sugerido por manga rasgada, e a mão ainda está inteira na fuga
- Lúthien: o 'dark mantle' cobrindo o vestido apaga as flores douradas da ficha; ele deve ser aberto ou curto, para as flores aparecerem
- Thangorodrim: 'a great dark iron gateway' dentro de um paredão é aceitável, mas 'sheer black cliff face' precisa ser a face do rochedo sob os picos, e não deve ser descrito como cume de neve ou vulcão; o fogo vermelho do portão é fraco e aceitável

**Sem ficha:** Ard-galen (planície de Anfauglith) (fundo), Ered Engrin (Montanhas de Ferro) (fundo)

Prompt original:
```
Romantic 19th-century oil painting, night, extreme wide shot of the First Age: the three towering black peaks of Thangorodrim, artificial mountains of ash and slag, exceedingly lofty, dense dark foul smoke pouring from their summits and darkening the northern sky, no snow, no single lava cone. At their foot a sheer black cliff face, and in it a great dark iron gateway like the mouth of a tunnel driven beneath the mountains, glowing faintly red with fire from within, wreathed in smoke. Before it stretches a vast desolate plain of ash-grey dust, barren, with no vegetation. On the plain, very small and far from the camera, two tiny figures flee away from the gate: a weary dark-haired mortal man in a rough tattered hunter's cloak, stumbling, his right arm hidden under his cloak and held against his chest, from which a tiny white-gold starlike point of light shines through the cloth; supporting him a slender elfin woman with long dark hair, in a sky-blue gown with a few golden embroidered flowers under a dark mantle, seen from behind. Far behind them, on the threshold of the gate, the dark silhouette of a gigantic black wolf, much larger than a horse, with two faint ember-red eyes, standing in wrath and not yet pursuing. Everything at great distance, back or profile views only, no detail of faces, no wound, no blood, no severed hand, no text, no letters, no frame, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, night, extreme wide shot of the First Age: the three towering black peaks of Thangorodrim, artificial mountains of ash and slag, exceedingly lofty, dense dark foul smoke pouring from their summits and darkening the northern sky, no snow, no single conical lava volcano, no tower or castle on top. At their foot a sheer black cliff face, and in it a great dark iron gateway like the mouth of a tunnel driven beneath the mountains, glowing faintly red with fire from within, wreathed in smoke, no ornament, no gold. Before it stretches a vast desolate plain of ash-grey dust, barren, with no vegetation. On the plain, very small and far from the camera, two tiny figures flee away from the gate: a weary dark-haired mortal man in a rough tattered hunter's cloak, stumbling, torn sleeve, one hand held closed against his chest, a tiny white-gold starlike point of light shining through his clenched fingers as if through living flesh; supporting him a slender elfin woman with long dark hair, in a sky-blue gown with golden embroidered flowers visible on a dark mantle that hangs open at the sides, seen from behind. Far behind them, on the threshold of the gate, the dark silhouette of a gigantic black wolf, much larger than a horse, with two faint ember-red eyes, standing in wrath and not yet pursuing. Everything at great distance, back or profile views only, no detail of faces, no wound, no blood, no severed hand, no text, no letters, no frame, no film or actor likeness
```
