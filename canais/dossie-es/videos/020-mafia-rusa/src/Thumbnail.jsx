import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { TYPE, DISPLAY, PAPEL, ROJO, TINTA, PASTA } from './Video.jsx';

// 020 Mafia rusa. 3 conceitos DIFERENTES (EMBALAGEM.md, crivo r3):
// A (objeto-simbolo): estrela de oito pontas tatuada em close; "MAFIA RUSA" cor papel + sello "PRUEBA" sobre a pele (fora da linha da sigla).
// B (antes-depois): mesmo cabide (ushanka + telogreika × paletó branco no iate); faixa de papel "MAFIA RUSA" + sello "1948 → 2008".
// C (cena-acao): réu na jaula de vidro, águia bicéfala + bandeira; rótulo datilografado "MAFIA RUSA" colado no vidro.
const Aba = () => (
  <div style={{ position: 'absolute', right: 34, top: 0, background: PASTA, padding: '14px 28px 12px', borderRadius: '0 0 14px 14px',
    fontFamily: TYPE, fontSize: 30, color: TINTA, letterSpacing: 2, boxShadow: '4px 5px 0 rgba(0,0,0,.5)' }}>EXPEDIENTE Nº 020</div>
);
const img = (n, st = {}) => <Img src={staticFile(`img/${n}.jpg`)} style={{ position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', ...st }} />;

const A = () => (
  <AbsoluteFill style={{ background: '#2E3A46' }}>
    {img('thumb-A')}
    <div style={{ position: 'absolute', left: 640, top: 150, fontFamily: DISPLAY, fontSize: 215, lineHeight: 0.92, color: PAPEL, letterSpacing: 3, whiteSpace: 'nowrap',
      textShadow: '6px 7px 0 rgba(0,0,0,.8)' }}>MAFIA<br />RUSA</div>
    <div style={{ position: 'absolute', left: 170, top: 620, transform: 'rotate(-9deg)', border: `8px solid ${ROJO}`, padding: '4px 26px 0', fontFamily: DISPLAY,
      fontSize: 92, color: ROJO, letterSpacing: 6, borderRadius: 8, background: 'rgba(233,223,201,.22)' }}>PRUEBA</div>
    <Aba />
  </AbsoluteFill>
);

const Meia = ({ n, esq }) => (
  <div style={{ position: 'absolute', top: 0, bottom: 0, [esq ? 'left' : 'right']: 0, width: 640, overflow: 'hidden' }}>
    <Img src={staticFile(`img/${n}.jpg`)} style={{ position: 'absolute', top: 70, height: 720, left: -(1280 - 640) / 2, width: 1280, objectFit: 'cover' }} />
  </div>
);
const B = () => (
  <AbsoluteFill style={{ background: '#1d2530' }}>
    <Meia n="thumb-B" esq />
    <Meia n="thumb-B2" />
    <div style={{ position: 'absolute', left: 632, top: 0, width: 16, height: 720, background: TINTA }} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 0, height: 128, background: PAPEL, borderBottom: `8px solid ${TINTA}`, display: 'flex', alignItems: 'center', justifyContent: 'center',
      fontFamily: DISPLAY, fontSize: 120, color: '#1A1A1A', letterSpacing: 6, whiteSpace: 'nowrap' }}>MAFIA RUSA</div>
    <div style={{ position: 'absolute', left: 640, bottom: 24, transform: 'translateX(-50%) rotate(-3deg)', border: `8px solid ${ROJO}`, padding: '4px 30px 0', fontFamily: DISPLAY,
      fontSize: 84, color: ROJO, letterSpacing: 5, borderRadius: 8, background: 'rgba(233,223,201,.92)', whiteSpace: 'nowrap' }}>1948 → 2008</div>
  </AbsoluteFill>
);

const C = () => (
  <AbsoluteFill style={{ background: '#1d1d1a' }}>
    {img('thumb-C')}
    <div style={{ position: 'absolute', left: 70, top: 64, transform: 'rotate(-3deg)', background: PAPEL, padding: '14px 34px 8px', fontFamily: TYPE, fontWeight: 700, fontSize: 112,
      color: TINTA, letterSpacing: 3, whiteSpace: 'nowrap', boxShadow: '6px 7px 0 rgba(0,0,0,.5)', border: '3px solid #5b4a33' }}>MAFIA RUSA</div>
  </AbsoluteFill>
);

export const Thumbnail = ({ variante = 'A' }) => (variante === 'B' ? <B /> : variante === 'C' ? <C /> : <A />);
