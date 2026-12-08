import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { W } from '../estilo.jsx';
import { T } from './tempos.mjs';

/* Whip: transição opcional do plano (prop `trans: "whip"`): nos 6 primeiros quadros o plano entra deslizando da direita.
   08/12/2026: SEM o borrão direcional (feGaussianBlur 90 px), que era um dos "borrões" que o Rodrigo viu; só o deslize limpo.
   Corte seco é o padrão; whip só em virada de bloco. SFX: 'whoosh' no quadro 0 do plano. */
export const Whip = ({ on, id, children }) => {
  const f = useCurrentFrame();
  if (!on || f >= T.whip) return <>{children}</>;
  const k = f / T.whip;
  const e = 1 - Math.pow(1 - k, 2);
  return (
    <AbsoluteFill style={{ transform: `translateX(${(1 - e) * W * 0.4}px)` }}>
      {children}
    </AbsoluteFill>
  );
};
