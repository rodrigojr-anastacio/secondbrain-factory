import json,re
# Glossário só para a VOZ (019 'Ndrangheta; REVISAO-NATIVA.md): respelling para o Fish. Tela e SCRIPT.md mantêm a grafia correta.
G={"'Ndrangheta":"Ndranguéta","'ndrangheta":"ndranguéta","'ndrina":"ndrína","Gioia Tauro":"Yoya Táuro","Reggio":"Rédyo",
"Paderno Dugnano":"Padérno Duñáno","João Pessoa":"Yuáo Pesóa","São Paulo":"Sao Paulo","Pannunzi":"Panúntsi","Santo Scipione":"Santo Shipióne",
"Scipione":"Shipióne","Borsellino":"Borselíno","Giovanni":"Yováni","Capaci":"Capáchi","Cesare":"Chésare","Casella":"Casela","Arlacchi":"Arláki",
"Decollo":"Decólo","Nicotera":"Nicótera","Monte Pollino":"Monte Políno","Di Bella":"Di Béla","Capeletto":"Capeléto","Giuseppe":"Yusépe",
"Il Sole 24 Ore":"Il Sóle veinticuatro Óre","Il Sole":"Il Sóle","InSight Crime":"Insáit Craim","Eurojust":"Eurojúst","Praia Grande":"Prája Grande","Trimboli":"Trimbóli","Assisi":"Asísi"}
b=json.load(open("blocos.json"))
ks=sorted(G,key=len,reverse=True)
pat=re.compile("(?<!\\w)("+"|".join(map(re.escape,ks))+")(?!\\w)")
for x in b:
    t=x["texto"]; t=pat.sub(lambda m:G[m.group(1)],t); t=t.replace("—",",").replace("«","").replace("»","")
    x["texto"]=t
json.dump(b,open("blocos-voz.json","w"),ensure_ascii=False,indent=1)
print(len(b))
