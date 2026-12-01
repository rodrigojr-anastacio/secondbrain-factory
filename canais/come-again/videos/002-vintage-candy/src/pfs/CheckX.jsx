import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { DISPLAY, CARVAO, VERDE, VERMELHO, BRANCO, PAPEL, W, H } from '../estilo.jsx';
import { Fundo, Midia, Vinheta, lin, pop, contorno } from './base.jsx';
import { T } from './tempos.mjs';

/* CheckX: grade de 2–6 itens (imagem ou texto); ✓ verde ou ✗ vermelho entram um a um com pop (desenhados em SVG, não fonte).
   props: itens [{ img? | txt?, legenda?, marca: "v" | "x", t? }], titulo (opcional), fundo (padrão "memphis"), t0 (14), passo (12)
   SFX: 'ding' em cada ✓, 'stamp' em cada ✗.
   Exemplo: {"tipo":"CheckX","titulo":"SAFE TO THROW?","itens":[{"img":"foto-dardo.jpg","legenda":"STEEL TIP","marca":"x"},{"txt":"FOAM TIP","marca":"v"},{"txt":"SPIKED","marca":"x"}]} */
const Marca = ({ tipo, s }) => (
  <svg width={150} height={150} viewBox="0 0 190 190" style={{ transform: `scale(${s}) rotate(${tipo === 'v' ? -8 : 6}deg)`, overflow: 'visible' }}>
    <circle cx={95} cy={95} r={84} fill={tipo === 'v' ? VERDE : VERMELHO} stroke={CARVAO} strokeWidth={10} />
    {tipo === 'v' ? <path d="M50 98 L83 130 L142 62" fill="none" stroke={BRANCO} strokeWidth={24} strokeLinecap="round" strokeLinejoin="round" />
      : <path d="M58 58 L132 132 M132 58 L58 132" fill="none" stroke={BRANCO} strokeWidth={24} strokeLinecap="round" />}
  </svg>
);
export const CheckX = ({ p }) => {
  const f = useCurrentFrame();
  const it = (p.itens || []).slice(0, 6);
  const n = it.length;
  const cols = n <= 3 ? n : n === 4 ? 2 : 3;
  const rows = Math.ceil(n / cols);
  const topo = p.titulo ? 300 : 150;
  const CW = Math.min(520, (W - 200 - (cols - 1) * 60) / cols), CH = Math.min(rows === 1 ? 560 : 360, (H - topo - 80 - (rows - 1) * 50) / rows);
  const x0 = (W - (cols * CW + (cols - 1) * 60)) / 2;
  return (
    <AbsoluteFill style={{ overflow: 'hidden' }}>
      <Fundo fundo={p.fundo || 'memphis'} escurecer={p.escurecer ?? 0.25} />
      <Vinheta forca={0.45} />
      {p.titulo ? <div style={{ position: 'absolute', left: 0, right: 0, top: 110, textAlign: 'center', fontFamily: DISPLAY, fontSize: 100, color: BRANCO, letterSpacing: 4, textShadow: contorno(CARVAO, 6, 10), opacity: lin(f, 0, 6) }}>{p.titulo}</div> : null}
      {it.map((x, i) => {
        const c = i % cols, r = Math.floor(i / cols);
        const left = x0 + c * (CW + 60), top = topo + r * (CH + 50);
        const ent = pop(f, i * 3, 8);
        const tm = T.checkx(i, p);
        const sm = pop(f, tm, 9);
        const rot = (i % 2 ? 2 : -2) + Math.sin(f / 25 + i) * 0.8;
        const sacode = f >= tm && f < tm + 8 ? Math.sin((f - tm) * 2.5) * (8 - (f - tm)) * 1.2 : 0;
        return (
          <div key={i} style={{ position: 'absolute', left: left + sacode, top, width: CW, height: CH, transform: `rotate(${rot}deg) scale(${ent})` }}>
            <div style={{ position: 'absolute', inset: 0, background: PAPEL, border: `7px solid ${CARVAO}`, boxShadow: `12px 14px 0 ${CARVAO}`, overflow: 'hidden', borderRadius: 12 }}>
              {x.img ? <div style={{ position: 'absolute', left: 0, top: 0, right: 0, bottom: x.legenda ? 70 : 0, overflow: 'hidden' }}><Midia arq={x.img} /></div>
                : <div style={{ position: 'absolute', left: 0, top: 0, right: 0, bottom: x.legenda ? 70 : 0, display: 'flex', alignItems: 'center', justifyContent: 'center', textAlign: 'center', padding: 20,
                  fontFamily: DISPLAY, fontSize: CH > 400 ? 92 : 70, lineHeight: 1.05, color: CARVAO }}>{x.txt}</div>}
              {x.legenda ? <div style={{ position: 'absolute', left: 0, right: 0, bottom: 0, height: 70, background: CARVAO, color: BRANCO, fontFamily: DISPLAY, fontSize: 44, letterSpacing: 2,
                display: 'flex', alignItems: 'center', justifyContent: 'center' }}>{x.legenda}</div> : null}
              {x.marca === 'x' && sm > 0 ? <div style={{ position: 'absolute', inset: 0, background: `rgba(230,57,70,${0.25 * Math.min(1, sm)})` }} /> : null}
            </div>
            {sm > 0 ? <div style={{ position: 'absolute', right: -36, top: -40 }}><Marca tipo={x.marca} s={sm} /></div> : null}
          </div>
        );
      })}
    </AbsoluteFill>
  );
};
