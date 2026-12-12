import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { loadFont as loadElite } from '@remotion/google-fonts/SpecialElite';
import { loadFont as loadBebas } from '@remotion/google-fonts/BebasNeue';

// Repost 12/12/2026 (repost-2026-12-12/PROPOSTA.md): 3 pares A/B/C, 3 padrões visuais e 3 tratamentos de texto.
// A rosto-emocao: J. Edgar Hoover em close à direita + "FBI" gigante cor papel sobre ardósia (1 palavra, sem sello).
// B objeto-simbolo: maleta aberta cheia de pastas (o roubo de Media, hook 0:15) + "FBI" preto numa pasta parda (etiqueta de arquivo).
// C cena-acao: agente filmando atrás do espelho falso (Nova York, 1941; exp. 5, 3:53) + "FBI" preto direto no vidro claro.
// Bases (Codex) em public/img/repost/{A,B,C}.jpg = repost-2026-12-12/base/T{A,B,C}.jpg.
const elite = loadElite();
const bebas = loadBebas();
const TYPE = `${elite.fontFamily}, 'Courier New', monospace`;
const DISPLAY = `${bebas.fontFamily}, Impact, sans-serif`;
const PAPEL = '#E9DFC9', TINTA = '#1A1A1A', PASTA = '#C8A46A';

const Aba = () => (
  <div style={{ position: 'absolute', right: 34, top: 0, background: PASTA, padding: '12px 24px 10px', borderRadius: '0 0 14px 14px',
    fontFamily: TYPE, fontSize: 26, color: TINTA, letterSpacing: 2, boxShadow: '4px 5px 0 rgba(0,0,0,.5)' }}>EXPEDIENTE Nº 003</div>
);
const base = (n) => <Img src={staticFile(`img/repost/${n}.jpg`)} style={{ position: 'absolute', width: '100%', height: '100%', objectFit: 'cover' }} />;

const A = () => (
  <AbsoluteFill style={{ background: '#2E3A46' }}>
    {base('A')}
    <div style={{ position: 'absolute', left: 30, top: 140, width: 600, textAlign: 'center', fontFamily: DISPLAY, fontSize: 430, lineHeight: 0.9,
      color: PAPEL, letterSpacing: 12, textShadow: '8px 9px 0 rgba(0,0,0,.55)' }}>FBI</div>
    <Aba />
  </AbsoluteFill>
);

// Pasta parda (etiqueta de arquivo) com "FBI" preto: o tratamento do B (≠ sello vermelho da 021 A, ≠ letras soltas de A e C).
const B = () => (
  <AbsoluteFill style={{ background: '#1c2733' }}>
    {base('B')}
    <div style={{ position: 'absolute', left: 800, top: 185, width: 430, transform: 'rotate(-4deg)' }}>
      <div style={{ width: 170, height: 44, marginLeft: 26, background: PASTA, borderRadius: '14px 14px 0 0' }} />
      <div style={{ width: 430, height: 330, background: PASTA, borderRadius: '0 10px 10px 10px', boxShadow: '10px 12px 0 rgba(0,0,0,.6)',
        display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
        <div style={{ fontFamily: DISPLAY, fontSize: 300, lineHeight: 0.9, color: TINTA, letterSpacing: 10, marginTop: 24 }}>FBI</div>
      </div>
    </div>
    <Aba />
  </AbsoluteFill>
);

const C = () => (
  <AbsoluteFill style={{ background: '#b9c8cb' }}>
    {base('C')}
    <div style={{ position: 'absolute', left: 600, width: 440, top: 42, textAlign: 'center', fontFamily: DISPLAY, fontSize: 200, lineHeight: 0.9,
      color: TINTA, letterSpacing: 10 }}>FBI</div>
    <Aba />
  </AbsoluteFill>
);

export const ThumbRepost = ({ variante = 'A' }) => (variante === 'B' ? <B /> : variante === 'C' ? <C /> : <A />);
