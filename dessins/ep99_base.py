"""Épisode 15 : répliques minutées, plans et outils communs."""
import sys, os
sys.argv = sys.argv[:1]
import essai3 as X
from essai3 import *
import habillage as HB, paroles as PA
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1., max(0., u))); seg = lambda t, a, b: min(1., max(0., (t - a) / (b - a)))
# --------------------------------------------------------------- répliques : (début dans l'épisode, mots minutés)
MOTS = {
 "s02a": [("Neuf", 0, .26), ("euros", .26, .56), ("quatre-vingt-", .56, 1.02), ("dix-neuf,", 1.02, 1.8), ("ce", 1.84, 1.96), ("grille-pain !", 1.96, 2.79), ("Même", 2.88, 3.2), ("pas", 3.2, 3.48), ("dix", 3.48, 3.72), ("euros !", 3.72, 4.2)],
 "s02b": [("Ah,", 0, .38), ("tu", .38, .47), ("crois", .47, .66), ("vraiment", .66, .92), ("qu’il", .92, 1.1), ("coûte", 1.1, 1.34), ("moins", 1.34, 1.48), ("de", 1.48, 1.63), ("dix", 1.63, 1.82), ("euros ?", 1.82, 2.2)],
 "s03a": [("Quatre-vingt-", 0, .34), ("dix-neuf", .34, .64), ("centimes !", .64, 1.32), ("Même", 1.46, 1.78), ("pas", 1.78, 2.0), ("un", 2.0, 2.18), ("franc !", 2.18, 2.6)],
 "s03b": [("En", .06, .18), ("face,", .18, .5), ("l’épicier", .90, 1.40), ("affiche", 1.40, 1.72), ("un", 1.72, 1.84), ("franc", 1.84, 1.98), ("tout", 1.98, 2.12), ("rond.", 2.12, 2.4), ("Et", 2.92, 3.04), ("sa", 3.04, 3.18), ("boutique", 3.18, 3.46), ("reste", 3.46, 3.64), ("vide.", 3.64, 4.1)],
 "s04a": [("Même", 0, .30), ("pas", .30, .52), ("un", .52, .70), ("franc ?", .70, 1.1), ("Alors", 1.32, 1.54), ("j’en", 1.54, 1.76), ("prends", 1.76, 1.90), ("trois !", 1.90, 2.38)],
 "s04b": [("Trois ?!", .06, .50), ("Pour", .60, .92), ("un", .92, 1.06), ("seul", 1.06, 1.28), ("centime", 1.28, 1.70), ("de", 1.70, 1.78), ("différence ?!", 1.78, 2.34)],
 "s05a": [("À", 0, .30), ("ton", .30, .42), ("avis :", .42, .8), ("pourquoi", 1.12, 1.32), ("un", 1.32, 1.56), ("seul", 1.56, 1.78), ("centime", 1.78, 2.24), ("change", 2.24, 2.50), ("tout ?", 2.50, 2.92)],
 "s06a": [("Réponse", 0, .48), ("B.", .48, .85), ("L’œil", 1.04, 1.42), ("lit", 1.42, 1.62), ("de", 1.62, 1.78), ("gauche", 1.78, 1.98), ("à", 1.98, 2.14), ("droite…", 2.14, 2.5), ("et", 2.72, 2.90), ("s’arrête", 2.90, 3.24), ("au", 3.24, 3.30), ("premier", 3.30, 3.54), ("chiffre.", 3.54, 4.0)],
 "s06b": [("Neuf", .10, .34), ("euros", .34, .62), ("quatre-vingt-", .70, 1.05), ("dix-neuf ?", 1.05, 1.5), ("Le", 1.80, 1.92), ("cerveau", 1.92, 2.26), ("entend :", 2.26, 2.6), ("neuf", 2.66, 2.88), ("euros.", 2.88, 3.2), ("Pas", 3.44, 3.66), ("dix.", 3.66, 4.0)],
 "s07a": [("Des", .06, .16), ("chercheurs", .16, .56), ("ont", .56, .68), ("testé", .68, .96), ("la", .98, 1.08), ("même", 1.08, 1.24), ("robe :", 1.24, 1.48), ("à", 1.48, 1.60), ("trente-quatre", 1.60, 2.02), ("dollars,", 2.02, 2.42), ("puis", 2.76, 2.90), ("à", 2.90, 2.98), ("trente-neuf.", 2.98, 3.40), ("À", 3.72, 3.80), ("trente-neuf,", 3.80, 4.06), ("elle", 4.08, 4.28), ("s’est", 4.28, 4.42), ("mieux", 4.42, 4.60), ("vendue !", 4.60, 4.98)],
 "s08a": [("Donc", .10, .32), ("mon", .32, .52), ("grille-pain…", .52, 1.06), ("il", 1.32, 1.44), ("coûte", 1.44, 1.76), ("dix", 1.78, 1.98), ("euros.", 1.98, 2.36)],
 "s08b": [("Exactement.", 0, .62), ("Arrondis", .84, 1.42), ("toujours", 1.42, 1.70), ("au-dessus :", 1.70, 2.24), ("c’est", 2.46, 2.68), ("ça,", 2.68, 2.92), ("le", 2.95, 3.16), ("vrai", 3.16, 3.36), ("prix.", 3.36, 3.78)],
 "s09a": [("Et", 0, .20), ("toi,", .20, .52), ("quel", .78, .92), ("prix", .92, 1.20), ("en", 1.20, 1.42), ("neuf", 1.42, 1.70), ("t’a", 1.70, 1.84), ("déjà", 1.84, 2.04), ("eu ?", 2.04, 2.45), ("Dis-le", 2.56, 3.0), ("en", 3.0, 3.14), ("commentaire !", 3.14, 3.84)],
 "s16a": [("Arrête", .08, .40), ("de", .40, .56), ("suivre", .56, .78), ("les", .78, 1.02), ("moutons.", 1.02, 1.6), ("Suis", 1.78, 1.94), ("le", 1.94, 2.04), ("renard…", 2.04, 2.58), ("et", 2.66, 2.76), ("pense", 2.76, 3.04), ("par", 3.04, 3.16), ("toi-même !", 3.16, 3.9)]}
T = {"s02a": A, "s02b": B, "s03a": 11.20, "s03b": 14.20, "s04a": 18.80, "s04b": 21.50, "s05a": 24.35, "s06a": 30.45, "s06b": 35.25, "s07a": 39.60, "s08a": 45.25, "s08b": 48.05, "s09a": 52.25, "s16a": 56.85}
# plans : tele (la télé s'allume), vendeur, épicier, cliente, trois, question, quiz, réponse, oeil, cerveau, robes, donc, arrondis, toi, fin
C = {"tele": 10.0, "vendeur": 11.0, "epicier": 13.98, "cliente": 18.55, "trois": 21.36, "question": 24.15, "quiz": 25.42, "oeil": 31.42, "cerveau": 35.05, "robes": 39.42, "donc": 45.05, "arrondis": 47.88, "toi": 52.10, "fin": 56.55}
TOTAL = 61.6; PLANS = list(C.items())
LEV = {k: PA.levres(v) for k, v in MOTS.items()}
FORMES = {"mouton": dict(F="ferme", M="mi", I="mi", O="o", A="base", R="ferme"), "doute": dict(F="base", M="mi", I="mi", O="o", A="mi", R="base"), "humain": dict(F="ferme", M="mi", I="mi", O="o", A="base", R="base"), "renard": dict(F="base", M="mi", I="i", O="o", A="ouvert", R="base")}
def dit(q, k, t): f = PA.forme(LEV[k], t - T[k]); return FORMES[q][f or "R"]
ENV = functools.lru_cache(None)(lambda k: voix(f"{R}/neuf99/voix/{k}.mp3"))
fort = lambda k, t: lire_env(ENV(k), t - T[k])                           # force de la voix (0 à 1)
def vue(z, cx, cy, t, c, d, zoom=.035):
    """caméra d'un plan : léger zoom continu"""
    im, m = cadre(z * (1 + zoom * (t - c) / d), cx, cy); return im.astype(np.float32), m, z * (1 + zoom * (t - c) / d)
REPOS_L, REPOS_R = (97, 156, 90, 138, 89), (83, 156, 90, 138, 91)        # bras du renard le long du corps

