import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { loadFont as loadElite } from '@remotion/google-fonts/SpecialElite';
import { loadFont as loadBebas } from '@remotion/google-fonts/BebasNeue';

// Repost 12/12/2026 (repost-2026-12-12/PROPOSTA.md): 3 thumbs, 3 padrões visuais e 3 tratamentos de texto.
// A emblema (selo da CIA, letras cor papel sobre ardósia) · B objeto (microfone, controle da reembalagem 14/11:
// CIA preto + sello vermelho FALSA) · C rosto famoso (Fidel Castro, CIA preto sobre céu claro + tira datilografada).
const elite = loadElite('normal', { weights: ['400'], subsets: ['latin', 'latin-ext'] });
const bebas = loadBebas('normal', { weights: ['400'], subsets: ['latin', 'latin-ext'] });
const TYPE = `${elite.fontFamily}, 'Courier New', monospace`;
const DISPLAY = `${bebas.fontFamily}, Impact, sans-serif`;
const PAPEL = '#E9DFC9', ROJO = '#B3261E', TINTA = '#1A1A1A', PASTA = '#C8A46A';

const Aba = () => (
  <div style={{ position: 'absolute', right: 34, top: 0, background: PASTA, padding: '12px 26px 10px', borderRadius: '0 0 14px 14px',
    fontFamily: TYPE, fontSize: 28, color: TINTA, letterSpacing: 2, boxShadow: '4px 5px 0 rgba(0,0,0,.5)' }}>EXPEDIENTE Nº 001</div>
);

// texto curvo no anel do selo (a base veio com o anel liso, sem letras)
const Anel = () => {
  const cx = 350, cy = 352, r = 284;
  return (
    <svg width={1280} height={720} style={{ position: 'absolute', left: 0, top: 0 }}>
      <defs>
        <path id="top" d={`M ${cx - r} ${cy} A ${r} ${r} 0 0 1 ${cx + r} ${cy}`} />
        <path id="bot" d={`M ${cx - 322} ${cy} A 322 322 0 0 0 ${cx + 322} ${cy}`} />
      </defs>
      <text fontFamily={DISPLAY} fontSize={62} fill={TINTA} letterSpacing={7}>
        <textPath href="#top" startOffset="50%" textAnchor="middle">CENTRAL INTELLIGENCE AGENCY</textPath>
      </text>
      <text fontFamily={DISPLAY} fontSize={44} fill={TINTA} letterSpacing={6}>
        <textPath href="#bot" startOffset="50%" textAnchor="middle">• UNITED STATES OF AMERICA •</textPath>
      </text>
    </svg>
  );
};

export const ThumbRepost = ({ variante = 'A' }) => {
  if (variante === 'A') return (
    <AbsoluteFill style={{ background: '#2E3A46' }}>
      <Img src={staticFile('A1.jpg')} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
      <Anel />
      <div style={{ position: 'absolute', right: 30, top: 70, width: 560, textAlign: 'center' }}>
        <div style={{ fontFamily: DISPLAY, fontSize: 360, lineHeight: 0.88, color: PAPEL, letterSpacing: 10,
          textShadow: '0 7px 0 rgba(0,0,0,.55)' }}>CIA</div>
        <div style={{ fontFamily: DISPLAY, fontSize: 80, lineHeight: 1.0, color: PAPEL, letterSpacing: 3, marginTop: 14,
          textShadow: '0 5px 0 rgba(0,0,0,.55)' }}>GUATEMALA<br />CUBA · CHILE</div>
      </div>
      <Aba />
    </AbsoluteFill>
  );
  if (variante === 'B') return (
    <AbsoluteFill style={{ background: PAPEL }}>
      <Img src={staticFile('B1.jpg')} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
      <div style={{ position: 'absolute', right: 70, top: 120, width: 520, textAlign: 'center', fontFamily: DISPLAY, fontSize: 380,
        lineHeight: 0.9, color: TINTA, letterSpacing: 10 }}>CIA</div>
      <div style={{ position: 'absolute', left: 285, top: 295, transform: 'rotate(-8deg)', border: `7px solid ${ROJO}`, outline: `3px solid ${ROJO}`,
        outlineOffset: 5, padding: '6px 26px 0', fontFamily: DISPLAY, fontSize: 92, color: ROJO, letterSpacing: 4, background: 'rgba(233,223,201,.92)' }}>FALSA</div>
      <Aba />
    </AbsoluteFill>
  );
  return (
    <AbsoluteFill style={{ background: '#A9BCCB' }}>
      <Img src={staticFile('C1.jpg')} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
      <div style={{ position: 'absolute', left: 50, top: 60, width: 520, textAlign: 'center', fontFamily: DISPLAY, fontSize: 380,
        lineHeight: 0.9, color: TINTA, letterSpacing: 10 }}>CIA</div>
      <div style={{ position: 'absolute', left: 95, top: 420, transform: 'rotate(-2deg)', background: PAPEL, border: `4px solid ${TINTA}`,
        padding: '10px 30px 6px', fontFamily: TYPE, fontSize: 84, color: TINTA, letterSpacing: 4, boxShadow: '6px 7px 0 rgba(0,0,0,.5)' }}>8 PLANES</div>
      <Aba />
    </AbsoluteFill>
  );
};
