"""lotr-fr/002-radagast · storyboard (importado pelo roteiro.py: gerar(blocos, tempos, CITACOES, TITULOS)).

Bíblia v2 (canais/lotr-fr/biblia/visual.md): tipos pintura / citacao / mapa (≤ 8, sempre com motion) / numero (HUD
"LA MISSION", um por vez) / capitulo; atmosfera em camadas de código por plano; sem parallax, sem vídeo de IA;
figuras pequenas, de costas ou de perfil encapuzado, nada de close de rosto. Prompts só de conteúdo, em inglês: o
estilo (óleo romântico) vem do canal.yaml e é aplicado pela tool. Imagens pelo Codex (e2) depois do portão de lore.

Gera cenas.json (imagens novas), storyboard.json (todos os planos) e STORYBOARD.md.
"""
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))

# Regras visuais de personagem (livro, não filme) repetidas nos prompts, porque o gerador não conhece o livro.
RAD = ("Radagast the Brown, an old wizard in earth-brown robes and a brown hood, short brown beard, wooden staff, birds near him, "
       "seen small and from behind or in hooded profile, face not visible")
GAN = ("Gandalf the Grey, an old wizard in a grey cloak with a tall pointed blue hat and a silver scarf, long grey "
       "beard, staff, seen small and from behind, face not visible")
SAR = ("Saruman, a tall old wizard in white robes with long dark hair and beard, seen from behind or far away, face "
       "not visible")
ORT = ("Orthanc, a tall tower of gleaming black stone made of four mighty fused piers rising from a rocky ring, "
       "with four sharp horn-like pinnacles at the summit (not a smooth prism, not a spiky film tower)")
EAG = ("a Great Eagle of the North, a gigantic real eagle with brown and golden plumage, two wings and two "
       "taloned legs only (not a griffin)")
MAN = ("Manwë, King of the Valar, a majestic tall figure in sapphire-blue robes holding a sapphire sceptre, eagles "
       "around him, seen far away from behind (no lightning bolt, not Zeus)")
YAV = ("Yavanna, Queen of the Earth, a tall figure robed in green, seen far away from behind among plants (no crown "
       "of flowers like a fairy)")
NO_FACE = ("no close-up of any face; romantic 19th-century oil painting, no text, no letters, no frame, no blood, "
           "no film or actor likeness")

IMG = {}      # id -> prompt
PLANOS = {}   # bloco -> lista de planos


def nova(iid, prompt):
    assert iid not in IMG, iid
    IMG[iid] = prompt + f"; {NO_FACE}"
    return iid


def P(bloco, tipo, img=None, atm="nenhuma", mov="", tela=None, reuso=False, nota=None):
    PLANOS.setdefault(bloco, []).append({"tipo": tipo, "img": img, "atmosfera": atm, "movimento": mov,
                                         "texto_tela": tela, "reuso": reuso, "nota": nota})


HUD = "HUD LA MISSION"

# ---------------------------------------------------------------- 0 · HOOK (10+ trocas/min)
P("N01", "pintura", nova("I001", "An old handwritten parchment page of notes lying on a dark wooden desk under candlelight, "
  "an old fountain pen beside it and a small brown feather resting on the page, no readable letters"),
  "poeira na luz", "push-in lento até a pena", None)
P("N01", "numero", None, "nenhuma", "carimbo ÉCHEC cai na linha RADAGAST", f"{HUD}: RADAGAST — ÉCHEC")
P("N01", "pintura", nova("I002", "An elderly man's hand in a dark wool sleeve writing a short note in the margin of an old "
  "typed manuscript under a warm desk lamp; only the hand and sleeve visible, no readable letters"),
  "poeira na luz", "pan lateral seguindo a caneta")
P("N02", "pintura", nova("I003", f"{RAD}, standing at the edge of an ancient forest at dusk with small birds on his staff, "
  f"looking up at the sky where two vast faint presences appear in the clouds: on the left a blue-robed figure with an "
  f"eagle, on the right a green-robed figure among golden wheat"), "nuvens correndo", "tilt-up do mago ao céu",
  "DEUX MAÎTRES")
P("N02", "numero", None, "nenhuma", "o HUD se divide em duas colunas", f"{HUD}: MANWË | YAVANNA")
P("N03", "pintura", nova("I004", f"On a moonlit night, {EAG} flies away from the summit of {ORT}, carrying a tiny grey-cloaked "
  f"figure on its back; full moon, silver clouds, the dark ring of Isengard far below"),
  "halo da lua + nuvens correndo", "Ken Burns seguindo a águia")
P("N03", "pintura", nova("I005", "Before the first sunrise: a dark primordial world of mountains under only starlight, and high "
  "above the clouds two immense luminous presences, one blue and one green, whose lights meet and form the shape of "
  "great eagles taking wing"), "brilho/raio de luz", "zoom-out lento")
P("N04", "pintura", nova("I006", "A stack of old leather-bound books and loose yellowed manuscripts on a wooden table by a "
  "window at dawn, a blank parchment map unrolled beside them, no readable letters"),
  "poeira na luz", "travelling lateral", "LE DOSSIER")

# ---------------------------------------------------------------- 1 · LA NOTE EN MARGE
P("N05", "capitulo", nova("I007", "Five cloaked wanderers on a long misty coastal road at dusk, each walking alone and far apart "
  "from the others, tiny silhouettes, grey sea and grey harbour hills in the distance"),
  "névoa rasteira", "Ken Burns lento", "LA NOTE EN MARGE")
P("N05", "citacao", None, "nenhuma", "máquina de escrever", "cartão N05")
P("N06", "citacao", None, "nenhuma", "máquina de escrever", "cartão N06")
P("N06", "pintura", nova("I008", f"{RAD}, walking through a sunlit forest glade surrounded by deer, foxes, hares and many small "
  f"birds, golden autumn light"), "folhas caindo + pássaros cruzando", "travelling acompanhando o mago")
P("N07", "pintura", nova("I009", f"{MAN}, standing on the snowy summit of the highest mountain above the clouds, under a vast sky"),
  "nuvens correndo", "tilt-up lento")
P("N07", "numero", None, "nenhuma", "coluna MANWË: linha RADAGAST recebe ÉCHEC", f"{HUD}: règle de MANWË — ÉCHEC")
P("N08", "pintura", nova("I010", "An old wooden desk drawer pulled open, full of bundles of yellowed typed and handwritten pages "
  "tied with string, dim study, no readable letters"), "poeira na luz", "push-in na gaveta", "1980")
P("N08", "pintura", nova("I011", "A freshly printed thick book with a plain dark cloth cover lying open on a desk beside a pile "
  "of old manuscripts, a pencil mark in the margin, no readable letters"), "nenhuma", "Ken Burns até a margem")
P("N09", "citacao", None, "nenhuma", "máquina de escrever", "cartão N09")
P("N10", "pintura", nova("I012", f"{YAV}, standing in a golden field of wheat at the edge of tall trees; far before her a small "
  f"brown-robed old wizard bows his head"), "folhas caindo", "zoom-in lento", "CHOISI PAR YAVANNA")
P("N11", "numero", None, "nenhuma", "tabela se desenhando linha a linha: GANDALF→MANWË & VARDA · SAROUMANE→AULË · "
  "MAGES BLEUS→OROMË · RADAGAST→YAVANNA (acende por último)", "TABLE DES ISTARI")
P("N12", "citacao", None, "nenhuma", "máquina de escrever", "cartão N12")
P("N12", "pintura", nova("I013", f"In a luminous golden hall of Valinor, {SAR} walks ahead with a cold stiff posture while, a few "
  f"steps behind, {RAD} follows him; both seen from behind, tall pillars and soft golden light"),
  "brilho/raio de luz", "travelling lento")
P("N13", "pintura", nova("I014", f"{RAD}, kneeling in green moss among young saplings, gently holding a small wounded songbird in "
  f"his cupped hands, seen from behind over his shoulder"), "poeira na luz", "push-in nas mãos")
P("N14", "pintura", nova("I015", f"{RAD}, walking deep into an ancient green forest, birds flying ahead of him and a deer "
  f"watching from the ferns, shafts of sunlight"), "pássaros cruzando + brilho", "travelling para dentro", "LA VRAIE MISSION")
P("N15", "numero", None, "nenhuma", "coluna MANWË preenchida: ÉCHEC", f"{HUD}: MANWË ✗")
P("N16", "numero", None, "nenhuma", "coluna YAVANNA pisca vazia", f"{HUD}: YAVANNA —")
P("N17", "pintura", nova("I016", "A primordial landscape of mountains and forests under starlight only, no sun and no moon, faint "
  "eagle silhouettes high in the starry clouds"), "névoa de vale", "zoom-out lento", "AVANT LE SOLEIL")

# ---------------------------------------------------------------- 2 · LE PACTE
P("N18", "capitulo", nova("I017", "Aulë the Smith, a powerful broad figure in a dark leather apron seen from behind, working in a "
  "vast hall under the mountains lit by a forge, before him seven stocky bearded stone-like figures lying asleep on "
  "stone slabs"), "brasas", "Ken Burns lento", "LE PACTE")
P("N18", "pintura", nova("I018", f"{YAV}, standing alone among immense ancient trees under starlight, her head lowered with worry"),
  "folhas caindo", "zoom-out lento")
P("N19", "pintura", nova("I019", "Freshly felled tree stumps at the edge of an ancient forest, an iron axe left stuck in one stump, "
  "wood chips on the ground, grey morning"), "folhas caindo", "push-in no machado")
P("N20", "pintura", nova("I020", "Tall tree-like shepherds of the forest, giant figures with bark-like skin and long limbs, "
  "walking slowly among huge trees in a misty forest, seen from afar (not cartoon trees with faces)"),
  "névoa esverdeada", "travelling lento")
P("N21", "pintura", nova("I021", "Clouds parting around a snowy mountain summit at twilight, a white hall barely visible on top"),
  "nuvens correndo", "push-in lento")
P("N22", "citacao", None, "nenhuma", "máquina de escrever", "cartão N22")
P("N22", "pintura", nova("I022", "High above a sea of clouds, two immense luminous winged shapes, one blue and one green, soaring "
  "together side by side like great birds, starlit sky"), "nuvens correndo + brilho", "travelling acompanhando o voo")
P("N23", "pintura", nova("I023", f"The first flight of the Great Eagles: several of {EAG.replace('a Great Eagle of the North, ', '')} "
  f"emerging from a golden light high above the clouds under the stars"), "brilho/raio de luz", "zoom-out")
P("N24", "pintura", nova("I024", "The white hall on the snowy summit of the highest mountain, with many hawks and eagles flying to "
  "and from its open arches above the clouds"), "pássaros cruzando", "Ken Burns lento", "TANIQUETIL")
P("N25", "pintura", nova("I025", f"An eagle eyrie of sticks on a towering mountain crag high above an endless forest, {EAG} "
  f"perched on it"), "nuvens correndo", "tilt-up da floresta à montanha")
P("N26", "citacao", nova("I026", f"{EAG}, perched on a windy crag, head turned as if listening to a distant call, mist below"),
  "névoa de vale", "push-in lento", "cartão N26")
P("N27", "pintura", "I009", "nuvens correndo", "reenquadrado: close no cetro", "NOUS", reuso=True)
P("N28", "numero", None, "nenhuma", "contador de chamados aparece: 0 / 3", "LES APPELS 0/3")

# ---------------------------------------------------------------- 3 · CEUX QUI APPELLENT
P("N29", "capitulo", None, "nenhuma", "mapa: câmera viaja para o norte até Thangorodrim, marcador acende", "CEUX QUI APPELLENT",
  nota="mapa 1 (Beleriand, Primeiro Âge)")
PLANOS["N29"][-1]["tipo"] = "mapa"
P("N29", "pintura", nova("I027", "Three immense jagged black volcanic peaks wreathed in smoke, and on the sheer face of the cliff "
  "a tiny distant figure hanging by one arm, seen from very far away so that no detail is visible"),
  "vapor/fumaça", "zoom-in lento (para longe do detalhe)")
P("N29", "pintura", nova("I028", "Fingon, an elf prince in a dark-blue cloak with long dark hair braided with gold, a harp on his "
  "back, small figure seen from behind standing at the foot of black smoking cliffs"), "vapor/fumaça", "Ken Burns lento")
P("N30", "citacao", None, "nenhuma", "máquina de escrever", "cartão N30")
P("N30", "pintura", nova("I029", "Fingon seen from behind, the elf prince in a dark-blue cloak with gold-braided hair, lowering "
  "his bow and lifting his face and one hand to the sky, dark cliffs around"), "vapor/fumaça", "tilt-up para o céu")
P("N31", "pintura", nova("I030", "Thorondor, King of Eagles, a colossal eagle with a wingspan as wide as a hill, descending from "
  "high clouds over black volcanic cliffs, a tiny elf figure below lifting his arms"), "nuvens correndo", "zoom-out revelando as asas",
  "THORONDOR")
P("N32", "pintura", nova("I031", "A colossal eagle diving with talons forward toward enormous black iron gates set in a smoking "
  "mountainside, sparks and smoke, no figure shown at the gates"), "brasas", "push-in rápido")
P("N33", "mapa", None, "nenhuma", "águias acendem nos picos do norte, linhas de notícia correm para o oeste", "SENTINELLES DE MANWË",
  nota="mapa 2 (Beleriand, águias de vigia)")
P("N34", "pintura", nova("I032", "Two small figures fleeing from a vast dark gate in black mountains at night, one fallen on the "
  "ground and the other, a slender woman with long dark hair in a dark cloak, kneeling beside him; seen from far away, "
  "no wound visible"), "brasas", "zoom-in lento")
P("N35", "pintura", nova("I033", "At twilight in a wild land, birds flying from tree to tree and a fox, a deer and crows watching, "
  "while on a hill a huge grey wolfhound stands alert, as if passing a message along"), "pássaros cruzando", "travelling lateral")
P("N36", "pintura", nova("I034", "Three Great Eagles lifting two tiny human figures from the ground and carrying them up into the "
  "clouds above black volcanic peaks, lightning below"), "nuvens correndo + brasas", "tilt-up seguindo o voo")
P("N37", "numero", None, "nenhuma", "cadeia animada: BÊTES → OISEAUX → AIGLES; contador 2/3", "LES APPELS 2/3")
P("N38", "pintura", nova("I035", "Gwaihir the Windlord, a gigantic eagle, perched on a high eyrie in snowy grey mountains at dawn, "
  "wind in its feathers"), "nuvens correndo", "push-in lento", "GWAIHIR")

# ---------------------------------------------------------------- 4 · L'APPEL DE 3018
P("N39", "capitulo", "I015", "pássaros cruzando", "reenquadrado: plano aberto", "L'APPEL", reuso=True)
P("N39", "pintura", nova("I036", "Rhosgobel: a simple low wooden house with a mossy roof at the edge of a dark forest, many birds "
  "on the roof and on the fence, smoke from the chimney (no tree growing through the roof)"),
  "pássaros cruzando + névoa rasteira", "Ken Burns lento", "RHOSGOBEL")
P("N40", "pintura", nova("I037", f"{SAR}, standing among a crowd of men in a torch-lit stone hall, speaking to them"),
  "vapor/fumaça", "travelling lento")
P("N40", "pintura", "I008", "folhas caindo + pássaros cruzando", "reenquadrado: close nos bichos", None, reuso=True)
P("N41", "mapa", None, "nenhuma", "rota se desenha de Rhosgobel, atravessa as Montanhas Sombrias, até Bree", "RHOSGOBEL → BREE",
  nota="mapa 3 (Terceira Era)")
P("N41", "pintura", nova("I038", f"{RAD}, riding a brown horse along an empty road through rolling green hills in summer"),
  "poeira na luz", "travelling acompanhando")
P("N42", "pintura", nova("I039", f"On a summer road near a village of men, a traveller in earth-brown robes sits on a grassy bank "
  f"with his horse grazing beside him, while {GAN} approaches on foot; both small in the frame"), "folhas caindo", "Ken Burns lento")
P("N42", "pintura", nova("I040", "Nine riders in black cloaks on black horses crossing a wide river at night, seen from far away, "
  "hoods hiding everything"), "névoa rasteira", "travelling lateral", "LES NEUF")
P("N43", "citacao", None, "nenhuma", "máquina de escrever", "cartão N43")
P("N44", "pintura", nova("I041", f"{RAD}, galloping away on a brown horse down a long road toward a distant forest, a cloud of "
  f"birds rising from the trees ahead"), "pássaros cruzando + poeira", "travelling")
P("N45", "pintura", nova("I042", f"{GAN}, a tiny figure standing alone on the windy summit of {ORT}, under stars, red fires of "
  f"pits and forges glowing in the ring of Isengard far below"), "brasas + nuvens correndo", "zoom-out lento",
  None)
P("N45", "citacao", None, "nenhuma", "máquina de escrever", "cartão N45")
P("N46", "mapa", None, "nenhuma", "pontos de aves se espalham da Grand'Peur pelo mapa; ícones de lobos e orques acendem", "LE MOT CIRCULE",
  nota="mapa 4 (Terceira Era)")
P("N46", "pintura", nova("I043", "Great Eagles soaring over the grey mountains, and in the valleys far below packs of wolves "
  "gathering and the red campfires of orc armies"), "nuvens correndo + brasas", "travelling aéreo")
P("N47", "pintura", nova("I044", f"Under a full moon, {EAG} lands on the summit of {ORT} beside a small grey-cloaked wizard with a "
  f"pointed blue hat"), "halo da lua", "push-in lento", "NUIT DE LUNE")
P("N48", "citacao", nova("I045", f"{EAG} flying through moonlit clouds with a small grey-cloaked figure on its back, seen from "
  f"behind"), "halo da lua + nuvens correndo", "travelling", "cartão N48")
P("N49", "pintura", "I004", "halo da lua + nuvens correndo", "reenquadrado: close na águia", "MESSAGER", reuso=True)
P("N50", "numero", None, "nenhuma", "contador 3/3: FINGON · BEREN · RADAGAST acendem em sequência", "LES APPELS 3/3")
P("N51", "numero", None, "nenhuma", "seta animada: YAVANNA appelle → MANWË sauvé", f"{HUD}: YAVANNA → MANWË")
P("N52", "pintura", nova("I046", f"The empty summit of {ORT} under the moon, a single great brown eagle feather drifting down "
  f"through the air"), "halo da lua", "tilt-down seguindo a pena")
P("N53", "numero", None, "nenhuma", "coluna YAVANNA: primeira linha preenchida", f"{HUD}: YAVANNA ✓ L'APPEL")
P("N54", "pintura", "I006", "poeira na luz", "reenquadrado: close no mapa em branco", "NOTRE LECTURE", reuso=True)

# ---------------------------------------------------------------- 5 · LES DEUX COLONNES
P("N55", "capitulo", None, "nenhuma", "HUD completo, duas colunas, 4 linhas", "LES DEUX COLONNES")
PLANOS["N55"][-1]["tipo"] = "numero"
P("N56", "pintura", "I037", "vapor/fumaça", "reenquadrado: plano aberto", None, reuso=True)
P("N56", "numero", None, "nenhuma", "linha SAROUMANE: ✗ ✗", f"{HUD}: SAROUMANE ✗ | ✗")
P("N57", "pintura", nova("I047", "Two wizards in sea-blue robes walking east into a vast dawn-lit desert, small figures seen from "
  "behind, long shadows"), "poeira na luz", "travelling lento", "MAGES BLEUS ?")
P("N58", "pintura", nova("I048", f"{EAG} carrying a small figure in white robes away from a snowy jagged mountain peak, under a "
  f"clear sky"), "nuvens correndo", "Ken Burns seguindo a águia")
P("N58", "pintura", nova("I049", "Three Great Eagles flying over an erupting volcano with rivers of fire; on a rocky slope two "
  "tiny small figures (hobbits) lie amid the ash, seen from very far away"), "brasas + vapor", "zoom-in lento")
P("N59", "numero", None, "nenhuma", "linha RADAGAST, coluna MANWË: ✗", f"{HUD}: RADAGAST ✗ | ?")
P("N60", "numero", None, "nenhuma", "linha RADAGAST, coluna YAVANNA: ✓ (as duas colunas brilham juntas)", f"{HUD}: RADAGAST ✗ | ✓")
P("N60", "pintura", "I014", "poeira na luz", "reenquadrado: plano mais aberto", None, reuso=True)
P("N61", "pintura", "I013", "brilho/raio de luz", "reenquadrado: close nos dois", "L'IRONIE", reuso=True)
P("N62", "pintura", "I003", "nuvens correndo", "reenquadrado: zoom-out final", "ÉCHOUÉ ENVERS QUI ?", reuso=True)

# ---------------------------------------------------------------- 6 · CE QU'IL EST DEVENU
P("N63", "capitulo", nova("I050", "Rhosgobel in winter: the simple low wooden house at the edge of a dark forest, covered in snow, "
  "no smoke from the chimney, no footprints, only a few birds on the fence"), "chuva fina → neve", "push-in lento",
  "CE QU'IL EST DEVENU")
P("N64", "pintura", nova("I051", f"{RAD}, a tiny figure far away walking alone into a vast wild autumn forest, birds around him, "
  f"seen from behind"), "folhas caindo + pássaros cruzando", "zoom-out muito lento")
P("N65", "pintura", "I012", "folhas caindo", "reenquadrado: close no trigo", "FIDÈLE", reuso=True)

# ---------------------------------------------------------------- 7 · FECHO
P("N66", "pintura", nova("I052", "A narrow green path winding into a very old dark forest beside a slow river with willows and "
  "yellow water-lilies, soft evening light"), "névoa rasteira + folhas", "push-in lento pelo caminho")
P("N67", "pintura", nova("I053", "A small plain golden ring lying on green moss beside the river path, a few willow leaves around it"),
  "brilho", "push-in lento", "APRÈS L'ANNEAU · ÉPISODE 2")
P("N68", "pintura", "I001", "poeira na luz", "reenquadrado: close na pena", "VOTRE VERDICT ?", reuso=True)


def aplicar_lore():
    """Prompts reescritos pelo juiz do portão de lore (lore/prompts_lore.json: id -> prompt) substituem os daqui."""
    f = os.path.join(AQUI, "lore", "prompts_lore.json")
    if os.path.exists(f):
        for k, v in json.load(open(f)).items():
            if k in IMG:
                IMG[k] = v


def gerar(blocos, tempos, citacoes, titulos):
    aplicar_lore()
    ids = [b["id"] for b in blocos]
    fim = {}
    for i, b in enumerate(blocos):
        fim[b["id"]] = tempos[ids[i + 1]] if i + 1 < len(ids) else tempos[b["id"]] + len(b["texto"].split()) * 60 / 155
    faltam = [b for b in ids if b not in PLANOS]
    assert not faltam, f"blocos sem plano: {faltam}"
    planos, n = [], 0
    for b in ids:
        ini, dur = tempos[b], fim[b] - tempos[b]
        lst = PLANOS[b]
        for k, p in enumerate(lst):
            n += 1
            t0 = ini + dur * k / len(lst)
            d = dur / len(lst)
            q = dict(p, id=f"P{n:03d}", bloco=b, inicio_s=round(t0, 1), dur_s=round(d, 1))
            if p["tipo"] == "citacao":
                q["citacao"] = citacoes.get(b)
                assert q["citacao"], f"cartão sem citação em {b}"
            planos.append(q)
    # validações (bíblia v2 + regras gerais)
    usos = {}
    for q in planos:
        if q["img"]:
            if q["reuso"]:
                assert q["inicio_s"] >= 180, f"{q['id']}: reuso antes de 3:00"
                ult = usos[q["img"]][-1]
                assert q["inicio_s"] - ult >= 60, f"{q['id']}: {q['img']} repetida em < 60 s"
            else:
                assert q["img"] not in usos, f"{q['id']}: {q['img']} nova usada 2x sem marcar reuso"
            usos.setdefault(q["img"], []).append(q["inicio_s"])
    mapas = sum(1 for q in planos if q["tipo"] == "mapa")
    assert mapas <= 8, "mais de 8 mapas"
    tipos = {}
    for q in planos:
        tipos[q["tipo"]] = tipos.get(q["tipo"], 0) + 1
    total_s = fim[ids[-1]]
    hook = [q for q in planos if q["inicio_s"] < tempos["N05"]]
    corpo = [q for q in planos if q["inicio_s"] >= tempos["N05"]]
    longos = [q["id"] for q in planos if q["dur_s"] > 14]
    reusos = sum(1 for q in planos if q["reuso"])
    com_img = sum(1 for q in planos if q["img"])
    resumo = {
        "planos": len(planos), "imagens_novas": len(IMG), "reusos": reusos,
        "reuso_pct_planos_com_imagem": round(100 * reusos / com_img, 1), "tipos": tipos, "mapas": mapas,
        "hook_trocas_min": round(len(hook) / (tempos["N05"] / 60), 1),
        "corpo_trocas_min": round(len(corpo) / ((total_s - tempos["N05"]) / 60), 1),
        "planos_acima_14s": longos, "duracao_estimada_s": round(total_s),
    }
    with open(os.path.join(AQUI, "cenas.json"), "w") as f:
        json.dump([{"id": k, "prompt": v} for k, v in IMG.items()], f, ensure_ascii=False, indent=1)
    with open(os.path.join(AQUI, "storyboard.json"), "w") as f:
        json.dump({"resumo": resumo, "planos": planos}, f, ensure_ascii=False, indent=1)
    mmss = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
    txt = {b["id"]: b["texto"] for b in blocos}
    md = ["# STORYBOARD · lotr-fr/002-radagast · bíblia v2", "",
          f"- **{len(planos)} planos** · **{len(IMG)} imagens novas** (Codex, US$ 0) · {reusos} reusos "
          f"({resumo['reuso_pct_planos_com_imagem']}% dos planos com imagem; nenhum antes de 3:00, nenhum < 60 s)",
          f"- Tipos: " + " · ".join(f"{k} {v}" for k, v in sorted(tipos.items())) + f" · mapas {mapas}/8 (todos com motion)",
          f"- Ritmo: hook {resumo['hook_trocas_min']} trocas/min · corpo {resumo['corpo_trocas_min']} trocas/min · "
          f"duração estimada {mmss(total_s)} a 155 ppm" + (f" · planos > 14 s: {', '.join(longos)}" if longos else ""),
          "- HUD único por vez: « LA MISSION » (duas colunas MANWË | YAVANNA) e o contador « LES APPELS n/3 »; nunca os dois juntos.",
          "- Atmosfera: camadas de código no Remotion sobre a pintura (sem parallax, sem vídeo de IA). Rostos: nunca em close.",
          "- Mapas em pergaminho desenhados no código (texto no código, nunca pedido à IA): 1–2 Beleriand (Primeiro Âge), "
          "3–4 Terceira Era.", "",
          "| plano | t | bloco | tipo | imagem | atmosfera | movimento | na tela |", "|---|---|---|---|---|---|---|---|"]
    for q in planos:
        img = (q["img"] + (" (reuso)" if q["reuso"] else "")) if q["img"] else "—"
        md.append(f"| {q['id']} | {mmss(q['inicio_s'])} | {q['bloco']} | {q['tipo']} | {img} | {q['atmosfera']} | "
                  f"{q['movimento']} | {(q['texto_tela'] or '').replace('|', '/')} |")
    md += ["", "## Imagens novas (prompts de conteúdo; estilo do canal.yaml aplicado pela tool)", ""]
    for k, v in IMG.items():
        md.append(f"- **{k}**: {v}")
    md += ["", "## Narração por bloco (referência)", ""]
    for b in ids:
        md.append(f"- **{b}** [{mmss(tempos[b])}] {txt[b]}")
    with open(os.path.join(AQUI, "STORYBOARD.md"), "w") as f:
        f.write("\n".join(md) + "\n")
    print(f"storyboard: {resumo}")
    return resumo
