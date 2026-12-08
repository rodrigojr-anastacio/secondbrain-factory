import re
UN = {"second":1/3600,"s":1/3600,"minute":1/60,"min":1/60,"hour":1,"h":1,"day":24,"d":24,"week":168,"w":168,"month":730,"mo":730,"year":8760,"y":8760}
AGE = re.compile(r'(?:streamed\s+)?(\d+)\s*(second|minute|min|hour|day|week|month|year|mo|y|d|w|h|s)s?\s*ago', re.I)
VW = re.compile(r'^([\d.,]+)\s*([KMB]?)(?:\s*views?)?$', re.I)
DUR = re.compile(r'^\d{1,2}:\d{2}(:\d{2})?$')
BAD = {"now playing","new","cc","4k","live","hd","subtitles","verified","official artist channel","watch later","add to queue","shorts"}
def num(s):
    m = VW.match(s.strip())
    if not m: return None
    return float(m.group(1).replace(",", "")) * {"":1,"K":1e3,"M":1e6,"B":1e9}[m.group(2).upper()]
def age_h(s):
    m = AGE.search(s)
    return int(m.group(1)) * UN[m.group(2).lower()] if m else None
def parse(it):
    L = it["lines"]; t = it["title"]; views = age = ch = None; dur = None
    for i, l in enumerate(L):
        if dur is None and DUR.match(l): dur = l
        if age is None and AGE.search(l) and len(l) < 60:
            age = age_h(l); agetxt = AGE.search(l).group(0)
            m = re.search(r'([\d.,]+[KMB]?)\s*views?', l, re.I)
            if m and views is None: views = num(m.group(1))
            continue
        if views is None and l != t and (VW.match(l)) and num(l) is not None and not DUR.match(l): views = num(l)
        if views is None and re.fullmatch(r'No views', l, re.I): views = 0
    # canal: primeira linha após o título (ou após a idade) que não seja métrica/badge
    start = L.index(t) + 1 if t in L else 0
    for l in L[start:]:
        if l.lower() in BAD or DUR.match(l) or VW.match(l) or AGE.search(l) or re.search(r'views?\b', l, re.I) or len(l) > 60: continue
        ch = l; break
    return {"id": it["id"], "short": it["short"], "title": t, "canal": ch, "views": views, "idade_h": age, "dur": dur}
