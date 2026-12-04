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
    ("1", "La note en marge", "LA NOTE EN MARGE"),
    ("2", "Le pacte", "LE PACTE"),
    ("3", "Ceux qui appellent", "CEUX QUI APPELLENT"),
    ("4", "L'appel de 3018", "L'APPEL"),
    ("5", "Les deux colonnes", "LES DEUX COLONNES"),
    ("6", "Ce qu'il est devenu", "CE QU'IL EST DEVENU"),
    ("7", "Fecho", None),
]

# r2 (crivo de ângulo r1 reprovado): hook pela nota de Christopher Tolkien; pacto ANTES de 3018; precedentes próprios
# (Fingon/Thorondor, Beren e Lúthien); Bree resumido; placar de Manwë no fim como contraprova.
LOOPS = {
    "L1": ("N02", "N62", "Échoué, mais envers qui ?"),
    "L2": ("N17", "N53", "La colonne de Yavanna est vide ; un texte d'avant le Soleil va la remplir."),
    "L3": ("N28", "N50", "Avant Radagast, Tolkien raconte deux appels de ce genre. La troisième fois, c'est lui qui appellera."),
}

# (id, capítulo, ideia, texto). Um bloco = um arquivo de áudio. Sem tags de voz (voz Fish nova ainda não escolhida).
BLOCOS = [
    # 0 · HOOK (promessa até ~0:20)
    ("N01", "0", True, "Radagast le Brun a échoué. C'est le verdict de Tolkien lui-même. Mais son fils, en relisant la page, a noté que ça ne collait pas."),
    ("N02", "0", False, "Échoué, mais envers qui ? Car Radagast servait deux maîtres."),
    ("N03", "0", False, "Et c'est à son appel que l'Aigle est venu sauver Gandalf. Ce n'était pas un hasard : c'était un pacte, conclu avant le premier lever du Soleil."),
    ("N04", "0", False, "Aujourd'hui, on rouvre le dossier, textes de Tolkien à l'appui. Et le verdict, c'est vous qui le rendrez."),
    # 1 · LA NOTE EN MARGE
    ("N05", "1", True, "Dans un essai sur ses magiciens, longtemps resté inédit, Tolkien écrit leur mission : conseiller les Elfes et les Hommes, et unir, dans l'amour et la compréhension, tous ceux que Sauron chercherait à dominer."),
    ("N06", "1", False, "Puis il les juge. Un seul resta fidèle. Radagast, lui, s'éprit des bêtes et des oiseaux, et délaissa les Elfes et les Hommes."),
    ("N07", "1", False, "Précisément ceux que la mission lui demandait de rassembler. Selon la règle de Manwë, le roi des Valar, Radagast a échoué."),
    ("N08", "1", True, "Ce texte dort dans les tiroirs jusqu'en mille neuf cent quatre-vingt, quand Christopher Tolkien, qui a passé sa vie à éditer les manuscrits de son père, le publie dans les Contes et légendes inachevés. Et en marge du verdict, il glisse un commentaire que presque personne ne cite."),
    ("N09", "1", False, "Que Radagast ait négligé sa mission en s'éprenant des créatures sauvages, ce n'est peut-être pas parfaitement en accord avec l'idée qu'il ait été choisi tout exprès par Yavanna."),
    ("N10", "1", False, "Choisi par Yavanna. Pas par Manwë."),
    ("N11", "1", True, "Car dans ces mêmes papiers, Tolkien a dressé une petite table. En face de chaque magicien, le nom d'un Vala. Gandalf : Manwë et Varda. Saroumane : Aulë, le forgeron. Les deux Mages Bleus : Oromë, le chasseur. Et Radagast : Yavanna, seule."),
    ("N12", "1", False, "Une autre note dit comment il est parti. Saroumane fut obligé de l'emmener, pour plaire à Yavanna."),
    ("N13", "1", False, "Et ce qu'elle voulait, son fils le résume en une ligne : parmi les Istari, quelqu'un qui aime tout particulièrement les choses qu'elle a créées."),
    ("N14", "1", False, "La voilà, la vraie mission de Radagast. Être l'ami de tout ce que Yavanna fait pousser et vivre."),
    ("N15", "1", False, "Deux maîtres, donc, et deux règles. Sur notre tableau, la colonne de Manwë est remplie, avec un échec."),
    ("N16", "1", False, "Celle de Yavanna est vide. Personne ne l'a jamais mise par écrit."),
    ("N17", "1", False, "Personne ? Pas tout à fait. Il existe un texte qui peut la remplir. Il date d'avant le Soleil, et il parle d'oiseaux."),
    # 2 · LE PACTE
    ("N18", "2", True, "Au commencement, Aulë le forgeron, trop impatient pour attendre, façonne en secret les Nains. Et Yavanna, son épouse, prend peur. Les Nains auront des haches, et ses arbres ne pourront pas fuir."),
    ("N19", "2", False, "Les arbres, dit-elle, sont longs à croître et prompts à être abattus. Elle va trouver Manwë."),
    ("N20", "2", False, "Manwë se tait longuement, puis lui rapporte la réponse d'Ilúvatar, le créateur. Les arbres auront leurs gardiens : dans les forêts marcheront les Bergers des Arbres."),
    ("N21", "2", True, "Mais il ajoute autre chose. Et c'est ce passage qui nous intéresse."),
    ("N22", "2", False, "Ta pensée et la mienne ne se sont-elles pas rencontrées, si bien que nous avons pris notre envol ensemble, comme de grands oiseaux au-dessus des nuages ? Cela aussi sera. Avant l'éveil des Enfants viendront les Aigles des Seigneurs de l'Ouest."),
    ("N23", "2", False, "Les Aigles naissent donc d'une rencontre : la pensée de Manwë et celle de Yavanna. Ils appartiennent aux deux maîtres de notre histoire."),
    ("N24", "2", False, "Et ce n'est pas un hasard si Manwë parle d'oiseaux. Au sommet du Taniquetil, des esprits en forme de faucons et d'aigles vont et viennent sans cesse dans son palais, et lui rapportent ce qui se passe dans le monde."),
    ("N25", "2", False, "Yavanna, ravie, promet que ses arbres monteront assez haut pour abriter les Aigles du Roi. Manwë répond que non : seuls les arbres d'Aulë seront assez hauts. Autrement dit, les montagnes."),
    ("N26", "2", False, "Puis il prononce la phrase. Dans les montagnes demeureront les Aigles, et ils entendront la voix de ceux qui nous appellent."),
    ("N27", "2", True, "Remarquez le mot. Pas ceux qui m'appellent. Ceux qui nous appellent. Manwë parle pour lui et pour Yavanna."),
    ("N28", "2", False, "Retenez bien cette promesse. Avant Radagast, Tolkien raconte au moins deux appels de ce genre. La troisième fois, c'est lui qui appellera."),
    # 3 · CEUX QUI APPELLENT
    ("N29", "3", True, "Premier appel, au Premier Âge. Le prince elfe Maedhros est enchaîné par le poignet à une falaise du Thangorodrim, la forteresse de Morgoth. Son ami Fingon le retrouve, mais ne peut pas l'atteindre."),
    ("N30", "3", False, "Alors Fingon lève les yeux et appelle. Ô Roi à qui tous les oiseaux sont chers, souviens-toi des Noldor dans leur détresse."),
    ("N31", "3", False, "La prière est entendue aussitôt. Thorondor, le roi des Aigles, le plus grand oiseau qui ait jamais existé, trente brasses d'envergure, descend des hauteurs et porte Fingon jusqu'à son ami."),
    ("N32", "3", False, "Remarquez : Fingon n'appelle pas les Aigles. Il appelle Manwë. Et c'est un Aigle qui répond. Le même Thorondor qui, plus tard, lacérera le visage de Morgoth lui-même."),
    ("N33", "3", False, "Tolkien précise pourquoi il était là. Manwë avait installé les Aigles dans les montagnes du Nord pour surveiller Morgoth, et ils lui rapportaient les nouvelles de la Terre du Milieu. Notez ce détail : les Aigles sont des messagers avant d'être des sauveteurs. On va le retrouver."),
    ("N34", "3", True, "Deuxième appel, et celui-là, on l'oublie toujours. Beren et Lúthien s'échappent d'Angband avec un Silmaril, et Beren s'effondre au pied des murailles."),
    ("N35", "3", False, "Mais depuis des jours, parmi les bêtes et les oiseaux, la nouvelle de sa détresse court de l'un à l'autre. Le grand chien Huan a demandé à toutes les créatures de veiller."),
    ("N36", "3", False, "Et Thorondor, qui survole les terres de Morgoth, voit, descend, et emporte les deux amants au-dessus des nuages."),
    ("N37", "3", False, "Retenez le mécanisme. Les bêtes et les oiseaux font passer le mot. Les Aigles entendent. Et ils viennent."),
    ("N38", "3", False, "Or Gwaihir, l'Aigle du Troisième Âge, descend précisément du vieux Thorondor. La lignée des Aigles de Manwë est toujours là."),
    # 4 · L'APPEL DE 3018
    ("N39", "4", True, "Il ne manque qu'une chose pour que la promesse joue une troisième fois : quelqu'un, au Troisième Âge, qui parle encore aux bêtes et aux oiseaux. Et il y en a un. Il vit à Rhosgobel, aux lisières de la Grand'Peur."),
    ("N40", "4", False, "Le Silmarillion oppose même les deux magiciens en une phrase. Radagast était l'ami de toutes les bêtes et de tous les oiseaux ; Saroumane, lui, fréquentait surtout les Hommes. Sur le papier, c'est Saroumane qui fait son travail. Gardez ça pour le tableau final."),
    ("N41", "4", False, "Été trois mille dix-huit. Radagast, qui ne quitte jamais sa forêt, fait tout le chemin jusqu'aux environs de Bree pour trouver Gandalf."),
    ("N42", "4", False, "Il apporte deux nouvelles. Les Neuf sont de retour et cherchent la Comté. Et Saroumane offre son aide, à condition que Gandalf vienne tout de suite."),
    ("N43", "4", False, "Gandalf, lui, ne demande qu'une chose. Envoie des messages à toutes les bêtes et à tous les oiseaux qui sont tes amis. Que les nouvelles aillent à Orthanc."),
    ("N44", "4", False, "Je le ferai, répond Radagast. Gandalf dira que Radagast ne voyait aucune raison de refuser. Et il repart aussitôt, comme si les Neuf étaient à ses trousses."),
    ("N45", "4", True, "Le message de Saroumane était un piège. À Orthanc, Gandalf se retrouve prisonnier au sommet de la tour. Et Saroumane ricane : Radagast le Simple ! Radagast le Fou !"),
    ("N46", "4", False, "Pendant ce temps, exactement comme au Premier Âge, le mot passe de bête en oiseau. Les Aigles des Montagnes parcourent le pays. Ils voient les loups qui se rassemblent, les orques qui se massent, les Neuf qui vont et viennent. Ils apprennent même la fuite de Gollum."),
    ("N47", "4", False, "À la fin de l'été, par une nuit de lune, Gwaihir arrive sans être attendu au sommet d'Orthanc. Et il emporte Gandalf."),
    ("N48", "4", True, "Et écoutez ce que l'Aigle lui dit en vol. Je peux te porter loin, mais pas au bout du monde. On m'a envoyé porter des nouvelles, pas des fardeaux."),
    ("N49", "4", False, "Des nouvelles. Gwaihir n'est pas venu en sauveteur. Il est venu en messager, au bout de la chaîne que Radagast a lancée. Ce n'est pas Gandalf qui a appelé : il était enfermé. Celui qui a appelé, c'est le serviteur de Yavanna."),
    ("N50", "4", False, "Fingon avait appelé Manwë. Les bêtes avaient fait passer le mot pour Beren. En trois mille dix-huit, c'est l'ami des oiseaux qui appelle, et l'Aigle né de la pensée de Manwë et de Yavanna qui répond."),
    ("N51", "4", False, "Et qui est sauvé ? Gandalf, c'est-à-dire Olórin, le magicien lié à Manwë. Le serviteur de Yavanna appelle, le serviteur de Manwë est sauvé."),
    ("N52", "4", False, "Gandalf le dira lui-même au Conseil d'Elrond : ce fut la ruine du complot de Saroumane."),
    ("N53", "4", False, "Voilà de quoi remplir la colonne de Yavanna. Une ligne, mais pas n'importe laquelle."),
    ("N54", "4", False, "Attention : ce lien entre le pacte et le sauvetage, c'est notre lecture. Tolkien ne l'écrit nulle part. Mais chacune des pièces se trouve dans ses textes."),
    # 5 · LES DEUX COLONNES
    ("N55", "5", True, "Reprenons donc le tableau, ligne par ligne, avec les deux règles cette fois."),
    ("N56", "5", False, "Saroumane, le magicien d'Aulë. Devenu orgueilleux et avide de pouvoir, il a voulu vaincre Sauron par la force, ce que la mission interdisait, et il est tombé dans son piège. Échec."),
    ("N57", "5", False, "Les deux Mages Bleus : partis vers l'Est, jamais revenus. Tolkien écrit qu'on ne sait pas ce qu'ils sont devenus. Point d'interrogation."),
    ("N58", "5", False, "Gandalf : le seul fidèle, l'âme de la résistance jusqu'à la victoire. Réussite. Mais il aura eu besoin d'un Aigle plus d'une fois. Après sa chute contre le Balrog, c'est encore Gwaihir qui le retrouve. Et Gandalf lui dit : décidément, mon destin est d'être ton fardeau. Et encore une fois, tout à la fin, il monte sur Gwaihir pour aller chercher Frodon et Sam sur les pentes de la Montagne du Destin."),
    ("N59", "5", False, "Et Radagast. Colonne de Manwë : il a délaissé les Elfes et les Hommes. Échec. Tolkien le dit, et on ne le contredira pas."),
    ("N60", "5", False, "Colonne de Yavanna : il a été exactement ce qu'elle voulait, l'ami de tout ce qu'elle a fait vivre. Et le seul jour où les deux colonnes se rejoignent, le jour où la guerre aurait pu basculer, c'est lui qui appelle."),
    ("N61", "5", False, "Voilà l'ironie du tableau. Saroumane, qui fréquentait les Hommes, les a trahis. Radagast, qui les avait délaissés, a sauvé celui qui allait les mener à la victoire."),
    ("N62", "5", True, "Alors, échoué envers qui ? Envers Manwë, sur le papier. Mais sans le magicien qui avait échoué, le seul qui était resté fidèle serait peut-être encore sur sa tour."),
    # 6 · CE QU'IL EST DEVENU
    ("N63", "6", True, "Et après ? Le livre le perd. Cet hiver-là, les éclaireurs d'Elrond, partis chercher des nouvelles des Cavaliers noirs, passent par Rhosgobel. Radagast n'est pas là."),
    ("N64", "6", False, "On ne le revoit ni pendant la guerre, ni après. Tolkien ne lui écrit aucune fin. Seulement cette phrase : il passa ses jours parmi les créatures sauvages."),
    ("N65", "6", False, "On pourrait inventer une dernière scène. On ne le fera pas. Ce que disent les textes suffit : Radagast est resté auprès de ce qu'il aimait. Fidèle, au moins, à l'un de ses deux maîtres."),
    # 7 · FECHO
    ("N66", "7", True, "Mais Radagast n'était pas l'être le plus étrange de la Terre du Milieu. Il y en avait un autre, plus ancien encore, sur qui l'Anneau Unique n'avait aucun pouvoir."),
    ("N67", "7", False, "Au Conseil d'Elrond, quelqu'un a proposé de lui confier l'Anneau. Ce sera le prochain épisode d'Après l'Anneau."),
    ("N68", "7", False, "Et vous ? Radagast a-t-il échoué ? Rendez votre verdict en commentaire."),
]

# Cartões de citação (bloco → texto na tela + referência). Paráfrase marcada: a tradução francesa exata (Lauzon /
# Contes et légendes inachevés / Le Silmarillion) não foi conferida palavra por palavra; o inglês está no SOURCES.md.
CITACOES = {
    "N05": ("« …unir dans l'amour et la compréhension tous ceux que Sauron chercherait à dominer. »",
            "Contes et légendes inachevés, « Les Istari » (trad. libre)"),
    "N06": ("« Un seul resta fidèle… Radagast, le quatrième, s'éprit des bêtes et des oiseaux, et délaissa Elfes et Hommes. »",
            "Contes et légendes inachevés, « Les Istari » (trad. libre)"),
    "N09": ("« …pas parfaitement en accord avec l'idée qu'il ait été choisi tout exprès par Yavanna. »",
            "Christopher Tolkien, Contes et légendes inachevés, « Les Istari » (trad. libre)"),
    "N22": ("« Ta pensée et la mienne ne se sont-elles pas rencontrées… comme de grands oiseaux au-dessus des nuages ? »",
            "Le Silmarillion, « Aulë et Yavanna » (trad. libre)"),
    "N26": ("« Dans les montagnes demeureront les Aigles, et ils entendront la voix de ceux qui nous appellent. »",
            "Le Silmarillion, « Aulë et Yavanna » (trad. libre)"),
    "N30": ("« Ô Roi à qui tous les oiseaux sont chers… souviens-toi des Noldor dans leur détresse ! »",
            "Le Silmarillion, « Le retour des Noldor » (trad. libre)"),
    "N43": ("« Envoie des messages à toutes les bêtes et à tous les oiseaux qui sont tes amis. »",
            "La Fraternité de l'Anneau, II, 2, « Le Conseil d'Elrond » (trad. libre)"),
    "N48": ("« On m'a envoyé porter des nouvelles, pas des fardeaux. »",
            "La Fraternité de l'Anneau, II, 2, « Le Conseil d'Elrond » (trad. libre)"),
    "N12": ("« Curumo fut obligé d'emmener Aiwendil pour plaire à Yavanna, l'épouse d'Aulë. »",
            "Contes et légendes inachevés, « Les Istari », notes (trad. libre)"),
    "N45": ("« Radagast le Dresseur d'oiseaux ! Radagast le Simple ! Radagast le Fou ! »",
            "La Fraternité de l'Anneau, II, 2, « Le Conseil d'Elrond » (trad. libre)"),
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
