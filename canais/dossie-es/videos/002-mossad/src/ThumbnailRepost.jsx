import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { loadFont as loadElite } from '@remotion/google-fonts/SpecialElite';
import { loadFont as loadBebas } from '@remotion/google-fonts/BebasNeue';

// Repost 12/12/2026 (repost-2026-12-12/PROPOSTA.md): 3 pares A/B/C, 3 padrões visuais e 3 tratamentos de texto.
// A rosto-emocao: Eichmann (rosto famoso) + "MOSSAD" cor papel sobre ardósia + tira datilografada "RICARDO KLEMENT".
// B cena-acao: Eli Cohen no transmissor em Damasco + "MOSSAD" preto no céu claro da janela (sem outro texto).
// C objeto-simbolo: óculos escuros do ciego sobre pasta com carimbo da menorá (ícone de Israel) + "MOSSAD" + sello vermelho cheio "ARGENTINA".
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
  <AbsoluteFill style={{ background: '#1f2c3d' }}>
    {base('A')}
    <div style={{ position: 'absolute', right: 40, top: 150, width: 560, textAlign: 'center' }}>
      <div style={{ fontFamily: DISPLAY, fontSize: 212, lineHeight: 0.9, color: PAPEL, letterSpacing: 6, textShadow: '6px 7px 0 rgba(0,0,0,.55)' }}>MOSSAD</div>
      <div style={{ display: 'inline-block', marginTop: 34, background: PAPEL, padding: '12px 22px 8px', fontFamily: TYPE, fontSize: 52, color: TINTA,
        lineHeight: 1.05, letterSpacing: 1, boxShadow: '6px 7px 0 rgba(0,0,0,.6)', transform: 'rotate(-2deg)' }}>RICARDO<br />KLEMENT</div>
    </div>
    <Aba />
  </AbsoluteFill>
);

const B = () => (
  <AbsoluteFill style={{ background: '#aab4bd' }}>
    {base('B')}
    <div style={{ position: 'absolute', left: 780, width: 420, top: 105, textAlign: 'center', fontFamily: DISPLAY, fontSize: 168, lineHeight: 0.9,
      color: TINTA, letterSpacing: 4 }}>MOSSAD</div>
    <Aba />
  </AbsoluteFill>
);

const C = () => (
  <AbsoluteFill style={{ background: '#1f2c3d' }}>
    {base('C')}
    <div style={{ position: 'absolute', left: 560, top: 0, width: 90, height: 720, background: 'linear-gradient(90deg, rgba(38,57,72,0) 0%, rgba(38,57,72,1) 100%)' }} />
    <div style={{ position: 'absolute', left: 650, top: 0, right: 0, height: 720, background: 'rgb(38,57,72)' }} />
    <div style={{ position: 'absolute', right: 40, top: 140, width: 560, textAlign: 'center' }}>
      <div style={{ fontFamily: DISPLAY, fontSize: 212, lineHeight: 0.9, color: PAPEL, letterSpacing: 6, textShadow: '6px 7px 0 rgba(0,0,0,.55)' }}>MOSSAD</div>
      <div style={{ display: 'inline-block', marginTop: 30, transform: 'rotate(-7deg)', background: ROJO, border: `5px solid ${PAPEL}`, padding: '8px 28px 0',
        fontFamily: DISPLAY, fontSize: 104, color: PAPEL, letterSpacing: 6, boxShadow: '5px 6px 0 rgba(0,0,0,.5)' }}>ARGENTINA</div>
    </div>
    <Aba />
  </AbsoluteFill>
);

export const ThumbnailRepost = ({ variante = 'A' }) => (variante === 'B' ? <B /> : variante === 'C' ? <C /> : <A />);
