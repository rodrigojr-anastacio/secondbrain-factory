import { loadFont as loadCinzel } from '@remotion/google-fonts/Cinzel';
import { loadFont as loadCormorant } from '@remotion/google-fonts/CormorantGaramond';
import { loadFont as loadMedieval } from '@remotion/google-fonts/MedievalSharp';
import { loadFont as loadUncial } from '@remotion/google-fonts/UncialAntiqua';
import { loadFont as loadFell } from '@remotion/google-fonts/IMFellEnglish';

const sub = { subsets: ['latin'] };
const cinzel = loadCinzel('normal', { weights: ['400', '700'], ...sub });
const cormorant = loadCormorant('normal', { weights: ['600', '700'], ...sub });
const medieval = loadMedieval('normal', sub);
const uncial = loadUncial('normal', sub);
const fell = loadFell('italic', sub);

// Fonte dos cartões de citação (escolha 04/12/2026, biblia/visual.md): MedievalSharp no texto, Uncial Antiqua só nos ornamentos «», IM Fell English itálico na fonte da obra.
export const F = {
  titulo: `${cinzel.fontFamily}, serif`,
  corpo: `${cormorant.fontFamily}, serif`,
  citacao: `${medieval.fontFamily}, serif`,
  ornamento: `${uncial.fontFamily}, serif`,
  obra: `${fell.fontFamily}, serif`,
};
export const C = { ouro: '#d9a94a', creme: '#f6ecd6', escuro: '#15100a', verde: '#7fb069', vermelho: '#b23a2c', azul: '#6f9bd1', pergaminho: '#e6d6b2' };
export const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' };
