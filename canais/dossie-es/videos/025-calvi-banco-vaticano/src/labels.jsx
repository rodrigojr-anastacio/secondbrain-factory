// 025 Calvi y el banco del Vaticano: sem mapas no storyboard; nenhum rótulo de mapa. (Rótulos de nomes estão no código do storyboard.)
export const LABELS = {};
export const labelsDe = (s) => LABELS[`${s.chave}:${s.bloco}`] || LABELS[s.chave] || [];
