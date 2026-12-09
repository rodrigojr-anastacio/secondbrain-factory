#!/usr/bin/env python3
"""docs.py: monta os PNGs de documentos reais do 003 (public/img/doc_*.png, >= 1600 px de largura) e a caixa
normalizada (0-1) da frase-chave em midia/docs_pos.json.
- PDF (govinfo): página renderizada com PyMuPDF, recorte vertical em volta da frase (search_for).
- HTML (comunicados da CPSC no Wayback, snapshot de 2008, id_ sem a barra do Wayback): Chromium headless (Playwright,
  Chromium do Hermes), escala 2x, frase localizada por Range no DOM.
Rodar com o python da fábrica e PYTHONPATH apontando para a pasta com pymupdf + playwright (instalados fora do repo)."""
import json, os, sys
sys.path.insert(0, os.path.expanduser("~/cache/tmp/pylib003"))
import pymupdf
from PIL import Image

V = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC, IMG = f"{V}/midia/docs_src", f"{V}/public/img"
os.makedirs(IMG, exist_ok=True)
CHROME = os.path.expanduser("~/.hermes/tools/chromium-1208/chrome-linux64/chrome")
WB = "https://web.archive.org/web/2008id_/http://www.cpsc.gov:80/cpscpub/prerel/"

DOCS = [
 # nome, item, tipo, fonte local, página (pdf, 0-based) ou caminho wayback, frase, descrição, link público
 ("doc_cpsc_1997_snacktime", "3-snacktime", "html", "cpsc_97055.html", "prhtml97/97055.html",
  "Mattel is taking this action following reports of people getting their hair and fingers caught in the mouths of the dolls.",
  "CPSC Release #97-055 (06/01/1997): Mattel e CPSC anunciam reembolso das Snacktime Kids", "https://www.cpsc.gov/Recalls/1997/Mattel-and-the-US-Consumer-Product-Safety-Commission-Announce-Voluntary-Refund-Program-for-Cabbage-Patch-Kids--Snacktime-Kids-Dolls"),
 ("doc_cpsc_1997_snacktime_refund", "3-snacktime", "html", "cpsc_97055.html", "prhtml97/97055.html",
  "Mattel will offer consumers a full cash refund of $40.",
  "CPSC Release #97-055 (06/01/1997), o reembolso de US$ 40", "idem"),
 ("doc_cpsc_1998_powerwheels", "6-powerwheels", "html", "cpsc_99012.html", "prhtml99/99012.html",
  "is conducting a voluntary recall involving up to 10 million battery-powered Power Wheels ride-on cars and trucks.",
  "CPSC Release #99-012 (22/10/1998): recall para reparo de até 10 milhões de Power Wheels", "https://www.cpsc.gov/Recalls/1999/CPSC-Fisher-Price-Announce-Recall-to-Repair-Power-Wheels-Ride-On-Battery-Powered-Vehicles"),
 ("doc_cpsc_1998_powerwheels_fires", "6-powerwheels", "html", "cpsc_99012.html", "prhtml99/99012.html",
  "About 150 fires have been reported.",
  "CPSC Release #99-012 (22/10/1998), os ~150 incêndios", "idem"),
 ("doc_cpsc_2006_magnetix", "7-magnetix", "html", "cpsc_06127.html", "prhtml06/06127.html",
  "Tiny magnets inside the plastic building pieces and rods can fall out.",
  "CPSC Release #06-127 (31/03/2006): programa de troca dos Magnetix (3,8 milhões)", "https://www.cpsc.gov/Recalls/2006/Childs-Death-Prompts-Replacement-Program-of-Magnetic-Building-Sets"),
 ("doc_cpsc_2007_magnetix_expanded", "7-magnetix", "html", "cpsc_07164.html", "prhtml07/07164.html",
  "In excess of 4 million units are involved.",
  "CPSC Release #07-164 (19/04/2007): recall dos Magnetix ampliado", "https://www.cpsc.gov/Recalls/2007/Magnetix-Magnetic-Building-Set-Recall-Expanded-Serious-Injuries-Continue-to-be-Reported-to-CPSC"),
 ("doc_cpsc_2007_aquadots", "8-aquadots", "html", "cpsc_08074.html", "prhtml08/08074.html",
  "contains a chemical that can turn toxic when many are ingested.",
  "CPSC Release #08-074 (07/11/2007): recall de 4,2 milhões de Aqua Dots", "https://www.cpsc.gov/Recalls/2008/Spin-Master-Recalls-Aqua-Dots---Children-Became-Unconscious-After-Swallowing-Beads"),
 ("doc_cpsc_2007_aquadots_coma", "8-aquadots", "html", "cpsc_08074.html", "prhtml08/08074.html",
  "Children who swallow the beads can become comatose, develop respiratory depression, or have seizures.",
  "CPSC Release #08-074 (07/11/2007), o risco", "idem"),
 ("doc_cpsc_2007_fisherprice", "9-chumbo-cpsia", "html", "cpsc_07257.html", "prhtml07/07257.html",
  "Surface paints on the toys could contain excessive levels of lead.",
  "CPSC Release #07-257 (02/08/2007): Fisher-Price recolhe 967 mil brinquedos (Sesame Street, Dora)", "https://www.cpsc.gov/Recalls/2007/Fisher-Price-Recalls-Licensed-Character-Toys-Due-To-Lead-Poisoning-Hazard-"),
 ("doc_cpsc_2007_sarge", "9-chumbo-cpsia", "html", "cpsc_07270.html", "prhtml07/07270.html",
  "Surface paints on the toys could contain lead levels in excess of federal standards.",
  "CPSC Release #07-270 (14/08/2007): Mattel recolhe o carrinho 'Sarge'", "https://www.cpsc.gov/Recalls/2007/Mattel-Recalls-Sarge-Die-Cast-Toy-Cars-Due-To-Violation-of-Lead-Safety-Standard-"),
 ("doc_fr_1977_leadpaint_ban", "9-chumbo-cpsia", "pdf", "fr1977_0901.pdf", 214,
  "intended for use by children, bearing paint or other similar surface-coating materials containing more than 0.06 percent lead",
  "42 Federal Register (01/09/1977), 16 CFR 1303: proibição de tinta com mais de 0,06% de chumbo em brinquedos", "https://www.govinfo.gov/content/pkg/FR-1977-09-01/pdf/FR-1977-09-01.pdf"),
 ("doc_hearing_2007_senado", "9-chumbo-cpsia", "pdf", "chrg110shrg36967.pdf", 0,
  "ENHANCING THE SAFETY OF OUR TOYS",
  "S. Hrg. 110-261, 'Enhancing the Safety of Our Toys: Lead Paint, the CPSC, and Toy Safety Standards' (Senado, 2007), capa", "https://www.govinfo.gov/content/pkg/CHRG-110shrg36967/pdf/CHRG-110shrg36967.pdf"),
 ("doc_hearing_2007_senado_batches", "9-chumbo-cpsia", "pdf", "chrg110shrg36967.pdf", 99,
  "huge batches",
  "S. Hrg. 110-261 (2007), fala sobre lotes de 1,5 milhão de brinquedos sem teste", "idem"),
 ("doc_hearing_2007_camara", "9-chumbo-cpsia", "pdf", "chrg110hhrg44255.pdf", 0,
  "PROTECTING CHILDREN FROM LEAD-TAINTED IMPORTS",
  "Audiência 'Protecting Children from Lead-Tainted Imports' (Câmara, Energy and Commerce, 19/09/2007), capa", "https://www.govinfo.gov/content/pkg/CHRG-110hhrg44255/pdf/CHRG-110hhrg44255.pdf"),
 ("doc_hearing_2007_sarge", "9-chumbo-cpsia", "pdf", "chrg110hhrg44255.pdf", 71,
  "failed the lead test",
  "Mesma audiência (19/09/2007), depoimento da Mattel: o carrinho Sarge reprovado no teste de chumbo", "idem"),
 ("doc_hearing_2007_magnetix", "7-magnetix", "pdf", "chrg110shrg77232.pdf", 6,
  "Like the Magnetix toy recall of April 2007",
  "S. Hrg. 110-1184, 'S. 2045, the CPSC Reform Act of 2007' (Senado, 04/10/2007)", "https://www.govinfo.gov/content/pkg/CHRG-110shrg77232/pdf/CHRG-110shrg77232.pdf"),
 ("doc_cpsia_2008_titulo", "9-chumbo-cpsia", "pdf", "plaw110_314.pdf", 0,
  "CONSUMER PRODUCT SAFETY IMPROVEMENT ACT OF 2008",
  "Public Law 110-314 (14/08/2008), capa: Consumer Product Safety Improvement Act of 2008", "https://www.govinfo.gov/content/pkg/PLAW-110publ314/pdf/PLAW-110publ314.pdf"),
 ("doc_cpsia_2008_600ppm", "9-chumbo-cpsia", "pdf", "plaw110_314.pdf", 2,
  "600 parts per million total lead content by weight for any part of the product",
  "Public Law 110-314, Sec. 101(a)(2)(A): limite de 600 ppm de chumbo", "idem"),
 ("doc_cpsia_2008_100ppm", "9-chumbo-cpsia", "pdf", "plaw110_314.pdf", 3,
  "100 PARTS PER MILLION",
  "Public Law 110-314, Sec. 101(a)(2)(C): 100 ppm a partir do 3º ano", "idem"),
 ("doc_cpsc_1979_battlestar_cap", "2-battlestar", "html", "cpsc_79001.html", "prhtml79/79001.html",
  "Missile Mail-In",
  "CPSC Release #79-001 (11/01/1979): Mattel e CPSC anunciam o programa de troca dos mísseis do Battlestar Galactica", "idem (Wayback Machine)"),
 ("doc_fr_1979_smallparts_cap", "2-battlestar", "pdf", "fr1979_0615.pdf", 449,
  "Products introduced into interstate commerce after January 1,",
  "44 Federal Register 34892 (15/06/1979), 16 CFR 1500/1501: regra de peças pequenas (menores de 3 anos), em vigor para produtos postos no comércio após 01/01/1980", "https://www.govinfo.gov/content/pkg/FR-1979-06-15/pdf/FR-1979-06-15.pdf"),
 ("doc_cpsc_1996_snacktime_cap", "5-snacktime", "html", "cpsc_warn1996.html", "https://web.archive.org/web/2025id_/https://www.cpsc.gov/Warnings/1997/CPSC-Mattel-Announce-Warning-for-Cabbage-Patch-Doll-0",
  "Mattel will attach warning labels to all Cabbage Patch Snacktime Kids dolls",
  "Aviso conjunto CPSC + Mattel (31/12/1996): etiquetas de alerta nas Snacktime Kids", "https://www.cpsc.gov/Warnings/1997/CPSC-Mattel-Announce-Warning-for-Cabbage-Patch-Doll-0"),
 ("doc_fr_2001_powerwheels_cap", "7-powerwheels", "pdf", "FR-2001-06-14.pdf", 128,
  "containing a civil penalty of $1,100,000.",
  "66 Federal Register 32328 (14/06/2001): CPSC aceita provisoriamente o acordo com a Fisher-Price (Power Wheels), multa de US$ 1,1 milhão", "https://www.govinfo.gov/content/pkg/FR-2001-06-14/pdf/FR-2001-06-14.pdf"),
 ("doc_fr_2011_spinmaster_cap", "8-aquadots", "pdf", "FR-2011-11-03.pdf", 118,
  "containing a civil penalty of $1,300,000.00.",
  "76 Federal Register 68167 (03/11/2011): CPSC aceita provisoriamente o acordo com a Spin Master (Aqua Dots), multa de US$ 1,3 milhão", "https://www.govinfo.gov/content/pkg/FR-2011-11-03/pdf/FR-2011-11-03.pdf"),
]


def caixa_pdf(nome, f, pg, frase):
    d = pymupdf.open(f"{SRC}/{f}"); p = d[pg]
    rs = p.search_for(frase)
    if not rs:  # frase quebrada em linhas: procura começo e fim
        a, b = p.search_for(frase[:28]), p.search_for(frase[-22:])
        if not (a and b): raise SystemExit(f"{nome}: frase não achada na pág. {pg}")
        rs = [a[0], b[-1]]
    r = pymupdf.Rect(rs[0])
    for x in rs[1:]:  # só linhas contíguas da 1ª ocorrência
        if x.y0 - r.y1 > 6: break
        r |= x
    W = p.rect.width; zoom = 1700 / W
    y0 = max(0, r.y0 - 0.20 * p.rect.height); y1 = min(p.rect.height, r.y1 + 0.20 * p.rect.height)
    clip = pymupdf.Rect(0, y0, W, y1)
    pix = p.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), clip=clip)
    out = f"{IMG}/{nome}.png"; pix.save(out)
    h = y1 - y0
    box = [round(max(0, r.x0 - 3) / W, 4), round(max(0, r.y0 - y0 - 2) / h, 4), round(min(W, r.x1 + 3) / W, 4), round(min(h, r.y1 - y0 + 2) / h, 4)]
    return out, box, pix.width, pix.height


JS = r"""(frase) => {
  const norm = s => s.replace(/\s+/g, ' ');
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let nodes = [], txt = '', map = [];
  while (w.nextNode()) { const n = w.currentNode; const t = n.nodeValue;
    for (let i = 0; i < t.length; i++) { const c = /\s/.test(t[i]) ? ' ' : t[i];
      if (c === ' ' && txt.endsWith(' ')) continue; txt += c; map.push([n, i]); } }
  const k = txt.indexOf(norm(frase)); let r;
  if (k < 0) { window.getSelection().removeAllRanges(); if (!window.find(frase, true)) return null;
    r = window.getSelection().getRangeAt(0); window.getSelection().removeAllRanges(); }
  else { const [n0, i0] = map[k], [n1, i1] = map[k + norm(frase).length - 1];
    r = document.createRange(); r.setStart(n0, i0); r.setEnd(n1, i1 + 1); }
  const b = r.getBoundingClientRect();
  return {x0: b.left + scrollX, y0: b.top + scrollY, x1: b.right + scrollX, y1: b.bottom + scrollY,
          W: document.documentElement.scrollWidth, H: document.documentElement.scrollHeight};
}"""


def caixa_html(pg, nome, f, caminho, frase):
    pg.goto(caminho if caminho.startswith('http') else WB + caminho, wait_until="domcontentloaded", timeout=90000)
    b = pg.evaluate(JS, frase)
    if not b: raise SystemExit(f"{nome}: frase não achada no HTML")
    W = min(b["W"], 820)
    y0 = max(0, b["y0"] - 330); y1 = min(b["H"], b["y1"] + 330)
    tmp = f"{IMG}/{nome}.png"
    pg.screenshot(path=tmp, clip=dict(x=0, y=y0, width=W, height=y1 - y0), full_page=True)
    im = Image.open(tmp); w, h = im.size
    if w < 1600:  # garante >= 1600 px (escala 2x dá 1640)
        im = im.resize((1600, round(h * 1600 / w)), Image.LANCZOS); im.save(tmp)
    hh = y1 - y0
    box = [round(max(0, b["x0"] - 4) / W, 4), round(max(0, b["y0"] - y0 - 3) / hh, 4), round(min(W, b["x1"] + 4) / W, 4), round(min(hh, b["y1"] - y0 + 3) / hh, 4)]
    w, h = Image.open(tmp).size
    return tmp, box, w, h


def main():
    so = set(sys.argv[1:])
    pos_f = f"{V}/midia/docs_pos.json"
    pos = json.load(open(pos_f)) if os.path.exists(pos_f) else {}
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
        pg = br.new_page(viewport=dict(width=820, height=1200), device_scale_factor=2)
        for nome, item, tipo, f, ref, frase, desc, link in DOCS:
            if so and nome not in so: continue
            if tipo == "pdf":
                out, box, w, h = caixa_pdf(nome, f, ref, frase)
                fonte = f"{desc}. {link}"
            else:
                out, box, w, h = caixa_html(pg, nome, f, ref, frase)
                fonte = f"{desc}. Cópia do Wayback Machine (snapshot 2008): {WB.replace('2008id_', '2008')}{ref}; página atual: {link}"
            pos[f"{nome}.png"] = dict(box=box, w=w, h=h, frase=frase, fonte=fonte, item=item)
            print(nome, w, h, box)
        br.close()
    json.dump(pos, open(pos_f, "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
