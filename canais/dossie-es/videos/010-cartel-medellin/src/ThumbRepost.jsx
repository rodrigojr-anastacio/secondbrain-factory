import React from 'react';
import { AbsoluteFill, Img, staticFile, Composition, registerRoot } from 'remotion';
import { loadFont as loadElite } from '@remotion/google-fonts/SpecialElite';
import { loadFont as loadBebas } from '@remotion/google-fonts/BebasNeue';

// Repost 12/12/2026 do 010 (repost-2026-12-12/PROPOSTA.md). Entrada própria (não mexe no index.jsx do vídeo):
// npx remotion still src/ThumbRepost.jsx ThumbRepost out.png --props='{"variante":"A"}' --public-dir=repost-2026-12-12/bases
// Rodada 2 (crivo r1): o par de cena virou o A (principal) e o de rosto virou o B (controle); bases trocadas de nome junto.
// A (cena-acao): Escobar descendo do helicóptero em La Catedral (1991) + "ESCOBAR" preto no céu claro + tira datilografada "SU CÁRCEL" (r2: 48→92 px, letra ≥ 8% da altura, descida para a cidade, que foi escurecida atrás dela).
// B (rosto-emocao): busto de Escobar em tinta + "ESCOBAR" cor papel sobre a noite ardósia; sem sello (r1 interno: "1979–1997" ao lado do nome lia como as datas dele).
// C (documento-evidencia): Constituição de 1991 com a bandeira; "EXTRADICIÓN" datilografada na página + sello "PROHIBIDA".
const elite = loadElite();
const bebas = loadBebas();
const TYPE = `${elite.fontFamily}, 'Courier New', monospace`;
const DISPLAY = `${bebas.fontFamily}, Impact, sans-serif`;
const PAPEL = '#E9DFC9', ROJO = '#B3261E', TINTA = '#1A1A1A', PASTA = '#C8A46A';

const ABA = (
  <div style={{ position: 'absolute', right: 34, top: 0, background: PASTA, padding: '12px 26px 10px', borderRadius: '0 0 14px 14px',
    fontFamily: TYPE, fontSize: 26, color: TINTA, letterSpacing: 2, boxShadow: '4px 5px 0 rgba(0,0,0,.5)' }}>EXPEDIENTE Nº 010</div>
);

const B = () => (
  <AbsoluteFill style={{ background: '#2E3A46' }}>
    <Img src={staticFile('B.jpg')} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
    {ABA}
    <div style={{ position: 'absolute', left: 610, right: 30, top: 236, textAlign: 'center', fontFamily: DISPLAY, color: PAPEL,
      fontSize: 228, lineHeight: 0.9, letterSpacing: 2, textShadow: '7px 8px 0 rgba(0,0,0,.55)' }}>ESCOBAR</div>
  </AbsoluteFill>
);

const A = () => (
  <AbsoluteFill style={{ background: '#cfd3d6' }}>
    <Img src={staticFile('A.jpg')} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
    {ABA}
    <div style={{ position: 'absolute', right: 36, top: 58, textAlign: 'right', fontFamily: DISPLAY, fontSize: 200, lineHeight: 0.9,
      color: TINTA, letterSpacing: 4, textShadow: '0 0 18px rgba(233,223,201,.9), 0 0 4px rgba(233,223,201,1)' }}>ESCOBAR</div>
    <div style={{ position: 'absolute', left: 640, right: 0, top: 300, bottom: 80,
      background: 'radial-gradient(ellipse 60% 55% at 60% 50%, rgba(0,0,0,.45), rgba(0,0,0,0) 80%)' }} />
    <div style={{ position: 'absolute', right: 30, top: 404, transform: 'rotate(-2deg)', background: PAPEL, padding: '12px 26px 6px',
      fontFamily: TYPE, fontSize: 92, color: TINTA, letterSpacing: 2, boxShadow: '5px 6px 0 rgba(0,0,0,.45)', border: `2px solid ${TINTA}` }}>SU CÁRCEL</div>
  </AbsoluteFill>
);

const C = () => (
  <AbsoluteFill style={{ background: '#2a2522' }}>
    <Img src={staticFile('C.jpg')} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
    {ABA}
    {/* palavra datilografada na faixa vazia da página da direita */}
    <div style={{ position: 'absolute', left: 648, width: 520, top: 300, transform: 'rotate(-1.5deg)', textAlign: 'center', fontFamily: TYPE,
      fontSize: 70, color: TINTA, fontWeight: 900, WebkitTextStroke: '2.5px #1A1A1A', letterSpacing: 0 }}>EXTRADICIÓN</div>
    <div style={{ position: 'absolute', left: 676, top: 400, transform: 'rotate(-8deg)', border: `9px solid ${ROJO}`, outline: `3px solid ${ROJO}`,
      outlineOffset: 6, padding: '8px 26px 0', fontFamily: DISPLAY, fontSize: 132, lineHeight: 1, color: PAPEL, background: ROJO,
      letterSpacing: 6, boxShadow: '6px 8px 0 rgba(0,0,0,.45)' }}>PROHIBIDA</div>
  </AbsoluteFill>
);

export const ThumbRepost = ({ variante = 'A' }) => (variante === 'B' ? <B /> : variante === 'C' ? <C /> : <A />);

const Root = () => (
  <Composition id="ThumbRepost" component={ThumbRepost} durationInFrames={1} fps={30} width={1280} height={720} defaultProps={{ variante: 'A' }} />
);
registerRoot(Root);
