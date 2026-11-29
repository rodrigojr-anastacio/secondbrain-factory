import React from 'react';
import { AbsoluteFill, useCurrentFrame, useVideoConfig, spring } from 'remotion';
import { DISPLAY, COND, MONO, CARVAO, AMARELO, CIANO, VERMELHO, BRANCO, PAPEL, W, H } from '../estilo.jsx';
import { Fundo, lin, pop, contorno } from './base.jsx';
import { T } from './tempos.mjs';

/* Mapa2D: EUA esquemático (48 estados contíguos, contorno simplificado à mão, ~70 pontos de lon/lat) com um estado aceso e um pino com rótulo.
   ESQUEMÁTICO: não serve para geografia fina (aviso "SCHEMATIC MAP" no canto). Estados disponíveis: CA (Califórnia). Para outro
   estado, acrescente o polígono lon/lat em ESTADOS.
   props: estado ("CA"), pino { lon, lat, rotulo } (ex. Riverside: lon −117.4, lat 33.95, "RIVERSIDE · 1987"), titulo (opcional, topo),
          fundo (padrão "blueprint"), t_acende (14), t_pino (30)
   SFX: 'pop' em t_pino.
   Exemplo: {"tipo":"Mapa2D","estado":"CA","pino":{"lon":-117.4,"lat":33.95,"rotulo":"RIVERSIDE, CA · 1987"},"titulo":"WHERE IT HAPPENED"} */
const EUA = [[-124.7, 48.4], [-124.0, 46.3], [-124.1, 43.0], [-124.4, 40.4], [-123.8, 39.0], [-122.5, 37.8], [-121.9, 36.6], [-120.6, 34.6], [-118.5, 34.0],
  [-117.1, 32.5], [-114.7, 32.7], [-111.1, 31.3], [-108.2, 31.3], [-106.5, 31.8], [-104.5, 29.6], [-103.1, 29.0], [-101.4, 29.8], [-99.5, 27.5], [-97.4, 25.9],
  [-97.2, 27.8], [-95.0, 29.3], [-93.8, 29.7], [-91.0, 29.2], [-89.4, 29.0], [-89.6, 30.2], [-88.0, 30.4], [-85.0, 29.7], [-83.6, 29.9], [-82.8, 28.0],
  [-81.8, 26.1], [-80.9, 25.1], [-80.1, 25.8], [-80.0, 27.0], [-80.6, 28.4], [-81.4, 30.7], [-81.0, 32.0], [-79.2, 33.2], [-77.9, 33.9], [-75.5, 35.2],
  [-76.0, 36.9], [-75.1, 38.8], [-74.0, 40.0], [-73.9, 40.6], [-71.9, 41.1], [-70.0, 41.7], [-70.6, 42.6], [-70.2, 43.7], [-67.0, 44.8], [-67.8, 47.1],
  [-69.2, 47.4], [-70.9, 45.3], [-74.7, 45.0], [-76.4, 44.2], [-79.1, 43.3], [-79.0, 42.5], [-82.5, 41.7], [-82.4, 43.0], [-82.1, 45.0], [-83.5, 46.1],
  [-84.8, 46.5], [-88.4, 48.3], [-89.6, 48.0], [-95.2, 49.0], [-123.0, 49.0]];
export const ESTADOS = {
  CA: [[-124.2, 42.0], [-120.0, 42.0], [-120.0, 39.0], [-114.6, 35.0], [-114.7, 32.7], [-117.1, 32.5], [-118.5, 34.0], [-120.6, 34.6], [-121.9, 36.6], [-122.5, 37.8], [-123.8, 39.0], [-124.4, 40.4]],
};
const NOMES = { CA: 'CALIFORNIA' };
// projeção equirretangular com correção de cos(38°), encaixada em 1500×860 a partir de (210, 150)
const K = 1500 / ((126 - 65.5) * 0.788);
const proj = ([lon, lat]) => [210 + (lon + 126) * 0.788 * K, 160 + (50.5 - lat) * K];
const caminho = (pts) => 'M' + pts.map((q) => proj(q).map((v) => v.toFixed(1)).join(',')).join('L') + 'Z';

export const Mapa2D = ({ p }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const tm = T.mapa(p);
  const z = 1 + f / 1200;
  const est = ESTADOS[p.estado || 'CA'];
  const ac = lin(f, tm.acende, tm.acende + 10);
  const pul = 0.55 + 0.45 * Math.sin(f / 7);
  const pin = p.pino ? proj([p.pino.lon, p.pino.lat]) : null;
  const sp = spring({ frame: f - tm.pino, fps, config: { damping: 9, mass: 0.6 } });
  const ctr = est ? proj([est.reduce((a, q) => a + q[0], 0) / est.length, est.reduce((a, q) => a + q[1], 0) / est.length]) : null;
  return (
    <AbsoluteFill style={{ overflow: 'hidden' }}>
      <Fundo fundo={p.fundo || 'blueprint'} />
      <AbsoluteFill style={{ transform: `scale(${z})`, transformOrigin: pin ? `${pin[0]}px ${pin[1]}px` : 'center' }}>
        <svg width={W} height={H} style={{ position: 'absolute' }}>
          <path d={caminho(EUA)} fill={CARVAO} transform="translate(14 18)" />
          <path d={caminho(EUA)} fill={CIANO} stroke={CARVAO} strokeWidth={8} strokeLinejoin="round" />
          {est ? <>
            <path d={caminho(est)} fill={AMARELO} opacity={ac} stroke={CARVAO} strokeWidth={7} strokeLinejoin="round" />
            <path d={caminho(est)} fill="none" stroke={BRANCO} strokeWidth={10} opacity={ac * pul * 0.8} style={{ filter: 'blur(6px)' }} />
            {ac > 0 ? <text x={ctr[0] - 30} y={ctr[1] - 60} fill={CARVAO} fontFamily={COND} fontWeight={700} fontSize={34} letterSpacing={3} opacity={ac}
              transform={`rotate(-62 ${ctr[0] - 30} ${ctr[1] - 60})`} textAnchor="middle">{NOMES[p.estado || 'CA']}</text> : null}
          </> : null}
        </svg>
        {pin && f >= tm.pino ? <div style={{ position: 'absolute', left: pin[0], top: pin[1], transform: `translate(-50%, -100%) translateY(${(1 - sp) * -260}px)` }}>
          <svg width={70} height={100} style={{ display: 'block', overflow: 'visible' }}>
            <ellipse cx={35} cy={98} rx={22 * sp} ry={7 * sp} fill="rgba(0,0,0,.35)" />
            <path d="M35 98 C35 98 4 56 4 35 A31 31 0 1 1 66 35 C66 56 35 98 35 98Z" fill={VERMELHO} stroke={CARVAO} strokeWidth={6} />
            <circle cx={35} cy={35} r={12} fill={BRANCO} stroke={CARVAO} strokeWidth={4} />
          </svg>
        </div> : null}
        {pin && p.pino.rotulo ? <div style={{ position: 'absolute', left: pin[0] + 60, top: pin[1] - 150, transform: `rotate(-3deg) scale(${pop(f, tm.pino + 6, 10)})`, transformOrigin: 'left bottom',
          background: VERMELHO, border: `6px solid ${CARVAO}`, boxShadow: `9px 11px 0 ${CARVAO}`, padding: '6px 26px 0', fontFamily: DISPLAY, fontSize: 64, color: BRANCO, whiteSpace: 'nowrap',
          letterSpacing: 2, textShadow: contorno(CARVAO, 2.5, 4) }}>{p.pino.rotulo}</div> : null}
      </AbsoluteFill>
      {p.titulo ? <div style={{ position: 'absolute', right: 70, top: 120, fontFamily: DISPLAY, fontSize: 90, color: AMARELO, letterSpacing: 3, textShadow: contorno(CARVAO, 6, 10), opacity: lin(f, 0, 8) }}>{p.titulo}</div> : null}
      <div style={{ position: 'absolute', left: 36, bottom: 28, fontFamily: MONO, fontSize: 20, color: PAPEL, background: 'rgba(21,18,28,.75)', padding: '3px 10px' }}>SCHEMATIC MAP · NOT TO SCALE</div>
    </AbsoluteFill>
  );
};
