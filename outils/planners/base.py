"""Outils de mise en page communs à tous les planners."""
import calendar
import datetime as dt

from dateutil.easter import easter
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph

MARQUE = "Plume & Planning"
ANNEE = 2027
W, H = A4
M = 15 * mm

ENCRE = HexColor("#2F3A36")
SAUGE = HexColor("#7C9A88")
SAUGE_CLAIR = HexColor("#E6EEE9")
TERRA = HexColor("#C98B6B")
TERRA_CLAIR = HexColor("#F5E6DD")
LIGNE = HexColor("#C9D3CD")
GRIS = HexColor("#8A958F")
WHITE = white

MOIS = ["Janvier", "Février", "Mars", "Avril", "Mai", "Juin", "Juillet",
        "Août", "Septembre", "Octobre", "Novembre", "Décembre"]
JOURS = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]
JOURS_COURTS = ["L", "M", "M", "J", "V", "S", "D"]


def jours_feries(annee):
    p = easter(annee)
    return {
        dt.date(annee, 1, 1): "Jour de l'an", p + dt.timedelta(days=1): "Lundi de Pâques",
        dt.date(annee, 5, 1): "Fête du travail", dt.date(annee, 5, 8): "Victoire 1945",
        p + dt.timedelta(days=39): "Ascension", p + dt.timedelta(days=50): "Lundi de Pentecôte",
        dt.date(annee, 7, 14): "Fête nationale", dt.date(annee, 8, 15): "Assomption",
        dt.date(annee, 11, 1): "Toussaint", dt.date(annee, 11, 11): "Armistice",
        dt.date(annee, 12, 25): "Noël",
    }


FERIES = {**jours_feries(ANNEE - 1), **jours_feries(ANNEE), **jours_feries(ANNEE + 1)}


def semaines_de_lannee(annee=ANNEE):
    """Lundis de toutes les semaines qui contiennent au moins un jour de l'année."""
    d = dt.date(annee, 1, 1)
    d -= dt.timedelta(days=d.weekday())
    res = []
    while d <= dt.date(annee, 12, 31):
        res.append(d)
        d += dt.timedelta(days=7)
    return res


def date_longue(d, avec_annee=False):
    s = f"{d.day} {MOIS[d.month - 1].lower()}"
    return s + (f" {d.year}" if avec_annee else "")


# ------------------------------------------------------------------ contexte

class Ctx:
    """Préfixe des ancres (pour fusionner plusieurs planners dans le pack)."""
    prefixe = ""
    pied = ""
    liens = True  # False pour l'échantillon (pages isolées, cibles absentes)
    tablette = False  # version tablette (GoodNotes…) avec onglets latéraux


def ancre(cle):
    return f"{Ctx.prefixe}{cle}"


def lien(c, cle, x1, y1, x2, y2, brut=False):
    if not Ctx.liens and not brut:
        return
    c.linkRect("", cle if brut else ancre(cle), (x1, y1, x2, y2), relative=0, thickness=0)


# ------------------------------------------------------------------ texte riche

_STYLES = {}


def style(taille=10, couleur=ENCRE, police="Helvetica", interligne=None, align=0):
    cle = (taille, couleur.hexval(), police, interligne, align)
    if cle not in _STYLES:
        _STYLES[cle] = ParagraphStyle(
            f"s{len(_STYLES)}", fontName=police, fontSize=taille, textColor=couleur,
            leading=interligne or taille * 1.45, alignment=align, spaceAfter=0)
    return _STYLES[cle]


def para(c, x, y, w, html, taille=10, couleur=ENCRE, police="Helvetica", align=0, apres=2.5 * mm):
    """Dessine un paragraphe dont le haut est en y. Renvoie l'ordonnée sous le paragraphe."""
    p = Paragraph(html, style(taille, couleur, police, align=align))
    _, h = p.wrapOn(c, w, H)
    p.drawOn(c, x, y - h)
    return y - h - apres


def titre2(c, x, y, texte, couleur=TERRA, taille=13):
    c.setFont("Times-BoldItalic", taille)
    c.setFillColor(couleur)
    c.drawString(x, y - taille * 0.8, texte)
    return y - taille * 0.8 - 3 * mm


# ------------------------------------------------------------------ éléments

def pied(c):
    c.setFont("Helvetica", 7)
    c.setFillColor(GRIS)
    c.drawString(M, 8 * mm, f"{MARQUE} — usage personnel uniquement")
    c.drawRightString(W - M, 8 * mm, f"{Ctx.pied}   ·   {c.getPageNumber()}")


def entete(c, titre, sous_titre=None, retour=None):
    """retour : (libellé, clé) d'un lien supplémentaire en haut de page."""
    c.setFillColor(SAUGE)
    c.rect(0, H - 6 * mm, W, 6 * mm, stroke=0, fill=1)
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 6.5)
    c.drawRightString(W - M, H - 4.2 * mm, "SOMMAIRE")
    lien(c, "sommaire", W - M - 18 * mm, H - 6 * mm, W - M, H, brut=True)
    if retour:
        lib, cle = retour
        c.drawRightString(W - M - 25 * mm, H - 4.2 * mm, lib.upper())
        lw = c.stringWidth(lib.upper(), "Helvetica-Bold", 6.5)
        lien(c, cle, W - M - 25 * mm - lw, H - 6 * mm, W - M - 25 * mm, H)
    c.setFillColor(ENCRE)
    c.setFont("Times-BoldItalic", 24)
    c.drawString(M, H - 21 * mm, titre)
    y = H - 25 * mm
    if sous_titre:
        c.setFont("Helvetica", 9)
        c.setFillColor(GRIS)
        c.drawString(M, H - 28.5 * mm, sous_titre)
        y = H - 32 * mm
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
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 8.5)
    c.drawString(x + 3 * mm, y - h + 2.3 * mm, texte.upper())
    return y - h


def lignes(c, x, y, w, n, pas=7 * mm):
    c.setStrokeColor(LIGNE)
    c.setLineWidth(0.5)
    for i in range(1, n + 1):
        c.line(x, y - i * pas, x + w, y - i * pas)
    return y - n * pas


def case(c, x, y, t=3.2 * mm, couleur=SAUGE):
    c.setStrokeColor(couleur)
    c.setLineWidth(0.7)
    c.roundRect(x, y, t, t, 0.6 * mm, stroke=1, fill=0)


def liste_cases(c, x, y, w, n, pas=7 * mm, textes=None, taille=8.5):
    for i in range(1, n + 1):
        yy = y - i * pas
        case(c, x, yy + 1 * mm)
        c.setStrokeColor(LIGNE)
        c.setLineWidth(0.5)
        c.line(x + 6 * mm, yy, x + w, yy)
        if textes and i - 1 < len(textes):
            c.setFont("Helvetica", taille)
            c.setFillColor(ENCRE)
            c.drawString(x + 6.5 * mm, yy + 1.3 * mm, textes[i - 1])
    return y - n * pas


def tableau(c, x, y, colonnes, n_lignes, h_ligne=7 * mm, h_tete=7 * mm, valeurs=None,
            police_val="Helvetica", couleur_val=ENCRE, taille_val=8.5):
    """colonnes : [(titre, largeur)]. valeurs : liste de lignes (tuples de textes)."""
    w = sum(l for _, l in colonnes)
    c.setFillColor(SAUGE_CLAIR)
    c.rect(x, y - h_tete, w, h_tete, stroke=0, fill=1)
    c.setFillColor(ENCRE)
    c.setFont("Helvetica-Bold", 7.5)
    xx = x
    for t, l in colonnes:
        c.drawString(xx + 2 * mm, y - h_tete + 2.4 * mm, t.upper())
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
    if valeurs:
        c.setFillColor(couleur_val)
        for i, ligne in enumerate(valeurs):
            yy = y - h_tete - (i + 1) * h_ligne + (h_ligne - taille_val * 0.7) / 2
            xx = x
            for (_, l), v in zip(colonnes, ligne):
                if v:
                    c.setFont(police_val, taille_val)
                    c.drawString(xx + 2 * mm, yy, str(v))
                xx += l
    return bas


def mini_mois(c, x, y, annee, mois, w, cle_lien=None):
    c.setFont("Helvetica-Bold", 9)
    c.setFillColor(TERRA)
    c.drawString(x, y, MOIS[mois - 1].upper())
    if cle_lien:
        lien(c, cle_lien, x, y - 38 * mm, x + w, y + 4 * mm)
    cw = w / 7
    c.setFont("Helvetica-Bold", 6.5)
    c.setFillColor(GRIS)
    for i, j in enumerate(JOURS_COURTS):
        c.drawCentredString(x + i * cw + cw / 2, y - 5 * mm, j)
    c.setFont("Helvetica", 7)
    for r, sem in enumerate(calendar.Calendar().monthdayscalendar(annee, mois)):
        for k, jour in enumerate(sem):
            if jour:
                d = dt.date(annee, mois, jour)
                c.setFillColor(TERRA if d in FERIES else (GRIS if k >= 5 else ENCRE))
                c.drawCentredString(x + k * cw + cw / 2, y - (10 + r * 4.5) * mm, str(jour))


def grille_blocs(c, y, titres, lignes_fn, colonnes=2, gap=7 * mm, bas=18 * mm, couleurs=None):
    """Répartit des blocs titrés sur une grille ; lignes_fn(c, x, y, w, h, i) remplit chaque bloc."""
    rangs = (len(titres) + colonnes - 1) // colonnes
    cw = (W - 2 * M - (colonnes - 1) * gap) / colonnes
    bh = (y - bas - (rangs - 1) * 6 * mm) / rangs
    for i, t in enumerate(titres):
        col, r = i % colonnes, i // colonnes
        x = M + col * (cw + gap)
        yy = y - r * (bh + 6 * mm)
        coul = (couleurs[i] if couleurs else (TERRA if i % 3 == 0 else SAUGE))
        bandeau(c, x, yy, cw, t, couleur=coul)
        lignes_fn(c, x, yy - 7 * mm, cw, bh - 7 * mm, i)


def couverture(c, titre, sous_titre, contenu, etiquette=None):
    c.setFillColor(SAUGE_CLAIR)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setFillColor(SAUGE)
    c.circle(W - 30 * mm, H - 40 * mm, 60 * mm, stroke=0, fill=1)
    c.setFillColor(TERRA)
    c.circle(25 * mm, 45 * mm, 35 * mm, stroke=0, fill=1)
    if etiquette:
        c.setFillColor(WHITE)
        c.setFont("Helvetica-Bold", 13)
        c.drawCentredString(W - 30 * mm, H - 38 * mm, etiquette)
    c.setFillColor(ENCRE)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(M + 5 * mm, H / 2 + 50 * mm, MARQUE.upper())
    c.setFont("Times-BoldItalic", 44)
    y = H / 2 + 30 * mm
    for morceau in titre.split("\n"):
        c.drawString(M + 5 * mm, y, morceau)
        y -= 16 * mm
    c.setFont("Helvetica", 12)
    c.setFillColor(GRIS)
    c.drawString(M + 5 * mm, y, sous_titre)
    y -= 13 * mm
    c.setFont("Helvetica", 9.5)
    for item in contenu:
        c.setFillColor(TERRA)
        c.circle(M + 6.5 * mm, y + 1.2 * mm, 1 * mm, stroke=0, fill=1)
        c.setFillColor(ENCRE)
        c.drawString(M + 10 * mm, y, item)
        y -= 6 * mm
    c.setFont("Helvetica", 7.5)
    c.setFillColor(GRIS)
    c.drawRightString(W - M, 14 * mm,
                      "Version tablette — GoodNotes, Notability, Noteshelf, Samsung Notes — onglets cliquables"
                      if Ctx.tablette else
                      "A4 — imprimable à volonté pour votre usage personnel — sommaire cliquable sur tablette")
    c.showPage()


def sommaire(c, entrees, titre="Sommaire"):
    """entrees : [(niveau, libellé, clé, numéro de page)] ; niveau 0 = titre de partie."""
    c.bookmarkPage("sommaire")
    y0 = entete(c, titre, "Sur tablette ou ordinateur, touchez une ligne pour aller à la page.")
    pas = 5.6 * mm
    par_col = int((y0 - 18 * mm) / pas)
    cols = 1 if len(entrees) <= par_col else 2
    cw = (W - 2 * M - (cols - 1) * 10 * mm) / cols
    for i, (niv, lib, cle, num) in enumerate(entrees):
        col, r = divmod(i, par_col)
        x = M + col * (cw + 10 * mm)
        y = y0 - r * pas
        if niv == 0:
            c.setFont("Helvetica-Bold", 9)
            c.setFillColor(TERRA)
            c.drawString(x, y - 4 * mm, lib.upper())
        else:
            c.setFont("Helvetica", 9)
            c.setFillColor(ENCRE)
            c.drawString(x + 3 * mm, y - 4 * mm, lib)
        if num:
            c.setFont("Helvetica-Bold" if niv == 0 else "Helvetica", 9)
            c.drawRightString(x + cw, y - 4 * mm, str(num))
            tw = c.stringWidth(lib.upper() if niv == 0 else lib, "Helvetica-Bold" if niv == 0 else "Helvetica", 9)
            c.setStrokeColor(LIGNE)
            c.setDash(0.5, 1.5)
            c.line(x + (0 if niv == 0 else 3 * mm) + tw + 2 * mm, y - 4 * mm, x + cw - 8 * mm, y - 4 * mm)
            c.setDash()
            lien(c, cle, x, y - pas + 0.5 * mm, x + cw, y, brut=True)
    pied(c)
    c.showPage()
