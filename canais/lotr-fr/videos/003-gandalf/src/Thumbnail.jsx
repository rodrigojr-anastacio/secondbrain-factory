import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { F } from './tema.jsx';

const T = (extra) => ({ position: 'absolute', fontFamily: F.titulo, fontWeight: 700, lineHeight: 0.98, letterSpacing: 4, textTransform: 'uppercase',
  WebkitTextStroke: '9px rgba(10,6,2,.92)', paintOrder: 'stroke fill', textShadow: '0 6px 22px rgba(0,0,0,.85)', ...extra });
const V = {
  A: { img: 'thumb-A', l: ['CHOISI', 'PAR ELLE'], css: { left: 56, top: 190, fontSize: 150, color: '#f4ead2' } },
  B: { img: 'thumb-B', l: ['DEUX MAÎTRES'], css: { left: 0, right: 0, top: 300, textAlign: 'center', fontSize: 128, color: '#fffaf0' } },
  C: { img: 'thumb-C', l: ['PAS UN', 'HASARD'], css: { right: 44, bottom: 40, textAlign: 'right', fontSize: 150, color: '#ffc83d' } },
};
export const Thumbnail = ({ variante = 'A' }) => {
  const v = V[variante];
  return (
    <AbsoluteFill style={{ background: '#000' }}>
      <Img src={staticFile(`img/${v.img}.jpg`)} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover' }} />
      <AbsoluteFill style={{ background: variante === 'A' ? 'linear-gradient(90deg, rgba(0,0,0,.35) 0%, rgba(0,0,0,0) 55%)' : 'linear-gradient(180deg, rgba(0,0,0,.25) 0%, rgba(0,0,0,0) 30%, rgba(0,0,0,0) 70%, rgba(0,0,0,.35) 100%)' }} />
      <div style={T(v.css)}>{v.l.map((x) => <div key={x}>{x}</div>)}</div>
    </AbsoluteFill>
  );
};
