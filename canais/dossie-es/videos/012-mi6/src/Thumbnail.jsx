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

// REPOST 12/12/2026 · rodada 2 (repost-2026-12-12/PROPOSTA.md, correções do CRIVO.md r1). Ordem nova: o antigo B virou A.
// RA antes-depois: esquerda clara (1909, parede quase branca, mesa vazia só com o diário) × direita escura (cone de luz sobre o mapa forjado dominante); divisória cor papel nítida; aba datilografada "MI6".
// RB documento-evidencia: envelope ABERTO sobre a Union Jack, lacre partido, o mapa da América do Sul saindo; EUA só numa faixa apagada à direita; "MI6" carimbado ~2× maior (sello vermelho diegético).
// RC rosto-emocao: oficial de terno anos 40, chapéu na mão, passaporte britânico aberto junto ao rosto (cobertura "control de pasaportes", 3:37–3:44), Union Jack gasta; "MI6" gigante cor papel.
const rimg = (n, st = {}) => <Img src={staticFile(`img/repost-${n}.jpg`)} style={{ position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', ...st }} />;

const RA = () => (
  <AbsoluteFill style={{ background: '#0d0d0d' }}>
    <div style={{ position: 'absolute', left: 0, top: 0, width: 640, height: 720, overflow: 'hidden' }}>{rimg('r2oficina', { width: 1280, height: 720, left: -410, top: 0 })}</div>
    <div style={{ position: 'absolute', left: 640, top: 0, width: 640, height: 720, overflow: 'hidden' }}>{rimg('r2mapa', { width: 1280, height: 720, left: -200, top: 0 })}
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse 62% 58% at 52% 58%, rgba(0,0,0,0) 40%, rgba(0,0,0,.55) 75%, rgba(0,0,0,.85) 100%)' }} /></div>
    <div style={{ position: 'absolute', left: 626, top: 0, width: 30, height: 720, background: PAPEL, boxShadow: '0 0 0 4px #0d0d0d, 6px 0 14px rgba(0,0,0,.7)' }} />
    <div style={{ position: 'absolute', left: 430, top: 0, width: 420, background: PASTA, padding: '22px 0 8px', borderRadius: '0 0 20px 20px', textAlign: 'center',
      fontFamily: TYPE, fontSize: 170, lineHeight: 1, color: TINTA, letterSpacing: 6, boxShadow: '6px 8px 0 rgba(0,0,0,.55)', border: `4px solid ${TINTA}`, borderTop: 'none' }}>MI6</div>
  </AbsoluteFill>
);

const RB = () => (
  <AbsoluteFill style={{ background: '#2a2f36' }}>
    {rimg('r2sobre', { width: 1280, height: 720, left: 0, top: 0 })}
    <div style={{ position: 'absolute', right: 0, top: 0, width: 140, height: 720, background: 'rgba(30,34,40,.55)' }} />
    <div style={{ position: 'absolute', left: 560, top: 230, transform: 'rotate(-8deg)', border: `18px solid ${ROJO}`, borderRadius: 18, padding: '8px 40px 0',
      fontFamily: DISPLAY, fontSize: 290, lineHeight: 1, color: ROJO, letterSpacing: 16, opacity: 0.95 }}>MI6</div>
    <Aba />
  </AbsoluteFill>
);

const RC = () => (
  <AbsoluteFill style={{ background: '#1d232b' }}>
    {rimg('r2agente', { width: 1280, height: 720, left: -40 })}
    <div style={{ position: 'absolute', right: 0, top: 0, width: 640, height: 720, background: 'linear-gradient(90deg, rgba(20,26,33,0) 0%, rgba(20,26,33,.72) 30%, rgba(20,26,33,.84) 100%)' }} />
    <div style={{ position: 'absolute', right: 60, top: 150, fontFamily: DISPLAY, fontSize: 430, lineHeight: 0.9, color: PAPEL, letterSpacing: 8,
      textShadow: '10px 12px 0 rgba(0,0,0,.6)' }}>MI6</div>
    <Aba />
  </AbsoluteFill>
);

const VAR = { A: () => <A />, B: () => <B />, C: () => <C />, RA: () => <RA />, RB: () => <RB />, RC: () => <RC /> };
export const Thumbnail = ({ variante = 'A' }) => (VAR[variante] || VAR.A)();
