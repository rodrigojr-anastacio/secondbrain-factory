// Repost 12/12/2026 do 005 (enchente de Porto Alegre 2024): 3 thumbs de 3 padrões visuais (linha apelativa).
// Bases em public/repost/ (geradas por ~/cache/tmp/repost-relevo/005/bases.py): foto real (Stuckert/PR, CC BY-SA 2.0),
// A = foto do aeroporto (cena-acao) · B = Mercado Público ilhado + régua do Guaíba (numero-estatistica; r2, Gustavo Garbino/PMPA) · C = chuva NASA GPM IMERG sobre Blue Marble (documento-evidencia). Texto e marcadores só aqui. Sem IA de imagem.
// r2 (crivo r1): A troca só o texto ("ATÉ O AEROPORTO" -> "AEROPORTO SUBMERSO", à direita); B refeito (sem satélite dividido). r1 em repost-2026-12-12/historico/r1/.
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
      <Txt x={0} y={612} size={190} cor={C.branco} style={{ left: 'auto', right: 56, textAlign: 'right' }}>AEROPORTO</Txt>
      <Txt x={0} y={776} size={270} style={{ left: 'auto', right: 48, textAlign: 'right' }}>SUBMERSO</Txt>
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
  // B (r3): Mercado Público ilhado (05/05/2024) + régua do Guaíba: cota de inundação 3,00 m × 2024 = 5,35 m (cais Mauá). Sem 1941 (fica no título).
  const y0 = 985, mpx = 148; // 0 m na régua e px por metro
  const Y = (m) => y0 - m * mpx;
  return (
    <AbsoluteFill>
      <Img src={staticFile('repost/b2-mercado.jpg')} style={{ width: 1920, height: 1080 }} />
      <AbsoluteFill style={{ background: 'linear-gradient(180deg, rgba(8,12,28,0.62) 0%, rgba(8,12,28,0.25) 34%, rgba(8,12,28,0) 55%)' }} />
      <svg width={1920} height={1080} style={{ position: 'absolute' }}>
        <rect x={1660} y={Y(6.2)} width={92} height={y0 - Y(6.2)} fill={C.branco} stroke={C.contorno} strokeWidth={10} />
        {[1, 2, 3, 4, 5, 6].map((m) => (
          <g key={m}>
            <line x1={1660} y1={Y(m)} x2={1720} y2={Y(m)} stroke={C.contorno} strokeWidth={8} />
            <text x={1728} y={Y(m) + 12} fontFamily="Anton" fontSize={36} fill={C.contorno}>{m}</text>
          </g>
        ))}
        <rect x={1666} y={Y(5.35)} width={80} height={y0 - Y(5.35)} fill={C.ciano} opacity={0.55} />
        <line x1={1560} y1={Y(3)} x2={1800} y2={Y(3)} stroke={C.branco} strokeWidth={10} strokeDasharray="22 14" />
        <line x1={1530} y1={Y(5.35)} x2={1820} y2={Y(5.35)} stroke={C.contorno} strokeWidth={26} />
        <line x1={1530} y1={Y(5.35)} x2={1820} y2={Y(5.35)} stroke={C.vermelho} strokeWidth={16} />
      </svg>
      <Chip x={1290} y={Y(5.35) - 38} size={40} bg={C.vermelho}>2024</Chip>
      <Chip x={1150} y={Y(3) - 6} size={32} bg={C.branco} cor={C.contorno}>COTA DE INUNDAÇÃO</Chip>
      <Txt x={56} y={30} size={150} cor={C.branco}>GUAÍBA</Txt>
      <Txt x={48} y={168} size={330}>5,35 m</Txt>
      <Chip x={40} y={1000} size={30}>MERCADO PÚBLICO · PORTO ALEGRE · 5 MAI 2024</Chip>
    </AbsoluteFill>
  );
};
