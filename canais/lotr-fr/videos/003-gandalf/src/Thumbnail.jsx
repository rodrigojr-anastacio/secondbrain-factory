import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { F } from './tema.jsx';

const T = (extra) => ({ position: 'absolute', fontFamily: F.titulo, fontWeight: 700, lineHeight: 0.96, letterSpacing: 3, textTransform: 'uppercase',
  WebkitTextStroke: '10px rgba(10,4,2,.95)', paintOrder: 'stroke fill', textShadow: '0 6px 22px rgba(0,0,0,.85)', ...extra });

export const Thumbnail = ({ variante = 'A' }) => {
  if (variante === 'A') {
    return (
      <AbsoluteFill style={{ background: '#000' }}>
        <Img src={staticFile('img/thumb-A.jpg')} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover' }} />
        <AbsoluteFill style={{ background: 'linear-gradient(100deg, rgba(0,0,0,.45) 0%, rgba(0,0,0,0) 52%)' }} />
        <div style={T({ left: 46, top: 52, fontSize: 168 })}>
          <div style={{ color: '#ff3b1d' }}>ORDRE</div>
          <div style={{ color: '#ffc83d', fontSize: 132, marginTop: 6 }}>DES DIEUX</div>
        </div>
      </AbsoluteFill>
    );
  }
  return (
    <AbsoluteFill style={{ background: '#000' }}>
      <Img src={staticFile('img/thumb-C.jpg')} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover' }} />
      <AbsoluteFill style={{ background: 'linear-gradient(270deg, rgba(0,0,0,.35) 0%, rgba(0,0,0,0) 50%)' }} />
      <svg width={1280} height={720} style={{ position: 'absolute', inset: 0 }}>
        <path d="M470 330 C 640 250, 850 290, 925 415" stroke="rgba(10,4,2,.95)" strokeWidth={42} fill="none" strokeLinecap="round" />
        <path d="M470 330 C 640 250, 850 290, 925 415" stroke="#e8261a" strokeWidth={26} fill="none" strokeLinecap="round" />
        <path d="M872 392 L930 448 L955 366 Z" fill="#e8261a" stroke="rgba(10,4,2,.95)" strokeWidth={10} strokeLinejoin="round" />
      </svg>
      <div style={T({ right: 36, top: 40, textAlign: 'right', fontSize: 138, color: '#ffffff', WebkitTextStroke: '10px #b3140d' })}>
        <div>RÉDUIT</div><div>À ÇA</div>
      </div>
    </AbsoluteFill>
  );
};
