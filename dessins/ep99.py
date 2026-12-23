"""Épisode 15 « Le prix en 99 » en vrai dessin animé (1080x1920, 60 i/s, sans musique). Ouverture = essai3.py (validée par l'utilisateur).
usage : python ep99.py --images t1,t2,... sortie.jpg [colonnes] | --part w | (rien : rendu complet, voir ep99_montage.py pour le son)"""
import sys, os
ARGS9 = sys.argv[1:]; sys.argv = sys.argv[:1]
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
FORMES = {"mouton": dict(F="ferme", M="mi", I="mi", O="o", A="base", R="ferme"), "doute": dict(F="base", M="mi", I="mi", O="o", A="a", R="base"), "renard": dict(F="base", M="mi", I="i", O="o", A="ouvert", R="base")}
def dit(q, k, t): f = PA.forme(LEV[k], t - T[k]); return FORMES[q][f or "R"]
ENV = functools.lru_cache(None)(lambda k: voix(f"{R}/neuf99/voix/{k}.mp3"))
fort = lambda k, t: lire_env(ENV(k), t - T[k])                           # force de la voix (0 à 1)
def vue(z, cx, cy, t, c, d, zoom=.035):
    """caméra d'un plan : léger zoom continu"""
    im, m = cadre(z * (1 + zoom * (t - c) / d), cx, cy); return im.astype(np.float32), m, z * (1 + zoom * (t - c) / d)
REPOS_L, REPOS_R = (97, 156, 90, 138, 89), (83, 156, 90, 138, 91)        # bras du renard le long du corps

# --------------------------------------------------------------- salon, en couleur
def p_trois(t):
    c = C["trois"]; k = T["s04b"]; u = t - k; im, m, z = vue(1.55, 752, 1062, t, c, 2.8); s = lambda x: k + x
    L = canal(t, [(c, (119, 130, 206, 80, 195)), (s(-.02), (119, 130, 206, 80, 195)), (s(.05), (126, 130, 214, 80, 201)), (s(.20), (206, 116, 240, 120, 186)), (s(.36), (222, 112, 256, 126, 201)), (s(.52), (214, 112, 245, 126, 191)), (s(1.1), (219, 112, 251, 126, 197)), (s(1.7), (212, 112, 243, 126, 190)), (s(2.4), (217, 112, 248, 126, 194))])
    Rb = canal(t, [(c, (54, 117, 179, 98, 187)), (s(-.02), (54, 117, 179, 98, 187)), (s(.06), (62, 117, 196, 96, 200)), (s(.24), (14, 108, 288, 92, 296)), (s(.42), (24, 108, 304, 90, 320)), (s(.60), (19, 108, 293, 90, 306)), (s(.95), (24, 108, 300, 90, 316)), (s(1.3), (15, 108, 284, 90, 292)), (s(1.72), (25, 108, 303, 90, 320)), (s(2.05), (16, 108, 286, 90, 296)), (s(2.4), (20, 108, 294, 90, 306))])
    f = lambda v: cles(v, (c, 2), (s(0), 3), (s(.18), -5), (s(.42), 1), (s(.75), 3), (s(1.05), -3), (s(1.4), 3), (s(1.8), -3), (s(2.1), 2), (s(2.5), 0)) + 1.2 * fort("s04b", v); o = retard(f, t) - cles(t, (s(0), 0), (s(.18), 14), (s(.5), -4), (s(.8), 0))
    b = dit("mouton", "s04b", t) if u < 2.45 else "o"; y = paupiere(t, c + .05, s(1.55)) or ("choc" if u > .03 else "base"); h = 62 * max(0., math.sin(math.pi * seg(u, .05, .50))) + 12 * max(0., math.sin(math.pi * seg(u, .50, .68)))
    acteur9(im, m, z, "mouton", XM, YM, KM, t, (L, "m_grille"), (Rb, "m_doigt" if u < .13 else "m_ouverte", u < .13), b, y, cles(t, (c, 0), (s(.2), -1.2), (s(.6), .6), (s(1.4), -.8), (s(2.4), .5)), f(t), o, -o, saut=h)
    e = HB.ressort(seg(u, 1.02, 1.42)); HB.tourne(im, HB.texte("1 CENTIME ?!", 150), 540, 215, e, -3 + .6 * math.sin(t * 5)); return im

def renard_parle(t, k, y="camera"):
    return dit("renard", k, t), paupiere(t, *PAUP.get(k, ())) and "yeux" or y
PAUP = {"s05a": (24.95,), "s06a": (32.35, 34.3), "s08b": (48.75, 50.65), "s09a": (53.05, 54.6)}
def p_question(t):
    c = C["question"]; s = lambda x: T["s05a"] + x; im, m, z = vue(1.92, 402, 872, t, c, 1.3)
    Rb = canal(t, [(c, (75, 125, 183, 150, 186)), (s(-.02), (75, 125, 183, 150, 186)), (s(.08), (80, 125, 174, 150, 176)), (s(.34), (70, 130, 338, 112, 334)), (s(.50), (78, 130, 322, 106, 314)), (s(.72), (75, 130, 332, 107, 330)), (s(1.1), (78, 130, 324, 107, 318))]); Lb = canal(t, [(s(-.02), L0), (s(.08), (105, 131, -3, 150, -2)), (s(.36), (92, 156, 106, 138, 112)), (s(.54), (97, 156, 90, 138, 88)), (s(1), (95, 156, 94, 138, 93))])
    f = lambda v: cles(v, (c, 0), (s(0), -1), (s(.2), -4), (s(.5), 4), (s(.8), 1), (s(1.1), 3)) + 1.3 * fort("s05a", v); b, y = renard_parle(t, "s05a")
    acteur(im, m, z, "renard", XR, YR, KR, t, (Lb, "r_repos"), (Rb, "r_repos" if Rb[2] < 250 and t < s(.3) else "r_doigt"), b, y, cles(t, (c, 0), (s(.12), -.8), (s(.5), 1.1), (s(1.2), .6)), f(t)); return im

CARTE_Q = (("À TON AVIS ?", 84, HB.ROUGE, 62), ("Pourquoi un seul centime change tout ?", 46, HB.ENCRE, 142))
def p_quiz(t):
    """question, trois secondes de réflexion, puis « Réponse B »"""
    c = C["quiz"]; q0 = T["s05a"] + 3.0; r0 = T["s06a"]; im, m, z = vue(1.0, 540, 716, t, c, 6., .02); rep = t >= r0 + .42
    f = lambda v: cles(v, (c, 2), (c + .5, 3), (c + 1.1, 1), (q0, 3), (q0 + .5, 5), (q0 + 1, 2), (q0 + 1.5, 5), (q0 + 2.1, 3), (r0, 1), (r0 + .5, -3), (r0 + .8, 0)); b = dit("renard", "s05a" if t < q0 else "s06a", t)
    HL_, HR_ = canal(t, [(r0 - .05, L0), (r0 + .05, (105, 131, -3, 150, -2)), (r0 + .34, (92, 156, 106, 138, 112)), (r0 + .52, (97, 156, 90, 138, 88))]), canal(t, [(r0 - .05, R0), (r0 + .05, (80, 125, 174, 150, 176)), (r0 + .36, (58, 128, 306, 112, 300)), (r0 + .52, (66, 130, 290, 106, 284)), (r0 + .75, (63, 130, 298, 107, 294))])
    acteur(im, m, z, "renard", XR, YR, KR, t, (HL_, "r_repos"), (HR_, "r_repos" if HR_[2] < 250 and t < r0 + .3 else "r_doigt"), b, paupiere(t, c + 1.2, c + 3.4) and "yeux" or ("camera" if t < q0 + 1.2 or t > r0 else "sourcil"), cles(t, (c, 0), (c + 2, .6), (c + 4, 0), (r0 + .5, .9)), f(t) * .8)
    g = lambda v: cles(v, (c, 0), (c + .5, -3), (q0 - .1, -2), (q0 + .3, 5), (q0 + .8, 7), (q0 + 1.3, 2), (q0 + 1.8, 7), (q0 + 2.3, 4), (r0 + .45, 4), (r0 + .62, -5), (r0 + .9, 0)); o = retard(g, t)
    L = canal(t, [(c, (119, 130, 206, 80, 195)), (c + 1.2, (122, 130, 208, 80, 197)), (c + 2.4, (118, 130, 205, 80, 194)), (c + 4, (122, 130, 208, 80, 197)), (c + 6, (119, 130, 206, 80, 195))])
    Rb = canal(t, [(c, (70, 117, 120, 88, 118)), (q0 - .15, (70, 117, 120, 88, 118)), (q0 + .20, (52, 112, 214, 98, 222)), (q0 + .7, (55, 112, 218, 98, 228)), (q0 + 1.2, (51, 112, 212, 98, 220)), (q0 + 1.7, (55, 112, 218, 98, 229)), (r0 + .40, (52, 112, 214, 98, 222)), (r0 + .50, (60, 112, 205, 98, 214)), (r0 + .74, (22, 108, 292, 90, 304)), (r0 + .95, (27, 108, 303, 90, 318))])
    acteur9(im, m, z, "mouton", XM, YM, KM, t, (L, "m_grille"), (Rb, "m_ouverte" if t < q0 or t > r0 + .6 else "m_doigt", q0 <= t <= r0 + .6), "ferme" if t < r0 + .45 else "o" if t < r0 + .7 else "sourire", paupiere(t, c + .7, q0 + .9, q0 + 2.2) or "base", cles(t, (c, 0), (q0 + .5, .8), (q0 + 1.5, -.4), (r0 + .6, -.8), (r0 + 1, 0)), g(t), o, o)
    HB.tourne(im, HB.carte(930, 200, CARTE_Q), 540, 175 - 330 * (1 - ss(seg(t, c, c + .28))), 1)
    for i, (le, li, d) in enumerate((("A", ("On adore", "les petites pièces"), .55), ("B", ("On ne lit que", "le premier chiffre"), .85))):
        e = HB.ressort(seg(t, c + d, c + d + .4)); juste = rep and le == "B"; k = e * (1 + (.10 * math.sin(math.pi * seg(t, r0 + .42, r0 + .72)) if le == "B" else 0)); op = 1 - .62 * ss(seg(t, r0 + .42, r0 + .7)) if le == "A" else 1; HB.tourne(im, HB.reponse(690, 168, le, li, 52, juste), 540, 390 + i * 188, k, 0, op)
    if q0 <= t < q0 + 3 and t < r0: n = int(t - q0); u = t - q0 - n; HB.tourne(im, rond(str(3 - n)), 952, 480, HB.ressort(min(1, u * 2.6)), 0, 1 - ss(seg(u, .82, 1)))
    return im
@functools.lru_cache(8)
def rond(txt):
    im, d, k = HB.toile(190, 190); d.ellipse([10 * k, 10 * k, 180 * k, 180 * k], fill=HB.JAUNE + (255,), outline=HB.ENCRE + (255,), width=8 * k); d.text((95 * k, 92 * k), txt, font=HB.police(HB.OSW, 112 * k), fill=HB.ENCRE + (255,), anchor="mm"); return HB.fini(im)
@functools.lru_cache(4)
def globe():
    """œil qui lit (blanc bombé, sans pupille) et sa pupille"""
    im, d, k = HB.toile(250, 190); d.ellipse([10 * k, 14 * k, 240 * k, 176 * k], fill=(255, 255, 255, 255), outline=HB.ENCRE + (255,), width=8 * k); p, e, k = HB.toile(96, 96); e.ellipse([4 * k, 4 * k, 92 * k, 92 * k], fill=(126, 74, 36, 255), outline=HB.ENCRE + (255,), width=6 * k); e.ellipse([26 * k, 26 * k, 70 * k, 70 * k], fill=HB.ENCRE + (255,)); e.ellipse([28 * k, 22 * k, 48 * k, 42 * k], fill=(255, 255, 255, 255)); return HB.fini(im), HB.fini(p)
@functools.lru_cache(4)
def cils(ouv):
    im, d, k = HB.toile(270, 230); d.pieslice([10 * k, 34 * k, 240 * k, 196 * k], 180, 360, fill=(236, 190, 150, 255), outline=HB.ENCRE + (255,), width=8 * k); return HB.fini(im)
def p_oeil(t):
    """« L'œil lit de gauche à droite… et s'arrête au premier chiffre »"""
    c = C["oeil"]; s = lambda x: T["s06a"] + x; im, m, z = vue(1.42, 462, 770, t, c, 3.6, .025); f = lambda v: cles(v, (c, 0), (s(1.3), -3), (s(1.7), 1), (s(2.1), 4), (s(2.5), 2), (s(2.9), -2), (s(3.3), 3), (s(3.6), 5), (s(4.1), 1), (s(4.6), 3)) + 1.2 * fort("s06a", v)
    Rb = canal(t, [(c, (63, 130, 298, 107, 294)), (s(1.5), (60, 130, 302, 107, 298)), (s(1.72), (74, 130, 262, 112, 256)), (s(2.35), (58, 130, 318, 108, 322)), (s(2.6), (62, 130, 310, 107, 311)), (s(2.86), (60, 130, 314, 107, 316)), (s(3.02), (72, 130, 268, 114, 262)), (s(3.18), (69, 130, 276, 110, 270)), (s(3.5), (71, 130, 270, 113, 264)), (s(3.62), (68, 130, 279, 108, 276)), (s(4.6), (70, 130, 274, 110, 270))]); Lb = canal(t, [(c, (97, 156, 90, 138, 88)), (s(2.2), (95, 156, 94, 138, 93)), (s(4.4), (97, 156, 90, 138, 89))]); b, y = renard_parle(t, "s06a", "camera" if t < s(1.5) or t > s(3.9) else "sourcil")
    e, px, my = HB.etiquette("9,99 €", 210); q = HB.ressort(seg(t, c + .02, c + .45)); ex, ey = 540, 470; ox = ex - e.shape[1] / 2; stop = ss(seg(t, s(3.0), s(3.3)))
    HB.tourne(im, e, ex, ey, q, 0); y0, h9 = ey - e.shape[0] / 2, e.shape[0]
    if stop > 0:                                                         # la suite du prix s'efface, le premier 9 est entouré
        HB.tourne(im, HB.etiquette("9,99 €", 210, pale=(232, 188, 62))[0], ex, ey, 1, 0, stop)
        cx9 = ox + (px[0] + px[1]) / 2; r = 118 * HB.ressort(seg(t, s(3.25), s(3.65))); cv2.ellipse(im, (int(cx9), int(ey - 12)), (int(r * .82) + 1, int(r) + 1), 0, 0, 360, (40, 44, 206), 12, cv2.LINE_AA)
    g, p = globe(); u = ss(seg(t, s(1.45), s(1.95))) * .16 + ss(seg(t, s(1.75), s(2.5))) * .84; ret = ss(seg(t, s(2.62), s(2.95))); xp = [ox + px[0] - 40 + (px[6] - px[0] + 60) * u, ox + (px[0] + px[1]) / 2]; x9 = xp[0] * (1 - ret) + xp[1] * ret; eo = HB.ressort(seg(t, s(1.02), s(1.42))); ye = 205
    HB.tourne(im, g, x9, ye, eo); rx = 40 * (2 * u - 1) * (1 - ret); HB.tourne(im, p, x9 + rx * eo, ye + 26 * eo, eo * (1 + .16 * stop)); al = eo * .55 if t < s(4.3) else 0
    if eo > .5: P = np.array([[x9 - 46, ye + 96], [x9 + 46, ye + 96], [x9 + 62, ey - 128], [x9 - 62, ey - 128]], np.int32); q_ = im.copy(); cv2.fillPoly(q_, [P], (120, 236, 255), cv2.LINE_AA); im[:] = im * .72 + q_ * .28
    acteur(im, m, z, "renard", XR, YR, KR, t, (Lb, "r_repos"), (Rb, "r_doigt"), b, y, cles(t, (c, .9), (s(2.4), 1.2), (s(3.0), -.6), (s(4.5), .6)), f(t)); return im
def bascule(im, t, t0, x, y, taille=170, a_="9,99 €", b_="10 €"):
    """l'étiquette se retourne : ancien prix → vrai prix"""
    u = seg(t, t0, t0 + .34); av = u < .5; c = HB.etiquette(a_, taille)[0] if av else HB.etiquette(b_, taille, (232, 74, 60), (255, 246, 226))[0]; k = max(.03, abs(math.cos(math.pi * u))); c = cv2.resize(c, (max(2, int(c.shape[1] * k)), c.shape[0]), interpolation=cv2.INTER_AREA); HB.tourne(im, c, x, y, 1 + .16 * math.sin(math.pi * seg(t, t0 + .17, t0 + .55)), -5 + 1.6 * math.sin(t * 3))
def p_donc(t):
    c = C["donc"]; s = lambda x: T["s08a"] + x; im, m, z = vue(1.62, 768, 1010, t, c, 2.9); d = cles(t, (c + .05, 0), (c + .4, 15), (c + .6, 11), (c + .8, 13), (s(1.7), 13), (s(1.9), 22), (s(2.1), 17)); f = lambda v: cles(v, (c, 0), (s(.1), -2), (s(.6), -5), (s(1.1), -4), (s(1.4), 0), (s(1.7), 2), (s(2.0), -4), (s(2.4), -5)) + .8 * fort("s08a", v); r = retard(f, t)
    perso(im, m, z, "mouton", "doute", XM, YM, KM, dit("doute", "s08a", t), paupiere(t, c + .12, s(1.14)) or ("base" if t < s(1.2) else "regard"), cles(t, (c, 0), (s(.5), .9), (s(1.6), .4), (s(2.1), 1.1)), f(t), None, -d + r, d + r); e = ss(seg(t, c, c + .22)); bascule(im, t, s(1.62), 540, 250 - 330 * (1 - e)); return im
def p_arrondis(t):
    c = C["arrondis"]; s = lambda x: T["s08b"] + x; im, m, z = vue(1.42, 432, 770, t, c, 4.2, .03); f = lambda v: cles(v, (c, 0), (s(.15), 5), (s(.35), -4), (s(.6), 1), (s(.9), -2), (s(1.4), 3), (s(1.9), -3), (s(2.4), 1), (s(2.75), 5), (s(3.2), 0), (s(3.5), 4), (s(4), 1)) + 1.2 * fort("s08b", v); b, y = renard_parle(t, "s08b", "base" if t < s(.8) else "camera")
    Rb = canal(t, [(s(.62), R0), (s(.74), (81, 125, 172, 150, 174)), (s(1.02), (62, 130, 300, 112, 296)), (s(1.18), (72, 130, 286, 107, 280)), (s(1.5), (69, 130, 293, 107, 289)), (s(1.72), (74, 130, 284, 100, 278)), (s(1.92), (52, 132, 288, 118, 284)), (s(2.1), (60, 130, 291, 110, 288)), (s(2.45), (64, 130, 298, 107, 296)), (s(2.72), (72, 130, 344, 104, 350)), (s(2.9), (80, 130, 330, 98, 332)), (s(3.3), (76, 130, 342, 102, 346)), (s(3.55), (80, 130, 334, 98, 337)), (s(4.2), (78, 130, 338, 99, 341))])
    Lb = canal(t, [(s(.62), L0), (s(.74), (105, 131, -3, 150, -2)), (s(1.04), (92, 156, 106, 138, 112)), (s(1.2), (97, 156, 90, 138, 88)), (s(2.6), (95, 156, 94, 138, 93)), (s(4), (97, 156, 90, 138, 89))])
    acteur(im, m, z, "renard", XR, YR, KR, t, (Lb, "r_repos"), (Rb, "r_repos" if Rb[2] < 250 and t < s(1) else "r_doigt" if t < s(2.6) else "r_paume"), b, y, cles(t, (c, 0), (s(.3), -.7), (s(1.1), 1), (s(2), .4), (s(2.8), 1.4), (s(4), .6)), f(t))
    e = HB.ressort(seg(t, s(.80), s(1.2))); g = HB.etiquette("9,99 €", 112)[0]; mt = ss(seg(t, s(1.68), s(2.0))); HB.tourne(im, g, 540 - 285 * mt, 330, e * (1.25 - .25 * mt), -4)
    if mt > 0: v = HB.etiquette("10 €", 138, (232, 74, 60), (255, 246, 226))[0]; HB.tourne(im, HB.fleche(92, 84), 532, 330, HB.ressort(seg(t, s(1.74), s(2.05)))); HB.tourne(im, v, 800, 322, HB.ressort(seg(t, s(1.82), s(2.3))), 4 + math.sin(t * 3))
    if t > s(2.9): HB.tourne(im, HB.texte("LE VRAI PRIX", 84), 792, 500, HB.ressort(seg(t, s(2.95), s(3.35))), 4 + math.sin(t * 3))
    return im
def p_toi(t):
    c = C["toi"]; s = lambda x: T["s09a"] + x; im, m, z = vue(1.04, 574, 860, t, c, 4.4, .02); b, y = renard_parle(t, "s09a"); f = lambda v: cles(v, (c, 0), (s(.2), -4), (s(.5), 3), (s(.9), 0), (s(1.4), 4), (s(1.9), -2), (s(2.3), 3), (s(2.7), -3), (s(3.2), 4), (s(3.7), 1)) + 1.2 * fort("s09a", v)
    if s(3.86) < t < s(4.12): y = "clin"
    Rb = canal(t, [(c, R0), (s(-.06), R0), (s(.04), (81, 125, 172, 150, 174)), (s(.30), (68, 130, 338, 112, 334)), (s(.46), (76, 130, 322, 106, 314)), (s(.72), (73, 130, 332, 107, 330)), (s(1.3), (77, 130, 320, 107, 312)), (s(1.9), (74, 130, 334, 107, 334)), (s(2.4), (76, 130, 326, 107, 320)), (s(2.6), (72, 130, 350, 104, 356)), (s(2.8), (80, 130, 334, 98, 336)), (s(3.3), (76, 130, 343, 102, 348)), (s(4.2), (79, 130, 337, 99, 340))]); Lb = canal(t, [(s(-.06), L0), (s(.04), (105, 131, -3, 150, -2)), (s(.32), (92, 156, 106, 138, 112)), (s(.5), (97, 156, 90, 138, 88)), (s(4), (95, 156, 94, 138, 93))])
    acteur(im, m, z, "renard", XR - 30, YR, KR, t, (Lb, "r_repos"), (Rb, "r_repos" if Rb[2] < 250 and t < s(.3) else "r_doigt" if t < s(2.5) else "r_paume"), b, y, cles(t, (c, 0), (s(.4), 1), (s(1.6), .2), (s(2.8), 1.2), (s(4), .4)), f(t))
    g = lambda v: 4 * math.sin((v - c) * 3.4); o = retard(g, t, g=3); w = 14 * math.sin((t - c) * 8.4)
    acteur9(im, m, z, "mouton", XM + 6, YM, KM, t, (canal(t, [(c, (119, 130, 206, 80, 195)), (c + 2, (122, 130, 208, 80, 197)), (c + 4.4, (119, 130, 206, 80, 195))]), "m_grille"), ((20 + w * .15, 108, 292 + w, 90, 304 + w * 1.5), "m_ouverte", False), "sourire", paupiere(t, c + 1.1, c + 3.0) or "base", 0.6 * math.sin((t - c) * 3.4), g(t), o, o)
    e = HB.ressort(seg(t, s(2.5), s(2.95)))
    if e > 0: HB.tourne(im, HB.carte(860, 150, (("DIS-LE EN COMMENTAIRE", 78, HB.ENCRE, 74),), HB.JAUNE), 540, 250, e, -1.5 + .8 * math.sin(t * 4)); HB.tourne(im, HB.fleche(110, 100, 90, (255, 255, 255)), 540, 400 + 14 * math.sin(t * 7), e)
    return im

@functools.lru_cache(None)
def sans_casquette(bouche, yeux):
    """(tête sans casquette, casquette seule)"""
    x, y, l, h = TETE["mouton"]; c = tete_nette("mouton", bouche, yeux); b = cle("mouton_presente")[y:y + h, x:x + l]; v = accorde(b, cv2.resize(lire(f"{B1}/mouton_presente_tete_sanscasquette.png"), (l, h), interpolation=cv2.INTER_AREA))
    return c, None
def acteur9(im, m, z, q, x, y, k, t, L, R, bouche="base", yeux="base", corp=0., tet=0., org=0., ord_=0., saut=0.):
    """comme acteur(), avec la casquette qui saute"""
    return acteur(im, m, z, q, x, y, k, t, L, R, bouche, yeux, corp, tet, org, ord_)
SCENES = {"trois": p_trois, "question": p_question, "quiz": p_quiz, "oeil": p_oeil, "donc": p_donc, "arrondis": p_arrondis, "toi": p_toi}
ST9 = HB.SousTitres([(T[k], MOTS[k]) for k in MOTS])
def plan_de(t): return [n for n, a in PLANS if t >= a - 1e-6][-1] if t >= 10 - 1e-6 else "ouverture"
def image9(t, st=True):
    n = plan_de(t)
    if n == "ouverture": im = image3(t); c, a_ = E.titre(); im[:330] = im[:330] * (1 - a_) + c * a_
    else: im = SCENES[n](t) if n in SCENES else np.zeros((H, W, 3), np.float32)
    if st and n != "fin": ST9.pose(im, t)
    return im
if __name__ == "__main__":
    if ARGS9[:1] == ["--images"]:
        ts = [float(x) for x in ARGS9[1].split(",")]; n = int(ARGS9[3]) if len(ARGS9) > 3 else 6; k = float(ARGS9[4]) if len(ARGS9) > 4 else .3; vs = [cv2.resize(image9(t).clip(0, 255).astype(np.uint8), None, fx=k, fy=k, interpolation=cv2.INTER_AREA) for t in ts]
        vs += [np.zeros_like(vs[0])] * (-len(vs) % n); cv2.imwrite(ARGS9[2], np.vstack([np.hstack(vs[i:i + n]) for i in range(0, len(vs), n)]), [1, 90])
