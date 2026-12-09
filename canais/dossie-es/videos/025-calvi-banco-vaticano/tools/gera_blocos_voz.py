import json,re
# Glossário só para a VOZ (025 Calvi): respelling para o Fish. Tela e SCRIPT.md mantêm a grafia correta.
G={"Giorgio Pisanò":"Yórcho Pisáno","Giorgio":"Yórcho","Giuseppe":"Yusépe","Giuliano":"Yuliáno","Giuffrè":"Yufré","Giovanni":"Yování","Gelli":"Yéli","Gian Roberto Calvini":"Yan Robérto Calvíni","Ciancimino":"Chanchimíno","Marcinkus":"Marsínkus","Hnilica":"Jnílika","Exocet":"Eksosé","Ehrenkreuz":"Érenkroits","Freedman":"Fridman","Blackfriars":"Blakfráiars","Biagi":"Biáyi","Il Post":"Il Post","Legionari":"Lejonári","Zitropo":"Sitrópo","JFK":"Yota Efe Ká","IOR":"I O Erre","Cisalpine":"Sisálpain","Franklin":"Fránklin","Bar Lux":"Bar Luks","Gallarate":"Galaráte","Voghera":"Vogéra","Ronchi":"Rónki","Cedrate":"Sedráte"}
b=json.load(open("blocos.json"))
ks=sorted(G,key=len,reverse=True)
pat=re.compile("(?<!\\w)("+"|".join(map(re.escape,ks))+")(?!\\w)")
for x in b:
    t=x["texto"]; t=pat.sub(lambda m:G[m.group(1)],t); t=t.replace("—",",").replace("«","").replace("»","")
    x["texto"]=t
json.dump(b,open("blocos-voz.json","w"),ensure_ascii=False,indent=1)
print(len(b))
