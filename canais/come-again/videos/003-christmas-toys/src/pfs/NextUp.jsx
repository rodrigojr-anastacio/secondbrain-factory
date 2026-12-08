import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { DISPLAY, CARVAO, AMARELO, BRANCO, MAGENTA, W, H } from '../estilo.jsx';
import { Fundo, Midia, Vinheta, lin, pop, contorno } from './base.jsx';
import { T } from './tempos.mjs';

/* NextUp: ponte para o próximo item: silhueta preta (brinquedo genérico misterioso) com "?" que pulsa, sob 2 fitas zebradas
   amarelo/preto (fita de isolamento genérica) que entram cruzando a tela.
   props: texto (padrão "NEXT UP"), fita (texto da fita, padrão "NEXT UP · "), fundo (padrão "memphis-magenta")
   SFX: 'whoosh' em 4 (fitas), 'pop' em 14 ("?").
   Exemplo: {"tipo":"NextUp","texto":"NEXT UP"} */
const Fita = ({ y, rot, txt, k, dir }) => (
  <div style={{ position: 'absolute', left: -300, top: y, width: W + 600, height: 110, transform: `rotate(${rot}deg) translateX(${(1 - k) * dir * 2400}px)`,
    background: `repeating-linear-gradient(-45deg, ${AMARELO} 0 46px, ${CARVAO} 46px 92px)`, border: `6px solid ${CARVAO}`, boxShadow: '0 14px 30px rgba(0,0,0,.5)', overflow: 'hidden' }}>
    <div style={{ position: 'absolute', left: 0, top: 18, whiteSpace: 'nowrap' }}>
      {Array.from({ length: 12 }, (_, i) => <span key={i} style={{ display: 'inline-block', margin: '0 60px', background: AMARELO, padding: '0 18px', fontFamily: DISPLAY, fontSize: 56, lineHeight: '64px', color: CARVAO, letterSpacing: 3 }}>{txt}</span>)}
    </div>
  </div>
);
export const NextUp = ({ p }) => {
  const f = useCurrentFrame();
  const k1 = lin(f, T.nextup.fita, T.nextup.fita + 10), k2 = lin(f, T.nextup.fita + 4, T.nextup.fita + 14);
  const si = pop(f, T.nextup.interrog, 10);
  const pulso = 1 + 0.07 * Math.sin(f / 5);
  const sil = lin(f, 0, 8);
  return (
    <AbsoluteFill style={{ overflow: 'hidden' }}>
      <Fundo fundo={p.fundo || 'memphis-magenta'} escurecer={p.escurecer ?? 0.3} />
      <Vinheta forca={0.55} />
      {/* raios atrás da silhueta */}
      <svg width={W} height={H} style={{ position: 'absolute', opacity: 0.35 }}>
        {Array.from({ length: 20 }, (_, i) => { const a = i / 20 * 6.283 + f / 90, b = a + 0.12; return <polygon key={i} points={`${W / 2},${H / 2 + 40} ${W / 2 + Math.cos(a) * 1400},${H / 2 + 40 + Math.sin(a) * 1400} ${W / 2 + Math.cos(b) * 1400},${H / 2 + 40 + Math.sin(b) * 1400}`} fill={AMARELO} />; })}
      </svg>
      {p.img ? (<>
        <div style={{ position: 'absolute', left: W / 2 - 300, top: 200, width: 560, height: 380, opacity: sil, transform: `translateY(${Math.sin(f / 16) * 8}px) rotate(${Math.sin(f / 12) * 4}deg) scale(${pop(f, 3, 12)})`, filter: 'drop-shadow(10px 14px 0 rgba(0,0,0,.55))' }}><Midia arq={p.img} fit="contain" /></div>
        <div style={{ position: 'absolute', left: 0, right: 0, top: 580, textAlign: 'center', fontFamily: DISPLAY, fontSize: 160, lineHeight: 1, color: AMARELO, transform: `scale(${pop(f, T.nextup.interrog, 10)})`, textShadow: contorno(CARVAO, 9, 16) }}>{p.palavra}</div>
      </>) : (<>
      {/* silhueta genérica: caixa de brinquedo com algo dentro (pião/foguete) */}
      <svg width={720} height={760} viewBox="0 0 720 760" style={{ position: 'absolute', left: W / 2 - 360, top: H / 2 - 360, opacity: sil, transform: `translateY(${Math.sin(f / 16) * 8}px)` }}>
        <path d="M360 40 C430 120 470 230 470 330 L560 470 L560 560 L470 520 L450 600 L270 600 L250 520 L160 560 L160 470 L250 330 C250 230 290 120 360 40Z" fill="#0B0910" />
        <ellipse cx={360} cy={700} rx={230} ry={30} fill="rgba(0,0,0,.45)" />
      </svg>
      <div style={{ position: 'absolute', left: 0, right: 0, top: H / 2 - 210, textAlign: 'center', fontFamily: DISPLAY, fontSize: 420, lineHeight: 1, color: AMARELO,
        transform: `scale(${si * pulso})`, textShadow: contorno(CARVAO, 8, 14) }}>?</div>
      </>)}
      <div style={{ position: 'absolute', left: 0, right: 0, top: 96, textAlign: 'center', fontFamily: DISPLAY, fontSize: 130, color: BRANCO, letterSpacing: 6, textShadow: contorno(CARVAO, 7, 12),
        transform: `scale(${pop(f, 2, 10)})` }}>{p.texto || 'NEXT UP'}<span style={{ color: AMARELO }}> ?</span></div>
      <Fita y={H - 330} rot={-8} txt={p.fita || 'NEXT UP'} k={k1} dir={-1} />
      <Fita y={H - 210} rot={5} txt={p.fita || 'NEXT UP'} k={k2} dir={1} />
    </AbsoluteFill>
  );
};
