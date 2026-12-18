"""Génère les planners PDF à imprimer (format A4) vendus sur le site.

Usage :  python3 outils/generer_planners.py
Sortie : produits/pdf/*.pdf  et  site/gratuit/*.pdf (échantillon gratuit)
"""
import calendar
import datetime as dt
import os

from dateutil.easter import easter
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas

MARQUE = "Plume & Planning"
ANNEE = 2027
W, H = A4
M = 15 * mm  # marge

ENCRE = HexColor("#2F3A36")
SAUGE = HexColor("#7C9A88")
SAUGE_CLAIR = HexColor("#E6EEE9")
TERRA = HexColor("#C98B6B")
LIGNE = HexColor("#C9D3CD")
GRIS = HexColor("#8A958F")

ICI = os.path.dirname(os.path.abspath(__file__))
SORTIE = os.path.join(ICI, "..", "produits", "pdf")
GRATUIT = os.path.join(ICI, "..", "site", "gratuit")

MOIS = ["Janvier", "Février", "Mars", "Avril", "Mai", "Juin", "Juillet",
        "Août", "Septembre", "Octobre", "Novembre", "Décembre"]
JOURS = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]
JOURS_COURTS = ["L", "M", "M", "J", "V", "S", "D"]


def jours_feries(annee):
    p = easter(annee)
    return {
        dt.date(annee, 1, 1), p + dt.timedelta(days=1), dt.date(annee, 5, 1),
        dt.date(annee, 5, 8), p + dt.timedelta(days=39), p + dt.timedelta(days=50),
        dt.date(annee, 7, 14), dt.date(annee, 8, 15), dt.date(annee, 11, 1),
        dt.date(annee, 11, 11), dt.date(annee, 12, 25),
    }


FERIES = jours_feries(ANNEE)


# ---------------------------------------------------------------- outils

def pied(c, texte=""):
    c.setFont("Helvetica", 7)
    c.setFillColor(GRIS)
    c.drawString(M, 8 * mm, f"{MARQUE} — usage personnel uniquement")
    if texte:
        c.drawRightString(W - M, 8 * mm, texte)


def entete(c, titre, sous_titre=None):
    """Dessine le titre de la page et renvoie l'ordonnée sous l'en-tête."""
    c.setFillColor(SAUGE)
    c.rect(0, H - 6 * mm, W, 6 * mm, stroke=0, fill=1)
    c.setFillColor(ENCRE)
    c.setFont("Times-BoldItalic", 26)
    c.drawString(M, H - 22 * mm, titre)
    y = H - 26 * mm
    if sous_titre:
        c.setFont("Helvetica", 9)
        c.setFillColor(GRIS)
        c.drawString(M, H - 29 * mm, sous_titre)
        y = H - 33 * mm
    c.setStrokeColor(TERRA)
    c.setLineWidth(1.2)
    c.line(M, y, M + 30 * mm, y)
    return y - 6 * mm


def champ(c, x, y, libelle, largeur):
    c.setFont("Helvetica-Bold", 8)
    c.setFillColor(ENCRE)
    c.drawString(x, y, libelle.upper())
    lw = c.stringWidth(libelle.upper(), "Helvetica-Bold", 8) + 3 * mm
    c.setStrokeColor(LIGNE)
    c.setLineWidth(0.6)
    c.line(x + lw, y - 1, x + largeur, y - 1)


def bandeau(c, x, y, w, texte, h=7 * mm, couleur=SAUGE):
    c.setFillColor(couleur)
    c.roundRect(x, y - h, w, h, 1.5 * mm, stroke=0, fill=1)
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 8.5)
    c.drawString(x + 3 * mm, y - h + 2.3 * mm, texte.upper())
    return y - h


def lignes(c, x, y, w, n, pas=7 * mm):
    c.setStrokeColor(LIGNE)
    c.setLineWidth(0.5)
    for i in range(1, n + 1):
        c.line(x, y - i * pas, x + w, y - i * pas)
    return y - n * pas


def case(c, x, y, t=3.2 * mm):
    c.setStrokeColor(SAUGE)
    c.setLineWidth(0.7)
    c.roundRect(x, y, t, t, 0.6 * mm, stroke=1, fill=0)


def liste_cases(c, x, y, w, n, pas=7 * mm):
    c.setLineWidth(0.5)
    for i in range(1, n + 1):
        yy = y - i * pas
        case(c, x, yy + 1 * mm)
        c.setStrokeColor(LIGNE)
        c.line(x + 6 * mm, yy, x + w, yy)
    return y - n * pas


def tableau(c, x, y, colonnes, n_lignes, h_ligne=7 * mm, h_tete=7 * mm):
    """colonnes : liste de (titre, largeur). Renvoie l'ordonnée du bas."""
    w = sum(l for _, l in colonnes)
    c.setFillColor(SAUGE_CLAIR)
    c.rect(x, y - h_tete, w, h_tete, stroke=0, fill=1)
    c.setFillColor(ENCRE)
    c.setFont("Helvetica-Bold", 7.5)
    xx = x
    for titre, l in colonnes:
        c.drawString(xx + 2 * mm, y - h_tete + 2.4 * mm, titre.upper())
        xx += l
    c.setStrokeColor(LIGNE)
    c.setLineWidth(0.5)
    bas = y - h_tete - n_lignes * h_ligne
    for i in range(n_lignes + 1):
        yy = y - h_tete - i * h_ligne
        c.line(x, yy, x + w, yy)
    xx = x
    for _, l in colonnes[:-1]:
        xx += l
        c.line(xx, y, xx, bas)
    c.rect(x, bas, w, y - bas, stroke=1, fill=0)
    return bas


def couverture(c, titre, sous_titre, contenu):
    c.setFillColor(SAUGE_CLAIR)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setFillColor(SAUGE)
    c.circle(W - 30 * mm, H - 40 * mm, 60 * mm, stroke=0, fill=1)
    c.setFillColor(TERRA)
    c.circle(25 * mm, 45 * mm, 35 * mm, stroke=0, fill=1)
    c.setFillColor(ENCRE)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(M + 5 * mm, H / 2 + 45 * mm, MARQUE.upper())
    c.setFont("Times-BoldItalic", 44)
    y = H / 2 + 25 * mm
    for morceau in titre.split("\n"):
        c.drawString(M + 5 * mm, y, morceau)
        y -= 16 * mm
    c.setFont("Helvetica", 12)
    c.setFillColor(GRIS)
    c.drawString(M + 5 * mm, y, sous_titre)
    y -= 14 * mm
    c.setFont("Helvetica", 9.5)
    c.setFillColor(ENCRE)
    for item in contenu:
        c.setFillColor(TERRA)
        c.circle(M + 6.5 * mm, y + 1.2 * mm, 1 * mm, stroke=0, fill=1)
        c.setFillColor(ENCRE)
        c.drawString(M + 10 * mm, y, item)
        y -= 6 * mm
    c.setFont("Helvetica", 7.5)
    c.setFillColor(GRIS)
    c.drawRightString(W - M, 14 * mm,
                 "Imprimez en A4, autant de fois que vous voulez, pour votre usage personnel.")
    c.showPage()


# ---------------------------------------------------------------- pages : budget

def p_budget_mensuel(c):
    y = entete(c, "Budget du mois", "Prévoyez, puis comparez avec le réel en fin de mois.")
    champ(c, M, y, "Mois", 60 * mm)
    champ(c, M + 70 * mm, y, "Objectif du mois", W - 2 * M - 70 * mm)
    y -= 10 * mm
    cols = [("Revenus", 90 * mm), ("Prévu", 45 * mm), ("Réel", 45 * mm)]
    y = tableau(c, M, y, cols, 4) - 6 * mm
    cols = [("Dépenses fixes", 90 * mm), ("Prévu", 45 * mm), ("Réel", 45 * mm)]
    y = tableau(c, M, y, cols, 9) - 6 * mm
    cols = [("Dépenses variables", 90 * mm), ("Prévu", 45 * mm), ("Réel", 45 * mm)]
    y = tableau(c, M, y, cols, 9) - 8 * mm
    bw = (W - 2 * M - 8 * mm) / 3
    for i, t in enumerate(["Total revenus", "Total dépenses", "Reste / épargne"]):
        x = M + i * (bw + 4 * mm)
        c.setStrokeColor(TERRA)
        c.setLineWidth(1)
        c.roundRect(x, y - 18 * mm, bw, 18 * mm, 2 * mm, stroke=1, fill=0)
        c.setFont("Helvetica-Bold", 8)
        c.setFillColor(TERRA)
        c.drawString(x + 3 * mm, y - 5 * mm, t.upper())
    pied(c, "Budget")
    c.showPage()


def p_suivi_depenses(c):
    y = entete(c, "Suivi des dépenses", "Notez chaque dépense : c'est le secret d'un budget qui tient.")
    champ(c, M, y, "Mois", 60 * mm)
    y -= 8 * mm
    cols = [("Date", 22 * mm), ("Description", 78 * mm), ("Catégorie", 45 * mm), ("Montant", 35 * mm)]
    tableau(c, M, y, cols, 30, h_ligne=7.2 * mm)
    pied(c, "Budget")
    c.showPage()


def p_epargne(c):
    y = entete(c, "Objectif d'épargne", "Coloriez une case à chaque fois que vous mettez de côté.")
    champ(c, M, y, "Mon objectif", 100 * mm)
    champ(c, M + 110 * mm, y, "Montant", W - 2 * M - 110 * mm)
    y -= 9 * mm
    champ(c, M, y, "Date visée", 100 * mm)
    champ(c, M + 110 * mm, y, "Par case", W - 2 * M - 110 * mm)
    y -= 12 * mm
    n, t, g = 10, 15 * mm, 3 * mm
    x0 = (W - (n * t + (n - 1) * g)) / 2
    c.setFont("Helvetica", 7)
    for r in range(10):
        for k in range(n):
            x = x0 + k * (t + g)
            yy = y - (r + 1) * (t + g)
            c.setStrokeColor(SAUGE)
            c.setLineWidth(0.8)
            c.roundRect(x, yy, t, t, 2 * mm, stroke=1, fill=0)
            c.setFillColor(GRIS)
            c.drawCentredString(x + t / 2, yy + t / 2 - 1 * mm, str(r * n + k + 1))
    y -= 10 * (t + g) + 10 * mm
    bandeau(c, M, y, W - 2 * M, "Pourquoi cet objectif compte pour moi")
    lignes(c, M, y - 7 * mm, W - 2 * M, 3)
    pied(c, "Budget")
    c.showPage()


def p_dettes(c):
    y = entete(c, "Suivi des dettes et crédits", "Visualisez votre progression vers zéro.")
    cols = [("Créancier", 50 * mm), ("Montant initial", 32 * mm), ("Taux", 20 * mm),
            ("Mensualité", 30 * mm), ("Reste dû", 48 * mm)]
    y = tableau(c, M, y, cols, 6) - 10 * mm
    bandeau(c, M, y, W - 2 * M, "Remboursements")
    y -= 9 * mm
    cols = [("Date", 30 * mm), ("Créancier", 60 * mm), ("Montant versé", 45 * mm), ("Reste dû", 45 * mm)]
    tableau(c, M, y, cols, 22)
    pied(c, "Budget")
    c.showPage()


def p_abonnements(c):
    y = entete(c, "Mes abonnements", "Box, streaming, assurances… repérez ce que vous pouvez résilier.")
    cols = [("Abonnement", 60 * mm), ("Montant", 28 * mm), ("Fréquence", 28 * mm),
            ("Échéance", 28 * mm), ("À garder ?", 36 * mm)]
    tableau(c, M, y, cols, 30)
    pied(c, "Budget")
    c.showPage()


def p_bilan_annuel(c):
    y = entete(c, f"Bilan financier {ANNEE}", "Reportez vos totaux chaque mois.")
    cols = [("Mois", 36 * mm), ("Revenus", 36 * mm), ("Dépenses", 36 * mm),
            ("Épargne", 36 * mm), ("Notes", 36 * mm)]
    bas = tableau(c, M, y, cols, 13, h_ligne=11 * mm)
    c.setFont("Helvetica", 9)
    c.setFillColor(ENCRE)
    for i, nom in enumerate(MOIS + ["TOTAL"]):
        c.drawString(M + 2 * mm, y - 7 * mm - (i + 1) * 11 * mm + 4 * mm, nom)
    y = bas - 10 * mm
    bandeau(c, M, y, W - 2 * M, "Ce que je retiens de cette année")
    lignes(c, M, y - 7 * mm, W - 2 * M, 4)
    pied(c, "Budget")
    c.showPage()


# ---------------------------------------------------------------- pages : agenda

def mini_mois(c, x, y, annee, mois, w):
    c.setFont("Helvetica-Bold", 9)
    c.setFillColor(TERRA)
    c.drawString(x, y, MOIS[mois - 1].upper())
    cw = w / 7
    c.setFont("Helvetica-Bold", 6.5)
    c.setFillColor(GRIS)
    for i, j in enumerate(JOURS_COURTS):
        c.drawCentredString(x + i * cw + cw / 2, y - 5 * mm, j)
    c.setFont("Helvetica", 7)
    for r, semaine in enumerate(calendar.Calendar().monthdayscalendar(annee, mois)):
        for k, jour in enumerate(semaine):
            if jour:
                d = dt.date(annee, mois, jour)
                c.setFillColor(TERRA if d in FERIES else (GRIS if k >= 5 else ENCRE))
                c.drawCentredString(x + k * cw + cw / 2, y - (10 + r * 4.5) * mm, str(jour))


def p_annee(c):
    y = entete(c, f"{ANNEE} en un coup d'œil", "Jours fériés (France) en couleur.")
    w = (W - 2 * M - 2 * 10 * mm) / 3
    for i in range(12):
        col, ligne = i % 3, i // 3
        mini_mois(c, M + col * (w + 10 * mm), y - 4 * mm - ligne * 52 * mm, ANNEE, i + 1, w)
    pied(c, f"Agenda {ANNEE}")
    c.showPage()


def p_mois(c, mois):
    y = entete(c, f"{MOIS[mois - 1]} {ANNEE}")
    semaines = calendar.Calendar().monthdatescalendar(ANNEE, mois)
    zone_h = y - 70 * mm
    cw = (W - 2 * M) / 7
    rh = (zone_h - 7 * mm) / len(semaines)
    c.setFillColor(SAUGE)
    c.rect(M, y - 7 * mm, W - 2 * M, 7 * mm, stroke=0, fill=1)
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 8)
    for i, j in enumerate(JOURS):
        c.drawCentredString(M + i * cw + cw / 2, y - 4.8 * mm, j.upper())
    top = y - 7 * mm
    c.setStrokeColor(LIGNE)
    c.setLineWidth(0.5)
    for r, semaine in enumerate(semaines):
        for k, d in enumerate(semaine):
            x, yy = M + k * cw, top - (r + 1) * rh
            if k >= 5:
                c.setFillColor(SAUGE_CLAIR)
                c.rect(x, yy, cw, rh, stroke=1, fill=1)
            else:
                c.rect(x, yy, cw, rh, stroke=1, fill=0)
            c.setFont("Helvetica-Bold", 9)
            if d.month == mois:
                c.setFillColor(TERRA if d in FERIES else ENCRE)
                c.drawString(x + 2 * mm, yy + rh - 5 * mm, str(d.day))
                if d in FERIES:
                    c.setFont("Helvetica", 6)
                    c.drawRightString(x + cw - 1.5 * mm, yy + rh - 4.6 * mm, "férié")
            else:
                c.setFillColor(LIGNE)
                c.drawString(x + 2 * mm, yy + rh - 5 * mm, str(d.day))
    y = top - len(semaines) * rh - 8 * mm
    half = (W - 2 * M - 8 * mm) / 2
    bandeau(c, M, y, half, "Objectifs du mois")
    liste_cases(c, M, y - 7 * mm, half, 6)
    bandeau(c, M + half + 8 * mm, y, half, "Notes", couleur=TERRA)
    lignes(c, M + half + 8 * mm, y - 7 * mm, half, 6)
    pied(c, f"Agenda {ANNEE}")
    c.showPage()


def p_semaine(c, footer="Agenda"):
    y = entete(c, "Ma semaine")
    champ(c, M, y, "Du", 50 * mm)
    champ(c, M + 60 * mm, y, "Au", 50 * mm)
    champ(c, M + 120 * mm, y, "Priorité", W - 2 * M - 120 * mm)
    y -= 8 * mm
    cw = (W - 2 * M - 6 * mm) / 2
    bh = (y - 18 * mm - 3 * 6 * mm) / 4
    cases = JOURS + ["À faire cette semaine"]
    for i, nom in enumerate(cases):
        col, r = i % 2, i // 2
        x = M + col * (cw + 6 * mm)
        yy = y - r * (bh + 6 * mm)
        coul = TERRA if i == 7 else SAUGE
        bandeau(c, x, yy, cw, nom, h=6.5 * mm, couleur=coul)
        n = int((bh - 7 * mm) / (6.5 * mm))
        if i == 7:
            liste_cases(c, x, yy - 6.5 * mm, cw, n, pas=6.5 * mm)
        else:
            lignes(c, x, yy - 6.5 * mm, cw, n, pas=6.5 * mm)
    pied(c, footer)
    c.showPage()


def p_jour(c):
    y = entete(c, "Ma journée")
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
    pied(c, f"Agenda {ANNEE}")
    c.showPage()


# ---------------------------------------------------------------- pages : habitudes

def p_habitudes(c):
    y = entete(c, "Suivi d'habitudes", "Une case par jour réussi. Ne cassez pas la chaîne !")
    champ(c, M, y, "Mois", 60 * mm)
    y -= 9 * mm
    nom_w = 42 * mm
    cw = (W - 2 * M - nom_w) / 31
    c.setFont("Helvetica-Bold", 6)
    c.setFillColor(GRIS)
    for d in range(31):
        c.drawCentredString(M + nom_w + d * cw + cw / 2, y - 4 * mm, str(d + 1))
    y -= 6 * mm
    rh = 9 * mm
    for r in range(22):
        yy = y - (r + 1) * rh
        if r % 2 == 0:
            c.setFillColor(SAUGE_CLAIR)
            c.rect(M, yy, W - 2 * M, rh, stroke=0, fill=1)
        c.setStrokeColor(LIGNE)
        c.setLineWidth(0.4)
        for d in range(31):
            c.rect(M + nom_w + d * cw + 0.6, yy + (rh - cw) / 2 + 0.6, cw - 1.2, cw - 1.2, stroke=1, fill=0)
    pied(c, "Habitudes & objectifs")
    c.showPage()


def p_objectifs_annee(c):
    y = entete(c, f"Mes objectifs {ANNEE}", "Un objectif clair par domaine de vie.")
    domaines = ["Santé & corps", "Argent", "Travail & carrière", "Famille & amis",
                "Maison", "Loisirs & créativité", "Apprendre", "Bien-être"]
    cw = (W - 2 * M - 8 * mm) / 2
    bh = (y - 18 * mm - 3 * 6 * mm) / 4
    for i, d in enumerate(domaines):
        col, r = i % 2, i // 2
        x = M + col * (cw + 8 * mm)
        yy = y - r * (bh + 6 * mm)
        bandeau(c, x, yy, cw, d, couleur=TERRA if i % 3 == 0 else SAUGE)
        liste_cases(c, x, yy - 7 * mm, cw, int((bh - 8 * mm) / (7 * mm)))
    pied(c, "Habitudes & objectifs")
    c.showPage()


def p_plan_action(c):
    y = entete(c, "Plan d'action", "Transformez un objectif en étapes concrètes.")
    champ(c, M, y, "Objectif", W - 2 * M)
    y -= 9 * mm
    champ(c, M, y, "Date limite", 80 * mm)
    champ(c, M + 90 * mm, y, "Récompense", W - 2 * M - 90 * mm)
    y -= 10 * mm
    bandeau(c, M, y, W - 2 * M, "Pourquoi c'est important")
    y = lignes(c, M, y - 7 * mm, W - 2 * M, 3) - 8 * mm
    cols = [("#", 10 * mm), ("Étape", 100 * mm), ("Échéance", 35 * mm), ("Fait", 35 * mm)]
    y = tableau(c, M, y, cols, 12, h_ligne=8 * mm) - 8 * mm
    half = (W - 2 * M - 8 * mm) / 2
    bandeau(c, M, y, half, "Obstacles possibles", couleur=TERRA)
    lignes(c, M, y - 7 * mm, half, 5)
    bandeau(c, M + half + 8 * mm, y, half, "Mes solutions")
    lignes(c, M + half + 8 * mm, y - 7 * mm, half, 5)
    pied(c, "Habitudes & objectifs")
    c.showPage()


def p_humeur(c):
    y = entete(c, f"Mon année en humeurs", "Coloriez chaque jour selon votre humeur.")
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
    pied(c, "Habitudes & objectifs")
    c.showPage()


def p_lecture_sommeil(c):
    y = entete(c, "Lecture, eau & sommeil")
    bandeau(c, M, y, W - 2 * M, "Livres lus")
    y -= 7 * mm
    cols = [("Titre", 80 * mm), ("Auteur", 50 * mm), ("Terminé le", 28 * mm), ("Note /5", 22 * mm)]
    y = tableau(c, M, y, cols, 10, h_tete=6 * mm) - 10 * mm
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
    for r, nom in enumerate(["Sommeil", "Eau"]):
        yy = y - (r + 1) * 10 * mm
        c.setFont("Helvetica-Bold", 8)
        c.setFillColor(ENCRE)
        c.drawString(M, yy + 3.5 * mm, nom.upper())
        for d in range(31):
            c.rect(M + nom_w + d * cw, yy, cw, 10 * mm, stroke=1, fill=0)
    pied(c, "Habitudes & objectifs")
    c.showPage()


# ---------------------------------------------------------------- pages : repas

def p_menu_semaine(c, footer="Repas & courses"):
    y = entete(c, "Menu de la semaine", "Planifier ses repas = moins de gaspillage et moins de stress.")
    champ(c, M, y, "Semaine du", 80 * mm)
    y -= 8 * mm
    jour_w = 28 * mm
    cw = (W - 2 * M - jour_w) / 3
    c.setFillColor(SAUGE)
    c.rect(M, y - 7 * mm, W - 2 * M, 7 * mm, stroke=0, fill=1)
    c.setFillColor(white)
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
    pied(c, footer)
    c.showPage()


def p_courses(c):
    y = entete(c, "Liste de courses", "Classée par rayon pour aller plus vite en magasin.")
    rayons = ["Fruits & légumes", "Boucherie & poisson", "Crèmerie & frais", "Épicerie salée",
              "Épicerie sucrée", "Surgelés", "Boissons", "Hygiène & maison"]
    cw = (W - 2 * M - 8 * mm) / 2
    bh = (y - 18 * mm - 3 * 6 * mm) / 4
    for i, d in enumerate(rayons):
        col, r = i % 2, i // 2
        x = M + col * (cw + 8 * mm)
        yy = y - r * (bh + 6 * mm)
        bandeau(c, x, yy, cw, d, couleur=TERRA if i in (0, 5) else SAUGE)
        liste_cases(c, x, yy - 7 * mm, cw, int((bh - 8 * mm) / (6.5 * mm)), pas=6.5 * mm)
    pied(c, "Repas & courses")
    c.showPage()


def p_recette(c):
    y = entete(c, "Fiche recette")
    champ(c, M, y, "Recette", W - 2 * M)
    y -= 9 * mm
    tiers = (W - 2 * M - 10 * mm) / 3
    for i, t in enumerate(["Portions", "Préparation", "Cuisson"]):
        champ(c, M + i * (tiers + 5 * mm), y, t, tiers)
    y -= 10 * mm
    lw = 65 * mm
    bandeau(c, M, y, lw, "Ingrédients", couleur=TERRA)
    liste_cases(c, M, y - 7 * mm, lw, 22)
    x2 = M + lw + 8 * mm
    bandeau(c, x2, y, W - M - x2, "Étapes")
    lignes(c, x2, y - 7 * mm, W - M - x2, 22)
    y -= 7 * mm + 22 * 7 * mm + 8 * mm
    bandeau(c, M, y, W - 2 * M, "Astuces & variantes")
    lignes(c, M, y - 7 * mm, W - 2 * M, 3)
    pied(c, "Repas & courses")
    c.showPage()


def p_inventaire(c):
    y = entete(c, "Inventaire frigo & congélateur", "Notez les dates pour ne plus rien jeter.")
    half = (W - 2 * M - 8 * mm) / 2
    for i, t in enumerate(["Frigo", "Congélateur"]):
        x = M + i * (half + 8 * mm)
        cols = [(t, half - 25 * mm), ("À consommer", 25 * mm)]
        tableau(c, x, y, cols, 30)
    pied(c, "Repas & courses")
    c.showPage()


# ---------------------------------------------------------------- produits

PRODUITS = {
    "planner-budget": (
        "Planner\nBudget", "Reprenez le contrôle de votre argent",
        ["Budget mensuel prévu / réel", "Suivi des dépenses", "Objectif d'épargne (100 cases)",
         "Suivi des dettes et crédits", "Liste des abonnements", f"Bilan financier {ANNEE}"],
        [p_budget_mensuel, p_suivi_depenses, p_epargne, p_dettes, p_abonnements, p_bilan_annuel],
    ),
    "agenda-2027": (
        f"Agenda\n{ANNEE}", "Daté, avec les jours fériés français",
        [f"{ANNEE} en un coup d'œil", "12 pages mensuelles datées", "Page semaine à imprimer",
         "Page journée avec planning horaire", "Objectifs et notes chaque mois"],
        [p_annee] + [lambda c, m=m: p_mois(c, m) for m in range(1, 13)] + [p_semaine, p_jour],
    ),
    "planner-habitudes": (
        "Habitudes\n& Objectifs", "Devenez la meilleure version de vous-même",
        ["Suivi d'habitudes sur 31 jours", f"Objectifs {ANNEE} par domaine de vie",
         "Plan d'action détaillé", "Année en humeurs (365 cases)", "Lecture, eau & sommeil"],
        [p_habitudes, p_objectifs_annee, p_plan_action, p_humeur, p_lecture_sommeil],
    ),
    "planner-repas": (
        "Repas\n& Courses", "Moins de stress, moins de gaspillage",
        ["Menu de la semaine", "Liste de courses par rayon", "Fiche recette",
         "Inventaire frigo & congélateur"],
        [p_menu_semaine, p_courses, p_recette, p_inventaire],
    ),
}


def construire(nom, titre, sous_titre, contenu, pages, dossier=SORTIE):
    os.makedirs(dossier, exist_ok=True)
    chemin = os.path.join(dossier, f"{nom}.pdf")
    c = canvas.Canvas(chemin, pagesize=A4)
    c.setTitle(titre.replace("\n", " ") + " — " + MARQUE)
    c.setAuthor(MARQUE)
    couverture(c, titre, sous_titre, contenu)
    for p in pages:
        p(c)
    c.save()
    print("✔", os.path.relpath(chemin))


def main():
    for nom, (titre, st, contenu, pages) in PRODUITS.items():
        construire(nom, titre, st, contenu, pages)
    # Pack complet : toutes les pages de tous les planners
    toutes = [p for (_, _, _, pages) in PRODUITS.values() for p in pages]
    construire("pack-complet", "Pack\nComplet", f"Les 4 planners réunis — {ANNEE}",
               ["Planner Budget", f"Agenda {ANNEE}", "Habitudes & Objectifs",
                "Repas & Courses", f"{len(toutes)} pages au total"], toutes)
    # Échantillon gratuit (attire les visiteurs, donne confiance)
    construire("echantillon-gratuit", "Ma semaine\n& mes repas", "Échantillon gratuit",
               ["Page « Ma semaine »", "Menu de la semaine",
                "Découvrez les planners complets sur le site"],
               [p_semaine, lambda c: p_menu_semaine(c, "Échantillon gratuit")], dossier=GRATUIT)


if __name__ == "__main__":
    main()
