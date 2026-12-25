"""Épisode 41 « L'appli de rencontre » : la marieuse payée au rendez-vous. usage : python ep41.py --images t1,t2,… sortie.jpg [colonnes] [échelle]
Mise en scène : le mouton rêveur est debout à gauche, tourné vers la droite ; le renard, à droite, a un pied sur le pouf ; ensuite le mouton s'assoit par terre et le renard dans le fauteuil."""
import sys; ARGS = sys.argv[1:]
from moteur import *
from PIL import Image, ImageDraw
import moteur as MO, accessoires as X, ep41_rig
from ep34_formes import etape
charge("rencontre", [("s01a", .30), ("s01b", .20), ("s02a", .24), ("s02b", .22), ("s03a", 1.10), ("s04a", .45), ("s05a", .40), ("s06a", .30), ("s07a", .45), ("s08a", .85), ("s08b", .25), ("s09a", .50), ("s10a", 3.12), ("s11a", 1.15),
                     ("s12a", .35), ("s13a", .55), ("s13b", .45), ("s14a", .45), ("s15a", .85), ("s15b", .22), ("s16a", .35), ("s16b", .22), ("s17a", .30), ("s17b", .30), ("s17c", .22), ("s18a", .45), ("fin", .80)], "L’APPLI DE RENCONTRE", "300 profils… et toujours personne")
telephone_de("rencontre"); EP.update(num=41, nom="EP41_L_appli_de_rencontre", titre_fin=T["s02a"] - .30); r = HB.ressort; TOUR = lambda t, k=1., v=4.: k * math.sin(t * v)
def pop(im, c, t, t0, x, y, deg=0., k=1., d=.4, op=1.): HB.tourne(im, c, x, y, k * r(seg(t, t0, t0 + d)), deg, op) if t > t0 else None
XM_, XR_, XF = 300, 760, 770
CADRES.update({"reveur": (1.55, 330, 930), "reveur_serre": (1.80, 330, 850), "r_pas": (1.56, 740, 890), "r_pas_serre": (1.86, 750, 830), "sol": (1.62, 320, 1230), "r_assis": (1.70, 740, 900), "quiz": (1.04, 540, 850), "deux": (1.04, 540, 850)})
def m_reveur(im, m, z, t, c, droite, gauche=None, **o): mouton(im, m, z, t, c, droite, gauche, corps="reveur", sens=-1, x=XM_, **o)
def m_sol(im, m, z, t, c, droite, gauche=None, **o): mouton(im, m, z, t, c, droite, gauche or [(c, "genou")], corps="tailleur", sens=-1, x=XM_, y=1668, **o)
def r_pas(im, m, z, t, c, seq, gauche=None, **o): meuble(im, m, z, "pouf", XR_ + 360 - ep41_rig.XPAS); renard(im, m, z, t, c, seq, corps="pas", sens=-1, x=XR_, gauche=gauche or [(c, "hanche")], **o)
def r_assis(im, m, z, t, c, seq, gauche=None, **o): meuble(im, m, z, "fauteuil", XF); renard(im, m, z, t, c, seq, x=XF, y=SIEGE["fauteuil"], corps="assis", sens=-1, gauche=gauche or [(c, "genou")], **o)
def defile(im, t, t0, t1, y=230, v=2.6, l=230):
    """les profils défilent d'un geste, de droite à gauche"""
    if t0 < t < t1:
        e = ss(seg(t, t0, t0 + .3)) * (1 - ss(seg(t, t1 - .2, t1))); u = (t - t0) * v; n = int(u)
        for i in range(n - 2, n + 5): HB.tourne(im, X.profil(i % 10, l), 300 + (i - u) * (l + 34) + 200, y - 380 * (1 - e), 1, 2 * math.sin(i * 2.1))

# --------------------------------------------------------------- salon : trois cents profils
def p_amour(t):
    """« Cette fois, je vais trouver l'amour ! J'ai déjà regardé trois cents profils aujourd'hui ! »"""
    c = C["amour"]; q = "s01a"; im, m, z = salon(t, c, C["crois"] - c, "reveur"); am = mot(q, "amour") - .3 if any("amour" in w for w, *_ in MOTS[q]) else T[q] + 1.; p_ = mot(q, "trois") - .2; m_reveur(im, m, z, t, c, [(c, "coeur"), (p_, "ouvre")], [(c, "tel_haut")], k=q, muet="sourire", amp=1.25, g=10)
    for i in range(6):
        u = (t - am - .28 * i) / 1.6
        if 0 < u < 1: HB.tourne(im, X.coeur(84 + 18 * (i % 3)), 800 + 40 * math.sin(3 * u + i) + 45 * (i % 3), 800 - 430 * u, r(min(1, u * 5)), 10 * math.sin(t * 3 + i), 1 - ss(seg(u, .7, 1)))
    return im
def p_crois(t):
    c = C["crois"]; q = "s01b"; im, m, z = salon(t, c, C["ecrit"] - c, "r_pas_serre"); r_pas(im, m, z, t, c, [(c, "menton"), (mot(q, "veut") - .3, "paume")], k=q, yeux=lambda v: "sourcil" if v < T[q] + .9 else "camera"); return im
def p_ecrit(t):
    c = C["ecrit"]; q = "s02a"; im, m, z = salon(t, c, C["trouves"] - c, "reveur_serre"); e_ = mot(q, "écrit") - .2; m_reveur(im, m, z, t, c, [(c, "haut"), (e_, "montre"), (mot(q, "rencontres") - .4, "coeur")], [(c, "tel_haut")], k=q, muet="sourire", amp=1.2, g=11); return im
def p_trouves(t):
    """« Et si tu trouves quelqu'un, tu fais quoi de l'appli ? »"""
    c = C["trouves"]; q = "s02b"; im, m, z = salon(t, c, C["allons"] - c, "r_pas"); f_ = mot(q, "fais") - .3; r_pas(im, m, z, t, c, [(c, "doigt"), (f_, "ouvre")], k=q, yeux=lambda v: "sourcil" if v > f_ else "camera", g=12); return im
def p_allons(t): c = C["allons"]; q = "s02b"; return entre(t, c + .72, PLAN2, c + .30, lambda: HB.film(p_marieuse(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kR=q, inverse=True))
def p_quoi(t): c = C["quoi"]; return sort(t, c, lambda: HB.film(p_garde(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kM="s08a", inverse=True, g=42))
def p_pourquoi(t): c = C["pourquoi"]; q = "s08a"; im, m, z = salon(t, c, C["marie"] - c, "sol"); m_sol(im, m, z, t, c, [(c, "ouvre"), (T[q] + 1.4, "joue")], k=q, muet="ferme", amp=1.2, g=13, oreilles_=6); return im
def p_marie(t):
    """« Parce qu'un homme marié ne donne plus de sou. »"""
    c = C["marie"]; q = "s08b"; im, m, z = salon(t, c, C["quiz"] - c, "r_assis"); p_ = mot(q, "plus") - .3; r_assis(im, m, z, t, c, [(c, "accoudoir"), (T[q], "paume"), (p_, "ouvre")], k=q, g=14, yeux=lambda v: "sourcil" if v > p_ else "camera"); pop(im, X.piece(190, "1", False), t, mot(q, "marié") - .2, 330, 330, TOUR(t, 6)); X.croix(im, 330, 330, 110, ss(seg(t, p_, p_ + .4)), ep=24) if t > p_ else None; return im
def p_quiz(t):
    c = C["quiz"]
    def persos(im, m, z, t, c, q0, r0, kR):
        m_sol(im, m, z, t, c, [(c, "genou"), (q0, "joue"), (r0 + .5, "haut")], [(c, "genou"), (r0 + .5, "ouvre")], muet="ferme" if t < r0 + .45 else "o", g=4, fin=r0 + 3, base=2 if q0 < t < r0 else 0)
        r_assis(im, m, z, t, c, [(c, "doigt"), (T["s09a"] + .02, "paume"), (q0 + .1, "menton"), (r0 - .05, "haut")], k=kR, yeux=lambda v: "camera" if v < q0 + 1.2 or v > r0 else "sourcil", amp=.8, g=3, fin=r0 + 3)
    return quiz(t, c, "s09a", "s10a", "Quand l’appli gagne-t-elle le plus d’argent ?", ("Quand tu", "trouves"), ("Quand tu", "cherches"), None, persos=persos)
def p_cherches(t):
    c = C["cherches"]; q = "s10a"; im, m, z = salon(t, c, C["entree2"] - c, "r_assis"); b_ = mot(q, "Pas") - .1; r_assis(im, m, z, t, c, [(c, "paume"), (b_, "haut")], k=q, g=15, yeux="camera"); pop(im, HB.carte(900, 130, (("QUAND TU CHERCHES", 88, (255, 255, 255), 64),), (46, 125, 80)), t, mot(q, "cherches") - .4, 540, 170, -1 + TOUR(t, .6)); pop(im, HB.carte(900, 130, (("QUAND TU TROUVES", 88, (255, 255, 255), 64),), HB.ROUGE), t, b_, 540, 330, 1 + TOUR(t + 1, .6)); X.croix(im, 540, 330, 110, ss(seg(t, b_ + .4, b_ + .75)), (24, 18, 20), 24) if t > b_ + .4 else None; return im
def p_entree2(t): c = C["entree2"]; return entre(t, c + .14, PARC2, c - .12, lambda: HB.film(p_banc(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, inverse=True, g=44))

# --------------------------------------------------------------- salon : que faire ?
def p_sortie2(t): c = C["sortie2"]; return sort(t, c, lambda: HB.film(p_epuises(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kM="s15a", inverse=True, g=46))
def p_si(t):
    """« Si, beaucoup de gens trouvent. Mais c'est toi qui dois décider quand t'arrêter. »"""
    c = C["si"]; q = "s15b"; im, m, z = salon(t, c, C["accord"] - c, "r_pas"); a_ = mot(q, "décider") - .4; r_pas(im, m, z, t, c, [(c, "ouvre"), (mot(q, "Mais") - .1, "doigt"), (a_, "haut")], k=q, g=17); pop(im, HB.carte(960, 150, (("C’EST TOI QUI DÉCIDES", 92, HB.ENCRE, 76),), HB.JAUNE), t, a_, 540, 220, -1.5 + TOUR(t, .8)); return im
def p_accord(t): c = C["accord"]; q = "s16a"; im, m, z = salon(t, c, C["dix"] - c, "reveur"); m_reveur(im, m, z, t, c, [(c, "haut"), (mot(q, "Comment") - .2, "ouvre")], [(c, "tel_bas")], k=q, muet="sourire", g=18, amp=1.2); return im
def p_dix(t):
    """« Dix minutes par jour, pas plus. Et peu de conversations à la fois. »"""
    c = C["dix"]; q = "s16b"; im, m, z = salon(t, c, C["cafe"] - c, "r_pas"); b_ = mot(q, "conversations") - .4; r_pas(im, m, z, t, c, [(c, "haut"), (b_, "paume")], k=q, g=19); pop(im, X.chrono("10\nMIN", 330), t, T[q], 260, 330, -5 + TOUR(t, 2)); [pop(im, X.bulle(s, 80, 1 - 2 * i), t, b_ + .2 * i, 700 + 60 * i, 170 + 170 * i, (-2, 2)[i] + TOUR(t + i)) for i, s in enumerate(("Coucou !", "Ça va ?"))]; return im
def p_cafe(t):
    """« Si quelqu'un te plaît, propose vite un café, dans un lieu public. »"""
    c = C["cafe"]; q = "s17a"; im, m, z = salon(t, c, C["personne"] - c, "r_pas"); a_ = mot(q, "café") - .4; b_ = mot(q, "public") - .5; r_pas(im, m, z, t, c, [(c, "bas"), (a_, "paume"), (b_, "ouvre")], k=q, g=20); pop(im, etape(0, "Propose vite un café", "oui"), t, a_, 540, 180, 0, 1, .36); pop(im, etape(1, "Dans un lieu public", "oui"), t, b_, 540, 330, 0, 1, .36); return im
def p_personne(t): c = C["personne"]; q = "s17b"; im, m, z = salon(t, c, C["ferme"] - c, "sol"); m_sol(im, m, z, t, c, [(c, "joue"), (T[q] + .3, "ouvre")], [(c, "tel_bas")], k=q, muet="ferme", g=21, oreilles_=10); return im
def p_ferme(t):
    c = C["ferme"]; q = "s17c"; im, m, z = salon(t, c, C["toi"] - c, "r_pas"); a_ = mot(q, "là") - .1; r_pas(im, m, z, t, c, [(c, "doigt"), (a_, "ouvre"), (mot(q, "aimes") - .5, "moi")], k=q, g=22, yeux=lambda v: "camera"); pop(im, etape(0, "Ferme l’appli", "oui"), t, T[q], 540, 180, 0, 1, .36); pop(im, etape(1, "Va là où l’on fait ce que tu aimes", "oui"), t, a_, 540, 330, 0, 1, .36); return im
def p_toi(t):
    def persos(im, m, z, t, c, t2):
        k = "s18a"; m_reveur(im, m, z, t, c, [(c, "haut")] + [(c + .5 + .42 * i, ("ouvre", "haut")[i % 2]) for i in range(int((fin_de(k) + .4 - c - .5) / .42))], [(c, "hanche")], muet="sourire", g=8, amp=1.3)
        r_pas(im, m, z, t, c, [(c, "menton"), (T[k] - .02, "moi"), (t2 - .02, "ouvre")], k=k, clin=(fin_de(k) - .02, fin_de(k) + .26), g=6)
    return commentaire(t, C["toi"], "s18a", persos=persos)

# --------------------------------------------------------------- la fable : la marieuse et l'horloger
BOUDOIR = lambda z, cx, cy, t, c, d, zoom=.03: vue_nb(decor_nb("nb_decor_marieuse"), z, cx, cy, t, c, d, zoom)
PARC = lambda z, cx, cy, t, c, d, zoom=.03: vue_nb(decor_nb("nb_decor_parc"), z, cx, cy, t, c, d, zoom)
def marie(im, m, z, t, c, gauche=None, droite=None, x=300, y=1705, e=.94, **o): return ep41_rig.jeu(im, m, z, "marieuse", t, c, gauche, droite, x=x, y=y, e=e, **o)
def horlo(im, m, z, t, c, gauche=None, droite=None, x=800, y=1705, e=.96, **o): return ep41_rig.jeu(im, m, z, "horloger", t, c, gauche, droite, x=x, y=y, e=e, **o)
@functools.lru_cache(8)
def objet_nb(nom, h, e=0): c = X.reduit(net(nom), h); return X.contour(c, e) if e else c
def p_marieuse(t):
    """« une marieuse présente les gens du village. On lui donne un sou par rendez-vous. »"""
    c = C["marieuse"]; q = "s03a"; so = mot(q, "sou") - .4; im, m, z = BOUDOIR(1.04, 545, 950, t, PLAN2, 6.); marie(im, m, z, t, c, [(c, "ouvre"), (so, "bas")], [(c, "haut"), (so, "tend")], x=420, g=21, amp=1.2)
    for i in range(4):
        u = seg(t, so + .35 * i, so + .7 + .35 * i)
        if 0 < u < 1: HB.tourne(im, X.piece(110), *m(1080 - 390 * u, 760 + 460 * u - 260 * math.sin(math.pi * u)), z, 260 * u)
    pop(im, HB.texte("1 SOU", 200, (250, 250, 250), 15), t, so + .1, 540, 215, -3 + TOUR(t)); pop(im, HB.texte("PAR RENDEZ-VOUS", 112, (250, 250, 250), 11), t, mot(q, "rendez") - .2, 540, 395, -2 + TOUR(t)); return im
def p_horloger(t):
    """« un horloger lui demande de l'aide. Il cherche une femme qui aime la musique. »"""
    c = C["horloger"]; q = "s04a"; mu = mot(q, "musique") - .4; im, m, z = BOUDOIR(1.04, 545, 950, t, c, C["connaissez"] - c); marie(im, m, z, t, c, [(c, "bas")], [(c, "hanche")], x=290, g=22, muet="ferme"); horlo(im, m, z, t, c, [(c, "ouvre"), (mu, "leve")], [(c, "bas")], g=23, muet=lambda v: ("base", "mi")[int(v * 5) % 2])
    for i in range(5):
        u = (t - mu - .42 * i) / 1.7
        if 0 < u < 1: HB.tourne(im, X.note_musique(130, double=i % 2 == 1), 470 + 120 * (i % 2) + 40 * math.sin(5 * u + i), 760 - 420 * u, r(min(1, u * 5)), 12 * math.sin(t * 4 + i), 1 - ss(seg(u, .7, 1)))
    return im
def p_connaissez(t): c = C["connaissez"]; q = "s05a"; im, m, z = BOUDOIR(1.42, 720, 850, t, c, C["cent"] - c, .04); horlo(im, m, z, t, c, [(c, "ouvre"), (T[q] + 1.1, "leve")], [(c, "haut")], k=q, amp=1.2, g=25); return im
def p_cent(t):
    """« Quelqu'un ? J'en ai cent ! Revenez demain, on commence par la première ! »"""
    c = C["cent"]; q = "s06a"; ce = mot(q, "cent") - .2; re = mot(q, "Revenez") - .1; im, m, z = BOUDOIR(1.40, 380, 860, t, c, C["garde"] - c, .04); marie(im, m, z, t, c, [(c, "ouvre"), (re, "hanche")], [(c, "haut"), (ce, "ouvre"), (re, "doigt")], k=q, amp=1.4, g=27); pop(im, HB.texte("100 !", 230, (250, 250, 250), 16), t, ce, 760, 330, -4 + TOUR(t, 1.6)); return im
def p_garde(t):
    """« elle a déjà trouvé la bonne : la violoniste. Mais elle la garde pour la fin. »"""
    c = C["garde"]; q = "s07a"; vi = mot(q, "violoniste") - .5; fi = mot(q, "Mais") - .1; im, m, z = BOUDOIR(1.04, 545, 950, t, c, C["quoi"] + .9 - c); marie(im, m, z, t, c, [(c, "bas"), (fi, "hanche")], [(c, "tend"), (fi, "doigt")], x=280, g=28, muet="base")
    e = r(seg(t, c + .1, c + .5)); HB.tourne(im, page(vi < t, ss(seg(t, fi + .3, fi + .9))), 720, 640, e, 2 + TOUR(t, .8)); return im
@functools.lru_cache(64)
def page_(trouve, v, l=600):
    """page du carnet : la violoniste, d'abord n° 1 puis n° 100"""
    h = int(l * 1.12); im, d, k = HB.toile(l + 20, h + 20); d.rounded_rectangle([10 * k, 10 * k, (l + 10) * k, (h + 10) * k], 16 * k, fill=(247, 247, 245, 255), outline=X.I, width=7 * k); X._txt(d, k, l / 2 + 10, 74, "POUR L’HORLOGER", 62, (90, 90, 90)); n = int(round(1 + 99 * v / 20)) if trouve else 0
    c = HB.fini(im); return c
def page(trouve, e):
    c = page_(trouve, 0).copy(); l = 600
    if trouve: X.colle(c, ep41_rig.portrait("violoniste", 330), 310, 330); n = max(1, int(round(100 * e))); X.colle(c, HB.texte(f"N° {n}", 118, (30, 30, 30), 0), 310, 590)
    return c
def parc_assis(im, m, z, t, c, g_, d_, x=300, e=.90, **o): HB.tourne(im, ep41_rig.banc(), *m(x - 60, 1475), z, 0); return ep41_rig.jeu(im, m, z, "horlogerbanc", t, c, g_, d_, x=x + 20, y=1735, e=e, sens=-1, **o)
def p_banc(t):
    """« Au soixantième rendez-vous, l'horloger est épuisé. »"""
    c = C["banc"]; q = "s11a"; ep = mot(q, "épuisé") - .5; im, m, z = PARC(1.04 + .16 * ss(seg(t, ep, ep + .5)), 545, 950, t, PARC2, 6.); horlo(im, m, z, t, c, [(c, "bas"), (ep, "ouvre"), (ep + .75, "bas")], [(c, "bas"), (ep, "ouvre"), (ep + .75, "hanche")], x=560, sens=-1, g=31, muet=lambda v: "o" if ep - .1 < v < ep + 1. else "ferme", yeux=lambda v: "yeux" if v > ep + .1 else "base", base=9 if t > ep else 0)
    pop(im, HB.texte("RENDEZ-VOUS N° 60", 112, (250, 250, 250), 12), t, T[q], 540, 330, -2 + TOUR(t)); pop(im, X.bulle("PFFF…", 96, -1), t, ep + .15, 800, 560, 3 + TOUR(t)); return im
def p_assis(t): c = C["assis"]; im, m, z = PARC(1.36, 420, 930, t, c, C["violon"] - c, .05); parc_assis(im, m, z, t, c, [(c, "bas")], [(c, "bas")], x=400, muet="ferme", base=5, g=32); return im
def p_violon(t):
    """« À côté de lui, quelqu'un joue du violon. »"""
    c = C["violon"]; im, m, z = PARC(1.01, 542, 960, t, c, C["depuis"] - c, .04); parc_assis(im, m, z, t, c, [(c, "bas"), (c + 1., "recoit")], [(c, "bas")], muet="ferme" if t < c + .7 else "base", g=32); ep41_rig.violoniste(im, m, z, t, 806, 1690, .87, ferme=True); notes(im, t, c + .25, 640, 690); return im
def notes(im, t, t0, x, y):
    for i in range(9):
        u = (t - t0 - .4 * i) / 1.6
        if 0 < u < 1: HB.tourne(im, X.note_musique(116, double=i % 2 == 1), x - 260 * u + 50 * math.sin(6 * u + i), y - 380 * u, r(min(1, u * 5)), 12 * math.sin(t * 4 + i), 1 - ss(seg(u, .7, 1)))
def p_depuis(t):
    """« Oh… vous jouez depuis longtemps ? »"""
    c = C["depuis"]; q = "s12a"; im, m, z = PARC(1.04, 542, 960, t, c, C["telephone"] - c, .06); parc_assis(im, m, z, t, c, [(c, "recoit"), (fin_de(q) - .1, "bas")], [(c, "bas")], k=q, amp=1.3, g=34); ep41_rig.violoniste(im, m, z, t, 806, 1690, .87, vif=.8)
    for i in range(6):
        u = (t - T[q] - .3 * i) / 1.5
        if 0 < u < 1: HB.tourne(im, X.coeur(96, nb=True), 560 + 70 * math.sin(4 * u + i), 640 - 380 * u, r(min(1, u * 5)), 8 * math.sin(t * 3 + i), 1 - ss(seg(u, .7, 1)))
    return im

# --------------------------------------------------------------- aujourd'hui
def p_telephone(t):
    """« le carnet de la marieuse tient dans un téléphone. »"""
    c = C["telephone"]; q = "s13a"; im = rayons(t, 16, 214, 166); te = mot(q, "téléphone") - .5; ph, b = X.telephone(520, nb=True); e = r(seg(t, c + .05, c + .5)); HB.tourne(im, ph, 540, 850, e, TOUR(t, 1.2)); u = (t - te) * 1.9
    if t > te:
        n = int(u); f_ = u - n; s = ss(min(1, f_ * 1.6)); HB.tourne(im, X.profil((n + 1) % 10, 380, True), 540, 850, 1, 0); HB.tourne(im, X.profil(n % 10, 380, True), 540 - 620 * s, 850 + 60 * s, 1, 18 * s, 1 - ss(seg(s, .75, 1)))
    else: HB.tourne(im, HB.carte(360, 430, (("100", 150, HB.ENCRE, 150), ("NOMS", 84, HB.ENCRE, 300)), (246, 246, 246)), 540, 850, e, 0)
    return im
def p_minutes(t):
    c = C["minutes"]; q = "s13b"; im = rayons(t, 16, 220, 172); n = mot(q, "51") - .3; pop(im, HB.carte(960, 220, (("SONDAGE AMÉRICAIN", 90, HB.ENCRE, 72), ("Forbes Health, 2024", 60, (90, 90, 90), 164)), (248, 248, 248)), t, c + .05, 540, 300, -1.5); v = int(51 * ss(seg(t, n, n + .8))); pop(im, X.chrono(f"{v}\nMIN", 620, True), t, n - .1, 540, 850, TOUR(t, 1.6)); pop(im, HB.texte("PAR JOUR", 150, (250, 250, 250), 13), t, n + .7, 540, 1270, -2 + TOUR(t)); return im
def p_epuises(t):
    """« presque huit sur dix se disaient parfois épuisés par ces applis. »"""
    c = C["epuises"]; q = "s14a"; im = rayons(t, 16, 212, 164); h_ = mot(q, "huit") - .2; ep = mot(q, "épuisés") - .3; pop(im, HB.texte("8 SUR 10", 230, (250, 250, 250), 17), t, h_, 540, 380, -3 + TOUR(t))
    for i in range(10):
        x, y = 190 + 175 * (i % 5), 720 + 330 * (i // 5); u = seg(t, h_ + .05 * i, h_ + .3 + .05 * i); HB.tourne(im, X.bonhomme(250), x, y, r(u) if u < 1 else 1, 0, 1 if i < 8 else .35) if u > 0 else None
        if i < 8 and t > ep: w = ((t - ep) / 1.6 - i * .13) % 1.; HB.tourne(im, HB.texte("Z", 76, (250, 250, 250), 8), x + 50 + 30 * w, y - 120 - 80 * w, 1, 8, 1 - ss(seg(w, .6, 1)))
    return im

# --------------------------------------------------------------- montage
PLAN2 = mot("s02b", "Allons") - .12 + 2.05; PARC2 = fin_de("s10a") + .10 + 1.05
prepare([("amour", 0., p_amour), ("crois", T["s01b"] - .14, p_crois), ("ecrit", T["s02a"] - .16, p_ecrit), ("trouves", T["s02b"] - .14, p_trouves), ("allons", mot("s02b", "Allons") - .12, p_allons), ("marieuse", PLAN2, p_marieuse), ("horloger", T["s04a"] - .20, p_horloger), ("connaissez", T["s05a"] - .16, p_connaissez), ("cent", T["s06a"] - .16, p_cent),
         ("garde", T["s07a"] - .22, p_garde), ("quoi", T["s08a"] - .60, p_quoi), ("pourquoi", mot("s08a", "pourquoi") - .16, p_pourquoi), ("marie", T["s08b"] - .14, p_marie), ("quiz", T["s09a"] - .30, p_quiz), ("cherches", mot("s10a", "Elle") - .10, p_cherches), ("entree2", fin_de("s10a") + .10, p_entree2), ("banc", PARC2, p_banc), ("assis", mot("s11a", "Il") - .12, p_assis), ("violon", mot("s11a", "côté") - .30, p_violon), ("depuis", T["s12a"] - .20, p_depuis),
         ("telephone", T["s13a"] - .25, p_telephone), ("minutes", T["s13b"] - .20, p_minutes), ("epuises", T["s14a"] - .20, p_epuises), ("sortie2", T["s15a"] - .62, p_sortie2), ("si", T["s15b"] - .14, p_si), ("accord", T["s16a"] - .16, p_accord), ("dix", T["s16b"] - .14, p_dix), ("cafe", T["s17a"] - .14, p_cafe), ("personne", T["s17b"] - .16, p_personne),
         ("ferme", T["s17c"] - .14, p_ferme), ("toi", T["s18a"] - .20, p_toi), ("fin", T["fin"] - .30, MO.fin)], {"marieuse", "horloger", "connaissez", "cent", "garde", "banc", "assis", "violon", "depuis", "telephone", "minutes", "epuises"})
def bruits():
    """(nom, instant, volume) ; une seule cloche, sur la bonne réponse"""
    t, M = C, mot; F = [("vibre", .02, .3)] + [("pop", T["s01a"] + 1.0 + .28 * i, .16) for i in range(5)] + [("swish", t["crois"], .16), ("swish", t["ecrit"], .16), ("swish", t["trouves"], .16), ("tele", t["allons"] + .15, .5), ("souffle", t["allons"] + .9, .42)] + [("piece", M("s03a", "sou") - .05 + .35 * i, .36) for i in range(4)] + [("pop", M("s03a", "sou") - .2, .4)]
    F += [("swish", t["horloger"], .16), ("swish", t["connaissez"], .16), ("swish", t["cent"], .16), ("pop", M("s06a", "cent") - .15, .5), ("swish", t["garde"] + .1, .24), ("pop", M("s07a", "violoniste") - .45, .45)] + [("toc", M("s07a", "Mais") + .3 + .10 * i, .16) for i in range(6)] + [("souffle", t["quoi"] + .05, .42), ("swish", t["marie"], .16), ("pop", M("s08b", "marié") - .2, .4), ("swish", t["quiz"], .16), ("ding", T["s10a"] + .10, .42)]
    F += [("pop", M("s10a", "cherches") - .4, .45), ("pop", M("s10a", "Pas") - .1, .45), ("tele", t["entree2"] + .02, .4), ("souffle", t["entree2"] + .3, .42), ("pop", T["s11a"], .4), ("souffle", M("s11a", "épuisé") - .4, .3), ("swish", t["violon"], .16), ("pop", T["s12a"], .3), ("pop", t["telephone"] + .1, .4)] + [("swish", M("s13a", "téléphone") - .5 + .526 * i, .2) for i in range(5)] + [("pop", t["minutes"] + .05, .4)] + [("toc", M("s13b", "51") - .3 + .11 * i, .2) for i in range(8)]
    F += [("pop", M("s14a", "huit") - .2, .5), ("souffle", t["sortie2"] + .05, .42), ("swish", t["si"], .16), ("pop", M("s15b", "décider") - .4, .45), ("swish", t["accord"], .16), ("swish", t["dix"], .16), ("pop", T["s16b"], .45), ("pop", M("s16b", "conversations") - .4, .36), ("pop", M("s16b", "conversations") - .2, .36), ("swish", t["cafe"], .16), ("pop", M("s17a", "café") - .4, .42), ("pop", M("s17a", "public") - .5, .42)]
    return F + [("swish", t["personne"], .16), ("swish", t["ferme"], .16), ("pop", T["s17c"], .42), ("pop", M("s17c", "là") - .1, .42), ("swish", t["toi"], .16), ("pop", t["toi"] + .25, .4), ("tele", t["fin"] + .3, .35)]
def couverture():
    """le mouton amoureux, et la vérité en bas"""
    c = C["amour"]; t = 1.2; im, m, z = salon(t, c, 4., "reveur", 0); m_reveur(im, m, z, t, -3., [(-3., "coeur")], [(-3., "tel_haut")], muet="sourire", amp=0); g = np.linspace(0, 1, H)[:, None, None]; im *= 1 - .5 * np.clip((.30 - g) / .30, 0, 1); [HB.tourne(im, X.profil(i, 270), 250 + 290 * i, 230, 1, (-6, 2, 6)[i]) for i in range(3)]; [HB.tourne(im, X.coeur(h_), x, y, 1, a_) for x, y, h_, a_ in ((880, 640, 170, 10), (935, 800, 104, -8), (985, 940, 84, 6))]
    HB.tourne(im, HB.texte("ELLE GAGNE QUAND", 124, (255, 255, 255), 14), 540, 1350, 1, -3); HB.tourne(im, HB.texte("TU CHERCHES", 166, HB.JAUNE, 17), 540, 1495, 1, -3); HB.tourne(im, HB.carte(420, 92, (("ÉPISODE 41", 62, (255, 255, 255), 45),), HB.ROUGE), 540, 1750, 1); return im
if __name__ == "__main__":
    if ARGS[:1] == ["--images"]: planche([float(x) for x in ARGS[1].split(",")], ARGS[2], int(ARGS[3]) if len(ARGS) > 3 else 6, float(ARGS[4]) if len(ARGS) > 4 else .3)
