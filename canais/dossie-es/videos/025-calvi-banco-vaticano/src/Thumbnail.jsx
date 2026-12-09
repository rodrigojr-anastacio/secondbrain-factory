import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { loadFont as loadStencil } from '@remotion/google-fonts/StardosStencil';
import { TYPE, DISPLAY, PAPEL, ROJO, TINTA, PASTA } from './Video.jsx';

const stencil = loadStencil('normal', { weights: ['700'] });

// 024 El Outfit de Chicago. 3 conceitos DIFERENTES (EMBALAGEM.md, crivo r3):
// A (objeto-simbolo): estojo de violino com o vão da Thompson cheio de fichas; carimbo "MAFIA DE CHICAGO" (vermelho, letras cor papel) na tampa.
// B (cena-acao): mãos passando envelope, letreiro de Hollywood (letras compostas aqui nas 9 placas) e "SIN CAPONE" no céu.
// C (documento-evidencia): ficha policial de Capone; placa preta com "CHICAGO 1931" (ano da ficha do Bureau of Prisons, jun/1931, segundo HistoryNet).
const Aba = () => (
  <div style={{ position: 'absolute', right: 34, top: 0, background: PASTA, padding: '14px 28px 12px', borderRadius: '0 0 14px 14px',
    fontFamily: TYPE, fontSize: 30, color: TINTA, letterSpacing: 2, boxShadow: '4px 5px 0 rgba(0,0,0,.5)' }}>EXPEDIENTE Nº 024</div>
);
const img = (n, st = {}) => <Img src={staticFile(`img/${n}.jpg`)} style={{ position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', ...st }} />;

const A = () => (
  <AbsoluteFill style={{ background: '#2d3e57' }}>
    {img('thumb-A')}
    <div style={{ position: 'absolute', left: 330, top: 118, transform: 'rotate(-4deg)', background: ROJO, padding: '8px 30px 0', border: `6px solid ${ROJO}`,
      boxShadow: 'inset 0 0 0 4px rgba(0,0,0,.18), 5px 6px 0 rgba(0,0,0,.45)', fontFamily: DISPLAY, fontSize: 92, lineHeight: 1.05, color: PAPEL, letterSpacing: 8,
      whiteSpace: 'nowrap', opacity: 0.95 }}>MAFIA DE CHICAGO</div>
    <Aba />
  </AbsoluteFill>
);

// placas do letreiro na base (px de 1536x864 → escala 1280/1536): [x, y topo, largura, altura]
const PLACAS = [[391, 155, 36, 82], [443, 157, 36, 82], [493, 161, 36, 82], [543, 166, 36, 82], [591, 186, 36, 76], [642, 196, 36, 76], [689, 206, 36, 76], [736, 216, 36, 72], [780, 221, 30, 68]];
const B = () => (
  <AbsoluteFill style={{ background: '#5b6b7b' }}>
    {img('thumb-B')}
    {'HOLLYWOOD'.split('').map((c, i) => {
      const [x, y, w, h] = PLACAS[i]; const k = 1280 / 1536;
      return <div key={i} style={{ position: 'absolute', left: x * k, top: y * k, width: w * k, height: h * k, display: 'flex', alignItems: 'center', justifyContent: 'center',
        fontFamily: DISPLAY, fontSize: h * k * 0.92, color: '#1c1c1c', lineHeight: 1 }}>{c}</div>;
    })}
    <div style={{ position: 'absolute', right: 40, top: 70, textAlign: 'right', fontFamily: DISPLAY, fontSize: 190, lineHeight: 0.95, color: PAPEL, letterSpacing: 4,
      textShadow: '6px 7px 0 rgba(0,0,0,.6)' }}>SIN<br />CAPONE</div>
    <Aba />
  </AbsoluteFill>
);

const C = () => (
  <AbsoluteFill style={{ background: '#2E3A46' }}>
    {img('thumb-C')}
    <div style={{ position: 'absolute', left: 178, top: 484, width: 416, height: 206, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center',
      fontFamily: DISPLAY, color: '#f4f1e6', lineHeight: 0.95, letterSpacing: 4 }}>
      <div style={{ fontSize: 100 }}>CHICAGO</div><div style={{ fontSize: 100 }}>1931</div>
    </div>
    <Aba />
  </AbsoluteFill>
);

export const Thumbnail = ({ variante = 'A' }) => (variante === 'B' ? <B /> : variante === 'C' ? <C /> : <A />);
