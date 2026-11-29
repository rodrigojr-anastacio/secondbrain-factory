# Identidade visual: Come Again? (@ComeAgainFiles), 29/11/2026

Marca genérica de espanto/incredulidade ("wait… that was real?"); a série "Pulled From Shelves" é só o 1º ângulo.

## Arquivos para subir (YouTube Studio → Personalização → Branding)
| Arquivo | O que é |
|---|---|
| `avatar-1.png` | **Recomendado.** "?" gigante tomate num balão de fala creme, sombra petróleo, raios tomate e brilhos mostarda. O mais legível a 98 px e combina com o banner-1 |
| `avatar-2.png` | TV de tubo mostarda com "?" na tela, fundo petróleo com retícula. Amarra no visual dos vídeos (TV retrô); a 98 px a TV fica pequena, mas o "?" ainda lê |
| `avatar-3.png` | Selo serrilhado tomate com monograma "CA?" e "COME AGAIN · FILES" no anel. O "CA?" lê a 98 px; o anel vira textura |
| `avatar-4.png` | **v2 (29/11):** o selo do avatar-3 **sem "FILES"**: "COME" em cima, "AGAIN" embaixo no anel e "?" grande no centro. Lê melhor a 98 px que o avatar-3 |
| `avatar-5.png` | **v2 (29/11):** logotipo escrito "Come / Again?" (Shrikhand, igual ao banner-1) em disco tomate com anel mostarda. É o mais "escrito" dos cinco; a 98 px lê, mas as letras ficam menores que o "?" do avatar-1 |
| `banner-1.jpg` | **Recomendado.** Placa tomate com "Come Again?" + "WAIT… THAT WAS REAL?" sobre raios creme/mostarda e doodles (?, TVs, polaroids, estrelas) fora da área segura |
| `banner-2.jpg` | Fundo petróleo, TV com "?" à esquerda, "Come Again?" + "The weird true stories behind everyday things." |
| `previa-avatares.jpg` | Avatares 1–5 em círculo, 300 px e 98 px reais |
| `previa-recortes.jpg` | Cada banner com TV (tudo), desktop (amarelo, 2560×423) e celular/área segura (verde, 1546×423), mais os recortes reais |

- Avatares 800×800 PNG; banners 2560×1440 JPG (< 1 MB; o script baixa a qualidade se passar). O script **falha** se algum texto sair da área segura 1546×423.
- **Taglines propostas:** "Wait… that was real?" (banner-1, curta, é a marca) e "The weird true stories behind everyday things." (banner-2, explica o canal).

## Paleta (retrô quente, anos 60–80)
| Nome | Hex | Uso |
|---|---|---|
| Creme | `#F4E8D0` | fundo claro, título sobre escuro |
| Tomate | `#E2452B` | "?" e placas, cor-assinatura |
| Mostarda | `#F2B33D` | TV, tagline, brilhos |
| Petróleo escuro | `#1E3D47` | fundo escuro, sombras |
| Petróleo médio | `#2F7F7A` | apoio, retícula |
| Tinta | `#14242A` | contornos |

Diferente do Dossier (tinta/carimbos), do historia-ptbr (bonequinhos) e do antigo Clearance (azul-noite/amarelo/ciano). Os vídeos da amostra usam roxo/magenta/azul-blueprint; ao criar a bíblia do canal, decidir se as vinhetas/cartão do item migram para esta paleta.

## Fontes (todas SIL Open Font License 1.1, em `fontes/`, licenças junto)
- **Shrikhand** (Jonny Pinhorn): título "Come Again?" e os "?" (display groovy anos 70). `OFL-Shrikhand.txt`
- **Bowlby One** (Vernon Adams): monograma "CA?" e anel do selo. `OFL-BowlbyOne.txt`
- **Righteous** (Astigmatic): taglines. `OFL-Righteous.txt`
Baixadas do repositório oficial `google/fonts` (pastas `ofl/`).

## Como foi feito / refazer
- 100% vetor em código (PIL): balão, TV, selo, raios, retícula e doodles desenhados no script; **nenhuma imagem gerada por IA**, nenhum logo/marca real, nenhum rosto. Custo: **US$ 0**.
- Refazer (a partir desta pasta): `~/workspace/fabrica-youtube/tools/.venv/bin/python tools/compor.py`. Cores, textos e tamanhos estão no topo e nas funções `avatar(n)` / `banner(n)`; os doodles do banner são aleatórios com semente fixa (troque `seed` para outro arranjo).
