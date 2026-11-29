import React from 'react';
import { AbsoluteFill, useCurrentFrame, Easing } from 'remotion';
import { DISPLAY, COND, CARVAO, AMARELO, MAGENTA, BRANCO, W, H } from '../estilo.jsx';
import { Fundo, Vinheta, lin, contorno } from './base.jsx';
import { T } from './tempos.mjs';

/* TituloVideo: cartela-título grande do vídeo; o texto entra com impacto (escala 3 → 1 + tremida) e, com fita=true,
   uma fita zebrada amarelo/preto passa na diagonal.
   props: texto ("THE MOST DANGEROUS 80s TOYS EVER SOLD"), fita (bool), sobre (linha pequena acima, opcional), fundo (padrão "listras")
   SFX: 'stamp' em 6 (impacto), 'whoosh' em 14 (fita).
   Exemplo: {"tipo":"TituloVideo","texto":"THE MOST DANGEROUS 80s TOYS EVER SOLD","fita":true} */
const destaca = (txt) => {   // última palavra-chave em amarelo: "DANGEROUS" se existir, senão a palavra mais longa
  const ps = txt.split(' ');
  let alvo = ps.findIndex((w) => /DANGER|DEADL|BANNED|WORST/i.test(w));
  if (alvo < 0) alvo = ps.reduce((m, w, i) => (w.length > ps[m].length ? i : m), 0);
  return ps.map((w, i) => <span key={i} style={{ color: i === alvo ? AMARELO : BRANCO }}>{w}{i < ps.length - 1 ? ' ' : ''}</span>);
};
export const TituloVideo = ({ p }) => {
  const f = useCurrentFrame();
  const ti = T.titulo.impacto;
  const sc = lin(f, 0, ti, 2.6, 1, Easing.in(Easing.cubic));
  const tremor = f >= ti && f < ti + 8 ? Math.sin(f * 3.3) * (ti + 8 - f) * 2 : 0;
  const flash = f >= ti ? lin(f, ti, ti + 6, 0.5, 0) : 0;
  const txt = String(p.texto || '');
  const tam = txt.length <= 22 ? 170 : txt.length <= 40 ? 138 : 110;
  const kf = lin(f, T.titulo.fita, T.titulo.fita + 14, 0, 1, Easing.out(Easing.cubic));
  return (
    <AbsoluteFill style={{ overflow: 'hidden' }}>
      <Fundo fundo={p.fundo || 'listras'} />
      <Vinheta forca={0.55} />
      <AbsoluteFill style={{ transform: `translate(${tremor}px, ${tremor * 0.6}px)` }}>
        <div style={{ position: 'absolute', left: 140, right: 140, top: 0, bottom: 60, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center' }}>
          {p.sobre ? <div style={{ fontFamily: COND, fontWeight: 700, fontSize: 48, letterSpacing: 8, color: CARVAO, background: AMARELO, padding: '2px 20px 0', marginBottom: 22, opacity: lin(f, ti, ti + 6) }}>{p.sobre}</div> : null}
          <div style={{ background: CARVAO, border: `8px solid ${BRANCO}`, outline: `8px solid ${CARVAO}`, boxShadow: `22px 26px 0 rgba(21,18,28,.85)`, padding: '30px 60px 18px',
            transform: `scale(${sc}) rotate(${-2 + Math.sin(f / 30) * 0.6}deg)`, opacity: lin(f, 0, 3) }}>
            <div style={{ fontFamily: DISPLAY, fontSize: tam, lineHeight: 1.04, textAlign: 'center', letterSpacing: 3, textShadow: contorno(MAGENTA, 0, 8) }}>{destaca(txt)}</div>
          </div>
        </div>
        {p.fita ? <div style={{ position: 'absolute', left: -300, top: H - 250, width: W + 600, height: 100, transform: `rotate(-6deg) translateX(${(1 - kf) * -2600 + f * 2}px)`,
          background: `repeating-linear-gradient(-45deg, ${AMARELO} 0 44px, ${CARVAO} 44px 88px)`, border: `6px solid ${CARVAO}`, boxShadow: '0 14px 30px rgba(0,0,0,.5)', overflow: 'hidden' }}>
          <div style={{ position: 'absolute', left: 0, top: 16, whiteSpace: 'nowrap' }}>
            {Array.from({ length: 10 }, (_, i) => <span key={i} style={{ display: 'inline-block', margin: '0 70px', background: AMARELO, padding: '0 18px', fontFamily: DISPLAY, fontSize: 52, lineHeight: '58px', color: CARVAO, letterSpacing: 3 }}>PULLED FROM SHELVES</span>)}
          </div>
        </div> : null}
      </AbsoluteFill>
      <AbsoluteFill style={{ background: BRANCO, opacity: flash }} />
    </AbsoluteFill>
  );
};
