import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { loadFont as loadStencil } from '@remotion/google-fonts/StardosStencil';
import { TYPE, DISPLAY, PAPEL, ROJO, TINTA, PASTA } from './Video.jsx';

const stencil = loadStencil('normal', { weights: ['700'] });

// 022 Las 5 Familias. 3 conceitos DIFERENTES (EMBALAGEM.md, crivo r3):
// A (objeto-simbolo): cadeira vazia com fedora presa no concreto + Empire State; "MAFIA" (faixa papel, vermelho) sobre "5 FAMILIAS" cor papel.
// B (mapa-lugar): Manhattan aérea, 5 obras tingidas de vermelho; "MAFIA S.A." preto sobre o céu cor papel.
// C (cena-acao): betoneira noturna sob a Ponte do Brooklyn; estêncil "MAFIA" branco gasto no tambor, sem pessoas.
const Aba = () => (
  <div style={{ position: 'absolute', right: 34, top: 0, background: PASTA, padding: '14px 28px 12px', borderRadius: '0 0 14px 14px',
    fontFamily: TYPE, fontSize: 30, color: TINTA, letterSpacing: 2, boxShadow: '4px 5px 0 rgba(0,0,0,.5)' }}>EXPEDIENTE Nº 022</div>
);
const img = (n, st = {}) => <Img src={staticFile(`img/${n}.jpg`)} style={{ position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', ...st }} />;

const A = () => (
  <AbsoluteFill style={{ background: '#2d3e57' }}>
    {img('thumb-A', { transform: 'translateY(105px)' })}
    <div style={{ position: 'absolute', left: 48, top: 34, background: PAPEL, padding: '4px 22px 0', fontFamily: DISPLAY, fontSize: 76, lineHeight: 1,
      color: ROJO, letterSpacing: 8, boxShadow: '5px 6px 0 rgba(0,0,0,.45)' }}>MAFIA</div>
    <div style={{ position: 'absolute', left: 44, top: 104, fontFamily: DISPLAY, fontSize: 168, lineHeight: 1, color: PAPEL, letterSpacing: 5, whiteSpace: 'nowrap',
      textShadow: '6px 7px 0 rgba(0,0,0,.6)' }}>5 FAMILIAS</div>
    <Aba />
  </AbsoluteFill>
);

// 5 obras (esqueleto + grua), em px da tela 1280x720: recorte da própria base com saturação alta = vermelho do canal
const OBRAS = [  // só esqueleto (torre) e braço da grua de cada obra, caixas justas
  '230px 238px, 310px 238px, 310px 275px, 230px 275px', '232px 275px, 296px 275px, 296px 396px, 232px 396px',
  '553px 222px, 628px 222px, 628px 262px, 553px 262px', '554px 262px, 604px 262px, 604px 316px, 554px 316px',
  '958px 198px, 1032px 198px, 1032px 232px, 958px 232px', '946px 232px, 994px 232px, 994px 346px, 946px 346px',
  '1032px 60px, 1110px 60px, 1110px 100px, 1032px 100px', '1034px 100px, 1082px 100px, 1082px 168px, 1034px 168px',
  '722px 308px, 880px 308px, 880px 362px, 722px 362px', '698px 362px, 794px 362px, 794px 586px, 698px 586px',
];
const B = () => (
  <AbsoluteFill style={{ background: PAPEL }}>
    {img('thumb-B')}
    {OBRAS.map((p, i) => img('thumb-B', { clipPath: `polygon(${p})`, filter: 'saturate(2.6) contrast(1.2) brightness(1.1)' }))}
    <div style={{ position: 'absolute', left: 60, top: -6, fontFamily: DISPLAY, fontSize: 196, lineHeight: 1, color: '#111', letterSpacing: 6, whiteSpace: 'nowrap' }}>MAFIA S.A.</div>
    <Aba />
  </AbsoluteFill>
);

const C = () => (
  <AbsoluteFill style={{ background: '#2E3A46' }}>
    {img('thumb-C')}
    <div style={{ position: 'absolute', left: 500, top: 300, width: 330, textAlign: 'center', transform: 'rotate(-17deg) skewX(-6deg)', transformOrigin: 'center',
      fontFamily: stencil.fontFamily, fontWeight: 700, fontSize: 138, lineHeight: 1, color: '#f1ede2', opacity: 0.93, letterSpacing: 4, mixBlendMode: 'normal',
      textShadow: '0 0 2px rgba(0,0,0,.25)' }}>MAFIA</div>
    <Aba />
  </AbsoluteFill>
);

export const Thumbnail = ({ variante = 'A' }) => (variante === 'B' ? <B /> : variante === 'C' ? <C /> : <A />);
