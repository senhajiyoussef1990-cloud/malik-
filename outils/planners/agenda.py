"""Agenda daté : vue annuelle, mois, 53 semaines, bilans, pages pratiques."""
import calendar
import datetime as dt

from .base import (ANNEE, ENCRE, FERIES, GRIS, H, JOURS, LIGNE, M, MOIS, SAUGE, SAUGE_CLAIR,
                   TERRA, W, WHITE, bandeau, case, champ, date_longue, entete, lien,
                   liste_cases, lignes, mini_mois, para, pied, semaines_de_lannee, tableau, mm,
                   grille_blocs)

PIED = f"Agenda {ANNEE}"


def cle_sem(lundi):
    return f"sem-{lundi.isoformat()}"


def p_mode_emploi(c):
    y = entete(c, "Mode d'emploi", "Quelques minutes pour tirer le meilleur de votre agenda.")
    w = W - 2 * M
    blocs = [
        ("Chaque début d'année", "Remplissez <b>Mes objectifs de l'année</b>, la page "
         "<b>Anniversaires</b> et les pages pratiques (contacts, rendez-vous santé). "
         "Elles vous serviront toute l'année."),
        ("Chaque début de mois", "Sur la page du mois, notez les rendez-vous importants et "
         "fixez 3 à 5 objectifs. Les jours fériés français sont déjà indiqués en couleur."),
        ("Chaque dimanche (10 minutes)", "Ouvrez la page de la semaine suivante : reportez les "
         "rendez-vous, choisissez vos <b>3 priorités</b> et répartissez vos tâches sur les jours. "
         "C'est ce rituel qui fait vraiment la différence."),
        ("Chaque fin de mois", "Remplissez le <b>Bilan du mois</b> : ce qui a marché, ce qui "
         "n'a pas marché, et ce que vous changez le mois suivant."),
        ("Sur tablette", "Importez le PDF dans GoodNotes, Notability, Noteshelf, Xodo… "
         "Le <b>sommaire</b> (en haut à droite de chaque page) et les jours de la page mensuelle "
         "sont cliquables : touchez un numéro de semaine pour ouvrir la page correspondante."),
        ("Pour imprimer", "Format A4. Choisissez « taille réelle » ou « ajuster ». "
         "Vous pouvez n'imprimer que les pages du mois en cours, et réimprimer à volonté. "
         "Astuce : un papier de 90 à 100 g/m² évite que l'encre traverse."),
    ]
    for t, txt in blocs:
        y = bandeau(c, M, y, w, t) - 3 * mm
        y = para(c, M + 2 * mm, y, w - 4 * mm, txt, 10) - 3 * mm
    pied(c)
    c.showPage()


def p_annee(c):
    y = entete(c, f"{ANNEE} en un coup d'œil", "Jours fériés en couleur. Touchez un mois pour l'ouvrir.")
    w = (W - 2 * M - 2 * 10 * mm) / 3
    for i in range(12):
        col, ligne = i % 3, i // 3
        mini_mois(c, M + col * (w + 10 * mm), y - 4 * mm - ligne * 50 * mm, ANNEE, i + 1, w,
                  cle_lien=f"mois-{i + 1}")
    y -= 4 * 50 * mm + 2 * mm
    c.setFont("Helvetica-Bold", 8)
    c.setFillColor(TERRA)
    c.drawString(M, y, "JOURS FÉRIÉS " + str(ANNEE))
    c.setFont("Helvetica", 7.5)
    c.setFillColor(ENCRE)
    feries = sorted(d for d in FERIES if d.year == ANNEE)
    for i, d in enumerate(feries):
        col, r = i % 3, i // 3
        c.drawString(M + col * 62 * mm, y - (5 + r * 4.2) * mm, f"{date_longue(d)} — {FERIES[d]}")
    pied(c)
    c.showPage()


def p_objectifs(c):
    y = entete(c, f"Mes objectifs {ANNEE}", "Ce que je veux vivre, accomplir et ressentir cette année.")
    champ(c, M, y, "Mon mot de l'année", 110 * mm)
    y -= 10 * mm

    def rem(c, x, y, w, h, i):
        liste_cases(c, x, y, w, int(h / (7 * mm)))
    grille_blocs(c, y, ["Personnel", "Santé", "Travail / études", "Argent",
                        "Famille & relations", "Loisirs & voyages"], rem)
    pied(c)
    c.showPage()


def p_anniversaires(c):
    y = entete(c, "Anniversaires & dates à retenir")
    cw = (W - 2 * M - 2 * 6 * mm) / 3
    bh = (y - 18 * mm - 3 * 5 * mm) / 4
    for i in range(12):
        col, r = i % 3, i // 3
        x = M + col * (cw + 6 * mm)
        yy = y - r * (bh + 5 * mm)
        bandeau(c, x, yy, cw, MOIS[i], h=6 * mm, couleur=TERRA if i % 2 else SAUGE)
        lignes(c, x, yy - 6 * mm, cw, int((bh - 6 * mm) / (6.5 * mm)), pas=6.5 * mm)
    pied(c)
    c.showPage()


def p_sante(c):
    y = entete(c, "Rendez-vous santé", "Médecin, dentiste, vaccins, ophtalmo… pour toute la famille.")
    cols = [("Date", 24 * mm), ("Pour qui", 30 * mm), ("Praticien", 46 * mm),
            ("Motif", 50 * mm), ("Prochain RDV", 30 * mm)]
    tableau(c, M, y, cols, 32)
    pied(c)
    c.showPage()


def p_contacts(c):
    y = entete(c, "Contacts importants")
    cols = [("Nom", 50 * mm), ("Rôle", 35 * mm), ("Téléphone", 40 * mm), ("E-mail / adresse", 55 * mm)]
    y = tableau(c, M, y, cols, 22, h_ligne=8.5 * mm) - 8 * mm
    bandeau(c, M, y, W - 2 * M, "En cas d'urgence (France)", couleur=TERRA)
    c.setFont("Helvetica", 9)
    c.setFillColor(ENCRE)
    num = [("15", "SAMU"), ("17", "Police / gendarmerie"), ("18", "Pompiers"),
           ("112", "Urgences (Europe)"), ("114", "Urgences par SMS"), ("3114", "Prévention suicide")]
    for i, (n, t) in enumerate(num):
        col, r = i % 3, i // 3
        x = M + 3 * mm + col * 60 * mm
        yy = y - 13 * mm - r * 7 * mm
        c.setFont("Helvetica-Bold", 11)
        c.drawString(x, yy, n)
        c.setFont("Helvetica", 9)
        c.drawString(x + 13 * mm, yy, t)
    pied(c)
    c.showPage()


def p_identifiants(c):
    y = entete(c, "Mes comptes en ligne",
                "Par sécurité, notez un indice plutôt que le mot de passe complet.")
    cols = [("Site / application", 50 * mm), ("Identifiant / e-mail", 60 * mm), ("Indice", 70 * mm)]
    tableau(c, M, y, cols, 32)
    pied(c)
    c.showPage()


def p_mois(c, mois):
    y = entete(c, f"{MOIS[mois - 1]} {ANNEE}", "Touchez le numéro d'une semaine pour l'ouvrir.")
    semaines = calendar.Calendar().monthdatescalendar(ANNEE, mois)
    zone_h = y - 75 * mm
    cw = (W - 2 * M - 7 * mm) / 7
    x0 = M + 7 * mm
    rh = (zone_h - 7 * mm) / len(semaines)
    c.setFillColor(SAUGE)
    c.rect(x0, y - 7 * mm, 7 * cw, 7 * mm, stroke=0, fill=1)
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 8)
    for i, j in enumerate(JOURS):
        c.drawCentredString(x0 + i * cw + cw / 2, y - 4.8 * mm, j.upper())
    top = y - 7 * mm
    c.setLineWidth(0.5)
    for r, sem in enumerate(semaines):
        yy = top - (r + 1) * rh
        lundi = sem[0]
        c.setFillColor(TERRA)
        c.roundRect(M, yy + rh - 7 * mm, 6 * mm, 6 * mm, 1 * mm, stroke=0, fill=1)
        c.setFillColor(WHITE)
        c.setFont("Helvetica-Bold", 7)
        c.drawCentredString(M + 3 * mm, yy + rh - 5 * mm, f"S{lundi.isocalendar()[1]}")
        lien(c, cle_sem(lundi), M, yy, M + 6.5 * mm, yy + rh)
        for k, d in enumerate(sem):
            x = x0 + k * cw
            c.setStrokeColor(LIGNE)
            c.setFillColor(SAUGE_CLAIR)
            c.rect(x, yy, cw, rh, stroke=1, fill=1 if k >= 5 else 0)
            c.setFont("Helvetica-Bold", 9)
            if d.month == mois:
                c.setFillColor(TERRA if d in FERIES else ENCRE)
                c.drawString(x + 2 * mm, yy + rh - 5 * mm, str(d.day))
                if d in FERIES:
                    c.setFont("Helvetica", 5.5)
                    c.drawString(x + 2 * mm, yy + rh - 8.5 * mm, FERIES[d])
            else:
                c.setFillColor(LIGNE)
                c.drawString(x + 2 * mm, yy + rh - 5 * mm, str(d.day))
    y = top - len(semaines) * rh - 8 * mm
    tiers = (W - 2 * M - 12 * mm) / 3
    n = int((y - 7 * mm - 15 * mm) / (7 * mm))
    bandeau(c, M, y, tiers, "Objectifs du mois")
    liste_cases(c, M, y - 7 * mm, tiers, n)
    bandeau(c, M + tiers + 6 * mm, y, tiers, "À ne pas oublier", couleur=TERRA)
    liste_cases(c, M + tiers + 6 * mm, y - 7 * mm, tiers, n)
    bandeau(c, M + 2 * (tiers + 6 * mm), y, tiers, "Notes")
    lignes(c, M + 2 * (tiers + 6 * mm), y - 7 * mm, tiers, n)
    pied(c)
    c.showPage()


def p_semaine_datee(c, lundi):
    dim = lundi + dt.timedelta(days=6)
    num = lundi.isocalendar()[1]
    mois_ref = lundi.month if lundi.year == ANNEE else 1
    y = entete(c, f"Semaine {num}",
               f"Du {date_longue(lundi, lundi.year != dim.year)} au {date_longue(dim, True)}",
               retour=(f"« {MOIS[mois_ref - 1]}", f"mois-{mois_ref}"))
    cw = (W - 2 * M - 6 * mm) / 2
    bh = (y - 18 * mm - 3 * 5 * mm) / 4
    for i in range(8):
        col, r = i % 2, i // 2
        x = M + col * (cw + 6 * mm)
        yy = y - r * (bh + 5 * mm)
        n = int((bh - 7 * mm) / (6.3 * mm))
        if i < 7:
            d = lundi + dt.timedelta(days=i)
            fer = d in FERIES
            nom = f"{JOURS[i]} {d.day} {MOIS[d.month - 1].lower()}"
            bandeau(c, x, yy, cw, nom, h=6.5 * mm, couleur=TERRA if fer else SAUGE)
            if fer:
                c.setFillColor(WHITE)
                c.setFont("Helvetica-Bold", 7)
                c.drawRightString(x + cw - 3 * mm, yy - 4.3 * mm, FERIES[d].upper())
            lignes(c, x, yy - 6.5 * mm, cw, n, pas=6.3 * mm)
        else:
            bandeau(c, x, yy, cw, "3 priorités de la semaine", h=6.5 * mm, couleur=TERRA)
            yy2 = liste_cases(c, x, yy - 6.5 * mm, cw, 3, pas=6.3 * mm)
            c.setFont("Helvetica-Bold", 7.5)
            c.setFillColor(GRIS)
            c.drawString(x, yy2 - 5 * mm, "À FAIRE")
            liste_cases(c, x, yy2 - 5 * mm, cw, n - 4, pas=6.3 * mm)
    pied(c)
    c.showPage()


def p_bilan_mois(c, mois):
    y = entete(c, f"Bilan de {MOIS[mois - 1].lower()}", "10 minutes pour faire le point avant d'attaquer le mois suivant.",
               retour=(f"« {MOIS[mois - 1]}", f"mois-{mois}"))
    c.setFont("Helvetica-Bold", 8)
    c.setFillColor(ENCRE)
    c.drawString(M, y, "MA NOTE DU MOIS")
    for i in range(10):
        x = M + 38 * mm + i * 9 * mm
        c.setStrokeColor(SAUGE)
        c.circle(x, y + 1 * mm, 3 * mm, stroke=1, fill=0)
        c.setFont("Helvetica", 7)
        c.setFillColor(GRIS)
        c.drawCentredString(x, y - 0.3 * mm, str(i + 1))
    y -= 10 * mm

    def rem(c, x, yy, w, h, i):
        if i in (2, 5):
            liste_cases(c, x, yy, w, int(h / (7 * mm)))
        else:
            lignes(c, x, yy, w, int(h / (7 * mm)))
    grille_blocs(c, y, ["Ce qui s'est bien passé", "Ce qui a été difficile", "Mes victoires",
                        "Ce que j'ai appris", "Ce que je change", "Objectifs du mois prochain"], rem)
    pied(c)
    c.showPage()


def p_jour(c):
    y = entete(c, "Ma journée", "Page à imprimer pour les journées chargées.")
    champ(c, M, y, "Date", 70 * mm)
    c.setFont("Helvetica-Bold", 8)
    c.setFillColor(ENCRE)
    c.drawString(M + 85 * mm, y, "HUMEUR")
    for i in range(5):
        c.setStrokeColor(SAUGE)
        c.circle(M + 105 * mm + i * 8 * mm, y + 1 * mm, 2.5 * mm, stroke=1, fill=0)
    y -= 10 * mm
    lw = 105 * mm
    bandeau(c, M, y, lw, "Planning")
    c.setFont("Helvetica", 8)
    for i, h in enumerate(range(6, 23)):
        yy = y - 7 * mm - (i + 1) * 12 * mm
        c.setFillColor(GRIS)
        c.drawString(M, yy + 7 * mm, f"{h:02d}h")
        c.setStrokeColor(LIGNE)
        c.line(M + 10 * mm, yy, M + lw, yy)
        c.setDash(1, 2)
        c.line(M + 10 * mm, yy + 6 * mm, M + lw, yy + 6 * mm)
        c.setDash()
    x2 = M + lw + 8 * mm
    w2 = W - M - x2
    yy = bandeau(c, x2, y, w2, "3 priorités", couleur=TERRA)
    yy = liste_cases(c, x2, yy, w2, 3, pas=9 * mm) - 6 * mm
    yy = bandeau(c, x2, yy, w2, "À faire")
    yy = liste_cases(c, x2, yy, w2, 10) - 6 * mm
    yy = bandeau(c, x2, yy, w2, "Eau")
    for i in range(8):
        case(c, x2 + i * 7 * mm, yy - 8 * mm, 5 * mm)
    yy -= 16 * mm
    yy = bandeau(c, x2, yy, w2, "Gratitude", couleur=TERRA)
    lignes(c, x2, yy, w2, 4)
    pied(c)
    c.showPage()


def p_notes(c):
    y = entete(c, "Notes")
    c.setFillColor(LIGNE)
    pas = 5 * mm
    yy = y
    while yy > 18 * mm:
        x = M
        while x <= W - M:
            c.circle(x, yy, 0.35 * mm, stroke=0, fill=1)
            x += pas
        yy -= pas
    pied(c)
    c.showPage()


def pages():
    """[(libellé sommaire ou None, clé, fonction)]"""
    res = [
        ("Mode d'emploi", "mode", p_mode_emploi),
        (f"{ANNEE} en un coup d'œil", "annee", p_annee),
        (f"Mes objectifs {ANNEE}", "objectifs", p_objectifs),
        ("Anniversaires & dates", "anniv", p_anniversaires),
        ("Rendez-vous santé", "sante", p_sante),
        ("Contacts importants", "contacts", p_contacts),
        ("Mes comptes en ligne", "comptes", p_identifiants),
    ]
    lundis = semaines_de_lannee()
    for m in range(1, 13):
        res.append((f"{MOIS[m - 1]} (mois, semaines, bilan)", f"mois-{m}", lambda c, m=m: p_mois(c, m)))
        for l in lundis:
            mref = l.month if l.year == ANNEE else 1
            if mref == m:
                res.append((None, cle_sem(l), lambda c, l=l: p_semaine_datee(c, l)))
        res.append((None, f"bilan-{m}", lambda c, m=m: p_bilan_mois(c, m)))
    res += [("Page journée (à imprimer)", "jour", p_jour), ("Notes", "notes", p_notes)]
    return res


INFO = {
    "nom": "agenda-2027",
    "titre": f"Agenda\n{ANNEE}",
    "sous_titre": "Daté, avec semaines et jours fériés français",
    "pied": PIED,
    "points": [f"{ANNEE} en un coup d'œil + jours fériés", "12 pages mensuelles datées",
               "53 pages semaine datées (n° de semaine)", "12 pages « Bilan du mois »",
               "Objectifs, anniversaires, santé, contacts", "Sommaire et calendrier cliquables"],
}

MOIS_COURTS = ["JAN", "FÉV", "MARS", "AVR", "MAI", "JUIN", "JUIL", "AOÛT", "SEPT", "OCT", "NOV", "DÉC"]
ONGLETS = ([("Sommaire", "sommaire")] + [(MOIS_COURTS[m], f"mois-{m + 1}") for m in range(12)]
           + [("Objectifs", "objectifs"), ("Notes", "notes")])
