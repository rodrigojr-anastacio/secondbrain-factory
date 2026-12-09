// Ganchos de SFX a partir do timeline: lê src/timeline.json (ou o arquivo dado) e grava sfx.json
// [{ "frame": absoluto, "t": segundos, "tipo": "whoosh"|"stamp" (pop/ding removidos em 09/12/2026), "plano": id, "origem": "..." }] ordenado por quadro.
// Os tempos vêm de src/pfs/tempos.mjs (os mesmos que os componentes usam), então o som cai no quadro da animação.
// Uso: node tools/sfx_hooks.mjs [src/timeline.json] [sfx.json]
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { T } from '../src/pfs/tempos.mjs';
import { normalizar } from '../src/pfs/contrato.mjs';

const raiz = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const entrada = path.resolve(raiz, process.argv[2] || 'src/timeline.json');
const saida = path.resolve(raiz, process.argv[3] || 'sfx.json');
const tl = JSON.parse(fs.readFileSync(entrada, 'utf8'));
const fps = tl.fps || 30;
const out = [];

for (const p0 of tl.planos) {
  const p = normalizar(p0);
  const add = (rel, tipo, origem) => { if (rel >= 0 && rel < p.dur) out.push({ frame: p.from_ + Math.round(rel), tipo, plano: p.id, origem: `${p.tipo}:${origem}` }); };
  // Regra 09/12/2026 (Rodrigo): texto/informação na tela entra SEM SFX (nada de pop/ding/bip). Só: whoosh na troca de capítulo
  // (whip do cartão do item, 1 por capítulo) e stamp em carimbo real (selo, carimbo de documento, X do CheckX).
  if (p.trans === 'whip') add(0, 'whoosh', 'whip');
  switch (p.tipo) {
    case 'CartaoItem': if (p.selo) add(T.cartao.selo, 'stamp', 'selo'); break;
    case 'CheckX': (p.itens || []).forEach((it, i) => { if (it.marca !== 'v') add(T.checkx(i, p), 'stamp', `item ${i + 1}`); }); break;
    case 'DocGrifo': if (p.carimbo) add(T.docgrifo(p).carimbo, 'stamp', 'carimbo'); break;
    default:
  }
}
out.sort((a, b) => a.frame - b.frame);
for (const o of out) o.t = +(o.frame / fps).toFixed(3);
fs.writeFileSync(saida, JSON.stringify(out, null, 1));
const cont = out.reduce((m, o) => ({ ...m, [o.tipo]: (m[o.tipo] || 0) + 1 }), {});
console.log(`${out.length} ganchos → ${path.relative(raiz, saida)}`, cont);
