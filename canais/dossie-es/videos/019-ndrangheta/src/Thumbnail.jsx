import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { TYPE, DISPLAY, PAPEL, ROJO, TINTA, PASTA } from './Video.jsx';

// 019 'Ndrangheta. 3 conceitos DIFERENTES (EMBALAGEM.md, crivo r3):
// A (mapa-lugar): bota da Itália, ponta (Calábria) vermelha e Sicília cinza; "MAFIA ITALIANA" cor papel sobre o mar + rótulo datilografado "'NDRANGHETA" com fio.
// B (objeto-simbolo): bloco de mármore serrado com pacotes; carimbo vermelho "MAFIA ITALIANA" batido na face do bloco.
// C (cena-acao): muro arrombado à noite, homem saindo e olhando para trás; "MAFIA ITALIANA" preto sobre o céu (clareado no código) + bandeirinha italiana.
const Aba = () => (
  <div style={{ position: 'absolute', right: 34, top: 0, background: PASTA, padding: '14px 28px 12px', borderRadius: '0 0 14px 14px',
    fontFamily: TYPE, fontSize: 30, color: TINTA, letterSpacing: 2, boxShadow: '4px 5px 0 rgba(0,0,0,.5)' }}>EXPEDIENTE Nº 019</div>
);

const A = () => (
  <AbsoluteFill style={{ background: '#2E3A46' }}>
    <Img src={staticFile('img/thumb-A.jpg')} style={{ position: 'absolute', width: '100%', height: '100%', objectFit: 'cover' }} />
    <div style={{ position: 'absolute', left: 690, top: 135, fontFamily: DISPLAY, fontSize: 200, lineHeight: 0.92, color: PAPEL, letterSpacing: 3, whiteSpace: 'nowrap',
      textShadow: '6px 7px 0 rgba(0,0,0,.8)' }}>MAFIA<br />ITALIANA</div>
    <div style={{ position: 'absolute', left: 530, top: 556, width: 150, height: 5, background: PAPEL, transform: 'rotate(-4deg)', transformOrigin: 'left center', boxShadow: '2px 2px 0 rgba(0,0,0,.5)' }} />
    <div style={{ position: 'absolute', left: 676, top: 520, background: PAPEL, padding: '8px 22px 6px', transform: 'rotate(-2deg)', boxShadow: '5px 6px 0 rgba(0,0,0,.55)',
      fontFamily: TYPE, fontWeight: 700, fontSize: 54, color: TINTA, letterSpacing: 3, whiteSpace: 'nowrap' }}>'NDRANGHETA</div>
    <Aba />
  </AbsoluteFill>
);

const B = () => (
  <AbsoluteFill style={{ background: '#2a2f36' }}>
    <Img src={staticFile('img/thumb-B.jpg')} style={{ position: 'absolute', width: '100%', height: '100%', objectFit: 'cover' }} />
    <div style={{ position: 'absolute', left: 20, top: 50, transform: 'rotate(-7deg)', background: ROJO, border: `7px solid ${ROJO}`, outline: `3px solid ${PAPEL}`, outlineOffset: -16,
      padding: '12px 40px 6px', fontFamily: DISPLAY, fontSize: 108, color: PAPEL, letterSpacing: 5, whiteSpace: 'nowrap', boxShadow: '7px 9px 0 rgba(0,0,0,.55)' }}>MAFIA ITALIANA</div>
    <Aba />
  </AbsoluteFill>
);

const C = () => (
  <AbsoluteFill style={{ background: '#1d1d1a' }}>
    <Img src={staticFile('img/thumb-C.jpg')} style={{ position: 'absolute', width: '100%', height: '100%', objectFit: 'cover' }} />
    {/* céu clareado só na área do céu (clip) para o preto ler (a lua some sob o gradiente) */}
    <div style={{ position: 'absolute', inset: 0, clipPath: 'polygon(500px 0, 1280px 0, 1280px 720px, 1042px 720px, 1012px 325px)',
      background: 'linear-gradient(180deg, #c3d0da 0%, #a2b3c1 45%, #5d7183 100%)' }} />
    <div style={{ position: 'absolute', right: 22, top: 6, textAlign: 'right', fontFamily: DISPLAY, fontSize: 136, lineHeight: 0.9, color: '#1A1A1A', letterSpacing: 3, whiteSpace: 'nowrap' }}>MAFIA<br />ITALIANA</div>
    <div style={{ position: 'absolute', right: 30, top: 270, display: 'flex', alignItems: 'flex-start' }}>
      <div style={{ width: 6, height: 104, background: '#1A1A1A' }} />
      <div style={{ display: 'flex', width: 150, height: 96, boxShadow: '3px 4px 0 rgba(0,0,0,.4)' }}>
        <div style={{ flex: 1, background: '#1F8A4C' }} /><div style={{ flex: 1, background: '#F4EFE0' }} /><div style={{ flex: 1, background: '#C8312B' }} />
      </div>
    </div>
  </AbsoluteFill>
);

export const Thumbnail = ({ variante = 'A' }) => (variante === 'B' ? <B /> : variante === 'C' ? <C /> : <A />);
