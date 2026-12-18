"""Planner repas : guide, 4 semaines de menus remplis, 50 idées, recettes, saisons, conservation."""
from .base import (ENCRE, GRIS, JOURS, LIGNE, M, MOIS, SAUGE, SAUGE_CLAIR, TERRA, TERRA_CLAIR,
                   W, H, WHITE, bandeau, champ, entete, liste_cases, lignes, para, pied, tableau,
                   titre2, mm, grille_blocs)

PIED = "Repas & Courses"


def p_guide(c):
    y = entete(c, "Organiser ses repas en 30 minutes par semaine", "La méthode, étape par étape.")
    w = W - 2 * M
    etapes = [
        ("1. Regardez ce que vous avez déjà (5 min)", "Ouvrez le frigo, le congélateur et les placards. "
         "Notez dans l'<b>Inventaire</b> ce qui doit être consommé vite : ces produits seront la base de vos menus."),
        ("2. Remplissez le menu de la semaine (10 min)", "Commencez par les dîners. Gardez une soirée "
         "« restes » et une soirée « simple » (omelette, pâtes, soupe). Prévoyez de cuisiner en double un plat "
         "pour le déjeuner du lendemain. Manque d'inspiration ? Piochez dans les <b>4 semaines de menus</b> "
         "déjà remplies et les <b>50 idées de repas rapides</b>."),
        ("3. Faites la liste de courses par rayon (10 min)", "Reprenez chaque repas et notez les ingrédients "
         "manquants dans le bon rayon. En magasin, vous ne passerez qu'une fois dans chaque allée et vous "
         "éviterez les achats impulsifs."),
        ("4. Préparez à l'avance (option, 1 à 2 h)", "Le week-end : laver et couper les légumes, cuire une "
         "grande quantité de riz ou de pâtes, préparer une sauce, une soupe et une vinaigrette. En semaine, "
         "il ne reste plus qu'à assembler."),
    ]
    for t, txt in etapes:
        y = titre2(c, M, y, t)
        y = para(c, M, y, w, txt, 10) - 2.5 * mm
    y = bandeau(c, M, y - 2 * mm, w, "Nos astuces anti-gaspillage", couleur=TERRA) - 3 * mm
    astuces = ["Rangez les produits les plus anciens <b>devant</b> dans le frigo.",
               "Congelez le pain en tranches : il se toaste directement.",
               "Légumes fatigués = soupe, gratin, quiche ou poêlée.",
               "Fruits trop mûrs = compote, smoothie ou gâteau.",
               "Notez la date sur chaque boîte que vous congelez.",
               "« À consommer de préférence avant » (DDM) n'est pas une date limite stricte : "
               "le produit reste généralement bon après. La DLC (« à consommer jusqu'au »), elle, se respecte."]
    for a in astuces:
        y = para(c, M + 4 * mm, y, w - 4 * mm, "• " + a, 9.5, apres=1.3 * mm)
    pied(c)
    c.showPage()


MENUS = [
    [("Salade de lentilles, œuf dur", "Soupe de légumes, tartines de chèvre"),
     ("Restes de soupe + quiche", "Poulet rôti, pommes de terre au four"),
     ("Wrap au poulet (restes)", "Pâtes au pesto, tomates cerises"),
     ("Taboulé maison", "Omelette aux champignons, salade"),
     ("Riz cantonais", "Pizza maison"),
     ("Croque-monsieur, crudités", "Chili con carne, riz"),
     ("Restes de chili", "Gratin de courgettes, jambon")],
    [("Salade de pâtes au thon", "Curry de pois chiches, riz"),
     ("Restes de curry", "Saumon au four, haricots verts"),
     ("Croque-monsieur, crudités", "Gnocchis tomate-mozzarella"),
     ("Salade niçoise", "Soupe de potiron, pain grillé"),
     ("Quiche aux poireaux, salade", "Burgers maison, potatoes"),
     ("Restes de quiche", "Lasagnes à la bolognaise"),
     ("Poulet basquaise, riz", "Restes de lasagnes, salade")],
    [("Wraps houmous et crudités", "Hachis parmentier"),
     ("Restes de hachis", "Poisson blanc, purée de carottes"),
     ("Salade de riz", "Crêpes salées jambon-fromage"),
     ("Soupe de lentilles corail", "Poêlée de légumes, œufs au plat"),
     ("Pâtes carbonara", "Tarte tomate-moutarde"),
     ("Restes de tarte, salade", "Fajitas au poulet"),
     ("Rôti de porc, petits pois-carottes", "Velouté de légumes, fromage")],
    [("Sandwich au rôti (restes)", "Riz sauté aux légumes et œuf"),
     ("Salade de pommes de terre", "Boulettes sauce tomate, pâtes"),
     ("Restes de boulettes", "Cake salé jambon-olives, salade"),
     ("Taboulé de quinoa", "Dahl de lentilles, riz"),
     ("Restes de dahl", "Pizza maison"),
     ("Bowl riz, thon, avocat", "Pot-au-feu"),
     ("Restes de pot-au-feu", "Tortilla (omelette aux pommes de terre)")],
]


def p_menu_rempli(c, i):
    y = entete(c, f"Menus prêts à l'emploi — semaine {i + 1}",
               "Des repas simples et économiques. Adaptez selon vos goûts et la saison.")
    cols = [("Jour", 28 * mm), ("Déjeuner", 76 * mm), ("Dîner", 76 * mm)]
    y = tableau(c, M, y, cols, 7, h_ligne=16 * mm,
                valeurs=[(JOURS[k],) + MENUS[i][k] for k in range(7)], taille_val=9.5) - 8 * mm
    half = (W - 2 * M - 8 * mm) / 2
    bandeau(c, M, y, half, "Préparer le week-end", couleur=TERRA)
    prep = {0: ["Soupe de légumes (x2)", "Laver et couper les crudités", "Cuire les lentilles", "Pâte à pizza"],
            1: ["Sauce bolognaise (lasagnes)", "Curry de pois chiches", "Pâte brisée (quiche)", "Vinaigrette"],
            2: ["Hachis parmentier", "Pâte à crêpes", "Riz pour la salade", "Soupe de lentilles"],
            3: ["Boulettes (en double)", "Cake salé", "Dahl de lentilles", "Pâte à pizza"]}[i]
    liste_cases(c, M, y - 7 * mm, half, 6, textes=prep)
    bandeau(c, M + half + 8 * mm, y, half, "Mes modifications")
    lignes(c, M + half + 8 * mm, y - 7 * mm, half, 6)
    pied(c)
    c.showPage()


RAPIDES = ["Pâtes au pesto et tomates cerises", "Omelette aux fines herbes", "Croque-monsieur, salade",
           "Riz sauté aux légumes et œuf", "Wraps poulet-crudités", "Quesadillas au fromage",
           "Gnocchis poêlés, épinards", "Soupe miso, nouilles", "Salade grecque", "Tartines chèvre-miel",
           "Œufs cocotte", "Pâtes au thon et citron", "Bruschettas tomate-basilic", "Poêlée de légumes et lardons",
           "Saumon poêlé, riz", "Couscous express (semoule, légumes, pois chiches)", "Pizza sur pain pita",
           "Salade de lentilles", "Taboulé", "Croquettes de thon", "Velouté de petits pois",
           "Pâtes carbonara", "Galettes de pommes de terre", "Burger maison", "Nouilles sautées au poulet",
           "Shakshuka (œufs à la tomate)", "Bowl riz-thon-avocat", "Hot-dogs maison", "Salade César",
           "Tortellinis à la crème", "Crêpes salées", "Soupe de tomates, toasts au fromage",
           "Curry de légumes au lait de coco", "Poulet à la crème et champignons", "Tacos au bœuf haché",
           "Salade de pâtes", "Risotto express aux champignons", "Filet de poisson, purée",
           "Frittata aux restes de légumes", "Steak haché, haricots verts", "Fajitas", "Pâtes aux courgettes et feta",
           "Salade niçoise", "Brochettes de poulet, semoule", "Tarte fine tomate-moutarde (pâte toute prête)",
           "Chili sin carne", "Sandwich club", "Œufs brouillés, saumon fumé", "Polenta crémeuse, légumes rôtis",
           "Raclette ou tartiflette express"]


def p_rapides(c):
    y = entete(c, "50 idées de repas rapides", "Moins de 25 minutes, pour les soirs sans inspiration.")
    half = (W - 2 * M - 8 * mm) / 2
    pas = (y - 20 * mm) / 25
    for col in range(2):
        x = M + col * (half + 8 * mm)
        for i in range(25):
            n = col * 25 + i
            yy = y - (i + 1) * pas
            c.setFillColor(SAUGE_CLAIR if i % 2 == 0 else WHITE)
            c.rect(x, yy, half, pas, stroke=0, fill=1)
            c.setFont("Helvetica-Bold", 8)
            c.setFillColor(TERRA)
            c.drawRightString(x + 7 * mm, yy + pas / 2 - 1.2 * mm, str(n + 1))
            c.setFont("Helvetica", 8.8)
            c.setFillColor(ENCRE)
            c.drawString(x + 9 * mm, yy + pas / 2 - 1.2 * mm, RAPIDES[n])
    pied(c)
    c.showPage()


SAISON = [
    ("carotte, céleri, chou, endive, épinard, mâche, panais, poireau, potiron, topinambour",
     "clémentine, kiwi, orange, pamplemousse, poire, pomme"),
    ("carotte, chou, endive, épinard, mâche, navet, panais, poireau, salsifis",
     "citron, kiwi, orange, pamplemousse, poire, pomme"),
    ("carotte, chou-fleur, endive, épinard, navet, poireau, radis",
     "citron, kiwi, orange, poire, pomme"),
    ("asperge, blette, carotte nouvelle, épinard, laitue, petit pois, radis",
     "kiwi, pomme, rhubarbe"),
    ("artichaut, asperge, concombre, fève, laitue, petit pois, radis",
     "cerise (fin mai), fraise, rhubarbe"),
    ("concombre, courgette, haricot vert, laitue, petit pois, tomate",
     "abricot, cerise, fraise, framboise, melon"),
    ("aubergine, concombre, courgette, haricot vert, poivron, tomate",
     "abricot, framboise, melon, myrtille, nectarine, pastèque, pêche"),
    ("aubergine, courgette, haricot vert, maïs, poivron, tomate",
     "figue, melon, mûre, pastèque, pêche, prune"),
    ("brocoli, champignon, courgette, poivron, potiron, tomate",
     "figue, poire, pomme, prune, raisin"),
    ("brocoli, carotte, céleri, champignon, chou, courge, potiron",
     "châtaigne, coing, poire, pomme, raisin"),
    ("céleri, chou, endive, mâche, panais, poireau, potiron",
     "châtaigne, clémentine, kiwi, poire, pomme"),
    ("carotte, céleri, chou, endive, mâche, panais, poireau",
     "clémentine, kiwi, orange, poire, pomme"),
]


def p_saisons(c):
    y = entete(c, "Fruits et légumes de saison", "En France métropolitaine. De saison = meilleur goût et meilleur prix.")
    cw = (W - 2 * M - 6 * mm) / 2
    bh = (y - 18 * mm - 5 * 4 * mm) / 6
    for i in range(12):
        col, r = i % 2, i // 2
        x = M + col * (cw + 6 * mm)
        yy = y - r * (bh + 4 * mm)
        c.setFillColor(SAUGE_CLAIR if (r + col) % 2 == 0 else TERRA_CLAIR)
        c.roundRect(x, yy - bh, cw, bh, 2 * mm, stroke=0, fill=1)
        c.setFont("Times-BoldItalic", 13)
        c.setFillColor(TERRA)
        c.drawString(x + 3 * mm, yy - 6 * mm, MOIS[i])
        yy2 = para(c, x + 3 * mm, yy - 8 * mm, cw - 6 * mm, f"<b>Légumes :</b> {SAISON[i][0]}", 9, apres=1.2 * mm)
        para(c, x + 3 * mm, yy2, cw - 6 * mm, f"<b>Fruits :</b> {SAISON[i][1]}", 9)
    pied(c)
    c.showPage()


CONSERVATION = [
    ("Viande hachée crue", "1 à 2 jours", "3 à 4 mois"),
    ("Volaille crue", "1 à 2 jours", "9 à 12 mois"),
    ("Viande crue (rôti, steak)", "2 à 3 jours", "6 à 12 mois"),
    ("Poisson cru", "1 à 2 jours", "3 à 6 mois"),
    ("Jambon / charcuterie ouverte", "3 à 5 jours", "1 à 2 mois"),
    ("Restes de plats cuisinés", "3 jours", "2 à 3 mois"),
    ("Soupe maison", "3 jours", "2 à 3 mois"),
    ("Riz / pâtes cuits", "2 à 3 jours", "1 à 2 mois"),
    ("Lait ouvert", "3 à 4 jours", "Déconseillé"),
    ("Yaourts", "Voir la date", "Déconseillé"),
    ("Fromage à pâte dure", "3 à 4 semaines", "Possible (pour cuisiner)"),
    ("Beurre", "Voir la date", "6 à 9 mois"),
    ("Œufs frais (en coquille)", "Voir la date", "Non (battus : 6 mois)"),
    ("Pain", "Non (à température ambiante)", "3 mois"),
    ("Légumes blanchis", "—", "8 à 12 mois"),
    ("Fruits rouges", "2 à 3 jours", "8 à 12 mois"),
    ("Herbes fraîches", "4 à 7 jours", "6 mois (hachées)"),
    ("Sauce tomate maison", "4 à 5 jours", "4 à 6 mois"),
]


def p_conservation(c):
    y = entete(c, "Combien de temps ça se garde ?", "Durées indicatives, une fois l'emballage ouvert ou le plat cuisiné.")
    cols = [("Aliment", 72 * mm), ("Réfrigérateur (0-4 °C)", 54 * mm), ("Congélateur (-18 °C)", 54 * mm)]
    y = tableau(c, M, y, cols, len(CONSERVATION), h_ligne=9 * mm, valeurs=CONSERVATION, taille_val=9) - 6 * mm
    para(c, M, y, W - 2 * M, "<b>À savoir :</b> ces durées sont des repères. Respectez toujours la date limite "
         "(DLC) inscrite sur l'emballage. Laissez refroidir les plats avant de les mettre au frigo (moins de 2 h), "
         "ne recongelez jamais un aliment décongelé cru, et décongelez au réfrigérateur plutôt qu'à "
         "température ambiante. En cas de doute (odeur, aspect), jetez.", 9, GRIS)
    pied(c)
    c.showPage()


def p_conversions(c):
    y = entete(c, "Mesures et équivalences", "Pour cuisiner sans balance.")
    half = (W - 2 * M - 8 * mm) / 2
    t1 = [("1 cuillère à café", "5 ml"), ("1 cuillère à soupe", "15 ml"), ("1 tasse à café", "10 cl"),
          ("1 verre (type moutarde)", "20 cl"), ("1 bol", "35 cl"), ("1 pot de yaourt", "12,5 cl"),
          ("1 litre", "100 cl = 1 000 ml")]
    t2 = [("Farine", "1 c. à soupe ≈ 10 g".replace("≈", "env.")), ("Sucre", "1 c. à soupe env. 15 g"),
          ("Beurre", "1 c. à soupe env. 15 g"), ("Riz cru", "1 verre env. 180 g"),
          ("Farine", "1 verre env. 120 g"), ("Sucre", "1 verre env. 180 g"), ("Œuf moyen", "env. 50 g sans coquille")]
    bandeau(c, M, y, half, "Volumes")
    tableau(c, M, y - 9 * mm, [("Mesure", half * 0.55), ("Équivalent", half * 0.45)], len(t1),
            h_ligne=8 * mm, valeurs=t1, taille_val=9)
    x = M + half + 8 * mm
    bandeau(c, x, y, half, "Poids", couleur=TERRA)
    tableau(c, x, y - 9 * mm, [("Ingrédient", half * 0.35), ("Équivalent", half * 0.65)], len(t2),
            h_ligne=8 * mm, valeurs=t2, taille_val=9)
    y -= 9 * mm + 7 * mm + 7 * 8 * mm + 10 * mm
    bandeau(c, M, y, W - 2 * M, "Températures du four (thermostat x 30 = °C)")
    th = [(f"Th. {i}", f"{i * 30} °C", u) for i, u in
          [(3, "Meringues, séchage"), (4, "Cuisson douce, crème"), (5, "Gâteaux moelleux, cakes"),
           (6, "La plupart des gâteaux, gratins"), (7, "Tartes, quiches, rôtis"), (8, "Pizzas, pâte feuilletée"),
           (9, "Gratiner, saisir")]]
    y = tableau(c, M, y - 9 * mm, [("Thermostat", 40 * mm), ("Température", 40 * mm), ("Idéal pour", 100 * mm)],
                len(th), h_ligne=8 * mm, valeurs=th, taille_val=9) - 6 * mm
    para(c, M, y, W - 2 * M, "Les fours varient : en chaleur tournante, baissez de 10 à 20 °C ou raccourcissez "
         "un peu la cuisson. Vérifiez la cuisson d'un gâteau avec la pointe d'un couteau : elle doit ressortir sèche.",
         9, GRIS)
    pied(c)
    c.showPage()


RECETTES = [
    ("Pâte à crêpes", "env. 15 crêpes", "10 min + 1 h de repos", "2 min par crêpe",
     ["250 g de farine", "4 œufs", "50 cl de lait", "1 pincée de sel", "50 g de beurre fondu",
      "1 c. à soupe de sucre (crêpes sucrées)"],
     ["Versez la farine et le sel dans un saladier, creusez un puits.",
      "Ajoutez les œufs, mélangez au fouet en incorporant la farine petit à petit.",
      "Versez le lait progressivement en fouettant pour éviter les grumeaux.",
      "Ajoutez le beurre fondu (et le sucre). Laissez reposer 1 heure.",
      "Faites cuire dans une poêle chaude légèrement huilée, 1 minute de chaque côté."],
     "Pour des galettes salées, remplacez le sucre par une pincée de sel en plus. "
     "La pâte se garde 24 h au frigo."),
    ("Vinaigrette maison", "4 personnes", "3 min", "—",
     ["1 c. à café de moutarde", "1 c. à soupe de vinaigre", "3 c. à soupe d'huile", "Sel, poivre"],
     ["Mélangez la moutarde, le vinaigre, le sel et le poivre.",
      "Ajoutez l'huile petit à petit en fouettant.",
      "Goûtez et rectifiez l'assaisonnement."],
     "Variantes : jus de citron au lieu du vinaigre, une échalote ciselée, une c. à café de miel. "
     "Préparez-en un bocal pour la semaine."),
    ("Sauce béchamel", "50 cl de sauce", "5 min", "10 min",
     ["40 g de beurre", "40 g de farine", "50 cl de lait", "Sel, poivre", "1 pincée de muscade"],
     ["Faites fondre le beurre dans une casserole à feu moyen.",
      "Ajoutez la farine d'un coup et mélangez 1 minute (c'est le « roux »).",
      "Versez le lait froid petit à petit en fouettant sans arrêt.",
      "Laissez épaissir 5 à 8 minutes en remuant. Salez, poivrez, ajoutez la muscade."],
     "Pour une béchamel plus épaisse (croque-monsieur), mettez 50 g de beurre et 50 g de farine."),
    ("Pâte brisée", "1 tarte de 26 cm", "10 min + 30 min de repos", "—",
     ["250 g de farine", "125 g de beurre froid en dés", "1 pincée de sel", "5 à 6 cl d'eau froide"],
     ["Mélangez la farine et le sel. Ajoutez le beurre froid.",
      "Sablez du bout des doigts jusqu'à obtenir une texture de chapelure.",
      "Ajoutez l'eau petit à petit et formez une boule sans trop pétrir.",
      "Filmez et laissez reposer 30 minutes au frais avant d'étaler."],
     "Pour une pâte plus croustillante, ajoutez un jaune d'œuf. Elle se congèle très bien."),
    ("Quiche lorraine", "6 personnes", "15 min", "35 à 40 min à 180 °C",
     ["1 pâte brisée", "200 g de lardons", "3 œufs", "20 cl de crème fraîche", "20 cl de lait",
      "Sel (peu), poivre, muscade"],
     ["Préchauffez le four à 180 °C (th. 6). Foncez le moule avec la pâte, piquez le fond.",
      "Faites revenir les lardons à la poêle sans matière grasse, égouttez.",
      "Battez les œufs avec la crème et le lait, poivrez, ajoutez la muscade.",
      "Répartissez les lardons sur la pâte, versez l'appareil.",
      "Enfournez 35 à 40 minutes, jusqu'à ce que la quiche soit dorée."],
     "Version végétarienne : poireaux fondus et chèvre à la place des lardons."),
    ("Soupe de légumes", "4 à 6 personnes", "15 min", "25 à 30 min",
     ["1 kg de légumes de saison (carottes, poireaux, courgettes, potiron…)", "2 pommes de terre",
      "1 oignon", "1,2 l d'eau", "1 cube de bouillon", "1 c. à soupe d'huile", "Sel, poivre"],
     ["Épluchez et coupez les légumes en morceaux.",
      "Faites revenir l'oignon émincé dans l'huile 3 minutes.",
      "Ajoutez les légumes, l'eau et le bouillon. Portez à ébullition.",
      "Laissez cuire 25 minutes à feu moyen, puis mixez. Rectifiez l'assaisonnement."],
     "Parfait pour les légumes un peu fatigués. Se congèle en portions."),
    ("Sauce bolognaise", "6 personnes", "15 min", "45 min",
     ["500 g de bœuf haché", "1 oignon", "1 carotte", "1 gousse d'ail", "800 g de tomates concassées",
      "2 c. à soupe d'huile d'olive", "Herbes de Provence, sel, poivre"],
     ["Hachez finement l'oignon, la carotte et l'ail.",
      "Faites-les revenir 5 minutes dans l'huile d'olive.",
      "Ajoutez la viande et faites-la dorer en l'émiettant.",
      "Ajoutez les tomates et les herbes, salez, poivrez.",
      "Laissez mijoter à feu doux 30 à 40 minutes en remuant de temps en temps."],
     "Faites-en le double : une moitié pour des pâtes, l'autre pour des lasagnes ou à congeler."),
    ("Gâteau au yaourt", "8 parts", "10 min", "30 à 35 min à 180 °C",
     ["1 pot de yaourt nature (sert de mesure)", "3 pots de farine", "2 pots de sucre",
      "1/2 pot d'huile", "3 œufs", "1 sachet de levure chimique"],
     ["Préchauffez le four à 180 °C (th. 6). Beurrez un moule.",
      "Mélangez le yaourt, le sucre et les œufs.",
      "Ajoutez la farine et la levure, puis l'huile. Mélangez jusqu'à une pâte lisse.",
      "Versez dans le moule et enfournez 30 à 35 minutes."],
     "Ajoutez un zeste de citron, des pépites de chocolat ou des pommes en dés."),
]


def p_recette(c, r=None):
    nom, portions, prep, cuisson, ingr, etapes, astuce = r or ("", "", "", "", [], [], "")
    y = entete(c, nom or "Fiche recette", "Recette de base" if r else "À remplir avec vos recettes préférées.")
    if not r:
        champ(c, M, y, "Recette", W - 2 * M)
        y -= 9 * mm
    tiers = (W - 2 * M - 10 * mm) / 3
    for i, (t, v) in enumerate([("Portions", portions), ("Préparation", prep), ("Cuisson", cuisson)]):
        x = M + i * (tiers + 5 * mm)
        champ(c, x, y, t, tiers)
        if v:
            c.setFont("Helvetica", 8.5)
            c.setFillColor(ENCRE)
            c.drawString(x + c.stringWidth(t.upper(), "Helvetica-Bold", 8) + 3.5 * mm, y + 0.5 * mm, v)
    y -= 10 * mm
    lw = 68 * mm
    bandeau(c, M, y, lw, "Ingrédients", couleur=TERRA)
    if r:
        yy = y - 10 * mm
        for ing in ingr:
            yy = para(c, M + 2 * mm, yy, lw - 2 * mm, "• " + ing, 9.5, apres=1.5 * mm)
    else:
        liste_cases(c, M, y - 7 * mm, lw, 22)
    x2 = M + lw + 8 * mm
    w2 = W - M - x2
    bandeau(c, x2, y, w2, "Étapes")
    if r:
        yy = y - 10 * mm
        for k, e in enumerate(etapes):
            yy = para(c, x2 + 2 * mm, yy, w2 - 2 * mm, f"<b><font color='#C98B6B'>{k + 1}.</font></b> {e}", 10,
                      apres=3 * mm)
        yb = min(yy, y - 10 * mm - len(ingr) * 7 * mm) - 6 * mm
        yb = bandeau(c, M, yb, W - 2 * M, "Astuce") - 3 * mm
        yb = para(c, M + 2 * mm, yb, W - 4 * mm - 2 * M, astuce, 9.5) - 4 * mm
        yb = bandeau(c, M, yb, W - 2 * M, "Mes notes", couleur=GRIS)
        lignes(c, M, yb, W - 2 * M, max(1, int((yb - 18 * mm) / (7 * mm))))
    else:
        lignes(c, x2, y - 7 * mm, w2, 22)
        y -= 7 * mm + 22 * 7 * mm + 8 * mm
        bandeau(c, M, y, W - 2 * M, "Astuces & variantes")
        lignes(c, M, y - 7 * mm, W - 2 * M, 3)
    pied(c)
    c.showPage()


def p_menu_semaine(c):
    y = entete(c, "Menu de la semaine", "Planifier ses repas = moins de gaspillage et moins de stress.")
    champ(c, M, y, "Semaine du", 80 * mm)
    y -= 8 * mm
    jour_w = 28 * mm
    cw = (W - 2 * M - jour_w) / 3
    c.setFillColor(SAUGE)
    c.rect(M, y - 7 * mm, W - 2 * M, 7 * mm, stroke=0, fill=1)
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 8)
    for i, t in enumerate(["Petit-déjeuner", "Déjeuner", "Dîner"]):
        c.drawCentredString(M + jour_w + i * cw + cw / 2, y - 4.8 * mm, t.upper())
    y -= 7 * mm
    rh = 24 * mm
    c.setStrokeColor(LIGNE)
    c.setLineWidth(0.5)
    for r, j in enumerate(JOURS):
        yy = y - (r + 1) * rh
        c.setFillColor(SAUGE_CLAIR)
        c.rect(M, yy, jour_w, rh, stroke=1, fill=1)
        c.setFillColor(ENCRE)
        c.setFont("Times-BoldItalic", 12)
        c.drawString(M + 2.5 * mm, yy + rh / 2 - 1.5 * mm, j)
        for k in range(3):
            c.rect(M + jour_w + k * cw, yy, cw, rh, stroke=1, fill=0)
    y -= 7 * rh + 8 * mm
    bandeau(c, M, y, W - 2 * M, "Préparations à l'avance (batch cooking)", couleur=TERRA)
    liste_cases(c, M, y - 7 * mm, W - 2 * M, 3)
    pied(c)
    c.showPage()


def p_courses(c):
    y = entete(c, "Liste de courses", "Classée par rayon pour aller plus vite en magasin.")

    def rem(c, x, yy, w, h, i):
        liste_cases(c, x, yy, w, int(h / (6.5 * mm)), pas=6.5 * mm)
    grille_blocs(c, y, ["Fruits & légumes", "Boucherie & poisson", "Crèmerie & frais", "Épicerie salée",
                        "Épicerie sucrée", "Surgelés", "Boissons", "Hygiène & maison"], rem)
    pied(c)
    c.showPage()


def p_basiques(c):
    y = entete(c, "Mon placard de base", "Les indispensables à avoir toujours chez soi. Cochez quand il faut racheter.")

    def rem(c, x, yy, w, h, i):
        items = [["Pâtes", "Riz", "Semoule", "Lentilles", "Pois chiches", "Farine", "Flocons d'avoine"],
                 ["Tomates concassées", "Thon", "Maïs", "Lait de coco", "Bouillon cube", "Sauce soja"],
                 ["Huile d'olive", "Huile neutre", "Vinaigre", "Moutarde", "Sel, poivre", "Herbes de Provence",
                  "Cumin, curry, paprika"],
                 ["Œufs", "Beurre", "Lait", "Fromage râpé", "Yaourts", "Crème fraîche"],
                 ["Légumes surgelés", "Épinards hachés", "Poisson pané / filets", "Pâte feuilletée / brisée",
                  "Pain en tranches"],
                 ["Oignons", "Ail", "Pommes de terre", "Carottes", "Citrons"]][i]
        liste_cases(c, x, yy, w, int(h / (6.5 * mm)), pas=6.5 * mm, textes=items, taille=9)
    grille_blocs(c, y, ["Féculents & légumineuses", "Conserves", "Condiments & épices", "Frais",
                        "Congélateur", "Légumes qui se gardent"], rem)
    pied(c)
    c.showPage()


def p_inventaire(c):
    y = entete(c, "Inventaire frigo & congélateur", "Notez les dates pour ne plus rien jeter.")
    half = (W - 2 * M - 8 * mm) / 2
    for i, t in enumerate(["Frigo", "Congélateur"]):
        x = M + i * (half + 8 * mm)
        tableau(c, x, y, [(t, half - 25 * mm), ("À consommer", 25 * mm)], 32)
    pied(c)
    c.showPage()


def pages():
    res = [("Organiser ses repas (guide)", "guide", p_guide)]
    for i in range(4):
        res.append(("Menus prêts à l'emploi (4 semaines)" if i == 0 else None, f"menu-{i}",
                    lambda c, i=i: p_menu_rempli(c, i)))
    res += [("50 idées de repas rapides", "rapides", p_rapides),
            ("Fruits et légumes de saison", "saisons", p_saisons),
            ("Combien de temps ça se garde ?", "conservation", p_conservation),
            ("Mesures et équivalences", "mesures", p_conversions),
            ("Mon placard de base", "placard", p_basiques)]
    for i, r in enumerate(RECETTES):
        res.append((f"Recette : {r[0]}", f"recette-{i}", lambda c, r=r: p_recette(c, r)))
    res += [("Menu de la semaine (vierge)", "menu", p_menu_semaine),
            ("Liste de courses par rayon", "courses", p_courses),
            ("Fiche recette (vierge)", "fiche", p_recette),
            ("Inventaire frigo & congélateur", "inventaire", p_inventaire)]
    return res


INFO = {
    "nom": "planner-repas",
    "titre": "Repas\n& Courses",
    "sous_titre": "Moins de stress, moins de gaspillage",
    "pied": PIED,
    "points": ["Guide : organiser ses repas en 30 min", "4 semaines de menus déjà remplis",
               "50 idées de repas rapides", "8 recettes de base détaillées",
               "Calendrier des fruits et légumes de saison", "Conservation, équivalences, placard de base"],
}

ONGLETS = [("Sommaire", "sommaire"), ("Guide", "guide"), ("Menus", "menu-0"), ("Idées", "rapides"),
           ("Saisons", "saisons"), ("Recettes", "recette-0"), ("Ma semaine", "menu"),
           ("Courses", "courses"), ("Stock", "inventaire")]
