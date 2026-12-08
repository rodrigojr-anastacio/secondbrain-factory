#!/usr/bin/env python3
"""ia_busca.py "<query>" [rows] : busca no Internet Archive (advancedsearch) e lista id | ano | licença | título."""
import json, sys, urllib.parse, urllib.request, time
q = sys.argv[1]; rows = sys.argv[2] if len(sys.argv) > 2 else "30"
url = "https://archive.org/advancedsearch.php?" + urllib.parse.urlencode(
    [("q", q), ("fl[]", "identifier"), ("fl[]", "title"), ("fl[]", "year"), ("fl[]", "licenseurl"), ("rows", rows), ("output", "json")])
for t in range(3):
    try:
        d = json.load(urllib.request.urlopen(url, timeout=60))["response"]["docs"]; break
    except Exception as e:
        print("erro", e, file=sys.stderr); time.sleep(5); d = []
for x in d:
    print(x["identifier"], "|", x.get("year"), "|", (x.get("licenseurl") or "")[-22:], "|", str(x.get("title"))[:90])
