import json
S = {
 "empatas": {"en":"empath signs psychology","es":"empáticos señales psicología","pt":"empatas sinais psicologia","fr":"empathes signes psychologie","de":"empathen anzeichen psychologie","ru":"эмпаты психология","ar":"الأشخاص الحساسين علم النفس"},
 "psicopatas-sociopatas": {"en":"psychopath sociopath psychology","es":"psicópata sociópata psicología","pt":"psicopata sociopata psicologia","fr":"psychopathe sociopathe psychologie","de":"psychopath soziopath psychologie","ru":"психопат социопат","ar":"السيكوباتي علم النفس"},
 "narcisismo": {"en":"narcissist psychology","es":"narcisista psicología","pt":"narcisista psicologia","fr":"pervers narcissique psychologie","de":"narzissten psychologie","ru":"нарцисс психология","ar":"النرجسي علم النفس"},
 "depressao": {"en":"depression psychology explained","es":"depresión psicología explicada","pt":"depressão psicologia explicada","fr":"dépression psychologie","de":"depression psychologie erklärt","ru":"депрессия психология","ar":"الاكتئاب علم النفس"},
 "ansiedade": {"en":"anxiety psychology explained","es":"ansiedad psicología explicada","pt":"ansiedade psicologia explicada","fr":"anxiété psychologie","de":"angst psychologie erklärt","ru":"тревога психология","ar":"القلق علم النفس"},
 "apego": {"en":"attachment style anxious avoidant","es":"apego ansioso evitativo","pt":"apego ansioso evitativo","fr":"attachement anxieux évitant","de":"bindungsstil ängstlich vermeidend"},
 "manipulacao-dark": {"en":"dark psychology manipulation tactics","es":"psicología oscura manipulación","pt":"psicologia sombria manipulação","fr":"psychologie noire manipulation","de":"dunkle psychologie manipulation","ru":"темная психология манипуляция","ar":"علم النفس المظلم التلاعب"},
 "estoicismo": {"en":"stoicism psychology","es":"estoicismo psicología","pt":"estoicismo psicologia","fr":"stoïcisme psychologie","de":"stoizismus psychologie"},
 "introvertidos": {"en":"introvert psychology","es":"introvertidos psicología","pt":"introvertidos psicologia","fr":"introvertis psychologie","de":"introvertierte psychologie"},
 "trauma": {"en":"childhood trauma psychology","es":"trauma infancia psicología","pt":"trauma de infância psicologia","fr":"trauma enfance psychologie","de":"kindheitstrauma psychologie","ru":"детская травма психология","ar":"صدمة الطفولة علم النفس"},
 "relacionamentos": {"en":"relationship psychology facts","es":"psicología de las relaciones de pareja","pt":"psicologia dos relacionamentos","fr":"psychologie des relations couple","de":"beziehung psychologie","ru":"психология отношений","ar":"علم النفس العلاقات"},
 "linguagem-corporal": {"en":"body language psychology","es":"lenguaje corporal psicología","pt":"linguagem corporal psicologia","fr":"langage corporel psychologie","de":"körpersprache psychologie"},
 "psicologia-dinheiro": {"en":"psychology of money","es":"psicología del dinero","pt":"psicologia do dinheiro","fr":"psychologie de l'argent","de":"psychologie des geldes"},
 "autoestima": {"en":"low self esteem psychology","es":"baja autoestima psicología","pt":"baixa autoestima psicologia","fr":"estime de soi psychologie","de":"selbstwert psychologie"},
 "tdah": {"en":"ADHD psychology explained","es":"TDAH psicología explicada","pt":"TDAH psicologia explicada","fr":"TDAH psychologie","de":"ADHS psychologie erklärt"},
 "procrastinacao-habitos": {"en":"procrastination psychology","es":"procrastinación psicología","pt":"procrastinação psicologia","fr":"procrastination psychologie","de":"prokrastination psychologie"},
 "personalidade": {"en":"personality types psychology MBTI","es":"tipos de personalidad psicología","pt":"tipos de personalidade psicologia","fr":"types de personnalité psychologie","de":"persönlichkeitstypen psychologie"},
 "solidao": {"en":"loneliness psychology","es":"soledad psicología","pt":"solidão psicologia","fr":"solitude psychologie","de":"einsamkeit psychologie"},
}
json.dump(S, open("bruto/termos.json","w"), ensure_ascii=False, indent=1)
print(sum(len(v) for v in S.values()))
