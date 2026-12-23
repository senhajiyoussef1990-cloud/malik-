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
 "s16a": [("Arrête", .08, .40), ("de", .40, .56), ("suivre", .56, .78), ("les", .78, 1.02), ("moutons.", 1.02, 1.6), ("Suis", 1.78, 1.94), ("le", 1.94, 2.04), ("renard…", 2.04, 2.58), ("et", 2.66, 2.76), ("pense", 2.76, 3.04), ("par", 3.04, 3.16), ("toi-même !", 3.16, 3.9)],
 # version longue : répliques de l'épisode d'origine (neufneuf/voix), clé o.. = fichier s..
 "o02a": [('Oui,', 0.0, 0.34), ('mais', 0.4, 0.6), ('ça', 0.6, 0.74), ('fait', 0.74, 0.88), ('neuf', 0.88, 1.1), ('euros,', 1.1, 1.38), ('pas', 1.44, 1.56), ('dix.', 1.56, 1.96), ('C’est', 2.16, 2.32), ('moins', 2.32, 2.5), ('cher,', 2.5, 2.86), ('non ?', 2.9, 3.12)],
 "o02b": [('C’est', 0.0, 0.2), ('ce', 0.2, 0.32), ('que', 0.32, 0.46), ('ton', 0.46, 0.62), ('œil', 0.62, 0.84), ('croit.', 0.84, 1.2), ('Allons', 1.38, 1.62), ('voir', 1.62, 1.8), ('pourquoi.', 1.9, 2.3)],
 "o03a": [('Entrons', 0.0, 0.42), ('dans', 0.42, 0.54), ('l’épicerie', 0.54, 1.0), ('d’un', 1.0, 1.14), ('petit', 1.14, 1.32), ('village', 1.32, 1.7), ('d’autrefois.', 1.7, 2.16)],
 "o04a": [('L’épicier', 0.3, 0.86), ('affiche', 0.86, 1.22), ('des', 1.22, 1.36), ('prix', 1.36, 1.58), ('ronds :', 1.58, 1.84), ('un', 2.16, 2.34), ('franc,', 2.34, 2.56), ('deux', 3.04, 3.2), ('francs,', 3.2, 3.42), ('dix', 3.72, 3.86), ('francs.', 3.86, 4.04)],
 "o04b": [('Un', 0.0, 0.2), ('jour,', 0.2, 0.58), ('il', 0.92, 1.04), ('remarque', 1.04, 1.4), ('une', 1.4, 1.5), ('chose', 1.5, 1.7), ('curieuse', 1.7, 2.12), ('chez', 2.12, 2.24), ('son', 2.24, 2.4), ('concurrent.', 2.4, 2.84)],
 "o05a": [('Il', 0.0, 0.16), ('écrit', 0.16, 0.36), ('quatre-vingt-', 0.36, 0.8), ('dix-neuf', 0.8, 1.16), ('centimes', 1.16, 1.54), ('au', 1.54, 1.62), ('lieu', 1.62, 1.74), ('d’un', 1.74, 1.9), ('franc…', 1.9, 2.22), ('et', 2.7, 2.8), ('il', 2.8, 2.9), ('vend', 2.9, 3.04), ('plus', 3.04, 3.2), ('que', 3.2, 3.32), ('moi !', 3.32, 3.66)],
 "o08a": [('Elle', 0.0, 0.18), ('n’a', 0.18, 0.36), ('pas', 0.36, 0.46), ('vu', 0.46, 0.6), ('un', 0.6, 0.74), ('centime', 0.74, 1.16), ('de', 1.16, 1.28), ('différence.', 1.28, 1.98), ('Elle', 2.28, 2.42), ('a', 2.42, 2.54), ('vu', 2.54, 2.66), ('un', 2.66, 2.78), ('autre', 2.78, 3.0), ('prix.', 3.0, 3.32)],
 "o08b": [('L’épicier', 0.0, 0.5), ('change', 0.5, 0.78), ('toutes', 0.78, 1.02), ('ses', 1.02, 1.16), ('étiquettes.', 1.16, 1.62), ('Partout,', 2.14, 2.5), ('des', 2.8, 2.94), ('neuf', 2.94, 3.08), ('apparaissent.', 3.16, 3.54)],
 "o09a": [('Neuf', 0.0, 0.36), ('francs', 0.36, 0.66), ('quatre-vingt-', 0.66, 1.04), ('dix-neuf.', 1.04, 1.42), ('Quatre-vingt-', 1.5, 1.84), ('dix-neuf', 1.84, 2.1), ('francs.', 2.1, 2.32), ('Neuf', 2.6, 2.76), ('cent', 2.76, 2.96), ('quatre-vingt-', 2.96, 3.28), ('dix-neuf', 3.28, 3.6), ('francs.', 3.6, 3.84)],
 "o09b": [('Un', 0.0, 0.2), ('centime', 0.2, 0.58), ('de', 0.58, 0.7), ('moins,', 0.7, 0.98), ('et', 1.34, 1.44), ('ils', 1.44, 1.56), ('ont', 1.56, 1.66), ('l’impression', 1.66, 2.14), ('de', 2.14, 2.28), ('faire', 2.28, 2.5), ('une', 2.5, 2.62), ('affaire !', 2.62, 3.0)],
 "o10a": [('Aujourd’hui', 0.0, 0.52), ('encore,', 0.52, 0.94), ('presque', 1.28, 1.52), ('tous', 1.52, 1.76), ('les', 1.76, 1.86), ('magasins', 1.86, 2.34), ('utilisent', 2.34, 2.8), ('cette', 2.8, 2.96), ('astuce.', 2.96, 3.46)],
 "o10b": [('Elle', 0.0, 0.18), ('ne', 0.18, 0.3), ('coûte', 0.3, 0.52), ('rien', 0.52, 0.72), ('au', 0.72, 0.9), ('vendeur,', 0.9, 1.3), ('et', 1.72, 1.8), ('elle', 1.8, 1.92), ('trompe', 1.92, 2.28), ('notre', 2.28, 2.44), ('œil', 2.44, 2.7), ('des', 2.7, 2.82), ('milliers', 2.82, 3.06), ('de', 3.06, 3.14), ('fois.', 3.14, 3.44)],
 "o11b": [('À', 0.0, 0.14), ('un', 0.14, 0.32), ('centime', 0.32, 0.72), ('près,', 0.72, 0.92), ('oui.', 0.98, 1.2), ('Le', 1.52, 1.64), ('reste,', 1.64, 1.9), ('c’est', 2.12, 2.28), ('de', 2.28, 2.4), ('l’illusion.', 2.4, 2.94)],
 "o12a": [('Les', 0.0, 0.16), ('chercheurs', 0.16, 0.5), ('appellent', 0.5, 0.8), ('ça', 0.88, 1.1), ('l’effet', 1.42, 1.76), ('du', 1.76, 1.88), ('chiffre', 1.88, 2.16), ('de', 2.16, 2.28), ('gauche.', 2.28, 2.72)],
 "o12b": [('Il', 0.0, 0.12), ('marche', 0.12, 0.34), ('même', 0.34, 0.52), ('quand', 0.52, 0.66), ('on', 0.66, 0.76), ('le', 0.76, 0.84), ('connaît.', 0.84, 1.1), ('Il', 1.4, 1.5), ('faut', 1.5, 1.62), ('juste', 1.62, 1.8), ('prendre', 1.8, 2.04), ('le', 2.04, 2.14), ('temps', 2.14, 2.3), ('d’arrondir.', 2.3, 2.66)],
 "o15a": [('Alors', 0.0, 0.5), ('je', 0.7, 0.82), ('dois', 0.82, 0.98), ('arrondir', 0.98, 1.4), ('tous', 1.4, 1.6), ('les', 1.6, 1.7), ('prix', 1.7, 1.88), ('dans', 1.88, 1.98), ('ma', 1.98, 2.08), ('tête ?', 2.08, 2.3)]}
T = {"s02a": A, "s02b": B, "o02a": 7.65, "o02b": 11.10, "o03a": 13.90, "o04a": 16.30, "o04b": 21.00, "s03a": 24.35, "s03b": 27.35, "o05a": 31.85, "s04a": 36.00, "s04b": 39.69, "o08a": 42.55, "s05a": 46.30, "s06a": 52.40,
     "s06b": 57.45, "o08b": 61.90, "o09a": 65.85, "o09b": 70.10, "o10a": 73.85, "o10b": 77.65, "s07a": 81.53, "o12a": 87.10, "o12b": 90.15, "s08a": 94.20, "o11b": 97.00, "o15a": 100.30, "s08b": 103.02, "s09a": 107.22, "s16a": 111.82}
# C : début de l'animation de chaque plan ; PLANS : montage (un plan peut déjà vivre dans l'écran de la télé avant d'occuper toute l'image)
C = {"mais": 7.42, "croit": 10.95, "allons": 12.40, "ronds": 13.00, "curieux": 20.75, "vendeur": 24.15, "epicier": 27.13, "jaloux": 31.70, "cliente": 35.75, "sortie1": 38.50, "trois": 39.55, "autre": 42.34, "question": 46.10, "quiz": 47.37, "oeil": 53.37,
     "entree2": 56.55, "cerveau": 56.85, "etiq": 61.70, "prix9": 65.65, "joyeux": 69.95, "magasin": 73.40, "milliers": 77.50, "robes": 81.35, "effet": 86.90, "sortie2": 92.98, "donc": 94.00, "illusion": 96.83, "tete": 100.13, "arrondis": 102.85, "toi": 107.07, "fin": 111.52}
RONDS, CERV = 15.00, 57.50                                               # fin de la traversée de l'écran
TOTAL = 116.57; PLANS = [("ouverture", 0.)] + [(k, {"ronds": RONDS, "cerveau": CERV}.get(k, v)) for k, v in C.items()]
VOIX = lambda k: f"{R}/neufneuf/voix/s{k[1:]}.mp3" if k[0] == "o" else f"{R}/neuf99/voix/{k}.mp3"
LEV = {k: PA.levres(v) for k, v in MOTS.items()}
FORMES = {"mouton": dict(F="ferme", M="mi", I="mi", O="o", A="base", R="ferme"), "doute": dict(F="base", M="mi", I="mi", O="o", A="mi", R="base"), "epicier": dict(F="base", M="mi", I="mi", O="o", A="ouvert", R="base"), "humain": dict(F="ferme", M="mi", I="mi", O="o", A="base", R="base"), "renard": dict(F="base", M="mi", I="i", O="o", A="ouvert", R="base")}
def dit(q, k, t): f = PA.forme(LEV[k], t - T[k]); return FORMES[q][f or "R"]
ENV = functools.lru_cache(None)(lambda k: voix(VOIX(k)))
fort = lambda k, t: lire_env(ENV(k), t - T[k])                           # force de la voix (0 à 1)
def vue(z, cx, cy, t, c, d, zoom=.035):
    """caméra d'un plan : léger zoom continu"""
    im, m = cadre(z * (1 + zoom * (t - c) / d), cx, cy); return im.astype(np.float32), m, z * (1 + zoom * (t - c) / d)
REPOS_L, REPOS_R = (97, 156, 90, 138, 89), (83, 156, 90, 138, 91)        # bras du renard le long du corps

