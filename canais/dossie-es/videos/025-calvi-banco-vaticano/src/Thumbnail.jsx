import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { loadFont as loadStencil } from '@remotion/google-fonts/StardosStencil';
import { loadFont as loadBrush } from '@remotion/google-fonts/CaveatBrush';
import { TYPE, DISPLAY, PAPEL, ROJO, TINTA, PASTA } from './Video.jsx';

const stencil = loadStencil('normal', { weights: ['700'] });
const brush = loadBrush();

// 025 Calvi y el banco del Vaticano. 3 conceitos (EMBALAGEM.md, crivo r3): A objeto-simbolo (cofre + escudo + coppola), B documento-evidencia (acción al portador), C cena-acao (Palermo 1979). Composição da etapa 2.
// Textos: A "MAFIA SICILIANA" (papel sobre ardósia); B "AL PORTADOR" impresso + "MAFIA SICILIANA" manuscrito (Caveat Brush, ≠ Permanent Marker do 023 C); C "MAFIA SICILIANA" preto no céu + sello "1979".
const Aba = () => (
  <div style={{ position: 'absolute', right: 34, top: 0, background: PASTA, padding: '14px 28px 12px', borderRadius: '0 0 14px 14px',
    fontFamily: TYPE, fontSize: 30, color: TINTA, letterSpacing: 2, boxShadow: '4px 5px 0 rgba(0,0,0,.5)' }}>EXPEDIENTE Nº 025</div>
);
const img = (n, st = {}) => <Img src={staticFile(`img/${n}.jpg`)} style={{ position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', ...st }} />;

const A = () => (
  <AbsoluteFill style={{ background: '#2d3e57' }}>
    {img('thumb-A')}
    <div style={{ position: 'absolute', left: 600, top: 160, fontFamily: DISPLAY, color: PAPEL, lineHeight: 0.92, letterSpacing: 4, textShadow: '6px 7px 0 rgba(0,0,0,.45)' }}>
      <div style={{ fontSize: 196 }}>MAFIA</div><div style={{ fontSize: 196 }}>SICILIANA</div>
    </div>
    <Aba />
  </AbsoluteFill>
);

const B = () => (
  <AbsoluteFill style={{ background: '#3b2a20' }}>
    {img('thumb-B')}
    <div style={{ position: 'absolute', left: 90, width: 260, top: 300, textAlign: 'center', fontFamily: DISPLAY, fontSize: 52, lineHeight: 0.95, letterSpacing: 6, color: '#1f3b24' }}>AL<br />PORTADOR</div>
    <div style={{ position: 'absolute', left: 60, width: 1100, top: 510, textAlign: 'center', fontFamily: brush.fontFamily, fontSize: 150, lineHeight: 1, color: '#1A1A1A',
      transform: 'rotate(-2.5deg)', whiteSpace: 'nowrap' }}>MAFIA SICILIANA</div>
    <Aba />
  </AbsoluteFill>
);

const C = () => (
  <AbsoluteFill style={{ background: '#aab4bd' }}>
    {img('thumb-C')}
    <div style={{ position: 'absolute', right: 0, top: 78, width: 640, height: 250, background: 'linear-gradient(90deg, rgba(233,223,201,0) 0%, rgba(233,223,201,.88) 22%)' }} />
    <div style={{ position: 'absolute', right: 40, top: 84, textAlign: 'right', fontFamily: DISPLAY, fontSize: 118, lineHeight: 0.94, color: '#1A1A1A', letterSpacing: 3 }}>
      MAFIA<br />SICILIANA
    </div>
    <div style={{ position: 'absolute', right: 46, top: 338, transform: 'rotate(-6deg)', background: ROJO, padding: '4px 26px 0', fontFamily: DISPLAY, fontSize: 84, color: PAPEL, letterSpacing: 6,
      border: `4px solid ${PAPEL}`, boxShadow: '4px 5px 0 rgba(0,0,0,.45)' }}>1979</div>
    <Aba />
  </AbsoluteFill>
);

export const Thumbnail = ({ variante = 'A' }) => (variante === 'B' ? <B /> : variante === 'C' ? <C /> : <A />);
