"""Génère les planners PDF à imprimer (format A4) vendus sur le site.

Usage :  pip install reportlab python-dateutil
         python3 outils/generer_planners.py
Sortie : produits/pdf/*.pdf            version à imprimer (à vendre, non publiée)
         produits/pdf/tablette/*.pdf   version tablette avec onglets (GoodNotes…)
         site/gratuit/echantillon-gratuit.pdf

Pour l'année suivante : changez ANNEE dans outils/planners/base.py.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reportlab.lib.pagesizes import A4  # noqa: E402
from reportlab.pdfgen import canvas  # noqa: E402

from planners import agenda, budget, habitudes, repas  # noqa: E402
from planners.base import (ANNEE, GRIS, H, MARQUE, SAUGE, SAUGE_CLAIR, TERRA, W, WHITE, Ctx,  # noqa: E402
                           couverture, sommaire)
from reportlab.lib.colors import HexColor  # noqa: E402
from reportlab.lib.units import mm  # noqa: E402

ICI = os.path.dirname(os.path.abspath(__file__))
SORTIE = os.path.join(ICI, "..", "produits", "pdf")
GRATUIT = os.path.join(ICI, "..", "site", "gratuit")
PRODUITS = [budget, agenda, habitudes, repas]
TABLETTE = os.path.join(SORTIE, "tablette")
LARGEUR_ONGLETS = 14 * mm
SAUGE_MOYEN = HexColor("#A9BFB2")


class CanvasOnglets(canvas.Canvas):
    """Canvas qui ajoute une colonne d'onglets cliquables à droite de chaque page."""

    def __init__(self, *a, onglets=(), debuts=None, **kw):
        super().__init__(*a, **kw)
        self.onglets = onglets      # [(libellé, clé absolue)]
        self.debuts = debuts or {}  # clé absolue -> numéro de page

    def showPage(self):
        n = self.getPageNumber()
        if n > 1 and self.onglets:
            self._onglets(n)
        super().showPage()

    def _onglets(self, n):
        x0 = W
        self.setFillColor(SAUGE_CLAIR)
        self.rect(x0, 0, LARGEUR_ONGLETS, H, stroke=0, fill=1)
        actif = max((i for i, (_, cle) in enumerate(self.onglets) if self.debuts.get(cle, 10**6) <= n),
                    key=lambda i: self.debuts[self.onglets[i][1]], default=None)
        haut, bas = H - 10 * mm, 12 * mm
        h = min(17 * mm, (haut - bas) / len(self.onglets))
        for i, (lib, cle) in enumerate(self.onglets):
            y = haut - (i + 1) * h
            couleur = TERRA if i == actif else (SAUGE if i % 2 == 0 else SAUGE_MOYEN)
            self.setFillColor(couleur)
            self.roundRect(x0 + 1.2 * mm, y + 0.6 * mm, LARGEUR_ONGLETS - 2.4 * mm, h - 1.2 * mm,
                           1.5 * mm, stroke=0, fill=1)
            self.saveState()
            self.translate(x0 + LARGEUR_ONGLETS / 2 + 1.1 * mm, y + h / 2)
            self.rotate(90)
            self.setFillColor(WHITE)
            self.setFont("Helvetica-Bold", 7 if len(lib) <= 6 else 6.3)
            self.drawCentredString(0, 0, lib.upper())
            self.restoreState()
            self.linkRect("", cle, (x0, y, x0 + LARGEUR_ONGLETS, y + h), relative=0, thickness=0)


def construire(chemin, titre, sous_titre, points, parties, etiquette=None, liens=True, onglets=None):
    """parties : [(titre de partie ou None, préfixe, pied, pages)].
    onglets : [(libellé, clé absolue)] -> version tablette avec onglets latéraux."""
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    Ctx.liens = liens
    Ctx.tablette = bool(onglets)

    entrees, num, debuts = [], 3, {"sommaire": 2}  # page 1 = couverture, page 2 = sommaire
    for nom_partie, prefixe, _, pages in parties:
        if nom_partie:
            entrees.append((0, nom_partie, prefixe + pages[0][1], num))
        for lib, cle, _ in pages:
            debuts[prefixe + cle] = num
            if lib:
                entrees.append((1, lib, prefixe + cle, num))
            num += 1

    if onglets:
        c = CanvasOnglets(chemin, pagesize=(W + LARGEUR_ONGLETS, H), onglets=onglets, debuts=debuts)
        c.setSubject("Planner numérique pour tablette (GoodNotes, Notability…) — usage personnel uniquement")
    else:
        c = canvas.Canvas(chemin, pagesize=A4)
        c.setSubject("Planner à imprimer — usage personnel uniquement")
    c.setTitle(titre.replace("\n", " ") + (" (tablette)" if onglets else "") + " — " + MARQUE)
    c.setAuthor(MARQUE)

    couverture(c, titre, sous_titre, points, etiquette)
    sommaire(c, entrees)
    c.addOutlineEntry("Sommaire", "sommaire", level=0)
    for nom_partie, prefixe, pied, pages in parties:
        Ctx.prefixe, Ctx.pied = prefixe, pied
        if nom_partie:
            c.addOutlineEntry(nom_partie, prefixe + pages[0][1], level=0, closed=True)
        for lib, cle, fn in pages:
            c.bookmarkPage(prefixe + cle)
            if lib:
                c.addOutlineEntry(lib, prefixe + cle, level=1 if nom_partie else 0)
            fn(c)
    c.save()
    print(f"✔ {os.path.relpath(chemin)} — {num - 1} pages")
    return num - 1


def main():
    total = {}
    for tablette in (False, True):
        dossier = TABLETTE if tablette else SORTIE
        suffixe = "-tablette" if tablette else ""
        for mod in PRODUITS:
            i = mod.INFO
            ong = list(mod.ONGLETS) if tablette else None
            points = i["points"][:-1] + ["Version tablette : onglets cliquables"] if tablette else i["points"]
            total[i["nom"]] = construire(os.path.join(dossier, f"{i['nom']}{suffixe}.pdf"), i["titre"],
                                         i["sous_titre"], points, [(None, "", i["pied"], mod.pages())],
                                         onglets=ong)

        parties = [(m.INFO["titre"].replace("\n", " "), m.INFO["nom"] + ":", m.INFO["pied"], m.pages())
                   for m in PRODUITS]
        n = sum(len(p[3]) for p in parties) + 2
        ong = None
        if tablette:
            ong = ([("Sommaire", "sommaire")]
                   + [(agenda.MOIS_COURTS[m], f"agenda-2027:mois-{m + 1}") for m in range(12)]
                   + [("Budget", "planner-budget:guide"), ("Habitudes", "planner-habitudes:guide"),
                      ("Repas", "planner-repas:guide"), ("Notes", "agenda-2027:notes")])
        construire(os.path.join(dossier, f"pack-complet{suffixe}.pdf"), "Pack\nComplet",
                   f"Les 4 planners réunis — {ANNEE}",
                   [f"Planner Budget ({total['planner-budget']} pages)",
                    f"Agenda {ANNEE} ({total['agenda-2027']} pages)",
                    f"Habitudes & Objectifs ({total['planner-habitudes']} pages)",
                    f"Repas & Courses ({total['planner-repas']} pages)",
                    "Onglets cliquables sur chaque page" if tablette else "Un seul sommaire cliquable pour tout le pack"],
                   parties, etiquette=f"{n} pages", onglets=ong)

    # Échantillon gratuit : quelques vraies pages pour donner confiance
    ech = [("Agenda — une semaine", "", agenda.PIED,
            [("Semaine datée (agenda)", "s", lambda c: agenda.p_semaine_datee(c, agenda.semaines_de_lannee()[1]))]),
           ("Budget — défi 52 semaines", "", budget.PIED, [("Défi des 52 semaines", "d52", budget.p_defi_52)]),
           ("Repas — menus remplis", "", repas.PIED, [("Menus prêts à l'emploi", "m", lambda c: repas.p_menu_rempli(c, 0))]),
           ("Habitudes — suivi du mois", "", habitudes.PIED,
            [("Suivi d'habitudes", "h", lambda c: habitudes.p_suivi_mois(c, 1))])]
    construire(os.path.join(GRATUIT, "echantillon-gratuit.pdf"), "Échantillon\ngratuit",
               "4 vraies pages, extraites de nos planners",
               ["Une semaine de l'agenda " + str(ANNEE), "Le défi épargne des 52 semaines",
                "Une semaine de menus déjà remplis", "Le suivi d'habitudes de janvier"], ech, liens=False)


if __name__ == "__main__":
    main()
