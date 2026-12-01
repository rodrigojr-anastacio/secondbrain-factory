import React from 'react';
import { AbsoluteFill, useCurrentFrame, useVideoConfig, spring, Easing } from 'remotion';
import { DISPLAY, COND, CARVAO, AMARELO, MAGENTA, BRANCO, cor, textoSobre } from '../estilo.jsx';
import { Fundo, Vinheta, lin, pop, contorno } from './base.jsx';
import { T } from './tempos.mjs';

/* Numero (adaptado do lugares-guerra-en/006): número grande com contador rolando de `de` até `ate`, rótulo em caixa inclinada e sub.
   props: ate (número final), de (padrão 0), prefixo ("~", "$"), sufixo ("+", "%"), rotulo ("ER VISITS"), sub ("1978–1988"),
          cor (número; padrão amarelo), cor_rotulo (padrão magenta), fundo (padrão "memphis-roxo"), t_fim (quadro em que para; padrão 34), decimais (0)
   SFX: 'ding' em t_fim.
   Exemplo: {"tipo":"Numero","de":0,"ate":6700,"prefixo":"~","rotulo":"ER VISITS","sub":"1978–1988","fundo":"memphis-roxo"} */
export const Numero = ({ p }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const tm = T.numero(p);
  const k = lin(f, tm.ini, tm.fim, 0, 1, Easing.out(Easing.cubic));
  const v = (p.de ?? 0) + ((p.ate ?? 0) - (p.de ?? 0)) * k;
  const txt = (p.prefixo || '') + v.toLocaleString('en-US', { minimumFractionDigits: p.decimais || 0, maximumFractionDigits: p.decimais || 0 }) + (p.sufixo || '');
  const s = spring({ frame: f, fps, config: { damping: 12, mass: 0.7 } });
  const bate = f >= tm.fim ? 1 + 0.08 * Math.max(0, 1 - (f - tm.fim) / 8) : 1;
  const L = String(Math.round(p.ate ?? 0).toLocaleString('en-US')).length + (p.prefixo || '').length + (p.sufixo || '').length;
  const tam = L <= 4 ? 380 : L <= 6 ? 320 : L <= 9 ? 250 : 190;
  const cr = cor(p.cor_rotulo, MAGENTA);
  return (
    <AbsoluteFill style={{ overflow: 'hidden', alignItems: 'center', justifyContent: 'center' }}>
      <Fundo fundo={p.fundo || 'memphis-roxo'} escurecer={p.escurecer ?? 0.2} />
      <Vinheta forca={0.5} />
      <div style={{ position: 'relative', textAlign: 'center', transform: `scale(${(0.8 + 0.2 * s) * bate}) rotate(${Math.sin(f / 30) * 1}deg)` }}>
        <div style={{ fontFamily: DISPLAY, fontSize: tam, lineHeight: 1.02, color: cor(p.cor, AMARELO), letterSpacing: 4, fontVariantNumeric: 'tabular-nums', textShadow: contorno(CARVAO, 10, 18) }}>{txt}</div>
        {p.rotulo ? <div style={{ display: 'inline-block', marginTop: 10, transform: `rotate(-3deg) scale(${pop(f, 10, 10)})`, background: cr, border: `6px solid ${CARVAO}`, boxShadow: `10px 12px 0 ${CARVAO}`,
          padding: '6px 36px 0', fontFamily: DISPLAY, fontSize: 96, color: textoSobre(cr), letterSpacing: 3, textShadow: textoSobre(cr) === BRANCO ? contorno(CARVAO, 2.5, 4) : 'none' }}>{p.rotulo}</div> : null}
        {p.sub ? <div style={{ fontFamily: COND, fontWeight: 700, fontSize: 52, letterSpacing: 6, color: BRANCO, marginTop: 30, opacity: lin(f, 18, 28), textShadow: contorno(CARVAO, 3, 0) }}>{p.sub}</div> : null}
      </div>
    </AbsoluteFill>
  );
};
