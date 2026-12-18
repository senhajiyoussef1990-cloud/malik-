"""Génère les planners PDF à imprimer (format A4) vendus sur le site.

Usage :  pip install reportlab python-dateutil
         python3 outils/generer_planners.py
Sortie : produits/pdf/*.pdf  (à vendre, non publiés)
         site/gratuit/echantillon-gratuit.pdf

Pour l'année suivante : changez ANNEE dans outils/planners/base.py.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reportlab.lib.pagesizes import A4  # noqa: E402
from reportlab.pdfgen import canvas  # noqa: E402

from planners import agenda, budget, habitudes, repas  # noqa: E402
from planners.base import ANNEE, MARQUE, Ctx, couverture, sommaire  # noqa: E402

ICI = os.path.dirname(os.path.abspath(__file__))
SORTIE = os.path.join(ICI, "..", "produits", "pdf")
GRATUIT = os.path.join(ICI, "..", "site", "gratuit")
PRODUITS = [budget, agenda, habitudes, repas]


def construire(chemin, titre, sous_titre, points, parties, etiquette=None, liens=True):
    """parties : [(titre de partie ou None, préfixe, pied, pages)]."""
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    Ctx.liens = liens
    c = canvas.Canvas(chemin, pagesize=A4)
    c.setTitle(titre.replace("\n", " ") + " — " + MARQUE)
    c.setAuthor(MARQUE)
    c.setSubject("Planner à imprimer — usage personnel uniquement")

    entrees, num = [], 3  # page 1 = couverture, page 2 = sommaire
    for nom_partie, prefixe, _, pages in parties:
        if nom_partie:
            entrees.append((0, nom_partie, prefixe + pages[0][1], num))
        for lib, cle, _ in pages:
            if lib:
                entrees.append((1, lib, prefixe + cle, num))
            num += 1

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
    for mod in PRODUITS:
        i = mod.INFO
        total[i["nom"]] = construire(os.path.join(SORTIE, f"{i['nom']}.pdf"), i["titre"], i["sous_titre"],
                                     i["points"], [(None, "", i["pied"], mod.pages())])

    parties = [(m.INFO["titre"].replace("\n", " "), m.INFO["nom"] + ":", m.INFO["pied"], m.pages())
               for m in PRODUITS]
    n = sum(len(p[3]) for p in parties) + 2
    construire(os.path.join(SORTIE, "pack-complet.pdf"), "Pack\nComplet",
               f"Les 4 planners réunis — {ANNEE}",
               [f"Planner Budget ({total['planner-budget']} pages)", f"Agenda {ANNEE} ({total['agenda-2027']} pages)",
                f"Habitudes & Objectifs ({total['planner-habitudes']} pages)",
                f"Repas & Courses ({total['planner-repas']} pages)",
                "Un seul sommaire cliquable pour tout le pack"], parties, etiquette=f"{n} pages")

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
