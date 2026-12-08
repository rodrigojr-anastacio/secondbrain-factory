import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { loadFont as loadMarker } from '@remotion/google-fonts/PermanentMarker';
import { TYPE, DISPLAY, PAPEL, ROJO, TINTA, PASTA } from './Video.jsx';

const marker = loadMarker();

// 023 Provenzano. 2 conceitos (EMBALAGEM.md, par A e par C; o B foi reprovado no crivo r3):
// A (objeto-simbolo): pizzini sobre a bandeira da Sicília; "MAFIA SICILIANA" em letras cor papel sobre o vermelho.
// C (rosto-emocao): rosto apagado a borracha; Trinacria cor papel à esquerda; "MAFIA SICILIANA" em marcador preto no branco apagado.
const Aba = () => (
  <div style={{ position: 'absolute', right: 34, top: 0, background: PASTA, padding: '14px 28px 12px', borderRadius: '0 0 14px 14px',
    fontFamily: TYPE, fontSize: 30, color: TINTA, letterSpacing: 2, boxShadow: '4px 5px 0 rgba(0,0,0,.5)' }}>EXPEDIENTE Nº 023</div>
);
const img = (n, st = {}) => <Img src={staticFile(`img/${n}.jpg`)} style={{ position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', ...st }} />;

const A = () => (
  <AbsoluteFill style={{ background: '#7a2428' }}>
    {img('thumb-A')}
    <div style={{ position: 'absolute', left: 36, bottom: 40, fontFamily: DISPLAY, fontSize: 190, lineHeight: 0.92, color: PAPEL, letterSpacing: 5,
      textShadow: '6px 7px 0 rgba(0,0,0,.6)' }}>MAFIA<br />SICILIANA</div>
    <Aba />
  </AbsoluteFill>
);

const Trinacria = ({ size = 330 }) => {
  const leg = (r) => (
    <g transform={`rotate(${r} 100 100)`}>
      <path d="M100 100 L100 56 L142 38" fill="none" stroke="#1c1c1c" strokeWidth="25" strokeLinecap="round" strokeLinejoin="round" />
      <path d="M100 100 L100 56 L142 38" fill="none" stroke={PAPEL} strokeWidth="19" strokeLinecap="round" strokeLinejoin="round" />
      <ellipse cx="150" cy="34" rx="15" ry="8" transform="rotate(-20 150 34)" fill={PAPEL} stroke="#1c1c1c" strokeWidth="3" />
    </g>
  );
  const ears = [0, 60, 120, 180, 240, 300].map((d) => d * Math.PI / 180);
  return (
    <svg width={size} height={size} viewBox="0 0 200 200" style={{ position: 'absolute', left: 30, top: 140 }}>
      {leg(0)}{leg(120)}{leg(240)}
      {[...Array(10)].map((_, i) => <circle key={i} cx={100 + 30 * Math.cos(i * Math.PI / 5)} cy={100 + 30 * Math.sin(i * Math.PI / 5)} r="9" fill={PAPEL} stroke="#1c1c1c" strokeWidth="2.5" />)}
      <circle cx="100" cy="100" r="29" fill={PAPEL} stroke="#1c1c1c" strokeWidth="2.5" />
      <circle cx="91" cy="97" r="2.6" fill="#1c1c1c" /><circle cx="109" cy="97" r="2.6" fill="#1c1c1c" />
      <path d="M92 113 L108 113" stroke="#1c1c1c" strokeWidth="2.5" fill="none" strokeLinecap="round" />
      {[0, 120, 240].map((r) => <path key={r} transform={`rotate(${r + 60} 100 100)`} d="M100 70 L100 52" stroke="#1c1c1c" strokeWidth="0" />)}
    </svg>
  );
};

const C = () => (
  <AbsoluteFill style={{ background: '#3b4e5f' }}>
    {img('thumb-C')}
    <Trinacria size={380} />
    <div style={{ position: 'absolute', left: 700, top: 392, width: 360, textAlign: 'center', transform: 'rotate(-4deg)',
      fontFamily: marker.fontFamily, fontSize: 66, lineHeight: 1.1, color: '#0d0d0d', letterSpacing: 1 }}>MAFIA<br />SICILIANA</div>
    <Aba />
  </AbsoluteFill>
);

export const Thumbnail = ({ variante = 'A' }) => (variante === 'C' ? <C /> : <A />);
