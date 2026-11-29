import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { DISPLAY, COND, CARVAO, AMARELO, MAGENTA, CIANO, ROXO, VERMELHO, BRANCO, W, H, cor, textoSobre } from '../estilo.jsx';
import { Fundo, Vinheta, lin, pop, contorno, io } from './base.jsx';
import { T } from './tempos.mjs';

/* LinhaTempo (alias EntaoAgora; a ideia do "então × agora" do lugares-guerra-en virou linha do tempo de marcos):
   uma linha se traça e os marcos entram um a um (ano em cima, texto em caixa embaixo, seta entre eles).
   props: marcos [{ ano, txt, cor? }] (2–5), titulo (opcional), fundo (padrão "memphis"), t0 (10), passo (16)
          O último marco ganha cor vermelha de carimbo se não tiver cor.
   SFX: 'pop' em cada marco.
   Exemplo: {"tipo":"LinhaTempo","marcos":[{"ano":"1950s","txt":"SOLD"},{"ano":"1970","txt":"LIMITED"},{"ano":"1988","txt":"BANNED"},{"ano":"TODAY","txt":"STILL ON EBAY?"}]} */
const SEQ = [CIANO, AMARELO, MAGENTA, ROXO];
export const LinhaTempo = ({ p }) => {
  const f = useCurrentFrame();
  const m = p.marcos || [];
  const n = m.length;
  const X0 = 230, X1 = W - 230, Y = H / 2 + 50;
  const xs = m.map((_, i) => (n === 1 ? W / 2 : X0 + (X1 - X0) * i / (n - 1)));
  const tFim = T.linha(n - 1, p);
  const kl = io(lin(f, (p.t0 ?? 10) - 6, tFim + 4));
  return (
    <AbsoluteFill style={{ overflow: 'hidden' }}>
      <Fundo fundo={p.fundo || 'memphis'} escurecer={p.escurecer ?? 0.25} />
      <Vinheta forca={0.5} />
      {p.titulo ? <div style={{ position: 'absolute', left: 0, right: 0, top: 150, textAlign: 'center', fontFamily: DISPLAY, fontSize: 96, color: BRANCO, letterSpacing: 4, textShadow: contorno(CARVAO, 6, 10), opacity: lin(f, 0, 8) }}>{p.titulo}</div> : null}
      <svg width={W} height={H} style={{ position: 'absolute' }}>
        <line x1={X0 - 90} y1={Y + 8} x2={X0 - 90 + (X1 - X0 + 180) * kl} y2={Y + 8} stroke={CARVAO} strokeWidth={26} strokeLinecap="round" />
        <line x1={X0 - 90} y1={Y} x2={X0 - 90 + (X1 - X0 + 180) * kl} y2={Y} stroke={BRANCO} strokeWidth={18} strokeLinecap="round" />
        {xs.slice(0, -1).map((x, i) => {
          const op = lin(f, T.linha(i + 1, p) - 4, T.linha(i + 1, p));
          const mx = (x + xs[i + 1]) / 2;
          return <polygon key={i} points={`${mx - 16},${Y - 22} ${mx + 22},${Y} ${mx - 16},${Y + 22}`} fill={CARVAO} opacity={op} />;
        })}
      </svg>
      {m.map((mk, i) => {
        const t = T.linha(i, p);
        const s = pop(f, t, 10);
        if (s <= 0) return null;
        const c = cor(mk.cor, i === n - 1 && n > 2 ? VERMELHO : SEQ[i % SEQ.length]);
        const bob = Math.sin(f / 18 + i) * 4;
        return (
          <React.Fragment key={i}>
            <div style={{ position: 'absolute', left: xs[i], top: Y, width: 64, height: 64, marginLeft: -32, marginTop: -32, borderRadius: 32, background: c, border: `8px solid ${CARVAO}`, transform: `scale(${s})` }} />
            <div style={{ position: 'absolute', left: xs[i], top: Y - 70 + bob, transform: `translate(-50%, -100%) scale(${s})`, transformOrigin: 'bottom center', fontFamily: DISPLAY, fontSize: 110, color: c,
              letterSpacing: 2, whiteSpace: 'nowrap', textShadow: contorno(CARVAO, 6, 9) }}>{mk.ano}</div>
            <div style={{ position: 'absolute', left: xs[i], top: Y + 66 - bob, transform: `translateX(-50%) rotate(${i % 2 ? 3 : -3}deg) scale(${s})`, transformOrigin: 'top center', background: c, border: `6px solid ${CARVAO}`,
              boxShadow: `8px 10px 0 ${CARVAO}`, padding: '6px 22px 2px', fontFamily: COND, fontWeight: 700, fontSize: 50, letterSpacing: 2, color: textoSobre(c), whiteSpace: 'nowrap' }}>{mk.txt}</div>
          </React.Fragment>
        );
      })}
    </AbsoluteFill>
  );
};
export const EntaoAgora = LinhaTempo;
