import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { TYPE, DISPLAY, PAPEL, ROJO, TINTA, PASTA } from './Video.jsx';

// 012 El MI6. 3 conceitos DIFERENTES (EMBALAGEM.md, crivo r3), nenhuma com a sigla "MI6":
// A (objeto-simbolo): máquina de escrever sozinha no cone de luz; sello vermelho "NUEVA YORK" no terço direito (tipo: rótulo de lugar).
// B (rosto-emocao, teste "personagem do tema"): Roosevelt aos microfones com a folha riscada; "¿SABÍA?" cor papel sobre carimbo vermelho (tipo: pergunta).
// C (mapa-lugar): o mapa forjado em 5 blocos, pena terminando uma fronteira; "14 → 5" cor papel sobre a mesa escura (tipo: número).
const Aba = () => (
  <div style={{ position: 'absolute', right: 34, top: 0, background: PASTA, padding: '14px 28px 12px', borderRadius: '0 0 14px 14px',
    fontFamily: TYPE, fontSize: 30, color: TINTA, letterSpacing: 2, boxShadow: '4px 5px 0 rgba(0,0,0,.5)' }}>EXPEDIENTE Nº 012</div>
);

const Carimbo = ({ txt, fs, rot, pos }) => (
  <div style={{ position: 'absolute', transform: `rotate(${rot}deg)`, background: ROJO, border: `6px solid ${ROJO}`, outline: `3px solid ${PAPEL}`, outlineOffset: -14,
    padding: '10px 34px 4px', fontFamily: DISPLAY, fontSize: fs, color: PAPEL, letterSpacing: 4, whiteSpace: 'nowrap', boxShadow: '6px 8px 0 rgba(0,0,0,.5)', ...pos }}>{txt}</div>
);

const A = () => (
  <AbsoluteFill style={{ background: '#2E3A46' }}>
    <Img src={staticFile('img/thumb-A.jpg')} style={{ position: 'absolute', width: '100%', height: '100%', objectFit: 'cover' }} />
    <Aba />
    <Carimbo txt="NUEVA YORK" fs={118} rot={-6} pos={{ right: 36, top: 330 }} />
  </AbsoluteFill>
);

const B = () => (
  <AbsoluteFill style={{ background: '#2a2f36' }}>
    <Img src={staticFile('img/thumb-B.jpg')} style={{ position: 'absolute', width: '100%', height: '100%', objectFit: 'cover' }} />
    <Aba />
    <Carimbo txt="¿SABÍA?" fs={160} rot={-5} pos={{ right: 36, top: 110 }} />
  </AbsoluteFill>
);

const C = () => (
  <AbsoluteFill style={{ background: '#1d1712' }}>
    <Img src={staticFile('img/thumb-C.jpg')} style={{ position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', transform: 'translateX(-140px)' }} />
    <Aba />
    <div style={{ position: 'absolute', right: 30, top: 260, width: 330, textAlign: 'center', fontFamily: DISPLAY, fontSize: 118, lineHeight: 1, color: PAPEL,
      letterSpacing: 2, whiteSpace: 'nowrap', textShadow: '0 7px 0 rgba(0,0,0,.75), 0 0 28px rgba(0,0,0,.7)' }}>14 → 5</div>
  </AbsoluteFill>
);

// REPOST 12/12/2026 (repost-2026-12-12/PROPOSTA.md): RA rosto-emocao (agente de smoking + Union Jack, "MI6" cor papel),
// RB conflito-xvy (mãos passam o envelope sobre Union Jack | Stars and Stripes, "MI6" carimbado no envelope),
// RC antes-depois (a mesma mesa 1909 vazia × 1941 coberta de papéis forjados; aba datilografada "MI6" + etiquetas 1909/1941).
const rimg = (n, st = {}) => <Img src={staticFile(`img/repost-${n}.jpg`)} style={{ position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', ...st }} />;

const RA = () => (
  <AbsoluteFill style={{ background: '#1d232b' }}>
    {rimg('rA')}
    <div style={{ position: 'absolute', right: 0, top: 0, width: 700, height: 720, background: 'linear-gradient(90deg, rgba(20,26,33,0) 0%, rgba(20,26,33,.72) 38%, rgba(20,26,33,.82) 100%)' }} />
    <div style={{ position: 'absolute', right: 60, top: 150, fontFamily: DISPLAY, fontSize: 400, lineHeight: 0.9, color: PAPEL, letterSpacing: 8,
      textShadow: '10px 12px 0 rgba(0,0,0,.6)' }}>MI6</div>
    <Aba />
  </AbsoluteFill>
);

const RB = () => (
  <AbsoluteFill style={{ background: '#2a2f36' }}>
    {rimg('rB')}
    <div style={{ position: 'absolute', left: RB_X, top: RB_Y, transform: 'rotate(-8deg)', border: `10px solid ${ROJO}`, borderRadius: 10, padding: '6px 34px 0',
      fontFamily: DISPLAY, fontSize: 190, lineHeight: 1, color: ROJO, letterSpacing: 10, opacity: 0.93, mixBlendMode: 'multiply' }}>MI6</div>
  </AbsoluteFill>
);
const RB_X = 470, RB_Y = 260;

const RC = () => (
  <AbsoluteFill style={{ background: '#1d1712' }}>
    <div style={{ position: 'absolute', left: 0, top: 0, width: 640, height: 720, overflow: 'hidden' }}>{rimg('rC1', { width: 1280, left: -320 })}</div>
    <div style={{ position: 'absolute', left: 640, top: 0, width: 640, height: 720, overflow: 'hidden' }}>{rimg('rC2', { width: 1280, left: -320 })}</div>
    <div style={{ position: 'absolute', left: 634, top: 0, width: 12, height: 720, background: TINTA }} />
    <div style={{ position: 'absolute', left: 440, top: 0, width: 400, background: PASTA, padding: '18px 0 10px', borderRadius: '0 0 18px 18px', textAlign: 'center',
      fontFamily: TYPE, fontSize: 150, lineHeight: 1, color: TINTA, letterSpacing: 6, boxShadow: '6px 8px 0 rgba(0,0,0,.5)' }}>MI6</div>
    <div style={{ position: 'absolute', left: 40, bottom: 34, background: PAPEL, padding: '6px 22px 2px', fontFamily: TYPE, fontSize: 84, color: TINTA, transform: 'rotate(-3deg)', boxShadow: '5px 6px 0 rgba(0,0,0,.5)' }}>1909</div>
    <div style={{ position: 'absolute', right: 40, bottom: 34, background: PAPEL, padding: '6px 22px 2px', fontFamily: TYPE, fontSize: 84, color: TINTA, transform: 'rotate(3deg)', boxShadow: '5px 6px 0 rgba(0,0,0,.5)' }}>1941</div>
  </AbsoluteFill>
);

const VAR = { A: () => <A />, B: () => <B />, C: () => <C />, RA: () => <RA />, RB: () => <RB />, RC: () => <RC /> };
export const Thumbnail = ({ variante = 'A' }) => (VAR[variante] || VAR.A)();
