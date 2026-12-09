import json,re
# Glossário só para a VOZ (024 Outfit): respelling para o Fish. Tela e SCRIPT.md mantêm a grafia correta.
G={"Outfit":"Áutfit","Schenck":"Chenk","Waldorf":"Uáldorf","Leavenworth":"Lívenuorz","Kostelanetz":"Kostelánets","Kefauver":"Kifóver","Tubbo":"Túbo","Humphreys":"Hámfris","Ogilvie":"Ógilvi","O'Connell":"Okónel","Parade":"Paréid","Giancana":"Yiankána","Trafficante":"Trafikánte","Roselli":"Roséli","Oak Park":"Ouk Park","Ouseley":"Áusli","Aiuppa":"Aiúpa","Cerone":"Seróne","Stardust":"Stárdast","Teamsters":"Tímsters","Glick":"Glik","Spilotro":"Spilótro","LaPietra":"La Piétra","Calabrese":"Calabrése","Binder":"Báinder","DeLuna":"De Luna","Nitti":"Níti","Accardo":"Akárdo","Torrio":"Tórrio","Colosimo":"Kolosímo","Ricca":"Ríka","Bioff":"Báiof","Browne":"Braun","Loew's":"Lóus","Rosenthal":"Rósental","MGM":"Eme Ge Eme","Hollywood":"Jólibud","Milwaukee":"Milúoki","Cleveland":"Clívland","Brooklyn":"Bruklin","Church":"Cherch","Time":"Taim","Estes":"Éstis"}
b=json.load(open("blocos.json"))
ks=sorted(G,key=len,reverse=True)
pat=re.compile("(?<!\\w)("+"|".join(map(re.escape,ks))+")(?!\\w)")
for x in b:
    t=x["texto"]; t=pat.sub(lambda m:G[m.group(1)],t); t=t.replace("—",",").replace("«","").replace("»","")
    x["texto"]=t
json.dump(b,open("blocos-voz.json","w"),ensure_ascii=False,indent=1)
print(len(b))
