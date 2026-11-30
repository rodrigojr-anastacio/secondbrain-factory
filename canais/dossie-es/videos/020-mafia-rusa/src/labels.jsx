// Mapas: base gerada sem texto nem pinos; tudo o que é nome, pino e seta é feito aqui (posição em fração da imagem).
// 019 'Ndrangheta: posições medidas por grade nas bases I011 (Itália), I012 (América do Sul), I022 (Calábria), I080 (Atlântico), I182 (mundo) (29/11/2026). Pino sem `t` = ponto de campo.
export const LABELS = {
  italy_map: [
    { t: 'CALABRIA', x: 0.615, y: 0.8, size: 34, pin: true, lado: 'dir' },
    { t: 'SICILIA', x: 0.5, y: 0.89, size: 30, pin: true, lado: 'esq' },
  ],
  southamerica_map: [
    { t: 'BOGOTÁ', x: 0.35, y: 0.21, size: 30, pin: true, lado: 'dir' },
    { t: 'SÃO PAULO', x: 0.565, y: 0.6, size: 30, pin: true, lado: 'dir' },
    { t: 'MONTEVIDEO', x: 0.485, y: 0.79, size: 30, pin: true, lado: 'esq' },
  ],
  calabria_map: [
    { t: 'NICOTERA', x: 0.425, y: 0.61, size: 30, pin: true, lado: 'esq' },
    { t: 'GIOIA TAURO', x: 0.43, y: 0.68, size: 30, pin: true, lado: 'esq' },
    { t: 'ASPROMONTE', x: 0.46, y: 0.76, size: 30, pin: true, lado: 'esq' },
    { t: 'LOCRI', x: 0.52, y: 0.82, size: 30, pin: true, lado: 'dir' },
    { t: 'REGGIO CALABRIA', x: 0.4, y: 0.9, size: 30, pin: true, lado: 'esq' },
  ],
  atlantic_map: [
    { t: 'COLOMBIA', x: 0.115, y: 0.65, size: 32, pin: true, lado: 'dir' },
    { t: 'GIOIA TAURO', x: 0.826, y: 0.33, size: 30, pin: true, lado: 'cima' },
  ],
  world_map: [
    { t: 'ITALIA', x: 0.465, y: 0.33, size: 30, pin: true, lado: 'cima' },
    { t: 'MÉXICO', x: 0.13, y: 0.43, size: 30, pin: true, lado: 'esq' },
    { t: 'COLOMBIA', x: 0.225, y: 0.56, size: 30, pin: true, lado: 'esq' },
    { t: 'BRASIL', x: 0.31, y: 0.66, size: 30, pin: true, lado: 'dir' },
    { x: 0.13, y: 0.3, pin: true, small: true }, { x: 0.2, y: 0.36, pin: true, small: true }, 
    { x: 0.25, y: 0.62, pin: true, small: true }, { x: 0.23, y: 0.75, pin: true, small: true }, { x: 0.35, y: 0.55, pin: true, small: true },
    { x: 0.46, y: 0.33, pin: true, small: true }, { x: 0.52, y: 0.32, pin: true, small: true }, { x: 0.5, y: 0.28, pin: true, small: true },
    { x: 0.55, y: 0.42, pin: true, small: true }, { x: 0.52, y: 0.55, pin: true, small: true }, { x: 0.58, y: 0.65, pin: true, small: true },
    { x: 0.7, y: 0.35, pin: true, small: true }, { x: 0.75, y: 0.45, pin: true, small: true }, { x: 0.87, y: 0.72, pin: true, small: true },
    { x: 0.8, y: 0.3, pin: true, small: true }, { x: 0.64, y: 0.5, pin: true, small: true }, { x: 0.43, y: 0.4, pin: true, small: true },
  ],
};
export const labelsDe = (s) => LABELS[`${s.chave}:${s.bloco}`] || LABELS[s.chave] || [];
