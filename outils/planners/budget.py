"""Planner budget : guide, exemple rempli, 12 mois datés, défis, épargne, patrimoine."""
from .base import (ANNEE, ENCRE, GRIS, LIGNE, M, MOIS, SAUGE, SAUGE_CLAIR, TERRA, TERRA_CLAIR,
                   W, H, WHITE, bandeau, case, champ, entete, liste_cases, lignes, para, pied,
                   tableau, titre2, mm, grille_blocs)

PIED = "Planner Budget"
COLS3 = lambda t: [(t, 90 * mm), ("Prévu", 45 * mm), ("Réel", 45 * mm)]  # noqa: E731


def p_guide(c):
    y = entete(c, "Le guide du budget", "La méthode en 5 étapes, à lire une fois avant de commencer.")
    w = W - 2 * M
    etapes = [
        ("1. Partez de vos revenus réels", "Notez ce qui arrive vraiment sur votre compte : salaire "
         "<b>net</b>, aides, pensions, revenus d'appoint. Si vos revenus varient, prenez le mois le plus "
         "bas des six derniers : vous serez prudent."),
        ("2. Listez vos dépenses fixes", "Loyer ou crédit, énergie, assurances, téléphone, internet, "
         "transports, abonnements. Reprenez vos 3 derniers relevés bancaires pour n'en oublier aucune. "
         "Reportez-les dans le <b>Calendrier des prélèvements</b>."),
        ("3. Fixez un plafond pour les dépenses variables", "Courses, sorties, vêtements, cadeaux… "
         "C'est là que se cachent les fuites. Donnez à chaque catégorie un montant maximum."),
        ("4. Payez-vous en premier", "Décidez d'un montant d'épargne <b>en début de mois</b>, et "
         "virez-le tout de suite. Même 20 € suffisent : c'est l'habitude qui compte. Les défis "
         "« 100 cases » et « 52 semaines » rendent l'exercice motivant."),
        ("5. Suivez et comparez", "Notez chaque dépense dans le <b>Suivi des dépenses</b>, puis "
         "comparez prévu et réel en fin de mois. Ajustez le mois suivant. Comptez 2 à 3 mois pour "
         "trouver votre rythme : c'est normal."),
    ]
    for t, txt in etapes:
        y = titre2(c, M, y, t)
        y = para(c, M, y, w, txt, 10) - 2 * mm
    y -= 2 * mm
    y = bandeau(c, M, y, w, "La règle 50 / 30 / 20 : un repère simple", couleur=SAUGE) - 4 * mm
    bw = (w - 8 * mm) / 3
    for i, (pc, t, ex) in enumerate([
            ("50 %", "Besoins", "logement, énergie, courses, transport, assurances"),
            ("30 %", "Envies", "sorties, loisirs, vêtements, voyages, abonnements"),
            ("20 %", "Épargne & dettes", "épargne de précaution, projets, remboursements")]):
        x = M + i * (bw + 4 * mm)
        c.setFillColor(SAUGE_CLAIR if i != 2 else TERRA_CLAIR)
        c.roundRect(x, y - 30 * mm, bw, 30 * mm, 2 * mm, stroke=0, fill=1)
        c.setFillColor(TERRA)
        c.setFont("Times-BoldItalic", 22)
        c.drawString(x + 4 * mm, y - 10 * mm, pc)
        c.setFillColor(ENCRE)
        c.setFont("Helvetica-Bold", 9)
        c.drawString(x + 4 * mm, y - 16 * mm, t.upper())
        para(c, x + 4 * mm, y - 18 * mm, bw - 8 * mm, ex, 8, GRIS)
    y -= 36 * mm
    para(c, M, y, w, "Exemple : avec 2 000 € de revenus, cela donne 1 000 € de besoins, 600 € d'envies "
         "et 400 € d'épargne. Ce n'est qu'un repère : si votre loyer est élevé, commencez par "
         "60 / 30 / 10, puis améliorez petit à petit. <b>Le bon budget est celui que vous tenez.</b>", 9.5)
    y -= 18 * mm
    y = bandeau(c, M, y, w, f"Mes objectifs financiers pour {ANNEE}", couleur=TERRA)
    liste_cases(c, M, y, w, int((y - 18 * mm) / (8 * mm)), pas=8 * mm)
    pied(c)
    c.showPage()


def _budget(c, titre, valeurs=None):
    y = entete(c, titre, "Prévoyez en début de mois, comparez avec le réel à la fin.")
    if valeurs is None:
        champ(c, M, y, "Objectif du mois", W - 2 * M)
    else:
        c.setFont("Helvetica-Oblique", 9)
        c.setFillColor(TERRA)
        c.drawString(M, y, "Exemple rempli : Camille, 2 020 € de revenus nets, vit seule en location.")
    y -= 9 * mm
    kw = dict(police_val="Helvetica-Oblique", couleur_val=TERRA, taille_val=9) if valeurs else {}
    v = valeurs or {}
    y = tableau(c, M, y, COLS3("Revenus"), 4, valeurs=v.get("rev"), **kw) - 5 * mm
    y = tableau(c, M, y, COLS3("Dépenses fixes"), 9, valeurs=v.get("fix"), **kw) - 5 * mm
    y = tableau(c, M, y, COLS3("Dépenses variables"), 9, valeurs=v.get("var"), **kw) - 7 * mm
    bw = (W - 2 * M - 8 * mm) / 3
    for i, t in enumerate(["Total revenus", "Total dépenses", "Reste / épargne"]):
        x = M + i * (bw + 4 * mm)
        c.setStrokeColor(TERRA)
        c.setLineWidth(1)
        c.roundRect(x, y - 17 * mm, bw, 17 * mm, 2 * mm, stroke=1, fill=0)
        c.setFont("Helvetica-Bold", 8)
        c.setFillColor(TERRA)
        c.drawString(x + 3 * mm, y - 5 * mm, t.upper())
        if valeurs:
            c.setFont("Helvetica-Oblique", 10)
            c.drawString(x + 3 * mm, y - 12.5 * mm, valeurs["tot"][i])
    pied(c)
    c.showPage()


EXEMPLE = {
    "rev": [("Salaire net", "1 900 €", "1 900 €"), ("Prime d'activité", "120 €", "120 €")],
    "fix": [("Loyer + charges", "650 €", "650 €"), ("Électricité / gaz", "60 €", "60 €"),
            ("Assurances (habitation, auto)", "45 €", "45 €"), ("Internet + mobile", "35 €", "35 €"),
            ("Transports", "75 €", "75 €"), ("Abonnements (streaming, sport)", "25 €", "25 €")],
    "var": [("Courses", "300 €", "320 €"), ("Sorties & restaurants", "80 €", "95 €"),
            ("Vêtements", "50 €", "30 €"), ("Santé / pharmacie", "20 €", "15 €"),
            ("Cadeaux", "30 €", "0 €"), ("Imprévus", "50 €", "40 €")],
    "tot": ["Prévu 2 020 € / réel 2 020 €", "Prévu 1 420 € / réel 1 390 €", "Prévu 600 € / réel 630 €"],
}


def p_exemple(c):
    _budget(c, "Exemple de budget rempli", EXEMPLE)


def p_budget_mois(c, m):
    _budget(c, f"Budget — {MOIS[m - 1]} {ANNEE}")


def p_depenses_mois(c, m):
    y = entete(c, f"Dépenses — {MOIS[m - 1]} {ANNEE}", "Notez chaque dépense : c'est le secret d'un budget qui tient.")
    cols = [("Date", 22 * mm), ("Description", 78 * mm), ("Catégorie", 45 * mm), ("Montant", 35 * mm)]
    y = tableau(c, M, y, cols, 30, h_ligne=7 * mm)
    c.setFont("Helvetica-Bold", 9)
    c.setFillColor(TERRA)
    c.drawRightString(W - M - 37 * mm, y - 6 * mm, "TOTAL DU MOIS")
    c.setStrokeColor(TERRA)
    c.roundRect(W - M - 35 * mm, y - 9 * mm, 35 * mm, 8 * mm, 1.5 * mm, stroke=1, fill=0)
    pied(c)
    c.showPage()


def p_calendrier_prelevements(c):
    y = entete(c, "Calendrier des prélèvements", "Cochez chaque mois quand le prélèvement est passé.")
    cols = [("Facture", 46 * mm), ("Montant", 20 * mm), ("Jour", 12 * mm)] + \
           [(MOIS[i][:1], 102 * mm / 12) for i in range(12)]
    tableau(c, M, y, cols, 28, h_ligne=8 * mm)
    pied(c)
    c.showPage()


def p_epargne_100(c):
    y = entete(c, "Défi épargne : 100 cases", "Coloriez une case à chaque fois que vous mettez de côté.")
    champ(c, M, y, "Mon objectif", 100 * mm)
    champ(c, M + 110 * mm, y, "Montant", W - 2 * M - 110 * mm)
    y -= 9 * mm
    champ(c, M, y, "Date visée", 100 * mm)
    champ(c, M + 110 * mm, y, "Par case", W - 2 * M - 110 * mm)
    y -= 12 * mm
    n, t, g = 10, 15 * mm, 3 * mm
    x0 = (W - (n * t + (n - 1) * g)) / 2
    for r in range(10):
        for k in range(n):
            x = x0 + k * (t + g)
            yy = y - (r + 1) * (t + g)
            c.setStrokeColor(SAUGE)
            c.setLineWidth(0.8)
            c.roundRect(x, yy, t, t, 2 * mm, stroke=1, fill=0)
            c.setFont("Helvetica", 7)
            c.setFillColor(GRIS)
            c.drawCentredString(x + t / 2, yy + t / 2 - 1 * mm, str(r * n + k + 1))
    y -= 10 * (t + g) + 8 * mm
    para(c, M, y, W - 2 * M, "<b>Astuce :</b> pour 1 000 €, chaque case vaut 10 €. Pour 3 000 €, 30 €. "
         "Affichez cette page sur le frigo : voir les cases se remplir motive énormément.", 9.5)
    pied(c)
    c.showPage()


def p_defi_52(c):
    y = entete(c, "Défi des 52 semaines", "Semaine 1 : 1 €, semaine 2 : 2 €… jusqu'à 52 €. Total : 1 378 € !")
    cw = (W - 2 * M - 3 * 4 * mm) / 4
    for col in range(4):
        x = M + col * (cw + 4 * mm)
        vals = []
        for s in range(col * 13 + 1, col * 13 + 14):
            vals.append(("", f"Sem. {s}", f"{s} €", f"{s * (s + 1) // 2} €"))
        tableau(c, x, y, [("", 7 * mm), ("Semaine", 15 * mm), ("Verser", 11 * mm), ("Cumul", cw - 33 * mm)],
                13, h_ligne=13.5 * mm, valeurs=vals, taille_val=8)
        for r in range(13):
            case(c, x + 1.8 * mm, y - 7 * mm - (r + 1) * 13.5 * mm + 5 * mm)
    y -= 7 * mm + 13 * 13.5 * mm + 6 * mm
    para(c, M, y, W - 2 * M, "<b>Variante « inversée » :</b> commencez par 52 € quand la motivation est "
         "au plus haut, et terminez par 1 € en décembre, quand les fêtes pèsent sur le budget.", 9.5)
    pied(c)
    c.showPage()


def p_zero_depense(c):
    y = entete(c, "Défi 30 jours sans dépense", "Aucun achat non essentiel pendant 30 jours. Coloriez chaque jour réussi.")
    half = (W - 2 * M - 8 * mm) / 2
    bandeau(c, M, y, half, "Autorisé")
    liste_cases(c, M, y - 7 * mm, half, 6,
                textes=["Loyer et factures", "Courses alimentaires (liste)", "Transport pour le travail",
                        "Santé et pharmacie"])
    bandeau(c, M + half + 8 * mm, y, half, "Interdit", couleur=TERRA)
    liste_cases(c, M + half + 8 * mm, y - 7 * mm, half, 6,
                textes=["Restaurants et livraison", "Vêtements, déco, gadgets", "Achats en ligne",
                        "Café / snacks à emporter"])
    y -= 7 * mm + 6 * 7 * mm + 10 * mm
    t, g = 28 * mm, 5 * mm
    x0 = (W - (6 * t + 5 * g)) / 2
    for i in range(30):
        r, k = divmod(i, 6)
        x = x0 + k * (t + g)
        yy = y - (r + 1) * (t + g) + g
        c.setStrokeColor(SAUGE)
        c.setLineWidth(0.8)
        c.circle(x + t / 2, yy + t / 2, t / 2 - 1 * mm, stroke=1, fill=0)
        c.setFont("Times-BoldItalic", 14)
        c.setFillColor(GRIS)
        c.drawCentredString(x + t / 2, yy + t / 2 - 2 * mm, str(i + 1))
    y -= 5 * (t + g) + 6 * mm
    champ(c, M, y, "Argent économisé", 90 * mm)
    champ(c, M + 100 * mm, y, "Ce que j'en fais", W - 2 * M - 100 * mm)
    pied(c)
    c.showPage()


def p_projets(c):
    y = entete(c, "Épargne par projet", "Vacances, voiture, Noël, coup dur… une enveloppe par projet.")

    def rem(c, x, yy, w, h, i):
        champ(c, x, yy - 6 * mm, "Objectif", w * 0.55)
        champ(c, x + w * 0.6, yy - 6 * mm, "Pour le", w * 0.4)
        n, g = 10, 1.5 * mm
        t = (w - (n - 1) * g) / n
        for k in range(n):
            c.setStrokeColor(SAUGE)
            c.roundRect(x + k * (t + g), yy - 22 * mm, t, 10 * mm, 1 * mm, stroke=1, fill=0)
            c.setFont("Helvetica", 6.5)
            c.setFillColor(GRIS)
            c.drawCentredString(x + k * (t + g) + t / 2, yy - 25.5 * mm, f"{(k + 1) * 10} %")
        lignes(c, x, yy - 27 * mm, w, int((h - 30 * mm) / (6.5 * mm)), pas=6.5 * mm)
    grille_blocs(c, y, ["Projet 1", "Projet 2", "Projet 3", "Projet 4", "Projet 5", "Projet 6"], rem)
    pied(c)
    c.showPage()


def p_irregulieres(c):
    y = entete(c, "Dépenses annuelles irrégulières",
                "Les dépenses qui « surprennent » chaque année. Divisez le total par 12 et épargnez-le chaque mois.")
    ex = [("Taxe foncière / habitation", "", ""), ("Assurance auto (annuelle)", "", ""),
          ("Entretien voiture / contrôle", "", ""), ("Rentrée scolaire", "", ""),
          ("Cadeaux de Noël", "", ""), ("Anniversaires", "", ""), ("Vacances", "", ""),
          ("Impôt sur le revenu", "", ""), ("Vétérinaire", "", "")]
    y = tableau(c, M, y, [("Dépense", 100 * mm), ("Mois", 40 * mm), ("Montant", 40 * mm)], 20,
                valeurs=ex, couleur_val=GRIS) - 8 * mm
    bw = (W - 2 * M - 6 * mm) / 2
    for i, t in enumerate(["Total annuel", "À épargner par mois (total ÷ 12)"]):
        x = M + i * (bw + 6 * mm)
        c.setStrokeColor(TERRA)
        c.roundRect(x, y - 15 * mm, bw, 15 * mm, 2 * mm, stroke=1, fill=0)
        c.setFont("Helvetica-Bold", 8)
        c.setFillColor(TERRA)
        c.drawString(x + 3 * mm, y - 5 * mm, t.upper())
    pied(c)
    c.showPage()


def p_dettes(c):
    y = entete(c, "Suivi des dettes et crédits", "Méthode « boule de neige » : remboursez d'abord la plus petite.")
    cols = [("Créancier", 50 * mm), ("Montant initial", 32 * mm), ("Taux", 20 * mm),
            ("Mensualité", 30 * mm), ("Reste dû", 48 * mm)]
    y = tableau(c, M, y, cols, 6) - 8 * mm
    bandeau(c, M, y, W - 2 * M, "Remboursements")
    y -= 9 * mm
    cols = [("Date", 30 * mm), ("Créancier", 60 * mm), ("Montant versé", 45 * mm), ("Reste dû", 45 * mm)]
    tableau(c, M, y, cols, 24)
    pied(c)
    c.showPage()


def p_abonnements(c):
    y = entete(c, "Mes abonnements", "Box, streaming, assurances… repérez ce que vous pouvez résilier.")
    cols = [("Abonnement", 60 * mm), ("Montant", 28 * mm), ("Fréquence", 28 * mm),
            ("Échéance", 28 * mm), ("À garder ?", 36 * mm)]
    tableau(c, M, y, cols, 32)
    pied(c)
    c.showPage()


def p_achats(c):
    y = entete(c, "Liste d'envies — règle des 30 jours",
                "Une envie d'achat ? Notez-la, attendez 30 jours. Si l'envie est toujours là, achetez sans culpabiliser.")
    cols = [("Article", 70 * mm), ("Prix", 22 * mm), ("Noté le", 26 * mm),
            ("Toujours envie ?", 34 * mm), ("Acheté", 28 * mm)]
    tableau(c, M, y, cols, 32)
    pied(c)
    c.showPage()


def p_patrimoine(c):
    y = entete(c, "Mon patrimoine net", "Ce que je possède moins ce que je dois. Faites le point 3 fois par an.")
    cols = [("Ce que je possède", 75 * mm), ("Janvier", 35 * mm), ("Juin", 35 * mm), ("Décembre", 35 * mm)]
    ex = [("Compte courant",), ("Livret A / LDDS",), ("Autre épargne",), ("Assurance-vie / PEA",),
          ("Voiture (valeur estimée)",), ("Logement (valeur estimée)",)]
    y = tableau(c, M, y, cols, 9, valeurs=ex, couleur_val=GRIS) - 6 * mm
    cols = [("Ce que je dois", 75 * mm), ("Janvier", 35 * mm), ("Juin", 35 * mm), ("Décembre", 35 * mm)]
    ex = [("Crédit immobilier",), ("Crédit auto",), ("Crédit conso / découvert",)]
    y = tableau(c, M, y, cols, 6, valeurs=ex, couleur_val=GRIS) - 6 * mm
    tableau(c, M, y, [("Patrimoine net", 75 * mm), ("", 35 * mm), ("", 35 * mm), ("", 35 * mm)], 1,
            h_ligne=10 * mm)
    pied(c)
    c.showPage()


def p_bilan_annuel(c):
    y = entete(c, f"Bilan financier {ANNEE}", "Reportez vos totaux chaque mois.")
    cols = [("Mois", 36 * mm), ("Revenus", 36 * mm), ("Dépenses", 36 * mm),
            ("Épargne", 36 * mm), ("Notes", 36 * mm)]
    y = tableau(c, M, y, cols, 13, h_ligne=11 * mm,
                valeurs=[(m,) for m in MOIS + ["TOTAL"]], taille_val=9) - 8 * mm
    bandeau(c, M, y, W - 2 * M, "Ce que je retiens de cette année")
    lignes(c, M, y - 7 * mm, W - 2 * M, 4)
    pied(c)
    c.showPage()


def pages():
    res = [("Le guide du budget", "guide", p_guide),
           ("Exemple de budget rempli", "exemple", p_exemple),
           ("Calendrier des prélèvements", "prelev", p_calendrier_prelevements)]
    for m in range(1, 13):
        res.append((f"{MOIS[m - 1]} : budget + dépenses", f"budget-{m}", lambda c, m=m: p_budget_mois(c, m)))
        res.append((None, f"depenses-{m}", lambda c, m=m: p_depenses_mois(c, m)))
    res += [("Défi épargne 100 cases", "d100", p_epargne_100),
            ("Défi des 52 semaines", "d52", p_defi_52),
            ("Défi 30 jours sans dépense", "d30", p_zero_depense),
            ("Épargne par projet", "projets", p_projets),
            ("Dépenses annuelles irrégulières", "irreg", p_irregulieres),
            ("Dettes et crédits", "dettes", p_dettes),
            ("Mes abonnements", "abos", p_abonnements),
            ("Liste d'envies (règle des 30 jours)", "envies", p_achats),
            ("Mon patrimoine net", "patrimoine", p_patrimoine),
            (f"Bilan financier {ANNEE}", "bilan", p_bilan_annuel)]
    return res


INFO = {
    "nom": "planner-budget",
    "titre": "Planner\nBudget",
    "sous_titre": f"Une année complète pour reprendre le contrôle — {ANNEE}",
    "pied": PIED,
    "points": ["Guide en 5 étapes + règle 50/30/20", "Exemple de budget entièrement rempli",
               "12 mois datés : budget + suivi des dépenses", "3 défis : 100 cases, 52 semaines, 30 jours",
               "Épargne par projet, dépenses irrégulières", "Dettes, abonnements, patrimoine, bilan annuel"],
}

MOIS_COURTS = ["JAN", "FÉV", "MARS", "AVR", "MAI", "JUIN", "JUIL", "AOÛT", "SEPT", "OCT", "NOV", "DÉC"]
ONGLETS = ([("Sommaire", "sommaire"), ("Guide", "guide")]
           + [(MOIS_COURTS[m], f"budget-{m + 1}") for m in range(12)]
           + [("Défis", "d100"), ("Épargne", "projets"), ("Bilan", "bilan")])
