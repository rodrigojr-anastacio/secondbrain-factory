import React from 'react';
import { AbsoluteFill, useCurrentFrame, useVideoConfig, spring } from 'remotion';
import { DISPLAY, COND, CARVAO, AMARELO, VERMELHO, BRANCO, PAPEL, W, H, cor } from '../estilo.jsx';
import { Fundo, Midia, Vinheta, lin, pop, contorno } from './base.jsx';
import { T } from './tempos.mjs';

/* CartaoItem: cartão do item no estilo cartela de brinquedo (blister genérico): furo de pendurar, número enorme, nome, anos,
   selo de aviso; bolha de plástico com o produto (img opcional, PNG com alfa); entra com mola e flutua.
   props: num, nome, anos, selo ("DON'T THROW UP"), img (opcional, ex. "dardo.png"; sem img a bolha mostra um "?"),
          cor (cartela; padrão magenta), fundo (cenário: img | preset, padrão "memphis"), escurecer (0–1)
   SFX: 'whoosh' no 0 (entrada), 'stamp' em 16 (selo).
   Exemplo: {"id":"p01","tipo":"CartaoItem","from_":0,"dur":60,"num":8,"nome":"LAWN DARTS","anos":"1950s–1988","selo":"DON'T THROW UP","img":"dardo.png","fundo":"quintal.jpg"} */
export const CartaoItem = ({ p }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: f - T.cartao.entra, fps, config: { damping: 11, mass: 0.9, stiffness: 120 } });
  const ty = (1 - s) * 900, rot = (1 - s) * -14 + Math.sin(f / 26) * 1.1;
  const flut = Math.sin(f / 20) * 6;
  const c = cor(p.cor, '#FF3D8B');
  const tSelo = T.cartao.selo;
  const sSelo = f < tSelo ? 0 : lin(f, tSelo, tSelo + 6, 2.2, 1);
  const opSelo = lin(f, tSelo, tSelo + 3);
  const CW = 1380, CH = 800;
  const numTxt = String(p.num ?? '');
  const tamNum = numTxt.length <= 1 ? 470 : numTxt.length === 2 ? 400 : 300;
  const nome = String(p.nome || '').toUpperCase();
  const tamNome = nome.length <= 10 ? 120 : nome.length <= 16 ? 96 : 76;
  return (
    <AbsoluteFill style={{ overflow: 'hidden' }}>
      <Fundo fundo={p.fundo} escurecer={p.escurecer ?? 0.15} />
      <Vinheta forca={0.45} />
      <div style={{ position: 'absolute', left: (W - CW) / 2, top: (H - CH) / 2 + 40 + flut, width: CW, height: CH, transform: `translateY(${ty}px) rotate(${rot}deg)` }}>
        {/* cartela */}
        <div style={{ position: 'absolute', inset: 0, background: `linear-gradient(160deg, ${c} 0%, ${c} 55%, rgba(0,0,0,.18) 140%)`, borderRadius: '54px 54px 26px 26px',
          border: `8px solid ${CARVAO}`, boxShadow: `16px 20px 0 ${CARVAO}`, overflow: 'hidden' }}>
          <svg width={CW} height={CH} style={{ position: 'absolute', left: 0, top: 0 }}>
            {Array.from({ length: 18 }, (_, i) => <polygon key={i} points={`420,430 ${420 + Math.cos(i / 18 * 6.283 + f / 120) * 1400},${430 + Math.sin(i / 18 * 6.283 + f / 120) * 1400} ${420 + Math.cos((i + 0.5) / 18 * 6.283 + f / 120) * 1400},${430 + Math.sin((i + 0.5) / 18 * 6.283 + f / 120) * 1400}`} fill="rgba(255,255,255,.09)" />)}
          </svg>
          {/* faixa do topo com furo */}
          <div style={{ position: 'absolute', left: 0, right: 0, top: 0, height: 96, background: CARVAO }} />
          <div style={{ position: 'absolute', left: CW / 2 - 70, top: 28, width: 140, height: 40, borderRadius: 20, background: PAPEL, boxShadow: 'inset 0 4px 0 rgba(0,0,0,.35)' }} />
          <div style={{ position: 'absolute', left: 40, top: 22, fontFamily: COND, fontWeight: 700, fontSize: 40, letterSpacing: 6, color: AMARELO }}>PULLED FROM SHELVES</div>
          {/* número (REGRAS-002 §6.19: sem "No. N" quando num é nulo → anos grandes) */}
          {p.num != null ? (
          <div style={{ position: 'absolute', left: 40, top: 120, width: 720, textAlign: 'center' }}>
            <div style={{ position: 'absolute', left: 40, top: 40, fontFamily: DISPLAY, fontSize: 90, color: BRANCO, letterSpacing: 2, textShadow: contorno(CARVAO, 4, 6), transform: 'rotate(-8deg)' }}>No.</div>
            <div style={{ fontFamily: DISPLAY, fontSize: tamNum, lineHeight: 1.05, color: AMARELO, textShadow: contorno(CARVAO, 9, 16), transform: `scale(${pop(f, 6, 12) || 0.001})` }}>{numTxt}</div>
          </div>) : (
          <div style={{ position: 'absolute', left: 40, top: 190, width: 740, textAlign: 'center' }}>
            <div style={{ fontFamily: DISPLAY, fontSize: String(p.anos || '').length > 9 ? 150 : 190, lineHeight: 1.05, color: AMARELO, textShadow: contorno(CARVAO, 9, 16), transform: `scale(${pop(f, 6, 12) || 0.001})` }}>{p.anos}</div>
          </div>)}
          {/* nome */}
          <div style={{ position: 'absolute', left: 0, right: 0, bottom: 0, height: 170, background: CARVAO, display: 'flex', alignItems: 'center', paddingLeft: 56 }}>
            <div style={{ fontFamily: DISPLAY, fontSize: tamNome, color: BRANCO, letterSpacing: 3, lineHeight: 1 }}>{nome}</div>
            {p.anos && p.num != null ? <div style={{ position: 'absolute', right: 50, top: 46, background: AMARELO, color: CARVAO, fontFamily: COND, fontWeight: 700, fontSize: 54, letterSpacing: 3, padding: '4px 20px 0',
              transform: `rotate(-3deg) scale(${pop(f, 10, 10)})` }}>{p.anos}</div> : null}
          </div>
        </div>
        {/* bolha (blister) */}
        <div style={{ position: 'absolute', left: 790, top: 150, width: 520, height: 470, borderRadius: 60, background: 'linear-gradient(135deg, rgba(255,255,255,.55) 0%, rgba(255,255,255,.12) 40%, rgba(255,255,255,.28) 100%)',
          border: '5px solid rgba(255,255,255,.85)', boxShadow: 'inset -14px -18px 0 rgba(0,0,0,.12), 0 0 0 5px rgba(21,18,28,.6)', overflow: 'hidden' }}>
          {p.img ? <div style={{ position: 'absolute', left: 40, top: 20, right: 40, bottom: 20, transform: `rotate(${-28 + Math.sin(f / 18) * 3}deg)` }}><Midia arq={p.img} fit="contain" /></div>
            : <div style={{ position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: DISPLAY, fontSize: 300, color: 'rgba(21,18,28,.55)' }}>?</div>}
          <div style={{ position: 'absolute', left: 40, top: 30, width: 70, height: 300, borderRadius: 40, background: 'rgba(255,255,255,.55)', transform: 'rotate(18deg)' }} />
        </div>
        {/* selo de aviso */}
        {p.selo ? <div style={{ position: 'absolute', right: -70, top: -70, width: 300, height: 300, opacity: opSelo, transform: `scale(${sSelo}) rotate(${12 + Math.sin(f / 15) * 2}deg)` }}>
          <svg width={300} height={300} style={{ position: 'absolute' }}>
            <polygon points={Array.from({ length: 32 }, (_, i) => { const r = i % 2 ? 118 : 146; const a = i / 32 * 6.283; return `${150 + Math.cos(a) * r},${150 + Math.sin(a) * r}`; }).join(' ')}
              fill={VERMELHO} stroke={CARVAO} strokeWidth={7} />
            <circle cx={150} cy={150} r={100} fill="none" stroke={AMARELO} strokeWidth={5} strokeDasharray="10 8" />
          </svg>
          <div style={{ position: 'absolute', inset: 0, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', textAlign: 'center', padding: 54 }}>
            <div style={{ fontFamily: COND, fontWeight: 700, fontSize: 30, color: AMARELO, letterSpacing: 3 }}>⚠ WARNING</div>
            <div style={{ fontFamily: DISPLAY, fontSize: p.selo.length > 14 ? 40 : 48, lineHeight: 1.02, color: BRANCO, textShadow: contorno(CARVAO, 2, 3) }}>{p.selo}</div>
          </div>
        </div> : null}
      </div>
    </AbsoluteFill>
  );
};
