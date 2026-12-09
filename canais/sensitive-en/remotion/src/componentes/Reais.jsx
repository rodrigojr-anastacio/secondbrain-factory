import React from 'react';
import { AbsoluteFill, Img, OffthreadVideo, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { lin } from '../estilo.js';
import { GradeAquarela } from './GradeAquarela.jsx';

/* VideoReal: clipe real (Pexels) em tela cheia, sem som, com push lento e GradeAquarela.
   Props: src (relativo a public/), inicio (quadro do clipe onde começa), zoomDe/zoomAte (1.02 → 1.06), velocidade (playbackRate, 1),
          grade (props da GradeAquarela, ex. { brilho: 1.25 } para clipe muito escuro).
   O clipe precisa ter duração ≥ a da Sequence (sem loop: loop de chuva/fumaça denuncia o corte). */
export const VideoReal = ({ src, inicio = 0, zoomDe = 1.02, zoomAte = 1.06, velocidade = 1, grade = {} }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const s = lin(f, 0, durationInFrames, zoomDe, zoomAte);
  return (
    <GradeAquarela {...grade}>
      <AbsoluteFill style={{ transform: `scale(${s})` }}>
        <OffthreadVideo src={staticFile(src)} muted startFrom={inicio} playbackRate={velocidade}
          style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
      </AbsoluteFill>
    </GradeAquarela>
  );
};

/* FotoReal: foto real (Pexels) com push lento (Ken Burns) e a mesma GradeAquarela.
   Props: src, zoomDe (1.03), zoomAte (1.09), derivaX [de, até] px, origem, grade (ex. { brilho: 0.72 } para foto clara de estúdio). */
export const FotoReal = ({ src, zoomDe = 1.03, zoomAte = 1.09, derivaX = [0, 0], origem = '50% 45%', grade = {} }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const s = lin(f, 0, durationInFrames, zoomDe, zoomAte);
  const x = lin(f, 0, durationInFrames, derivaX[0], derivaX[1]);
  return (
    <GradeAquarela {...grade}>
      <AbsoluteFill style={{ transform: `translateX(${x}px) scale(${s})`, transformOrigin: origem }}>
        <Img src={staticFile(src)} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
      </AbsoluteFill>
    </GradeAquarela>
  );
};
