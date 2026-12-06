import json,re
# Glossário só para a VOZ (021 Ratlines; REVISAO-NATIVA.md): respelling para o Fish. Tela e SCRIPT.md mantêm a grafia correta.
G={"Scopo":"Escópo","Salerno":"Salérno","Corallo":"Korállo","Avellino":"Avelíno","Kubecka":"Kiubéka","Langella":"Langéla","Persico":"Persíko","Rastelli":"Rastéli","Bonanno":"Bonáno","Pistone":"Pistóne","Morgenthau":"Mórguentau","Giuliani":"Yulián-i","Browning-Ferris":"Bráuning Féris","S&A":"ese y a","Transit-Mix":"Tránsit Miks","RICO":"Ríko","Genus":"Yínus","Blakey":"Bléiki","Webster":"Uébster","Cowan":"Káuan","Benedetto":"Benedéto","Savino":"Savíno","Gotti":"Góti","Fulton":"Fúlton","Raab":"Rab","Jacobs":"Yéikobs"}
b=json.load(open("blocos.json"))
ks=sorted(G,key=len,reverse=True)
pat=re.compile("(?<!\\w)("+"|".join(map(re.escape,ks))+")(?!\\w)")
for x in b:
    t=x["texto"]; t=pat.sub(lambda m:G[m.group(1)],t); t=t.replace("—",",").replace("«","").replace("»","")
    x["texto"]=t
json.dump(b,open("blocos-voz.json","w"),ensure_ascii=False,indent=1)
print(len(b))
