// Mapas: base gerada sem texto nem pinos; tudo o que é nome, pino e seta é feito aqui (posição em fração da imagem).
// 020 Mafia rusa: posições estimadas por grade (10%) nas bases I011 (URSS), I154 (Espanha), I178 (Europa do Leste) (30/11/2026). Pino sem `t` = ponto de campo.
export const LABELS = {
  ussr_map: [
    { t: 'SOLOVKI', x: 0.22, y: 0.2, size: 32, pin: true, lado: 'dir' },
    { t: 'MOSCÚ', x: 0.18, y: 0.5, size: 32, pin: true, lado: 'dir' },
    { t: 'JÁRKOV', x: 0.08, y: 0.56, size: 30, pin: true, lado: 'cima' },
    { t: 'KRASNOYARSK', x: 0.52, y: 0.64, size: 30, pin: true, lado: 'cima' },
    { t: 'VANINO', x: 0.865, y: 0.62, size: 30, pin: true, lado: 'esq' },
    { t: 'KOLIMÁ', x: 0.86, y: 0.33, size: 32, pin: true, lado: 'esq' },
  ],
  spain_map: [
    { t: 'MADRID', x: 0.4, y: 0.52, size: 32, pin: true, lado: 'dir' },
    { t: 'ALICANTE', x: 0.58, y: 0.67, size: 30, pin: true, lado: 'esq' },
    { t: 'MALLORCA', x: 0.83, y: 0.5, size: 30, pin: true, lado: 'cima' },
    { t: 'MARBELLA', x: 0.37, y: 0.855, size: 30, pin: true, lado: 'cima' },
  ],
  east_map: [
    { t: 'MOSCÚ', x: 0.55, y: 0.22, size: 34, pin: true, lado: 'dir' },
    { t: 'MINSK', x: 0.27, y: 0.3, size: 32, pin: true, lado: 'dir' },
    { t: 'GROZNI', x: 0.77, y: 0.84, size: 32, pin: true, lado: 'cima' },
  ],
};
export const labelsDe = (s) => LABELS[`${s.chave}:${s.bloco}`] || LABELS[s.chave] || [];
