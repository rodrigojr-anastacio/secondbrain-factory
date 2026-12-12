import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { loadFont as loadElite } from '@remotion/google-fonts/SpecialElite';
import { loadFont as loadBebas } from '@remotion/google-fonts/BebasNeue';
import { loadFont as loadMarker } from '@remotion/google-fonts/PermanentMarker';

// Repost 12/12/2026, rodada 2 (correções do crivo r1, repost-2026-12-12/CRIVO.md): 3 thumbs, 3 padrões visuais, 3 tratamentos de texto.
// A objeto-simbolo (microfone na selva = thumb de 14/11, CTR 7,34%: CIA preto + sello vermelho FALSA)
// B emblema sobre mapa (selo da CIA carimbado em tinta azul sobre a América Central e o Caribe: CIA em tinta azul, sem lista de países)
// C cena-acao (rebelde guatemalteco + sombra gigante de exército no muro: CIA cor papel sobre a sombra + ¿MILES? manuscrito ocre)
// Versão r1 (selo em ardósia + GUATEMALA/CUBA·CHILE; Fidel + 8 PLANES) está no git (commit 9d04e19 ou anterior).
const elite = loadElite('normal', { weights: ['400'], subsets: ['latin', 'latin-ext'] });
const bebas = loadBebas('normal', { weights: ['400'], subsets: ['latin', 'latin-ext'] });
const marker = loadMarker('normal', { weights: ['400'], subsets: ['latin'] });
const MARKER = `${marker.fontFamily}, 'Comic Sans MS', cursive`;
const TYPE = `${elite.fontFamily}, 'Courier New', monospace`;
const DISPLAY = `${bebas.fontFamily}, Impact, sans-serif`;
const PAPEL = '#E9DFC9', ROJO = '#B3261E', TINTA = '#1A1A1A', PASTA = '#C8A46A';

const Aba = () => (
  <div style={{ position: 'absolute', right: 34, top: 0, background: PASTA, padding: '12px 26px 10px', borderRadius: '0 0 14px 14px',
    fontFamily: TYPE, fontSize: 28, color: TINTA, letterSpacing: 2, boxShadow: '4px 5px 0 rgba(0,0,0,.5)' }}>EXPEDIENTE Nº 001</div>
);

const NAVY = '#1C2D5A', OCRE = '#E8B23A';

export const ThumbRepost = ({ variante = 'A' }) => {
  if (variante === 'A') return (
    <AbsoluteFill style={{ background: PAPEL }}>
      <Img src={staticFile('B1.jpg')} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
      <div style={{ position: 'absolute', right: 70, top: 120, width: 520, textAlign: 'center', fontFamily: DISPLAY, fontSize: 380,
        lineHeight: 0.9, color: TINTA, letterSpacing: 10 }}>CIA</div>
      <div style={{ position: 'absolute', left: 285, top: 295, transform: 'rotate(-8deg)', border: `7px solid ${ROJO}`, outline: `3px solid ${ROJO}`,
        outlineOffset: 5, padding: '6px 26px 0', fontFamily: DISPLAY, fontSize: 92, color: ROJO, letterSpacing: 4, background: 'rgba(233,223,201,.92)' }}>FALSA</div>
      <Aba />
    </AbsoluteFill>
  );
  if (variante === 'B') return (
    <AbsoluteFill style={{ background: '#9DB3C2' }}>
      <Img src={staticFile('B2.jpg')} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
      <div style={{ position: 'absolute', right: 40, top: 250, width: 560, textAlign: 'center', fontFamily: DISPLAY, fontSize: 400,
        lineHeight: 0.9, color: NAVY, letterSpacing: 12, transform: 'rotate(-4deg)',
        WebkitTextStroke: `4px ${NAVY}`, textShadow: `0 0 18px rgba(240,230,205,.9), 0 0 4px rgba(240,230,205,1)` }}>CIA</div>
      <Aba />
    </AbsoluteFill>
  );
  return (
    <AbsoluteFill style={{ background: '#E6DCC6' }}>
      <Img src={staticFile('C2.jpg')} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
      <div style={{ position: 'absolute', right: 50, top: 150, width: 560, textAlign: 'center', fontFamily: DISPLAY, fontSize: 320,
        lineHeight: 0.9, color: PAPEL, letterSpacing: 10, WebkitTextStroke: `5px ${TINTA}`, textShadow: '0 8px 0 rgba(0,0,0,.6)' }}>CIA</div>
      <div style={{ position: 'absolute', right: 90, top: 440, transform: 'rotate(-7deg)', fontFamily: MARKER, fontSize: 128,
        color: OCRE, WebkitTextStroke: `3px ${TINTA}`, textShadow: '0 6px 0 rgba(0,0,0,.65)' }}>¿MILES?</div>
      <Aba />
    </AbsoluteFill>
  );
};
