// 024 Outfit de Chicago: sem mapas; nenhum rótulo de mapa. (Rótulos de nomes de pessoas estão no código do storyboard.)
export const LABELS = {};
export const labelsDe = (s) => LABELS[`${s.chave}:${s.bloco}`] || LABELS[s.chave] || [];
