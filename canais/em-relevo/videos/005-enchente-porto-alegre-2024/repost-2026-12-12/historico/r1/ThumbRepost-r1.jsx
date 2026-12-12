// Repost 12/12/2026 do 005 (enchente de Porto Alegre 2024): 3 thumbs de 3 padrões visuais (linha apelativa).
// Bases em public/repost/ (geradas por ~/cache/tmp/repost-relevo/005/bases.py): foto real (Stuckert/PR, CC BY-SA 2.0),
// A = foto do aeroporto (cena-acao) · B = MODIS Aqua antes x depois (NASA GIBS) · C = chuva NASA GPM IMERG sobre Blue Marble (documento-evidencia). Texto e marcadores só aqui. Sem IA de imagem.
import React, { useState, useEffect } from 'react';
import { AbsoluteFill, Img, staticFile, delayRender, continueRender } from 'remotion';

const C = { amarelo: '#FFD23F', branco: '#FBF8F1', contorno: '#0E1426', ciano: '#3FD8FF', vermelho: '#E8262B', navy: '#101830' };
const contorno = (px) => ({ WebkitTextStroke: `${px}px ${C.contorno}`, paintOrder: 'stroke fill' });
const sombra = '0 10px 0 rgba(8,12,28,0.65), 0 26px 60px rgba(0,0,0,0.75)';
const MONO = 'IBM Plex Mono';

const useFontes = () => {
  const [h] = useState(() => delayRender('fontes'));
  useEffect(() => {
    Promise.all([
      new FontFace('Anton', `url(${staticFile('repost/Anton-Regular.ttf')})`),
      new FontFace(MONO, `url(${staticFile('repost/IBMPlexMono-Bold.ttf')})`, { weight: '700' }),
    ].map((f) => f.load().then((ff) => document.fonts.add(ff)))).then(() => continueRender(h));
  }, [h]);
};

const Txt = ({ children, x, y, size, cor = C.amarelo, stroke = 16, style = {} }) => (
  <div style={{ position: 'absolute', left: x, top: y, fontFamily: 'Anton', fontSize: size, lineHeight: 0.95, color: cor,
    textShadow: sombra, letterSpacing: 2, whiteSpace: 'nowrap', ...contorno(stroke), ...style }}>{children}</div>
);
const Chip = ({ children, x, y, bg = C.navy, cor = C.branco, size = 40, style = {} }) => (
  <div style={{ position: 'absolute', left: x, top: y, background: bg, color: cor, fontFamily: MONO, fontWeight: 700, fontSize: size,
    padding: '8px 18px', letterSpacing: 2, borderRadius: 4, boxShadow: '0 6px 18px rgba(0,0,0,0.5)', whiteSpace: 'nowrap', ...style }}>{children}</div>
);
const Seta = ({ x1, y1, x2, y2, w = 22, cor = C.vermelho }) => {
  const a = Math.atan2(y2 - y1, x2 - x1), L = 64;
  const p1 = [x2 - L * Math.cos(a - 0.5), y2 - L * Math.sin(a - 0.5)], p2 = [x2 - L * Math.cos(a + 0.5), y2 - L * Math.sin(a + 0.5)];
  const xe = x2 - (L * 0.7) * Math.cos(a), ye = y2 - (L * 0.7) * Math.sin(a);
  return (<g>
    <line x1={x1} y1={y1} x2={xe} y2={ye} stroke={C.contorno} strokeWidth={w + 12} strokeLinecap="round" />
    <polygon points={`${x2},${y2} ${p1} ${p2}`} fill={C.contorno} stroke={C.contorno} strokeWidth={12} strokeLinejoin="round" />
    <line x1={x1} y1={y1} x2={xe} y2={ye} stroke={cor} strokeWidth={w} strokeLinecap="round" />
    <polygon points={`${x2},${y2} ${p1} ${p2}`} fill={cor} />
  </g>);
};

export const ThumbRepost = ({ v }) => {
  useFontes();
  if (v === 'A') return (
    <AbsoluteFill>
      <Img src={staticFile('repost/a-aeroporto.jpg')} style={{ width: 1920, height: 1080 }} />
      <AbsoluteFill style={{ background: 'linear-gradient(180deg, rgba(8,12,28,0) 48%, rgba(8,12,28,0.55) 100%)' }} />
      <svg width={1920} height={1080} style={{ position: 'absolute' }}>
        <ellipse cx={905} cy={372} rx={470} ry={205} fill="none" stroke={C.contorno} strokeWidth={30} />
        <ellipse cx={905} cy={372} rx={470} ry={205} fill="none" stroke={C.vermelho} strokeWidth={18} />
      </svg>
      <Chip x={40} y={36}>PORTO ALEGRE · 5 MAI 2024</Chip>
      <Txt x={60} y={600} size={200} cor={C.branco}>ATÉ O</Txt>
      <Txt x={52} y={770} size={290}>AEROPORTO</Txt>
    </AbsoluteFill>
  );
  if (v === 'C') return (
    <AbsoluteFill>
      <Img src={staticFile('repost/b-chuva.jpg')} style={{ width: 1920, height: 1080 }} />
      <AbsoluteFill style={{ background: 'linear-gradient(90deg, rgba(8,12,28,0.45) 0%, rgba(8,12,28,0) 40%)' }} />
      <svg width={1920} height={1080} style={{ position: 'absolute' }}>
        <Seta x1={985} y1={545} x2={1395} y2={612} />
        <Seta x1={1215} y1={300} x2={1415} y2={580} />
        <Seta x1={1560} y1={360} x2={1462} y2={575} />
        <circle cx={1443} cy={617} r={34} fill={C.branco} stroke={C.contorno} strokeWidth={10} />
        <circle cx={1443} cy={617} r={62} fill="none" stroke={C.vermelho} strokeWidth={12} />
      </svg>
      <Chip x={1290} y={690} bg={C.branco} cor={C.contorno} size={44}>PORTO ALEGRE</Chip>
      <Chip x={1225} y={30} size={30}>CHUVA · 27 ABR–5 MAI 2024 · NASA</Chip>
      <Txt x={50} y={560} size={250}>DESCEU</Txt>
      <Txt x={50} y={800} size={250} cor={C.branco}>TUDO</Txt>
    </AbsoluteFill>
  );
  return (
    <AbsoluteFill>
      <Img src={staticFile('repost/c-antes-depois.jpg')} style={{ width: 1920, height: 1080 }} />
      <div style={{ position: 'absolute', left: 954, top: 0, width: 12, height: 1080, background: C.branco, boxShadow: '0 0 20px rgba(0,0,0,0.6)' }} />
      <svg width={1920} height={1080} style={{ position: 'absolute' }}>
        <circle cx={1430} cy={360} r={150} fill="none" stroke={C.contorno} strokeWidth={30} />
        <circle cx={1430} cy={360} r={150} fill="none" stroke={C.vermelho} strokeWidth={18} />
      </svg>
      <Chip x={36} y={34} size={44}>20 ABR</Chip>
      <Chip x={1000} y={34} size={44} bg={C.vermelho}>9 MAI 2024</Chip>
      <Chip x={1600} y={200} size={34} bg={C.branco} cor={C.contorno}>GUAÍBA</Chip>
      <Txt x={40} y={640} size={200} cor={C.branco}>ÁGUA</Txt>
      <Txt x={40} y={810} size={250}>PRESA</Txt>
    </AbsoluteFill>
  );
};
