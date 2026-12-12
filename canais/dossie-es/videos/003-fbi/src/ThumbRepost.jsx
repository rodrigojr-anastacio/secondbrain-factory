import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { TYPE, DISPLAY, PAPEL, ROJO, TINTA, PASTA } from './Video.jsx';

// Repost 12/12/2026 (repost-2026-12-12/PROPOSTA.md): 3 pares A/B/C, 3 tratamentos de texto diferentes.
// A rosto-emocao: Hoover em close à direita + "FBI" gigante cor papel sobre ardósia (sem sello).
// B documento-evidencia: pasta com a foto de MLK + "FBI" preto impresso no papel da página direita.
// C objeto-simbolo: distintivo federal + "FBI" diegético no disco do distintivo.
const ABA = (
  <div style={{ position: 'absolute', right: 34, top: 0, background: PASTA, padding: '10px 22px 8px', borderRadius: '0 0 12px 12px',
    fontFamily: TYPE, fontSize: 24, color: TINTA, letterSpacing: 2, boxShadow: '4px 5px 0 rgba(0,0,0,.5)' }}>EXPEDIENTE Nº 003</div>
);

const A = () => (
  <AbsoluteFill style={{ background: '#2E3A46' }}>
    <Img src={staticFile('img/repost-A.jpg')} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
    <div style={{ position: 'absolute', left: 40, top: 150, width: 560, textAlign: 'center', fontFamily: DISPLAY, fontSize: 400,
      lineHeight: 0.85, color: PAPEL, letterSpacing: 10, textShadow: '0 8px 0 rgba(0,0,0,.65), 0 0 40px rgba(0,0,0,.6)' }}>FBI</div>
    {ABA}
  </AbsoluteFill>
);

const B = ({ x = 700, y = 70, size = 330 }) => (
  <AbsoluteFill style={{ background: '#222' }}>
    <Img src={staticFile('img/repost-B.jpg')} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
    <div style={{ position: 'absolute', left: x, top: y, fontFamily: DISPLAY, fontSize: size, lineHeight: 0.85, color: TINTA,
      letterSpacing: 8, transform: 'rotate(-2deg)', textShadow: '0 0 2px rgba(0,0,0,.4)' }}>FBI</div>
    {ABA}
  </AbsoluteFill>
);

const C = ({ cx = 420, cy = 380, size = 210, cor = PAPEL }) => (
  <AbsoluteFill style={{ background: '#222' }}>
    <Img src={staticFile('img/repost-C.jpg')} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
    <div style={{ position: 'absolute', left: cx, top: cy, transform: 'translate(-50%, -50%)', fontFamily: DISPLAY, fontSize: size,
      lineHeight: 0.85, color: cor, letterSpacing: 6, textShadow: '0 4px 0 rgba(0,0,0,.55)' }}>FBI</div>
    {ABA}
  </AbsoluteFill>
);

export const ThumbRepost = ({ variante = 'A', ...p }) => (variante === 'B' ? <B {...p} /> : variante === 'C' ? <C {...p} /> : <A {...p} />);
