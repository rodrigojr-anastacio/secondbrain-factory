// HUDs e mapas do 002-radagast (a lógica de cada plano do storyboard.json "numero"/"mapa"). Tempos "at" em quadros dentro do plano.
const DOIS = ['MANWË', 'YAVANNA'];
const R3 = (c) => [
  { nome: 'SAROUMANE', cells: c.s || [null, null], at: [10, 28] },
  { nome: 'MAGES BLEUS', cells: c.m || [null, null], at: [0, 0] },
  { nome: 'RADAGAST', cells: c.r || [null, null], at: c.ra || [0, 0], rotulo: c.rot },
];
export const HUDS = {
  P002: { kind: 'quadro', cfg: { cols: null, rows: [{ nome: 'RADAGAST', cells: [null] }], stamp: { at: 24, t: 'ÉCHEC' } } },
  P005: { kind: 'quadro', cfg: { split: true, cols: DOIS, rows: [{ nome: 'RADAGAST', cells: ['?', '?'], at: [24, 24] }] } },
  P014: { kind: 'quadro', cfg: { cols: DOIS, sub: 'la règle de Manwë', rows: [{ nome: 'RADAGAST', cells: ['x', '?'], at: [16, 20] }], stamp: { at: 34, t: 'ÉCHEC' } } },
  P019: { kind: 'istari' },
  P024: { kind: 'quadro', cfg: { cols: DOIS, sub: 'la colonne de Manwë est remplie', rows: [{ nome: 'RADAGAST', cells: ['x', null], at: [6, 0] }] } },
  P025: { kind: 'quadro', cfg: { cols: DOIS, sub: 'celle de Yavanna est vide', rows: [{ nome: 'RADAGAST', cells: ['x', '-'], at: [0, 0] }] } },
  P039: { kind: 'appels', cfg: { acende: [null, null, null], sub: 'retenez cette promesse' } },
  P051: { kind: 'appels', cfg: { acende: [0, 0, null], cadeia: true, rotulos: true, sub: 'le mot passe de bête en oiseau' } },
  P070: { kind: 'appels', cfg: { acende: [0.12, 0.38, 0.7], rotulos: true, sub: 'trois appels, une seule promesse' } },
  P071: { kind: 'seta' },
  P073: { kind: 'quadro', cfg: { cols: DOIS, sub: 'une ligne, mais pas n’importe laquelle', rows: [{ nome: 'RADAGAST', cells: ['x', 'ok'], at: [0, 22], rotulo: { t: 'L’APPEL', at: 34 } }] } },
  P075: { kind: 'quadro', cfg: { cols: DOIS, sub: 'ligne par ligne', rows: R3({}) } },
  P077: { kind: 'quadro', cfg: { cols: DOIS, sub: 'ligne par ligne', rows: R3({ s: ['x', 'x'] }) } },
  P081: { kind: 'quadro', cfg: { cols: DOIS, sub: 'ligne par ligne', rows: R3({ s: ['x', 'x'], m: ['?', '?'], r: ['x', '?'], ra: [26, 26] }) } },
  P082: { kind: 'quadro', cfg: { cols: DOIS, sub: 'ligne par ligne', glow: 70, rows: R3({ s: ['x', 'x'], m: ['?', '?'], r: ['x', 'ok'], ra: [0, 24] }) } },
};

const BEL = { c: 'beleriand_wide' };
const FOREST = { type: 'forest', p: [1985, 250], r: 125, label: 'LA GRAND’PEUR', at: 0 };
export const MAPAS = {
  P040: { view: 'north', pan_from: 'beleriand_wide', show: ['gondolin'], extra: [
    { type: 'marker', p: [1000, 96], label: 'THANGORODRIM', big: true, color: '#8e2a1f', at: 40, side: 'r' }] },
  P047: { view: 'sentinelas', show: ['gondolin', 'brithombar'], extra: [
    { type: 'marker', p: [880, 252], label: 'CRISSAEGRIM', at: 30, color: GOLD() },
    { type: 'marker', p: [735, 218], label: 'ERED WETHRIN', at: 110, side: 'l', color: GOLD() },
    { type: 'marker', p: [1000, 225], label: 'DORTHONION', at: 190, color: GOLD() },
    { type: 'news', p: [880, 252], q: [660, 500], at: 70, len: 80 },
    { type: 'news', p: [735, 218], q: [650, 490], at: 150, len: 80 },
    { type: 'news', p: [1000, 225], q: [670, 520], at: 230, len: 80 }] },
  P057: { view: 'rb', show: [], extra: [
    FOREST,
    { type: 'path', pts: [[1835, 470], [1740, 452], [1650, 470], [1530, 496], [1390, 506]], at: 10, to: 100, color: '#a8731c', w: 7 },
    { type: 'marker', p: [1835, 470], label: 'RHOSGOBEL', big: true, at: 0, side: 'r', color: '#6e8a4a' },
    { type: 'marker', p: [1390, 506], label: 'BREE', big: true, at: 95, side: 'l', color: GOLD() }] },
  P065: { view: 'rb_wide', show: [], extra: [
    FOREST,
    { type: 'marker', p: [1835, 470], label: 'RHOSGOBEL', at: 0, side: 'r', color: '#6e8a4a' },
    { type: 'dots', from: [1835, 470], at: 20, color: '#e8b84a', targets: [[1390, 506], [1590, 320], [1520, 640], [1730, 700], [1470, 330], [1960, 620], [1700, 250]] },
    { type: 'marker', p: [1590, 330], label: 'loups', at: 150, side: 'l', color: '#6b2e22' },
    { type: 'marker', p: [1560, 620], label: 'orques', at: 180, side: 'l', color: '#6b2e22' }] },
};
function GOLD() { return '#d9a94a'; }
