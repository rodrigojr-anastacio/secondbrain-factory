import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { W } from '../estilo.jsx';
import { T } from './tempos.mjs';

/* Whip: transição opcional do plano (prop `trans: "whip"`): nos 6 primeiros quadros o plano entra deslizando da direita
   com borrão direcional horizontal (feGaussianBlur só em x). Corte seco é o padrão. SFX: 'whoosh' no quadro 0 do plano. */
export const Whip = ({ on, id, children }) => {
  const f = useCurrentFrame();
  if (!on || f >= T.whip) return <>{children}</>;
  const k = f / T.whip;
  const e = 1 - Math.pow(1 - k, 2);
  const fid = `whip-${id}`;
  return (
    <AbsoluteFill style={{ transform: `translateX(${(1 - e) * W * 0.4}px)`, filter: `url(#${fid})` }}>
      <svg width={0} height={0} style={{ position: 'absolute' }}><filter id={fid} x="-20%" y="0" width="140%" height="100%"><feGaussianBlur stdDeviation={`${(1 - e) * 90} 0`} /></filter></svg>
      {children}
    </AbsoluteFill>
  );
};
