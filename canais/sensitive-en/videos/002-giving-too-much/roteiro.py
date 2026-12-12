#!/usr/bin/env python3
"""sensitive-en/002-giving-too-much · fonte única do roteiro + storyboard (12/12/2026, etapa 1, Opus).

Gera: SCRIPT.md, blocos.json, storyboard.json, STORYBOARD.md,
      cenas.json (IA com a Mira, refs do canal), cenas_sem_mira.json (IA sem a Mira: rodar com --sem-refs),
      cenas_stock.json (planos reais Pexels).
Bíblia: canais/sensitive-en/biblia/ (roteiro.md, visual.md, voz.md). Voz: Emily drama-3 a velocidade 1,0 ≈ 139 ppm
(medido no 001: 3.022 palavras = 21,7 min de fala).
Embalagem aprovada (crivo r3, 3/3): EMBALAGEM.md. Ângulo: ANGULO.md.

Planos (por bloco), mesmo vocabulário do 001:
  ("ia", prompt, mov[, tag])  imagem nova com a Mira (prompt só de conteúdo)
  ("lugar", prompt, mov[, tag]) imagem nova SEM a Mira → cenas_sem_mira.json (--sem-refs)
  ("par", fundo, mira)        parallax 2.5D (fundo sem a Mira + Mira em chroma verde)
  ("foto", busca, porque)     foto real Pexels · ("video", busca, porque) vídeo real Pexels, mudo, 4–8 s
  ("reuso", tag, mov)         reusa imagem anterior (só depois de 3:00)
Cartela: ("CARTELA", rótulo, frase) entre blocos, 3 s, silenciosa (sem SFX).
mov: kb · pan · kb+part · kb+luz · chuva · nevoa · aquarela
"""
import json, re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PPM = 139                 # Emily drama-3 a velocidade 1,0 (medido no 001)
PAUSA, PAUSA_IDEIA = 0.35, 0.9
DUR_CARTELA = 3.0
VIDEO_ID, SLUG = 84, "002-giving-too-much"

TITULOS = {
    "A": "A Sensitive Person's 10 Years of Giving Too Much, in 20 Minutes",
    "B": "If You're the Sensitive One Everyone Leans On, Beware Stage 3",
    "C": "How Highly Sensitive People Lose Themselves by Giving Too Much",
}
PROMESSA = ("What years of giving too much do to a sensitive person, stage by stage, and why the numb stage "
            "that looks like healing is the one that fools you.")
ANCORA = "That isn't healing. It's numb. It's stage three of four."

# Fio condutor: o celular às 23:40 e a amiga Jess
NOITE = "a small dim bedroom-living room at night, a lamp off, the city dark outside the window"
JESS = "her friend Jess (curly auburn hair tied back, slate-blue sweater)"

# Planos reais escolhidos e CONFERIDOS (planos-reais.md): busca → arquivo em stock/
STOCK = {
    "smartphone screen lighting up on nightstand dark bedroom": "video-36017452.mp4",
    "woman hands typing on smartphone close up night": "video-7277940.mp4",
    "smartphone face down on wooden table dark": "foto-1024634.jpg",
    "old psychology journals stacked on library desk": "foto-38080846.jpg",
    "hands holding warm mug of tea steam": "foto-35279763.jpg",
    "coins scattered on wooden table close up": "foto-189405.jpg",
    "couple sitting apart on sofa tension": "foto-36812988.jpg",
    "flight attendant walking airplane aisle": "video-31923712.mp4",
    "woman rubbing neck tired at desk evening": "video-8502929.mp4",
    "old radio static dial dark": "video-10295575.mp4",
    "person scrolling phone on couch grey afternoon": "foto-6630784.jpg",
    "nurse walking hospital corridor night tired": "video-8381605.mp4",
    "stethoscope on desk with notebook": "foto-5407246.jpg",
    "sunset over city skyline timelapse": "video-39087458.mp4",
    "women sitting in circle workshop group": "foto-35204016.jpg",
    "two people walking together city sidewalk from behind": "video-5940882.mp4",
    "kitchen timer on counter": "foto-14739173.jpg",
    "headphones on blanket in park sunny afternoon": "video-30578006.mp4",
}

R = []
def B(id_, texto, planos, ideia=False):
    R.append(("B", id_, ideia, " ".join(texto.split()), planos))
def CARTELA(rotulo, frase):
    R.append(("CARTELA", rotulo, frase))

# ───────────────────────── GANCHO (0:00–0:30) ─────────────────────────
B("N01", """Eleven forty at night. Your phone lights up. "Are you up? Can I call?" """, [
    ("video", "smartphone screen lighting up on nightstand dark bedroom", "N01 'Your phone lights up': celular acendendo na mesa de cabeceira no escuro"),
], ideia=True)
B("N02", """For ten years, you've typed "of course" before you even read the rest. Three small yeses a day. Ten years. That's more than ten thousand.""", [
    ("video", "woman hands typing on smartphone close up night", "N02 'you've typed of course': mãos digitando no celular à noite"),
    ("ia", f"Mira sitting on her sofa at night in {NOITE}, her face lit by the glow of the phone in her hand, already typing a reply, soft and ready to help", "kb", "tela-acende"),
    ("lugar", "a long wall of tiny hand-drawn tally marks in pencil on cream paper, thousands of them, fading into darkness at the edges, a single warm light, no people", "pan", "marcas"),
])
B("N03", """But tonight, the screen lights up, and you feel nothing. No worry. No guilt. Nothing. You let it buzz on the table until it stops, and you finish your tea.""", [
    ("ia", "close-up of Mira's face lit from below by the cold glow of a ringing phone, her expression empty and still, glassy eyes, no tears, dark room", "kb", "vazia"),
    ("foto", "smartphone face down on wooden table dark", "N03 'You let it buzz on the table until it stops': celular deitado sobre a mesa de madeira no escuro"),
    ("par", f"{NOITE}, a sofa, a phone lying on a low table next to a cup of tea, its screen glowing, buzzing, ignored, no people at all, wide composition",
            "Mira sitting very still on a sofa, hands in her lap, staring ahead, numb"),
])
B("N04", """That isn't healing. It's numb. It's stage three of four.""", [
    ("ia", "Mira sitting alone on the floor of a dark room with her back against the sofa, the phone glowing unanswered beside her, cold slate light, a lot of empty space", "kb", "chao"),
])
# ───────────────────── PROMESSA (0:30–1:10) ─────────────────────
B("N05", """A lot of videos about this call it the final stage. The awakening. The day you stop caring. I don't think it's final. I think it's the most convincing place to get stuck.""", [
    ("ia", "Mira standing in front of a tall dark door with a thin line of light under it, hesitant, seen from behind, slate-blue shadows", "kb"),
    ("lugar", "a quiet road at night that splits in two under one streetlamp, one side dark, one side with a faint warm light far away, wet asphalt, no people", "chuva"),
    ("ia", "Mira in bed at night scrolling through videos on her phone, the glow on her face, a doubtful, unconvinced expression", "kb"),
], ideia=True)
B("N06", """Especially if you're the sensitive one everyone leans on. The friend who answers at eleven forty. The sister who drives over. The colleague who stays late, again.""", [
    ("ia", "Mira on the phone late at night at her kitchen table, nodding patiently, a cold cup of tea in front of her, warm lamp", "kb"),
    ("ia", "Mira carrying a heavy moving box up a staircase behind her sister (dark straight hair, moss-green jacket), who is laughing and carrying nothing", "kb"),
    ("ia", "Mira alone at her desk in an empty office at night, a colleague's coat gone from the chair beside her, fluorescent light with a faint green cast", "kb"),
])
B("N07", """So let's walk the whole thing. Ten years, four stages. What each one gives you, what each one quietly takes, until you've lost a little of yourself. And the fourth stage, the one almost nobody talks about.""", [
    ("ia", "four small watercolor doors in a row on a long dark corridor, the first warm and open, the second half-closed, the third dark and grey, the fourth with soft dawn light behind it, Mira standing at the start", "pan"),
    ("ia", "Mira by a window at dawn, a cup in both hands, tired but awake, soft muted light, mist outside", "kb+part"),
    ("ia", "close-up of Mira's hand drawing four small empty boxes in a row in a notebook with a pencil, warm desk lamp", "kb"),
], ideia=True)
# ───────────────────────── ORIGEM (1:10–2:40) ─────────────────────────
B("N08", """One honest thing first. Being sensitive isn't a disorder, and none of this is a diagnosis. In nineteen ninety-seven, Elaine and Arthur Aron described sensitivity as a temperament trait.""", [
    ("foto", "old psychology journals stacked on library desk", "N08 'In nineteen ninety-seven… described': revistas científicas antigas empilhadas"),
    ("ia", "Mira reading an old printed journal article at a library table, a warm reading lamp, a small look of recognition", "kb"),
], ideia=True)
B("N09", """A way some nervous systems are built. You notice more. You process it deeper. You feel other people's moods strongly. That's exactly what makes you so good at the call at eleven forty. You hear the wobble in her voice before she's said a word.""", [
    ("ia", "Mira on the phone at night, eyes closed, listening intently, her free hand resting on her chest, warm lamp, dark room", "kb", "escuta"),
    ("ia", "a soft watercolor of a voice drawn as a thin trembling line passing from a phone to Mira's ear, dark background, a single warm light", "kb+luz"),
    ("ia", "Mira at a café table noticing the tiny tremble in a friend's hands around a cup before the friend says anything, warm lamp", "kb"),
])
B("N10", """In the nineteen-nineties, two psychologists, Vicki Helgeson and Heidi Fritz, studied a pattern they call unmitigated communion. Caring about other people with nothing on your own side to balance it.""", [
    ("lugar", "an old brass balance scale on a dark wooden table, one pan heavy and low full of small cups, phones and keys, the other pan empty and high, warm lamp, no people", "kb+luz", "balanca"),
    ("ia", "Mira at a table writing other people's names in a notebook, a long list, her own name nowhere on the page, desk lamp", "kb"),
])
B("N11", """Putting other people's problems so far in front that yours stop showing up at all. In their research, it's associated with more distress. But here's the part nobody tells you. It doesn't start as a problem. It starts as the best thing about you.""", [
    ("ia", "Mira helping an elderly neighbour carry groceries up the front steps on a sunny autumn day, both smiling, warm light", "kb"),
    ("ia", "Mira hugging a crying friend on a park bench, her eyes closed, kind, soft afternoon light", "kb+part"),
    ("ia", "Mira at a crowded table lit warmly, everyone smiling at her, she glows with the ochre of her cardigan, happy to be useful", "kb"),
], ideia=True)

B("N11b", """They didn't study sensitive people. But here's my reading, and it's only that: if you notice more, you notice the need sooner. The tired face. The short reply. So you're the first to offer, and after a while you're the first one people ask.""", [
    ("ia", "Mira at a crowded office kitchen noticing a colleague's tired face across the room while everyone else chats, she is already reaching for a second mug", "kb"),
    ("ia", "Mira's phone screen glowing in her hand with a message notification, her face lit and attentive, a quiet office corridor", "kb"),
    ("lugar", "a small sticky note on a fridge in a shared office kitchen with a hand-drawn heart and a coffee cup doodle, no text, warm light, no people", "kb"),
])
# ───────────────────────── STAGE 1 · THE YES ─────────────────────────
CARTELA("STAGE 1", "The Yes")
B("N12", """Year one. Jess calls at midnight. Her relationship just ended. You stay on the phone until two in the morning. You make tea at one, without hanging up.""", [
    ("par", "a small warm kitchen at night, a kettle steaming on the stove, a lamp on, no people at all",
            "Mira standing in a kitchen holding a phone to her ear with one hand and a kettle in the other, attentive"),
    ("ia", f"one single scene, exactly one person: {JESS} crying on her own sofa holding a phone, wrapped in a blanket, a dim lamp, tissues", "kb", "jess-chora"),
], ideia=True)
B("N13", """And at the end she says, "I don't know what I'd do without you." That sentence goes in like warm tea. It becomes one of the nicest things anyone has ever said to you.""", [
    ("ia", "Mira on the phone at her kitchen table, a slow warm smile, her hand around a steaming mug, the lamp glowing gold", "kb+luz", "chaleira-sorriso"),
    ("foto", "hands holding warm mug of tea steam", "N13 'goes in like warm tea': mãos segurando caneca quente com vapor"),
])
B("N13b", """You'll hear it again over the years, from different people, in different words. You're a lifesaver. You always know what to say. I can always count on you. Each one feels like a small medal.""", [
    ("ia", "Mira on a doorstep at night receiving a grateful hug from a neighbour holding a toddler, Mira carrying a bag of groceries she brought, warm porch light", "kb"),
    ("lugar", "a row of small tarnished medals and ribbons pinned on a dark wooden wall, softly lit by a lamp, no people", "kb+luz"),
])
B("N14", """And it's true. Helping feels good. Kindness isn't the mistake here. Nothing in this video is going to tell you to care less.""", [
    ("ia", "Mira and Jess sitting on a sofa the next morning sharing breakfast, Jess smiling through tired eyes, warm morning light", "kb"),
])
B("N14b", """In fact, a lot of sensitive people are wonderful at this. You can sit with someone's worst night without flinching. You remember the name of their cat, and the date of the scan. People feel held by you. That's real, and it matters.""", [
    ("ia", "Mira sitting on a hospital waiting room bench beside Jess, holding her hand quietly, soft muted daylight from a window, no medical equipment visible", "kb"),
    ("lugar", "a small handwritten note on a kitchen fridge with a tiny drawing of a cat and a circled date, warm morning light, no readable text, no people", "kb"),
])
B("N15", """But something small happens in year one. The yes starts arriving before the thought. Before you check the calendar. Before you check yourself.""", [
    ("ia", "Mira on the phone saying yes while looking at an open paper calendar where an evening is already circled for herself, she doesn't notice it", "kb"),
])
B("N16", """And being needed starts to feel a lot like being loved. People notice. Your sister calls you when she's moving. Your mum calls you before she calls the doctor. Your manager gives you the new hire, because you're good with people.""", [
    ("ia", "Mira at her sister's new flat surrounded by boxes, assembling a bookshelf on the floor while her sister talks on the phone", "kb"),
    ("ia", "Mira on a long phone call with her mother, sitting on the stairs at home, listening patiently, warm hallway lamp", "kb"),
    ("ia", "Mira at work patiently explaining something on a screen to a nervous young new hire, office window light", "kb"),
])
B("N16b", """Notice what's missing from that list. Nobody asks what you need, and you don't notice that nobody asks. When you're tuned to everyone else's signal, your own is the easiest one to miss.""", [
    ("ia", "Mira in a busy kitchen full of family members chatting and cooking, everyone turned toward each other, she is washing dishes alone at the sink with her back to them, warm light", "kb"),
    ("lugar", "a small old radio on a windowsill with its dial glowing, tuned between stations, a cup beside it, night, no people", "kb+luz"),
])
B("N17", """By the end of year one, you have a role. You're the one everyone leans on. And it feels like a compliment, because it is one.""", [
    ("ia", "Mira at a dinner table with family and friends, everyone turned slightly toward her, leaning in, a warm glow, she is smiling", "kb", "mesa-todos"),
    ("reuso", "balanca", "kb"),
])
B("N18", """The cost isn't visible yet. It's small change. The evening you'd circled for yourself. The book you never opened. The nap you didn't take. Nobody counts small change.""", [
    ("lugar", "an unopened book with a bookmark still at the first page on a bedside table, gathering a thin layer of dust, soft morning light, no people", "kb+part"),
    ("foto", "coins scattered on wooden table close up", "N18 'Nobody counts small change': moedas espalhadas numa mesa"),
])
B("N18b", """And you don't count it either, because the math still works. You give a lot, you get a warm feeling back, and the warm feeling is enough. For a while, it really is. Except, somewhere in year three, you start to count.""", [
    ("ia", "Mira walking home at dusk through an autumn street with a light step, hands in her cardigan pockets, a small content smile, warm streetlights coming on", "kb+part"),
    ("ia", "Mira lying awake at night looking at the ceiling, her phone on her chest, cold blue moonlight, a faint frown", "kb", "teto"),
], ideia=True)

# ───────────────────────── STAGE 2 · THE LEDGER ─────────────────────────
CARTELA("STAGE 2", "The Ledger")
B("N20", """Year three. Eleven forty. "Are you up? Can I call?" You type "of course." But this time, your jaw is tight while you type it.""", [
    ("reuso", "tela-acende", "kb"),
    ("ia", "close-up of Mira typing on her phone at night, her jaw clenched, her shoulders raised, the screen light on her face", "kb"),
], ideia=True)
B("N21", """You'd never say this out loud, but you've started keeping a ledger. Who asked. Who called back. Who remembered your interview, and who talked about their week for an hour and then said, "Anyway, how are you?" right before hanging up.""", [
    ("lugar", "an old cloth-bound ledger book open on a dark desk, two neat columns of tiny handwritten entries, one column long, the other almost empty, a desk lamp, no people", "kb+luz", "livro"),
    ("ia", "Mira holding the phone away from her ear for a second at her kitchen table, a tired face, the clock on the wall late", "kb"),
])
B("N22", """And right behind the ledger comes the shame. Good people don't keep score. So you punish yourself for counting, and then you say yes again, to prove you're still good.""", [
    ("ia", "Mira sitting on the edge of her bed with her face in her hands, a closed ledger notebook on the blanket beside her, dim slate light", "kb"),
    ("ia", "Mira on the phone again, forcing a bright smile that doesn't reach her eyes, sitting rigidly on her sofa, cold room", "kb", "sorriso-forcado"),
])
B("N22b", """You start having arguments in the shower. Long, brilliant ones, where you finally say it. "I listened for two hours. You didn't ask me one thing." Then you get out, dry your hair, and say nothing.""", [
    ("lugar", "a steamy bathroom at night, water running in the shower behind a fogged glass door, a towel on a hook, warm dim light, no people", "nevoa"),
    ("ia", "Mira in a bathrobe drying her hair with a towel in front of a fogged mirror, a tense, rehearsing expression, her lips slightly moving", "kb"),
])
B("N22c", """Your birthday comes. Jess sends a message at eleven at night. "Happy birthday!! Sorry, crazy day." You reply with a heart. And you add it to the ledger.""", [
    ("ia", "Mira alone at her kitchen table late at night with a single small cupcake and one unlit candle, reading a short message on her phone, a polite tight smile", "kb", "aniversario"),
    ("lugar", "close-up of an open ledger notebook with a tiny pencil drawing of a birthday cake in the margin next to a short line, dim lamp, no people", "kb"),
])
B("N23", """There's research on this exact move. In twenty twelve, Emily Impett and her colleagues studied couples making sacrifices for each other, giving up something they wanted.""", [
    ("foto", "couple sitting apart on sofa tension", "N23 'couples making sacrifices': casal sentado afastado no sofá"),
    ("ia", "Mira and her partner (short dark hair, grey sweater) in their living room, he has his coat on ready to go out, she is quietly putting her own plans away, warm lamp", "kb"),
], ideia=True)
B("N24", """In a lab, in two weeks of daily diaries, and months later, the people who hid what they felt while they gave reported lower well-being and lower relationship quality. Not the giving. The hiding.""", [
    ("lugar", "a small stack of handwritten diary notebooks tied with string on a dark table, each with a date, cold moonlight, no people", "kb"),
    ("reuso", "sorriso-forcado", "kb"),
])
B("N25", """The sociologist Arlie Hochschild had a name for the hiding back in nineteen eighty-three. Surface acting. Showing a feeling you don't have, because the moment needs it. She studied flight attendants. You never trained for it, but by year three you're a professional.""", [
    ("video", "flight attendant walking airplane aisle", "N25 'She studied flight attendants': comissária no corredor do avião"),
    ("ia", "Mira in front of a bathroom mirror at night practising a warm smile, the reflection smiling while her real face looks tired, one single scene, exactly one Mira and her reflection", "kb"),
])
B("N26", """The warm voice. The "no, it's fine." The sigh you let out before you pick up, so it's gone by the time you say hello.""", [
    ("ia", "Mira taking a deep breath with her eyes closed before answering a ringing phone in her hand, sitting on the stairs, dim hallway", "kb"),
    ("lugar", "a phone ringing on a kitchen counter at night next to a cold cup of tea, the screen glow lighting the counter, no people", "kb+luz"),
])
B("N26b", """Your body usually knows before you do. The shoulders that live up near your ears. The tired that sleep doesn't fix. The little drop in your stomach when a certain name lights up your screen.""", [
    ("ia", "Mira sitting at her desk with her shoulders hunched up toward her ears, rubbing the back of her neck, tired eyes, cold lamp", "kb"),
    ("video", "woman rubbing neck tired at desk evening", "N26b 'The shoulders that live up near your ears': mulher massageando o pescoço cansada à mesa"),
])
B("N27", """And the ledger never gets shown to anyone. Jess doesn't know it exists. So it can't be settled. It just gets heavier.""", [
    ("ia", "Mira walking home in the rain at night with a heavy canvas bag over her shoulder, bent slightly under its weight, single streetlamp", "chuva"),
])
B("N28", """This is the stage where the people you love start to feel like bills. And you hate that. Because you do love them.""", [
    ("ia", "Mira looking at her phone with a long list of unanswered messages glowing in the dark, her expression torn between love and exhaustion", "kb"),
])
B("N28b", """Here's what nobody tells you about the resentment in stage two. It isn't proof that you're a bad person. It's information. It's the part of you that still has needs, trying to get your attention the only way it has left.""", [
    ("ia", "Mira sitting by a rainy window at night holding a cup, looking at her own reflection in the glass with a thoughtful, honest expression", "chuva"),
    ("lugar", "a small flame of a candle in a glass jar on a dark windowsill, flickering, rain on the window behind, no people", "kb+luz"),
])
B("N29", """And then, one night, around year seven, it breaks. Jess calls from a hospital car park. Her dad's had a fall. And you say all the right things, in the right voice, while you stir the pasta.""", [
    ("ia", "Mira in her small kitchen at night holding the phone to her ear with her shoulder while stirring a pot of pasta on the stove, saying the right things, her eyes far away", "kb"),
    ("lugar", "a pot of pasta on a gas stove at night, steam rising, a wooden spoon resting on the rim, a phone lit on the counter beside it, no people", "kb"),
], ideia=True)
B("N30", """Afterwards, you can't remember a single thing she told you. Only that the pasta didn't burn. That's how it breaks. Not with a scream. With a switch going off.""", [
    ("lugar", "an old light switch on a dark wall, just flipped off, the last warm glow fading from the wall around it, no people", "kb+luz"),
    ("ia", "Mira's face in profile on the phone, the warm light on one side of her face slowly fading into cold grey, the call still going", "aquarela"),
])
B("N31", """After that night, the color starts to drain out of things, slowly. Jess's name. Your favourite song. Your own face in the mirror. You're fading. And you barely notice, because for the first time in years, nothing hurts.""", [
    ("ia", "Mira sitting at her kitchen table holding out an empty mug toward someone off-frame, her body drawn in fading grey pencil lines with no color, a single tear on her cheek, cold blue light", "kb", "apagando"),
    ("lugar", "a watercolor still life of a mug, a phone and a lamp on a table, the colors draining out from the edges toward the center, leaving grey pencil lines, no people", "nevoa"),
])

# ───────────────────────── STAGE 3 · THE STATIC ─────────────────────────
CARTELA("STAGE 3", "The Static")
B("N32", """This is the night from the beginning. Eleven forty. The screen lights up. You let it buzz until it stops. And the strange thing is, it feels like relief.""", [
    ("reuso", "vazia", "kb"),
    ("ia", "Mira lying on her sofa in the dark, the phone buzzing and glowing on the cushion beside her, eyes open, not reaching for it", "kb"),
], ideia=True)
B("N33", """No more tight jaw. No more ledger. Jess's name doesn't do anything to your chest anymore. It's quiet in there. Like static on a radio after the station's gone.""", [
    ("video", "old radio static dial dark", "N33 'Like static on a radio': rádio antigo com o dial no escuro"),
    ("ia", "Mira sitting by a dark window, her hand resting flat on her chest, feeling nothing, the city lights blurred and grey outside", "kb", "mao-peito"),
])
B("N33b", """Day to day, the static looks ordinary. You answer messages with "haha" and nothing else. You stop asking the second question, the "and how did that feel?" Sunday goes by on the sofa, scrolling, and you couldn't say what you saw.""", [
    ("ia", "Mira lying on her sofa on a grey Sunday afternoon scrolling her phone with a blank face, curtains half closed, flat grey light", "kb", "domingo"),
    ("foto", "person scrolling phone on couch grey afternoon", "N33b 'Sunday goes by on the sofa, scrolling': pessoa no sofá rolando o celular"),
])
B("N33c", """Some people even start calling you chill. You've never been called chill in your life.""", [
    ("ia", "Mira at a noisy bar table with friends, leaning back, half-smiling politely while a friend pats her shoulder approvingly, her eyes absent", "kb"),
])
B("N33d", """Stage three can last a long time. Months. For some people, years. Because from the outside it looks like you finally got your life together. You're calmer. You're less available. Nobody's worried about you.""", [
    ("ia", "Mira at her desk at work, calm and efficient, typing, her face neutral, colleagues around her laughing, she doesn't look up, flat office light", "kb"),
    ("reuso", "domingo", "kb"),
])
B("N34", """People who study burnout in caring jobs, like nurses and teachers, describe something with the same shape. Christina Maslach and Michael Leiter describe it in three parts.""", [
    ("video", "nurse walking hospital corridor night tired", "N34 'caring jobs, like nurses': enfermeira caminhando no corredor à noite"),
    ("ia", "Mira in the break room of a workplace at night, sitting alone with her coat on, staring at a vending machine glow, exhausted", "kb"),
], ideia=True)
B("N35", """Exhaustion. A distance, a kind of cynicism, where people start to feel like tasks. And a sense that nothing you do makes a difference anymore.""", [
    ("ia", "three small watercolor vignettes side by side on dark paper: Mira asleep at a desk; Mira looking at a group of grey faceless people like objects on a list; Mira staring at her own empty hands", "kb"),
    ("lugar", "a to-do list on a dark desk where people's names are written like chores and crossed out mechanically, cold lamp, no people", "kb"),
])
B("N36", """To be clear, burnout is defined around work, and the World Health Organization calls it an occupational phenomenon, not a medical condition. So I'm not saying you have it. I'm saying the pattern rhymes.""", [
    ("foto", "stethoscope on desk with notebook", "N36 'not a medical condition': estetoscópio sobre a mesa com caderno"),
    ("ia", "Mira and a friend walking slowly along a river path at dusk, talking calmly, seen from behind, soft muted light", "kb"),
])
B("N37", """There's another piece of research that fits here. The neuroscientists Tania Singer and Olga Klimecki separate two things we usually call empathy.""", [
    ("lugar", "two glass jars on a dark shelf, one filled with dark stormy water, the other with clear warm golden light, side by side, no people", "kb+luz", "potes"),
], ideia=True)
B("N38", """Empathic distress is when you feel the other person's pain as if it's yours. It's heavy, it's about you, and it makes you want to pull away to protect yourself.""", [
    ("ia", "Mira on the phone curled up in a corner of her sofa, both arms around her knees, overwhelmed, the dark around her heavy", "kb"),
    ("ia", "Mira slowly stepping back from a door with a thin light under it, one hand raised as if to shield herself, cold light", "kb"),
])
B("N38b", """And notice the order. Distress doesn't make you stop caring because you're cold. It makes you pull away because it hurts too much to stay. And by year seven, you've been staying in that hurt, three times a day, for a very long time.""", [
    ("ia", "Mira standing at the edge of a crowded room's warm light, one step back in the cold shadow, holding her own arms, watching the people she loves", "kb"),
    ("ia", "Mira walking away from a lit doorway into the dark street at night, looking back once over her shoulder, rain", "chuva"),
])
B("N39", """Compassion is warmth toward someone who's hurting, without having to become the hurt. One drains you. The other can be lived in. Stage three is what happens when years of the first one finally reach for an off switch.""", [
    ("reuso", "potes", "kb"),
    ("reuso", "apagando", "kb"),
])
B("N40", """And here's the cruel part. The switch doesn't choose. It turns down the bad calls and the good ones. The song you used to play loud. Your own birthday. A sunset you'd have stopped for.""", [
    ("ia", "Mira at her own small birthday dinner with friends, a cake with candles in front of her, everyone singing, she is smiling politely but her eyes are flat and grey", "kb"),
    ("video", "sunset over city skyline timelapse", "N40 'A sunset you'd have stopped for': pôr do sol sobre a cidade"),
])

# ───────────────────────── A ARMADILHA (~2/3) ─────────────────────────
CARTELA("THE TRAP", "It feels like strength")
B("N41", """So why is stage three the dangerous one? Because it's the first stage that feels good.""", [
    ("ia", "Mira standing alone on a dark rooftop at night, arms crossed, wind in her hair, looking almost calm, the city grey below", "kb", "telhado"),
], ideia=True)
B("N42", """It looks like the boundaries everyone told you to have. But a boundary is something you choose. Static is something that happened to you.""", [
    ("ia", "Mira drawing a line in chalk on a dark pavement in front of her, calm and deliberate, a single streetlamp", "kb"),
])
B("N43", """Here's one way to tell them apart. A boundary still lets you feel the pull. You feel the guilt, you feel the care, and you decide anyway. Static doesn't let you feel anything. There's no decision in it.""", [
    ("ia", "Mira holding a ringing phone, visibly torn, a gentle sad expression, then setting it down deliberately on a table, warm lamp, one single scene", "kb"),
    ("lugar", "a phone face down on a table in a cold grey room, no lamp, no people, flat dead light", "kb"),
])
B("N43b", """If you want a quick check, think of someone you used to love talking to. Not someone who drained you. Someone easy. Imagine their name on your screen right now. If even that feels like nothing, it's probably static, not a boundary.""", [
    ("ia", "Mira sitting on her bed holding her phone, scrolling slowly through her contacts, pausing on one name, a quiet searching expression, dim lamp", "kb"),
    ("lugar", "an old photo of two young women laughing on a beach, pinned on a corkboard in a dim room, faded colors, no people", "kb"),
])
B("N43c", """There's another way to tell. A boundary only touches the requests. Static touches everything. The film you waited a year to see. Your niece's drawing on the fridge. The first warm day of spring. If the good things went quiet along with the demands, that wasn't a choice.""", [
    ("ia", "Mira standing in front of her fridge looking at a child's crayon drawing of a sun held by a magnet, her face blank, cold kitchen light", "kb"),
    ("lugar", "an empty cinema seat in a dark theatre with the screen glowing, an untouched box of popcorn on the next seat, no people", "kb"),
])
B("N44", """And other people will help you get stuck there. They'll say, "You sound so much calmer lately." And you'll take it as a compliment. As proof that it worked.""", [
    ("ia", "Jess and two other friends at a café table smiling at Mira approvingly, one patting her arm, Mira across from them with a flat, absent face, warm lamp", "kb", "voce-mudou"),
])
B("N45", """Meanwhile, the people who leaned on you go and find another shoulder. And the sensitive part of you, the part that never actually left, notices that too.""", [
    ("ia", "Jess laughing with a new friend on a street corner, seen from far away through a café window by Mira, who sits alone inside, rain on the glass", "chuva"),
    ("reuso", "mao-peito", "kb"),
])
B("N45b", """And the loneliness here is a special kind. You're not alone because nobody calls. You're alone because you're there, and you're not.""", [
    ("ia", "Mira sitting among friends at a crowded dinner table, everyone talking and laughing in warm light, while she alone is drawn in faded grey, still and quiet", "kb"),
])
B("N45c", """And it's easy to miss for years, because from the outside you look fine. You're on time. You're polite. You're even good at your job, because nothing gets to you. The only people who might notice are the ones who knew you before. And they're often the ones you stopped calling.""", [
    ("ia", "Mira at her office desk, neat and efficient, typing calmly while colleagues rush around her in a blur, her face composed and empty, flat window light", "kb"),
    ("ia", "Mira scrolling past an old friend's name in her phone contacts at night without stopping, dim lamp", "kb"),
])
B("N46", """That's the real loss. Not the giver. The feeler. You came into this as someone who notices everything. Stay in the static long enough and you stop noticing yourself.""", [
    ("ia", "Mira looking into a fogged bathroom mirror at night, wiping a small patch of it with her hand, her reflection pale and hard to see", "nevoa"),
    ("ia", "Mira standing in a grey crowd of faceless people on a station platform, she is grey too, only a faint trace of mustard left on her cardigan", "pan"),
])
B("N46b", """And let me say this plainly. If the static lasts for months, or comes with hopelessness, that's worth talking through with a doctor or a therapist. Not because you're broken. Because you deserve more than calm.""", [
    ("ia", "Mira sitting in a calm, bright waiting room with plants, hands around a paper cup, looking toward a door with quiet hope, soft daylight", "kb"),
])
B("N47", """But stage three is not the last stage. It only feels like the end, because the next one is harder to see from inside it.""", [
    ("reuso", "telhado", "kb"),
    ("lugar", "a dark city seen from a rooftop just before dawn, the very first thin line of pale gold on the horizon, no people", "nevoa"),
], ideia=True)

# ───────────────────────── STAGE 4 · THE RETURN ─────────────────────────
CARTELA("STAGE 4", "The Return")
B("N48", """Stage four doesn't start with a breakthrough. It usually starts with something small coming back. A song makes your throat tight. A friend's good news actually lands.""", [
    ("ia", "Mira in her kitchen in the morning, a song playing on a small radio, she stops with a cup halfway to her mouth, eyes suddenly wet, soft dawn light", "kb+part"),
    ("ia", "Mira reading a happy message on her phone in the morning sun, a real smile slowly arriving", "kb"),
], ideia=True)
B("N48a", """For some people it's a smell. Rain on hot pavement. For some it's a neighbour's dog that leans its whole weight against your legs, and something in your chest moves for the first time in months. Don't argue with it. Don't analyse it. Just notice that it came back.""", [
    ("ia", "a big shaggy dog leaning its whole weight against Mira's legs on a doorstep, Mira looking down, surprised, a hand slowly reaching to its head, morning light", "kb+part"),
    ("lugar", "summer rain falling on hot pavement, steam rising from the asphalt, a warm streetlight, no people", "chuva"),
])
B("N48b", """And, annoyingly, the guilt comes back too. You feel bad about the missed calls. You miss Jess. That's not a relapse. That's a sign the switch is coming back on.""", [
    ("ia", "Mira sitting on her bed scrolling back through old messages with Jess, her expression soft and guilty, a hand over her mouth, morning light", "kb"),
    ("reuso", "aniversario", "kb"),
])
B("N48c", """The risk now is going straight back to stage one. Ten thousand more yeses, just to make up for it. Stage four is not that. It's caring again, but with a different engine.""", [
    ("reuso", "marcas", "pan"),
    ("ia", "Mira standing at a crossroads of two paths in a misty field at dawn, one path leading back toward a crowded lit house, the other toward an open quiet landscape, she pauses", "nevoa"),
])
B("N49", """And the question becomes, how do you care again without disappearing again? Remember Klimecki. In a twenty fourteen study, she and her colleagues trained a small group of women in empathy, feeling with someone's pain. Their negative feelings went up.""", [
    ("foto", "women sitting in circle workshop group", "N49 'trained a small group of women': grupo de mulheres sentadas em roda"),
    ("ia", "a small group of women sitting in a circle in a calm room with eyes closed, Mira among them, soft daylight", "kb"),
])
B("N50", """Then they trained them in compassion. Warmth. Wishing the other person well, from your own shore. That reversed the rise, and their positive feelings went up. It was a small study. But it points somewhere.""", [
    ("lugar", "a calm lake shore at dawn, a small wooden dock, mist on the water, gentle warm light, no people", "nevoa", "margem"),
    ("ia", "Mira standing on the shore of a misty lake at dawn reaching out her hand toward someone in a small boat on the water, she stays on the dock, warm light", "kb"),
])
B("N51", """You don't have to stop feeling. You have to stop drowning in it. You can stand on the shore and still hold out your hand.""", [
    ("reuso", "margem", "kb"),
])
B("N51b", """The shore isn't a wall. From the shore you can still hear them, still care what happens. You just don't go under with them. And from there you can actually throw something useful. A rope. A number. A lift to the hospital. Instead of drowning together.""", [
    ("ia", "Mira standing firmly on a wooden dock throwing a rope to someone in a small rowing boat on a grey lake, steady and focused, misty dawn", "kb"),
    ("ia", "Mira driving a car at night, her friend in the passenger seat wrapped in a coat, Mira's hands calm on the wheel, warm dashboard glow", "kb"),
])
B("N52", """The organisational psychologist Adam Grant found something similar about generosity. The givers who burn out are the ones who give with no thought for themselves. The ones who last care about others and about their own needs. He calls them otherish.""", [
    ("video", "two people walking together city sidewalk from behind", "N52 'The ones who last': duas pessoas caminhando juntas na calçada"),
    ("ia", "Mira at her desk at work kindly telling a colleague 'not now, tomorrow morning' with a calm hand gesture, both relaxed, window light", "kb"),
], ideia=True)
B("N52b", """In practice, otherish sounds like this. "I can help you move on Saturday morning. I can't do the whole day." Same care. Different engine. And a version of you that's still around on Sunday.""", [
    ("ia", "Mira helping her sister carry a box to a car on a bright Saturday morning, both laughing, then Mira waving goodbye with her bag on her shoulder at noon, one single scene", "kb"),
])
B("N53", """So, year ten. Eleven forty. "Are you up? Can I call?" This time you feel it. A small tug. You don't answer on autopilot, and you don't let it buzz out.""", [
    ("reuso", "tela-acende", "kb"),
    ("ia", "Mira on her sofa at night looking at her lit phone with a soft, present, slightly sad expression, warm lamp on, the room has its color back", "kb+luz"),
])
B("N54", """You type, "I can't tonight. I'm wiped. Can I call you tomorrow at six?" And at six, you call. And you're actually there.""", [
    ("ia", "Mira on the phone at six in the evening by a window, golden light, sitting comfortably, listening and smiling", "kb+part"),
])

B("N54a", """And something small happens on that six o'clock call. Jess tells you about her week, and you remember it. You ask the second question again, and you mean it. She probably won't notice anything's different. But you will.""", [
    ("reuso", "chaleira-sorriso", "kb"),
    ("ia", "Mira on the phone curled up in an armchair with her feet tucked under her, laughing at something, a warm golden evening lamp", "kb"),
])
B("N54b", """It won't always be that neat. Some nights you'll still say yes too fast. Some weeks you'll still go quiet. Stage four isn't a place you arrive. It's a habit of checking that your own name is still on the list.""", [
    ("ia", "Mira on her sofa at night writing a short list in a small notebook, her own name at the top, a warm lamp, calm", "kb+luz"),
    ("ia", "Mira and Jess walking side by side on a misty morning street holding coffee cups, talking easily, soft dawn light", "nevoa"),
])
# ───────────────────────── 3 REGRAS ─────────────────────────
CARTELA("THREE RULES", "For the one everyone leans on")
B("N55", """Three rules, then. Nothing clinical. Just things a lot of sensitive people find useful.""", [
    ("par", "a calm small kitchen in soft morning light, a kettle, a plant on the windowsill, no people at all",
            "Mira standing with a mug of tea, relaxed, a small calm smile"),
], ideia=True)
B("N56", """One. The ten-minute yes. Don't say yes in the first ten minutes. "Let me check, and I'll get back to you." A yes that survives ten minutes is a real one.""", [
    ("foto", "kitchen timer on counter", "N56 'The ten-minute yes': timer de cozinha sobre a bancada"),
    ("ia", "Mira at her kitchen table setting her phone down next to a small kitchen timer, taking a calm breath, morning light", "kb"),
], ideia=True)
B("N56b", """It isn't a trick to say no more often. Plenty of those yeses will survive. The point is that they'll be yours, and not a reflex you've been running for ten years.""", [
    ("ia", "Mira on the phone in the late afternoon, relaxed, saying yes with a genuine smile, a light jacket on, ready to go out to help, warm light", "kb"),
])
B("N57", """Two. Gift or debt? Before you give, ask yourself: if they never thank me, will I still be glad I did it? If yes, it's a gift. If it's going straight into the ledger, it's a debt. Give less, or say no.""", [
    ("ia", "Mira holding a small wrapped gift in one hand and an old ledger notebook in the other, looking from one to the other thoughtfully, warm lamp; exactly two arms; one hand holds the gift, the other hand holds the notebook", "kb"),
    ("reuso", "livro", "kb"),
])
B("N57b", """Debts are what fill the ledger. Gifts don't go in there at all. A smaller gift, given freely, does more for both of you than a big favour you'll be paying for at two in the morning.""", [
    ("lugar", "a small handmade gift wrapped in brown paper with a sprig of rosemary on a wooden table in soft morning light, no people", "kb+part"),
    ("reuso", "livro", "kb"),
])
B("N58", """Three. One day a week, nobody's emergency is yours. A real crisis is different, of course. But the small fires can wait until morning. It's not a selfish day. It's a day where your own feelings get the first turn. And notice what comes back first. For a lot of people it's tiny things. Hunger. A song. Being bored.""", [
    ("ia", "Mira on her sofa on a quiet morning, her phone switched off on the side table, a small pile of other people's small problems written on sticky notes left untouched, calm light", "kb"),
    ("ia", "Mira lying on a picnic blanket in a park on a quiet afternoon with headphones on and her eyes closed, a half-eaten apple beside her, soft light", "kb+part"),
    ("video", "headphones on blanket in park sunny afternoon", "N58 'A song': fones de ouvido sobre uma manta no parque"),
])

B("N58a", """You might feel useless at first, or guilty, or bored out of your mind. That's fine. It just means your system has been running on other people's emergencies for a long time.""", [
    ("ia", "Mira sitting on a park bench with nothing in her hands, looking around restlessly, slightly awkward, then a small laugh at herself, soft afternoon light", "kb"),
])
B("N58b", """If that sounds small, good. The static goes away the same way it came. Not all at once. A little color at a time.""", [
    ("ia", "Mira sitting at her kitchen table holding a mug, drawn in soft pencil lines with warm color slowly returning into her cardigan and cheeks, morning light", "aquarela"),
])
# ───────────────────────── FECHO + CTA ─────────────────────────
B("N59", """Ten years of giving too much. Four stages. The yes, the ledger, the static, and the return.""", [
    ("ia", "four small watercolor vignettes in a row on cream paper: Mira saying yes on the phone with a warm smile; Mira writing in a ledger; Mira grey on a sofa ignoring a glowing phone; Mira on a dock at dawn reaching out a hand", "kb"),
], ideia=True)
B("N60", """The numb one feels like the end. It isn't. It's the middle. Giving too much doesn't make you cold. It makes you quiet. Stage four is giving from a place that still has your name on it.""", [
    ("ia", "Mira writing her own name at the top of a fresh page in a notebook, then a short list beneath it, warm morning lamp, a calm small smile", "aquarela"),
    ("ia", "Mira walking along the misty lake shore at sunrise, seen from behind, the mustard cardigan the only warm color, calm", "nevoa", "fim"),
])
B("N60b", """Somewhere in those ten thousand yeses, there was always one more person who needed you. Stage four is when you finally count yourself in.""", [
    ("reuso", "balanca", "kb"),
])
B("N61", """If you're somewhere in this story tonight, tell me which stage in the comments, and subscribe, so the next one finds you.""", [
    ("reuso", "fim", "kb"),
])

# ═════════════════════════ geração ═════════════════════════
def palavras(t):
    return len(re.sub(r"\[[^]]*\]", "", t).split())

def main():
    blocos, story, cenas, sem_mira, stock = [], [], [], [], []
    nI = nF = nM = nS = 0
    t = 0.0
    tags = {}
    for item in R:
        if item[0] == "CARTELA":
            _, rot, frase = item
            story.append({"tipo": "cartela", "fonte": "cartela", "rotulo": rot, "frase": frase,
                          "t0": round(t, 1), "dur": DUR_CARTELA, "bloco": None, "sfx": False})
            t += DUR_CARTELA
            continue
        _, bid, ideia, texto, planos = item
        w = palavras(texto)
        dur = w / PPM * 60 + (PAUSA_IDEIA if ideia else PAUSA)
        blocos.append({"id": bid, "texto": texto, "ideia": ideia, "palavras": w, "t0_est": round(t, 1), "dur_est": round(dur, 1)})
        # durações: vídeo real 5 s fixos (ou menos), resto dividido igualmente
        fixos = [5.0 if p[0] == "video" else None for p in planos]
        resto = max(dur - sum(f for f in fixos if f), 1.5 * sum(1 for f in fixos if not f))
        livres = sum(1 for f in fixos if not f) or 1
        tp = t
        for p, f in zip(planos, fixos):
            d = f if f else resto / livres
            kind = p[0]
            reg = {"bloco": bid, "t0": round(tp, 1), "dur": round(d, 1)}
            if kind == "ia":
                nI += 1; pid = f"I{nI:03d}"
                cenas.append({"id": pid, "prompt": p[1], "bloco": bid})
                if len(p) > 3: tags[p[3]] = pid
                reg.update({"tipo": "ia", "fonte": "ia", "id": pid, "mira": True, "mov": p[2], "prompt": p[1]})
            elif kind == "lugar":
                nI += 1; pid = f"I{nI:03d}"
                sem_mira.append({"id": pid, "prompt": p[1], "bloco": bid})
                if len(p) > 3: tags[p[3]] = pid
                reg.update({"tipo": "ia", "fonte": "ia", "id": pid, "mira": False, "mov": p[2], "prompt": p[1]})
            elif kind == "par":
                nF += 1; fid = f"F{nF:02d}"; mid = f"M{nF:02d}"
                sem_mira.append({"id": fid, "prompt": p[1], "bloco": bid, "uso": "parallax-fundo"})
                cenas.append({"id": mid, "bloco": bid, "uso": "parallax-mira (chroma.py)",
                              "prompt": p[2] + ", on a solid flat pure chroma-key green background (#00B140), uniform, no floor, no shadow, no scenery, clean edges"})
                reg.update({"tipo": "parallax", "fonte": "ia", "id": fid, "mira_id": mid, "mov": "parallax", "prompt": p[1] + " || " + p[2]})
            elif kind in ("foto", "video"):
                nS += 1; sid = f"S{nS:02d}"
                fonte = "stock_foto" if kind == "foto" else "stock_video"
                frase = texto
                arq = STOCK.get(p[1])
                stock.append({"id": sid, "fonte": fonte, "busca": p[1], "dur": round(d, 1), "bloco": bid, "porque": p[2],
                              "arquivo": f"stock/{arq}" if arq else None, "pexels_id": int(arq.split("-")[1].split(".")[0]) if arq else None})
                reg.update({"tipo": kind, "fonte": fonte, "id": sid, "real": True, "busca": p[1], "porque": p[2], "mov": "push<=1.06", "grade": "GradeAquarela",
                            "arquivo": f"stock/{arq}" if arq else None})
            elif kind == "reuso":
                reg.update({"tipo": "reuso", "fonte": "ia", "id": tags[p[1]], "tag": p[1], "mov": p[2], "reuso": True})
            story.append(reg)
            tp += d
        t += dur
    # reuso: valida ids
    todos = {c["id"] for c in cenas} | {c["id"] for c in sem_mira}
    for s in story:
        if s.get("reuso"):
            if s["id"] not in todos: print("REUSO INEXISTENTE", s["id"])
            assert s["t0"] >= 180, f"reuso antes de 3:00 ({s['id']} em {s['t0']})"
    # checagens de ritmo
    avisos = []
    for s in story:
        if s["tipo"] == "cartela":
            continue
        if s["t0"] < 60 and s["dur"] > 5.6:
            avisos.append(f"1º minuto: plano {s['id']} {s['dur']} s (> 5)")
        if 60 <= s["t0"] < 150 and s["dur"] > 9.5:
            avisos.append(f"1:00–2:30: plano {s['id']} {s['dur']} s (> 8)")
        if s["t0"] >= 150 and s["tipo"] not in ("video", "foto") and not (5.5 <= s["dur"] <= 16.5):
            avisos.append(f"após 2:30: plano {s['id']} {s['dur']} s (fora de 6–15)")
    reais_1min = [s for s in story if s.get("real") and s["t0"] < 60]
    assert any(s["tipo"] == "foto" for s in reais_1min) and any(s["tipo"] == "video" for s in reais_1min), "1º minuto precisa de ≥ 1 foto + 1 vídeo real"
    # contagens
    tot = len(story)
    cont = {k: sum(1 for s in story if s["tipo"] == k) for k in ("ia", "parallax", "reuso", "foto", "video", "cartela")}
    tempo = {k: round(sum(s["dur"] for s in story if s["tipo"] == k), 1) for k in cont}
    W = sum(b["palavras"] for b in blocos)
    resumo = {"palavras": W, "duracao_est_s": round(t), "planos": tot, "contagem": cont, "tempo_s": tempo,
              "imagens_novas": len(cenas) + len(sem_mira), "cenas_mira": len(cenas), "cenas_sem_mira": len(sem_mira),
              "stock": len(stock), "avisos": avisos}
    # saídas
    json.dump(blocos, open(AQUI / "blocos.json", "w"), ensure_ascii=False, indent=1)
    json.dump({"resumo": resumo, "planos": story}, open(AQUI / "storyboard.json", "w"), ensure_ascii=False, indent=1)
    json.dump(cenas, open(AQUI / "cenas.json", "w"), ensure_ascii=False, indent=1)
    json.dump(sem_mira, open(AQUI / "cenas_sem_mira.json", "w"), ensure_ascii=False, indent=1)
    json.dump(stock, open(AQUI / "cenas_stock.json", "w"), ensure_ascii=False, indent=1)
    mmss = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
    # SCRIPT.md
    L = [f"# SCRIPT · sensitive-en/002-giving-too-much · {W} palavras · ~{mmss(t)} a {PPM} ppm (Emily drama-3, velocidade 1,0)",
         f"Promessa: {PROMESSA}", f"Títulos (crivo r3, 3/3): A {TITULOS['A']} / B {TITULOS['B']} / C {TITULOS['C']}",
         f"Frase-âncora: {ANCORA}", "Gerado por `roteiro.py` (não editar à mão).", ""]
    for item in R:
        if item[0] == "CARTELA":
            L.append(f"\n**[CARTELA · {item[1]} — {item[2]}]** (3 s, silenciosa)\n")
        else:
            b = next(x for x in blocos if x["id"] == item[1])
            L.append(f"`{b['id']}` ~{mmss(b['t0_est'])}{' · IDEIA' if b['ideia'] else ''}  \n{b['texto']}\n")
    (AQUI / "SCRIPT.md").write_text("\n".join(L))
    # STORYBOARD.md
    S = [f"# STORYBOARD · sensitive-en/002 · {tot} planos · ~{mmss(t)}",
         f"IA (com Mira {len(cenas)} incl. {cont['parallax']} recortes de parallax; sem Mira {len(sem_mira)} incl. {cont['parallax']} fundos) · reuso {cont['reuso']} · fotos reais {cont['foto']} · vídeos reais {cont['video']} · cartelas {cont['cartela']}",
         f"Por contagem: IA {round(100*(cont['ia']+cont['parallax']+cont['reuso'])/tot)}% · fotos {round(100*cont['foto']/tot)}% · vídeos {round(100*cont['video']/tot)}% · cartelas {round(100*cont['cartela']/tot)}%",
         f"Por tempo: IA {round(100*(tempo['ia']+tempo['parallax']+tempo['reuso'])/t)}% · fotos {round(100*tempo['foto']/t)}% · vídeos {round(100*tempo['video']/t)}% · cartelas {round(100*tempo['cartela']/t)}%",
         "", "Como gerar (e2): `img_codex.py sensitive-en cenas.json imagens --video 84` (Mira, com refs) · `img_codex.py sensitive-en cenas_sem_mira.json imagens --video 84 --sem-refs` (lugares + fundos de parallax) · `M*` → `remotion/tools/chroma.py` (PNG alfa) · planos reais: já baixados e conferidos (`planos-reais.md`, `stock/`).",
         "Movimento (bíblia visual §7): até 2:30 planos de 3–8 s com parallax e reais; depois Ken Burns lento 8–15 s, parallax só em planos-chave, aquarela que pinta 1× por bloco. Cartelas e textos entram em silêncio (nenhum SFX).", "",
         "| t | bloco | plano | tipo | mov | conteúdo |", "|---|---|---|---|---|---|"]
    for s in story:
        if s["tipo"] == "cartela":
            S.append(f"| {mmss(s['t0'])} | — | CARTELA | cartela 3 s | fade+blur-in | **{s['rotulo']}** · _{s['frase']}_ |")
            continue
        cont_txt = s.get("prompt") or s.get("busca", "") + (f" — {s['porque']}" if s.get("porque") else "")
        if s["tipo"] == "reuso":
            cont_txt = f"reuso de {s['id']}"
        tipo = {"ia": "IA" + ("" if s.get("mira") else " (sem Mira)"), "parallax": f"parallax {s['id']}+{s.get('mira_id')}",
                "foto": "**FOTO REAL**", "video": "**VÍDEO REAL**", "reuso": "reuso"}[s["tipo"]]
        S.append(f"| {mmss(s['t0'])} | {s['bloco']} | {s['id']} | {tipo} {s['dur']} s | {s['mov']} | {cont_txt[:170]} |")
    if avisos:
        S += ["", "## Avisos de ritmo (estimados a 139 ppm; o build.py usa os tempos reais da voz)"] + [f"- {a}" for a in avisos]
    (AQUI / "STORYBOARD.md").write_text("\n".join(S))
    print(json.dumps(resumo, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
