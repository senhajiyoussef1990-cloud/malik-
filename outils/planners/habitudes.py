"""Planner habitudes & objectifs : guide, idées, roue de la vie, 12 suivis datés, défis, journal."""
import calendar
import datetime as dt
import math

from .base import (ANNEE, ENCRE, GRIS, LIGNE, M, MOIS, SAUGE, SAUGE_CLAIR, TERRA, TERRA_CLAIR,
                   W, H, WHITE, JOURS_COURTS, bandeau, case, champ, entete, liste_cases, lignes,
                   para, pied, tableau, titre2, mm, grille_blocs)

PIED = "Habitudes & Objectifs"


def p_guide(c):
    y = entete(c, "Créer une habitude qui dure", "6 principes simples, à relire quand la motivation baisse.")
    w = W - 2 * M
    regles = [
        ("1. Commencez ridiculement petit", "« Faire du sport 1 heure » échoue souvent. « Enfiler mes "
         "baskets et marcher 5 minutes » réussit. Une fois l'habitude installée, augmentez petit à petit. "
         "Le but des premières semaines n'est pas la performance, c'est la <b>régularité</b>."),
        ("2. Accrochez-la à une habitude existante", "Utilisez la formule : <i>« Après [habitude actuelle], "
         "je ferai [nouvelle habitude]. »</i> Par exemple : après mon café du matin, je lis 5 pages."),
        ("3. Rendez-la visible et facile", "Livre posé sur l'oreiller, gourde remplie sur le bureau, "
         "tenue de sport prête la veille. Moins il y a d'efforts pour commencer, plus vous le ferez."),
        ("4. Cochez chaque jour : ne cassez pas la chaîne", "Le <b>suivi d'habitudes</b> mensuel est "
         "l'outil central de ce planner. Voir une chaîne de cases cochées donne envie de la prolonger."),
        ("5. Ne ratez jamais deux fois de suite", "Un jour manqué est un accident. Deux jours, c'est le "
         "début d'une nouvelle habitude… dans le mauvais sens. Le lendemain d'un raté, faites la version "
         "minimale (même 1 minute)."),
        ("6. Pas plus de 3 nouvelles habitudes à la fois", "Mieux vaut 2 habitudes tenues que 10 "
         "abandonnées. Ajoutez-en une nouvelle quand les précédentes sont devenues automatiques "
         "(souvent après 1 à 2 mois)."),
    ]
    for t, txt in regles:
        y = titre2(c, M, y, t)
        y = para(c, M, y, w, txt, 10) - 2.5 * mm
    y -= 2 * mm
    y = bandeau(c, M, y, w, "Comment utiliser ce planner", couleur=SAUGE) - 4 * mm
    para(c, M, y, w, "<b>En janvier :</b> roue de la vie, objectifs de l'année, plan d'action. "
         "<b>Chaque mois :</b> choisissez vos habitudes et cochez-les sur la page du mois, puis faites le bilan "
         "en bas de page. <b>Chaque semaine :</b> la revue hebdomadaire (imprimez-la autant que nécessaire). "
         "<b>Chaque jour :</b> cochez, notez votre humeur et une gratitude.", 9.5)
    pied(c)
    c.showPage()


IDEES = {
    "Santé": ["Boire 1,5 l d'eau", "Marcher 8 000 pas", "10 min d'étirements", "Manger 5 fruits et légumes",
              "Pas de sucre après 20 h", "Prendre l'escalier", "Se coucher avant 23 h"],
    "Esprit": ["Lire 10 pages", "5 min de méditation", "Écrire 3 gratitudes", "Pas d'écran 1 h avant de dormir",
               "Journal : 5 lignes", "Respiration 4-7-8", "Une promenade sans téléphone"],
    "Maison": ["Faire son lit", "Ranger 10 min", "Vaisselle avant de dormir", "Une lessive par jour",
               "Préparer ses affaires la veille", "Vider la boîte mail", "Arroser les plantes"],
    "Argent": ["Noter ses dépenses", "Pas d'achat impulsif", "Repas fait maison", "Vérifier son compte",
               "Mettre 2 € de côté", "Apporter son déjeuner", "Comparer avant d'acheter"],
    "Relations": ["Appeler un proche", "Un compliment sincère", "Repas sans téléphone",
                  "Écrire un message gentil", "Jouer avec les enfants", "Écouter sans interrompre",
                  "Dire merci"],
    "Apprendre": ["15 min d'une langue", "Un podcast instructif", "Une page de vocabulaire",
                  "Un tuto / une formation", "Écrire une idée", "Pratiquer un instrument", "Dessiner 10 min"],
    "Énergie": ["Lumière du jour le matin", "Sieste de 15 min", "Pas de café après 14 h", "Bouger toutes les heures",
                "Douche fraîche", "Danser sur une chanson", "Couper les notifications",
                "Sortir prendre l'air"],
}


def p_idees(c):
    y = entete(c, "50 idées d'habitudes", "Piochez-en 1 à 3 pour commencer. Cochez celles qui vous tentent.")
    cats = list(IDEES.items())
    cw = (W - 2 * M - 8 * mm) / 2
    ys = [y, y]
    for i, (cat, items) in enumerate(cats):
        col = 0 if ys[0] >= ys[1] else 1
        x = M + col * (cw + 8 * mm)
        yy = bandeau(c, x, ys[col], cw, cat, couleur=TERRA if i % 2 else SAUGE)
        yy = liste_cases(c, x, yy, cw, len(items), pas=6 * mm, textes=items, taille=9)
        ys[col] = yy - 6 * mm
    x = M + cw + 8 * mm
    yy = bandeau(c, x, ys[1], cw, "Mes idées", couleur=GRIS)
    liste_cases(c, x, yy, cw, max(1, int((yy - 20 * mm) / (6.4 * mm))), pas=6.4 * mm)
    pied(c)
    c.showPage()


DOMAINES = ["Santé", "Argent", "Travail", "Famille", "Amis & amour", "Loisirs", "Développement", "Cadre de vie"]


def p_roue(c):
    y = entete(c, "La roue de la vie", "Notez chaque domaine de 1 à 10 et coloriez. Refaites-la en juin et en décembre.")
    cx, cy, R = W / 2, y - 85 * mm, 72 * mm
    c.setLineWidth(0.5)
    for k in range(10, 0, -1):
        c.setStrokeColor(LIGNE if k < 10 else SAUGE)
        c.setFillColor(SAUGE_CLAIR if k % 2 == 0 else WHITE)
        c.circle(cx, cy, R * k / 10, stroke=1, fill=1)
    n = len(DOMAINES)
    for i, d in enumerate(DOMAINES):
        a = math.pi / 2 - i * 2 * math.pi / n
        c.setStrokeColor(SAUGE)
        c.line(cx, cy, cx + R * math.cos(a), cy + R * math.sin(a))
        am = a - math.pi / n
        lx, ly = cx + (R + 9 * mm) * math.cos(am), cy + (R + 9 * mm) * math.sin(am)
        c.setFont("Helvetica-Bold", 9)
        c.setFillColor(TERRA)
        c.drawCentredString(lx, ly - 1 * mm, d.upper())
    c.setFont("Helvetica", 6)
    c.setFillColor(GRIS)
    for k in range(1, 11):
        c.drawString(cx + 1 * mm, cy + R * k / 10 - 2.5 * mm, str(k))
    y = cy - R - 16 * mm
    half = (W - 2 * M - 8 * mm) / 2
    bandeau(c, M, y, half, "Le domaine à améliorer en priorité", couleur=TERRA)
    lignes(c, M, y - 7 * mm, half, 4)
    bandeau(c, M + half + 8 * mm, y, half, "Ma première action")
    lignes(c, M + half + 8 * mm, y - 7 * mm, half, 4)
    pied(c)
    c.showPage()


def p_objectifs(c):
    y = entete(c, f"Mes objectifs {ANNEE}", "Un objectif clair et mesurable par domaine de vie.")

    def rem(c, x, yy, w, h, i):
        liste_cases(c, x, yy, w, int(h / (7 * mm)))
    grille_blocs(c, y, DOMAINES, rem)
    pied(c)
    c.showPage()


def p_vision(c):
    y = entete(c, "Ma vision", "Fermez les yeux : à quoi ressemble votre vie idéale dans un an ?")
    champ(c, M, y, "Mon mot de l'année", 110 * mm)
    y -= 10 * mm
    y = bandeau(c, M, y, W - 2 * M, "Dans un an, je me vois…")
    y = lignes(c, M, y, W - 2 * M, 7) - 8 * mm
    tiers = (W - 2 * M - 12 * mm) / 3
    for i, t in enumerate(["J'arrête", "Je commence", "Je continue"]):
        x = M + i * (tiers + 6 * mm)
        bandeau(c, x, y, tiers, t, couleur=[TERRA, SAUGE, GRIS][i])
        lignes(c, x, y - 7 * mm, tiers, 7)
    y -= 7 * mm + 7 * 7 * mm + 8 * mm
    bandeau(c, M, y, W - 2 * M, "Mon tableau d'inspiration (images, citations, collages)", couleur=TERRA)
    c.setStrokeColor(LIGNE)
    c.setDash(2, 2)
    c.roundRect(M, 18 * mm, W - 2 * M, y - 9 * mm - 18 * mm, 3 * mm, stroke=1, fill=0)
    c.setDash()
    pied(c)
    c.showPage()


def p_plan_action(c):
    y = entete(c, "Plan d'action", "Transformez un objectif en étapes concrètes. Imprimez-en un par objectif.")
    champ(c, M, y, "Objectif", W - 2 * M)
    y -= 9 * mm
    champ(c, M, y, "Date limite", 80 * mm)
    champ(c, M + 90 * mm, y, "Récompense", W - 2 * M - 90 * mm)
    y -= 10 * mm
    bandeau(c, M, y, W - 2 * M, "Pourquoi c'est important pour moi")
    y = lignes(c, M, y - 7 * mm, W - 2 * M, 3) - 8 * mm
    cols = [("#", 10 * mm), ("Étape", 100 * mm), ("Échéance", 35 * mm), ("Fait", 35 * mm)]
    y = tableau(c, M, y, cols, 12, h_ligne=8 * mm, valeurs=[(str(i + 1),) for i in range(12)]) - 8 * mm
    half = (W - 2 * M - 8 * mm) / 2
    bandeau(c, M, y, half, "Obstacles possibles", couleur=TERRA)
    lignes(c, M, y - 7 * mm, half, 5)
    bandeau(c, M + half + 8 * mm, y, half, "Mes solutions")
    lignes(c, M + half + 8 * mm, y - 7 * mm, half, 5)
    pied(c)
    c.showPage()


def p_suivi_mois(c, m):
    y = entete(c, f"Habitudes — {MOIS[m - 1]} {ANNEE}", "Une case par jour réussi. Ne cassez pas la chaîne !")
    nj = calendar.monthrange(ANNEE, m)[1]
    nom_w = 44 * mm
    cw = (W - 2 * M - nom_w) / 31
    for d in range(nj):
        wd = dt.date(ANNEE, m, d + 1).weekday()
        x = M + nom_w + d * cw
        if wd >= 5:
            c.setFillColor(SAUGE_CLAIR)
            c.rect(x, y - 6 * mm - 15 * 8.5 * mm, cw, 15 * 8.5 * mm + 6 * mm, stroke=0, fill=1)
        c.setFont("Helvetica-Bold", 6)
        c.setFillColor(GRIS)
        c.drawCentredString(x + cw / 2, y - 1 * mm, JOURS_COURTS[wd])
        c.setFillColor(ENCRE)
        c.drawCentredString(x + cw / 2, y - 4.5 * mm, str(d + 1))
    c.setFont("Helvetica-Bold", 7)
    c.setFillColor(GRIS)
    c.drawString(M, y - 4.5 * mm, "HABITUDE")
    y -= 6 * mm
    rh = 8.5 * mm
    c.setLineWidth(0.4)
    for r in range(15):
        yy = y - (r + 1) * rh
        c.setStrokeColor(LIGNE)
        c.line(M, yy, M + nom_w - 2 * mm, yy)
        for d in range(nj):
            c.roundRect(M + nom_w + d * cw + 0.7, yy + (rh - cw) / 2 + 0.7, cw - 1.4, cw - 1.4, 0.5 * mm,
                        stroke=1, fill=0)
    y -= 15 * rh + 8 * mm
    tiers = (W - 2 * M - 12 * mm) / 3
    for i, t in enumerate(["Ma victoire du mois", "Ce qui a coincé", "Je garde / j'ajoute"]):
        x = M + i * (tiers + 6 * mm)
        bandeau(c, x, y, tiers, t, couleur=[SAUGE, TERRA, GRIS][i])
        lignes(c, x, y - 7 * mm, tiers, int((y - 7 * mm - 18 * mm) / (7 * mm)))
    pied(c)
    c.showPage()


def p_revue_hebdo(c):
    y = entete(c, "Revue de la semaine", "15 minutes le dimanche soir. Imprimez cette page pour chaque semaine.")
    champ(c, M, y, "Semaine du", 80 * mm)
    y -= 10 * mm

    def rem(c, x, yy, w, h, i):
        if i in (3, 5):
            liste_cases(c, x, yy, w, int(h / (7 * mm)))
        else:
            lignes(c, x, yy, w, int(h / (7 * mm)))
    grille_blocs(c, y, ["Mes 3 réussites", "Ce qui m'a freiné(e)", "Ce que j'ai appris",
                        "Mes 3 priorités pour la semaine", "Un moment de bonheur", "Rendez-vous à préparer"], rem)
    pied(c)
    c.showPage()


def p_routines(c):
    y = entete(c, "Mes routines", "Écrivez l'enchaînement idéal, puis ajustez-le au fil des semaines.")
    half = (W - 2 * M - 8 * mm) / 2
    for i, (t, ex) in enumerate([("Routine du matin", ["Boire un grand verre d'eau", "Faire son lit",
                                                       "5 min d'étirements", "Petit-déjeuner sans écran"]),
                                 ("Routine du soir", ["Préparer les affaires du lendemain",
                                                      "Ranger 10 minutes", "Écrire 3 gratitudes",
                                                      "Lire au lit, sans téléphone"])]):
        x = M + i * (half + 8 * mm)
        bandeau(c, x, y, half, t, couleur=SAUGE if i == 0 else TERRA)
        c.setFont("Helvetica-Oblique", 7.5)
        c.setFillColor(GRIS)
        c.drawString(x, y - 11 * mm, "Exemples (à remplacer par les vôtres) :")
        cols = [("Heure", 16 * mm), ("Étape", half - 16 * mm)]
        tableau(c, x, y - 14 * mm, cols, 14, h_ligne=8 * mm,
                valeurs=[("", e) for e in ex], police_val="Helvetica-Oblique", couleur_val=GRIS)
    y -= 14 * mm + 7 * mm + 14 * 8 * mm + 10 * mm
    bandeau(c, M, y, W - 2 * M, "Ma routine du week-end")
    lignes(c, M, y - 7 * mm, W - 2 * M, int((y - 7 * mm - 18 * mm) / (7 * mm)))
    pied(c)
    c.showPage()


def p_defis(c):
    y = entete(c, "Défis de 30 jours", "Un défi = une seule action, 30 jours de suite.")
    c.setFont("Helvetica-Oblique", 8.5)
    c.setFillColor(GRIS)
    c.drawString(M, y, "Idées : 30 jours sans sucre · 10 000 pas · une photo par jour · "
                       "pas de réseaux après 21 h · lire 20 pages")
    y -= 6 * mm
    bw = W - 2 * M
    bh = (y - 18 * mm - 3 * 5 * mm) / 4
    for i in range(4):
        yy = y - i * (bh + 5 * mm)
        c.setFillColor(SAUGE_CLAIR if i % 2 == 0 else TERRA_CLAIR)
        c.roundRect(M, yy - bh, bw, bh, 2.5 * mm, stroke=0, fill=1)
        champ(c, M + 4 * mm, yy - 7 * mm, "Défi", bw * 0.55)
        champ(c, M + 4 * mm + bw * 0.6, yy - 7 * mm, "Début", bw * 0.35)
        t = (bw - 8 * mm - 14 * 1.5 * mm) / 15
        for k in range(30):
            r, col = divmod(k, 15)
            x = M + 4 * mm + col * (t + 1.5 * mm)
            y2 = yy - 13 * mm - (r + 1) * (t + 1.5 * mm)
            c.setStrokeColor(SAUGE if i % 2 == 0 else TERRA)
            c.setFillColor(WHITE)
            c.circle(x + t / 2, y2 + t / 2, t / 2, stroke=1, fill=1)
            c.setFont("Helvetica", 7)
            c.setFillColor(GRIS)
            c.drawCentredString(x + t / 2, y2 + t / 2 - 1 * mm, str(k + 1))
    pied(c)
    c.showPage()


def p_humeur(c):
    y = entete(c, f"Mon année {ANNEE} en humeurs", "Coloriez chaque jour selon votre humeur.")
    leg = [("Super", SAUGE), ("Bien", SAUGE_CLAIR), ("Bof", LIGNE), ("Difficile", TERRA)]
    x = M
    c.setFont("Helvetica", 8)
    for t, col in leg:
        c.setFillColor(col)
        c.roundRect(x, y - 1 * mm, 4 * mm, 4 * mm, 0.8 * mm, stroke=0, fill=1)
        c.setFillColor(ENCRE)
        c.drawString(x + 6 * mm, y, t)
        x += 30 * mm
    y -= 10 * mm
    nom_w = 10 * mm
    cw = (W - 2 * M - nom_w) / 12
    rh = (y - 20 * mm) / 32
    c.setFont("Helvetica-Bold", 7)
    c.setFillColor(GRIS)
    for m in range(12):
        c.drawCentredString(M + nom_w + m * cw + cw / 2, y - 4 * mm, MOIS[m][:3].upper())
    c.setStrokeColor(LIGNE)
    c.setLineWidth(0.4)
    for d in range(31):
        yy = y - (d + 2) * rh
        c.setFillColor(GRIS)
        c.drawRightString(M + nom_w - 2 * mm, yy + rh / 2 - 1 * mm, str(d + 1))
        for m in range(12):
            if d < calendar.monthrange(ANNEE, m + 1)[1]:
                c.rect(M + nom_w + m * cw + 1, yy + 0.6, cw - 2, rh - 1.2, stroke=1, fill=0)
    pied(c)
    c.showPage()


def p_gratitude(c):
    y = entete(c, "Journal de gratitude", "Chaque soir, une petite chose qui vous a fait du bien aujourd'hui.")
    champ(c, M, y, "Mois", 60 * mm)
    y -= 6 * mm
    pas = (y - 18 * mm) / 31
    c.setLineWidth(0.5)
    for i in range(31):
        yy = y - (i + 1) * pas
        c.setFont("Helvetica-Bold", 8)
        c.setFillColor(TERRA)
        c.drawRightString(M + 6 * mm, yy + 1.5 * mm, str(i + 1))
        c.setStrokeColor(LIGNE)
        c.line(M + 8 * mm, yy, W - M, yy)
    pied(c)
    c.showPage()


BIEN_ETRE = ["Prendre un bain ou une longue douche", "Marcher dans la nature", "Appeler quelqu'un que j'aime",
             "Faire une sieste sans culpabiliser", "Cuisiner un plat réconfortant", "Écouter mon album préféré",
             "Ranger un tiroir (ça fait du bien !)", "Regarder un film doudou", "Écrire ce que je ressens",
             "Faire 10 minutes de yoga", "Me coucher tôt", "Lire au soleil", "Dire non à une obligation",
             "Boire un thé en silence", "Danser seul(e) dans le salon", "Faire un masque / soin",
             "Couper le téléphone 2 heures", "Offrir un petit cadeau", "Dessiner, colorier, bricoler",
             "Jardiner ou rempoter une plante", "Revoir de vieilles photos", "Aller au marché",
             "Planifier une petite sortie", "M'étirer 5 minutes", "Respirer profondément 10 fois",
             "Faire un câlin", "Trier ma galerie photo", "Écrire une lettre", "Me féliciter pour une réussite",
             "Ne rien faire pendant 15 minutes"]


def p_bien_etre(c):
    y = entete(c, "30 idées pour prendre soin de soi", "Quand ça ne va pas fort, choisissez-en une. Cochez celles que vous avez faites.")
    half = (W - 2 * M - 8 * mm) / 2
    liste_cases(c, M, y, half, 15, pas=9 * mm, textes=BIEN_ETRE[:15], taille=9)
    liste_cases(c, M + half + 8 * mm, y, half, 15, pas=9 * mm, textes=BIEN_ETRE[15:], taille=9)
    y -= 15 * 9 * mm + 10 * mm
    bandeau(c, M, y, W - 2 * M, "Mes propres idées", couleur=TERRA)
    liste_cases(c, M, y - 7 * mm, W - 2 * M, int((y - 7 * mm - 18 * mm) / (7 * mm)))
    pied(c)
    c.showPage()


def p_lecture_sommeil(c):
    y = entete(c, "Lecture, eau & sommeil")
    bandeau(c, M, y, W - 2 * M, "Livres lus")
    y -= 7 * mm
    cols = [("Titre", 80 * mm), ("Auteur", 50 * mm), ("Terminé le", 28 * mm), ("Note /5", 22 * mm)]
    y = tableau(c, M, y, cols, 14, h_tete=6 * mm) - 10 * mm
    bandeau(c, M, y, W - 2 * M, "Sommeil (heures) et verres d'eau — sur 31 jours", couleur=TERRA)
    y -= 10 * mm
    nom_w = 22 * mm
    cw = (W - 2 * M - nom_w) / 31
    c.setFont("Helvetica-Bold", 6)
    c.setFillColor(GRIS)
    for d in range(31):
        c.drawCentredString(M + nom_w + d * cw + cw / 2, y, str(d + 1))
    y -= 3 * mm
    c.setStrokeColor(LIGNE)
    c.setLineWidth(0.4)
    for r, nom in enumerate(["Sommeil", "Eau", "Sport", "Écrans"]):
        yy = y - (r + 1) * 10 * mm
        c.setFont("Helvetica-Bold", 8)
        c.setFillColor(ENCRE)
        c.drawString(M, yy + 3.5 * mm, nom.upper())
        for d in range(31):
            c.rect(M + nom_w + d * cw, yy, cw, 10 * mm, stroke=1, fill=0)
    pied(c)
    c.showPage()


def pages():
    res = [("Créer une habitude qui dure (guide)", "guide", p_guide),
           ("50 idées d'habitudes", "idees", p_idees),
           ("La roue de la vie", "roue", p_roue),
           (f"Mes objectifs {ANNEE}", "objectifs", p_objectifs),
           ("Ma vision", "vision", p_vision),
           ("Plan d'action", "plan", p_plan_action),
           ("Mes routines", "routines", p_routines)]
    for m in range(1, 13):
        res.append((f"Suivi d'habitudes — {MOIS[m - 1].lower()}" if m == 1 else None,
                    f"suivi-{m}", lambda c, m=m: p_suivi_mois(c, m)))
    res[-12] = ("Suivis d'habitudes (12 mois datés)", "suivi-1", res[-12][2])
    res += [("Revue de la semaine", "revue", p_revue_hebdo),
            ("Défis de 30 jours", "defis", p_defis),
            (f"Mon année en humeurs", "humeur", p_humeur),
            ("Journal de gratitude", "gratitude", p_gratitude),
            ("30 idées pour prendre soin de soi", "bienetre", p_bien_etre),
            ("Lecture, eau & sommeil", "lecture", p_lecture_sommeil)]
    return res


INFO = {
    "nom": "planner-habitudes",
    "titre": "Habitudes\n& Objectifs",
    "sous_titre": f"Devenez la meilleure version de vous-même — {ANNEE}",
    "pied": PIED,
    "points": ["Guide : créer une habitude qui dure", "50 idées d'habitudes + 30 idées bien-être",
               "Roue de la vie, vision, objectifs, plan d'action", "12 suivis d'habitudes mensuels datés",
               "Revue hebdo, routines, défis de 30 jours", "Humeurs, gratitude, lecture, sommeil"],
}

MOIS_COURTS = ["JAN", "FÉV", "MARS", "AVR", "MAI", "JUIN", "JUIL", "AOÛT", "SEPT", "OCT", "NOV", "DÉC"]
ONGLETS = ([("Sommaire", "sommaire"), ("Guide", "guide"), ("Objectifs", "objectifs")]
           + [(MOIS_COURTS[m], f"suivi-{m + 1}") for m in range(12)]
           + [("Défis", "defis"), ("Journal", "gratitude")])
