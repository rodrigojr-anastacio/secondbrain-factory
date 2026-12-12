import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { loadFont as loadElite } from '@remotion/google-fonts/SpecialElite';
import { loadFont as loadBebas } from '@remotion/google-fonts/BebasNeue';

// Repost 12/12/2026 (repost-2026-12-12/PROPOSTA.md): 3 pares A/B/C, 3 padrões visuais e 3 tratamentos de texto.
// Rodada 2 (crivo r1, CRIVO.md): A = par dos óculos (era C), B = Eichmann (era A), C = Damasco (era B).
// Composições internas mantêm o nome da base: A() = Eichmann, B() = Damasco, C() = óculos. O mapa letra final → base fica no repost-index.jsx.
// Eichmann rosto-emocao: segura a cédula com "RICARDO KLEMENT" escrito nela + "MOSSAD" cor papel no céu.
// Damasco cena-acao: Eli Cohen em close, manipulador do morse grande, "MOSSAD" preto no céu da janela.
// Óculos objeto-simbolo: óculos do ciego (haste torta) sobre a pasta com a menorá + carimbo de tinta "ARGENTINA" na pasta + "MOSSAD".
const elite = loadElite();
const bebas = loadBebas();
const TYPE = `${elite.fontFamily}, 'Courier New', monospace`;
const DISPLAY = `${bebas.fontFamily}, Impact, sans-serif`;
const PAPEL = '#E9DFC9', ROJO = '#B3261E', TINTA = '#1A1A1A', PASTA = '#C8A46A';

const Aba = () => (
  <div style={{ position: 'absolute', right: 34, top: 0, background: PASTA, padding: '12px 24px 10px', borderRadius: '0 0 14px 14px',
    fontFamily: TYPE, fontSize: 26, color: TINTA, letterSpacing: 2, boxShadow: '4px 5px 0 rgba(0,0,0,.5)' }}>EXPEDIENTE Nº 002</div>
);
const base = (n) => <Img src={staticFile(`img/repost/${n}.jpg`)} style={{ position: 'absolute', width: '100%', height: '100%', objectFit: 'cover' }} />;

const A = () => (
  <AbsoluteFill style={{ background: '#293649' }}>
    {base('A')}
    {/* Rodada 2 (crivo r1): o nome falso vai escrito no próprio documento de identidade na mão dele (texto diegético). */}
    <div style={{ position: 'absolute', left: 766, top: 404, width: 208, height: 288, overflow: 'hidden' }}>
      <div style={{ position: 'absolute', left: -40, width: 288, top: 46, textAlign: 'center', fontFamily: DISPLAY, fontSize: 104, lineHeight: 0.98,
        color: '#1d2a5a', letterSpacing: 0, mixBlendMode: 'multiply', transform: 'scaleX(0.7) rotate(-1deg)', opacity: 0.93 }}>RICARDO<br />KLEMENT</div>
    </div>
    <div style={{ position: 'absolute', right: 40, top: 80, width: 580, textAlign: 'center', fontFamily: DISPLAY, fontSize: 220, lineHeight: 0.9,
      color: PAPEL, letterSpacing: 6, textShadow: '6px 7px 0 rgba(0,0,0,.55)' }}>MOSSAD</div>
    <Aba />
  </AbsoluteFill>
);

const B = () => (
  <AbsoluteFill style={{ background: '#aab4bd' }}>
    {base('B')}
    <div style={{ position: 'absolute', left: 715, width: 440, top: 78, textAlign: 'center', fontFamily: DISPLAY, fontSize: 160, lineHeight: 0.9,
      color: TINTA, letterSpacing: 4 }}>MOSSAD</div>
    <Aba />
  </AbsoluteFill>
);

// Carimbo de tinta "ARGENTINA" sobre a pasta (rodada 2): borda gasta por filtro SVG, tinta em multiply.
const Carimbo = () => (
  <svg width={1280} height={720} style={{ position: 'absolute', left: 0, top: 0, mixBlendMode: 'multiply' }}>
    <defs>
      <filter id="gasto" x="-10%" y="-10%" width="120%" height="120%">
        <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="7" result="ruido" />
        <feDisplacementMap in="SourceGraphic" in2="ruido" scale="5" result="borda" />
        <feTurbulence type="fractalNoise" baseFrequency="0.35" numOctaves="3" seed="3" result="manchas" />
        <feColorMatrix in="manchas" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.5 1.55" result="mascara" />
        <feComposite in="borda" in2="mascara" operator="in" />
      </filter>
    </defs>
    <g transform="rotate(-9 300 545)" filter="url(#gasto)" opacity="0.9">
      <rect x={78} y={480} width={444} height={128} rx={6} fill="none" stroke="#a52a22" strokeWidth={9} />
      <rect x={92} y={494} width={416} height={100} rx={3} fill="none" stroke="#a52a22" strokeWidth={3} />
      <text x={300} y={583} textAnchor="middle" fontFamily={DISPLAY} fontSize={108} letterSpacing={7} fill="#a52a22">ARGENTINA</text>
    </g>
  </svg>
);

const C = () => (
  <AbsoluteFill style={{ background: '#273a48' }}>
    {base('C')}
    <Carimbo />
    <div style={{ position: 'absolute', left: 600, top: 0, width: 60, height: 720, background: 'linear-gradient(90deg, rgba(39,58,72,0) 0%, rgba(39,58,72,1) 100%)' }} />
    <div style={{ position: 'absolute', left: 660, top: 0, right: 0, height: 720, background: 'rgb(39,58,72)' }} />
    <div style={{ position: 'absolute', right: 20, top: 250, width: 600, textAlign: 'center', fontFamily: DISPLAY, fontSize: 210, lineHeight: 0.9,
      color: PAPEL, letterSpacing: 4, textShadow: '6px 7px 0 rgba(0,0,0,.55)' }}>MOSSAD</div>
    <Aba />
  </AbsoluteFill>
);

export const ThumbnailRepost = ({ variante = 'A' }) => (variante === 'B' ? <B /> : variante === 'C' ? <C /> : <A />);
