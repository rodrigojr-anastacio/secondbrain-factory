// Thumbs do repost do 001 (tornados no Sul), 12/12/2026. Sem IA: foto CC BY 4.0, Blue Marble (NASA) + UFs IBGE, ícones SVG no código.
// r2 (crivo r1): A cena-acao com rótulo honesto PIRACICABA (SP) · JAN 2025 · B numero-estatistica em fundo de tempestade, funis escalando para vermelho · C mapa-lugar: América do Sul, seta Amazônia → Andes → Sul + 7 X + "DA AMAZÔNIA?".
import React, { useEffect, useState } from 'react';
import { AbsoluteFill, Img, staticFile, delayRender, continueRender } from 'remotion';
import pontos from '../public/repost/C2-pontos.json';
const C = { navy: '#1F2A44', tinta: '#0E1426', amarelo: '#FFD23F', branco: '#FBF8F1', vermelho: '#E8302F' };
const contorno = (px) => ({ WebkitTextStroke: `${px}px ${C.tinta}`, paintOrder: 'stroke fill' });
const sombra = '0 10px 0 rgba(8,12,28,0.55), 0 24px 60px rgba(0,0,0,0.6)';
const useFontes = () => {
  const [h] = useState(() => delayRender('fontes'));
  useEffect(() => {
    Promise.all([['Anton', 'Anton-Regular.ttf'], ['PlexMono', 'IBMPlexMono-Bold.ttf']].map(([f, a]) => {
      const ff = new FontFace(f, `url(${staticFile('repost/fonts/' + a)})`); document.fonts.add(ff); return ff.load();
    })).then(() => continueRender(h));
  }, [h]);
};
const Funil = ({ x, y, s, cor }) => (
  <g transform={`translate(${x},${y}) scale(${s})`} stroke={cor} strokeLinecap="round" fill="none">
    <path d="M-34 0 L34 0" strokeWidth="11" />
    <path d="M-22 17 L30 17" strokeWidth="11" />
    <path d="M-20 34 L16 34" strokeWidth="11" />
    <path d="M-6 51 L20 51" strokeWidth="10" />
    <path d="M-4 67 L10 67" strokeWidth="9" />
    <path d="M4 82 L8 82" strokeWidth="8" />
  </g>
);
const X = ({ x, y, s = 1 }) => (
  <g transform={`translate(${x},${y}) scale(${s})`}>
    <path d="M-30 -30 L30 30 M30 -30 L-30 30" stroke="#fff" strokeWidth="28" strokeLinecap="round" />
    <path d="M-30 -30 L30 30 M30 -30 L-30 30" stroke={C.vermelho} strokeWidth="17" strokeLinecap="round" />
  </g>
);
// curva suave (Catmull-Rom → Bézier) pelos pontos da seta
const curva = (pts) => {
  let d = `M${pts[0][0]} ${pts[0][1]}`;
  for (let i = 0; i < pts.length - 1; i++) {
    const p0 = pts[Math.max(i - 1, 0)], p1 = pts[i], p2 = pts[i + 1], p3 = pts[Math.min(i + 2, pts.length - 1)];
    const c1 = [p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6], c2 = [p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6];
    d += ` C${c1[0]} ${c1[1]} ${c2[0]} ${c2[1]} ${p2[0]} ${p2[1]}`;
  }
  return d;
};
const mix = (a, b, t) => '#' + [0, 2, 4].map((k) => Math.round(parseInt(a.substr(k + 1, 2), 16) * (1 - t) + parseInt(b.substr(k + 1, 2), 16) * t).toString(16).padStart(2, '0')).join('');
const Rotulo = ({ children, style }) => (
  <div style={{ position: 'absolute', fontFamily: 'PlexMono', fontWeight: 700, fontSize: 38, letterSpacing: 2, color: '#fff', background: 'rgba(14,20,38,.86)', padding: '8px 18px', borderRadius: 4, ...style }}>{children}</div>
);
export const ThumbRepost = ({ v }) => {
  useFontes();
  if (v === 'A') return (
    <AbsoluteFill style={{ background: '#222' }}>
      <Img src={staticFile('repost/A-base.jpg')} style={{ width: 1920, height: 1080 }} />
      <AbsoluteFill style={{ background: 'linear-gradient(270deg, rgba(8,12,28,0.35) 0%, rgba(8,12,28,0) 45%)' }} />
      <svg width="1920" height="1080" style={{ position: 'absolute' }}>
        <ellipse cx="540" cy="250" rx="470" ry="215" fill="none" stroke="#fff" strokeWidth="30" transform="rotate(-6 540 250)" opacity="0.9" />
        <ellipse cx="540" cy="250" rx="470" ry="215" fill="none" stroke={C.vermelho} strokeWidth="18" transform="rotate(-6 540 250)" />
      </svg>
      <div style={{ position: 'absolute', right: 70, top: 330, textAlign: 'right', fontFamily: 'Anton', lineHeight: 0.95, textShadow: sombra }}>
        <div style={{ fontSize: 290, color: C.branco, ...contorno(16) }}>SUA</div>
        <div style={{ fontSize: 290, color: C.amarelo, ...contorno(16) }}>CIDADE?</div>
      </div>
      <Rotulo style={{ left: 40, bottom: 40 }}>PIRACICABA (SP) · JAN 2025</Rotulo>
    </AbsoluteFill>
  );
  if (v === 'B') {
    const fun = [];
    const cols = 12, x0 = 80, y0 = 70, dx = 84, dy = 122;
    for (let i = 0; i < 92; i++) {
      const c = i % cols, r = Math.floor(i / cols);
      const t = Math.max(0, (i - 30) / 61); // os primeiros ficam claros e escalam até o vermelho
      const cor = t < 0.5 ? mix('#C9D2E3', '#FF9A2E', t * 2) : mix('#FF9A2E', '#FF2A22', (t - 0.5) * 2);
      fun.push(<Funil key={i} x={x0 + c * dx} y={y0 + r * dy} s={1.0} cor={cor} />);
    }
    const ux = x0 + (91 % cols) * dx, uy = y0 + Math.floor(91 / cols) * dy;
    return (
      <AbsoluteFill style={{ background: 'radial-gradient(ellipse at 30% 110%, #5a1414 0%, #26141a 35%, #0d1018 70%, #06070b 100%)' }}>
        <AbsoluteFill style={{ background: 'radial-gradient(ellipse at 70% -10%, rgba(120,135,160,.35) 0%, rgba(0,0,0,0) 55%)' }} />
        <svg width="1920" height="1080" style={{ position: 'absolute' }}>
          {fun}
          <circle cx={ux + 2} cy={uy + 40} r="64" fill="none" stroke="#fff" strokeWidth="22" opacity="0.9" />
          <circle cx={ux + 2} cy={uy + 40} r="64" fill="none" stroke={C.vermelho} strokeWidth="13" />
        </svg>
        <div style={{ position: 'absolute', right: 60, top: 150, textAlign: 'center', fontFamily: 'Anton', lineHeight: 0.9 }}>
          <div style={{ fontSize: 580, color: C.amarelo, textShadow: '0 12px 0 rgba(0,0,0,0.6), 0 0 80px rgba(255,80,40,.35)', ...contorno(20) }}>92</div>
          <div style={{ display: 'inline-block', fontSize: 150, color: '#fff', background: C.vermelho, padding: '0 34px', marginTop: 14, ...contorno(8) }}>EM 1 ANO</div>
        </div>
      </AbsoluteFill>
    );
  }
  const s = pontos.seta, n = s.length, a = s[n - 2], b = s[n - 1];
  const ang = Math.atan2(b[1] - a[1], b[0] - a[0]) * 180 / Math.PI;
  return (
    <AbsoluteFill style={{ background: '#0b2a55' }}>
      <Img src={staticFile('repost/C2-base.jpg')} style={{ width: 1920, height: 1080 }} />
      <AbsoluteFill style={{ background: 'linear-gradient(90deg, rgba(6,10,24,0) 55%, rgba(6,10,24,0.45) 100%)' }} />
      <svg width="1920" height="1080" style={{ position: 'absolute' }}>
        <defs>
          <linearGradient id="g" gradientUnits="userSpaceOnUse" x1={s[0][0]} y1={s[0][1]} x2={b[0]} y2={b[1]}>
            <stop offset="0" stopColor="#FFB02E" /><stop offset="0.55" stopColor="#FF6A1F" /><stop offset="1" stopColor="#FF2A22" />
          </linearGradient>
        </defs>
        <path d={curva(s)} fill="none" stroke="#fff" strokeWidth="78" strokeLinecap="round" opacity="0.95" />
        <path d={curva(s)} fill="none" stroke="url(#g)" strokeWidth="58" strokeLinecap="round" />
        <g transform={`translate(${b[0]},${b[1]}) rotate(${ang})`}>
          <path d="M-10 -78 L92 0 L-10 78 Z" fill="#fff" stroke="#fff" strokeWidth="16" strokeLinejoin="round" />
          <path d="M-4 -60 L74 0 L-4 60 Z" fill="#FF2A22" />
        </g>
        {Object.entries(pontos.marcas).map(([k, [x, y]]) => <X key={k} x={x} y={y} s={0.74} />)}
      </svg>
      <Rotulo style={{ left: pontos.rotulos['AMAZÔNIA'][0] - 150, top: pontos.rotulos['AMAZÔNIA'][1] - 20, fontSize: 44 }}>AMAZÔNIA</Rotulo>
      <Rotulo style={{ left: pontos.rotulos['ANDES'][0] - 100, top: pontos.rotulos['ANDES'][1] - 30, fontSize: 44 }}>ANDES</Rotulo>
      <div style={{ position: 'absolute', right: 45, top: 590, textAlign: 'right', fontFamily: 'Anton', lineHeight: 0.95, textShadow: sombra }}>
        <div style={{ fontSize: 200, color: C.branco, ...contorno(14) }}>DA</div>
        <div style={{ fontSize: 200, color: C.amarelo, ...contorno(14) }}>AMAZÔNIA?</div>
      </div>
    </AbsoluteFill>
  );
};
