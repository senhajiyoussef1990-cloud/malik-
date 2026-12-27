"""Panneaux posés sur les vidéos de Grok : question à deux réponses, décompte, bonne réponse, « Dis-le en commentaire »"""
import math
from moteur import HB, ss, seg, _rond
QUIZ = {34: ("Pourquoi le filou ne demande qu’un sou ?", ("Il est", "vraiment gentil"), ("Pour qu’on ne", "se méfie pas")), 35: ("Pourquoi le miroir dit toujours oui ?", ("Le roi ne se", "trompe jamais"), ("Pour que le", "roi revienne")), 36: ("Pourquoi offerte à partir d’une somme ?", ("Par", "gentillesse"), ("Pour que tu", "achètes plus")),
        37: ("Pourquoi l’année a l’air si avantageuse ?", ("Pour", "te motiver"), ("Beaucoup ne", "viendront pas")), 38: ("Pourquoi le faux conseiller te presse ?", ("Pour sauver", "ton argent"), ("Pour que tu ne", "vérifies pas")), 39: ("Pourquoi le message n’a pas de prénom ?", ("C’est un", "oubli"), ("Pour que tu", "le donnes")),
        40: ("Et si la mauvaise note est fausse ?", ("Ça ne", "change rien"), ("Tu te sens", "plus fatigué")), 41: ("Quand l’appli gagne-t-elle le plus d’argent ?", ("Quand tu", "trouves"), ("Quand tu", "cherches")),
        42: ("Pourquoi « sans pourboire » est si petit ?", ("Pour gagner", "de la place"), ("Pour que tu", "l’oublies")), 43: ("Pourquoi la roue te fait toujours gagner ?", ("Parce que tu", "as de la chance"), ("Pour que tu", "achètes"))}
YA, YB, REVELE, RETIRE = 1140, 1322, .42, 2.3                             # sous le visage du renard, au-dessus des sous-titres
def role(p): k = [q for q, _ in p["S"]]; return "question" if "s09a" in k else "reponse" if "s10a" in k else "avis" if "s18a" in k else "fin" if "fin" in k else None
def fin_parole(p): return p["S"][-1][1][-1][2]
SONS = {(35, 12): [("eboule", 2.46, .55), ("plouf", 4.05, .7)]}          # bruits de la fable, clips animés ici (muets) : (son, instant dans le clip, volume)
def bruits(p, ep=0):
    """(son, instant dans le plan, volume) ; une seule cloche dans l'épisode"""
    r = role(p); t0 = p["S"][0][1][0][1] if p["S"] else 0; f = [(k, x - p["a"], g) for k, x, g in SONS.get((ep, p["n"]), []) if x > p["a"]]; return f + ([("swish", .05, .16)] if r == "question" else [("ding", t0 + REVELE, .42)] if r == "reponse" else [("pop", dis(p) - .06, .4)] if r == "avis" else [])
def dis(p): return next((x for _, S in p["S"] for m, x, y in S if m.startswith(("Dis", "Racont"))), fin_parole(p) - 1.2)
def pose(im, p, t, ep):
    r = role(p)
    if r in ("question", "reponse"):
        question, A_, B_ = QUIZ[ep]; r0 = p["S"][0][1][0][1] if r == "reponse" else 1e9; rep = t >= r0 + REVELE; sort = ss(seg(t, r0 + RETIRE, r0 + RETIRE + .3)); e0 = 1 if r == "reponse" else ss(seg(t, 0, .28))
        HB.tourne(im, HB.carte(930, 186, (("À TON AVIS ?", 80, HB.ROUGE, 58), (question, 45, HB.ENCRE, 134))), 540, 122 - 330 * (1 - e0 * (1 - sort)), 1)
        for y, le, li, d in ((YA, "A", A_, .55), (YB, "B", B_, .85)):
            e = (1 if r == "reponse" else HB.ressort(seg(t, d, d + .4))) * (1 - sort); juste = rep and le == "B"; k = e * (1 + (.10 * math.sin(math.pi * seg(t, r0 + REVELE, r0 + REVELE + .3)) if le == "B" else 0)); op = 1 - .62 * ss(seg(t, r0 + REVELE, r0 + REVELE + .28)) if le == "A" else 1
            if k > .02: HB.tourne(im, HB.reponse(690, 166, le, li, 52, juste), 540, y, k, 0, op)
        q0 = fin_parole(p) + .1
        if r == "question" and q0 <= t < q0 + 3: n = int(t - q0); u = t - q0 - n; HB.tourne(im, _rond(str(3 - n)), 925, 350, HB.ressort(min(1, u * 2.6)), 0, 1 - ss(seg(u, .82, 1)))
    elif r == "avis":
        t2 = dis(p); e = HB.ressort(seg(t, t2 - .06, t2 + .4)); mot = next((m for _, S in p["S"] for m, x, y in S if m.startswith(("Dis", "Racont"))), "Dis")
        if e > 0: HB.tourne(im, HB.carte(860, 150, (("DIS-LE EN COMMENTAIRE", 78, HB.ENCRE, 74) if mot.startswith("Dis") else ("RACONTE EN COMMENTAIRE", 70, HB.ENCRE, 74),), HB.JAUNE), 540, 150, e, -1.5 + .8 * math.sin(t * 4)); HB.tourne(im, HB.fleche(110, 100, 90, (255, 255, 255)), 540, 292 + 12 * math.sin(t * 7), e)
    elif r == "fin": from fin_grok import titre_tv; titre_tv(im, t - p["S"][0][1][0][1], ep)
