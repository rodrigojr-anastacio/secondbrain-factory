import React from 'react';
import { AbsoluteFill, useCurrentFrame, Easing } from 'remotion';
import { MONO, DISPLAY, CARVAO, VERMELHO, W, H } from '../estilo.jsx';
import { Fundo, Midia, Cred, lin, lerp, io } from './base.jsx';
import { T } from './tempos.mjs';

/* DocGrifo (adaptado e simplificado do lugares-guerra-en/006): página de documento; a câmera vai da página inteira ao trecho,
   o marca-texto corre pelas linhas e um carimbo bate (opcional).
   props: img (página), aspecto (largura/altura da página; padrão 0.773 = carta EUA), grifo [[x0,y0,x1,y1], …] (normalizado na página,
          uma caixa por linha; correm em sequência), carimbo (ex. "BANNED · DEC 1988"; opcional), cor_grifo (padrão amarelo),
          t_zoom (12), t_grifo (34), t_carimbo (62), zoom_max (2.4), fundo (padrão "carvao"), cred
   SFX: 'stamp' em t_carimbo.
   Exemplo: {"tipo":"DocGrifo","img":"documento.jpg","grifo":[[0.08,0.535,0.83,0.565]],"carimbo":"BANNED · DEC 1988","cred":"Source: Federal Register, 1988"} */
export const DocGrifo = ({ p }) => {
  const f = useCurrentFrame();
  const tm = T.docgrifo(p);
  const asp = p.aspecto || 0.773;
  const PH = 960, PW = PH * asp;
  const g = p.grifo || [];
  const bx = g.length ? [Math.min(...g.map((r) => r[0])), Math.min(...g.map((r) => r[1])), Math.max(...g.map((r) => r[2])), Math.max(...g.map((r) => r[3]))] : [0, 0, 1, 1];
  const gx = (bx[0] + bx[2]) / 2, gy = (bx[1] + bx[3]) / 2;
  const Z = Math.min(p.zoom_max || 1.9, 1400 / (PW * Math.max(0.05, bx[2] - bx[0])));
  const kk = g.length ? io(lin(f, tm.zoom, tm.zoom + 20)) : 0;
  const z = lerp(1, Z, kk) * (1 + 0.03 * lin(f, tm.zoom + 20, (p.dur || 120)));
  const dx = -(gx - 0.5) * PW * kk, dy = -(gy - 0.5) * PH * kk;
  const comp = g.map((r) => r[2] - r[0]); const tot = comp.reduce((a, b) => a + b, 0) || 1;
  const prog = lin(f, tm.grifo, tm.grifo + Math.max(14, 22 * g.length), 0, 1, Easing.inOut(Easing.quad)) * tot;
  let acc = 0;
  const tc = tm.carimbo;
  const sc = f < tc ? 0 : lin(f, tc, tc + 5, 2.4, 1, Easing.in(Easing.quad));
  const tremor = f >= tc && f < tc + 6 ? Math.sin(f * 3) * (tc + 6 - f) * 1.5 : 0;
  return (
    <AbsoluteFill style={{ overflow: 'hidden' }}>
      <Fundo fundo={p.fundo || 'carvao'} />
      <div style={{ position: 'absolute', left: (W - PW) / 2 + tremor, top: (H - PH) / 2 + 20, width: PW, height: PH, transform: `scale(${z}) translate(${dx}px, ${dy}px) rotate(${lerp(-1.5, 0, kk)}deg)`,
        boxShadow: '0 30px 80px rgba(0,0,0,.7)' }}>
        <Midia arq={p.img} fit="fill" />
        {g.map((r, i) => {
          const fr = Math.min(1, Math.max(0, (prog - acc) / comp[i])); acc += comp[i];
          if (fr <= 0) return null;
          return <div key={i} style={{ position: 'absolute', left: `${(r[0] - 0.006) * 100}%`, top: `${(r[1] - 0.004) * 100}%`, height: `${(r[3] - r[1] + 0.008) * 100}%`,
            width: `${(r[2] - r[0] + 0.012) * fr * 100}%`, background: p.cor_grifo || 'rgba(255,210,63,.6)', mixBlendMode: 'multiply', borderRadius: 3 }} />;
        })}
      </div>
      {p.carimbo && f >= tc ? <div style={{ position: 'absolute', right: 150, bottom: 150, transform: `rotate(-11deg) scale(${sc})`, opacity: lin(f, tc, tc + 2) * 0.93 }}>
        <div style={{ border: `10px solid ${VERMELHO}`, outline: `4px solid ${VERMELHO}`, outlineOffset: 8, padding: '10px 34px 4px', fontFamily: DISPLAY, fontSize: 96, color: VERMELHO, letterSpacing: 4,
          background: 'rgba(244,235,221,.12)', mixBlendMode: 'normal', textShadow: '0 0 1px rgba(0,0,0,.2)' }}>{p.carimbo}</div>
      </div> : null}
      <Cred cred={p.cred} />
    </AbsoluteFill>
  );
};
