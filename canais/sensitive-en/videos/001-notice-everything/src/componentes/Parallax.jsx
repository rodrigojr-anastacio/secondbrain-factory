import React from 'react';
import { AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { lin } from '../estilo.js';

/* Parallax 2.5D: fundo + camadas recortadas (PNG com alfa, ex. a Mira via tools/chroma.py) movendo em velocidades diferentes.
   Props:
     fundo     src da imagem de fundo (public/)
     zoomDe/zoomAte  zoom do fundo (1.03 → 1.10); panX [de, até] px do fundo ([0, -40])
     camadas   [{ src, x, y, altura, fator, estilo }]: PNG posicionado em px no quadro 1920x1080 (x,y = canto sup. esq.;
               altura em px; largura proporcional à imagem 16:9 de origem). fator = quanto a camada se move em relação ao
               fundo (1.0 = igual; 1.15 = máximo do canal: mais que isso a figura "descola" e parece recorte de papel).
     dur       quadros (padrão = duração da Sequence)
     children  camadas presas ao FUNDO (Chuva, LuzRespira…), no mesmo espaço 1920x1080 do fundo.
   Sem blur de profundidade (decisão do brief: blur em CPU custa caro e borra a aquarela). */
export const Parallax = ({ fundo, zoomDe = 1.03, zoomAte = 1.1, panX = [0, -40], camadas = [], dur, origem = '50% 50%', children }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const d = dur || durationInFrames;
  const s = lin(f, 0, d, zoomDe, zoomAte);
  const x = lin(f, 0, d, panX[0], panX[1]);
  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: '#0d1018' }}>
      <AbsoluteFill style={{ transform: `translateX(${x}px) scale(${s})`, transformOrigin: origem }}>
        <Img src={staticFile(fundo)} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
        {children}
      </AbsoluteFill>
      {camadas.map((c, i) => {
        const k = Math.min(c.fator ?? 1.15, 1.15);
        const sc = 1 + (s - 1) * k;
        const largura = c.altura * (c.proporcao || 16 / 9);
        return (
          <AbsoluteFill key={i} style={{ transform: `translateX(${x * k}px) scale(${sc})`, transformOrigin: origem }}>
            <Img src={staticFile(c.src)} style={{ position: 'absolute', left: c.x, top: c.y, height: c.altura, width: largura, maxWidth: 'none', ...(c.estilo || {}) }} />
          </AbsoluteFill>
        );
      })}
    </AbsoluteFill>
  );
};
