"""lotr-fr/003-gandalf · storyboard (importado pelo roteiro.py: gerar(blocos, tempos, CITACOES, TITULOS)).

Bíblia v2 (canais/lotr-fr/biblia/visual.md), molde do 002-radagast: tipos pintura / citacao / mapa (≤ 8, sempre com
motion) / numero (HUD « VICTOIRES PAR LA FORCE | LE PRIX », um por vez) / capitulo; atmosfera em camadas de código por
plano (Atmos.jsx); sem parallax, sem vídeo de IA; figuras pequenas, de costas ou de perfil encapuzado, nunca close de
rosto. Prompts só de conteúdo, em inglês: o estilo (óleo romântico) vem do canal.yaml e é aplicado pela tool.
Exceção do Rodrigo (12/12/2026): vídeo longo (~24 min); o visual da bíblia v2 não muda.
Livro, não filme: Gandalf o Cinzento de chapéu AZUL; o Branco só de Minas Tirith em diante; Narya só aparece em destaque
no bloco N121 (revelação nos Havres Gris); Maiar/Valar = luz/silhueta sem rosto; Sauron = Olho/presença ou figura
encapuzada de longe; Morgoth sem rosto.

Gera cenas.json (imagens novas), storyboard.json (todos os planos) e STORYBOARD.md.
Prompts aprovados pelo portão de lore ficam em lore/prompts_lore.json (id -> prompt) e substituem os daqui.
"""
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))

# Regras visuais de personagem (livro, não filme) repetidas nos prompts, porque o gerador não conhece o livro.
GAN = ("Gandalf the Grey, an old man with a long grey cloak, a tall pointed blue hat with a wide brim, a silver scarf, "
       "a long white beard and immense black boots, leaning on a wooden staff, seen small and from behind, face not visible")
GANW = ("Gandalf the White, an old man in gleaming white robes with snow-white hair and a white cloak, holding a staff, "
        "seen small and from behind, face not visible")
OLO = ("a Maia spirit in Valinor, shown only as a tall figure of soft silver-grey light without visible face or features")
CIR = ("Círdan the Shipwright, a very tall and very old Elf lord in grey robes with a long silver beard, seen from behind "
       "or in far profile, face not visible")
SAR = ("Saruman the White, a tall old wizard in white robes with long white hair and beard, seen from behind or in far "
       "profile, face not visible")
FRO = ("Frodo, a small hobbit about three and a half feet tall with curly brown hair and bare hairy feet, plain waistcoat "
       "and breeches, seen from behind")
VALAR = ("the Valar, vast majestic figures made of light, faceless and featureless, like towering silhouettes of radiance")
MAN = ("Manwë, King of the Valar, a majestic tall figure in sapphire-blue robes holding a sapphire sceptre, eagles "
       "around him, seen far away from behind (no lightning bolt, not Zeus)")
EYE = ("a great lidless eye of red fire seen only as a distant glowing presence in dark clouds above a black tower, "
       "no body, no figure")
BARAD = ("Barad-dûr, an immense black iron-and-stone fortress tower with many battlements on a spur of dark mountains, "
         "under ash-grey skies (not a thin spiky film tower)")
SAU2 = ("Sauron in the Second Age, a tall figure of noble and fair bearing in rich dark robes with the hood up, no face "
        "visible, seen small and far away (not a monster, no spiked armour)")
ARP = ("Ar-Pharazôn the Golden, last King of Númenor, a tall proud man in golden robes and a golden crown, seen from "
       "behind or far away, face not visible")
NUM = ("Númenor, a great island shaped like a five-pointed star in the middle of a vast ocean, green and fertile, with "
       "a tall lone sacred mountain, the Meneltarma, rising at its centre")
TIRITH = ("Minas Tirith, a white stone city of seven walled tiers built against the flank of a great dark mountain "
          "(Mindolluin), with a huge spur of rock like a ship's keel cutting through all the tiers and the white "
          "citadel tower at the top (not a real-world castle or abbey)")
DOLG = ("Dol Guldur, a dark grim fortress of black stone on a bare treeless hill rising out of a dense, dark, "
        "cobwebbed forest")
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


HUD = "HUD VICTOIRES PAR LA FORCE | LE PRIX"
CIT = lambda b: P(b, "citacao", None, "nenhuma", "máquina de escrever", f"cartão {b}")

# ---------------------------------------------------------------- 0 · HOOK (promessa até 0:15; 10+ trocas/min)
P("N001", "pintura", nova("I001", f"{GAN}, walking alone on a long empty road across wild grey moorland at dusk, "
  f"vast stormy sky"), "nuvens correndo", "push-in lento no mago", "LE PLUS GRAND")
P("N001", "pintura", nova("I002", f"{CIR}, standing on a grey stone quay of a quiet harbour between grey hills at dawn, "
  f"watching a small grey-cloaked old man with a staff walk up from a grey ship"), "névoa rasteira", "Ken Burns lento",
  "ENVOYÉ FAIBLE")
P("N001", "pintura", nova("I003", f"{GAN}, a tiny figure on a hilltop facing a far horizon of black jagged mountains "
  f"under a red-glowing sky; {EYE}"), "brasas", "zoom-in lento no horizonte", "EXPRÈS")
P("N002", "pintura", nova("I004", f"An immense host of radiant armoured figures made of light descending upon dark "
  f"northern mountains under starlight, the land trembling, seen from very far away"), "brilho/raio de luz",
  "travelling lateral rápido")
P("N002", "pintura", nova("I005", "A vast green land breaking apart: cliffs collapsing and the sea rushing in through "
  "a great rift, seen from high above under a stormy twilight"), "nuvens correndo + vapor", "push-in rápido")
P("N003", "pintura", nova("I006", "A mountainous green wave crowned with foam rising over a coastal city of tall white "
  "towers and gardens, the towers about to be swallowed, dark storm sky, seen from far away, no people visible"),
  "chuva fina + nuvens correndo", "zoom-out lento", "NÚMENOR")
P("N003", "pintura", nova("I007", f"{NUM}, seen from very high above, sinking into a vast whirlpool abyss opening in "
  f"the dark sea under a storm"), "nuvens correndo", "zoom-in lento no redemoinho")
P("N004", "pintura", nova("I008", f"{VALAR}, seated in a great ring of thrones on a green hill under golden light in "
  f"the Blessed Realm, seen from far away"), "brilho/raio de luz", "travelling lento", "LES VALAR")
P("N004", "pintura", nova("I009", "An old leather-bound book lying open on a dark wooden desk by candlelight, thick "
  "yellowed pages, a ribbon bookmark, no readable letters"), "poeira na luz", "push-in lento na página")
P("N005", "pintura", nova("I010", "An old man's hand in a grey wool sleeve closed into a loose fist resting on the "
  "knob of a wooden staff, only the hand and sleeve visible, nothing visible in the hand, warm firelight"),
  "poeira na luz", "push-in lento até a mão")
P("N005", "numero", None, "nenhuma", "HUD aparece vazio: contador 0/3 gira até 3, coluna LE PRIX com « ? »",
  f"{HUD}: 3 | ?")
P("N006", "pintura", nova("I011", f"A council of the Wise in a candle-lit stone chamber: {GAN} stands arguing, while "
  f"{SAR} sits at the head of the table raising one hand, tall elf lords seated in shadow"),
  "poeira na luz", "travelling lento", "LE CONSEIL")
P("N007", "pintura", nova("I012", "A tall white ship with grey sails moored at a grey stone quay at sunset, a small "
  "old figure in a grey cloak seen from behind walking toward it, one hand closed at his side"), "névoa rasteira",
  "zoom-out lento", "LE DERNIER JOUR")

# ---------------------------------------------------------------- 1 · L'ORDRE
P("N008", "capitulo", nova("I013", "A heavy old book of chronicles open on a lectern in a dim stone library, a single "
  "shaft of light falling on the pages, dust in the air, no readable letters"), "poeira na luz", "push-in lento",
  "L'ORDRE")
P("N009", "mapa", None, "nenhuma", "sombra se espalha sobre a Grande Forêt Verte (ano 1000); depois um navio chega a "
  "Mithlond e o marcador acende", "AN 1000 · LES ISTARI", nota="mapa 1 (noroeste da Terra-média, Terceira Era)")
P("N009", "pintura", nova("I014", "A single grey ship with grey sails gliding into a quiet harbour at the head of a "
  "long gulf between grey hills at dawn, mist on the water, a grey stone quay"), "névoa rasteira", "Ken Burns lento",
  "MITHLOND")
P("N010", "pintura", nova("I015", f"{GAN}, standing in a village square among a small crowd of men and elves who "
  f"listen to him, evening light, all figures small"), "poeira na luz", "travelling lento", "MESSAGERS")
CIT("N011")
P("N011", "pintura", nova("I016", "A plain wooden staff laid across a stone table beside a sheathed sword that nobody "
  "touches, in a bare stone hall lit by a single window"), "poeira na luz", "push-in lento no cajado", "INTERDIT")
P("N012", "pintura", nova("I017", f"Men kneeling in fear on a dark ash plain before {BARAD}; {EYE}"),
  "brasas + vapor/fumaça", "zoom-in lento", "FORCE · PEUR")
P("N013", "pintura", nova("I018", "On a grey seashore at dawn, a pillar of soft silver light coming down from the sky "
  "and taking the shape of a small old man with a staff, seen from behind, waves around his feet"),
  "brilho/raio de luz", "tilt-down lento da luz ao homem")
P("N013", "pintura", nova("I019", f"{GAN}, sitting hunched by a small campfire in the rain in a wild rocky land at "
  f"night, his cloak drawn tight against the cold"), "chuva fina", "push-in lento", "FAIM · FROID")
CIT("N014")
P("N015", "pintura", nova("I021", f"In a firelit hall, {GAN} stands in the background while men in front of him take "
  f"up their own shields and spears, all small figures seen from behind"), "brasas", "Ken Burns lento",
  "RÉVEILLER LES CŒURS")
P("N016", "pintura", nova("I022", "A towering being made of white and silver light standing among the stars before "
  "the Sun and Moon existed, faceless, above a dark sleeping world"), "brilho/raio de luz", "zoom-out lento",
  "PLUS ANCIEN QUE LE SOLEIL")
P("N017", "pintura", nova("I024", f"{CIR}, waiting on the grey quay of a harbour while a small, aged, grey-haired "
  f"figure in a cloak grey as ash, leaning on a staff, steps down from a grey ship"), "névoa rasteira",
  "Ken Burns lento", "OLÓRIN")
P("N018", "pintura", nova("I026", f"{SAR}, standing alone on a high balcony of black stone at dusk, looking out over "
  f"a wide valley, small figure"), "nuvens correndo", "Ken Burns lento", "SAROUMANE")
P("N019", "pintura", "I008", "brilho/raio de luz", "reenquadrado: close nos tronos", "POURQUOI ?", reuso=True)
P("N020", "pintura", nova("I029", "An army of radiant faceless figures of light and elves in white and gold armour "
  "crossing a wide sea on tall ships toward dark eastern shores, banners, seen from far away"),
  "brilho/raio de luz + nuvens correndo", "travelling lateral", "L'AUTRE MÉTHODE")
P("N021", "pintura", nova("I030", "A deep jagged chasm splitting a green valley in two at dusk, a thin stream falling "
  "into it, light breaking behind the hills"), "vapor/fumaça", "push-in lento na fenda", "NOTRE LECTURE")
P("N022", "numero", None, "nenhuma", "HUD vazio se desenha: duas colunas, linhas tracejadas", f"{HUD}")
P("N023", "pintura", nova("I031", f"In a cosy round room with a low ceiling, {GAN} sits by the hearth looking down at "
  f"a small hobbit beside him, soft warm firelight, both seen from behind"), "brasas", "push-in lento", "PAR OÙ ?")
# ---------------------------------------------------------------- 2 · PREMIÈRE VICTOIRE : UTUMNO
P("N024", "capitulo", nova("I032", "A primeval dark world of mountains and forests lit only by stars, no sun and no "
  "moon, deep blue darkness, a faint mist in the valleys"), "névoa de vale", "zoom-out lento", "PREMIÈRE VICTOIRE")
P("N025", "pintura", nova("I033", "Beside a dark starlit mountain lake in the far east, tall slender elves in simple "
  "pale garments, small figures, waking and looking up in wonder at the stars"), "névoa rasteira + brilho",
  "tilt-up lento às estrelas", "CUIVIÉNEN")
P("N025", "mapa", None, "nenhuma", "Terra-média sob as estrelas: marcador do lago a leste acende, depois a fortaleza ao "
  "norte pulsa em vermelho", "CUIVIÉNEN · UTUMNO", nota="mapa 2 (Arda antes do Sol)")
P("N027", "pintura", nova("I034", f"{MAN}, standing before the council of the Valar in a golden land lit by the "
  f"mingled silver and golden light of two great trees"), "brilho/raio de luz", "travelling lento", "MANWË")
CIT("N028")
P("N029", "pintura", nova("I035", "Tulkas the Valiant, a huge strong figure with golden hair and golden beard, "
  "unarmed, laughing with his head thrown back, seen from behind against golden light, faceless"),
  "brilho/raio de luz", "push-in rápido", "TULKAS")
P("N030", "pintura", nova("I036", "Aulë the Smith, a powerful broad figure in a dark leather apron seen from behind, "
  "standing still with his head bowed in a great forge hall under the mountains, the forge glowing"),
  "brasas", "push-in lento", "AULË")
P("N031", "pintura", nova("I037", "Small elves on the shore of a starlit lake looking north in fear, where great "
  "flashes of light like huge fires glow on the far horizon and the water trembles"), "brilho/raio de luz",
  "zoom-in lento no horizonte")
P("N032", "pintura", nova("I039", "The broken gates of an immense underground fortress in northern mountains under "
  "stars; a giant dark shadowy figure bound in heavy chains is led away by tall figures of light, all seen from very "
  "far away, the dark figure faceless"), "brilho/raio de luz + vapor", "zoom-out lento", "MELKOR ENCHAÎNÉ")
P("N033", "mapa", None, "nenhuma", "a costa se redesenha: o mar se alarga e um golfo se abre ao sul (animação de "
  "linhas de costa)", "LA FORME DU MONDE", nota="mapa 3 (Arda: o mar se alarga)")
P("N035", "pintura", "I034", "brilho/raio de luz", "reenquadrado: plano aberto do conselho", "QUE FAIRE ?", reuso=True)
P("N036", "pintura", nova("I041", "Ulmo, Lord of Waters, a colossal faceless figure rising waist-deep out of a "
  "stormy sea, his helm crested with foam and his mail shimmering like silver and green fish scales, seen from far "
  "away"), "nuvens correndo + chuva fina", "tilt-up lento", "ULMO")
P("N037", "pintura", nova("I042", "A long host of elves on foot travelling west across wide plains under the stars, "
  "small figures carrying bundles, a great mountain range ahead"), "névoa rasteira", "travelling lateral",
  "L'APPEL")
P("N037", "pintura", nova("I043", "Two great trees on a green mound in a blessed land beyond the sea, one with dark "
  "green leaves silver beneath and dew of silver light, the other with young green leaves and golden flowers "
  "spilling golden light, their lights mingling"), "brilho/raio de luz", "zoom-in lento", "VALINOR")
CIT("N038")
P("N039", "pintura", nova("I044", "Small elves hiding among rocks by a starlit lake, watching in fear as a column of "
  "radiant armoured figures of light marches north to war, seen from behind the elves"), "brilho/raio de luz",
  "Ken Burns lento", "LA COLÈRE DES DIEUX")
P("N039", "pintura", "I037", "brilho/raio de luz", "reenquadrado: close no horizonte em chamas", None, reuso=True)
P("N041", "numero", None, "nenhuma", "linha 1 acende: UTUMNO ✓ · prêmio entra contando: monde redessiné · Elfes "
  "arrachés", f"{HUD}: UTUMNO ✓ | MONDE REDESSINÉ · ELFES ARRACHÉS")
P("N042", "pintura", nova("I045", "A broken heavy iron chain lying on the floor of an empty white marble hall, a long "
  "dark shadow stretching away from it toward the open doors"), "poeira na luz", "push-in lento na corrente",
  "IL REVIENDRA")

# ---------------------------------------------------------------- 3 · DEUXIÈME VICTOIRE : LA COLÈRE
P("N043", "capitulo", nova("I046", "Three immense jagged black peaks of ash and slag wreathed in smoke rising above a "
  "dark mountain wall in the far north, a desolate plain before them"), "vapor/fumaça", "zoom-in lento",
  "DEUXIÈME VICTOIRE")
P("N044", "pintura", nova("I047", "A long line of watch-fires of elves and men on a wide plain at night, facing dark "
  "smoking mountains on the northern horizon, small figures"), "brasas", "travelling lateral", "BELERIAND")
P("N045", "pintura", nova("I049", "Eärendil the Mariner on his ship, a white-timbered ship with golden oars and sails "
  "like the silver moon, sailing a dark western sea, a brilliant white jewel bound upon his brow shining like a star, "
  "seen from far behind"),
  "brilho/raio de luz + nuvens correndo", "travelling acompanhando", "EÄRENDIL")
P("N045", "pintura", nova("I050", "The host of the West: an army of elves in white and gold armour with tall banners, "
  "radiant faceless figures of light among them, marching from great white ships onto a dark shore, seen from far "
  "behind"), "brilho/raio de luz", "Ken Burns lento", "LA GUERRE DE LA COLÈRE")
P("N046", "pintura", nova("I051", "In a storm-dark sky above three black smoking peaks, a gigantic black winged dragon "
  "falls burning out of the clouds while great eagles and a ship shining with white light fly above it, seen from "
  "far away"), "brasas + nuvens correndo", "tilt-down seguindo a queda", "LES DRAGONS")
P("N046", "pintura", nova("I052", "Three immense jagged black peaks collapsing in ruin, rock and smoke falling, a "
  "great fiery glow beneath them, seen from far away at the scale of a landscape"), "brasas + vapor/fumaça",
  "zoom-out lento", "THANGORODRIM")
P("N047", "pintura", nova("I053", "A tiny dark figure cast out through a vast dark door in the walls of the world "
  "into a starless black void, seen from very far away, faint light behind"), "brilho/raio de luz",
  "push-in lento na porta", "HORS DU MONDE")
CIT("N048")
P("N048", "pintura", nova("I054", "The sea pouring into wide green plains through broken land, whole forests and "
  "hills sinking beneath the waves, dark sky, seen from high above"), "chuva fina + nuvens correndo",
  "travelling aéreo")
P("N049", "mapa", None, "nenhuma", "Beleriand afunda: o mar avança, as Montanhas Azuis se partem, o golfo se abre; "
  "resta o Lindon", "BELERIAND SOUS LA MER", nota="mapa 4 (Beleriand, fim da Primeira Era)")
P("N050", "pintura", nova("I055", "A drowned ancient forest under clear green sea water, huge old tree trunks and "
  "roots on the sea floor, light rays coming down from the surface"), "brilho/raio de luz", "travelling lento",
  "DORIATH")
P("N050", "pintura", nova("I056", "A small rocky island alone in a grey sea, with a single tall standing stone on its "
  "top, waves breaking around it, low clouds"), "nuvens correndo", "push-in lento", "TOL MORWEN")
P("N052", "pintura", nova("I058", "A hooded dark figure slipping away alone through a ruined smoking land at night, "
  "seen small from far behind, heading east"), "vapor/fumaça", "travelling acompanhando", "IL S'ÉCHAPPE")
P("N053", "pintura", nova("I059", f"{SAU2} standing on a hill at night looking east toward dark mountains of "
  f"Middle-earth, a faint red glow on the horizon"), "brasas", "push-in rápido", "SAURON")
P("N054", "pintura", "I052", "brasas + vapor/fumaça", "reenquadrado: plano aberto, ruína", None, reuso=True)
P("N055", "numero", None, "nenhuma", "linha 2 acende: COLÈRE ✓ · prêmio conta: Beleriand sous la mer · Sauron libre",
  f"{HUD}: COLÈRE ✓ | BELERIAND ENGLOUTI · SAURON LIBRE")

# ---------------------------------------------------------------- 4 · TROISIÈME VICTOIRE : NÚMENOR
P("N057", "capitulo", nova("I060", f"{NUM}, seen from high above in golden sunlight, green and fertile, small white "
  f"towns, the sea all around"), "nuvens correndo", "zoom-in lento até a montanha", "TROISIÈME VICTOIRE")
P("N057", "mapa", None, "nenhuma", "a ilha-estrela surge no mar entre a Terra-média e Aman; a montanha central acende",
  "NÚMENOR", nota="mapa 5 (Segunda Era)")
P("N058", "pintura", nova("I061", "A great harbour city of white stone with tall towers on a green coast, many large "
  "ships with white sails in the bay, golden afternoon light"), "pássaros cruzando", "travelling lateral",
  "ROIS DE LA MER")
P("N058", "pintura", nova("I062", "Inside a volcanic chamber lit by fire, a dark gauntleted hand holding up a small "
  "plain gold ring glowing with heat over a fiery chasm, only the hand visible"), "brasas", "push-in lento no anel",
  "L'ANNEAU")
P("N059", "pintura", nova("I063", f"{ARP}, seated on a high golden throne at the end of a vast white marble hall, "
  f"seen from the far end of the hall"), "poeira na luz", "push-in lento", "AR-PHARAZÔN")
P("N060", "pintura", nova("I065", "A vast fleet of tall Númenórean ships with white and gold sails crossing the sea "
  "toward a dark coast, hundreds of ships to the horizon"), "nuvens correndo", "travelling aéreo", "LA FLOTTE")
P("N061", "pintura", nova("I067", "A shining host of men with banners arrayed on a green hill under the sun, a "
  "pavilion and a throne at the top, the tents of the host ranged all around in blue, gold and white like a field "
  "of tall flowers, seen from far away"), "brilho/raio de luz", "zoom-out rápido", "IL GAGNE")
CIT("N062")
P("N063", "pintura", nova("I069", f"{SAU2} approaching on foot a vast shining host of men in silver mail arrayed "
  f"around a pavilion and throne on a hill, tents of blue, gold and white all around, the lone dark figure tiny before them, seen from far away"),
  "poeira na luz", "push-in lento", "SANS BATAILLE")
P("N064", "pintura", nova("I070", f"Seen from far behind a great host of men, {SAU2} bows low before "
  f"{ARP} seated on a throne before his pavilion at the top of a hill, tents of blue, gold and white around"), "brilho/raio de luz", "zoom-in lento", "À GENOUX")
P("N065", "pintura", nova("I071", f"{SAU2} standing on the deck of a great Númenórean ship among guards in shining "
  f"mail, sailing west across the sea"), "nuvens correndo", "travelling acompanhando", "OTAGE")
P("N066", "pintura", nova("I072", "A lone hooded dark figure standing at the prow of a great ship at sunset, seen "
  "from behind, looking toward a green island with a tall mountain on the horizon"), "nuvens correndo",
  "push-in lento", "AVEC JOIE")
P("N067", "pintura", nova("I073", f"In a dim golden throne hall, a hooded dark counsellor leans to whisper beside "
  f"{ARP} on his throne, both seen from behind, long shadows"), "poeira na luz", "push-in lento", "CONSEILLER")
P("N067", "pintura", nova("I074", "A huge dark domed temple of black stone on a hill above a white city, thick smoke "
  "rising from its roof into a dark sky"), "vapor/fumaça", "tilt-up lento à fumaça", "MENSONGES")
P("N068", "mapa", None, "nenhuma", "rota da frota se desenha da ilha para o oeste rumo a Aman; navios avançam em "
  "pontos", "CAP À L'OUEST", nota="mapa 6 (Segunda Era: frota contra Aman)")
P("N068", "pintura", nova("I075", "An immense armada sailing west under a red sky, so many ships that their masts "
  "look like a forest upon the hills, sails of gold and black"), "nuvens correndo", "travelling lateral",
  "VERS AMAN")
P("N069", "pintura", nova("I076", "Over a green island at sunset, enormous clouds shaped like great eagles with "
  "wings spread across the whole sky, lit red by the setting sun, small towns below"), "nuvens correndo",
  "tilt-up lento", "LES AIGLES DE L'OUEST")
CIT("N070")
P("N070", "pintura", nova("I077", f"{MAN}, standing alone on the snowy summit of the highest mountain above the "
  f"clouds, lifting his hands toward a single shaft of pure white light coming down from the stars"),
  "brilho/raio de luz", "tilt-up lento")
P("N071", "pintura", nova("I078", "A great chasm opening in the middle of the ocean, a vast fleet of ships tilting "
  "and falling into it, waters roaring down, seen from far away"), "chuva fina + vapor", "zoom-in lento")
P("N071", "pintura", nova("I079", "A huge wave, green and cold and plumed with foam, climbing the slopes of a lone "
  "tall sacred mountain on an island under a dark storm sky, seen from far away"), "chuva fina + nuvens correndo",
  "tilt-up seguindo a onda", "LA VAGUE")
P("N072", "numero", None, "nenhuma", "linha 3 acende: NÚMENOR ✓ · prêmio conta: île engloutie · monde changé · "
  "Sauron s'en sort", f"{HUD}: NÚMENOR ✓ | ÎLE ENGLOUTIE · MONDE CHANGÉ")
P("N072b", "pintura", nova("I080", f"The siege of a black fortress: a great host of elves and men with tall banners "
  f"camped on an ash plain before {BARAD}, seen from far away, no fighting shown"), "vapor/fumaça + brasas",
  "travelling lateral", "LA DERNIÈRE ALLIANCE")
P("N072b", "pintura", nova("I081", "A man in dark armour seen from behind on a slope of a smoking mountain, holding the "
  "hilt-shard of a broken sword in one hand and looking down at a small plain gold ring in his other hand"),
  "vapor/fumaça", "push-in lento no anel", "ISILDUR")
P("N072c", "pintura", nova("I082", "A small plain gold ring resting in an open man's palm in deep shadow, a faint warm "
  "glint on it, only the hand visible"), "poeira na luz", "push-in lento", "CHANGÉ DE MAIN")

# ---------------------------------------------------------------- 5 · LES ERREURS D'AUTREFOIS
P("N073", "capitulo", "I013", "poeira na luz", "reenquadrado: close nas páginas", "LES ERREURS D'AUTREFOIS", reuso=True)
CIT("N074")
P("N075", "pintura", nova("I083", "Elves dwelling in a radiant land behind an immense wall of the highest snowy "
  "mountains, bathed in silver and golden light, the dark sea outside the wall, seen from far above"),
  "brilho/raio de luz", "zoom-out lento", "GARDER · ISOLER")
P("N076", "pintura", "I044", "brilho/raio de luz", "reenquadrado: close nos elfos escondidos", "POUR LEUR BIEN",
  reuso=True)
P("N077", "numero", None, "nenhuma", "HUD completo: as 3 linhas acendem juntas e uma seta desce por todas",
  f"{HUD}: UTUMNO · COLÈRE · NÚMENOR → MÊME PENTE")
P("N078", "pintura", nova("I084", "Five small grey ships sailing east across a wide calm sea at dawn, far apart from "
  "one another at different distances, each alone"), "névoa rasteira", "travelling lateral", "CINQ VIEILLARDS")
P("N079", "pintura", "I024", "névoa rasteira", "reenquadrado: plano mais aberto", None, reuso=True)
P("N079", "pintura", nova("I085", f"{CIR}, standing very tall on the end of a grey stone quay, gazing at a small "
  f"grey-cloaked old man before him, grey ships behind them, silver morning light"), "névoa rasteira",
  "Ken Burns lento", "CÍRDAN")
P("N080", "pintura", nova("I086", f"On a grey quay, {CIR} holds out his closed hand to a small aged grey-cloaked "
  f"figure with a staff, nothing visible in the hand, both seen in far profile"), "névoa rasteira",
  "push-in lento nas mãos", "LE PLUS SAGE")
CIT("N081")
P("N081", "pintura", nova("I087", "Two hands in grey sleeves, one old and one older, meeting as one closes over a "
  "small hidden object, a faint warm light escaping between the fingers, nothing visible inside"),
  "brilho/raio de luz", "push-in lento", "UN ANNEAU")
P("N082", "pintura", nova("I088", f"{GAN}, walking away from a grey harbour up a road into green hills, one hand "
  f"closed at his side"), "nuvens correndo", "zoom-out lento", "NE JAMAIS DOMINER")
P("N083", "pintura", "I011", "poeira na luz", "reenquadrado: close no braço erguido", "LES SAGES", reuso=True)

# ---------------------------------------------------------------- 6 · DOL GULDUR
P("N084", "capitulo", nova("I089", f"{DOLG}, seen from a distance at dusk, a dark cloud hanging over it"),
  "névoa esverdeada + nuvens correndo", "push-in lento", "DOL GULDUR")
P("N084", "pintura", nova("I090", "Deep inside a dark, oppressive forest: huge black-trunked trees, thick cobwebs "
  "between them, black squirrels, a faint path, almost no light"), "névoa esverdeada", "travelling para dentro",
  "GRAND'PEUR")
P("N085", "numero", None, "nenhuma", "contador de anos gira: 2063 (sombra recua) → paix vigilante → 2850 (Gandalf "
  "volta)", "2063 → 2850")
P("N085", "pintura", nova("I091", f"{GAN}, alone and in secret, creeping between black tree trunks at night toward "
  f"a dark fortress on a bare hill, faint moonlight"), "névoa esverdeada + halo da lua", "travelling acompanhando",
  "SEUL, EN SECRET")
P("N086", "pintura", nova("I092", f"In the dark vaulted halls of a black fortress, {GAN} stands small in a doorway, "
  f"facing a vast darkness where a faint red fiery glow like an eye hangs in the shadow, no figure"),
  "vapor/fumaça", "push-in lento na sombra", "LE NÉCROMANCIEN")
P("N086", "pintura", nova("I093", f"The White Council in a high hall with tall windows: {GAN} stands making his "
  f"case before the seated Wise, elves and a white-robed wizard at the head, all small figures"),
  "poeira na luz", "travelling lento", "2851")
P("N087", "pintura", nova("I094", f"{SAR}, seated at the head of a long council table, raising one hand to silence "
  f"the others, seen in far profile"), "poeira na luz", "push-in lento", "NON")
P("N088", "pintura", nova("I095", f"A wide marshland of tall reeds and yellow irises beside a great river at dusk, a few "
  f"cloaked watchers searching among the pools, and far away on a low rise {SAR}, watching"), "névoa rasteira", "Ken Burns lento", "L'ANNEAU ?")
P("N089", "mapa", None, "nenhuma", "rota se desenha do Condado à Montanha Solitaire (13 nains + 1 hobbit); marcador "
  "pisca sob as Montanhas de Brume", "LA MONTAGNE SOLITAIRE", nota="mapa 7 (Terceira Era, 2941)")
P("N090", "numero", None, "nenhuma", "contador gira de 2851 até 2941 (90 anos)", "2851 → 2941")
P("N091", "pintura", nova("I096", f"A great burst of white light breaking over {DOLG}, the darkness and shadows "
  f"fleeing from the hill like smoke, seen from far away"), "brilho/raio de luz + vapor", "zoom-out rápido",
  "LA FORCE A GAGNÉ")
CIT("N092")
P("N092", "pintura", "I089", "névoa esverdeada", "reenquadrado: plano aberto", None, reuso=True)
P("N093", "mapa", None, "nenhuma", "seta da sombra sai de Dol Guldur e corre até Mordor; a torre negra se ergue no "
  "mapa", "DOL GULDUR → MORDOR", nota="mapa 8 (Terceira Era: Sauron muda de casa)")
P("N094", "pintura", nova("I097", f"{BARAD} being rebuilt, scaffolds of iron and fires all around; {EYE}"),
  "brasas + vapor/fumaça", "tilt-up lento", "CHANGÉ D'ADRESSE")
P("N095", "pintura", nova("I098", "In a pitch-dark stone tunnel deep under the mountains, a small hobbit seen from "
  "behind, on hands and knees, finds a small plain gold ring on the rocky floor, a faint glint the only light"),
  "névoa rasteira", "push-in lento", "BILBON")
P("N096", "pintura", nova("I100", "A tiny hobbit silhouette walking through a vast dark stone tunnel toward a faint "
  "distant light, seen from behind"), "poeira na luz", "push-in lento", "TOUT BASCULE")
CIT("N097")
P("N098", "pintura", nova("I101", "A small plain gold ring lying in an old man's open palm, a grey wool sleeve at the "
  "wrist, warm hearth light, only the hand visible"), "brasas", "push-in lento no anel", "DANS SA MAIN")

# ---------------------------------------------------------------- 7 · LE PIÈGE DE LA PITIÉ
P("N099", "capitulo", nova("I102", "A cosy hobbit study inside a hill, panelled wood, a round window with its shutters "
  "closed, thin lines of morning sunlight through the cracks, an armchair, a pipe on a table"), "poeira na luz",
  "push-in lento", "LE PIÈGE")
P("N099", "pintura", nova("I103", f"By day in a hobbit study darkened by closed shutters and drawn curtains, {FRO}, holds out a small plain gold "
  f"ring on his open palm toward {GAN} seated in an armchair"), "brasas", "push-in lento", "PRENEZ-LE")
CIT("N100")
P("N100", "pintura", nova("I104", f"In a dim hobbit study, {GAN} rises to his full height from his chair, his shadow "
  f"suddenly huge on the wall, a small hobbit shrinking back, both seen from behind"), "brasas",
  "zoom-out rápido", "NE ME TENTEZ PAS")
P("N100", "pintura", nova("I105", f"{GAN} at a round hobbit window throwing open the wooden shutters, bright sunlight "
  f"flooding into the dim study, seen from behind"), "brilho/raio de luz", "push-in lento na luz")
P("N101", "pintura", "I022", "brilho/raio de luz", "reenquadrado: close na luz", "PITIÉ · FORCE", reuso=True)
P("N102", "pintura", nova("I107", f"{GAN}, sitting alone by a cold fireplace in a dim room, head bowed, his hat on "
  f"his knees, seen from behind"), "poeira na luz", "push-in lento", "LA MÊME PENTE")
CIT("N103")
P("N103", "pintura", nova("I108", f"Nienna, a tall grey-hooded and grey-robed woman of sorrow, seen from behind at "
  f"a window of a lonely house on the western edge of the world looking out on dark seas, and beside her {OLO}, "
  f"listening"), "chuva fina", "Ken Burns lento", "NIENNA")
P("N104", "pintura", nova("I109", f"{FRO}, setting out alone along a green lane at autumn dusk with a heavy pack on "
  f"his back, a round green door in a hill behind him"), "folhas caindo", "zoom-out lento", "LA PATIENCE")
P("N105", "pintura", nova("I110", f"In a dark hall where people sit in despair, {OLO} walks unseen among them, and "
  f"where he passes they lift their heads toward a soft growing light"), "brilho/raio de luz", "travelling lento",
  "SE RÉVEILLER")
P("N106", "pintura", "I094", "poeira na luz", "reenquadrado: plano aberto", "2851", reuso=True)
# ---------------------------------------------------------------- 8 · CELUI QUI A DÉSOBÉI
P("N107", "capitulo", nova("I111", "Orthanc, a tall tower of gleaming black stone made of four mighty fused piers "
  "rising from a rocky ring, with four sharp horn-like pinnacles at the summit, a small white-robed figure on top, "
  "at dusk (not a smooth prism, not a spiky film tower)"), "nuvens correndo", "tilt-up lento",
  "CELUI QUI A DÉSOBÉI")
P("N107", "pintura", nova("I112", f"{SAR}, seen from behind in a high stone study full of books, scrolls and "
  f"diagrams of rings by lamplight"), "poeira na luz", "travelling lento", "LE PLUS SAVANT")
P("N108", "pintura", nova("I113", f"{SAR}, seen from behind, bending over a smooth dark crystal globe in a dim "
  f"stone chamber, the globe glowing with a heart of fire deep inside"), "brasas", "push-in lento no globo", "L'ENVIE")
CIT("N109")
P("N109", "pintura", nova("I115", f"{SAR} seen from behind in a dark stone hall, his white robes now shimmering with "
  f"many changing colours as he moves"), "brilho/raio de luz", "push-in lento", "ÉPRIS DE PUISSANCE")
P("N110", "numero", None, "nenhuma", "HUD volta: as 3 linhas piscam e um rótulo entra: SAROUMANE = L'ANCIENNE MÉTHODE",
  f"{HUD}: SAROUMANE → L'ANCIENNE MÉTHODE")
P("N111", "pintura", "I095", "névoa rasteira", "reenquadrado: close nos juncos", "2851", reuso=True)
P("N112", "pintura", "I096", "brilho/raio de luz + vapor", "reenquadrado: close na luz", "2941", reuso=True)
P("N112", "pintura", nova("I116", "A wide river flowing past reed beds at dusk, a dark forest close on the eastern "
  "bank, mist on the water"), "névoa rasteira", "travelling lateral", "TROP PRÈS DU FLEUVE")
# ---------------------------------------------------------------- 9 · L'INTENDANT
P("N114", "capitulo", nova("I117", f"{TIRITH}, at dusk with a dark sky rolling in from the east"),
  "nuvens correndo", "zoom-in lento", "L'INTENDANT")
P("N114", "pintura", nova("I118", f"A great hall with monoliths of black marble, dull gold vaulting, and an empty high "
  f"throne on a dais of many steps under a marble canopy shaped like a crowned helm; on the lowest step an old lord "
  f"sits in a stone chair, black and unadorned, and {GANW} stands before him"),
  "poeira na luz", "travelling lento", "DENETHOR")
P("N115", "pintura", nova("I119", "Denethor, Steward of Gondor, a proud old man of noble bearing with a long carved "
  "face in shadow, seated in a black unadorned stone chair, seen in far profile, holding a white staff with a golden "
  "knob"), "poeira na luz", "push-in lento", "SOUPÇONS")
P("N116", "pintura", nova("I120", f"{GANW}, standing in a great dim stone hall facing a seated old lord, both small, "
  f"tall pillars around"), "brilho/raio de luz", "push-in lento", "AUCUN ROYAUME")
CIT("N117")
P("N117", "pintura", nova("I122", "A courtyard of white stone at dawn with a fountain and a withered dead white tree "
  "in the middle, a pale light rising on the horizon"), "brilho/raio de luz", "push-in lento", "DES FLEURS ET DES FRUITS")
P("N118", "pintura", "I063", "poeira na luz", "reenquadrado: close no trono", "INTENDANT · PAS ROI", reuso=True)
P("N119", "pintura", "I010", "poeira na luz", "reenquadrado: close na mão fechada", None, reuso=True)
P("N120", "pintura", nova("I123", f"The Grey Havens at dawn: a white ship at a grey stone quay in a gulf between grey "
  f"hills, a great grey horse on the quay and beside it {GANW}, waiting; {FRO}, walks toward him; all small"),
  "névoa rasteira", "Ken Burns lento", "LES HAVRES GRIS")
P("N120", "pintura", "I085", "névoa rasteira", "reenquadrado: close em Círdan", None, reuso=True)
P("N121", "pintura", nova("I124", "Narya, the Ring of Fire: an old man's hand in a white sleeve wearing a gold ring set "
  "with a stone red as fire, worn openly, glowing softly in the dawn light by the sea, only the hand visible"),
  "brilho/raio de luz", "push-in lento no anel", "NARYA")
P("N122", "pintura", "I012", "névoa rasteira", "reenquadrado: close no navio", "L'ANNEAU DU FEU", reuso=True)
CIT("N123")
P("N124", "pintura", "I070", "brilho/raio de luz", "reenquadrado: close na figura ajoelhada", None, reuso=True)
P("N124", "pintura", "I088", "nuvens correndo", "reenquadrado: plano aberto", "LA QUATRIÈME MÉTHODE", reuso=True)
P("N125", "numero", None, "nenhuma", "HUD final: 3 linhas ✓ com o preço contado; a 4ª linha « GANDALF » fica vazia de "
  "propósito", f"{HUD}: 3 VICTOIRES · 3 MONDES BRISÉS · GANDALF —")
P("N125", "pintura", "I054", "chuva fina + nuvens correndo", "reenquadrado: plano aberto", "UNE ERREUR", reuso=True)
P("N126", "pintura", nova("I125", f"{GAN} walking at sunset on a country road with four small hobbits beside him, "
  f"all seen from behind"), "folhas caindo", "travelling acompanhando", "DES HOBBITS")
P("N127", "pintura", nova("I126", "A grey volcanic cone with a winding road spiralling up its sides, erupting with "
  "fire and smoke against a dark sky, rivers of fire on its slopes, great eagles flying in the distance"),
  "brasas + vapor/fumaça", "zoom-out lento", "DÉTRUIT")
P("N127", "pintura", nova("I127", "Two tiny hobbits lying side by side on a rocky slope amid ash and smoke, seen from "
  "very far away, while great eagles descend toward them through the fiery sky"), "brasas + nuvens correndo",
  "push-in lento", "LES PLUS FAIBLES")
# ---------------------------------------------------------------- 10 · FECHO
P("N128", "capitulo", nova("I128", "A golden wood of immense trees with smooth silver-grey bark and golden leaves, "
  "golden leaves carpeting the ground, soft light"), "folhas caindo", "travelling lento",
  "APRÈS L'ANNEAU · PROCHAIN ÉPISODE")
P("N128", "pintura", nova("I129", "Galadriel, a tall elf-lady in white with long golden hair, seen from behind "
  "standing beside a wide and shallow silver basin on a low pedestal carved like a branching tree, in a "
  "deep green hollow among silver-barked trees at night, a small hobbit before "
  "her holding out his hand"), "brilho/raio de luz", "push-in lento", "ELLE AUSSI")
P("N129", "pintura", nova("I130", "A wide and shallow silver basin on a low pedestal carved like a branching tree, a silver ewer beside it, in a deep green hollow under stars, tall "
  "silver-barked trees around, the surface of the water shining like starlight"), "brilho/raio de luz",
  "push-in lento na água", "GALADRIEL")
P("N130", "pintura", "I001", "nuvens correndo", "reenquadrado: close no mago", "VOTRE VERDICT ?", reuso=True)


# ---------------------------------------------------------------- revisão de lore r1 (12/12/2026)
# Pontos válidos do juiz (lore/r1-*/LORE-PROMPTS.md, Haiku) aplicados à mão; os pedidos de "mostrar tudo da ficha em
# todo plano" foram ignorados. Estes prompts substituem os de cima (fonte única = este arquivo).
GAN_C = ("Gandalf the Grey, a small old man seen from behind, his tall pointed blue hat with a wide brim clearly visible, "
         "long grey cloak, silver scarf, long white beard visible at the side, immense black boots, leaning on a "
         "wooden staff, face not visible")
HAVEN = ("the Grey Havens: a grey stone quay at the head of a long narrow firth enclosed by grey hills, grey ships, "
         "pale grey-silver light")
BARAD_C = ("Barad-dûr, an immense black fortress of many towers and battlements on a spur of dark mountains, its topmost "
           "tower crowned with cruel pinnacles like an iron crown, under ash-grey skies (no single thin tower)")
MORG = ("a giant dark figure like a tower in black armour with an iron crown, utterly faceless, seen from very far away")
HOBB = "a small hobbit about three feet tall with curly brown hair and large bare feet covered in curly brown hair"
VALMAR = ("near the golden gates of Valmar, a city of silver domes and bells, on a wide fertile plain below the immense "
          "snowy wall of the Pelóri mountains")
R1 = {
 "I001": f"{GAN_C}, walking alone on a long empty road across wild grey moorland at dusk under a vast stormy sky",
 "I002": f"{CIR}, standing on {HAVEN} at dawn, watching a small aged grey-haired figure in an ash-grey cloak with a "
         f"tall pointed blue hat, leaning on a staff, walk up alone from a grey ship",
 "I003": f"{GAN_C}, a tiny figure on a hilltop facing a far horizon of black jagged mountains under a red-glowing "
         f"sky; {EYE}",
 "I004": "The host of the Valar in the War of Wrath: far away, a vast army of tall elves in pale armour marching "
         "under white banners toward three immense black smoking peaks in the north, radiant faceless figures of "
         "light among them, great eagles in the dark sky, battle only suggested at the scale of a landscape",
 "I005": "The drowning of Beleriand: a range of tall blue mountains split open by a great gap and the sea rushing in "
         "through it, flooding a vast green land of forests and hills, cliffs collapsing, seen from high above under "
         "a stormy twilight",
 "I006": "A mountainous green wave crowned with foam rising over a harbour city of tall pale stone towers with golden "
         "roofs and gardens, behind it a lone tall steep mountain with a bare open summit, dark storm sky, seen from "
         "far away, no people visible",
 "I007": f"{NUM}, its bare open summit with no building; beside the mountain a stone city with towers on a hill; seen "
         f"from very high above, the whole island sinking into a vast whirlpool abyss opening in the dark sea under a storm",
 "I008": f"{VALAR}, seated in a great ring of thrones of council in the open air {VALMAR}, golden light, seen from far away",
 "I010": "An old man's hand in a long grey woollen cloak sleeve closed into a loose fist resting on the knob of a plain "
         "wooden staff, the end of a silver scarf hanging beside it, nothing visible in the hand, warm firelight, only "
         "the hand and sleeve visible",
 "I012": f"{HAVEN} at dusk: a tall white ship moored at the quay, a small old figure robed in white walking toward it "
         f"beside a great grey horse, seen from behind, one hand closed at his side, nothing visible in the hand",
 "I014": "A single grey ship with grey sails gliding toward a grey stone quay at the head of a long narrow firth "
         "enclosed by grey hills at dawn, mist on the water, one small grey-cloaked passenger standing at the prow",
 "I015": f"{GAN_C}, standing in a village square among a small crowd of men and elves who listen to him, evening "
         f"light, all figures small",
 "I018": f"On a grey pebble shore at dawn, an old man stepping wearily out of a small grey boat into the shallow "
         f"waves, cloak soaked and clinging, leaning on a plain staff, an ordinary mortal body tired and cold, seen "
         f"from behind, a grey harbour far away",
 "I019": f"{GAN_C}, sitting hunched by a small campfire in cold rain in a wild rocky land at night, his cloak drawn "
         f"tight against the cold",
 "I021": f"In a firelit hall, {GAN_C}, stands in the background while men in front of him take up their own shields "
         f"and spears, all small figures seen from behind",
 "I022": f"{OLO}, before he became Gandalf: a towering being of silver-white light standing among the stars before "
         f"the Sun and Moon existed, above a dark sleeping world",
 "I024": f"{CIR}, waiting on {HAVEN}, while a small aged grey-haired figure in a cloak grey as ash, with a tall "
         f"pointed blue hat, leaning on a staff, steps down from a grey ship; both seen from behind",
 "I026": "Saruman the White, a tall old wizard in white robes, long white hair and beard with a few black strands, "
         "standing alone on a high rocky ledge at dusk looking out over a wide valley, small figure seen from behind",
 "I029": "The host of the Valar sailing to war: tall white ships carrying an army of elves in white and gold armour "
         "under white banners, radiant faceless figures of light among them, crossing a wide sea toward dark eastern "
         "shores, seen from far away",
 "I031": f"In a cosy panelled hobbit room with a round window and low ceiling, {GAN_C}, sits by the hearth looking "
         f"down at {HOBB}, soft firelight, both seen from behind",
 "I034": f"{MAN}, standing before the other Valar, faceless figures of light seated in a ring of thrones {VALMAR}, "
         f"under the mingled silver and golden light of two great trees",
 "I035": "Tulkas the Valiant, a huge strong figure on foot with golden hair and golden beard and ruddy skin, unarmed, "
         "laughing with his head thrown back, seen from behind against golden light, faceless, no horse, no weapon",
 "I037": "Under a sky of stars only, with no sun and no moon, small elves in simple pale garments on the shore of a "
         "dark lake looking north in fear, where great flashes of light like huge fires glow on the far horizon; the "
         "lake water trembles and the ground shakes",
 "I039": f"Under starlight, the broken gates and unroofed halls of an immense underground fortress beneath dark "
         f"northern mountains; {MORG}, bound in a huge chain, is led away by tall faceless figures of light",
 "I042": "The Great Journey: a long host of elves in simple garments travelling west on foot across wide plains "
         "under the stars only, carrying bundles, a great mountain range ahead, small figures",
 "I043": "The Two Trees of Valinor on the green mound of Ezellohar before the golden gates of Valmar: Telperion with "
         "dark green leaves silver beneath and dew of silver light, Laurelin with young green leaves and golden "
         "flowers spilling golden light, their lights mingling over a fertile plain below the snowy Pelóri",
 "I044": "Under starlight, small elves in simple garments hiding among rocks by a dark lake, watching in fear as a "
         "column of radiant faceless figures of light marches north to war, seen from behind the elves",
 "I046": "The three immense jagged black peaks of Thangorodrim, made of ash and slag and wreathed in smoke, rising "
         "above a dark mountain wall in the far north, a desolate plain before them",
 "I047": "During the long siege of the north, a line of watch-fires of elves and men on a wide plain at night facing "
         "three black smoking peaks on the northern horizon, small figures",
 "I049": "Eärendil the Mariner at the prow of his white-timbered ship with golden oars and sails like the silver "
         "moon, the Silmaril bound upon his brow shining with white-gold light like a star, sailing a dark western "
         "sea, seen from far behind",
 "I050": "The host of the West landing for the War of Wrath and marching north across broken grey lands: an army of elves in white and gold armour under white "
         "banners stepping from tall white ships onto a dark shore, radiant faceless figures of light among them, "
         "seen from far behind",
 "I051": "In a storm-dark sky above three black smoking peaks, a gigantic black winged dragon falls burning from the "
         "clouds, while Thorondor and the great eagles and a ship shining with white flame fly above it, seen from "
         "far away",
 "I052": "The three immense black peaks of Thangorodrim breaking and collapsing under the fallen body of a gigantic "
         "black dragon, rock and smoke pouring down, fiery glow beneath, seen from far away at the scale of a landscape",
 "I053": f"Beyond the edge of the world, {MORG}, his hands burned black, a vast black shield at his side, is thrust out through a vast dark door in the walls of the world into "
         f"a starless black void, tiny in the frame, faint white light behind",
 "I054": "The sea pouring into the green plains of Beleriand through a great gap broken in the blue mountains, whole "
         "forests and hills sinking beneath the waves, dark sky, seen from high above",
 "I055": "The drowned forest of Doriath: huge ancient beech and oak trunks and roots standing on the sea floor under "
         "clear green water, light rays coming down from the surface",
 "I058": "At the end of the First Age, a tall hooded figure of fair bearing slipping away alone through a ruined "
         "smoking land at night, seen small from far behind, heading east, face not visible",
 "I061": "Númenor at its height: a great harbour city of pale stone with tall towers on a green coast, many large "
         "ships with white sails in the bay, a lone tall steep mountain far inland, golden afternoon light",
 "I062": "Inside the fire-lit chamber of a volcano, a hand in a dark sleeve holding up a small plain gold ring "
         "without any stone, glowing with heat over a fiery chasm, only the hand visible",
 "I063": f"{ARP}, seated on a high throne at the end of a vast pale marble hall in Armenelos, seen from the far end "
         f"of the hall, his posture tense with anger",
 "I065": "A vast fleet of tall Númenórean ships with white sails crossing the sea toward a dark coast, hundreds of "
         "ships to the horizon",
 "I067": "On a hill in an empty land near a great haven, the shining host of Númenor with banners; at the top a "
         "pavilion and a throne, the tents of the host ranged all around in blue, gold and white like a field of tall "
         "flowers, seen from far away",
 "I069": f"{SAU2}, approaching alone on foot a hill where {ARP} sits on a throne before his pavilion, the shining "
         f"host of Númenor in silver mail and tents of blue, gold and white all around, the lone figure tiny",
 "I070": f"Seen from far behind the host of Númenor, {SAU2}, bows low in submission before {ARP} seated on a throne "
         f"before his pavilion at the top of a hill, tents of blue, gold and white around like a field of flowers",
 "I071": f"{SAU2}, standing on the deck of a great Númenórean ship among guards in shining mail, sailing west across "
         f"the sea",
 "I072": f"{SAU2}, standing at the prow of a great ship at sunset, seen from behind, looking toward a green island "
         f"with a lone tall steep mountain on the horizon",
 "I073": f"In a dim golden throne hall in Armenelos, {SAU2}, leans to whisper beside {ARP} on his throne, both seen "
         f"from behind, long shadows",
 "I074": "A colossal temple raised by Sauron on the hill in the midst of the golden city of Armenelos: a circular "
         "building with walls of enormous thickness and a great silver-grey dome, thick black smoke rising from its "
         "roof into a dark sky, the stone city with golden roofs below",
 "I075": "The armada of Ar-Pharazôn sailing west under a red sky, so many ships that their masts look like a forest "
         "upon the mountains and their sails like a brooding cloud, banners golden and black",
 "I076": "Over the island of Númenor at sunset, enormous clouds shaped like eagles with pinions spread to the north "
         "and the south across the whole sky, lit red, lightning beneath their wings; below, a stone city on a hill "
         "beside a lone tall steep mountain",
 "I077": f"{MAN}, standing alone on the snowy summit of the highest mountain above the clouds, lifting his hands "
         f"toward a single shaft of pure white light coming down from beyond the stars (no figure in the light)",
 "I078": "A great chasm opening in the middle of the ocean between an island and a far western shore, the fleet of "
         "Númenor tilting and falling into it, waters roaring down as cataracts with smoke rising to heaven, seen "
         "from far away",
 "I079": "The Meneltarma, a lone tall steep mountain with a bare open summit and no building, at the centre of an "
         "island, as a huge wave, green and cold and plumed with foam, climbs its slopes under a dark storm sky, "
         "seen from far away",
 "I080": f"The siege of the Last Alliance: a great host of elves and men with tall banners camped on an ash plain "
         f"before {BARAD_C}, seen from far away, no fighting shown",
 "I081": "Isildur, a tall man in dark armour seen from behind on the slope of a smoking mountain, holding the "
         "hilt-shard of a broken sword in one hand and looking down at a small plain gold ring in his other hand, a "
         "black tower far in the background",
 "I083": f"Elves dwelling in Valinor, a radiant land behind the immense snowy wall of the Pelóri mountains, bathed in "
         f"silver and golden light, the city of Valmar with silver domes on the plain, the dark sea outside the wall, "
         f"seen from far above",
 "I084": "The five wizards coming from the West: five small grey ships sailing east across a wide calm sea at dawn, "
         "far apart from one another at different distances, each alone, each with one small cloaked old traveller",
 "I085": f"{CIR}, standing very tall at the end of {HAVEN}, gazing at a small aged grey-cloaked old man with a tall "
         f"pointed blue hat and a staff before him, silver morning light",
 "I086": f"On {HAVEN}, {CIR} holds out his closed hand to a small aged grey-cloaked figure with a tall pointed blue "
         f"hat and a staff, nothing visible in the hand, both seen in far profile",
 "I087": "Two hands in grey sleeves, one old and one older, meeting as one closes over a small hidden object, a faint "
         "warm light escaping between the fingers, nothing visible inside",
 "I088": f"{GAN_C}, walking away from a grey harbour up a road into green hills, one hand closed at his side",
 "I090": "Deep inside a dark, oppressive forest: huge black-trunked trees, thick cobwebs between them, black "
         "squirrels, a faint path, almost no light, and far away between the trunks the shape of a dark hill",
 "I091": f"{GAN_C}, alone and in secret, creeping between black cobwebbed tree trunks of a dark forest at night "
         f"toward a dark fortress on a bare hill, faint moonlight",
 "I092": f"Deep in the dark pits beneath a fortress on a hill in a dark forest, {GAN_C}, stands small in a doorway "
         f"facing a vast darkness where a faint red fiery glow like an eye hangs in the shadow, no figure",
 "I093": f"The White Council in a high hall with tall windows: {GAN_C}, stands making his case before the seated "
         f"Wise: tall noble elf lords and an elf lady in white, and at the head of the table Saruman the White in "
         f"white robes; all small figures",
 "I094": f"{SAR}, seated at the head of a long council table, raising one hand to silence the others; tall noble elf "
         f"lords and a small grey wizard with a blue hat sit along the table; far profile",
 "I095": f"A wide marshland of tall reeds and yellow irises on the bank of a great river at dusk, a dark forest on "
         f"the far side, a few cloaked watchers searching among the pools, and far away on a low rise {SAR}, watching",
 "I096": "A great burst of white light breaking over a dark fortress on a bare hill rising out of a dense dark "
         "forest, the darkness fleeing from the hill eastward like smoke, seen from far away",
 "I097": f"{BARAD_C}, being raised again, iron scaffolds and fires all around; {EYE}",
 "I098": f"In a pitch-dark stone tunnel deep under the mountains, {HOBB}, seen from behind on hands and knees, finds a "
         f"small plain gold ring on the rocky floor, a faint glint the only light",
 "I100": f"A tiny silhouette of {HOBB}, walking through a vast dark stone tunnel under the mountains toward a faint "
         f"distant light, seen from behind",
 "I101": "A small plain gold ring without any stone lying in an old man's open palm, a long grey woollen cloak sleeve "
         "at the wrist, warm daylight, only the hand visible",
 "I102": "A cosy hobbit study inside a hill by day: panelled wooden walls, a round window with its shutters closed "
         "from outside and the curtains drawn, thin lines of sunlight at the edges, an armchair, a pipe on a table",
 "I103": f"By day in a panelled hobbit study darkened by closed shutters and drawn curtains, {FRO}, holds out a small "
         f"plain gold ring toward {GAN_C}, seated in an armchair",
 "I108": "Nienna, a tall woman of sorrow in grey robes and hood, seen from behind at a window of her lonely house that "
         "looks outward from the walls of the world onto dark seas and stars, and beside her Olórin, the Maia who "
         "would one day become Gandalf, shown only as a tall figure of soft silver-grey light, listening",
 "I109": f"{HOBB}, setting out alone along a green lane at autumn dusk with a heavy pack on his back, behind him a "
         f"perfectly round green door with a brass knob in the middle set in a hill",
 "I110": "In the gardens of Valinor under soft silver and golden light, elves sitting in sorrow lift their heads as "
         "Olórin, a Maia shown only as an unseen presence of soft silver-grey light, passes among them",
 "I111": "Orthanc, a tall tower of gleaming black stone made of four mighty fused piers rising from a rocky ring, "
         "with four sharp horn-like pinnacles at the summit, a long stair at its foot, a small white-robed figure on "
         "the top platform, at dusk (not a smooth prism, not a spiky film tower)",
 "I112": f"{SAR}, seen from behind in a high stone study in a black tower, full of books, scrolls and diagrams of "
         f"rings by lamplight",
 "I113": "Saruman, a tall old wizard in white robes with long white hair and beard streaked with a few black strands, "
         "seen from behind bending over a smooth dark crystal globe in a dim stone chamber, the globe glowing with a "
         "heart of fire deep inside",
 "I116": "The Great River Anduin flowing wide past reed beds at dusk, the dark forest of Mirkwood close on the eastern "
         "bank, mist on the water",
 "I117": f"{TIRITH}, its keel-like spur with a sharp edge facing east, dividing all the circles except the first; "
         f"at dusk with a dark sky rolling in from the east",
 "I118": f"A great hall in Minas Tirith with monoliths of black marble, dull gold vaulting, and an empty high throne "
         f"on a dais of many steps under a marble canopy shaped like a crowned helm; on the lowest step an old lord "
         f"in shadow sits in a stone chair, black and unadorned, holding a white rod with a golden knob, and {GANW} "
         f"stands before him",
 "I119": "Denethor, Steward of Gondor, a proud old man of kingly bearing with dark eyes and a long carved face in "
         "shadow, seated in a black unadorned stone chair at the foot of an empty throne, holding a white rod with a "
         "golden knob, seen in far profile",
 "I122": "The Court of the Fountain at dawn: a white paved courtyard with a sweet fountain and in the middle a "
         "withered dead white tree, water dripping from its barren broken branches, the tall white tower of the "
         "citadel above, a pale light rising on the horizon",
 "I123": f"{HAVEN} at dawn: a white ship at the quay; Círdan, very tall with a long grey beard, leads the way; beside "
         f"a great grey horse waits {GANW}, his hands hidden in his sleeves; {FRO}, walks toward him; all small",
 "I124": "Narya, the Third Ring: on the Grey Havens at dawn, the old hand of Gandalf the White in a white sleeve "
         "wearing openly a gold ring set with a stone red as fire, glowing softly, a white ship blurred behind, only "
         "the hand visible",
 "I126": "Mount Doom: a grey volcanic cone above a plain of ash, a road winding in a spiral up its sides to a dark "
         "door high on the cone, erupting with fire and smoke against a dark sky, rivers of fire on its slopes, great "
         "eagles flying in the distance",
 "I127": "Two tiny hobbits sitting hand in hand upon a little hill amid ash and smoke, seen from very far away, while "
         "great eagles descend toward them through the fiery sky",
 "I128": "The Golden Wood of Lothlórien: immense mallorn trees with smooth silver-grey bark and golden leaves, soft "
         "golden light among the trunks",
 "I129": "Galadriel, very tall, clad wholly in white with hair of deep gold, seen from behind beside a wide and shallow "
         "silver basin on a low pedestal carved like a branching tree, a silver ewer beside it, in a deep green "
         "hollow under mallorn trees at night, a small hobbit before her holding out his open hand",
 "I032": "A primeval world of distant mountains and dark forests under a starlit sky, no sun and no moon, only "
         "countless stars and a faint dim twilight glow on the horizon, deep blue shadows, a thin mist in the valleys",
 "I130": "A wide and shallow silver basin on a low pedestal carved like a branching tree, a silver ewer beside it, in "
         "a deep green hollow under stars, silver-barked trees with golden leaves around, the still water shining "
         "like starlight",
}
# Contexto para o juiz (só no cenas.json; o gerador usa só o prompt): planos simbólicos vão sem narração; nos outros,
# a frase que o plano ilustra, quando a narração do bloco fala de mais coisas do que o plano mostra.
SIMB = {"I009", "I010", "I013", "I016", "I020", "I030", "I045", "I082", "I087", "I101"}
CTX = {
 "I036": "N030: antes da guerra de Utumno, Aulë (o forjador) se aflige pelas feridas que a guerra fará ao mundo.",
 "I003": "N001 (3º plano): « ne jamais opposer sa puissance à celle de Sauron » — Gandalf diante de Mordor ao longe.",
 "I012": "N007 (hook): o último dia, nos Havres Gris; o anel continua ESCONDIDO na mão (Narya só é revelado no N121).",
 "I014": "N009: um navio dos Istari chega aos Portos (o plano não mostra os magos; chegadas separadas).",
 "I018": "N013: os Istari vêm em corpos de homens reais, não na glória (Gandalf, Contos Inacabados).",
 "I022": "N016: Olórin, Maia mais antigo que o Sol, antes de ser enviado como velho (ainda não é Gandalf).",
 "I058": "N052: Sauron escapa no fim da Primeira Era (forma bela, encapuzado de longe).",
 "I061": "N058: os Númenóreans no auge (Segunda Era).",
 "I062": "N058: Sauron forja o Um Anel no Orodruin (Segunda Era, forma bela; só a mão).",
 "I067": "N061: Ar-Pharazôn, com a hoste no morro, vence Sauron sem batalha (Akallabêth).",
 "I088": "N082: logo após a chegada (c. TA 1000), Gandalf cinzento deixa os Portos com o anel escondido na mão (não é a partida de 3021).",
 "I084": "N078: os cinco Istari enviados pelos Valar chegam separados pelo mar.",
 "I086": "N080: Círdan entrega a Gandalf um anel guardado; Narya NÃO aparece até o N121 (mão fechada).",
 "I095": "N088: Saruman vigia os Campos de Lis à procura do Anel (Silmarillion: 'He set a watch upon the Gladden Fields').",
 "I096": "N091: em 2941 o Conselho Branco expulsa Sauron de Dol Guldur.",
 "I100": "N096: Bilbo perdido nos túneis sob as Montanhas Sombrias (2941).",
 "I110": "N105: Olórin em Valinor andava invisível entre os Elfos; quem o ouvia despertava do desespero.",
 "I116": "N112: Dol Guldur ficava perto demais do Anduin, onde Saruman procurava o Anel.",
 "I123": "N120: os Havres Gris no fim; o anel ainda não em destaque (é revelado no plano seguinte, N121).",
}
for _k, _v in R1.items():
    assert _k in IMG, _k
    IMG[_k] = _v + f"; {NO_FACE}"


def aplicar_lore():
    """Prompts reescritos pelo juiz do portão de lore (lore/prompts_lore.json: id -> prompt) substituem os daqui."""
    f = os.path.join(AQUI, "lore", "prompts_lore.json")
    if os.path.exists(f):
        for k, v in json.load(open(f)).items():
            if k in IMG:
                IMG[k] = v


def gerar(blocos, tempos, citacoes, titulos):
    aplicar_lore()
    PPM = 156
    ids = [b["id"] for b in blocos]
    fim = {}
    for i, b in enumerate(blocos):
        fim[b["id"]] = tempos[ids[i + 1]] if i + 1 < len(ids) else tempos[b["id"]] + len(b["texto"].split()) * 60 / PPM
    faltam = [b for b in ids if b not in PLANOS]
    assert not faltam, f"blocos sem plano: {faltam}"
    sobra = [b for b in PLANOS if b not in ids]
    assert not sobra, f"planos em bloco inexistente: {sobra}"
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
    sem_cartao = [b for b in citacoes if not any(q["bloco"] == b and q["tipo"] == "citacao" for q in planos)]
    assert not sem_cartao, f"citação sem cartão: {sem_cartao}"
    usos = {}
    for q in planos:
        if q["img"]:
            assert q["img"] in IMG, f"{q['id']}: imagem {q['img']} inexistente"
            if q["reuso"]:
                assert q["img"] in usos, f"{q['id']}: reuso de {q['img']} antes da 1ª aparição"
                assert q["inicio_s"] >= 180, f"{q['id']}: reuso antes de 3:00"
                ult = usos[q["img"]][-1]
                assert q["inicio_s"] - ult >= 60, f"{q['id']}: {q['img']} repetida em < 60 s ({q['inicio_s'] - ult:.0f} s)"
            else:
                assert q["img"] not in usos, f"{q['id']}: {q['img']} nova usada 2x sem marcar reuso"
            usos.setdefault(q["img"], []).append(q["inicio_s"])
    # Narya só em destaque no bloco da revelação (N121)
    for k, v in IMG.items():
        if any(w in v.lower() for w in ("narya", "red as fire", "red stone")):
            blocos_k = {q["bloco"] for q in planos if q["img"] == k}
            assert blocos_k <= {"N121", "N122", "N123", "N124", "N125", "N126", "N127", "N128", "N129", "N130"}, \
                f"{k}: Narya antes da revelação"
    mapas = sum(1 for q in planos if q["tipo"] == "mapa")
    assert mapas <= 8, "mais de 8 mapas"
    tipos = {}
    for q in planos:
        tipos[q["tipo"]] = tipos.get(q["tipo"], 0) + 1
    total_s = fim[ids[-1]]
    t_corpo = tempos["N008"]
    hook = [q for q in planos if q["inicio_s"] < t_corpo]
    corpo = [q for q in planos if q["inicio_s"] >= t_corpo]
    longos = [q["id"] for q in planos if q["dur_s"] > 14]
    reusos = sum(1 for q in planos if q["reuso"])
    com_img = sum(1 for q in planos if q["img"])
    resumo = {
        "planos": len(planos), "imagens_novas": len(IMG), "reusos": reusos,
        "reuso_pct_planos_com_imagem": round(100 * reusos / com_img, 1), "tipos": tipos, "mapas": mapas,
        "hook_ate_s": round(t_corpo, 1),
        "hook_trocas_min": round(len(hook) / (t_corpo / 60), 1),
        "corpo_trocas_min": round(len(corpo) / ((total_s - t_corpo) / 60), 1),
        "planos_acima_14s": longos, "duracao_estimada_s": round(total_s),
    }
    with open(os.path.join(AQUI, "cenas.json"), "w") as f:
        prim = {}
        for q in planos:
            if q["img"] and q["img"] not in prim:
                prim[q["img"]] = q["bloco"]
        bt = {b["id"]: b["texto"] for b in blocos}
        # "texto" = narração do bloco da 1ª aparição (contexto para o juiz de lore; o gerador usa só o prompt)
        def ctx(k):
            if k in SIMB:
                return None
            return CTX.get(k) or f"[{prim.get(k)}] {bt.get(prim.get(k), '')}"
        json.dump([dict({"id": k, "prompt": v}, **({"texto": ctx(k)} if ctx(k) else {})) for k, v in IMG.items()],
                  f, ensure_ascii=False, indent=1)
    with open(os.path.join(AQUI, "storyboard.json"), "w") as f:
        json.dump({"resumo": resumo, "planos": planos}, f, ensure_ascii=False, indent=1)
    mmss = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
    txt = {b["id"]: b["texto"] for b in blocos}
    md = ["# STORYBOARD · lotr-fr/003-gandalf · bíblia v2 (exceção longa ~24 min)", "",
          f"- **{len(planos)} planos** · **{len(IMG)} imagens novas** (Codex, US$ 0) · {reusos} reusos "
          f"({resumo['reuso_pct_planos_com_imagem']}% dos planos com imagem; nenhum antes de 3:00, nenhum < 60 s)",
          f"- Tipos: " + " · ".join(f"{k} {v}" for k, v in sorted(tipos.items())) + f" · mapas {mapas}/8 (todos com motion)",
          f"- Ritmo: hook (0:00–{mmss(t_corpo)}) {resumo['hook_trocas_min']} trocas/min · corpo "
          f"{resumo['corpo_trocas_min']} trocas/min · duração estimada {mmss(total_s)} a {PPM} ppm"
          + (f" · planos > 14 s: {', '.join(longos)}" if longos else ""),
          "- HUD único por vez: « VICTOIRES PAR LA FORCE | LE PRIX » (3 linhas: UTUMNO · COLÈRE · NÚMENOR, cada uma com "
          "o preço; números e linhas entram com motion; no fim a linha GANDALF fica vazia) e contadores de anos "
          "(2063 → 2850, 2851 → 2941); nunca dois juntos.",
          "- Atmosfera: camadas de código no Remotion sobre a pintura (Atmos.jsx; sem parallax, sem vídeo de IA). "
          "Rostos: nunca em close. Gandalf o Cinzento de chapéu azul até o cap. 8; o Branco em Minas Tirith e nos Havres.",
          "- Narya: só em destaque no N121 (I124). Antes disso, mão fechada / luz escondida entre os dedos.",
          "- Mapas em pergaminho desenhados no código (texto no código, nunca pedido à IA): 1 noroeste (Terceira Era), "
          "2–3 Arda antes do Sol, 4 Beleriand afundando, 5–6 Númenor/frota, 7–8 Terceira Era (Erebor, Dol Guldur → Mordor).",
          "- Thumbs: fora deste storyboard (EMBALAGEM.md).", "",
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
