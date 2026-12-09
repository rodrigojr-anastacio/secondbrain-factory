import React from 'react';
import { AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { lin } from '../estilo.js';

/* KenBurns: zoom + deriva lentos numa imagem (ilustração ou foto) que ocupa a tela.
   Props: src (relativo a public/), zoomDe (1.0), zoomAte (1.08), derivaX [de, até] px (0, -30), derivaY [de, até] px,
          origem ('50% 50%': ponto que fica parado no zoom), dur (quadros; padrão = duração da Sequence),
          estilo (style extra no <Img>, ex. filter). children = camadas presas à imagem (Poeira, LuzRespira…),
          desenhadas no mesmo espaço 1920x1080 e que se movem junto.
   Regra de calma: zoom total ≤ 1,15; deriva ≤ ~40 px em 5 s; easing seno (sem tranco no começo/fim). */
export const KenBurns = ({ src, zoomDe = 1, zoomAte = 1.08, derivaX = [0, -30], derivaY = [0, 0], origem = '50% 50%', dur, estilo = {}, children }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const d = dur || durationInFrames;
  const s = lin(f, 0, d, zoomDe, zoomAte);
  const x = lin(f, 0, d, derivaX[0], derivaX[1]);
  const y = lin(f, 0, d, derivaY[0], derivaY[1]);
  return (
    <AbsoluteFill style={{ overflow: 'hidden' }}>
      <AbsoluteFill style={{ transform: `translate(${x}px, ${y}px) scale(${s})`, transformOrigin: origem }}>
        {src ? <Img src={staticFile(src)} style={{ width: '100%', height: '100%', objectFit: 'cover', ...estilo }} /> : null}
        {children}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
