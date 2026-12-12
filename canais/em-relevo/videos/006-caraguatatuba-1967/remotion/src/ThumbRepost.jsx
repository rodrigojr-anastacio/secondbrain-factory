// Repost 12/12/2026 (linha apelativa) · 006 Caraguatatuba 1967 × São Sebastião 2023 · 3 thumbs, 3 padrões, 3 heróis:
// r2 (crivo r1): A só troca o texto; B tira ⚠ e pergunta; C troca foto e texto.
// r3 (crivo r2): A mantido; B vira foto real da cidade sob a serra + "135 MIL EMBAIXO"; C mesma foto, "DESCOLOU" numa linha embaixo à esquerda.
// A documento-evidencia: Sentinel-2 25/02/2023 (São Sebastião), elipse + seta vermelhas, "DEZENAS DE UMA VEZ"
// B (r3) cena-lugar: Caraguatatuba vista do alto da serra (Commons CC BY-SA 3.0, 2007), seta do texto para a cidade, "135 MIL EMBAIXO"
// C cena-acao: solo laranja arrancado na beira da estrada, Ubatuba (Defesa Civil de Ubatuba/Gov. SP, CC BY 2.0, 19/02/2023), seta, "DESCOLOU" (r3)
// Texto no código, sem IA. Bases em public/repost/ (cópia de ../repost-2026-12-12/base/).
import React, { useState } from 'react';
import { AbsoluteFill, Img, staticFile, delayRender, continueRender } from 'remotion';

const COR = { amarelo: '#FFD23F', branco: '#FBF8F1', contorno: '#0E1426', vermelho: '#E8202E', ciano: '#3FD8FF' };
const traco = (px) => ({ WebkitTextStroke: `${px}px ${COR.contorno}`, paintOrder: 'stroke fill' });
const sombra = '0 10px 0 rgba(8,12,28,0.65), 0 26px 60px rgba(0,0,0,0.75)';

const useFontes = () => {
  const [h] = useState(() => delayRender('fontes'));
  useState(() => {
    Promise.all([
      new FontFace('Anton', `url(${staticFile('repost/Anton-Regular.ttf')})`).load(),
      new FontFace('PlexMonoB', `url(${staticFile('repost/IBMPlexMono-Bold.ttf')})`).load(),
    ]).then((fs) => { fs.forEach((f) => document.fonts.add(f)); continueRender(h); });
  });
};

const Etiqueta = ({ txt, style }) => (
  <div style={{ position: 'absolute', fontFamily: 'PlexMonoB', fontSize: 40, letterSpacing: 3, color: COR.branco, background: 'rgba(14,20,38,0.88)', padding: '8px 18px', borderRadius: 6, ...style }}>{txt}</div>
);

// triângulo de alerta (Anton não tem ⚠)
const Alerta = ({ x, y, s = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <path d="M 0 -95 L 105 85 L -105 85 Z" fill={COR.vermelho} stroke="#fff" strokeWidth={12} strokeLinejoin="round" />
    <rect x={-11} y={-45} width={22} height={78} rx={8} fill="#fff" />
    <circle cx={0} cy={60} r={13} fill="#fff" />
  </g>
);

export const ThumbRepost = ({ v }) => {
  useFontes();
  if (v === 'A') return (
    <AbsoluteFill style={{ background: '#000' }}>
      <Img src={staticFile('repost/C-sentinel2-sao-sebastiao.jpg')} style={{ position: 'absolute', width: 1920, height: 1080 }} />
      <AbsoluteFill style={{ background: 'linear-gradient(160deg, rgba(5,20,10,0.75) 0%, rgba(5,20,10,0.35) 30%, rgba(0,0,0,0) 50%)' }} />
      <svg width={1920} height={1080} style={{ position: 'absolute', left: 0, top: 0 }}>
        <ellipse cx={1150} cy={560} rx={520} ry={250} fill="none" stroke="#fff" strokeWidth={30} opacity={0.9} />
        <ellipse cx={1150} cy={560} rx={520} ry={250} fill="none" stroke={COR.vermelho} strokeWidth={18} />
        <path d="M 1500 760 C 1560 820, 1520 880, 1470 900" fill="none" stroke="#fff" strokeWidth={34} strokeLinecap="round" />
        <path d="M 1500 760 C 1560 820, 1520 880, 1470 900" fill="none" stroke={COR.vermelho} strokeWidth={20} strokeLinecap="round" />
        <polygon points="1405,905 1490,860 1490,950" fill={COR.vermelho} stroke="#fff" strokeWidth={8} strokeLinejoin="round" transform="rotate(-20 1460 905)" />
      </svg>
      <div style={{ position: 'absolute', left: 50, top: 0, fontFamily: 'Anton', fontSize: 270, lineHeight: 0.98, color: COR.branco, textShadow: sombra, ...traco(16) }}>DEZENAS</div>
      <div style={{ position: 'absolute', left: 50, top: 262, fontFamily: 'Anton', fontSize: 150, lineHeight: 0.98, color: COR.amarelo, textShadow: sombra, ...traco(12) }}>DE UMA VEZ</div>
      <Etiqueta txt="SÃO SEBASTIÃO (SP) · FEV 2023" style={{ left: 40, bottom: 34 }} />
    </AbsoluteFill>
  );
  // B (r3): foto real de Caraguatatuba vista do alto da serra (basiliovideo/Panoramio, Commons, CC BY-SA 3.0, 15/05/2007),
  // 2816×2112 → 1920×1440, faixa y 170–1250: mar no alto (texto), cidade no meio, encosta da serra na frente
  if (v === 'B') return (
    <AbsoluteFill style={{ background: '#000', overflow: 'hidden' }}>
      <Img src={staticFile('repost/B-caraguatatuba-vista-da-serra-2007.jpg')} style={{ position: 'absolute', left: 0, top: -170, width: 1920, height: 1440, filter: 'saturate(1.6) contrast(1.38) brightness(0.95)' }} />
      <AbsoluteFill style={{ background: 'linear-gradient(180deg, rgba(10,14,30,0.92) 0%, rgba(10,14,30,0.7) 22%, rgba(10,14,30,0) 36%)' }} />
      <AbsoluteFill style={{ background: 'linear-gradient(0deg, rgba(5,15,8,0.55) 0%, rgba(5,15,8,0) 22%)' }} />
      <svg width={1920} height={1080} style={{ position: 'absolute', left: 0, top: 0 }}>
        <path d="M 1640 250 C 1660 360, 1560 440, 1420 470" fill="none" stroke="#fff" strokeWidth={36} strokeLinecap="round" />
        <path d="M 1640 250 C 1660 360, 1560 440, 1420 470" fill="none" stroke={COR.vermelho} strokeWidth={22} strokeLinecap="round" />
        <polygon points="1340,482 1430,430 1435,520" fill={COR.vermelho} stroke="#fff" strokeWidth={8} strokeLinejoin="round" />
      </svg>
      <div style={{ position: 'absolute', left: 0, width: 1920, top: 4, textAlign: 'center', fontFamily: 'Anton', fontSize: 236, lineHeight: 1, whiteSpace: 'nowrap', textShadow: sombra, ...traco(16) }}>
        <span style={{ color: COR.branco }}>135 MIL </span><span style={{ color: COR.amarelo }}>EMBAIXO</span>
      </div>
      <Etiqueta txt="CARAGUATATUBA (SP) · VISTA DA SERRA · 2007" style={{ left: 40, bottom: 34 }} />
    </AbsoluteFill>
  );
  // C (r3): foto 3840×2880 recortada em 16:9 (faixa y 360–2520), escala 0,5; 1 palavra numa linha EMBAIXO à esquerda, etiqueta no alto
  // (r3: fora do alto-esquerda da 004-B r2 e do alto-direita da 004-B r3 "NEM METADE DA CHUVA")
  return (
    <AbsoluteFill style={{ background: '#000', overflow: 'hidden' }}>
      <Img src={staticFile('repost/C-ubatuba-estrada.jpg')} style={{ position: 'absolute', left: 0, top: -180, width: 1920, height: 1440, filter: 'saturate(1.2) contrast(1.06)' }} />
      <AbsoluteFill style={{ background: 'linear-gradient(0deg, rgba(10,14,30,0.88) 0%, rgba(10,14,30,0.55) 18%, rgba(10,14,30,0) 36%)' }} />
      <svg width={1920} height={1080} style={{ position: 'absolute', left: 0, top: 0 }}>
        <path d="M 1060 880 C 1300 880, 1430 780, 1440 640" fill="none" stroke="#fff" strokeWidth={36} strokeLinecap="round" />
        <path d="M 1060 880 C 1300 880, 1430 780, 1440 640" fill="none" stroke={COR.vermelho} strokeWidth={22} strokeLinecap="round" />
        <polygon points="1450,560 1395,645 1490,650" fill={COR.vermelho} stroke="#fff" strokeWidth={8} strokeLinejoin="round" />
      </svg>
      <div style={{ position: 'absolute', left: 46, bottom: 4, fontFamily: 'Anton', fontSize: 260, lineHeight: 1, color: COR.amarelo, textShadow: sombra, ...traco(16) }}>DESCOLOU</div>
      <Etiqueta txt="UBATUBA (SP) · 19 FEV 2023" style={{ left: 40, top: 34 }} />
    </AbsoluteFill>
  );
};
