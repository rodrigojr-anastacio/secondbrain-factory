import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { DISPLAY, CARVAO, AMARELO, BRANCO, W, H } from '../estilo.jsx';
import { Fundo, Midia, Vinheta, lin, pop, contorno } from './base.jsx';

/* CartaoVideo (fecho, REGRAS-002 §6.21): thumb do vídeo anterior do canal em moldura inclinada + "WATCH NEXT".
   props: img (thumb; só o nome do arquivo em public/img), texto ("WATCH NEXT"), titulo (opcional, abaixo), fundo. */
export const CartaoVideo = ({ p }) => {
  const f = useCurrentFrame();
  const arq = String(p.img || '').split('/').pop();
  const s = pop(f, 2, 14), rot = -3 + Math.sin(f / 30) * 0.6;
  const CW = 1120, CH = 630;
  return (
    <AbsoluteFill style={{ overflow: 'hidden' }}>
      <Fundo fundo={p.fundo || 'memphis-magenta'} escurecer={0.3} />
      <Vinheta forca={0.5} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: 70, textAlign: 'center', fontFamily: DISPLAY, fontSize: 150, color: AMARELO, letterSpacing: 6, textShadow: contorno(CARVAO, 8, 14), transform: `scale(${pop(f, 0, 10)})` }}>{p.texto || 'WATCH NEXT'}</div>
      <div style={{ position: 'absolute', left: (W - CW) / 2, top: 290, width: CW, height: CH, transform: `rotate(${rot}deg) scale(${s})`, border: `10px solid ${BRANCO}`, boxShadow: `18px 22px 0 ${CARVAO}`, overflow: 'hidden', background: CARVAO }}>
        <Midia arq={arq} fit="cover" />
      </div>
      <div style={{ position: 'absolute', right: 140, top: 250, fontFamily: DISPLAY, fontSize: 120, color: BRANCO, transform: `rotate(8deg) scale(${pop(f, 18, 10)})`, textShadow: contorno(CARVAO, 6, 10) }}>→</div>
    </AbsoluteFill>
  );
};
