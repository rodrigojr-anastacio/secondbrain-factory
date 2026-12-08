#!/usr/bin/env python3
"""Mineração navegada (padrão da fábrica desde 08/12/2026). Ver playbooks/mineracao-navegada.md.

  minerar.py init  --saida PASTA --nicho NOME --termos termos.txt [--hl en --gl US --n-assistir 17 --rodadas-home 3 --seg 75 --regex RE --raizes a,b --sufixos x,y --canal-api lugares-guerra-en]
  minerar.py navegar PASTA [orcamento_s]     # navegador (busca, home, assistir); retomável: sai 3 se faltou tempo → rodar de novo
  minerar.py dados PASTA                     # autocomplete, vídeos, API, CSVs, palavras, home, thumbs, COLETA.md
  (etapas soltas: autocomplete|montar|api|tabelas|palavras|home|thumbs|coleta)
"""
import argparse, os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
import common

def init(a):
    P = os.path.abspath(a.saida); os.makedirs(P + "/bruto", exist_ok=True)
    termos = [t.strip() for t in open(a.termos) if t.strip() and not t.startswith("#")]
    rx = a.regex or "|".join(re.escape(w) for w in sorted({w for t in termos for w in re.findall(r"\w{4,}", t.lower())} - common.STOP))
    c = dict(nicho=a.nicho, hl=a.hl, gl=a.gl or common.GL.get(a.hl, "US"), perfil=a.perfil or "youtube-" + re.sub(r"\W+", "-", a.nicho.lower()).strip("-")[:30], termos=termos,
             n_assistir=a.n_assistir, seg_assistir=a.seg, rodadas_home=a.rodadas_home, nicho_regex=rx, canal_api=a.canal_api,
             raizes=[x for x in (a.raizes or "").split(",") if x], sufixos=[x for x in (a.sufixos or "").split(",") if x], n_canais=a.n_canais)
    common.save(P + "/config.json", c); print("config gravada em", P + "/config.json"); print("nicho_regex:", rx[:200])

def main():
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest="cmd", required=True)
    i = sp.add_parser("init"); i.add_argument("--saida", required=True); i.add_argument("--nicho", required=True); i.add_argument("--termos", required=True)
    i.add_argument("--hl", default="en"); i.add_argument("--gl"); i.add_argument("--perfil"); i.add_argument("--n-assistir", type=int, default=17); i.add_argument("--seg", type=int, default=75)
    i.add_argument("--rodadas-home", type=int, default=3); i.add_argument("--regex"); i.add_argument("--raizes"); i.add_argument("--sufixos"); i.add_argument("--canal-api", default="lugares-guerra-en"); i.add_argument("--n-canais", type=int, default=40)
    for n in ["navegar", "dados", "autocomplete", "montar", "api", "tabelas", "palavras", "home", "thumbs", "coleta"]:
        s = sp.add_parser(n); s.add_argument("pasta"); s.add_argument("orcamento", nargs="?", type=int, default=540)
        if n == "navegar": s.add_argument("--fase", choices=["sementes", "populares", "top", "busca"], help="modo sementes de canal (config.sementes): sementes = R1+canais+R2+relacionados+R3; busca = termos depois")
    a = ap.parse_args()
    if a.cmd == "init": return init(a)
    P = os.path.abspath(a.pasta)
    if a.cmd == "navegar":
        if getattr(a, "fase", None):
            import sem; return sem.rodar(P, a.orcamento, a.fase)
        import nav; return nav.rodar(P, a.orcamento)
    import dados
    seq = dict(autocomplete=dados.autocomplete, montar=dados.montar, api=dados.api, tabelas=dados.tabelas, palavras=dados.palavras, home=dados.home_md, thumbs=dados.thumbs, coleta=dados.coleta_md)
    for k in (list(seq) if a.cmd == "dados" else [a.cmd]): print("==", k); seq[k](P)

if __name__ == "__main__": sys.exit(main() or 0)
