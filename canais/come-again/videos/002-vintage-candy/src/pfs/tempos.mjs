// Tempos das animações (em quadros, relativos ao início do plano) num módulo SEM JSX:
// usado pelos componentes (src/pfs/*.jsx) e pelo tools/sfx_hooks.mjs, para o SFX cair no mesmo quadro da animação.
export const T = {
  rotulo: (r) => r.t ?? 0,                                            // Rotulo: entra em t (pop)
  cartao: { entra: 0, selo: 16 },                                     // CartaoItem: whoosh no 0, selo carimba em 16
  polaroid: (i, p) => (p.t0 ?? 0) + i * (p.passo ?? 12),              // Polaroid i: whoosh
  checkx: (i, p) => (p.itens[i].t ?? (p.t0 ?? 14) + i * (p.passo ?? 12)),  // marca ✓/✗ do item i
  docgrifo: (p) => ({ zoom: p.t_zoom ?? 12, grifo: p.t_grifo ?? 34, carimbo: p.t_carimbo ?? 62 }),
  numero: (p) => ({ ini: 4, fim: p.t_fim ?? 34 }),                    // contador rola de ini a fim; ding no fim
  mapa: (p) => ({ acende: p.t_acende ?? 14, pino: p.t_pino ?? 30 }),
  linha: (i, p) => (p.t0 ?? 10) + i * (p.passo ?? 16),                // marco i
  // Blueprint: arco (dardo pousa), estilhaco/batida (bate em cima e embaixo a cada `meio` quadros), estilhaco/estilhaco (bate, racha, estilhaça),
  // teste (peso cai sobre a esfera a cada `ciclo` quadros)
  blueprint: (p) => {
    if (p.modo === 'estilhaco' && (p.fase || 'estilhaco') === 'batida') return { primeiro: 8, meio: p.meio ?? 15 };
    if (p.modo === 'estilhaco') { const i = p.t_impacto ?? 24; return { impacto: i, racha: i + 2, estilhaca: i + 16, rotulo: i + 20 }; }
    if (p.modo === 'teste') return { primeiro: p.t_queda ?? 22, ciclo: p.ciclo ?? 26 };
    return { traco: 8, pouso: p.t_pouso ?? 52, rotulo: (p.t_pouso ?? 52) + 6 };
  },
  // impactos da batida/teste dentro de `dur` (para o SFX)
  batidas: (p, dur) => { const b = T.blueprint(p); const out = []; const passo = b.meio ?? b.ciclo; for (let t = b.primeiro; t < dur; t += passo) out.push(t); return out; },
  titulo: { impacto: 6, fita: 14 },
  grade: (i, p) => (p.t0 ?? 12) + i * (p.passo ?? 10),
  nextup: { fita: 4, interrog: 14 },
  objeto: (o) => ({ impacto: (o.t ?? 0) + (o.queda ?? 20) }),        // cair-cravar: crava em t + queda
  tv: { liga: 0 },
  whip: 6,
};
