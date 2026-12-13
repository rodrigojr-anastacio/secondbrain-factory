import React, { useEffect, useLayoutEffect, useRef, useState } from 'react';
import { AbsoluteFill, continueRender, delayRender, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { W, H, lin } from '../estilo.js';

/* PintaAquarela: transição "aquarela que pinta". A imagem que entra aparece como tinta molhada se espalhando
   sobre a cena anterior (que continua por baixo, na Sequence anterior), com borda orgânica e um anel de pigmento
   mais escuro na frente (onde a tinta acumula ao secar).
   Como funciona: public/mask/tempo.png (tools/texturas.py) guarda a "hora de chegada" da tinta em cada pixel
   (distância da origem + ruído fractal). A cada quadro o componente faz o limiar desse mapa num canvas e recorta a
   imagem com ele (tudo síncrono em canvas: nada de CSS mask-image assíncrona, que pisca no render).
   Depois que a tinta cobre a tela, a imagem segue com Ken Burns lento.
   Props: src (imagem que entra), quadros (duração da pintura, 66 ≈ 2,2 s), suave (largura da borda, 0.06),
          zoomDe/zoomAte (Ken Burns da imagem em toda a Sequence, 1.0 → 1.06), derivaX [de, até] px,
          pigmento ('34,28,24' RGB do anel), forcaPigmento (0.55), mapa ('mask/tempo.png').
   children = camadas por cima da imagem já pintada (ex. <Nevoa inicio={…} entrada={…} />). */
export const PintaAquarela = ({ src, quadros = 66, suave = 0.06, zoomDe = 1.0, zoomAte = 1.06, derivaX = [0, -24], pigmento = '34,28,24', forcaPigmento = 0.55, mapa = 'mask/tempo.png', children }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const canvas = useRef(null);
  const aux = useRef({});
  const [pronto, setPronto] = useState(null);
  const [handle] = useState(() => delayRender('PintaAquarela: carregando imagem e mapa'));

  useEffect(() => {
    const carrega = (u) => new Promise((ok, erro) => { const im = new Image(); im.onload = () => ok(im); im.onerror = erro; im.src = u; });
    Promise.all([carrega(staticFile(src)), carrega(staticFile(mapa))]).then(([img, m]) => {
      const c = document.createElement('canvas');
      c.width = m.width; c.height = m.height;
      const cx = c.getContext('2d');
      cx.drawImage(m, 0, 0);
      const d = cx.getImageData(0, 0, m.width, m.height).data;
      const T = new Float32Array(m.width * m.height);
      for (let i = 0; i < T.length; i++) T[i] = d[i * 4] / 255;
      const masc = document.createElement('canvas'); masc.width = m.width; masc.height = m.height;
      const borda = document.createElement('canvas'); borda.width = m.width; borda.height = m.height;
      aux.current = { T, masc, borda, mw: m.width, mh: m.height };
      setPronto(img);
      continueRender(handle);
    }).catch((e) => { console.error(e); continueRender(handle); });
  }, [src, mapa, handle]);

  useLayoutEffect(() => {
    const img = pronto;
    const cv = canvas.current;
    if (!img || !cv) return;
    const ctx = cv.getContext('2d');
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.globalCompositeOperation = 'source-over';
    ctx.clearRect(0, 0, W, H);
    // Ken Burns da imagem (cover 1920x1080, zoom em torno do centro + deriva)
    const s = lin(f, 0, durationInFrames, zoomDe, zoomAte);
    const dx = lin(f, 0, durationInFrames, derivaX[0], derivaX[1]);
    const cover = Math.max(W / img.width, H / img.height) * s;
    const iw = img.width * cover, ih = img.height * cover;
    ctx.drawImage(img, (W - iw) / 2 + dx, (H - ih) / 2, iw, ih);

    const t = Math.min(1, Math.max(0, f / quadros));
    if (t >= 1) return; // pintura completa: imagem inteira
    const p = -suave + (1 + 2 * suave) * (1 - (1 - t) ** 1.6); // espalha rápido e assenta devagar (tinta molhada)
    const { T, masc, borda, mw, mh } = aux.current;
    const mctx = masc.getContext('2d'), bctx = borda.getContext('2d');
    const md = mctx.createImageData(mw, mh), bd = bctx.createImageData(mw, mh);
    const [pr, pg, pb] = pigmento.split(',').map(Number);
    const fimBorda = 1 - Math.min(1, Math.max(0, (t - 0.8) / 0.2));
    for (let i = 0; i < T.length; i++) {
      const dd = p - T[i];
      let a = dd / suave;
      a = a <= 0 ? 0 : a >= 1 ? 1 : a * a * (3 - 2 * a);
      const j = i * 4;
      md.data[j] = 255; md.data[j + 1] = 255; md.data[j + 2] = 255; md.data[j + 3] = a * 255;
      if (a > 0.02) {
        const z = (dd - suave * 0.9) / (suave * 0.55);
        const r = Math.exp(-z * z) * forcaPigmento * fimBorda;
        bd.data[j] = pr; bd.data[j + 1] = pg; bd.data[j + 2] = pb; bd.data[j + 3] = r * 255;
      }
    }
    mctx.putImageData(md, 0, 0);
    bctx.putImageData(bd, 0, 0);
    ctx.imageSmoothingEnabled = true;
    ctx.imageSmoothingQuality = 'high';
    ctx.globalCompositeOperation = 'destination-in';
    ctx.drawImage(masc, 0, 0, W, H);
    ctx.globalCompositeOperation = 'source-atop';
    ctx.drawImage(borda, 0, 0, W, H);
    ctx.globalCompositeOperation = 'source-over';
  }, [f, pronto, quadros, suave, zoomDe, zoomAte, derivaX, pigmento, forcaPigmento, durationInFrames]);

  return (
    <AbsoluteFill>
      <canvas ref={canvas} width={W} height={H} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%' }} />
      {children}
    </AbsoluteFill>
  );
};
