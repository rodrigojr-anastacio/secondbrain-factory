"""Lift por idioma e em canais pequenos (mediana < 50 mil) + seleção diversa (máx. 2 por canal) p/ lista e mosaicos."""
import csv, re, json, collections, sys
sys.argv=['x']; exec(open('scripts/analise.py').read().split("res=[]")[0])
def lift(g,o,c):
    po=sum(tem(g,r['titulo']) for r in o)/max(len(o),1); pc=sum(tem(g,r['titulo']) for r in c)/max(len(c),1)
    return round(po/pc,2) if pc else None
grp={'en':lambda r:idioma(r['titulo'])=='en','es':lambda r:idioma(r['titulo'])=='es','pt':lambda r:idioma(r['titulo'])=='pt','fr':lambda r:idioma(r['titulo'])=='fr','pequenos(<50k med)':lambda r:r['med']<50000}
tab={}
for g in G:
    tab[g]={k:lift(g,[r for r in OUT if f(r)],[r for r in COM if f(r)]) for k,f in grp.items()}
json.dump(tab,open('lift-por-grupo.json','w'),ensure_ascii=False,indent=1)
print({k:(sum(f(r) for r in OUT),sum(f(r) for r in COM)) for k,f in grp.items()})
for g,v in tab.items(): print(f'{g[:40]:40s}',v)
# seleção diversa
cnt=collections.Counter(); sel=[]
for r in sorted(OUT,key=lambda r:-r['x']):
    if cnt[r['canal']]>=2 or re.search(r'TVN|Premios|Feeling Good|SLICE',r['canal']+r['titulo']): continue
    cnt[r['canal']]+=1; sel.append(r)
w=csv.writer(open('outliers-selecao.csv','w')); w.writerow(['n','id','link','titulo','canal','nicho','idioma','views','mediana_canal','x_mediana','publicado'])
for i,r in enumerate(sel,1): w.writerow([i,r['id'],'https://youtu.be/'+r['id'],r['titulo'],r['canal'],r['nicho'],idioma(r['titulo']),r['views'],int(r['med']),r['x'],r['publicado']])
print('selecao',len(sel),collections.Counter(r['nicho'] for r in sel))
