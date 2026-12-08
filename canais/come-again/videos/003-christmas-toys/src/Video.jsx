import React from 'react';
import { AbsoluteFill, Sequence } from 'remotion';
import './estilo.jsx';
import { CARVAO } from './estilo.jsx';
import * as PFS from './pfs/index.js';
import { normalizar } from './pfs/contrato.mjs';

// Come Again? (29/11/2026): SEM clipe de IA no canal (bíblia visual.md): 'ClipeIA' fica fora do mapa e vira cartela
// "TIPO DESCONHECIDO" se aparecer num timeline (o QA pega). O componente segue em pfs/ClipeIA.jsx só porque o StillParallax mora lá.
// tipo do plano (timeline.json) → componente. "ObjetoAnimado" é o Cenario com objeto (forma do storyboard).
export const TIPOS = {
  KenBurns: PFS.KenBurns, DocGrifo: PFS.DocGrifo, Numero: PFS.Numero, 'Número': PFS.Numero, Mapa2D: PFS.Mapa2D, LinhaTempo: PFS.LinhaTempo, EntaoAgora: PFS.LinhaTempo,
  CartaoItem: PFS.CartaoItem, Polaroid: PFS.Polaroid, TVRetro: PFS.TVRetro, CheckX: PFS.CheckX, Blueprint: PFS.Blueprint, NextUp: PFS.NextUp, Datilo: PFS.Datilo,
  Cenario: PFS.Cenario, ObjetoAnimado: PFS.Cenario, StillParallax: PFS.StillParallax, TituloVideo: PFS.TituloVideo, Grade: PFS.Grade, Embalagem: PFS.Embalagem, CartaoVideo: PFS.CartaoVideo, VideoCheio: PFS.VideoCheio,
};

const Desconhecido = ({ p }) => <PFS.Datilo p={{ texto: `TIPO DESCONHECIDO: ${p.tipo}`, fundo: 'carvao', t0: 0, cps: 999 }} />;

// Renderiza um timeline (planos + overlays). Corte seco entre planos; `trans: "whip"` opcional; `rotulos` por cima de qualquer plano.
export const Linha = ({ timeline }) => (
  <AbsoluteFill style={{ background: CARVAO }}>
    {timeline.planos.map((p0) => {
      const p = normalizar(p0);
      const Comp = TIPOS[p.tipo] || Desconhecido;
      return (
        <Sequence key={p.id} from={p.from_} durationInFrames={Math.max(1, p.dur)} name={`${p.id} ${p.tipo}`}>
          <PFS.Whip on={p.trans === 'whip'} id={p.id}>
            <Comp p={p} />
            <PFS.Rotulos lista={p.rotulos} />
          </PFS.Whip>
        </Sequence>
      );
    })}
    {timeline.overlays ? <>
      <PFS.Letreiro o={timeline.overlays.letreiro} />
      <PFS.SeloItem lista={timeline.overlays.selo} letreiro={!!timeline.overlays.letreiro} />
    </> : null}
  </AbsoluteFill>
);
