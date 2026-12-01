import { continueRender, delayRender, staticFile } from 'remotion';

// Identidade visual do canal Come Again? (@ComeAgainFiles), série "Pulled From Shelves" (gabarito: amostra B2, 29/11/2026). Fontes locais em public/fonts (a imagem do Pod não tem @remotion/google-fonts).
// Paleta: "brinquedo saturado" sobre carvão. Ajustes em relação à proposta do brief (28/11/2026): + VERDE (✓ do CheckX)
// e CARVAO2 (fundo do gradiente). Regras: texto escuro (CARVAO) sobre AMARELO/CIANO/PAPEL; branco sobre o resto.
export const DISPLAY = 'Anton';             // números, cartão, rótulos grandes
export const COND = 'Barlow Condensed';     // rótulos, selos, legendas de dado
export const MONO = 'IBM Plex Mono';        // máquina de escrever, fichas, créditos
export const MAO = 'Permanent Marker';      // legenda manuscrita (polaroid). Apache 2.0, ver FONTES.md

export const CARVAO = '#15121C';
export const CARVAO2 = '#2A2138';
export const MAGENTA = '#FF3D8B';
export const CIANO = '#22D3EE';
export const AMARELO = '#FFD23F';
export const ROXO = '#7C4DFF';
export const VERMELHO = '#E63946';
export const BLUEPRINT = '#1E4FA3';
export const LINHA_BP = '#CFE8FF';
export const PAPEL = '#F4EBDD';
export const VERDE = '#2BC46B';
export const BRANCO = '#FFFFFF';
export const W = 1920;
export const H = 1080;

export const CORES = { magenta: MAGENTA, ciano: CIANO, amarelo: AMARELO, roxo: ROXO, vermelho: VERMELHO, blueprint: BLUEPRINT,
  papel: PAPEL, carvao: CARVAO, verde: VERDE, branco: BRANCO };
export const cor = (c, padrao = MAGENTA) => (!c ? padrao : CORES[c] || c);
const CLARAS = [AMARELO, CIANO, PAPEL, BRANCO, LINHA_BP].map((x) => x.toLowerCase());
export const textoSobre = (c) => (CLARAS.includes(String(cor(c)).toLowerCase()) ? CARVAO : BRANCO);

const FONTES = [
  ['Anton', 'Anton-Regular.ttf', '400'],
  ['IBM Plex Mono', 'IBMPlexMono-Medium.ttf', '400'],
  ['IBM Plex Mono', 'IBMPlexMono-Bold.ttf', '700'],
  ['Barlow Condensed', 'BarlowCondensed-SemiBold.ttf', '600'],
  ['Barlow Condensed', 'BarlowCondensed-Bold.ttf', '700'],
  ['Permanent Marker', 'PermanentMarker-Regular.ttf', '400'],
];
if (typeof document !== 'undefined' && !window.__fontesPFS) {
  window.__fontesPFS = true;
  const h = delayRender('fontes PFS');
  Promise.all(FONTES.map(([fam, arq, peso]) => {
    const f = new FontFace(fam, `url('${staticFile('fonts/' + arq)}') format('truetype')`, { weight: peso });
    return f.load().then((ok) => document.fonts.add(ok));
  })).then(() => continueRender(h)).catch((e) => { console.error(e); continueRender(h); });
}
