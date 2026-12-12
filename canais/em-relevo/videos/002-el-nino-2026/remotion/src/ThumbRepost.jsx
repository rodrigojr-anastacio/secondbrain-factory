// Repost 12/12/2026 do 002 (Super El Niño), RODADA 2: 3 thumbs A/B/C para o "Testar e comparar".
// (r1 guardada em repost-2026-12-12/historico/r1/ThumbRepost-r1.jsx)
// A cena-acao: queimada noturna real em Apuí (AM), 10/08/2020 (Bruno Kelly/Amazônia Real, CC BY 2.0), rótulo honesto
//   "APUÍ (AM) · AGO 2020" + "NÃO ACABOU".
// B mapa-lugar: o Sul do Brasil engolido pelo sistema de tempestades de 04/11/2026 (NASA MODIS Terra via GIBS, domínio
//   público) + UFs do IBGE, SC em vermelho + "ENGOLIU O SUL".
// C documento-evidencia: Manaus sob o véu de fumaça em 09/10/2026 visto pelo MODIS Terra (NASA GIBS, domínio público),
//   mira vermelha em Manaus, carimbo de data + "VISTA DO ESPAÇO".
// Texto composto no código; bases em public/repost/ (scripts em ~/cache/tmp/repost-relevo/002/scripts/bases_r2.py). Sem IA.
import React, { useEffect, useState } from 'react';
import { AbsoluteFill, Img, staticFile, delayRender, continueRender } from 'remotion';

const AMARELO = '#FFD23F', CONTORNO = '#0E1426', BRANCO = '#FBF8F1', VERMELHO = '#E8282D';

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
    textShadow: '0 10px 0 rgba(14,20,38,0.55), 0 22px 48px rgba(0,0,0,0.6)', letterSpacing: '0.01em', whiteSpace: 'nowrap' }}>{children}</div>
);

const Chip = ({ children, left, top, right, bg = CONTORNO, cor = BRANCO, size = 40, rot = 0 }) => (
  <div style={{ position: 'absolute', left, top, right, background: bg, color: cor, fontFamily: 'PlexMono', fontWeight: 700, fontSize: size,
    letterSpacing: '0.06em', padding: '8px 22px', transform: `rotate(${rot}deg)`, boxShadow: '0 12px 30px rgba(0,0,0,0.45)' }}>{children}</div>
);

// mira (alvo) vermelha: círculo + 4 traços, sem elipse grande
const Mira = ({ cx, cy, r = 70 }) => {
  const L = r * 1.9, s = 2 * L;
  return (
    <svg style={{ position: 'absolute', left: cx - L, top: cy - L, filter: 'drop-shadow(0 6px 14px rgba(0,0,0,0.55))' }} width={s} height={s}>
      <g stroke={CONTORNO} strokeWidth="22" fill="none" strokeLinecap="round">
        <circle cx={L} cy={L} r={r} />
        <line x1={L} y1={4} x2={L} y2={L - r * 0.55} /><line x1={L} y1={s - 4} x2={L} y2={L + r * 0.55} />
        <line x1={4} y1={L} x2={L - r * 0.55} y2={L} /><line x1={s - 4} y1={L} x2={L + r * 0.55} y2={L} />
      </g>
      <g stroke={VERMELHO} strokeWidth="11" fill="none" strokeLinecap="round">
        <circle cx={L} cy={L} r={r} />
        <line x1={L} y1={4} x2={L} y2={L - r * 0.55} /><line x1={L} y1={s - 4} x2={L} y2={L + r * 0.55} />
        <line x1={4} y1={L} x2={L - r * 0.55} y2={L} /><line x1={s - 4} y1={L} x2={L + r * 0.55} y2={L} />
      </g>
      <circle cx={L} cy={L} r={9} fill={VERMELHO} stroke={BRANCO} strokeWidth="4" />
    </svg>
  );
};

export const ThumbRepost = ({ v }) => {
  useFontes();
  if (v === 'C') return (
    <AbsoluteFill>
      <Img src={staticFile('repost/c-manaus-sat.jpg')} style={{ width: 1920, height: 1080 }} />
      <AbsoluteFill style={{ background: 'linear-gradient(0deg, rgba(14,20,38,0.62) 0%, rgba(14,20,38,0) 42%)' }} />
      <Mira cx={769} cy={454} r={78} />
      <Chip left={880} top={395} size={46} bg={VERMELHO}>MANAUS</Chip>
      <Chip left={40} top={40} size={36}>9 OUT 2026 · NASA MODIS</Chip>
      <Txt left={0} top={700} width={1920} align="center" size={250} cor={BRANCO}>VISTA DO <span style={{ color: AMARELO }}>ESPAÇO</span></Txt>
    </AbsoluteFill>
  );
  if (v === 'B') return (
    <AbsoluteFill>
      <Img src={staticFile('repost/b-sul.jpg')} style={{ width: 1920, height: 1080 }} />
      <AbsoluteFill style={{ background: 'linear-gradient(90deg, rgba(14,20,38,0.0) 55%, rgba(14,20,38,0.35) 100%)' }} />
      <Chip left={1500} top={330} size={40} bg={VERMELHO}>SC</Chip>
      <Chip left={40} top={40} size={36}>SUL DO BRASIL · 4 NOV 2026 · NASA</Chip>
      <AbsoluteFill style={{ background: 'linear-gradient(0deg, rgba(14,20,38,0.55) 0%, rgba(14,20,38,0) 35%)' }} />
      <Txt left={0} top={745} width={1920} align="center" size={270} cor={AMARELO}>ENGOLIU <span style={{ color: BRANCO }}>O SUL</span></Txt>
    </AbsoluteFill>
  );
  return (
    <AbsoluteFill>
      <Img src={staticFile('repost/a-fogo.jpg')} style={{ width: 1920, height: 1080 }} />
      <Chip left={40} top={40} size={46}>APUÍ (AM) · AGO 2020</Chip>
      <Txt left={980} top={560} size={250} cor={BRANCO} width={900} align="right">NÃO</Txt>
      <Txt left={780} top={790} size={250} cor={AMARELO} width={1100} align="right">ACABOU</Txt>
    </AbsoluteFill>
  );
};
