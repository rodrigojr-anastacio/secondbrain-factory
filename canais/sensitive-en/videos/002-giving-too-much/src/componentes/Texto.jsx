import React from 'react';
import { AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { TINTA, CREME, OCRE, SERIF, lin } from '../estilo.js';

/* Cartela: cartela silenciosa (sem SFX) de sinal/capítulo. Fundo tinta com textura de papel e mancha de aquarela
   bem leve; rótulo pequeno em ocre ("SIGN 1") + frase serifada creme. Texto entra com fade + desfoque → nítido.
   Props: rotulo ('SIGN 1'), frase, entrada (quadros do fade/blur-in, 18 = 0,6 s), atraso (quadros antes do rótulo, 6),
          atrasoFrase (quadros entre rótulo e frase, 8), saida (fade-out no fim da Sequence, 12), fundo (TINTA). */
export const Cartela = ({ rotulo = 'SIGN 1', frase, entrada = 18, atraso = 6, atrasoFrase = 8, saida = 12, fundo = TINTA }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const fim = lin(f, durationInFrames - saida, durationInFrames, 1, 0);
  const entra = (t0) => ({ opacity: lin(f, t0, t0 + entrada) * fim, filter: `blur(${lin(f, t0, t0 + entrada, 8, 0)}px)`,
    transform: `translateY(${lin(f, t0, t0 + entrada, 6, 0)}px)` });
  return (
    <AbsoluteFill style={{ background: fundo, alignItems: 'center', justifyContent: 'center' }}>
      <AbsoluteFill style={{ background: 'radial-gradient(ellipse at 38% 42%, rgba(70,88,112,0.35) 0%, rgba(27,34,48,0) 55%), radial-gradient(ellipse at 70% 70%, rgba(201,150,46,0.08) 0%, rgba(27,34,48,0) 45%)' }} />
      <Img src={staticFile('tex/papel.png')} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%', mixBlendMode: 'soft-light', opacity: 0.55 }} />
      <AbsoluteFill style={{ background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 55%, rgba(5,7,12,0.5) 100%)' }} />
      <div style={{ position: 'relative', textAlign: 'center', fontFamily: SERIF }}>
        <div style={{ ...entra(atraso), color: OCRE, fontSize: 32, fontWeight: 600, fontVariantNumeric: 'lining-nums', fontFeatureSettings: '"lnum" 1', letterSpacing: '0.42em', marginBottom: 26, paddingLeft: '0.42em' }}>{rotulo}</div>
        <div style={{ ...entra(atraso + atrasoFrase), color: CREME, fontSize: 84, fontWeight: 400, fontStyle: 'italic', lineHeight: 1.15, maxWidth: 1400 }}>{frase}</div>
      </div>
    </AbsoluteFill>
  );
};

/* Legenda: legenda discreta no rodapé, 2–5 palavras por vez, serif creme, sombra suave, sem caixa.
   Props: falas [{ de, ate, texto }] em SEGUNDOS (tempo da composição), tamanho (40 px), fps (30), fade (6 quadros), baixo (92 px do rodapé). */
export const Legenda = ({ falas = [], tamanho = 40, fps = 30, fade = 6, baixo = 92 }) => {
  const f = useCurrentFrame();
  const t = f / fps;
  const atual = falas.find((x) => t >= x.de && t < x.ate);
  if (!atual) return null;
  const a = Math.round(atual.de * fps), b = Math.round(atual.ate * fps);
  const op = Math.min(lin(f, a, a + fade), lin(f, b - fade, b, 1, 0));
  return (
    <AbsoluteFill style={{ justifyContent: 'flex-end', alignItems: 'center', paddingBottom: baixo, pointerEvents: 'none' }}>
      <div style={{ opacity: op, fontFamily: SERIF, fontSize: tamanho, fontWeight: 500, color: CREME, letterSpacing: '0.01em', textAlign: 'center', maxWidth: 1300,
        textShadow: '0 1px 2px rgba(0,0,0,0.85), 0 0 14px rgba(0,0,0,0.75), 0 0 34px rgba(0,0,0,0.5)' }}>{atual.texto}</div>
    </AbsoluteFill>
  );
};
