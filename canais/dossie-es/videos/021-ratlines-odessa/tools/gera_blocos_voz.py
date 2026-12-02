import json,re
# Glossário só para a VOZ (020 Mafia rusa; REVISAO-NATIVA.md): respelling para o Fish. Tela e SCRIPT.md mantêm a grafia correta.
G={"Lucchese":"Luquesi","Porky's":"Pórkis","Solovetski":"Solovétski","Varese":"Varése","Kalashov":"Kalashóv","Shalva":"Shálva","Ozmanov":"Ozmánov","Oniani":"Oniáni","Ivankov":"Ivánkov","Mogilevich":"Mogilévich","Sochi":"Sóchi","Calviá":"Calvía"}
b=json.load(open("blocos.json"))
ks=sorted(G,key=len,reverse=True)
pat=re.compile("(?<!\\w)("+"|".join(map(re.escape,ks))+")(?!\\w)")
for x in b:
    t=x["texto"]; t=pat.sub(lambda m:G[m.group(1)],t); t=t.replace("—",",").replace("«","").replace("»","")
    x["texto"]=t
json.dump(b,open("blocos-voz.json","w"),ensure_ascii=False,indent=1)
print(len(b))
