import React from 'react';
import { AbsoluteFill, useCurrentFrame, useVideoConfig, spring } from 'remotion';
import { COND, CARVAO, ROXO, MAGENTA, AMARELO, CIANO, W, H, cor } from '../estilo.jsx';
import { Fundo, Midia, Cred, Vinheta, lin } from './base.jsx';

/* TVRetro: TV de tubo genérica (sem marca) desenhada em CSS/SVG, com clipe (mp4) ou imagem na tela; scanlines, vinheta,
   curvatura (cantos arredondados + brilho), efeito de ligar (linha branca que abre) nos 8 primeiros quadros.
   props: clip ("x.mp4", em public/clips) ou img; clip_dur (quadros do clipe, p/ repetir em loop; opcional), inicio (quadro do clipe)
          cred ("Source: …", canto inferior direito), cor (gabinete; padrão roxo), pb (true = preto e branco), fundo (cenário), legenda (rótulo opcional sob a TV)
   SFX: nenhum próprio (o storyboard pode pôr 'whoosh' via trans).
   Exemplo: {"tipo":"TVRetro","clip":"teste-tv.mp4","clip_dur":90,"cred":"Source: CPSC PSA, 1988","fundo":"sala-retro.jpg"} */
export const TVRetro = ({ p }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: f, fps, config: { damping: 14 } });
  const c = cor(p.cor, ROXO);
  const TW = 1240, TH = 860, SX = 70, SY = 70, SW = 880, SH = 660;
  const liga = lin(f, 0, 8);
  const bob = Math.sin(f / 30) * 3;
  return (
    <AbsoluteFill style={{ overflow: 'hidden' }}>
      <Fundo fundo={p.fundo} escurecer={p.escurecer ?? 0.2} />
      <Vinheta forca={0.5} />
      <div style={{ position: 'absolute', left: (W - TW) / 2, top: (H - TH) / 2 + 60 + bob, width: TW, height: TH, transform: `scale(${0.9 + 0.1 * s})` }}>
        {/* antena */}
        <svg width={TW} height={260} style={{ position: 'absolute', left: 0, top: -230, overflow: 'visible' }}>
          <line x1={TW / 2 - 40} y1={230} x2={TW / 2 - 230 + Math.sin(f / 25) * 6} y2={10} stroke={CARVAO} strokeWidth={10} strokeLinecap="round" />
          <line x1={TW / 2 + 40} y1={230} x2={TW / 2 + 200} y2={20} stroke={CARVAO} strokeWidth={10} strokeLinecap="round" />
          <circle cx={TW / 2 - 230 + Math.sin(f / 25) * 6} cy={10} r={14} fill={AMARELO} stroke={CARVAO} strokeWidth={5} />
          <circle cx={TW / 2 + 200} cy={20} r={14} fill={AMARELO} stroke={CARVAO} strokeWidth={5} />
          <ellipse cx={TW / 2} cy={232} rx={90} ry={34} fill={c} stroke={CARVAO} strokeWidth={8} />
        </svg>
        {/* pés */}
        <div style={{ position: 'absolute', left: 140, bottom: -50, width: 60, height: 70, background: CARVAO, transform: 'skewX(12deg)' }} />
        <div style={{ position: 'absolute', right: 140, bottom: -50, width: 60, height: 70, background: CARVAO, transform: 'skewX(-12deg)' }} />
        {/* gabinete */}
        <div style={{ position: 'absolute', inset: 0, background: `linear-gradient(170deg, ${c} 0%, ${c} 60%, rgba(0,0,0,.25) 160%)`, borderRadius: 70, border: `9px solid ${CARVAO}`, boxShadow: `18px 22px 0 ${CARVAO}` }} />
        <div style={{ position: 'absolute', left: SX - 22, top: SY - 22, width: SW + 44, height: SH + 44, borderRadius: 64, background: CARVAO }} />
        {/* tela */}
        <div style={{ position: 'absolute', left: SX, top: SY, width: SW, height: SH, borderRadius: '52px / 64px', overflow: 'hidden', background: '#000' }}>
          <div style={{ position: 'absolute', inset: 0, transform: `scale(${1.03 + f / 1500})`, filter: `${p.pb ? 'grayscale(1) ' : ''}contrast(1.12) saturate(1.15)` }}>
            <Midia arq={p.clip || p.img} clipDur={p.clip_dur} inicio={p.inicio || 0} />
          </div>
          <div style={{ position: 'absolute', inset: 0, background: 'repeating-linear-gradient(0deg, rgba(0,0,0,.28) 0 2px, rgba(0,0,0,0) 2px 5px)', backgroundPosition: `0 ${f % 5}px` }} />
          <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at center, rgba(0,0,0,0) 50%, rgba(0,0,0,.6) 100%)' }} />
          <div style={{ position: 'absolute', left: '6%', top: '5%', width: '55%', height: '30%', borderRadius: '50%', background: 'radial-gradient(ellipse at 30% 30%, rgba(255,255,255,.22), rgba(255,255,255,0) 70%)' }} />
          {liga < 1 ? <>
            <div style={{ position: 'absolute', left: 0, right: 0, top: 0, height: `${50 * (1 - liga)}%`, background: '#000' }} />
            <div style={{ position: 'absolute', left: 0, right: 0, bottom: 0, height: `${50 * (1 - liga)}%`, background: '#000' }} />
            <div style={{ position: 'absolute', left: 0, right: 0, top: '50%', height: 6, marginTop: -3, background: '#fff', boxShadow: '0 0 30px #fff', opacity: 1 - liga }} /></> : null}
        </div>
        {/* painel: botões e grade do alto-falante */}
        <div style={{ position: 'absolute', left: SX + SW + 50, top: SY, width: TW - SX - SW - 50 - 50, height: SH, display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
          {[MAGENTA, AMARELO].map((k, i) => (
            <div key={i} style={{ width: 120, height: 120, borderRadius: 60, background: k, border: `7px solid ${CARVAO}`, marginTop: i ? 34 : 10, position: 'relative', transform: `rotate(${i ? -30 : 40 + Math.sin(f / 40) * 10}deg)` }}>
              <div style={{ position: 'absolute', left: 50, top: 6, width: 10, height: 40, background: CARVAO, borderRadius: 5 }} />
            </div>
          ))}
          <div style={{ marginTop: 40, width: 150 }}>
            {Array.from({ length: 7 }, (_, i) => <div key={i} style={{ height: 10, background: CARVAO, borderRadius: 5, marginTop: 16 }} />)}
          </div>
          <div style={{ marginTop: 24, width: 22, height: 22, borderRadius: 11, background: liga >= 1 ? '#ff4444' : '#551111', border: `4px solid ${CARVAO}`, boxShadow: liga >= 1 ? '0 0 16px #ff4444' : 'none' }} />
        </div>
      </div>
      {p.legenda ? <div style={{ position: 'absolute', left: 0, right: 0, bottom: p.cred ? 96 : 34, textAlign: 'center' }}>
        <span style={{ fontFamily: COND, fontWeight: 700, fontSize: 40, letterSpacing: 3, color: CARVAO, background: CIANO, padding: '4px 20px', border: `4px solid ${CARVAO}` }}>{p.legenda}</span></div> : null}
      <Cred cred={p.cred} />
    </AbsoluteFill>
  );
};
