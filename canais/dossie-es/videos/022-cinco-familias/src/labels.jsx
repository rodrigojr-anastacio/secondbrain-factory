// Mapas: base gerada sem texto nem pinos; tudo o que é nome, pino e seta é feito aqui (posição em fração da imagem).
// 021 Ratlines: posições estimadas por grade (10%) nas bases I011 (odessa_map), I041 (croatia_map), I069 (italy_map), I111 (europe_east_map) (02/12/2026).
// { t, x, y, size, pin, lado } rótulo (com pino ou solto); { arrow: [x0,y0,x1,y1] } seta.
export const LABELS = {
  odessa_map: [
    { t: 'GÉNOVA', x: 0.735, y: 0.34, size: 30, pin: true, lado: 'cima' },
    { t: 'ROMA', x: 0.77, y: 0.41, size: 30, pin: true, lado: 'dir' },
    { t: 'BUENOS AIRES', x: 0.25, y: 0.67, size: 32, pin: true, lado: 'dir' },
    { arrow: [0.725, 0.355, 0.28, 0.65] },
  ],
  croatia_map: [
    { t: 'ZAGREB', x: 0.32, y: 0.2, size: 32, pin: true, lado: 'cima' },
    { t: 'JASENOVAC', x: 0.46, y: 0.31, size: 30, pin: true, lado: 'baixo' },
  ],
  italy_map: [
    { t: 'BOLZANO', x: 0.43, y: 0.1, size: 30, pin: true, lado: 'dir' },
    { t: 'GÉNOVA', x: 0.3, y: 0.33, size: 30, pin: true, lado: 'esq' },
    { t: 'ROMA', x: 0.41, y: 0.53, size: 32, pin: true, lado: 'dir' },
    { arrow: [0.43, 0.13, 0.3, 0.3] },
    { arrow: [0.43, 0.13, 0.41, 0.5] },
  ],
  europe_east_map: [
    { t: 'ALEMANIA', x: 0.17, y: 0.55, size: 30 },
    { t: 'POLONIA', x: 0.46, y: 0.4, size: 30 },
    { t: 'UNIÓN SOVIÉTICA', x: 0.76, y: 0.5, size: 32 },
    { arrow: [0.9, 0.62, 0.3, 0.62] },
  ],
};
export const labelsDe = (s) => LABELS[`${s.chave}:${s.bloco}`] || LABELS[s.chave] || [];
