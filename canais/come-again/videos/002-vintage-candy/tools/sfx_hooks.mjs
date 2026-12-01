// Ganchos de SFX a partir do timeline: lê src/timeline.json (ou o arquivo dado) e grava sfx.json
// [{ "frame": absoluto, "t": segundos, "tipo": "pop"|"whoosh"|"ding"|"stamp", "plano": id, "origem": "..." }] ordenado por quadro.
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
  if (p.trans === 'whip') add(0, 'whoosh', 'whip');
  for (const r of p.rotulos || []) add(T.rotulo(r), 'pop', `rotulo "${r.txt}"`);
  switch (p.tipo) {
    case 'CartaoItem': add(T.cartao.entra, 'whoosh', 'entra'); if (p.selo) add(T.cartao.selo, 'stamp', 'selo'); break;
    case 'Polaroid': (p.fotos || [p]).forEach((_, i) => add(T.polaroid(i, p), 'whoosh', `foto ${i + 1}`)); break;
    case 'CheckX': (p.itens || []).forEach((it, i) => add(T.checkx(i, p), it.marca === 'v' ? 'ding' : 'stamp', `item ${i + 1}`)); break;
    case 'DocGrifo': if (p.carimbo) add(T.docgrifo(p).carimbo, 'stamp', 'carimbo'); break;
    case 'Numero': case 'Número': add(T.numero(p).fim, 'ding', 'contador'); break;
    case 'Mapa2D': if (p.pino) add(T.mapa(p).pino, 'pop', 'pino'); break;
    case 'LinhaTempo': case 'EntaoAgora': (p.marcos || []).forEach((_, i) => add(T.linha(i, p), 'pop', `marco ${i + 1}`)); break;
    case 'Blueprint': {
      const b = T.blueprint(p);
      if (p.modo === 'estilhaco' && (p.fase || 'estilhaco') === 'batida') T.batidas(p, p.dur).forEach((t) => add(t, 'stamp', 'batida'));
      else if (p.modo === 'estilhaco') { add(b.impacto, 'stamp', 'impacto'); add(b.racha, 'pop', 'racha'); add(b.estilhaca, 'stamp', 'estilhaca'); }
      else if (p.modo === 'teste') T.batidas(p, p.dur).forEach((t) => add(t, 'stamp', 'queda'));
      else { add(b.traco, 'whoosh', 'lancamento'); add(b.pouso, 'stamp', 'pouso'); add(b.rotulo, 'pop', 'etiqueta'); }
      break;
    }
    case 'NextUp': add(T.nextup.fita, 'whoosh', 'fita'); add(T.nextup.interrog, 'pop', '?'); break;
    case 'TituloVideo': add(T.titulo.impacto, 'stamp', 'impacto'); if (p.fita) add(T.titulo.fita, 'whoosh', 'fita'); break;
    case 'Grade': for (let i = 0; i < (p.marcados || 0); i++) add(T.grade(i, p), 'pop', `icone ${i + 1}`); break;
    case 'Embalagem': add(0, 'whoosh', 'entra'); if (p.etiqueta) add(16, 'pop', 'etiqueta'); break;
    case 'Cenario': case 'ObjetoAnimado':
      if (p.objeto && p.objeto.anim === 'cair-cravar') { add(p.objeto.t ?? 0, 'whoosh', 'queda'); add(T.objeto(p.objeto).impacto, 'stamp', 'crava'); }
      break;
    default:
  }
}
for (const s of (tl.overlays && tl.overlays.selo) || []) out.push({ frame: s.de, tipo: 'whoosh', plano: null, origem: `SeloItem No. ${s.num}` });
out.sort((a, b) => a.frame - b.frame);
for (const o of out) o.t = +(o.frame / fps).toFixed(3);
fs.writeFileSync(saida, JSON.stringify(out, null, 1));
const cont = out.reduce((m, o) => ({ ...m, [o.tipo]: (m[o.tipo] || 0) + 1 }), {});
console.log(`${out.length} ganchos → ${path.relative(raiz, saida)}`, cont);
