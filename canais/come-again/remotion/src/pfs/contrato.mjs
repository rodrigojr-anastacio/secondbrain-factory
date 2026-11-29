// Normaliza um plano do timeline.json (forma que o storyboard/roteiro.py gera) para as props que os componentes usam.
// Módulo sem JSX: usado pelo Video.jsx e pelo tools/sfx_hooks.mjs. Formas aceitas (28/11/2026):
//   ObjetoAnimado {fundo, objeto:"O01.png", anim}   CheckX {itens:[[conteudo, bool]]}   Datilo {linhas:[..]}   Mapa2D {pino:"TEXTO"}
//   DocGrifo {grifo:"palavra"} (sem docs_pos → caixa genérica no terço médio)   LinhaTempo {marcos:[[ano, txt]]}
//   ClipeIA/StillParallax {rotulo_ia}   Blueprint {cotas:[..], fase}
// A forma "rica" de cada componente (documentada no topo do arquivo dele) também passa sem mudança.
const CIDADES = { RIVERSIDE: [-117.4, 33.95], 'LOS ANGELES': [-118.25, 34.05], 'SAN FRANCISCO': [-122.42, 37.77], SACRAMENTO: [-121.49, 38.58], 'SAN DIEGO': [-117.16, 32.72] };
const CENTRO_ESTADO = { CA: [-119.6, 37.2] };
const ehImg = (s) => typeof s === 'string' && /\.(png|jpe?g|webp)$/i.test(s);

export function normalizar(p0) {
  const p = { ...p0 };
  switch (p.tipo) {
    case 'ObjetoAnimado': {
      if (typeof p.objeto === 'string' || !p.objeto) {
        const arq = p.objeto || '';
        const svg = /O02|clacker/i.test(arq) ? 'clackers' : 'dardo';
        const anim = p.anim || 'pulsar';
        const pos = { 'cair-cravar': [0.5, 0.82], balancar: [0.5, 0.1], girar: [0.5, 0.55], pulsar: [0.5, 0.55] }[anim] || [0.5, 0.55];
        p.objeto = { img: arq || null, svg, anim, x: p.x ?? pos[0], y: p.y ?? pos[1], escala: p.escala ?? (anim === 'balancar' ? 1.1 : 0.9), t: p.t_obj ?? 0, aspecto: p.aspecto };
      }
      break;
    }
    case 'CheckX':
      p.itens = (p.itens || []).map((it) => (Array.isArray(it) ? { [ehImg(it[0]) ? 'img' : 'txt']: it[0], marca: it[1] ? 'v' : 'x' } : it));
      break;
    case 'Datilo':
      if (!p.texto && p.linhas) p.texto = p.linhas.join('\n');
      break;
    case 'Mapa2D':
      if (typeof p.pino === 'string') {
        const nome = Object.keys(CIDADES).find((c) => p.pino.toUpperCase().includes(c));
        const ll = nome ? CIDADES[nome] : CENTRO_ESTADO[p.estado || 'CA'] || [-98, 39];
        p.pino = { lon: ll[0], lat: ll[1], rotulo: p.pino };
      }
      break;
    case 'DocGrifo':
      if (typeof p.grifo === 'string' || p.grifo == null) {
        p.palavra = p.grifo;
        p.grifo = p.docs_pos || [[0.08, 0.47, 0.88, 0.5], [0.08, 0.515, 0.62, 0.545]];
      }
      break;
    case 'LinhaTempo': case 'EntaoAgora':
      p.marcos = (p.marcos || []).map((m) => (Array.isArray(m) ? { ano: m[0], txt: m[1], cor: m[2] } : m));
      break;
    case 'ClipeIA': case 'StillParallax':
      if (p.rotulo_ia !== undefined && p.rotulo === undefined) p.rotulo = p.rotulo_ia;
      break;
    default:
  }
  return p;
}

export const normalizarTimeline = (t) => ({ ...t, planos: (t.planos || []).map(normalizar) });
