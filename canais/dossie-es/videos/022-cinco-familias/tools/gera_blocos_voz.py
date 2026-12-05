import json,re
# Glossário só para a VOZ (021 Ratlines; REVISAO-NATIVA.md): respelling para o Fish. Tela e SCRIPT.md mantêm a grafia correta.
G={"Hudal":"Júdal","Steinacher":"Shtáinaker","Fuldner":"Fúldner","Wiesenthal":"Vízental","Eichmann":"Áijman","Ludwigsburg":"Ludvigsburg","Pavelić":"Pávelich","Draganović":"Draganóvich","Aranyos":"Áranyosh","Rat Line":"Rat Láin","Stangl":"Shtángl"}
b=json.load(open("blocos.json"))
ks=sorted(G,key=len,reverse=True)
pat=re.compile("(?<!\\w)("+"|".join(map(re.escape,ks))+")(?!\\w)")
for x in b:
    t=x["texto"]; t=pat.sub(lambda m:G[m.group(1)],t); t=t.replace("—",",").replace("«","").replace("»","")
    x["texto"]=t
json.dump(b,open("blocos-voz.json","w"),ensure_ascii=False,indent=1)
print(len(b))
