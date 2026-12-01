import React from 'react';
import { AbsoluteFill, useCurrentFrame, useVideoConfig, spring } from 'remotion';
import { DISPLAY, CARVAO, AMARELO, VERMELHO, BRANCO, W, H } from '../estilo.jsx';
import { Fundo, Midia, Cred, Vinheta, lin, pop, contorno } from './base.jsx';

/* Embalagem: a caixa/embalagem do produto (ilustração genérica, sem marca real) apresentada como item de prateleira:
   entra com mola, gira devagar (falso 3D), prateleira embaixo e etiqueta de preço opcional.
   props: img (a embalagem; retrato ou quadrada), etiqueta (opcional, ex. "$9.99"), fundo (padrão "memphis-roxo"), cred
   SFX: 'whoosh' no 0; 'pop' na etiqueta (quadro 16).
   Exemplo: {"tipo":"Embalagem","img":"C04.png","etiqueta":"$9.99","rotulos":[{"t":24,"txt":"FAMILY GAME!","x":0.68,"y":0.28,"cor":"ciano"}]} */
export const Embalagem = ({ p }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: f, fps, config: { damping: 12, mass: 0.8 } });
  const BW = 760, BH = 800;
  const ry = -16 + Math.sin(f / 35) * 10;
  return (
    <AbsoluteFill style={{ overflow: 'hidden', perspective: 1800 }}>
      <Fundo fundo={p.fundo || 'memphis-roxo'} escurecer={p.escurecer ?? 0.2} />
      <Vinheta forca={0.5} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: H - 170, height: 60, background: '#d9c7a8', borderTop: `8px solid ${CARVAO}`, borderBottom: `8px solid ${CARVAO}` }} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: H - 110, bottom: 0, background: 'rgba(21,18,28,.6)' }} />
      <div style={{ position: 'absolute', left: (W - BW) / 2 - 120, top: H - 170 - BH + 10, width: BW, height: BH, transform: `translateY(${(1 - s) * 700}px) rotateY(${ry}deg)`, transformStyle: 'preserve-3d' }}>
        <div style={{ position: 'absolute', inset: 0, border: `8px solid ${CARVAO}`, boxShadow: `18px 22px 0 rgba(21,18,28,.8)`, overflow: 'hidden', background: '#ccc' }}>
          <Midia arq={p.img} />
          <div style={{ position: 'absolute', inset: 0, background: 'linear-gradient(100deg, rgba(255,255,255,.25) 0%, rgba(255,255,255,0) 30%, rgba(0,0,0,.15) 100%)' }} />
        </div>
        <div style={{ position: 'absolute', right: -64, top: 0, width: 64, height: BH, background: 'rgba(21,18,28,.85)', transform: 'rotateY(90deg)', transformOrigin: 'left center' }} />
      </div>
      {p.etiqueta ? <div style={{ position: 'absolute', left: W / 2 + 300, top: H - 420, transform: `rotate(10deg) scale(${pop(f, 16, 10)})` }}>
        <div style={{ background: AMARELO, border: `6px solid ${CARVAO}`, boxShadow: `9px 11px 0 ${CARVAO}`, padding: '10px 30px 2px', fontFamily: DISPLAY, fontSize: 92, color: VERMELHO, textShadow: contorno(BRANCO, 0, 0) }}>{p.etiqueta}</div>
      </div> : null}
      <Cred cred={p.cred} />
    </AbsoluteFill>
  );
};
