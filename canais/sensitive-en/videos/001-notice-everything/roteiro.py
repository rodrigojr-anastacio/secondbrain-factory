#!/usr/bin/env python3
"""sensitive-en/001-notice-everything · fonte única do roteiro + storyboard (09/12/2026, etapa 1, Opus).

Gera: SCRIPT.md, blocos.json, storyboard.json, STORYBOARD.md,
      cenas.json (IA com a Mira, refs do canal), cenas_sem_mira.json (IA sem a Mira: rodar com --sem-refs),
      cenas_stock.json (planos reais Pexels: tools/stock_pexels.py cenas).
Bíblia: canais/sensitive-en/biblia/ (roteiro.md, visual.md, voz.md). Ritmo de voz: Emily drama-3 ≈ 122 ppm.

Planos (por bloco):
  ("ia", prompt, mov)        imagem nova com a Mira (prompt só de conteúdo: ação, lugar, luz, enquadramento)
  ("lugar", prompt, mov)     imagem nova SEM a Mira (lugar/objeto) → cenas_sem_mira.json (--sem-refs)
  ("par", fundo, mira)       parallax 2.5D: fundo sem a Mira (--sem-refs) + Mira em chroma verde (remotion/tools/chroma.py)
  ("foto", busca, porque)    foto real Pexels (casa com a frase do bloco; ver planos-reais.md)
  ("video", busca, porque)   vídeo real Pexels, mudo, 4-8 s
  ("reuso", id, mov)         reusa imagem anterior com outro movimento/enquadramento (só depois de 3:00)
Cartela: ("CARTELA", rótulo, frase) entre blocos, 3 s, silenciosa (sem SFX).
mov: kb (Ken Burns lento) · pan · kb+part (partículas/poeira) · kb+luz (luz que respira) · chuva · nevoa · aquarela (transição de virada)
"""
import json, re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PPM = 122                 # Emily drama-3 medido na amostra (ESCOLHAS.md)
PAUSA, PAUSA_IDEIA = 0.35, 0.9
DUR_CARTELA = 3.0

TITULOS = {
    "A": "What Happens When a Sensitive Person Hears \"I'm Fine\"",
    "C": "8 Things Highly Sensitive People Notice Before Anyone Else",
}
PROMESSA = "Why you catch what everyone else misses, and why it costs you later."
ANCORA = "It's neither. It's a brain processing deeper, and it sends you the bill later."

# Prompts recorrentes (a cena-fio: a mesa do café)
CAFE = "a small cozy café at night, a round wooden table by a rain-streaked window"
AMIGA = "her friend Lena (short straight jet-black hair, grey turtleneck)"

# Planos reais escolhidos e CONFERIDOS (3 quadros olhados; planos-reais.md): busca → arquivo em stock/
STOCK = {
    "two women talking at cafe table hands coffee cups": "video-4035235.mp4",
    "rain on window at night city lights bokeh": "foto-9712656.jpg",
    "steam rising from cup of tea close up": "video-4290129.mp4",
    "filling out questionnaire paper checkbox pen": "foto-7821686.jpg",
    "crowd of people walking city street slow motion": "video-2836274.mp4",
    "MRI scanner room hospital": "foto-7088488.jpg",
    "woman hand holding smartphone reading message night": "video-6414098.mp4",
    "open kitchen cabinet cups": "foto-34578073.jpg",
    "hands playing acoustic piano close up": "video-10222217.mp4",
    "woman hand on chest sweater close up": "foto-15180844.jpg",
    "hand tuning vintage radio dial": "video-29570736.mp4",
    "sunlight through window curtain dust": "video-35161057.mp4",
    "orchid flower bloom close up dark background": "foto-12701182.jpg",
    "deer standing alert looking forest": "video-37243803.mp4",
    "hands typing on smartphone close up dark": "video-5925287.mp4",
    "cyclist riding through city crosswalk": "video-2836294.mp4",
    "espresso machine steam close up cafe": "video-6769799.mp4",
    "jacket hanging on chair": "foto-36180262.jpg",
    "wet street at night streetlight reflection": "foto-11213185.jpg",
    "rain drops on window glass at night": "video-29992735.mp4",
    "digital alarm clock night dark bedroom": "foto-880989.jpg",
    "survey questionnaire clipboard pen": "foto-33349191.jpg",
    "young sapling growing forest floor": "foto-38120000.jpg",
    "pencil writing notebook close up": "foto-36081044.jpg",
    "person walking alone park autumn from behind": "video-15061867.mp4",
    "smartphone on bed morning sunlight": "foto-16398252.jpg",
}

R = []  # roteiro: lista de ("B", id, ideia, texto, planos) ou ("CARTELA", rotulo, frase)
def B(id_, texto, planos, ideia=False):
    R.append(("B", id_, ideia, " ".join(texto.split()), planos))
def CARTELA(rotulo, frase):
    R.append(("CARTELA", rotulo, frase))

# ───────────────────────── GANCHO (0:00–0:30) ─────────────────────────
B("N01", """Your friend says, "I'm fine." But her voice drops half a note, and her eyes slide to the door.""", [
    ("par", f"{CAFE}, warm pendant lamp over the table, two cups, empty chairs, no people at all, wide composition",
            "Mira sitting at a café table, holding a mug with both hands, looking across at someone off-frame, attentive"),
    ("video", "two women talking at cafe table hands coffee cups", "N01 'Your friend says I'm fine': duas amigas conversando à mesa redonda de um café"),
    ("ia", f"close-up of {AMIGA} at the café table saying something with a polite smile, her eyes sliding sideways toward the door, warm pendant lamp, Mira's shoulder blurred in the foreground", "kb", "lena-close"),
], ideia=True)
B("N02", """Nobody else at the table seems to catch it. You do.""", [
    ("ia", f"{CAFE}: three other friends laughing and talking, blurred and warm, while Mira alone has gone still, eyes fixed on Lena, a subtle tension in her posture", "pan"),
    ("ia", "extreme close-up of Mira's eyes and brows, alert and quiet, warm lamplight on one side of her face, cool slate shadow on the other", "kb", "mira-olhos"),
])
B("N03", """Some call it intuition. Some call it overthinking. It's neither. It's a brain processing deeper, and it sends you the bill later.""", [
    ("ia", "Mira at the café table, two blurred hands of friends pointing at her playfully, one gesture warm and one dismissive, her small uncertain smile", "kb"),
    ("par", "a quiet rainy street at night outside a café window, warm window glow, wet cobblestones, no people at all, wide composition",
            "Mira standing, seen from the side, coat over her cardigan, looking down, thoughtful"),
    ("ia", "Mira walking home alone at night on a wet pavement under a single streetlamp, rain, seen from behind, lots of dark empty space", "chuva", "volta-casa"),
])
# ───────────────────── A NOITE + PROMESSA (0:30–1:20) ─────────────────────
B("N04", """Later that night, the café is gone, but the moment isn't. You replay her voice. The door. Your own answer.""", [
    ("foto", "rain on window at night city lights bokeh", "N04 'Later that night': janela com chuva e luzes da cidade à noite"),
    ("ia", "Mira lying awake in bed at night, eyes open staring at the ceiling, cold blue moonlight from a window, faint phone glow on the pillow", "kb"),
    ("ia", "a soft ghostly watercolor memory floating above Mira in bed: the café table and Lena's face, faded and translucent, dark bedroom", "nevoa"),
])
B("N05", """And a very specific question arrives, right on time. Was it the joke you made about her new flat?""", [
    ("ia", "close-up of Mira in bed, one hand over her mouth, eyes wide in the dark, cold moonlight across her face", "kb", "was-it-me"),
    ("ia", "top-down view of Mira lying awake in bed, crumpled moss-green sheet, dark phone beside the pillow, cold blue window light crossing diagonally", "kb"),
])
B("N06", """This video is about that second at the table, and that night after it. Where it comes from. Eight things a sensitive person tends to notice before anyone else. What each one costs. And three small habits that make the bill smaller.""", [
    ("lugar", f"{CAFE} seen empty at night through the rainy window, chairs pushed in, the pendant lamp still on, no people at all", "chuva"),
    ("ia", "Mira sitting by her window at dawn with a mug, wrapped in a blanket, calm and tired, soft muted dawn light, mist outside", "kb+part"),
    ("ia", "close-up of Mira's hands wrapped around a warm mug at dawn, the mustard cardigan sleeves over her knuckles, soft light", "kb"),
    ("ia", "an open notebook on a wooden desk with eight small pencil sketches of everyday things: a cup, a phone, an ear, a door, a window, a coat, a chair, a lamp; warm desk lamp, dark room", "kb"),
    ("ia", "Mira writing in that notebook at her desk at night, warm desk lamp, shoulders relaxed, a cup of tea beside her", "kb+luz"),
], ideia=True)
B("N07", """One thing first. None of this is a diagnosis. It's a description of a temperament, a way some nervous systems are built. If parts of it sound like you, keep what fits and leave the rest.""", [
    ("ia", "Mira and a kind older woman sitting on a park bench in autumn, talking calmly, seen from a distance, soft overcast light", "kb"),
    ("lugar", "a quiet autumn park path with fallen leaves and an empty bench, soft overcast light, no people at all", "pan"),
    ("ia", "Mira walking along the autumn park path, hands in her cardigan pockets, a small relieved smile, seen from the side", "kb"),
])
# ───────────────────────── ORIGEM (1:20–2:50) ─────────────────────────
B("N08", """In the nineteen-nineties, a psychologist named Elaine Aron began interviewing people who described themselves as easily overwhelmed, deeply moved, and quick to notice small things.""", [
    ("ia", "a 1990s psychology office with a cassette tape recorder on a desk, an interviewer (a woman with curly grey-brown hair, back to us) listening to Mira, who is talking with her hands, warm lamp, books", "kb"),
    ("lugar", "close-up of a 1990s cassette recorder and a handwritten notebook of interview notes on a wooden desk, warm lamp, no people", "kb+luz"),
], ideia=True)
B("N09", """In nineteen ninety-seven, she and her husband, Arthur Aron, published a set of studies and a twenty-seven item questionnaire. They called the trait sensory processing sensitivity. Most people just say highly sensitive.""", [
    ("foto", "filling out questionnaire paper checkbox pen", "N09 'twenty-seven item questionnaire': mão preenchendo questionário de papel"),
    ("lugar", "a stack of old academic journals and printed papers on a library table, warm reading lamp, dust in the light, no people", "kb+part"),
    ("ia", "Mira reading an old printed questionnaire at a library table, pen in hand, a small surprised recognition on her face, warm lamp", "kb"),
])
B("N10", """It isn't the same thing as being shy, or introverted, or anxious. It overlaps with those, partly. But it stands on its own.""", [
    ("ia", "three translucent watercolor circles overlapping on dark paper, each tinted slate, moss and umber, with a small figure of Mira standing in the area where only her own circle is", "kb"),
    ("ia", "Mira at a busy party, not shy or hiding, talking warmly with one person in a quieter corner, the crowd blurred behind", "pan"),
])
B("N11", """How common is it? Aron's first estimate was about fifteen to twenty percent of people. Later studies, in British teenagers and American adults, found a high-sensitivity group of roughly a fifth to a third.""", [
    ("video", "crowd of people walking city street slow motion", "N11 'Later studies… thousands of people': multidão andando (amostras grandes)"),
    ("lugar", "a long row of small ink figures of people on cream paper, most drawn in grey, about one in four or five washed in soft ochre, simple and elegant, dark background vignette", "pan"),
    ("ia", "Mira on a crowded train platform at dusk, one face among many, quietly noticing a child's balloon drifting away while everyone else looks at their phones", "kb"),
])
B("N12", """The researchers describe it as a continuum, like height. Most people sit in the middle. Some sit at each end. So this isn't rare, and it isn't a flaw that needs fixing.""", [
    ("lugar", "a gentle watercolor bell-shaped hill landscape at dawn, mist in the valley, small trees on both slopes, soft muted light, no people", "nevoa"),
    ("ia", "Mira standing on a hillside at dawn looking out over the misty valley, calm, wind in her hair, seen from behind at a distance", "kb"),
])
B("N13", """Aron later summed the trait up in four parts, with the letters D, O, E, S. Depth of processing. Being easily overstimulated. Emotional responsiveness and empathy. And sensitivity to subtle things.""", [
    ("ia", "four small watercolor vignettes arranged on a dark desk like postcards: Mira thinking deeply with a book, Mira covering her ears in a loud street, Mira comforting a crying friend, Mira noticing a tiny flower in a crack of pavement", "kb"),
    ("ia", "Mira crouching on a city sidewalk looking closely at a tiny flower growing from a crack, morning light", "kb+part"),
], ideia=True)
B("N14", """The eight things in this video come in pairs, two for each letter. And every one of them goes back to that table, and that "I'm fine." """, [
    ("ia", f"{CAFE} seen from outside through the rainy window, Mira and Lena small inside under the warm lamp, the street dark", "chuva"),
])

# ───────────────────────── THING 1 · S ─────────────────────────
CARTELA("THING 1", "The half note")
B("N15", """The first thing is the one from the table. A small change in a voice. Not the words. The music under them.""", [
    ("par", f"{CAFE}, close on the table with two cups and a small vase, warm pendant lamp, no people at all",
            "Mira from the chest up, head slightly tilted, listening closely, holding a mug"),
    ("ia", "abstract watercolor of a thin wavering line of sound, like a melody, drifting from Lena's lips across the dark café air, one note dipping lower in ochre", "kb"),
], ideia=True)
B("N16", """Her "I'm fine" came out half a note lower than usual. And you know her usual. You've heard it a hundred times, and somewhere, without meaning to, you stored it.""", [
    ("ia", "a warm memory montage in soft watercolor: Lena laughing on a beach, Lena singing in a car, Lena waving at a party, arranged like faded photographs on a dark wall", "pan"),
    ("ia", "Mira at the café table looking at Lena with gentle concern, Lena looking down into her cup, warm lamp between them", "kb+luz"),
])
B("N16b", """It isn't only friends. Your mother says "hi, sweetheart" on the phone, one beat slower than usual, and you're already asking what happened. A colleague says "sure, no problem," and you hear the problem.""", [
    ("ia", "One single scene, exactly one Mira, no panels, no split frame. Mira standing at the counter in her kitchen in the evening, medium shot from the waist up at eye level, holding her phone to her ear with her right hand while her left hand holds the handle of a kettle resting on the counter, pausing mid-motion with a small worried frown, a warm evening lamp, dark window behind. Anatomy is critical: Mira has exactly two arms and two hands; one hand holds the phone to her ear, the other hand holds the kettle; no third arm, no extra hand, no arm hanging at her side or in a pocket.", "kb"),
    ("ia", "an office: a colleague in a grey cardigan at his desk saying something with a tight polite smile, Mira at the next desk noticing, flat office light", "kb"),
])
B("N17", """That's the S in Aron's model, sensitivity to subtleties. In a brain-scan study from twenty eleven, Jadwiga Jagiellowicz and colleagues showed people pairs of photos. Some changed in a small way. Some in an obvious way.""", [
    ("foto", "MRI scanner room hospital", "N17 'a brain-scan study': sala de ressonância magnética, sem pessoa"),
    ("lugar", "two nearly identical watercolor landscape photographs side by side on a dark table, in the second one a single small tree is missing, warm lamp", "kb"),
])
B("N18", """The more sensitive people showed more activity in areas for detailed visual processing when the change was subtle. And here's the part that usually gets left out. They weren't faster. They took longer, and they weren't more accurate.""", [
    ("ia", "Mira leaning close over two printed photographs on a table, comparing them slowly with a fingertip, patient focus, warm desk lamp", "kb", "compara"),
    ("lugar", "an old wooden desk with an hourglass slowly running and two photographs beside it, warm lamp, dark room, no people", "kb+part"),
])
B("N19", """They looked more carefully. That's the honest version. Not a sixth sense. A second look.""", [
    ("ia", "Mira at the café, glancing back over her shoulder at Lena for a second time as she reaches for her coat, warm lamp, rain on the window", "aquarela"),
])
B("N19b", """To be clear, nobody has shown that sensitive people literally hear pitch better. The research points to something broader. More processing of small differences, and more time spent on them. A half note in a voice is just one place it shows up.""", [
    ("lugar", "a brass tuning fork resting on dark wood beside an old piano key, warm lamplight, fine dust in the air, no people", "kb+part"),
    ("ia", "Mira at the café table with her eyes half closed, listening, warm lamp on one side of her face, rain on the window behind", "kb"),
])
B("N20", """The cost: once you've heard the half note, you can't unhear it. The conversation keeps going, but part of you stays with that one word.""", [
    ("ia", "the café table with friends talking in a warm blur, while Mira sits slightly apart, her gaze resting on her untouched cup, a faint sound-wave of the word drifting in the air", "kb"),
    ("reuso", "mira-olhos", "kb"),
])

# ───────────────────────── THING 2 · S ─────────────────────────
CARTELA("THING 2", "A pattern you know by heart")
B("N21", """The second thing is a change in a pattern you know by heart. The friend who always sends you long, rambling voice notes suddenly starts writing short texts.""", [
    ("video", "woman hand holding smartphone reading message night", "N21 'starts writing short texts': mão segurando celular lendo mensagem (tela ilegível)"),
    ("ia", "close-up of Mira's face lit by her phone screen in a dark room, a small frown, thumb hovering", "kb"),
], ideia=True)

B("N22b", """The cup at your mother's house is in a different cupboard, and you see it before you've even opened the door.""", [
    ("foto", "open kitchen cabinet cups", "N22b 'The cup… in a different cupboard': mão pegando caneca no armário"),
])
B("N23", """Most people register these as nothing. A sensitive person registers them as different. Not necessarily bad. Just different. And different asks a question.""", [
    ("ia", "Mira standing in her mother's warm kitchen, holding a cup, looking at the open cupboard with a puzzled little pause, afternoon light", "kb"),
    ("lugar", "a single ochre watercolor question mark drifting like smoke above a dark table with a cup and a phone, quiet and minimal, no people", "nevoa"),
])
B("N24", """It works like a baseline. You know how things usually are, so the small departures stand out, the way one wrong note stands out in a song you love.""", [
    ("video", "hands playing acoustic piano close up", "N24 'one wrong note… in a song you love': teclas de piano tocando"),
    ("ia", "Mira sitting on the floor with headphones, eyes closed, listening to a song, then one eyebrow slightly raised, warm lamp, dark room", "kb"),
])
B("N24b", """And it isn't always about problems. The same baseline notices the plant that needs water before it droops. The friend's new haircut nobody mentioned. The neighbor's lights, still off on a weekday morning.""", [
    ("ia", "Mira touching a slightly dry leaf of a houseplant on her windowsill, morning light, gentle attention", "kb+part"),
    ("ia", "Mira on an apartment stairwell in the morning with her bag, pausing to glance at a neighbor's closed dark door, cool light", "kb"),
])
B("N25", """The cost is that the question doesn't close by itself. That short text sits in your phone all afternoon. Four words, where there used to be four minutes of her voice.""", [
    ("ia", "Mira at her desk at work in the afternoon, her phone face-up beside the keyboard, glancing at it again instead of working, flat office light", "kb"),
    ("ia", "a single tiny phone resting on one pan of an old brass balance scale, weighing it down heavily, dark background, warm rim light", "kb"),
])
# ───────────────────────── THING 3 · E ─────────────────────────
B("N25b", """Sometimes you even ask. "Everything okay?" And you get, "What? Of course!" Here's the strange part. You can both be telling the truth. She meant nothing by it. You noticed something real. Those two things sit side by side more often than you'd think.""", [
    ("ia", "Mira on her sofa reading a reply on her phone, a small exhale, half relieved and half unconvinced, warm lamp", "kb"),
    ("lugar", "two coffee cups side by side on a wooden table in soft afternoon light, one full, one half empty, no people", "kb+luz"),
])
CARTELA("THING 3", "It lands in your body first")
B("N26", """The third thing isn't something you see. It's something you feel, before you can explain it. At the table, before you had words for the half note, your chest had already tightened a little.""", [
    ("par", f"{CAFE}, the table seen at eye level, two cups, warm pendant lamp, no people at all",
            "Mira from the waist up, one hand resting lightly on her chest, eyes on someone off-frame, worried"),
    ("foto", "woman hand on chest sweater close up", "N26 'your chest had already tightened': mão no peito sobre suéter (sem rosto)"),
], ideia=True)
B("N26b", """It happens with strangers, too. A cashier says "next, please" in a perfectly polite voice, and your stomach drops a little before you've worked out why. Then you notice her eyes are red.""", [
    ("ia", "Mira at a small supermarket checkout in the evening, placing a few groceries on the belt, pausing with a faint frown as she looks at the young cashier (curly auburn hair in a bun, green uniform), flat warm shop light", "kb"),
    ("ia", "close-up of the young cashier (curly auburn hair in a bun, green uniform) scanning an item with a polite smile, her eyes faintly red-rimmed, Mira's blurred mustard sleeve in the foreground", "kb"),
])
B("N27", """This is the E, emotional responsiveness and empathy. In twenty fourteen, Bianca Acevedo and colleagues scanned eighteen young adults, newlyweds and engaged couples, while they looked at photos of faces. Their partner's, and strangers'. Smiling, or sad.""", [
    ("ia", "a young couple in a calm research lab, the man in a grey sweater lying on the MRI bed, Mira-like researcher absent; soft dim slate light, the woman partner smiling at him from the doorway", "kb"),
    ("lugar", "a grid of small watercolor portrait photographs of different adult faces pinned on a dark board, some smiling, some sad, warm lamp", "pan"),
])
B("N28", """Higher sensitivity was associated with more activity in regions linked to awareness, empathy, and getting ready to respond, including the insula. It was a small study, and the authors said so. But it fits what many sensitive people describe.""", [
    ("lugar", "an elegant ink and watercolor anatomical drawing of a human brain in side view on cream paper, one inner region softly glowing ochre, dark vignette", "kb+luz"),
    ("ia", "Mira listening to a friend tell a sad story on a sofa, Mira's own eyes glistening slightly, warm lamp, cozy dim living room", "kb"),
])
B("N28b", """It can feel like a radio picking up a station you never tuned to. Someone's tension comes in, faint but clear, while you're busy talking about something else.""", [
    ("video", "hand tuning vintage radio dial", "N28b 'a radio picking up a station you never tuned to': mão sintonizando rádio antigo"),
    ("ia", f"Mira at the café talking with friends, while faint translucent grey watercolor ripples drift from {AMIGA} toward Mira", "kb"),
])
B("N29", """You don't just notice that she's sad. Some of it lands in you. The cost: you leave the café carrying a little of her evening on top of your own.""", [
    ("ia", "Mira leaving the café at night, pulling on her coat, a faint translucent grey watercolor cloud resting on her shoulders, warm doorway light behind her", "aquarela"),
    ("ia", "Mira on the night bus home, head against the window, rain streaks, city lights blurred, tired", "chuva"),
])

# ───────────────────────── THING 4 · E ─────────────────────────
B("N29b", """And notice what empathy does not give you. It tells you that something is there. It doesn't tell you what it's about. You can feel her heaviness and still have no idea where it comes from. Hold on to that, too.""", [
    ("ia", f"{AMIGA} walking away under an umbrella in the rain at night, Mira watching her go from the café doorway, warm light behind Mira", "chuva"),
    ("reuso", "mira-olhos", "kb"),
])
CARTELA("THING 4", "Joy lands just as hard")
B("N30", """The fourth thing surprises people. It isn't only the hard feelings. In that same study, the responses showed up for the happy faces too, the partner's and the strangers'.""", [
    ("ia", "Mira laughing freely with Lena at a sunny outdoor café table, Lena's face bright, both genuinely happy, soft warm daylight", "kb"),
    ("lugar", "the grid of watercolor portrait photographs on the dark board, now the smiling ones softly lit with warm light", "kb"),
], ideia=True)
B("N31", """So when someone you love really laughs, it hits you just as deeply. A song in a shop. A stranger being kind to someone. Light through a window, at exactly the right angle.""", [
    ("ia", "Mira stopping in a small record shop with her eyes closed as a song plays, a hand over her heart, a small smile, warm light", "kb"),
    ("ia", "on a city bus, a stranger offering their seat to an old woman, seen from Mira's seat, Mira watching with soft eyes", "pan"),
    ("video", "sunlight through window curtain dust", "N31 'Light through a window, at exactly the right angle': luz pela janela com poeira"),
])
B("N31b", """In a study from twenty eighteen, Francesca Lionetti and colleagues sorted about nine hundred adults into low, medium and high sensitivity. The high group was around thirty percent. And in a separate sample, that group reacted more strongly when researchers tried to lift their mood.""", [
    ("lugar", "elegant watercolor of three flowers on dark paper side by side: a dandelion, a tulip and an orchid, soft lamplight, no people", "kb"),
    ("ia", "Mira in a dark cinema, her face lit by the screen, smiling with tears in her eyes, people blurred around her", "kb"),
])
B("N31c", """They gave the three groups flower names. Dandelions, who grow almost anywhere. Tulips, in the middle. And orchids, who wilt in poor conditions and bloom remarkably in good ones.""", [
    ("foto", "orchid flower bloom close up dark background", "N31c 'orchids… bloom remarkably in good ones': orquídea florida"),
])
B("N32", """Psychologists call this differential susceptibility. Jay Belsky and Michael Pluess, two thousand nine. Some people are more affected by their surroundings, in both directions.""", [
    ("lugar", "two small potted plants side by side on a windowsill, one wilting in a dark cold corner, one flourishing in warm sunlight, watercolor, no people", "kb"),
    ("ia", "Mira gently watering the flourishing plant on her windowsill in morning light, the wilted one beside it", "kb+part"),
])
B("N33", """The theory suggests a harsh environment hurts them more, and a supportive one helps them more than it helps others. So the trait isn't a wound. It's a volume knob. It turns up the bad, and the good.""", [
    ("lugar", "close-up of a vintage radio's volume knob in warm lamplight, brass and wood, dark background, no people", "kb+luz", "knob"),
    ("ia", "Mira in a crowded harsh office under flat fluorescent light looking drained, beside a second panel of Mira in a quiet warm room reading happily", "kb"),
])
B("N33b", """It also means you don't have to fix the trait itself. You can work on the settings around it. Who you spend time with. How loud your days are. How much recovery you build in.""", [
    ("ia", "Mira lowering the brightness of a desk lamp in a calm, tidy home office in the evening, a plant and a cup of tea, relaxed", "kb+luz"),
    ("lugar", "a quiet, softly lit reading corner with an armchair, a blanket, a plant and a closed window with evening light, calm, no people", "kb+part"),
])
B("N34", """The cost is quieter here. Even good intensity is still intensity. A wonderful day can leave you as tired as a hard one.""", [
    ("ia", "Mira coming home after a happy wedding party, still in a nice dress with her cardigan over it, sitting on the edge of her bed with her shoes off, smiling but exhausted, dim lamp", "kb"),
])

# ───────────────────────── THING 5 · D ─────────────────────────
B("N34b", """That's why a perfect holiday can end with you wanting one quiet evening alone. Nothing went wrong. Your system simply took in a lot of good.""", [
    ("ia", "Mira curled up alone on a sofa with a blanket and a book on a quiet evening, a suitcase still half unpacked by the door, a warm lamp", "kb+luz"),
])
CARTELA("THING 5", "You connect the dots")
B("N35", """The fifth thing is the D, depth of processing. You don't just notice the half note. You connect it. Her eyes went to the door. Last week, she mentioned her landlord.""", [
    ("par", f"{CAFE}, the café door with a small window and a bell, rain outside, no people at all",
            "Mira seated, chin resting on her hand, thinking, eyes narrowed slightly"),
    ("ia", "a memory in faded watercolor: Lena on a park bench a week earlier, frowning at a letter, Mira beside her", "nevoa"),
], ideia=True)
B("N36", """She checked her phone twice. She ordered tea, when she always orders coffee. None of these clues means much alone. Tea instead of coffee is just tea. But your mind doesn't keep them alone. It files them together, the way you'd sort puzzle pieces by color.""", [
    ("ia", f"close-up of {AMIGA} turning her phone face-down on the café table, tense fingers", "kb"),
    ("video", "steam rising from cup of tea close up", "N36 'She ordered tea': caneca de chá com vapor subindo"),
    ("lugar", "scattered puzzle pieces on a dark wooden table being sorted into small piles by color under a warm lamp, no people", "kb"),
])
B("N37", """In a few seconds, a sensitive mind lays these side by side, and starts to build a picture.""", [
    ("lugar", "four small sketches laid side by side on a dark table like evidence cards, connected by thin ochre threads: a door, a letter, a phone, a cup of tea, warm lamp, no people", "kb", "pistas"),
])
B("N37b", """This is often useful. It's why you're the one who brings tissues before anyone starts crying, who remembers which topic to avoid at dinner, who calls a friend before she asks.""", [
    ("ia", "Mira quietly sliding a small pack of tissues across a table toward a friend whose eyes are just starting to well up, warm lamp", "kb"),
    ("ia", "Mira walking on a city street at dusk with her phone to her ear, a caring expression, shop lights behind her", "kb"),
])
B("N38", """This may be the oldest part of the trait. Researchers have described something like it in over a hundred species. A minority that pauses and checks before acting, while the rest move on.""", [
    ("video", "deer standing alert looking forest", "N38 'a minority that pauses and checks': cervo parado, atento, na floresta"),
    ("lugar", "a watercolor of a small flock of birds feeding in a field at dusk, all heads down except one bird standing tall and watching, no people", "kb"),
])
B("N39", """One evolutionary model, by Max Wolf and colleagues in two thousand eight, suggests why both kinds last. Checking pays off when few others do it. If everyone checked, it would stop paying.""", [
    ("lugar", "a watercolor of a herd of zebras crossing a river, most rushing forward, one standing still at the bank looking upstream, soft dusty light", "pan"),
])
B("N39b", """In other words, the world seems to need a few people who look twice. The catch is that looking twice costs energy, every single time.""", [
    ("lugar", "a lighthouse on a dark rocky coast at dusk, its warm beam sweeping over a calm grey sea, watercolor, no people", "kb"),
])
B("N40", """The cost: a picture built from four small clues can be a good guess, or a wrong one. And your mind keeps building it either way. Hold on to that. It comes back.""", [
    ("ia", "Mira at home at night pinning small sketches to a corkboard with ochre string, building a web of connections, warm lamp, slight unease", "kb+luz"),
    ("reuso", "pistas", "pan"),
])

# ───────────────────────── THING 6 · D ─────────────────────────
CARTELA("THING 6", "You see the consequences first")
B("N41", """The sixth thing: you notice the consequences before you've chosen anything. Do you ask her now, in front of everyone? Text her later? Or say nothing, and just stay a little longer?""", [
    ("ia", "Mira at the café table with three faint translucent versions of herself around her: one leaning toward Lena to speak, one holding a phone, one simply sitting closer; warm lamp", "kb"),
    ("ia", "Mira's hand hovering near Lena's hand on the café table, not quite touching, warm lamp, two cups", "kb"),
], ideia=True)
B("N42", """You see each option, and how each one might land. So you type three versions of "are you okay?" and delete two.""", [
    ("video", "hands typing on smartphone close up dark", "N42 'you type three versions… and delete two': mãos digitando no celular"),
    ("ia", "Mira on her sofa at night, thumb over her phone, two crumpled paper notes on the cushion beside her, lamp", "kb"),
])
B("N42b", """Each draft gets checked against her, against the moment, against what you know about her week. Too much? Too little? By the time you're done, the moment has often passed.""", [
    ("ia", "Mira at her kitchen table late at night with her phone and a cold cup of tea, deleting a message, the clock on the wall past midnight", "kb"),
])
B("N43", """Remember the photo study? The more sensitive people took longer to judge the change. Aron describes the same thing more broadly. Depth takes time.""", [
    ("reuso", "compara", "kb"),
])
B("N44", """It's the person at the crossing who waits one extra second, and sees the cyclist coming. And it's also the person who takes forever to choose a reply.""", [
    ("video", "cyclist riding through city crosswalk", "N44 'sees the cyclist coming': ciclista passando na faixa da cidade"),
    ("ia", "Mira at a pedestrian crossing, pausing at the curb for one extra second while a cyclist rushes past in front of her, other pedestrians looking at their phones, overcast city light", "kb"),
])
B("N44b", """It shows up in small, kind ways too. You think about how a joke might land on the quietest person at the table. You see the waiter is overwhelmed, and you wait before waving. You weigh people who aren't even in the conversation.""", [
    ("ia", "the café table: friends laughing at a joke while Mira glances with concern at a quiet young man at the end of the table, warm lamp", "kb"),
    ("ia", "a busy waiter rushing past with a full tray, Mira at her table lowering her half-raised hand, patient, café at night", "pan"),
])
B("N45", """The cost: by the time your careful reply is ready, the table has moved on to someone's holiday photos. And from the outside, it looks like you had nothing to say.""", [
    ("ia", f"the café table at night, the friends leaning in laughing over a phone full of beach photos, while Mira holds her own phone with an unsent message, her mouth half open to speak, warm lamp", "kb"),
])

# ───────────────────────── THING 7 · O ─────────────────────────
B("N45b", """And all that weighing adds up. By evening, even small choices, what to eat, which show to watch, can feel strangely heavy. It isn't laziness. You've been choosing carefully all day.""", [
    ("ia", "Mira standing motionless in front of her open fridge late at night, its cold light on her tired face, dark kitchen", "kb"),
])
CARTELA("THING 7", "Everything else in the room")
B("N46", """The seventh thing is everything else. While you were reading your friend, you were also hearing the milk steamer hiss, a phone buzzing on the next table, the cold air every time the door opened, and the table that rocked whenever someone leaned on it.""", [
    ("video", "espresso machine steam close up cafe", "N46 'the milk steamer hiss': bico de vapor da máquina de café soltando vapor"),
    ("ia", f"wide view of {CAFE} now crowded and noisy, a barista steaming milk, a phone buzzing on a nearby table, the door open letting in cold air, Mira small in the middle of it", "pan", "cafe-cheio"),
    ("lugar", "close-up of a smartphone vibrating face-down on a wooden café table next to a cup, tiny ripples in the coffee, no people", "kb"),
], ideia=True)
B("N47", """This is the O. Aron called it being easily overaroused. A sensitive nervous system takes in more, and all of it goes into the same tank. The important, and the trivial.""", [
    ("lugar", "a glass water jar on a dark table being slowly filled by many thin streams of watercolor ink from above, ochre, slate and moss swirling together, no people", "kb"),
    ("ia", "Mira at the noisy café table with her shoulders slightly raised, still smiling politely, eyes a little glassy, fluorescent light", "kb", "mira-tanque"),
])
B("N47b", """Outside the café, it's the same story. The hum of a fridge nobody else seems to hear. A new wool sweater you can't stop feeling. A supermarket at six p.m., with every aisle playing something different. None of it is a big deal on its own. It's the sum.""", [
    ("ia", "Mira in her dark kitchen at night, pausing with her head tilted toward the humming fridge, the rest of the flat silent, cold fridge-door glow", "kb"),
    ("ia", "Mira in a bright busy supermarket aisle at evening rush, a basket on her arm, shoulders slightly raised, overhead speakers and promo signs everywhere", "pan"),
])
B("N48", """To be fair, this part has been studied less directly than the others. A large review in twenty nineteen said exactly that. But ask almost any sensitive person, and they'll describe the tank.""", [
    ("lugar", "an open scientific journal on a library desk next to reading glasses, warm lamp, dust in the light, no people", "kb+part"),
    ("ia", "Mira on a sofa with a friend, describing something with her hands shaped like a full container, the friend nodding knowingly, warm lamp", "kb"),
])
B("N48b", """Here's something worth knowing. Being full is not the same as being fragile. A cup that overflows isn't broken. It's just been filled faster than it can be emptied.""", [
    ("lugar", "a porcelain teacup overflowing onto its saucer under a warm lamp, tea spilling gently, dark table, no people", "kb+luz"),
])
B("N49", """The cost: by the time you say goodbye, the tank is fuller than anyone at the table would guess.""", [
    ("reuso", "cafe-cheio", "kb"),
])

# ───────────────────────── THING 8 · O ─────────────────────────
CARTELA("THING 8", "Your own limit")
B("N50", """The eighth thing is the last one you notice, and often too late. Your own limit. Near the end of the evening, the voices start to blur. You stop following the jokes. You want your coat.""", [
    ("par", f"{CAFE}, late evening, chairs half empty, a coat hanging on the back of a chair, warm lamp, no people at all",
            "Mira seated, looking down, slightly withdrawn, fingers on the edge of the table"),
    ("ia", "the café friends seen from Mira's point of view, their faces softly melting into blurred watercolor, the laughter shapes smudged", "nevoa"),
    ("foto", "jacket hanging on chair", "N50 'You want your coat': casaco e cachecol pendurados, luz baixa"),
], ideia=True)
B("N51", """This isn't rudeness, and it isn't not caring. It's a full tank, asking to be emptied.""", [
    ("reuso", "mira-tanque", "kb"),
])
B("N51b", """It helps to learn your early signs. Reading the same line of a menu three times. Getting short with the person you love most. Suddenly craving a dark, quiet room. Those aren't character flaws. They're a fuel gauge.""", [
    ("ia", "Mira at the café staring at a menu with unfocused eyes, the words blurring, warm lamp", "kb"),
    ("ia", "Mira at home answering her partner (a man with short dark hair and a grey sweater) a little sharply, then pressing her lips together with regret, dim evening light", "kb"),
])
B("N52", """Many sensitive people learn to read everyone in the room except themselves. They catch a friend's half note in a second, and miss their own for an hour.""", [
    ("ia", "Mira looking at her own reflection in the dark café window, the reflection looks far more tired than she seems to realize, rain on the glass", "chuva"),
])
B("N52b", """Part of the reason is attention. All evening it pointed outward, at her voice, the room, the noise. There wasn't much left to point back at you.""", [
    ("ia", "Mira at the café, a soft beam of warm light flowing from her eyes outward toward her friends and the room, while she herself sits in shadow", "kb"),
])
B("N53", """The cost: you leave early. And then, on the walk home, you feel guilty for leaving. Which is exactly when the bill arrives.""", [
    ("foto", "wet street at night streetlight reflection", "N53 'on the walk home': rua molhada à noite com reflexo do poste"),
    ("reuso", "volta-casa", "chuva"),
])

# ───────────────────────── A CONTA (~2/3) ─────────────────────────
CARTELA("THE BILL", "It usually comes at night")
B("N54", """So let's talk about the bill. It usually comes at night, when the room is quiet and there's finally space for everything you took in.""", [
    ("video", "rain drops on window glass at night", "N54 'It usually comes at night': gotas de chuva no vidro à noite"),
    ("par", "a dark bedroom at night, an unmade bed, a window with rain and blurred city lights, a faint phone glow on the nightstand, no people at all",
            "Mira sitting up in bed hugging her knees, staring ahead, sleepless"),
], ideia=True)
B("N55", """First, the replay. Her voice. The door. Your answer. You run the scene again and again, looking for the moment it went wrong. Sometimes nothing went wrong. The replay runs anyway.""", [
    ("ia", "Mira lying in bed at night, above her a strip of three translucent watercolor frames like film stills replaying the café: Lena's smile, the door, Mira's own face", "nevoa"),
    ("reuso", "lena-close", "kb"),
])
B("N56", """Second, the rehearsal. You start writing tomorrow's conversation in your head. What you'll say. What she might say. How to ask without making it worse.""", [
    ("ia", "Mira in the shower, forehead against the tiles, eyes closed, lips moving silently as if rehearsing, steam, cold blue light (shoulders up, tasteful, fully modest framing)", "kb"),
])
B("N56b", """The rehearsal feels like preparation, and sometimes it is. But past a certain point, you're not preparing anymore. You're living the same conversation four times, and none of them have happened yet.""", [
    ("ia", "Mira at the bathroom mirror at night, quietly talking to her own reflection, cold light, toothbrush in hand", "kb"),
])
B("N57", """Third, the question. The one from the bed. Was it the joke about her flat? This is where the trait plays its quietest trick. Remember the photo study. The sensitive brains looked longer. They didn't get it right more often.""", [
    ("reuso", "was-it-me", "kb"),
    ("ia", "close-up of Mira in the dark, cold moonlight, a single tear on her cheek, looking up at the ceiling", "kb"),
])
B("N58", """Your mind does the same thing at night. It spends far more time on the moment. But more time doesn't buy more certainty about what it meant. It just buys more versions.""", [
    ("ia", "Mira lying awake in bed, above her several small translucent watercolor versions of the same café table floating in the dark, each slightly different", "aquarela"),
    ("lugar", "a dark puzzle on a table with one missing piece, the gap softly lit, warm lamp, no people", "kb"),
])
B("N58b", """Maybe it was the joke. Maybe her landlord. Maybe her mother. By one in the morning, you have five versions, and the one where you're the cause isn't the likeliest. It's just the loudest.""", [
    ("ia", f"{AMIGA} alone in her own apartment at night, sitting at her kitchen table with a pile of letters and her phone, tired, lost in her own thoughts", "kb"),
    ("foto", "digital alarm clock night dark bedroom", "N58b 'By one in the morning': relógio digital marcando 1:00 no escuro"),
])
B("N59", """Fourth, the carrying. Look at what you actually did that evening. You stayed an extra hour. You paid for her tea without a word. And at home, you sent her three funny videos, just to lift the mood a little.""", [
    ("ia", "Mira at the café counter discreetly paying for two drinks while Lena is away from the table, warm lamp", "kb"),
    ("ia", "Mira on her sofa at night sending a funny video on her phone, a tired hopeful half-smile, then glancing at the clock", "kb"),
])
B("N60", """It looks like kindness. Often it is. But nobody asked for any of it, and none of it made the question at night any quieter.""", [
    ("ia", "Mira alone in a kitchen late at night washing two cups, one lamp on, her phone face-up on the counter with no reply", "kb+luz"),
])
B("N60b", """And remember the tank. A tank that's already full doesn't get emptier by taking on someone else's evening.""", [
    ("ia", "Mira holding her umbrella over a friend in the rain while she herself gets wet, night street, single streetlamp", "chuva"),
])
B("N61", """There's a cost on the outside, too. Last month you mentioned the cup in the wrong cupboard, and it turned into a family joke. Now your brother calls you "the detective." """, [
    ("ia", "a warm family dinner table, Mira's brother (curly brown hair, striped shirt) holding up a cup like evidence and laughing, the parents laughing, Mira smiling a little stiffly", "kb"),
])
B("N62", """It's affectionate, mostly. But after a few of those, you start keeping things to yourself.""", [
    ("ia", "Mira alone by a dark window at night, her reflection beside her, a cold cup of tea", "chuva"),
])
B("N62b", """Some people end up keeping a private list of everything they noticed and never mentioned. It's a heavy notebook to carry, and nobody else even knows it exists.""", [
    ("lugar", "a thick worn leather notebook tied with string on a dark nightstand, a pencil beside it, cold moonlight, no people", "kb+luz"),
])
B("N63", """Here's the honest part about the science, too. Most of this research uses questionnaires, and the brain studies are small. A twenty nineteen review led by Corina Greven called the field promising, but young.""", [
    ("foto", "survey questionnaire clipboard pen", "N63 'Most of this research uses questionnaires': prancheta com questionário e caneta"),
    ("foto", "young sapling growing forest floor", "N63 'promising, but young': muda jovem nascendo no chão da floresta"),
])
B("N64", """So don't take any of this as the final word on who you are. Take the volume knob instead. A harsh setting can make the bill much bigger. A kind one can make it smaller. Some of the bill is negotiable.""", [
    ("ia", "Mira at her window in the morning with a mug, looking out calmly, soft light, a fresh notebook on the sill", "kb"),
    ("reuso", "knob", "kb+luz"),
])
# ───────────────────────── 3 HÁBITOS ─────────────────────────
CARTELA("THREE SMALL HABITS", "Nothing clinical")
B("N65", """So here are three small habits. Nothing clinical. Just things a lot of sensitive people find useful.""", [
    ("par", "a calm small kitchen in soft morning light, a kettle, a plant on the windowsill, no people at all",
            "Mira standing with a mug of tea, relaxed, a small calm smile"),
], ideia=True)
B("N67", """One. Count the clues, then count the stories. Write them down if it helps. The half note. The door. The phone, checked twice. Tea instead of coffee. Four clues.""", [
    ("foto", "pencil writing notebook close up", "N67 'Write them down if it helps': lápis escrevendo no caderno"),
    ("ia", "close-up of a notebook page with four tiny pencil sketches in a row: a musical note, a door, a phone, a teacup, warm morning light", "kb"),
])
B("N67b", """Now count the stories you built from them at one in the morning. The joke. The landlord. Her mother. Her job. A bad day. Five stories from four clues. When the stories outnumber the clues, you don't know yet. And not knowing yet is allowed.""", [
    ("reuso", "lena-close", "kb"),
    ("ia", "close-up of the same notebook page, now with four sketches on top and five small question marks underneath, Mira's hand resting the pencil down, calm, warm lamp", "kb"),
])
B("N68", """Two. If you want to check in, start from a clue, not a story. Something you actually saw. "You ordered tea tonight. That's new." Then stop, and let her fill the space.""", [
    ("ia", f"Mira and {AMIGA} at the café table, Mira nodding toward Lena's cup of tea with a light, curious smile, warm pendant lamp", "kb"),
    ("ia", "close-up of a cup of tea on the café table between two pairs of hands, warm lamp, rain on the window behind", "kb"),
], ideia=True)
B("N69", """No accusation. No theory. Just a door left open. She might walk through it. She might just laugh and say she's cutting down on caffeine. Either way, you've traded five stories for one real answer.""", [
    ("lugar", "a front door left slightly ajar, warm light spilling through the gap into a dark hallway, no people", "kb+luz"),
    ("ia", f"Mira and {AMIGA} at the café table, Lena laughing a little, a small real smile, Mira smiling back, warm lamp", "kb"),
])
B("N70", """Three. Plan the decompression before you need it. After something intense, a dinner, a meeting, a family visit, give yourself twenty quiet minutes with less input.""", [
    ("ia", "Mira closing her front door behind her after an evening out, leaning back against it with her eyes closed, a dim warm hallway lamp", "kb+luz"),
], ideia=True)
B("N71", """A walk. A shower. A dark room. And don't judge the day until after. A tired tank writes harsh reviews. The point isn't to feel less. It's to give your system time to finish processing, before it reviews you.""", [
    ("video", "person walking alone park autumn from behind", "N71 'A walk': pessoa caminhando sozinha no parque de costas"),
    ("ia", "Mira lying on her bed in a dark room with the lights off, headphones on, eyes closed, peaceful, faint blue window light", "kb"),
    ("ia", "Mira sitting on a small balcony at dusk with a cup of tea, eyes closed, soft city lights below, calm", "kb+part"),
])

# ───────────────────────── FECHO + CTA ─────────────────────────
B("N72", """The next morning, your friend sends a message. She doesn't explain much. Just: "Sorry I was off last night. Thank you for staying." """, [
    ("foto", "smartphone on bed morning sunlight", "N72 'The next morning, your friend sends a message': celular sobre a cama na luz da manhã"),
    ("ia", "Mira in bed in soft morning light reading her phone, a slow relieved smile spreading, sunlight on the sheets", "kb+part"),
], ideia=True)
B("N73", """You may never know the whole reason. But she noticed that you noticed. Sometimes, that's the whole thing.""", [
    ("ia", f"Mira and {AMIGA} walking side by side on a misty morning street with coffee cups, not talking, comfortable, soft dawn light", "nevoa"),
])
B("N73b", """Think about what actually happened that evening. You noticed. You stayed. You didn't force anything. And later, you paid a bill that was maybe a little bigger than it needed to be.""", [
    ("reuso", "volta-casa", "kb"),
    ("ia", "Mira sitting on a park bench in soft morning light, looking at her hands, thoughtful and gentle with herself", "kb"),
])
B("N74", """So, what happens when a sensitive person hears "I'm fine"? They hear the whole sentence, including the part that wasn't said.""", [
    ("par", f"{CAFE}, in early morning light, empty, two clean cups on the table, soft dawn, no people at all",
            "Mira seated, looking out of the window, calm and present, a faint smile"),
])
B("N75", """That second look isn't a flaw, and it isn't magic. It's where the bill comes from. And it's where the kindness comes from, too.""", [
    ("ia", "Mira at the café window table at dawn, gently placing a second cup of coffee in front of an empty chair, warm and quiet", "aquarela"),
    ("ia", "Mira walking away down a misty street at sunrise, seen from behind, the mustard cardigan the only warm color, calm", "nevoa", "fim"),
])
B("N76", """If you want, tell me in the comments the last thing you noticed that nobody else did.""", [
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
    L = [f"# SCRIPT · sensitive-en/001-notice-everything · {W} palavras · ~{mmss(t)} a {PPM} ppm (Emily drama-3)",
         f"Promessa: {PROMESSA}", f"Títulos: A {TITULOS['A']} / C {TITULOS['C']} (par B fora no crivo r3)",
         f"Frase-âncora: {ANCORA}", "Gerado por `roteiro.py` (não editar à mão).", ""]
    for item in R:
        if item[0] == "CARTELA":
            L.append(f"\n**[CARTELA · {item[1]} — {item[2]}]** (3 s, silenciosa)\n")
        else:
            b = next(x for x in blocos if x["id"] == item[1])
            L.append(f"`{b['id']}` ~{mmss(b['t0_est'])}{' · IDEIA' if b['ideia'] else ''}  \n{b['texto']}\n")
    (AQUI / "SCRIPT.md").write_text("\n".join(L))
    # STORYBOARD.md
    S = [f"# STORYBOARD · sensitive-en/001 · {tot} planos · ~{mmss(t)}",
         f"IA (com Mira {len(cenas)} incl. {cont['parallax']} recortes de parallax; sem Mira {len(sem_mira)} incl. {cont['parallax']} fundos) · reuso {cont['reuso']} · fotos reais {cont['foto']} · vídeos reais {cont['video']} · cartelas {cont['cartela']}",
         f"Por contagem: IA {round(100*(cont['ia']+cont['parallax']+cont['reuso'])/tot)}% · fotos {round(100*cont['foto']/tot)}% · vídeos {round(100*cont['video']/tot)}% · cartelas {round(100*cont['cartela']/tot)}%",
         f"Por tempo: IA {round(100*(tempo['ia']+tempo['parallax']+tempo['reuso'])/t)}% · fotos {round(100*tempo['foto']/t)}% · vídeos {round(100*tempo['video']/t)}% · cartelas {round(100*tempo['cartela']/t)}%",
         "", "Como gerar (e2): `img_codex.py sensitive-en cenas.json imagens --video 83` (Mira, com refs) · `img_codex.py sensitive-en cenas_sem_mira.json imagens --video 83 --sem-refs` (lugares + fundos de parallax) · `M*` → `remotion/tools/chroma.py` (PNG alfa) · planos reais: já baixados e conferidos (`planos-reais.md`, `stock/`).",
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
        S += ["", "## Avisos de ritmo (estimados a 122 ppm; o build.py usa os tempos reais da voz)"] + [f"- {a}" for a in avisos]
    (AQUI / "STORYBOARD.md").write_text("\n".join(S))
    print(json.dumps(resumo, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
