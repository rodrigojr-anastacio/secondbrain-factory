import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { MONO, COND, CARVAO, PAPEL, AMARELO, MAGENTA, W } from '../estilo.jsx';
import { Fundo, Cred, Vinheta, lin } from './base.jsx';

/* Datilo (adaptado de Datilo/Datilografado do lugares-guerra-en/006): texto em máquina de escrever (IBM Plex Mono) sobre fundo,
   cursor piscando. Sem foto de vítima: fundo é cenário/lugar.
   props: texto (string; \n quebra linha), destaque (lista de palavras/trechos em amarelo), fundo (img ou preset; padrão "carvao"),
          escurecer (padrão 0.55 se fundo for imagem), t0 (quadro em que começa, 6), cps (caracteres por segundo, 22), tam (px, 64),
          cabecalho (linha pequena acima, ex. "RIVERSIDE, CA · APRIL 1987"), cred
   SFX: nenhum gancho por tecla (o áudio de máquina, se houver, cobre o trecho t0 → fim da digitação).
   Exemplo: {"tipo":"Datilo","texto":"a 7-year-old girl was playing\nin her own backyard.","destaque":["her own backyard"],"fundo":"cidade-noite.jpg","cabecalho":"RIVERSIDE, CA · 1987"} */
export const Datilo = ({ p }) => {
  const f = useCurrentFrame();
  const txt = String(p.texto || '');
  const t0 = p.t0 ?? 6, cps = p.cps ?? 22;
  const n = Math.max(0, Math.min(txt.length, Math.floor((f - t0) * cps / 30)));
  const vis = txt.slice(0, n);
  const fim = n >= txt.length;
  const cursor = Math.floor(f / 8) % 2 === 0;
  const claro = /^#[0-9a-f]{6}$/i.test(p.fundo || '') && (parseInt(p.fundo.slice(1, 3), 16) * 0.3 + parseInt(p.fundo.slice(3, 5), 16) * 0.59 + parseInt(p.fundo.slice(5, 7), 16) * 0.11) > 150;
  const img = /\.(jpe?g|png|webp)$/i.test(p.fundo || '');
  // destaque: pinta trechos em amarelo
  const partes = [];
  const dest = (p.destaque || []).filter(Boolean);
  let i = 0;
  while (i < vis.length) {
    let achou = null;
    for (const d of dest) { const j = txt.indexOf(d, i); if (j === i) { achou = d; break; } }
    if (achou) { partes.push(<span key={i} style={{ color: AMARELO, background: 'rgba(255,61,139,.22)' }}>{vis.slice(i, i + achou.length)}</span>); i += achou.length; }
    else { let j = i + 1; while (j < vis.length && !dest.some((d) => txt.indexOf(d, j) === j)) j++; partes.push(<span key={i}>{vis.slice(i, j)}</span>); i = j; }
  }
  return (
    <AbsoluteFill style={{ overflow: 'hidden' }}>
      <Fundo fundo={p.fundo || 'carvao'} escurecer={p.escurecer ?? (img ? 0.55 : 0)} />
      <Vinheta forca={0.55} />
      <div style={{ position: 'absolute', left: 160, right: 160, top: 0, bottom: 0, display: 'flex', flexDirection: 'column', justifyContent: 'center' }}>
        {p.cabecalho ? <div style={{ alignSelf: 'flex-start', fontFamily: COND, fontWeight: 700, fontSize: 40, letterSpacing: 6, color: CARVAO, background: AMARELO, padding: '4px 18px 0', marginBottom: 36, opacity: lin(f, 0, 6),
          transform: 'rotate(-1.5deg)' }}>{p.cabecalho}</div> : null}
        <div style={{ fontFamily: MONO, fontWeight: 700, fontSize: p.tam ?? 64, lineHeight: 1.35, color: claro ? CARVAO : PAPEL, whiteSpace: 'pre-wrap', textShadow: claro ? 'none' : '0 3px 0 rgba(0,0,0,.7), 0 0 18px rgba(0,0,0,.6)' }}>
          {partes}<span style={{ color: MAGENTA, opacity: (fim ? cursor : true) && f >= t0 - 4 ? 1 : 0 }}>▌</span>
        </div>
      </div>
      <Cred cred={p.cred} />
    </AbsoluteFill>
  );
};
