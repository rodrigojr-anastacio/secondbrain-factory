import subprocess, json, urllib.parse, time
Q = {'en':['the entire story of','entire story of','full story of','the complete story of','lore explained','the entire lore of','story explained','the entire story of hitman','the entire story of kratos'],
 'es':['la historia completa de','toda la historia de','la historia de','historia completa de','lore explicado','toda la historia y lore de','la historia completa de resident evil'],
 'pt':['a história completa de','toda a história de','a história de','história completa de','lore explicado','a história completa de god of war'],
 'fr':["l'histoire complète de","toute l'histoire de","l'histoire de","histoire complète de","lore expliqué","l'histoire complète de resident evil"],
 'de':['die ganze geschichte von','die komplette geschichte von','die geschichte von','komplette story von','lore erklärt','die komplette geschichte von resident evil']}
out = {}
for l, qs in Q.items():
    for q in qs:
        u = 'https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&hl=%s&q=%s' % (l, urllib.parse.quote(q))
        r = subprocess.run(['curl','-s','--max-time','20','--socks5-hostname','127.0.0.1:40000',u], capture_output=True, text=True)
        try: out[f'{l}|{q}'] = json.loads(r.stdout)[1]
        except Exception as e: out[f'{l}|{q}'] = ['ERRO']
        time.sleep(0.3)
json.dump(out, open('autocomplete.json','w'), ensure_ascii=False, indent=1)
for k, v in out.items(): print(k, '->', ' · '.join(v[:10]))
