import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { TYPE, DISPLAY, PAPEL, ROJO, TINTA, PASTA } from './Video.jsx';
import { loadFont as loadCourier } from '@remotion/google-fonts/CourierPrime';
const courier = loadCourier('normal', { weights: ['700'], subsets: ['latin'] });
const TYPE_GROSSA = `${courier.fontFamily}, 'Courier New', monospace`;

// 011 Los Templarios. 3 conceitos DIFERENTES (EMBALAGEM.md, crivo r3):
// A (objeto-simbolo): coroa de criança sobre o manto templário dobrado (base ampliada), fundo ardósia, "TEMPLARIOS" em cor papel + sello HUÉRFANO + aba Nº 011.
// B (documento-evidencia): sentença em pergaminho com selos pendentes, luz de vela, "TARRAGONA" grande; texto do pergaminho desfocado; sem sello, sem aba.
// C (cena-acao): trabuco em silhueta contra a lua cheia diante do castelo, noite azul, sello "¿HEREJES?" no céu da direita.
const SELLO = (txt, fs, extra) => (
  <div style={{ position: 'absolute', transform: `rotate(${extra.rot}deg)`, border: `9px solid ${ROJO}`, outline: `3px solid ${ROJO}`, outlineOffset: 6,
    padding: '6px 26px 0', fontFamily: DISPLAY, fontSize: fs, color: ROJO, letterSpacing: 4, background: 'rgba(233,223,201,.95)', whiteSpace: 'nowrap', ...extra.pos }}>{txt}</div>
);

const A = () => (
  <AbsoluteFill style={{ background: '#2E3A46' }}>
    <Img src={staticFile('img/thumb-A.jpg')} style={{ position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', transform: 'scale(1.8)', transformOrigin: '12% 72%' }} />
    <div style={{ position: 'absolute', right: 34, top: 0, background: PASTA, padding: '14px 28px 12px', borderRadius: '0 0 14px 14px',
      fontFamily: TYPE, fontSize: 30, color: TINTA, letterSpacing: 2, boxShadow: '4px 5px 0 rgba(0,0,0,.5)' }}>EXPEDIENTE Nº 011</div>
    <div style={{ position: 'absolute', right: 24, top: 150, width: 700, textAlign: 'center' }}>
      <div style={{ fontFamily: DISPLAY, fontSize: 138, lineHeight: 0.95, color: PAPEL, letterSpacing: 3, whiteSpace: 'nowrap', textShadow: '0 6px 0 rgba(0,0,0,.55)' }}>TEMPLARIOS</div>
    </div>
    {SELLO('HUÉRFANO', 100, { rot: -7, pos: { right: 30, top: 340 } })}
  </AbsoluteFill>
);

const B = () => (
  <AbsoluteFill style={{ background: '#2a2622' }}>
    {/* a base é ampliada para esconder a moldura e deixar a mesa + selos ocuparem o quadro */}
    <Img src={staticFile('img/thumb-B.jpg')} style={{ position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', transform: 'scale(1.16)', transformOrigin: '50% 62%' }} />
    <div style={{ position: 'absolute', left: '24%', width: '50%', top: '30%', height: '26%', backdropFilter: 'blur(4px)', transform: 'rotate(3deg)' }} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 22, textAlign: 'center', fontFamily: DISPLAY, fontSize: 200, color: PAPEL, letterSpacing: 6,
      textShadow: '0 7px 0 rgba(0,0,0,.7), 0 0 30px rgba(0,0,0,.6)' }}>TARRAGONA</div>
  </AbsoluteFill>
);

const C = () => (
  <AbsoluteFill style={{ background: '#889' }}>
    <Img src={staticFile('img/thumb-C.jpg')} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
    {SELLO('¿HEREJES?', 120, { rot: -6, pos: { right: 36, top: 56 } })}
  </AbsoluteFill>
);


// REPOST 12/12/2026 (repost-2026-12-12/PROPOSTA.md): RA rosto-emocao (cavaleiro templário em meio corpo, noite, cerco abaixo;
// "TEMPLARIOS" cor papel + sello SITIADOS + aba), RB mapa-lugar (Península Ibérica em tinta sobre papel, cruzes templárias nos
// castelos do vídeo; "TEMPLARIOS" datilografado preto), RC conflito-xvy (coroa sobre listras de Aragão × elmo templário, espada entre
// eles, parede clara; "TEMPLARIOS" Bebas preto sobre a parede, sem sello).
// RODADA 2 (12/12/2026, correções do crivo r1 em repost-2026-12-12/CRIVO.md):
// RA: mesma base/rosto/textos, mas o cerco lê a 168 px (anel de fogueiras na faixa inferior direita; base Codex A2 + brilho em código).
// RB: mapa em fundo escuro (mapa.py), cruz grande em Monzón num anel de fogueiras; TEMPLARIOS datilografado GROSSO (Courier Prime 700) cor papel.
// RC: refeita como o gesto de desarmar (mão do rei com as barras de Aragão recebe a espada do templário, de dia); TEMPLARIOS Bebas preto no alto.
const RA = () => (
  <AbsoluteFill style={{ background: '#2E3A46' }}>
    <Img src={staticFile('img/repost-A2.jpg')} style={{ position: 'absolute', width: '100%', height: '100%', objectFit: 'cover' }} />
    <div style={{ position: 'absolute', right: 34, top: 0, background: PASTA, padding: '14px 28px 12px', borderRadius: '0 0 14px 14px',
      fontFamily: TYPE, fontSize: 30, color: TINTA, letterSpacing: 2, boxShadow: '4px 5px 0 rgba(0,0,0,.5)' }}>EXPEDIENTE Nº 011</div>
    <div style={{ position: 'absolute', right: 40, top: 100, width: 600, textAlign: 'center', fontFamily: DISPLAY, fontSize: 150, lineHeight: 0.95,
      color: PAPEL, letterSpacing: 3, whiteSpace: 'nowrap', textShadow: '0 7px 0 rgba(0,0,0,.6)' }}>TEMPLARIOS</div>
    {SELLO('SITIADOS', 104, { rot: -6, pos: { right: 130, top: 285 } })}
  </AbsoluteFill>
);
const RB = () => (
  <AbsoluteFill style={{ background: '#1C222A' }}>
    <Img src={staticFile('img/repost-B2.jpg')} style={{ position: 'absolute', width: '100%', height: '100%', objectFit: 'cover' }} />
    <div style={{ position: 'absolute', left: 0, right: 0, bottom: 12, textAlign: 'center', fontFamily: TYPE_GROSSA, fontWeight: 700, fontSize: 140,
      lineHeight: 1, color: PAPEL, letterSpacing: 2, whiteSpace: 'nowrap', WebkitTextStroke: `3px ${PAPEL}`,
      textShadow: '0 6px 0 rgba(0,0,0,.75), 0 0 24px rgba(0,0,0,.8)' }}>TEMPLARIOS</div>
  </AbsoluteFill>
);
const RC = () => (
  <AbsoluteFill style={{ background: '#c9c2b4' }}>
    <Img src={staticFile('img/repost-C2.jpg')} style={{ position: 'absolute', width: '100%', height: '100%', objectFit: 'cover' }} />
    <div style={{ position: 'absolute', left: 0, right: 90, top: 4, textAlign: 'center', fontFamily: DISPLAY, fontSize: 200, lineHeight: 1,
      color: TINTA, letterSpacing: 5, whiteSpace: 'nowrap', textShadow: '0 5px 0 rgba(233,223,201,.6)' }}>TEMPLARIOS</div>
  </AbsoluteFill>
);
const MAPA = { A, B, C, RA, RB, RC };
export const Thumbnail = ({ variante = 'A' }) => { const V = MAPA[variante] || A; return <V />; };
