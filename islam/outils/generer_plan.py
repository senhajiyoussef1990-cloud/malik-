#!/usr/bin/env python3
"""Vérifie programme.txt puis écrit PLAN_120_EPISODES.md, LEXIQUE.md et calendrier.csv."""
import csv, re, sys
from datetime import date, timedelta
from pathlib import Path

DEBUT = date(2027, 1, 4)            # premier épisode
RAMADAN = date(2027, 2, 8)          # prévision, à confirmer selon la lune
AID = date(2027, 3, 9)              # prévision (9 ou 10 mars)
MODULE_JEUNE = 5
TYPES = {"T": "Théorie", "P": "Pratique", "R": "Révision"}
JOURS = "lundi mardi mercredi jeudi vendredi samedi dimanche".split()
MOIS = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()
RACINE = Path(__file__).resolve().parent.parent
ARABE = re.compile(r"[\u0600-\u06ff]")
VOYELLES = re.compile(r"[\u064b-\u0652\u0670]")
# Mots qui doivent être en écriture arabe dans tout ce qui est dit à la voix
INTERDITS = re.compile(r"\b(allah|moham+ed|muham+ad|mahomet|coran|ramadan|imams?|hadiths?|sunna|sourate al|mecque|"
                       r"m[ée]dine|salat|zakat|hajj|omra|umra|wudu|ghusl|tayammum|chahada|shahada|halal|haram|"
                       r"tawhid|dhikr|aïd|charia|fatiha|bismillah|inchallah)\b", re.I)

def lire():
    modules, episodes, erreurs = [], [], []
    for n, l in enumerate((RACINE / "programme.txt").read_text().splitlines(), 1):
        if l.startswith("## "):
            num, nom, but = [x.strip() for x in l[3:].split("|")]
            modules.append(dict(num=int(num), nom=nom, but=but))
        elif l.strip() and not l.startswith("#"):
            c = [x.strip() for x in l.split("|")]
            if len(c) != 6 or c[0] not in TYPES or not all(c):
                erreurs.append(f"ligne {n} : format"); continue
            mots = [tuple(x.strip() for x in m.split("=", 1)) for m in c[3].split(";")]
            for m in mots:
                if len(m) != 2 or not ARABE.search(m[0]) or not VOYELLES.search(m[0]) or re.search("[a-z]", m[0], re.I):
                    erreurs.append(f"ligne {n} : mot arabe {m}")
            for champ in (c[1], c[2], c[4]):
                if (i := INTERDITS.search(champ)): erreurs.append(f"ligne {n} : « {i[0]} » à écrire en arabe")
            episodes.append(dict(n=len(episodes) + 1, module=modules[-1]["num"], type=TYPES[c[0]], titre=c[1],
                                 contenu=c[2], mots=mots, exercice=c[4], source=c[5]))
    if len(episodes) != 120: erreurs.append(f"{len(episodes)} épisodes au lieu de 120")
    # « Leçons a à b » d'une révision : du début du module à la leçon précédente
    for e in episodes:
        if (r := re.match(r"Leçons (\d+) à (\d+)", e["source"])):
            debut = next(x["n"] for x in episodes if x["module"] == e["module"])
            if (int(r[1]), int(r[2])) != (debut, e["n"] - 1):
                erreurs.append(f"EP{e['n']} : révision {r[0]}, attendu {debut} à {e['n']-1}")
    if erreurs: sys.exit("\n".join(erreurs))
    return modules, episodes

def dater(episodes):
    """1 épisode par jour à 18 h ; le module jeûne sort en plus, à 12 h, avant Ramadan et avant l'Aïd."""
    jour, jeune = DEBUT, [e for e in episodes if e["module"] == MODULE_JEUNE]
    for i, e in enumerate(jeune):
        e["date"] = RAMADAN - timedelta(8 - i) if i < 8 else AID - timedelta(5 - (i - 8))
        e["heure"] = "12 h"
    for e in episodes:
        if e["module"] != MODULE_JEUNE:
            e["date"], e["heure"] = jour, "18 h"; jour += timedelta(1)

def ecrit(e): return (RACINE / "episodes" / f"ep{e['n']:02d}.md").exists()

def fr(d): return f"{JOURS[d.weekday()]} {d.day} {MOIS[d.month-1]} {d.year}"

def main():
    modules, eps = lire(); dater(eps)
    nb = {t: sum(e["type"] == t for e in eps) for t in TYPES.values()}
    o = ["# Apprendre l'islam pas à pas : les 120 épisodes", "",
         f"Islam sunnite, école malikite. {nb['Théorie']} leçons de théorie, {nb['Pratique']} de pratique, "
         f"{nb['Révision']} révisions.", "",
         f"Un épisode par jour à 18 h, du {fr(eps[0]['date'])} au {fr(max(e['date'] for e in eps))}. "
         "Le module 5 (jeûne) sort en plus, à 12 h, pour être prêt avant رَمَضَان "
         f"(prévu vers le {fr(RAMADAN)}) et avant la fête (vers le 9 ou 10 mars 2027). "
         "Ces deux dates dépendent de l'observation de la lune.", "",
         f"Textes écrits : {sum(map(ecrit, eps))} sur 120, dans le dossier `episodes/`. "
         "Chaque texte est à faire relire par une personne formée au droit malikite avant publication.", "",
         "| Module | Thème | Épisodes |", "|---|---|---|"]
    for m in modules:
        x = [e["n"] for e in eps if e["module"] == m["num"]]
        o.append(f"| {m['num']} | {m['nom']} | {x[0]} à {x[-1]} |")
    for m in modules:
        o += ["", f"## Module {m['num']} : {m['nom']}", "", f"*{m['but']}*"]
        for e in (e for e in eps if e["module"] == m["num"]):
            o += ["", f"### Épisode {e['n']} : {e['titre']}", "", f"{e['type']} · {fr(e['date'])}, {e['heure']}", "",
                  f"- **On apprend :** {e['contenu']}",
                  "- **Mots arabes :** " + " ; ".join(f"{a} ({s})" for a, s in e["mots"]),
                  f"- **Exercice :** {e['exercice']}", f"- **Source à consulter :** {e['source']}"]
    (RACINE / "PLAN_120_EPISODES.md").write_text("\n".join(o) + "\n")

    vus = {}
    for e in eps:
        for a, s in e["mots"]: vus.setdefault(a, (s, []))[1].append(str(e["n"]))
    o = ["# Lexique arabe", "", f"{len(vus)} mots et formules, dans l'ordre où l'élève les rencontre. "
         "L'écriture arabe avec voyelles est celle à donner à la voix.", "", "| Arabe | Sens | Épisodes |", "|---|---|---|"]
    o += [f"| {a} | {s} | {', '.join(x)} |" for a, (s, x) in vus.items()]
    (RACINE / "LEXIQUE.md").write_text("\n".join(o) + "\n")

    with open(RACINE / "calendrier.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";"); w.writerow(["Date", "Heure", "Épisode", "Module", "Type", "Titre", "Statut"])
        for e in sorted(eps, key=lambda e: (e["date"], int(e["heure"][:2]))):
            w.writerow([e["date"].strftime("%d/%m/%Y"), e["heure"], e["n"], modules[e["module"]-1]["nom"],
                        e["type"], e["titre"], "Écrit, à relire" if ecrit(e) else "À écrire"])
    print(nb, len(vus), "mots ; fin", max(e["date"] for e in eps))

if __name__ == "__main__": main()
