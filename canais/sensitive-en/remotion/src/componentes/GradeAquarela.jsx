import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { ARDOSIA } from '../estilo.js';

/* GradeAquarela: gradação que faz vídeo/foto REAL casar com a ilustração tinta+aquarela escura.
   Só CSS (barato no render por CPU):
   - filtro: saturate(0.6) + contraste baixo + brilho ajustável (fotos claras pedem brilho < 1);
   - sombras levantadas e tingidas de azul-ardósia: camada ARDOSIA em mix-blend "lighten" (nada fica mais escuro que ela);
   - altos puxados para ocre/creme: camada creme-ocre em "multiply" (nada fica mais branco que ela);
   - grão de papel (public/tex/papel.png, gerado por tools/texturas.py) em "overlay";
   - vinheta radial leve.
   Props: brilho (1), saturacao (0.6), contraste (0.82), sombra (ARDOSIA), alto ('#E9D6AE'), grao (0.32), vinheta (0.5).
   Uso: <GradeAquarela brilho={0.8}><OffthreadVideo …/></GradeAquarela> */
export const GradeAquarela = ({ children, brilho = 1, saturacao = 0.6, contraste = 0.82, sombra = ARDOSIA, alto = '#E9D6AE', grao = 0.32, vinheta = 0.5 }) => (
  <AbsoluteFill style={{ overflow: 'hidden', background: sombra }}>
    <AbsoluteFill style={{ filter: `saturate(${saturacao}) contrast(${contraste}) brightness(${brilho})` }}>{children}</AbsoluteFill>
    <AbsoluteFill style={{ background: sombra, mixBlendMode: 'lighten' }} />
    <AbsoluteFill style={{ background: alto, mixBlendMode: 'multiply' }} />
    <Img src={staticFile('tex/papel.png')} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%', mixBlendMode: 'overlay', opacity: grao }} />
    <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 48%, rgba(0,0,0,0) 52%, rgba(8,10,18,${vinheta}) 100%)` }} />
  </AbsoluteFill>
);
