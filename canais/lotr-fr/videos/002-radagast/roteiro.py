#!/usr/bin/env python3
"""lotr-fr/002-radagast · fonte única do roteiro (e, depois, do storyboard).

Gera: SCRIPT.md, blocos.json e, se PLANOS estiver preenchido (storyboard.py ao lado), cenas.json, storyboard.json e
STORYBOARD.md. Bíblia v2 do canal (canais/lotr-fr/biblia/). Rodar: python3 roteiro.py
"""
import json
import os
import re

AQUI = os.path.dirname(os.path.abspath(__file__))

TITULOS = {
    "A": "La vraie mission de Radagast le Brun",
    "B": "Pourquoi Tolkien dit que Radagast a échoué",
    "C": "Radagast et les Aigles : le sauvetage de Gandalf expliqué",
}
PROMESSA = ("Tolkien a jugé Radagast un échec ; la vidéo montre quelle était sa vraie mission (deux règles : Manwë et "
            "Yavanna), pourquoi le verdict dit qu'il a échoué, et pourquoi ce n'est pas un hasard si c'est lui qui a "
            "fait venir l'Aigle qui a sauvé Gandalf (le pacte de Manwë et de Yavanna).")

CAPITULOS = [
    ("0", "Hook", None),
    ("1", "La mission", "LA MISSION"),
    ("2", "Le choix de Yavanna", "LE CHOIX DE YAVANNA"),
    ("3", "Le voyageur malgré lui", "LE VOYAGEUR MALGRÉ LUI"),
    ("4", "Les comptes", "LES COMPTES"),
    ("5", "Le pacte des Aigles", "LE PACTE DES AIGLES"),
    ("6", "Ce qu'il est devenu", "CE QU'IL EST DEVENU"),
    ("7", "Fecho", None),
]

LOOPS = {
    "L1": ("N02", "N71", "Radagast a-t-il échoué ? Et envers qui ?"),
    "L2": ("N17", "N39", "Celui qui l'a fait entrer dans l'histoire, c'est Saroumane, contre son gré."),
    "L3": ("N55", "N67", "Une phrase écrite à l'aube du monde change le verdict : une phrase sur les Aigles."),
}

# (id, capítulo, ideia, texto). Um bloco = um arquivo de áudio. Sem tags de voz (voz Fish nova ainda não escolhida).
BLOCOS = [
    # 0 · HOOK (promessa até 0:15-0:20)
    ("N01", "0", True, "Tolkien a rendu son verdict sur Radagast le Brun. Il a échoué."),
    ("N02", "0", False, "Mais échoué envers qui ? Car Radagast servait deux maîtres."),
    ("N03", "0", False, "Et c'est pourtant lui, celui que Saroumane traitait de fou, qui a fait venir l'Aigle qui a sauvé Gandalf."),
    ("N04", "0", False, "Ce n'était pas un hasard. La clé se trouve dans un pacte, conclu avant même le premier lever du Soleil."),
    ("N05", "0", False, "Aujourd'hui, on ouvre le procès de Radagast, avec les textes de Tolkien pour seules pièces. Et le verdict, c'est vous qui le rendrez."),
    # 1 · LA MISSION
    ("N06", "1", True, "Vers l'an mille du Troisième Âge, cinq messagers des Valar débarquent un par un aux Havres Gris. Cinq vieillards en apparence. Cinq esprits en réalité."),
    ("N10", "1", True, "Leur mission, Tolkien l'écrit dans un essai de mille neuf cent cinquante-quatre : conseiller les Elfes et les Hommes, et unir, dans l'amour et la compréhension, tous ceux que Sauron chercherait à dominer."),
    ("N11", "1", False, "Et dans le même texte, il juge ses magiciens."),
    ("N12", "1", False, "De tous les Istari, un seul resta fidèle : le dernier venu. Radagast, le quatrième, s'éprit des bêtes et des oiseaux, délaissa les Elfes et les Hommes, et passa ses jours parmi les créatures sauvages."),
    ("N13", "1", False, "Les Elfes et les Hommes : c'est exactement ce que la mission demandait, et c'est exactement ce que Radagast a laissé de côté. Voilà la première réponse. Selon la règle de Manwë, le roi des Valar, il a échoué."),
    ("N14", "1", True, "Mais Tolkien a laissé une autre page, beaucoup moins connue. Une simple table, griffonnée dans ses notes. En face de chaque magicien, il inscrit le nom d'un Vala."),
    ("N15", "1", False, "Saroumane, de son vrai nom Curumo, est lié à Aulë, le forgeron. Gandalf, qui s'appelait Olórin, à Manwë et à Varda. Les deux Mages Bleus, à Oromë, le chasseur."),
    ("N16", "1", False, "Et Radagast, qu'on appelait Aiwendil, l'ami des oiseaux, n'est lié qu'à une seule : Yavanna."),
    ("N17", "1", False, "Retenez ce nom. Et retenez ce détail : celui qui a fait entrer Radagast dans l'histoire, c'est Saroumane. Contre son gré."),
    # 2 · LE CHOIX DE YAVANNA
    ("N18", "2", True, "Yavanna, c'est la Reine de la Terre. Grande, vêtue de vert, elle a pensé tout ce qui pousse, des arbres hauts comme des tours jusqu'à la mousse sur les pierres."),
    ("N19", "2", False, "C'est aussi l'épouse d'Aulë. Gardez ça en tête, on y revient tout de suite."),
    ("N20", "2", False, "Quand les Valar choisissent leurs messagers, Yavanna veut qu'il y ait parmi eux quelqu'un des siens. Alors elle demande à Curumo, le futur Saroumane, d'emmener Aiwendil avec lui."),
    ("N21", "2", False, "Les notes de Tolkien sont sèches. Curumo fut obligé d'emmener Aiwendil, pour plaire à Yavanna, l'épouse d'Aulë."),
    ("N22", "2", True, "Regardez bien qui parle à qui. Saroumane est le magicien d'Aulë. Et c'est la femme d'Aulë qui lui impose un compagnon dont il ne veut pas."),
    ("N23", "2", False, "Christopher Tolkien, le fils, qui a édité ces notes, y voit peut-être l'origine du mépris de Saroumane pour Radagast. Une querelle de famille, en quelque sorte. Mais c'est une piste, pas une certitude."),
    ("N24", "2", True, "Alors pourquoi Yavanna tenait-elle tant à envoyer l'un des siens ? Christopher Tolkien le résume ainsi : elle voulait, parmi les Istari, quelqu'un qui aime tout particulièrement les choses qu'elle a créées."),
    ("N25", "2", False, "La voilà, la vraie mission de Radagast. Pas celle du verdict, la sienne. Être, parmi les magiciens, l'ami de tout ce que Yavanna a fait pousser et vivre. Les bêtes, les oiseaux, les arbres."),
    ("N26", "2", False, "Deux maîtres, donc, et deux règles. Celle de Manwë, écrite noir sur blanc. Et celle de Yavanna, que personne n'a jamais mise par écrit."),
    # 3 · LE VOYAGEUR MALGRÉ LUI
    ("N27", "3", True, "Pendant des siècles, Radagast s'en tient à la seconde. Il vit à Rhosgobel, aux lisières de la Grand'Peur, l'ancienne Forêt Noire, entouré de bêtes et d'oiseaux. Il ne voyage jamais."),
    ("N29", "3", True, "Été trois mille dix-huit. Sur la route, non loin de Bree, Gandalf aperçoit un voyageur assis sur un talus, son cheval broutant à côté de lui. C'est Radagast."),
    ("N30", "3", False, "Il est perdu. Il cherche Gandalf dans une région sauvage au nom bizarre : la Comté. Et Gandalf s'étonne. Toi, tu n'as jamais voyagé, sauf poussé par une grande nécessité."),
    ("N31", "3", False, "La nécessité, la voici. Les Neuf sont de retour. Ils ont traversé le Fleuve en secret, déguisés en cavaliers noirs. Et partout, ils demandent où se trouve la Comté."),
    ("N32", "3", False, "Radagast apporte aussi un message de Saroumane le Blanc. S'il le faut, Saroumane aidera Gandalf. Mais Gandalf doit le rejoindre tout de suite."),
    ("N33", "3", False, "Il devait trouver Gandalf avant le milieu de l'été. Il a perdu du temps à le chercher, et veut repartir sur-le-champ."),
    ("N34", "3", True, "C'est là que tout se joue. Gandalf le retient un instant, et lui demande une chose."),
    ("N35", "3", False, "Envoie des messages à toutes les bêtes et à tous les oiseaux qui sont tes amis. Qu'ils portent les nouvelles à Saroumane et à Gandalf. Que les messages aillent à Orthanc."),
    ("N36", "3", False, "Je le ferai, répond Radagast. Et il repart au galop, comme si les Neuf étaient à ses trousses."),
    ("N37", "3", True, "La suite est connue. Le message de Saroumane était un piège. À Orthanc, Gandalf se retrouve prisonnier, tout en haut de la tour."),
    ("N38", "3", False, "Et Saroumane se moque. Radagast le dresseur d'oiseaux ! Radagast le simple ! Radagast le fou ! Il a pourtant eu juste assez d'esprit pour jouer le rôle que je lui avais donné."),
    ("N39", "3", False, "Voilà le deuxième fil. Saroumane avait emmené Radagast en Terre du Milieu à contrecœur. Et c'est encore lui qui l'a fait entrer dans la guerre de l'Anneau, comme messager d'un piège."),
    ("N40", "3", True, "Mais regardez ce qui s'est passé au bord de cette route. En une seule rencontre, Radagast a transmis deux choses. Le message de Saroumane, qui va enfermer Gandalf. Et la demande de Gandalf, qui va le libérer."),
    ("N41", "3", False, "Car Radagast ne voit aucune raison de refuser. Il rentre vers la Grand'Peur, où il a tant d'amis. Et les Aigles des Montagnes se mettent à parcourir le pays."),
    ("N42", "3", False, "Ils voient les loups qui se rassemblent, les orques qui se massent, les Neuf qui vont et viennent. Ils apprennent même la fuite de Gollum. Et ils envoient un messager."),
    ("N43", "3", False, "À la fin de l'été, par une nuit de lune, Gwaihir, le plus rapide des Grands Aigles, arrive sans être attendu au sommet d'Orthanc. Et il emporte Gandalf."),
    ("N44", "3", False, "Gandalf le dira au Conseil d'Elrond : ce fut la ruine du complot de Saroumane. Saroumane avait donné un rôle à Radagast. Sans le savoir, Radagast en a joué deux."),
    # 4 · LES COMPTES
    ("N45", "4", True, "Alors faisons les comptes, avec la règle de Manwë. Cinq messagers, une seule mission."),
    ("N46", "4", False, "Saroumane : devenu orgueilleux, impatient, épris de pouvoir. Il voulait l'emporter sur Sauron par la force, ce que la mission interdisait, et il est tombé dans son piège. Échec."),
    ("N47", "4", False, "Les deux Mages Bleus : partis vers l'Est, jamais revenus. Ont-ils accompli leur tâche, ont-ils péri, ont-ils servi Sauron ? Tolkien écrit qu'on ne le sait pas. Point d'interrogation."),
    ("N48", "4", False, "Gandalf : le seul fidèle, celui qui mène la résistance jusqu'au bout. Réussite."),
    ("N49", "4", False, "Et Radagast : il a délaissé les Elfes et les Hommes. Selon la règle de Manwë, échec. Le verdict de Tolkien tient."),
    ("N50", "4", True, "Tolkien explique même comment c'est possible. Leurs corps étaient de vrais corps d'homme, qui ont faim, qui ont peur, qui se fatiguent. Et ainsi revêtus, les Istari pouvaient, comme les Elfes et les Hommes, se détourner de leur but."),
    ("N51", "4", False, "Saroumane s'en est détourné par soif de pouvoir. Radagast, par amour des bêtes et des oiseaux. Ce n'est pas la même chute. Mais sur le papier, le résultat est le même."),
    ("N52", "4", True, "Sauf que ce papier, Christopher Tolkien l'a annoté. Et à propos de ce verdict, il écrit une phrase étonnante."),
    ("N53", "4", False, "Que Radagast ait négligé sa mission en s'éprenant des créatures sauvages, ce n'est peut-être pas parfaitement en accord avec l'idée qu'il ait été choisi tout exprès par Yavanna."),
    ("N54", "4", False, "Autrement dit, on juge Radagast avec la règle de Manwë, alors qu'il a été choisi par Yavanna. Deux maîtres, deux règles, et une seule colonne remplie."),
    ("N55", "4", False, "Pour remplir la seconde, il faut remonter très loin, avant les Elfes, avant le Soleil. Car il existe une phrase, prononcée à l'aube du monde, qui change tout le verdict. Une phrase sur les Aigles."),
    # 5 · LE PACTE DES AIGLES (payoff)
    ("N56", "5", True, "Au commencement, Aulë le forgeron façonne les Nains. Et Yavanna, son épouse, prend peur. Les Nains auront des haches, et ses arbres ne pourront pas fuir."),
    ("N57", "5", False, "Les arbres, dit-elle, sont longs à croître et prompts à être abattus. Elle va trouver Manwë, et lui confie son inquiétude."),
    ("N58", "5", False, "Manwë se tait longuement. Puis il revient vers elle avec la réponse d'Ilúvatar, le créateur. Les arbres auront leurs gardiens : dans les forêts marcheront les Bergers des Arbres."),
    ("N59", "5", True, "Mais Manwë ajoute autre chose. Et c'est ce passage-là que presque personne ne cite."),
    ("N60", "5", False, "Ta pensée et la mienne ne se sont-elles pas rencontrées, si bien que nous avons pris notre envol ensemble, comme de grands oiseaux au-dessus des nuages ? Cela aussi sera. Avant l'éveil des Enfants viendront les Aigles des Seigneurs de l'Ouest."),
    ("N61", "5", False, "Les Aigles naissent donc d'une rencontre : celle de la pensée de Manwë et de la pensée de Yavanna. Ils appartiennent aux deux."),
    ("N62", "5", False, "Yavanna, ravie, promet que ses arbres monteront assez haut pour abriter les Aigles du Roi. Manwë lui répond que non : seuls les arbres d'Aulë seront assez hauts. Les montagnes."),
    ("N63", "5", False, "Puis il prononce la phrase. Dans les montagnes demeureront les Aigles, et ils entendront la voix de ceux qui nous appellent."),
    ("N64", "5", True, "Revenons maintenant à l'été trois mille dix-huit. Gwaihir, l'Aigle qui sauve Gandalf, descend du vieux Thorondor, le grand aigle de Manwë au Premier Âge."),
    ("N65", "5", False, "Qui a mis les Aigles en mouvement ? Pas Gandalf, prisonnier sur sa tour. C'est le serviteur de Yavanna, l'ami des oiseaux, qui a fait passer le message, de bête en oiseau, jusqu'aux Aigles des Montagnes."),
    ("N66", "5", False, "L'Aigle a entendu. Et il a sauvé Gandalf, c'est-à-dire Olórin, le magicien lié à Manwë."),
    ("N67", "5", False, "Le serviteur de Yavanna appelle. L'Aigle né de Manwë et de Yavanna répond. Le serviteur de Manwë est sauvé. Ce n'était pas un hasard : c'est le pacte de l'aube du monde, qui joue en plein Troisième Âge."),
    ("N68", "5", False, "Attention : ce lien, c'est notre lecture. Tolkien ne l'écrit jamais lui-même. Mais chacune des pièces se trouve dans ses textes."),
    ("N69", "5", True, "Alors, Radagast a-t-il échoué ? Envers Manwë, selon la lettre de la mission : oui. Tolkien le dit, et on ne va pas le contredire."),
    ("N70", "5", False, "Envers Yavanna : il a été exactement ce qu'elle voulait. L'ami de tout ce qu'elle a fait vivre."),
    ("N71", "5", False, "Et le seul jour où les deux colonnes se rejoignent, le jour où la guerre aurait pu basculer, c'est lui qui a appelé. Et c'est l'Aigle des deux qui a répondu."),
    # 6 · CE QU'IL EST DEVENU
    ("N72", "6", True, "Et après ? Le livre le perd. Cet hiver-là, les éclaireurs d'Elrond passent par Rhosgobel. Radagast n'est pas là."),
    ("N73", "6", False, "On ne le revoit ni pendant la guerre, ni après. Tolkien ne lui écrit aucune fin. Seulement cette phrase : il passa ses jours parmi les créatures sauvages."),
    ("N74", "6", False, "On pourrait inventer une dernière scène. On ne le fera pas. Ce que disent les textes suffit : Radagast est resté auprès de ce qu'il aimait. Fidèle, au moins, à l'une de ses deux missions."),
    # 7 · FECHO
    ("N75", "7", True, "Mais Radagast n'était pas l'être le plus étrange de la Terre du Milieu. Il y en avait un autre, plus ancien encore, sur qui l'Anneau Unique n'avait aucun pouvoir."),
    ("N76", "7", False, "Au Conseil d'Elrond, quelqu'un a proposé de lui confier l'Anneau. Ce sera le prochain épisode d'Après l'Anneau."),
    ("N77", "7", False, "Et vous ? Radagast a-t-il échoué ? Rendez votre verdict en commentaire."),
]

# Cartões de citação (bloco → texto na tela + referência). Paráfrase marcada: a tradução francesa exata (Lauzon /
# Contes et légendes inachevés / Le Silmarillion) não foi conferida palavra por palavra; o inglês está no SOURCES.md.
CITACOES = {
    "N10": ("« …unir dans l'amour et la compréhension tous ceux que Sauron chercherait à dominer. »",
            "Contes et légendes inachevés, « Les Istari » (trad. libre)"),
    "N12": ("« De tous les Istari, un seul resta fidèle… Radagast, le quatrième, s'éprit des bêtes et des oiseaux, et délaissa Elfes et Hommes. »",
            "Contes et légendes inachevés, « Les Istari » (trad. libre)"),
    "N21": ("« Curumo fut obligé d'emmener Aiwendil pour plaire à Yavanna, l'épouse d'Aulë. »",
            "Contes et légendes inachevés, « Les Istari », notes (trad. libre)"),
    "N30": ("« Tu n'as jamais été un voyageur, sauf poussé par une grande nécessité. »",
            "La Fraternité de l'Anneau, II, 2, « Le Conseil d'Elrond » (trad. libre)"),
    "N35": ("« Envoie des messages à toutes les bêtes et à tous les oiseaux qui sont tes amis. »",
            "La Fraternité de l'Anneau, II, 2 (trad. libre)"),
    "N38": ("« Radagast le Dresseur d'oiseaux ! Radagast le Simple ! Radagast le Fou ! »",
            "La Fraternité de l'Anneau, II, 2 (trad. libre)"),
    "N53": ("« …pas parfaitement en accord avec l'idée qu'il ait été choisi tout exprès par Yavanna. »",
            "Christopher Tolkien, Contes et légendes inachevés, « Les Istari » (trad. libre)"),
    "N60": ("« Ta pensée et la mienne ne se sont-elles pas rencontrées… comme de grands oiseaux au-dessus des nuages ? »",
            "Le Silmarillion, « Aulë et Yavanna » (trad. libre)"),
    "N63": ("« Dans les montagnes demeureront les Aigles, et ils entendront la voix de ceux qui nous appellent. »",
            "Le Silmarillion, « Aulë et Yavanna » (trad. libre)"),
}

PPM = 155  # bíblia v2, roteiro.md "Tamanho" (medir com a voz Fish escolhida)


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
    out = [f"# SCRIPT · lotr-fr/002-radagast · bíblia v2 · {total} palavras (~{mmss(total * 60 / PPM)} a {PPM} ppm)", "",
           f"Promessa: {PROMESSA}",
           f"Títulos: T1 {TITULOS['A']} / T2 {TITULOS['B']} / T3 {TITULOS['C']}", "",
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
