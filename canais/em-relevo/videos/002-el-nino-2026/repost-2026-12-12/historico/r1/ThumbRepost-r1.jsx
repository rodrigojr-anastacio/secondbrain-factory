// Repost 12/12/2026 do 002 (Super El Niño): 3 thumbs A/B/C para o "Testar e comparar".
// A mapa-lugar: Brasil sobre NASA Blue Marble (domínio público) com a previsão do verão (Painel El Niño nº 5:
//   calor acima do normal em quase todo o país; RS abaixo) + ⚠ vermelho em SVG + "SUA CIDADE?".
// B numero-estatistica: "581 mm EM 1 MÊS" + silhueta de SC (IBGE) com Dionísio Cerqueira (INMET, out/2026).
// C cena-acao: Manaus engolida pela fumaça (foto real Amazônia Real/Bruno Kelly, 08/09/2020, CC BY 2.0) + "CADÊ MANAUS?".
// Texto composto no código; bases em public/repost/ (scripts em ~/cache/tmp/repost-relevo/002/scripts/bases.py). Sem IA.
import React, { useEffect, useState } from 'react';
import { AbsoluteFill, Img, staticFile, delayRender, continueRender } from 'remotion';

const AMARELO = '#FFD23F', CONTORNO = '#0E1426', CIANO = '#3FD8FF', BRANCO = '#FBF8F1', VERMELHO = '#E8282D';

const useFontes = () => {
  const [h] = useState(() => delayRender('fontes'));
  useEffect(() => {
    const fs = [new FontFace('Anton', `url(${staticFile('repost/fontes/Anton-Regular.ttf')})`),
      new FontFace('PlexMono', `url(${staticFile('repost/fontes/IBMPlexMono-Bold.ttf')})`, { weight: '700' })];
    Promise.all(fs.map((f) => f.load())).then((ok) => { ok.forEach((f) => document.fonts.add(f)); continueRender(h); });
  }, [h]);
};

const Txt = ({ children, left, top, size, cor = AMARELO, traco = 16, rot = 0, lh = 0.92, align = 'left', width }) => (
  <div style={{ position: 'absolute', left, top, width, textAlign: align, fontFamily: 'Anton', fontSize: size, lineHeight: lh, color: cor,
    WebkitTextStroke: `${traco}px ${CONTORNO}`, paintOrder: 'stroke fill', transform: `rotate(${rot}deg)`,
    textShadow: '0 10px 0 rgba(14,20,38,0.55), 0 22px 48px rgba(0,0,0,0.6)', letterSpacing: '0.01em' }}>{children}</div>
);

const Chip = ({ children, left, top, bg = CONTORNO, cor = BRANCO, size = 40, rot = 0 }) => (
  <div style={{ position: 'absolute', left, top, background: bg, color: cor, fontFamily: 'PlexMono', fontWeight: 700, fontSize: size,
    letterSpacing: '0.06em', padding: '8px 22px', transform: `rotate(${rot}deg)`, boxShadow: '0 12px 30px rgba(0,0,0,0.45)' }}>{children}</div>
);

const Alerta = ({ left, top, w }) => (
  <svg style={{ position: 'absolute', left, top, filter: 'drop-shadow(0 18px 30px rgba(0,0,0,0.55))' }} width={w} height={w * 0.9} viewBox="0 0 200 180">
    <path d="M100 8 L194 172 L6 172 Z" fill={VERMELHO} stroke={BRANCO} strokeWidth="12" strokeLinejoin="round" />
    <rect x="89" y="58" width="22" height="66" rx="8" fill={BRANCO} />
    <circle cx="100" cy="146" r="13" fill={BRANCO} />
  </svg>
);

const Circulo = ({ cx, cy, r, larg = 16 }) => (
  <svg style={{ position: 'absolute', left: cx - r - larg, top: cy - r - larg, filter: 'drop-shadow(0 6px 14px rgba(0,0,0,0.5))' }}
    width={2 * (r + larg)} height={2 * (r + larg)}>
    <ellipse cx={r + larg} cy={r + larg} rx={r} ry={r * 0.92} fill="none" stroke={VERMELHO} strokeWidth={larg} />
  </svg>
);

export const ThumbRepost = ({ v }) => {
  useFontes();
  if (v === 'C') return (
    <AbsoluteFill>
      <Img src={staticFile('repost/manaus-base.jpg')} style={{ width: 1920, height: 1080 }} />
      <AbsoluteFill style={{ background: 'linear-gradient(0deg, rgba(14,20,38,0.55) 0%, rgba(14,20,38,0) 45%)' }} />
      <Circulo cx={428} cy={392} r={150} />
      <Txt left={60} top={545} size={265} cor={BRANCO}>CADÊ</Txt>
      <Txt left={60} top={780} size={265}>MANAUS?</Txt>
    </AbsoluteFill>
  );
  if (v === 'B') return (
    <AbsoluteFill>
      <Img src={staticFile('repost/sc-base.jpg')} style={{ width: 1920, height: 1080 }} />
      <Txt left={60} top={90} size={520} cor={BRANCO} traco={20} lh={0.9}>581<span style={{ fontSize: 210, color: CIANO }}> mm</span></Txt>
      <Txt left={80} top={650} size={210} rot={-2}>EM 1 MÊS</Txt>
      <Chip left={1260} top={900} size={44}>SANTA CATARINA</Chip>
    </AbsoluteFill>
  );
  return (
    <AbsoluteFill>
      <Img src={staticFile('repost/brasil-base.jpg')} style={{ width: 1920, height: 1080 }} />
      <Alerta left={1395} top={70} w={330} />
      <Txt left={1250} top={430} size={240} align="center" width={620} cor={BRANCO}>SUA</Txt>
      <Txt left={1250} top={650} size={200} align="center" width={620}>CIDADE?</Txt>
      <Chip left={40} top={1000} size={34} rot={0}>VERÃO 2026/27 · PREVISÃO</Chip>
    </AbsoluteFill>
  );
};
