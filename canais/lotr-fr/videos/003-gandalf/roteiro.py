#!/usr/bin/env python3
"""lotr-fr/003-gandalf · fonte única do roteiro (e, depois, do storyboard).

Gera: SCRIPT.md, blocos.json e, se storyboard.py existir ao lado, cenas.json, storyboard.json e STORYBOARD.md.
Bíblia v2 do canal (canais/lotr-fr/biblia/) com a EXCEÇÃO do Rodrigo (12/12/2026): teste longo de 20–25 min.
Ângulo "les erreurs des Valar" (ANGULO.md). Embalagem: pares A e C (crivo r3; B reprovado). Rodar: python3 roteiro.py
"""
import json
import os
import re

AQUI = os.path.dirname(os.path.abspath(__file__))

TITULOS = {
    "A": "Pourquoi Gandalf N'a PAS LE DROIT de Vaincre Sauron par la Force ?",
    "C": "Gandalf, le Plus Grand des Mages… Envoyé Faible par les Dieux",
}
PROMESSA = ("Gandalf, le plus grand des mages, a été envoyé faible exprès, avec l'ordre de ne jamais opposer sa "
            "puissance à celle de Sauron. La vidéo montre d'où vient cet ordre : trois fois la force a vaincu le Mal "
            "(Utumno, la Guerre de la Colère, Númenor) et trois fois le monde s'est brisé ; puis ce que Gandalf a fait "
            "à la place (Dol Guldur, le piège de la pitié, Saroumane, l'intendant et l'anneau caché).")

CAPITULOS = [
    ("0", "Hook", None),
    ("1", "L'ordre", "L'ORDRE"),
    ("2", "Première victoire : Utumno", "PREMIÈRE VICTOIRE"),
    ("3", "Deuxième victoire : la Colère", "DEUXIÈME VICTOIRE"),
    ("4", "Troisième victoire : Númenor", "TROISIÈME VICTOIRE"),
    ("5", "Les erreurs d'autrefois", "LES ERREURS D'AUTREFOIS"),
    ("6", "Quand Gandalf a voulu frapper", "DOL GULDUR"),
    ("7", "Le piège de la pitié", "LE PIÈGE"),
    ("8", "Celui qui a désobéi", "CELUI QUI A DÉSOBÉI"),
    ("9", "Moi aussi, je suis un intendant", "L'INTENDANT"),
    ("10", "Fecho", None),
]

# 5 loops numerados (exceção longa: 4–5 loops abertos e pagos ao longo, mini-clímax a cada ~3–4 min).
LOOPS = {
    "L1": ("N004", "N074", "D'où vient l'ordre ? Les Valar l'ont écrit, et ils disent pourquoi."),
    "L2": ("N006", "N094", "Le jour où Gandalf a réclamé la force au Conseil. Ce qui s'est passé ensuite."),
    "L3": ("N023", "N100", "Gandalf a dit lui-même par où le Mal pourrait l'avoir."),
    "L4": ("N078", "N109", "Un des cinq a voulu revenir à l'ancienne méthode."),
    "L5": ("N007", "N121", "Ce qu'il cachait dans la main, jusqu'au dernier jour."),
}

# (id, capítulo, ideia, texto). Um bloco = um arquivo de áudio (voz Fish « Clyde », drama-3, modo bloco).
BLOCOS = [
    # 0 · HOOK (promessa até ~0:15)
    ("N001", "0", True, "Gandalf. Le plus grand des cinq mages, selon le vieux seigneur des Havres. Envoyé faible. Exprès. Avec un ordre : ne jamais opposer sa puissance à celle de Sauron."),
    ("N002", "0", False, "Trois fois, la force a vaincu le Mal. Et trois fois, le monde s'est brisé."),
    ("N003", "0", False, "La dernière fois, c'était une île entière, Númenor, l'Atlantide de Tolkien, avalée par la mer avec ses rois et ses tours blanches."),
    ("N004", "0", False, "Cet ordre, ce sont les Valar qui l'ont donné, ceux que Tolkien appelle parfois les dieux. Et dans un texte que presque personne ne lit, ils disent pourquoi."),
    ("N005", "0", True, "Aujourd'hui, on ne va pas faire la liste de ses tours de magie. On va remonter l'histoire de cette règle, victoire après victoire, jusqu'à la main de Gandalf."),
    ("N006", "0", False, "En chemin, on verra le jour où Gandalf lui-même a réclamé la force des Sages. Et ce que ça a donné."),
    ("N007", "0", False, "Et on verra ce qu'il cachait dans sa main, pendant plus de deux mille ans, jusqu'au tout dernier jour."),
    # 1 · L'ORDRE
    ("N008", "1", True, "Commençons par le texte de l'ordre. Il est dans les appendices du Seigneur des Anneaux, caché dans la chronologie du Troisième Âge, là où presque personne ne s'arrête."),
    ("N009", "1", False, "Vers l'an mille de cet âge, une ombre tombe sur la Grande Forêt Verte. Et c'est à ce moment-là que les Istari, les Mages, apparaissent sur les côtes du nord-ouest."),
    ("N010", "1", False, "Tolkien écrit qu'ils étaient des messagers, envoyés pour contester la puissance de Sauron, et pour unir tous ceux qui avaient la volonté de lui résister."),
    ("N011", "1", False, "Et puis vient la phrase. Il leur était interdit d'opposer à sa puissance leur propre puissance, ou de chercher à dominer les Elfes et les Hommes par la force ou par la peur."),
    ("N012", "1", True, "Relisez bien. Ce n'est pas un conseil de prudence. C'est une interdiction. Et elle vise exactement la méthode de Sauron : dominer, par la force et par la peur."),
    ("N013", "1", False, "Dans un autre texte, publié bien plus tard par son fils Christopher, Tolkien précise comment ils sont venus. Pas dans leur gloire. Dans des corps d'hommes, bien réels, qui ont faim, qui ont froid, qui peuvent être blessés."),
    ("N014", "1", False, "Il leur était interdit de se montrer sous des formes de majesté. Ils devaient venir sous des formes faibles et humbles, pour conseiller et pour persuader."),
    ("N015", "1", False, "Et dans une lettre de mille neuf cent cinquante-quatre, Tolkien résume leur rôle. Former, conseiller, réveiller le cœur de ceux que Sauron menace, pour qu'ils résistent avec leurs propres forces. Pas faire le travail à leur place."),
    ("N016", "1", True, "Imaginez. Vous êtes un esprit plus ancien que le Soleil. Et on vous dit : tu iras là-bas en vieillard, avec un bâton, et tu n'auras pas le droit de gagner à leur place."),
    ("N017", "1", False, "Gandalf, qui s'appelait alors Olórin, arrive en dernier. Le texte dit qu'il semblait le moindre de tous : plus petit que les autres, plus vieux d'allure, gris de cheveux, gris de manteau, appuyé sur un bâton."),
    ("N018", "1", False, "Lui-même, plus tard, appellera Saroumane le plus grand de son ordre. Mais le seigneur des Havres a vu plus loin : le plus grand… caché dans le moindre. Ce n'est pas un accident de l'histoire. C'est le plan."),
    ("N019", "1", True, "Alors la vraie question n'est pas : pourquoi Gandalf se retient-il ? La vraie question, c'est : pourquoi les Valar, qui ont toute la puissance du monde, ont-ils décidé que leurs envoyés n'auraient pas le droit de s'en servir ?"),
    ("N020", "1", False, "Parce qu'avant Gandalf, ils ont essayé l'autre méthode. La leur. Celle de la puissance révélée, de l'armée des dieux qui descend sur le monde."),
    ("N021", "1", False, "Et voici notre lecture, donnée comme telle : chaque fois que la force a gagné, quelque chose s'est cassé."),
    ("N022", "1", False, "On va les compter. Deux colonnes : la victoire, et le prix."),
    ("N023", "1", False, "Et gardez une chose en tête. Plus tard, Gandalf dira lui-même par où le Mal pourrait le prendre. Ce n'est pas par l'orgueil. C'est par quelque chose de bien plus beau. On y reviendra."),
    # 2 · PREMIÈRE VICTOIRE : UTUMNO
    ("N024", "2", True, "Première victoire. Il faut remonter à une époque où il n'y a ni Soleil ni Lune. Seulement les étoiles, au-dessus d'une Terre du Milieu plongée dans la pénombre."),
    ("N025", "2", False, "Au bord d'un lac, à l'est, les premiers Elfes viennent de s'éveiller. Et dans le nord, sous les montagnes, Melkor, celui qu'on appellera Morgoth, a creusé sa forteresse : Utumno."),
    ("N027", "2", True, "Alors Manwë, le roi des Valar, réunit le conseil. Et il prononce une phrase qui va changer le monde."),
    ("N028", "2", False, "Nous devons reprendre la maîtrise d'Arda, à quelque prix que ce soit, et délivrer les Elfes de l'ombre de Melkor."),
    ("N029", "2", False, "À quelque prix que ce soit. Tulkas, le guerrier, s'en réjouit. Pas Aulë."),
    ("N030", "2", False, "Le forgeron, celui qui a façonné les montagnes, s'afflige. Il pressent les blessures que cette guerre va infliger au monde."),
    ("N031", "2", True, "Il a raison. C'est la Bataille des Puissances. Les Elfes n'en savent presque rien. Seulement que la terre tremble et gémit sous eux, que les eaux bougent, et qu'au nord brillent des lumières comme de grands feux."),
    ("N032", "2", False, "Le siège d'Utumno est long et terrible. À la fin, Melkor est vaincu, enchaîné, et ramené captif. La force a gagné."),
    ("N033", "2", False, "Mais regardez le prix. Pendant cette guerre, la forme même de la Terre du Milieu a changé. La Grande Mer s'est élargie et creusée, elle a envahi les côtes, elle a ouvert un golfe immense au sud."),
    ("N035", "2", True, "Et ce n'est pas tout. Car après la guerre, les Valar se disputent. Que faire des Elfes ?"),
    ("N036", "2", False, "Ulmo, le seigneur des eaux, veut les laisser libres. Qu'ils restent en Terre du Milieu, qu'ils l'ordonnent avec leurs dons, qu'ils en soignent les blessures."),
    ("N037", "2", False, "Mais la plupart des Valar ont peur pour eux. Et surtout, ils les aiment. Ils les veulent auprès d'eux. Alors ils décident de les appeler à Valinor, de l'autre côté de la mer, dans la lumière des Deux Arbres, pour toujours."),
    ("N038", "2", False, "Et le Silmarillion ajoute une phrase sèche, presque cruelle : de cette convocation vinrent bien des malheurs."),
    ("N039", "2", True, "Mais voici le détail qui nous intéresse. Quand les Elfes entendent l'appel, ils ont peur. Pourquoi ? Parce que jusque-là, ils n'avaient vu les Valar que dans leur colère, quand ils partaient en guerre. Leur premier visage des dieux, c'était celui de la force."),
    ("N041", "2", False, "Victoire numéro un : Melkor enchaîné. Le prix : un monde redessiné, et des Elfes arrachés à leur terre, pour leur bien. Gardez ce mot : pour leur bien. Il va revenir."),
    ("N042", "2", False, "Car cette victoire n'a même pas réglé le problème. Melkor reviendra. Et pour le vaincre une deuxième fois, il faudra une guerre encore plus grande."),
    # 3 · DEUXIÈME VICTOIRE : LA COLÈRE
    ("N043", "3", True, "Deuxième victoire. Des milliers d'années plus tard, Melkor, devenu Morgoth, a volé les Silmarils et règne depuis Angband, sous les trois pics noirs du Thangorodrim."),
    ("N044", "3", False, "En Beleriand, à l'ouest de la Terre du Milieu, les Elfes et les Hommes lui résistent pendant des siècles. Avec leurs propres forces. Et ils perdent tout. Les royaumes tombent l'un après l'autre."),
    ("N045", "3", False, "Jusqu'au jour où Eärendil le marin traverse la mer et vient implorer les Valar. Alors l'armée de l'Ouest se met en marche. C'est la Guerre de la Colère."),
    ("N046", "3", True, "Tolkien la raconte en quelques pages à peine. On sait que l'armée des Valar ébranle le nord, que les dragons sont jetés à terre, que le Thangorodrim s'effondre."),
    ("N047", "3", False, "Morgoth est vaincu, pour de bon cette fois, et jeté hors du monde, dans le Vide. La force a gagné. Une deuxième fois."),
    ("N048", "3", True, "Et maintenant, le prix. Le Silmarillion le dit en une phrase : dans la grande bataille, il y eut de terribles convulsions de la terre, et le Beleriand fut brisé et dévasté."),
    ("N049", "3", False, "Au nord et à l'ouest, des terres entières sombrèrent sous les eaux de la Grande Mer. Les montagnes bleues se fendirent. La mer s'engouffra dans la brèche."),
    ("N050", "3", False, "Doriath, le royaume caché. Les forêts de Beren et Lúthien. Presque tout le décor du Silmarillion… est au fond de l'océan. Seule la pierre de Túrin dépasse encore des vagues, une petite île : Tol Morwen. Et sur la côte, il ne reste qu'une bande de terre, le Lindon."),
    ("N052", "3", True, "Et voici le détail le plus amer. Dans cette victoire totale, il y en a un qui s'échappe. Un serviteur de Morgoth, très puissant, qui se cache en Terre du Milieu et retombe dans le mal."),
    ("N053", "3", False, "Il s'appelle Sauron."),
    ("N054", "3", False, "La plus grande démonstration de force de toute l'histoire d'Arda a englouti un pays entier… et a laissé filer le prochain Seigneur des Ténèbres."),
    ("N055", "3", False, "Sur notre tableau : victoire numéro deux, Morgoth chassé du monde. Le prix : le Beleriand sous la mer, et Sauron en liberté."),
    # 4 · TROISIÈME VICTOIRE : NÚMENOR
    ("N057", "4", True, "Troisième victoire. Au Deuxième Âge, les Valar donnent aux Hommes fidèles une île, au milieu de la mer, en forme d'étoile : Númenor. Avec une montagne sacrée en son centre."),
    ("N058", "4", False, "Les Númenóréens deviennent le plus grand peuple d'Hommes de tous les temps. Et pendant ce temps, en Terre du Milieu, Sauron forge l'Anneau."),
    ("N059", "4", True, "Vers la fin de cet âge, le dernier roi de Númenor, Ar-Pharazôn le Doré, apprend que Sauron se proclame roi des Hommes. Il est furieux. Et il fait exactement ce que Gandalf, plus tard, n'aura pas le droit de faire."),
    ("N060", "4", False, "Il veut prendre lui-même le titre de roi des Hommes, et forcer Sauron à devenir son vassal et son serviteur. Il rassemble une flotte immense, débarque en Terre du Milieu, et marche sur lui. Par la seule puissance."),
    ("N061", "4", False, "Et il gagne. Sans livrer bataille."),
    ("N062", "4", False, "Le texte de l'Akallabêth est presque incroyable. Sauron vient de lui-même. Il quitte sa grande tour de Barad-dûr, et il ne propose pas de bataille."),
    ("N063", "4", False, "Parce qu'il voit que la puissance et la majesté des rois de la mer dépassent tout ce qu'on en disait. Même ses plus grands serviteurs ne tiendraient pas. Alors il s'humilie devant Ar-Pharazôn."),
    ("N064", "4", True, "Le Seigneur des Ténèbres, à genoux, sans un seul coup d'épée. C'est la victoire par la force la plus parfaite de toute l'histoire. Vaincre Sauron comme Sauron aurait voulu vaincre : par la peur."),
    ("N065", "4", False, "Et Ar-Pharazôn veut aller plus loin. Pour être sûr de sa soumission, il emmène Sauron à Númenor. Comme otage."),
    ("N066", "4", False, "Le texte ajoute une ligne glaçante : Sauron fit semblant d'y être contraint. Mais dans le secret de sa pensée, il l'accepta avec joie. Car c'était exactement ce qu'il désirait."),
    ("N067", "4", True, "Ce qui suit, vous le connaissez peut-être. En trois ans à peine, l'otage devient le plus proche conseiller du roi. Il lui murmure que les Valar lui mentent, que la mort est une injustice, qu'au-delà de la mer, la terre des dieux pourrait être conquise."),
    ("N068", "4", False, "Et Ar-Pharazôn, celui qui avait vaincu Sauron par la force, décide de vaincre les dieux de la même manière. Une flotte si grande que ses mâts ressemblent à une forêt sur les montagnes. Cap à l'ouest, vers Aman."),
    ("N069", "4", False, "Dans le ciel de Númenor, les nuages prennent la forme d'immenses aigles, les ailes déployées, rougis par le couchant. Les Aigles des Seigneurs de l'Ouest. Mais le roi ne recule pas."),
    ("N070", "4", True, "Alors, sur sa montagne, Manwë appelle Ilúvatar, le Créateur. Et pour un temps, les Valar déposent leur gouvernement d'Arda. Ils ne frappent pas eux-mêmes : ils remettent le sort du monde au Créateur. Notre lecture, encore : même les dieux n'ont plus voulu être ceux qui frappent."),
    ("N071", "4", False, "Ilúvatar change la forme du monde. Un abîme s'ouvre dans la mer. La flotte est engloutie. Et Númenor sombre, avec ses jardins, ses tours, ses tombeaux et ses livres. Une vague immense, verte et froide, couronnée d'écume, monte à l'assaut de la montagne sacrée."),
    ("N072", "4", False, "Victoire numéro trois : Sauron à genoux, sans combat. Le prix : Númenor sous la mer, la forme du monde changée pour toujours, et Sauron… qui s'en sort encore, et rentre en Terre du Milieu."),
    ("N072b", "4", False, "Et même après, quand la Dernière Alliance des Elfes et des Hommes assiège Barad-dûr et abat Sauron, la force gagne encore. Gil-galad et Elendil tombent. Et Isildur coupe l'Anneau de la main de Sauron… et le garde pour lui."),
    ("N072c", "4", False, "La victoire par les armes n'a jamais détruit l'Anneau. Elle l'a seulement changé de main."),
    # 5 · LES ERREURS D'AUTREFOIS
    ("N073", "5", True, "Trois victoires. Trois catastrophes. Et maintenant, le texte que presque personne ne lit. Il est dans les Contes et légendes inachevés, dans l'essai sur les Istari."),
    ("N074", "5", False, "Tolkien y explique pourquoi les Valar envoient des mages faibles. Ils le font, écrit-il, en désirant réparer les erreurs d'autrefois."),
    ("N075", "5", False, "Et il en nomme une, très précise. Ils avaient tenté de garder et d'isoler les Elfes par leur propre puissance, leur gloire pleinement révélée."),
    ("N076", "5", True, "Pour leur bien. Vous vous souvenez ? La convocation des Elfes, le premier visage des dieux en colère, les malheurs qui ont suivi. Les Valar eux-mêmes appellent ça une erreur."),
    ("N077", "5", False, "Le texte ne cite que celle-là. Le reste, c'est notre lecture : Utumno, la Colère, Númenor. Toujours la même pente. La puissance révélée gagne la bataille, et casse ce qu'elle voulait sauver."),
    ("N078", "5", False, "Alors, pour la quatrième fois, les Valar essaient autre chose. Ils n'envoient plus une armée. Ils envoient cinq vieillards. Et l'un des cinq, on le verra, voudra revenir à l'ancienne méthode."),
    ("N079", "5", True, "Et regardez qui ils choisissent pour la mission la plus dure. Le plus grand des esprits… sous la forme la plus humble. Quand les mages débarquent, un seul témoin comprend qui ils sont vraiment : Círdan, le seigneur des ports, le plus vieux des Elfes de la côte."),
    ("N080", "5", False, "Il regarde le dernier arrivé, le vieillard gris qui semblait le moindre. Et il devine en lui le plus grand et le plus sage de tous. Alors il lui donne quelque chose qu'il cachait depuis longtemps."),
    ("N081", "5", False, "Un anneau. Et en le lui donnant, il lui dit à quoi il servira : avec lui, peut-être, tu raviveras les cœurs, pour la vaillance d'autrefois, dans un monde qui se refroidit. Gandalf ne le montrera à personne. Pendant plus de deux mille ans."),
    ("N082", "5", True, "Le plus grand des mages, avec l'un des anneaux les plus puissants du monde, et l'ordre de ne jamais s'en servir pour dominer. On pourrait croire qu'il a obéi sans difficulté."),
    ("N083", "5", False, "Ce serait mal connaître Gandalf. Car un jour, c'est lui qui a demandé la force aux Sages. Et c'est un autre mage qui l'en a empêché."),
    # 6 · DOL GULDUR
    ("N084", "6", True, "Au sud de la Grande Forêt Verte, devenue Grand'Peur, il y a une colline nue et une forteresse : Dol Guldur. On y parle d'un Nécromancien. Personne ne sait qui il est."),
    ("N085", "6", False, "Gandalf y est déjà allé une première fois, vers l'an deux mille soixante-trois. L'ombre s'est retirée vers l'est, et une longue paix vigilante a commencé. Puis elle est revenue. En deux mille huit cent cinquante, Gandalf y retourne. Seul, en secret."),
    ("N086", "6", False, "Et il découvre ce que les Sages redoutaient. Le Nécromancien, c'est Sauron. Il a repris forme et puissance. Alors, l'année suivante, devant le Conseil Blanc, Gandalf demande une attaque. Tout de suite."),
    ("N087", "6", True, "Mais le chef du Conseil, c'est Saroumane. Le premier des mages, le plus savant. Et Saroumane dit non. Il dissuade les Sages d'agir ouvertement. On surveillera, c'est tout."),
    ("N088", "6", False, "On apprendra plus tard pourquoi. Saroumane voulait que Sauron reste là, parce qu'il espérait que l'Anneau Unique, en cherchant son maître, finirait par se montrer. Et il voulait le trouver le premier."),
    ("N089", "6", False, "Pendant presque un siècle, l'ombre grandit. Gandalf cherche une autre voie, petite, presque absurde : il pousse treize nains et un hobbit vers la Montagne Solitaire."),
    ("N090", "6", True, "Et en deux mille neuf cent quarante et un, le Conseil se réunit encore. Cette fois, Gandalf est clair. Sauron sera bientôt trop fort pour vous, même sans l'Anneau. Il faut frapper."),
    ("N091", "6", False, "Saroumane, cette fois, accepte. Les Sages déploient leur puissance. Et ils chassent Sauron de Dol Guldur. La force a gagné. Encore."),
    ("N092", "6", False, "Et maintenant, regardez ce que dit le texte. Leur coup venait trop tard. Car le Seigneur des Ténèbres l'avait prévu, et préparé depuis longtemps. Sa fuite n'était qu'une feinte."),
    ("N093", "6", True, "Sauron ne s'enfuit pas. Il déménage. Il rentre au Mordor, et quelques années plus tard, il se proclame ouvertement. Barad-dûr se relève."),
    ("N094", "6", False, "Le jour où Gandalf a obtenu la force, elle n'a rien réglé. Sauron a simplement changé d'adresse."),
    ("N095", "6", False, "Mais la même année, sur l'autre route, celle des nains et du hobbit, il s'est passé quelque chose d'immense, presque sans bruit. Bilbon a trouvé un anneau, dans le noir, sous les montagnes."),
    ("N096", "6", True, "Les Sages en pleine puissance font reculer Sauron d'un pas. Un hobbit perdu dans une caverne fait tout basculer."),
    ("N097", "6", False, "Des années plus tôt, Gandalf avait dit au Conseil une phrase qu'on croirait écrite pour cette année-là. L'aide viendra souvent des mains des faibles, quand les Sages vacillent."),
    ("N098", "6", False, "Ce n'est pas de la modestie. C'est une méthode. Et ce n'est pas facile. Car des décennies plus tard, la force va venir se poser, littéralement, dans la main de Gandalf."),
    # 7 · LE PIÈGE DE LA PITIÉ
    ("N099", "7", True, "Un matin, dans la Comté, après un petit-déjeuner tardif. Gandalf ferme les rideaux et les volets du bureau de Frodon pour lui raconter l'histoire de l'Anneau. Et Frodon le lui tend. Vous êtes sage, vous êtes puissant. Prenez-le."),
    ("N100", "7", False, "Et Gandalf bondit. Ne me tentez pas ! Car je ne veux pas devenir semblable au Seigneur des Ténèbres lui-même. Et pourtant, le chemin de l'Anneau vers mon cœur passe par la pitié. La pitié pour la faiblesse, et le désir d'avoir la force de faire le bien. Puis il va à la fenêtre, rouvre les volets, et le soleil revient dans la pièce."),
    ("N101", "7", True, "Lisez bien ces mots. La pitié pour la faiblesse. Le désir d'avoir la force de faire le bien."),
    ("N102", "7", False, "C'est exactement la phrase des Valar devant les Elfes, à l'aube du monde. Ils avaient peur pour eux, ils les aimaient, ils voulaient les protéger. Pour leur bien. Et Gandalf reconnaît en lui la même pente."),
    ("N103", "7", False, "Et cette pitié, Gandalf ne l'a pas inventée. Le Silmarillion raconte qu'Olórin, quand il vivait encore en Valinor, allait souvent dans la maison de Nienna, la Valië du deuil, celle qui pleure les blessures du monde. Et d'elle, il apprit la pitié et la patience."),
    ("N104", "7", True, "La pitié et la patience. Les deux ensemble. La patience, c'est ce qui l'empêche de prendre l'Anneau. C'est accepter que Frodon porte le fardeau, lentement, lui-même."),
    ("N105", "7", False, "Le même texte dit que ceux qui l'écoutaient se réveillaient du désespoir, et rejetaient les imaginations des ténèbres. Des ténèbres comme celles qui montaient de Dol Guldur au-dessus de la Grand'Peur."),
    ("N106", "7", False, "C'est toute la différence entre Gandalf et les trois victoires que nous avons vues. Et c'est aussi la différence entre Gandalf… et le mage qui avait dit non, en deux mille huit cent cinquante et un."),
    # 8 · CELUI QUI A DÉSOBÉI
    ("N107", "8", True, "Le chef des Istari, celui qui avait dit non en deux mille huit cent cinquante et un, c'est Saroumane le Blanc. Le plus savant des mages. Celui qui a étudié Sauron plus longtemps que personne."),
    ("N108", "8", False, "Et c'est justement là que le piège s'est refermé. Le Silmarillion dit qu'il avait trop longtemps étudié les voies de Sauron dans l'espoir de le vaincre. Et qu'il finit par l'envier comme un rival, au lieu de haïr ses œuvres."),
    ("N109", "8", True, "L'essai sur les Istari le dit encore plus nettement. Saroumane devint orgueilleux et impatient, épris de puissance. Il chercha à imposer sa volonté par la force, et à chasser Sauron. Mais il fut pris au piège par cet esprit ténébreux."),
    ("N110", "8", False, "Il voulait vaincre Sauron. Par la force. L'ancienne méthode, celle d'Utumno, de la Colère, d'Ar-Pharazôn. Exactement ce que l'ordre interdisait."),
    ("N111", "8", False, "Et maintenant, relisez Dol Guldur avec ça en tête. En deux mille huit cent cinquante et un, Saroumane bloque l'attaque, pour que l'Anneau, cherchant son maître, se montre à lui."),
    ("N112", "8", True, "Et en deux mille neuf cent quarante et un, s'il accepte enfin de frapper, le Silmarillion dit pourquoi : il voulait chasser Sauron de Dol Guldur, trop près du fleuve, pour qu'il ne puisse plus y chercher l'Anneau. Là où lui-même le cherchait. La seule victoire de la force au temps de Gandalf a été décidée par un rival."),
    # 9 · L'INTENDANT
    ("N114", "9", True, "Alors, à quoi ressemble la méthode de Gandalf quand tout brûle ? On a la réponse, dans un dialogue presque oublié. Minas Tirith, au bord de la guerre. Devant Denethor, l'Intendant du Gondor."),
    ("N115", "9", False, "Denethor le soupçonne de vouloir le pouvoir, de manipuler tout le monde. Et Gandalf répond."),
    ("N116", "9", False, "Le gouvernement d'aucun royaume n'est mien, ni du Gondor, ni d'aucun autre, grand ou petit. Mais toutes les choses de valeur qui sont en péril dans le monde tel qu'il est, celles-là sont mon souci."),
    ("N117", "9", False, "Et je n'aurai pas entièrement échoué dans ma tâche, même si le Gondor périt, si quelque chose traverse cette nuit qui puisse encore grandir, et porter des fleurs et des fruits dans les jours à venir. Car moi aussi, je suis un intendant. Ne le saviez-vous pas ?"),
    ("N118", "9", True, "Un intendant. Pas un roi. Quelqu'un qui garde ce qui ne lui appartient pas. L'inverse d'Ar-Pharazôn, qui voulait posséder jusqu'à la terre des dieux."),
    ("N119", "9", False, "Et cet intendant cachait quelque chose depuis le premier jour."),
    ("N120", "9", True, "Et maintenant, l'anneau. Celui que Círdan lui avait donné, deux mille ans plus tôt. À la toute fin de l'histoire, aux Havres Gris, Frodon voit Gandalf, vêtu de blanc, près d'un navire. Et pour la première fois, il le porte ouvertement à la main."),
    ("N121", "9", False, "Le Troisième Anneau. Narya le Grand. Et sa pierre était rouge comme le feu."),
    ("N122", "9", False, "Gandalf portait depuis le début un des Trois Anneaux des Elfes. L'anneau du feu. Et presque personne ne l'a su. Pas Frodon, pas les rois qu'il a conseillés."),
    ("N123", "9", True, "Le Silmarillion le dit en une phrase : ce n'est qu'au moment de son départ qu'on sut qu'il gardait depuis longtemps l'Anneau Rouge."),
    ("N124", "9", False, "Ar-Pharazôn exhibait sa puissance jusqu'à faire plier Sauron. Isildur a gardé l'arme du vaincu. Gandalf, lui, a eu l'un des Trois au doigt pendant plus de deux mille ans… et personne ne l'a vu s'en servir pour dominer. Voilà la quatrième méthode, en une seule image."),
    ("N125", "9", True, "Alors, pourquoi Gandalf n'avait-il pas le droit de vaincre Sauron par la force ? Parce que trois fois, la force avait gagné, et trois fois le monde en était sorti brisé, et même la dernière victoire par les armes avait laissé l'Anneau dans la main d'un homme. Parce que les dieux eux-mêmes avaient fini par appeler ça une erreur."),
    ("N126", "9", False, "Et parce que, la quatrième fois, ils ont parié sur autre chose. Sur un vieillard gris, un anneau caché, et des hobbits."),
    ("N127", "9", False, "Et pour la première fois dans toute l'histoire d'Arda, l'arme du Mal n'a pas été prise par un vainqueur. Elle a été détruite. Par les mains les plus faibles de la Terre du Milieu. Pour nous, ce n'est pas un hasard. C'est la leçon des erreurs d'autrefois."),
    # 10 · FECHO
    ("N128", "10", True, "Et pourtant, Gandalf n'est pas le seul à qui on a tendu l'Anneau. Une autre l'a vu offert dans sa main, dans un bois doré. Elle aussi a hésité. Elle aussi a dit non."),
    ("N129", "10", False, "Pourquoi Galadriel a refusé l'Anneau de Frodon, et ce qu'elle serait devenue en le prenant, c'est le prochain épisode."),
    ("N130", "10", False, "Et vous ? Si vous aviez été à la place des Valar, auriez-vous envoyé Gandalf avec toute sa puissance… ou faible, exprès ? Dites-le-nous en commentaire."),
]

# Cartões de citação (bloco → texto na tela + referência). Paráfrase marcada: a tradução francesa exata (Lauzon /
# Contes et légendes inachevés / Le Silmarillion / Lettres) não foi conferida palavra por palavra; o inglês está no SOURCES.md.
CITACOES = {
    "N011": ("« Il leur était interdit d'opposer à sa puissance leur propre puissance, ou de dominer Elfes et Hommes par la force ou la peur. »",
             "Le Seigneur des Anneaux, Appendice B (trad. libre)"),
    "N014": ("« …sous des formes faibles et humbles, pour conseiller et persuader Hommes et Elfes. »",
             "Contes et légendes inachevés, « Les Istari » (trad. libre)"),
    "N028": ("« Reprendre la maîtrise d'Arda, à quelque prix que ce soit, et délivrer les Quendi de l'ombre de Melkor. »",
             "Le Silmarillion, « La venue des Elfes » (trad. libre)"),
    "N038": ("« De cette convocation vinrent bien des malheurs. »",
             "Le Silmarillion, « La venue des Elfes » (trad. libre)"),
    "N048": ("« Le Beleriand fut brisé et dévasté ; et bien des terres sombrèrent sous les eaux de la Grande Mer. »",
             "Le Silmarillion, « Le voyage d'Eärendil et la Guerre de la Colère » (trad. libre)"),
    "N062": ("« Il vint, depuis sa tour de Barad-dûr, et ne proposa pas de bataille. »",
             "Le Silmarillion, Akallabêth (trad. libre)"),
    "N070": ("« Manwë appela Ilúvatar, et pour un temps les Valar déposèrent leur gouvernement d'Arda. »",
             "Le Silmarillion, Akallabêth (trad. libre)"),
    "N074": ("« …désirant réparer les erreurs d'autrefois : avoir voulu garder et isoler les Eldar par leur propre puissance, leur gloire pleinement révélée. »",
             "Contes et légendes inachevés, « Les Istari » (trad. libre)"),
    "N092": ("« Leur coup venait trop tard. Le Seigneur des Ténèbres l'avait prévu… sa fuite n'était qu'une feinte. »",
             "Le Silmarillion, « Les Anneaux de Pouvoir » (trad. libre)"),
    "N097": ("« L'aide viendra souvent des mains des faibles, quand les Sages vacillent. »",
             "Le Silmarillion, « Les Anneaux de Pouvoir » (trad. libre)"),
    "N100": ("« Ne me tentez pas ! …le chemin de l'Anneau vers mon cœur passe par la pitié. »",
             "La Fraternité de l'Anneau, I, 2, « L'Ombre du passé » (trad. libre)"),
    "N103": ("« D'elle, il apprit la pitié et la patience. »",
             "Le Silmarillion, Valaquenta (trad. libre)"),
    "N109": ("« Devenu orgueilleux, impatient et épris de puissance, il chercha à imposer sa volonté par la force. »",
             "Contes et légendes inachevés, « Les Istari » (trad. libre)"),
    "N117": ("« Car moi aussi, je suis un intendant. Ne le saviez-vous pas ? »",
             "Le Retour du Roi, V, 1, « Minas Tirith » (trad. libre)"),
    "N081": ("« …tu raviveras les cœurs, pour la vaillance d'autrefois, dans un monde qui se refroidit. »",
             "Le Silmarillion, « Les Anneaux de Pouvoir » (trad. libre)"),
    "N123": ("« Ce n'est qu'au moment de son départ que l'on sut qu'il gardait depuis longtemps l'Anneau Rouge. »",
             "Le Silmarillion, « Les Anneaux de Pouvoir » (trad. libre)"),
}

PPM = 156  # medido com a voz Fish Clyde (drama-3, bloco), pausas incluídas: 1830 palavras em 11:42 de voz (164,9 ppm só fala; 04/12/2026, build.py)


def limpo(t):
    return re.sub(r"\[[^]]*\]", "", t).strip()


def palavras(t):
    return len(limpo(t).split())


def gerar_roteiro():
    blocos = [{"id": i, "texto": t, "ideia": bool(ide), "capitulo": c} for i, c, ide, t in BLOCOS]
    ids = [b["id"] for b in blocos]
    assert len(ids) == len(set(ids)), "id de bloco repetido"
    for l, (a, f, _) in LOOPS.items():
        assert a in ids and f in ids and ids.index(a) < ids.index(f), f"loop {l} mal posicionado"
    for b in CITACOES:
        assert b in ids, f"citação em bloco inexistente {b}"
    with open(os.path.join(AQUI, "blocos.json"), "w") as f:
        json.dump(blocos, f, ensure_ascii=False, indent=1)
    total = sum(palavras(b["texto"]) for b in blocos)
    # tempos estimados
    acum, tempos = 0, {}
    for b in blocos:
        tempos[b["id"]] = acum * 60 / PPM
        acum += palavras(b["texto"])
    mmss = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
    out = [f"# SCRIPT · lotr-fr/003-gandalf · bíblia v2 · {total} palavras (~{mmss(total * 60 / PPM)} a {PPM} ppm)", "",
           f"Promessa: {PROMESSA}",
           "Títulos: " + " / ".join(f"{k} {v}" for k, v in TITULOS.items()), "",
           "Loops: " + " · ".join(f"**{k}** abre {a} (~{mmss(tempos[a])}) → fecha {f} (~{mmss(tempos[f])}): {d}"
                                  for k, (a, f, d) in LOOPS.items()), ""]
    cap_atual = None
    for b in blocos:
        if b["capitulo"] != cap_atual:
            cap_atual = b["capitulo"]
            nome = dict((c, n) for c, n, _ in CAPITULOS)[cap_atual]
            out += ["", f"## {cap_atual} · {nome} (~{mmss(tempos[b['id']])})", ""]
        cit = CITACOES.get(b["id"])
        marca = " ✦" if b["ideia"] else ""
        out.append(f"**{b['id']}**{marca} [~{mmss(tempos[b['id']])}] {b['texto']}")
        if cit:
            out.append(f"> CARTÃO: {cit[0]} — *{cit[1]}*")
        out.append("")
    with open(os.path.join(AQUI, "SCRIPT.md"), "w") as f:
        f.write("\n".join(out))
    return blocos, tempos, total


if __name__ == "__main__":
    blocos, tempos, total = gerar_roteiro()
    print(f"{len(blocos)} blocos · {total} palavras · ~{total / PPM:.1f} min a {PPM} ppm")
    for k, (a, f_, _) in LOOPS.items():
        print(f"  {k}: {a} {tempos[a]:.0f}s → {f_} {tempos[f_]:.0f}s")
    sb = os.path.join(AQUI, "storyboard.py")
    if os.path.exists(sb):
        import importlib.util
        spec = importlib.util.spec_from_file_location("storyboard", sb)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        m.gerar(blocos, tempos, CITACOES, TITULOS)
