import csv, re, collections, statistics
R = list(csv.DictReader(open('videos.csv')))
out = ['# Títulos e palavras-chave (números brutos, sem conclusão)\n', f'Base: `videos.csv` ({len(R)} vídeos de game, 12 meses, até 60 por idioma). Autocomplete bruto: `autocomplete.json` (WARP, 08/12/2026).\n']
for l in ['en','es','pt','fr','de']:
    rs = [r for r in R if r['idioma']==l]; 
    if not rs: continue
    t = [r['titulo'] for r in rs]
    top = sorted(rs, key=lambda r:-int(r['views']))[:15]
    out.append(f'\n## {l} (n={len(rs)})')
    out.append(f'- tamanho mediano do título: {statistics.median(len(x) for x in t):.0f} caracteres; com `|`: {sum("|" in x for x in t)}; com CAIXA ALTA em ≥1 palavra (≥4 letras): {sum(bool(re.search(r"\b[A-ZÁÉÍÓÚÀÂÊÔÃÕÇÄÖÜ]{4,}\b", x)) for x in t)}; com reticências "...": {sum("..." in x for x in t)}; com número/ano: {sum(bool(re.search(r"\d", x)) for x in t)}; com "(": {sum("(" in x for x in t)}')
    pat = collections.Counter()
    for x in t:
        xl = x.lower()
        for k, rx in [('entire/ENTIRE story','entire'),('complete/completa/komplett/complète','complete|complet|komplett|completa'),('full story','full story'),('lore','lore'),('explained/explicado/expliqué/erklärt','explained|explicad|expliqu|erkl'),('timeline/cronologia','timeline|cronolog|chronolog'),('"so far"/hasta hoy','so far|hasta hoy'),('toda/toute/ganze','toda |todo |toute|ganze'),('em N minutos/in N minutes','\\d+ (minutes|minutos|minuten|min)')]:
            if re.search(rx, xl): pat[k]+=1
    out.append('- termos nos títulos: ' + '; '.join(f'{k}: {v}' for k,v in pat.most_common()))
    out.append('- 15 maiores por views:')
    for r in top: out.append(f'  - {int(r["views"]):,} · {r["canal"]} · {r["dur_s"]}s · {r["titulo"]} ({len(r["titulo"])} car.) [{r["id"]}]')
    wc = collections.Counter(w for x in t for w in set(re.findall(r"[\wÀ-ÿ']{4,}", x.lower())))
    out.append('- palavras mais repetidas: ' + ', '.join(f'{w}({c})' for w,c in wc.most_common(25)))
out.append('\n## Autocomplete (resumo; completo em autocomplete.json)\nVer saída no COLETA.md (seção autocomplete): sugestões de jogo mais recorrentes por idioma — en: god of war, kingdom hearts, silent hill, zelda, control, hollow knight, half life, warframe, elden ring, dark souls, genshin, outlast, fnaf; es: god of war, fortnite, fnaf, resident evil, deltarune, poppy playtime, mortal kombat, hollow knight; pt: fnaf, resident evil, god of war, zelda, mortal kombat, devil may cry, elden ring, hollow knight, poppy playtime; fr: god of war, kingdom hearts, resident evil, fortnite, fnaf, kratos; de: star wars, poppy playtime, fnaf, resident evil, halo, assassin\'s creed, world of warcraft, zelda/bloodborne/valorant (lore erklärt).\n')
open('titulos.md','w').write('\n'.join(out))
