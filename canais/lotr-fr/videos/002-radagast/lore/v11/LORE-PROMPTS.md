# Portão de lore: prompts

- Cenas: `canais/lotr-fr/videos/002-radagast/cenas.json` · canal `lotr-fr` · 34 fichas em `canais/lotr-fr/biblia/canon/` · juiz `claude-sonnet-5-5` (API) · custo US$ 0.057 · 04/12/2026 18:07 · `tools/lore_check.py prompts`
- Resultado: passa 0 · corrigir 0 · bloqueio 1
- **Fichas faltando (BLOQUEIO até criar em `biblia/canon/`, com fonte):** Carcharoth, Silmaril
- Fichas recomendadas (entidade só de fundo, não bloqueia): Ard-galen

| Cena | Nota | Veredito | Entidades | Problema |
|---|---|---|---|---|
| I032 | 6 | bloqueio | angband, beren, huan, luthien, thangorodrim | Beren: mão direita segurando o Silmaril, braço ferido apenas sugerido (manga rasgada, braço sob a capa), aspecto cansado de homem mortal, cabelo escuro; Lúthien: vestido azul como o céu e manto com flores douradas, ou o disfarce de pele de morcego; cabelo escuro e aparência élfica; Angband: portão como grande entrada de túnel sob as montanhas, com fumaça, escuridão e ferro; a planície é Ard-galen, com imundície e desolação; Thangorodrim: rochedo ou precipício na face; céu escurecido, sujo e escuro no norte; Carcharoth: lobo monstruoso com descrição própria (pelo e presas), em fúria no limiar; Fuga de Beren e Lúthien do portão com Carcharoth ainda no limiar: no livro, Carcharoth está na porta quando eles saem, e Beren perde a mão ao enfrentá-lo ali. O prompt mostra o lobo ao longe e o Silmaril como 'brilho estelar' solto, sem que Beren o segure. É ambíguo e pode induzir Silmaril nas mãos de Lúthien ou fuga sem o ferimento.; Beren aparece como 'homem cambaleante' genérico, sem o Silmaril na mão direita e sem o braço sugerido; Lúthien aparece com 'manto escuro' genérico, o que pode gerar elfa genérica sem azul e flores; Portão 'plain dark iron gate' num penhasco liso: o livro põe a entrada num grande túnel sob as montanhas, e um portão solto em penhasco pode virar fortaleza ao ar livre; Cena de fuga a pé: no livro, depois do ferimento, Thorondor e as águias os levam, mas a fuga a pé na saída do portão é compatível com o texto |

## Cena I032 · bloqueio (6/10)

Os três picos de cinza e escória com fumaça e a planície cinzenta estão corretos (fichas thangorodrim e angband). Falta descrever o obrigatório de Beren e Lúthien, o Silmaril e o túnel do portão. Carcharoth, entidade central da cena, não tem ficha no índice, então o veredito é bloqueio: sem ficha, o lobo, a mordida e o Silmaril ficam por conta da memória do livro, que usei só para os trechos abaixo. Pelo livro (cap. 19, memória), Carcharoth está no limiar de Angband quando eles saem, o que sustenta o prompt corrigido.

**Falta do obrigatório:**
- Beren: mão direita segurando o Silmaril, braço ferido apenas sugerido (manga rasgada, braço sob a capa), aspecto cansado de homem mortal, cabelo escuro
- Lúthien: vestido azul como o céu e manto com flores douradas, ou o disfarce de pele de morcego; cabelo escuro e aparência élfica
- Angband: portão como grande entrada de túnel sob as montanhas, com fumaça, escuridão e ferro; a planície é Ard-galen, com imundície e desolação
- Thangorodrim: rochedo ou precipício na face; céu escurecido, sujo e escuro no norte
- Carcharoth: lobo monstruoso com descrição própria (pelo e presas), em fúria no limiar

**Induz ao proibido / contradiz o livro:**
- Fuga de Beren e Lúthien do portão com Carcharoth ainda no limiar: no livro, Carcharoth está na porta quando eles saem, e Beren perde a mão ao enfrentá-lo ali. O prompt mostra o lobo ao longe e o Silmaril como 'brilho estelar' solto, sem que Beren o segure. É ambíguo e pode induzir Silmaril nas mãos de Lúthien ou fuga sem o ferimento.
- Beren aparece como 'homem cambaleante' genérico, sem o Silmaril na mão direita e sem o braço sugerido; Lúthien aparece com 'manto escuro' genérico, o que pode gerar elfa genérica sem azul e flores
- Portão 'plain dark iron gate' num penhasco liso: o livro põe a entrada num grande túnel sob as montanhas, e um portão solto em penhasco pode virar fortaleza ao ar livre
- Cena de fuga a pé: no livro, depois do ferimento, Thorondor e as águias os levam, mas a fuga a pé na saída do portão é compatível com o texto

**Sem ficha:** Carcharoth, Ard-galen (fundo), Silmaril

Prompt original:
```
Romantic 19th-century oil painting, night, extreme wide shot of the First Age: the three towering black peaks of Thangorodrim, mountains of ash and slag pouring dark smoke, and beneath them the plain dark iron gate of Angband glowing faintly red, set in a sheer cliff above a desolate ash-grey plain. On the vast plain, very small and far from the camera, two tiny figures flee away from the gate: a man stumbling and a slender woman with long dark hair in a dark cloak supporting him; a faint white starlike glimmer near them. Far behind them, on the threshold of the gate, the dark silhouette of a monstrous wolf larger than a horse. Everything at great distance, no detail of faces, no wound, no blood, no text, no letters, no frame, no film or actor likeness
```
Prompt corrigido sugerido:
```
Romantic 19th-century oil painting, night, extreme wide shot of the First Age: the three towering black peaks of Thangorodrim, artificial mountains of ash and slag with dense dark foul smoke pouring from their summits into a darkened northern sky, and beneath them a sheer black cliff face with a huge dark iron-bound gate opening into a tunnel under the mountains, glowing faintly red from fire within. Before it a vast desolate plain of grey ash and filth, no vegetation. Very small and far from the camera, two figures at the edge of the plain just outside the gate: a weary dark-haired mortal man in torn, rough hunter's clothes, his right hand raised holding a tiny radiant white-silver star-like jewel, his other arm half hidden under his cloak (wound only suggested, no blood), and beside him a slender elf-maiden with long dark hair, in a long sky-blue gown and a mantle embroidered with small golden flowers, the dark bat-skin disguise cast off at her feet. On the threshold of the gate behind them, the huge dark silhouette of a monstrous wolf, far larger than a horse, with bristling fur and bared fangs, in wrath. Everything at great distance, no detail of faces, no gore, no blood, no text, no letters, no frame, no film or actor likeness
```
