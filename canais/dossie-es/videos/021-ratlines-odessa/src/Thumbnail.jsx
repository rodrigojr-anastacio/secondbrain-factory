import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { TYPE, DISPLAY, PAPEL, ROJO, TINTA, PASTA } from './Video.jsx';

// 021 Ratlines/ODESSA. 3 conceitos DIFERENTES (EMBALAGEM.md, crivo r2):
// A (objeto-simbolo): maleta com etiquetas Cruz Roja + Argentina; sello "APÁTRIDA" (único com sello vermelho).
// B (documento-evidencia): página de passaporte argentino, escudo dominante; "RED NAZI" cor papel direto sobre a ardósia + campo "Nacido en: BUENOS AIRES".
// C (rosto-emocao): Perón de uniforme branco; tira datilografada preta sobre creme "«SOLDADOS»".
const Aba = () => (
  <div style={{ position: 'absolute', right: 34, top: 0, background: PASTA, padding: '14px 28px 12px', borderRadius: '0 0 14px 14px',
    fontFamily: TYPE, fontSize: 30, color: TINTA, letterSpacing: 2, boxShadow: '4px 5px 0 rgba(0,0,0,.5)' }}>EXPEDIENTE Nº 021</div>
);
const img = (n, st = {}) => <Img src={staticFile(`img/${n}.jpg`)} style={{ position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', ...st }} />;

const A = () => (
  <AbsoluteFill style={{ background: '#2E3A46' }}>
    {img('thumb-A')}
    <div style={{ position: 'absolute', left: 650, top: 260, transform: 'rotate(-7deg)', border: `10px solid ${ROJO}`, padding: '8px 34px 0', fontFamily: DISPLAY,
      fontSize: 140, color: PAPEL, background: ROJO, letterSpacing: 6, borderRadius: 10, whiteSpace: 'nowrap', boxShadow: '8px 9px 0 rgba(0,0,0,.45)' }}>APÁTRIDA</div>
    <Aba />
  </AbsoluteFill>
);

const B = () => (
  <AbsoluteFill style={{ background: '#2E3A46' }}>
    {img('thumb-B')}
    <div style={{ position: 'absolute', left: 190, top: 500, width: 380, whiteSpace: 'nowrap', transform: 'rotate(1.5deg)', fontFamily: TYPE, fontSize: 24, color: '#2b2418', lineHeight: 1.3, letterSpacing: 1 }}>
      Nacido en: <span style={{ fontWeight: 700, color: '#0b1a3a', background: 'rgba(11,26,58,.12)', padding: '0 4px' }}>BUENOS AIRES</span>
    </div>
    <div style={{ position: 'absolute', left: 700, top: 150, fontFamily: DISPLAY, fontSize: 250, lineHeight: 0.92, color: PAPEL, letterSpacing: 4, whiteSpace: 'nowrap',
      textShadow: '7px 8px 0 rgba(0,0,0,.75)' }}>RED<br />NAZI</div>
    <Aba />
  </AbsoluteFill>
);

const C = () => (
  <AbsoluteFill style={{ background: '#2E3A46' }}>
    {img('thumb-C')}
    <div style={{ position: 'absolute', left: 610, top: 270, transform: 'rotate(4deg)', background: PAPEL, padding: '18px 40px 10px', fontFamily: TYPE, fontWeight: 700, fontSize: 92,
      color: '#111', letterSpacing: 2, whiteSpace: 'nowrap', boxShadow: '8px 9px 0 rgba(0,0,0,.55)', border: '3px solid #5b4a33' }}>«SOLDADOS»</div>
    <Aba />
  </AbsoluteFill>
);

export const Thumbnail = ({ variante = 'A' }) => (variante === 'B' ? <B /> : variante === 'C' ? <C /> : <A />);
