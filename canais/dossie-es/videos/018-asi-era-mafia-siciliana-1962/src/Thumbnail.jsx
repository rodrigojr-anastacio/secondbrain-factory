import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { TYPE, DISPLAY, PAPEL, ROJO, TINTA, PASTA } from './Video.jsx';

// 018 Mafia Siciliana (ramo biblia-ingreso). 3 conceitos DIFERENTES (EMBALAGEM.md, crivo r3):
// A (documento-evidencia): ficha de ingresso com foto 3x4; cabeçalho "MAFIA SICILIANA" e carimbo "ACEPTADO" compostos no código.
// B (objeto-simbolo): mão de velho de coppola estende a rosa de espinhos; "DILE QUE NO" em tira de papel + sello "MAFIA · SICILIA".
// C (cena-acao): velho de pé dita as regras a 3 sentados; carimbo "MAFIA SICILIANA".
const Aba = () => (
  <div style={{ position: 'absolute', right: 34, top: 0, background: PASTA, padding: '12px 24px 10px', borderRadius: '0 0 14px 14px',
    fontFamily: TYPE, fontSize: 26, color: TINTA, letterSpacing: 2, boxShadow: '4px 5px 0 rgba(0,0,0,.5)' }}>EXPEDIENTE Nº 018</div>
);

const Carimbo = ({ txt, fs, rot, pos }) => (
  <div style={{ position: 'absolute', transform: `rotate(${rot}deg)`, background: ROJO, border: `6px solid ${ROJO}`, outline: `3px solid ${PAPEL}`, outlineOffset: -14,
    padding: '10px 34px 4px', fontFamily: DISPLAY, fontSize: fs, color: PAPEL, letterSpacing: 4, whiteSpace: 'nowrap', boxShadow: '6px 8px 0 rgba(0,0,0,.5)', ...pos }}>{txt}</div>
);

const A = () => (
  <AbsoluteFill style={{ background: '#2E3A46' }}>
    <Img src={staticFile('img/thumb-A.jpg')} style={{ position: 'absolute', width: '100%', height: '100%', objectFit: 'cover' }} />
    <div style={{ position: 'absolute', left: 392, top: 200, width: 440, textAlign: 'center', fontFamily: DISPLAY, fontSize: 80, lineHeight: 1, color: TINTA, letterSpacing: 3,
      whiteSpace: 'nowrap', transform: 'rotate(-1.8deg)' }}>MAFIA SICILIANA</div>
    <Carimbo txt="ACEPTADO" fs={150} rot={-13} pos={{ left: 250, top: 400 }} />
    <Aba />
  </AbsoluteFill>
);

const B = () => (
  <AbsoluteFill style={{ background: '#2a2f36' }}>
    <Img src={staticFile('img/thumb-B.jpg')} style={{ position: 'absolute', width: '100%', height: '100%', objectFit: 'cover' }} />
    <div style={{ position: 'absolute', left: 770, top: 470, width: 470, padding: '8px 10px 18px', background: PAPEL, transform: 'rotate(-2deg)', boxShadow: '6px 8px 0 rgba(0,0,0,.55)', textAlign: 'center',
      fontFamily: TYPE, fontWeight: 700, color: TINTA, letterSpacing: 2, whiteSpace: 'nowrap' }}>
      <div style={{ fontSize: 96, lineHeight: 1.05 }}>DILE QUE</div>
      <div style={{ fontSize: 150, lineHeight: 0.95, color: ROJO }}>NO</div>
    </div>
    <Carimbo txt="MAFIA · SICILIA" fs={46} rot={-4} pos={{ right: 36, top: 36 }} />
  </AbsoluteFill>
);

const C = () => (
  <AbsoluteFill style={{ background: '#1d1d1a' }}>
    <Img src={staticFile('img/thumb-C.jpg')} style={{ position: 'absolute', width: '100%', height: '100%', objectFit: 'cover' }} />
    <Carimbo txt="MAFIA SICILIANA" fs={118} rot={-3} pos={{ left: 330, bottom: 26 }} />
  </AbsoluteFill>
);

export const Thumbnail = ({ variante = 'A' }) => (variante === 'B' ? <B /> : variante === 'C' ? <C /> : <A />);
