import { continueRender, delayRender, staticFile, interpolate, Easing } from 'remotion';

// Identidade do sensitive-en: tinta + aquarela escura, calmo. Paleta e tipografia (09/12/2026, amostra de movimento).
export const TINTA = '#1B2230';    // fundo de cartela (tinta azul-ardósia)
export const CREME = '#EDE6D8';    // texto
export const OCRE = '#C9962E';     // rótulo / destaque (mesma família do cardigã mostarda da Mira)
export const ARDOSIA = '#1E2A3A';  // sombras da gradação dos reais
export const SERIF = "'Cormorant Garamond', 'EB Garamond', Georgia, serif";
export const W = 1920;
export const H = 1080;

export const cl = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' };
export const suave = Easing.inOut(Easing.sin);
export const lin = (f, a, b, v0 = 0, v1 = 1, easing = suave) => interpolate(f, [a, b], [v0, v1], { ...cl, easing });
// opacidade de entrada/saída de um trecho de `dur` quadros (fade de `fi`/`fo` quadros)
export const fadeIO = (f, dur, fi = 15, fo = 15) => Math.min(fi ? lin(f, 0, fi) : 1, fo ? lin(f, dur - fo, dur, 1, 0) : 1);

// Fontes locais (o Pod de render não tem @remotion/google-fonts). Cormorant Garamond, SIL OFL 1.1 (google/fonts).
const FONTES = [
  ['Cormorant Garamond', 'CormorantGaramond-VF.ttf', '300 700', 'normal'],
  ['Cormorant Garamond', 'CormorantGaramond-Italic-VF.ttf', '300 700', 'italic'],
];
if (typeof document !== 'undefined' && !window.__fontesSens) {
  window.__fontesSens = true;
  const h = delayRender('fontes sensitive-en');
  Promise.all(FONTES.map(([fam, arq, peso, estilo]) => {
    const f = new FontFace(fam, `url('${staticFile('fonts/' + arq)}') format('truetype')`, { weight: peso, style: estilo });
    return f.load().then((ok) => document.fonts.add(ok));
  })).then(() => continueRender(h)).catch((e) => { console.error(e); continueRender(h); });
}
