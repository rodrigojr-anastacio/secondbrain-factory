// HUDs e mapas do 003-gandalf (a lógica de cada plano "numero"/"mapa" do storyboard.json). Tempos "at"/"ok" em quadros dentro do plano.
const L = (nome, ok, prix, extra = {}) => ({ nome, ok, prix, prixAt: ok == null ? null : ok + 8, ...extra });
const U1 = (ok = -1) => L('UTUMNO', ok, 'monde redessiné · Elfes arrachés', { prixAt: ok - 30 });
const U2 = (ok = -1) => L('COLÈRE', ok, 'Beleriand englouti · Sauron libre', { prixAt: ok - 30 });
const U3 = (ok = -1) => L('NÚMENOR', ok, 'île engloutie · monde changé', { prixAt: ok - 30 });
const VIDE = [L('UTUMNO', null, null), L('COLÈRE', null, null), L('NÚMENOR', null, null)];

export const HUDS = {
  P011: { kind: 'placar', cfg: { sub: 'trois victoires, un prix', contador: [0, 3, 16, 100], linhas: [L('UTUMNO', 34, '?'), L('COLÈRE', 58, '?'), L('NÚMENOR', 82, '?')] } },
  P031: { kind: 'placar', cfg: { sub: 'le tableau', linhas: VIDE } },
  P050: { kind: 'placar', cfg: { sub: 'victoire n° 1', linhas: [U1(26), L('COLÈRE', null, null), L('NÚMENOR', null, null)] } },
  P067: { kind: 'placar', cfg: { sub: 'victoire n° 2', linhas: [U1(), U2(30), L('NÚMENOR', null, null)] } },
  P089: { kind: 'placar', cfg: { sub: 'victoire n° 3', linhas: [U1(), U2(), U3(40)] } },
  P097: { kind: 'placar', cfg: { sub: 'trois lignes, une seule pente', glow: 18, seta: { at: 34, t: 'MÊME PENTE' }, linhas: [U1(), U2(), U3()] } },
  P108: { kind: 'anos', cfg: { titulo: 'LA PAIX VIGILANTE', sub: 'l’ombre recule, mais elle n’est pas morte', de: 2063, ate: 2850, a: 'l’ombre recule', b: 'Gandalf revient' } },
  P115: { kind: 'anos', cfg: { titulo: 'QUATRE-VINGT-DIX ANS', sub: 'l’ombre grandit', de: 2851, ate: 2941, a: 'le Conseil refuse', b: 'treize nains et un hobbit' } },
  P142: { kind: 'placar', cfg: { sub: 'la même pente', linhas: [{ ...U1(), pisca: 8 }, { ...U2(), pisca: 8 }, { ...U3(), pisca: 8 }], rotulo: { at: 46, t: 'SAROUMANE = L’ANCIENNE MÉTHODE' } } },
  P161: { kind: 'placar', cfg: { sub: 'trois victoires, trois mondes brisés', linhas: [U1(), U2(), U3()], quarta: { at: 44, t: 'la quatrième fois' } } },
};

const RED = '#8e2a1f';
const GOLD = () => '#d9a94a';
const FOREST = (label) => ({ type: 'forest', p: [1985, 250], r: 125, label, at: 0 });
export const MAPAS = {
  // an 1000: a sombra cobre a Grande Floresta Verde; um navio chega a Mithlond
  P015: { view: 'eriador_l', sunk: true, show: [], extra: [
    FOREST('GRANDE FORÊT VERTE'),
    { type: 'shadow', p: [1985, 250], r0: 20, r1: 230, at: 8, to: 90 },
    { type: 'marker', p: [1250, 470], label: 'MITHLOND', big: true, at: 70, side: 'r', color: GOLD() },
    { type: 'ship', pts: [[980, 560], [1090, 520], [1190, 490], [1245, 472]], at: 40, to: 120 }] },
  // Arda antes do Sol: o lago de Cuiviénen a leste, Utumno ao norte
  P035: { view: 'estrelas', night: true, nolabels: true, show: [], extra: [
    { type: 'marker', p: [2260, 640], label: 'CUIVIÉNEN', big: true, at: 12, side: 'l', color: '#e8d9a0' },
    { type: 'marker', p: [1500, 70], label: 'UTUMNO', big: true, at: 60, side: 'r', color: RED },
    { type: 'shadow', p: [1500, 70], r0: 10, r1: 160, at: 60, to: 130, color: '#5a1410' }] },
  // o mar se alarga: a costa se redesenha e um golfo se abre
  P042: { view: 'mundo', sink: true, nolabels: true, show: [], extra: [
    { type: 'marker', p: [1140, 470], label: 'LE GRAND GOLFE', at: 140, side: 'l', color: '#2f4a55' }] },
  // Beleriand afunda; as Montanhas Azuis se partem; resta o Lindon
  P061: { view: 'beleriand_wide', sink: true, show: ['gondolin', 'brithombar', 'nargothrond', 'menegroth'], extra: [
    { type: 'marker', p: [1250, 470], label: 'LINDON', big: true, at: 150, side: 'r', color: GOLD() }] },
  // a ilha-estrela, a montanha central acende
  P069: { view: 'numenor', numenor: true, show: [], extra: [
    { type: 'marker', p: [380, 1180], label: 'MENELTARMA', at: 44, side: 'r', color: GOLD() }] },
  // a frota vai para o oeste, rumo a Aman
  P082: { view: 'aman', numenor: true, sunk: true, show: [], extra: [
    { type: 'path', pts: [[330, 1160], [230, 1090], [130, 1030], [60, 985]], at: 8, to: 120, color: '#2f4a55', w: 5, dash: true },
    { type: 'dots', from: [330, 1160], at: 10, color: '#f3ead2', targets: [[200, 1100], [150, 1040], [240, 1130], [110, 1010]] },
    { type: 'marker', p: [40, 970], label: 'AMAN', big: true, at: 70, side: 'r', color: '#e8d9a0' }] },
  // 2941: do Condado à Montanha Solitária
  P114: { view: 'erebor', sunk: true, show: [], extra: [
    FOREST('GRANDE FORÊT VERTE'),
    { type: 'path', pts: [[1330, 550], [1390, 506], [1530, 470], [1640, 430], [1780, 385], [1900, 330], [2060, 250], [2200, 175]], at: 10, to: 220, color: '#a8731c', w: 7 },
    { type: 'marker', p: [1330, 550], label: 'COMTÉ', big: true, at: 0, side: 'l', color: '#6e8a4a' },
    { type: 'marker', p: [1640, 410], label: 'MONTS BRUMEUX', at: 110, side: 'l', color: RED },
    { type: 'marker', p: [2200, 175], label: 'EREBOR', big: true, at: 200, side: 'l', color: GOLD() }] },
  // Sauron muda de casa: de Dol Guldur a Mordor
  P119: { view: 'dg_mordor', sunk: true, nolabels: true, show: [], extra: [
    { ...FOREST(''), label: '' },
    { type: 'marker', p: [1930, 385], label: 'DOL GULDUR', big: true, at: 0, side: 'r', color: '#3d4a2c' },
    { type: 'path', pts: [[1930, 385], [1965, 560], [2025, 760], [2095, 940], [2160, 1030]], at: 20, to: 150, color: RED, w: 9 },
    { type: 'shadow', p: [2160, 1030], r0: 10, r1: 170, at: 130, to: 200, color: '#3a0f0a' },
    { type: 'marker', p: [2160, 1030], label: 'BARAD-DÛR', big: true, at: 150, side: 'l', color: RED }] },
};
