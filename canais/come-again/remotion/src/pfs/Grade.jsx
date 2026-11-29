import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { DISPLAY, CARVAO, MAGENTA, PAPEL, BRANCO, W, H } from '../estilo.jsx';
import { Fundo, Vinheta, pop, lin, contorno } from './base.jsx';
import { T } from './tempos.mjs';

/* Grade: grade de ícones (proporção, ex. "3 em 4 eram crianças"); os `marcados` primeiros acendem em magenta um a um, os outros ficam apagados.
   props: total (2–20), marcados, icone ("crianca" = figura infantil genérica em SVG; "pessoa" = adulto), legenda (opcional, embaixo, ex. "UNDER 15"),
          fundo (padrão "memphis"), t0 (12), passo (10)
   SFX: 'pop' em cada ícone que acende.
   Exemplo: {"tipo":"Grade","total":4,"marcados":3,"icone":"crianca","rotulos":[{"t":22,"txt":"3 IN 4: UNDER 15","x":0.62,"y":0.2,"cor":"magenta"}]} */
const Icone = ({ tipo, cor, contornoCor }) => (tipo === 'pessoa'
  ? <svg viewBox="0 0 200 400" width="100%" height="100%"><circle cx={100} cy={60} r={48} fill={cor} stroke={contornoCor} strokeWidth={10} />
    <path d="M40 140 Q100 115 160 140 L170 280 L135 280 L130 390 L70 390 L65 280 L30 280Z" fill={cor} stroke={contornoCor} strokeWidth={10} strokeLinejoin="round" /></svg>
  : <svg viewBox="0 0 200 400" width="100%" height="100%">   {/* criança: cabeça grande, corpo curto, braços abertos */}
    <circle cx={100} cy={110} r={70} fill={cor} stroke={contornoCor} strokeWidth={10} />
    <path d="M55 195 Q100 180 145 195 L190 250 L170 268 L145 245 L150 320 L125 320 L122 392 L78 392 L75 320 L50 320 L55 245 L30 268 L10 250Z" fill={cor} stroke={contornoCor} strokeWidth={10} strokeLinejoin="round" />
  </svg>);
export const Grade = ({ p }) => {
  const f = useCurrentFrame();
  const n = Math.max(1, Math.min(20, p.total || 4));
  const m = Math.min(n, p.marcados ?? 0);
  const cols = n <= 5 ? n : Math.ceil(n / 2);
  const rows = Math.ceil(n / cols);
  const IH = rows === 1 ? 560 : 360, IW = IH * 0.5, gap = rows === 1 ? 90 : 50;
  const x0 = (W - (cols * IW + (cols - 1) * gap)) / 2, y0 = (H - (rows * IH + (rows - 1) * 40)) / 2 + 60;
  return (
    <AbsoluteFill style={{ overflow: 'hidden' }}>
      <Fundo fundo={p.fundo || 'memphis'} escurecer={p.escurecer ?? 0.35} />
      <Vinheta forca={0.5} />
      {Array.from({ length: n }, (_, i) => {
        const c = i % cols, r = Math.floor(i / cols);
        const t = T.grade(i, p);
        const aceso = i < m && f >= t;
        const s = i < m ? (f >= t ? pop(f, t, 9) : 1) : 1;
        const bob = aceso ? Math.sin(f / 10 + i) * 6 : 0;
        return <div key={i} style={{ position: 'absolute', left: x0 + c * (IW + gap), top: y0 + r * (IH + 40) + bob, width: IW, height: IH, transform: `scale(${s})`, transformOrigin: 'bottom center',
          opacity: lin(f, i * 2, i * 2 + 6), filter: aceso ? `drop-shadow(10px 12px 0 ${CARVAO})` : 'none' }}>
          <Icone tipo={p.icone} cor={aceso ? MAGENTA : 'rgba(244,235,221,.18)'} contornoCor={aceso ? CARVAO : 'rgba(244,235,221,.55)'} />
        </div>;
      })}
      {p.legenda ? <div style={{ position: 'absolute', left: 0, right: 0, bottom: 60, textAlign: 'center', fontFamily: DISPLAY, fontSize: 80, color: BRANCO, letterSpacing: 3, textShadow: contorno(CARVAO, 5, 8),
        opacity: lin(f, T.grade(m, p), T.grade(m, p) + 8) }}>{p.legenda}</div> : null}
    </AbsoluteFill>
  );
};
