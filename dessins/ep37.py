"""Épisode 37 « La salle de sport de janvier » : le professeur de danse et ses cent abonnés. usage : python ep37.py --images t1,t2,… sortie.jpg [colonnes] [échelle]
Mise en scène : le mouton s'échauffe à droite (genou levé, fente, assis en tailleur), le renard est perché sur un tabouret haut à gauche, puis debout les bras croisés."""
import sys; ARGS = sys.argv[1:]
from moteur import *
from PIL import Image, ImageDraw
import moteur as MO, accessoires as X, ep37_rig
charge("salle", [("s01a", .30), ("s01b", .20), ("s02a", .24), ("s02b", .22), ("s03a", 1.10), ("s04a", .45), ("s05a", .40), ("s06a", .30), ("s07a", .45), ("s08a", .85), ("s08b", .25), ("s09a", .50), ("s10a", 3.12), ("s11a", 1.15),
                 ("s12a", .35), ("s13a", .55), ("s13b", .45), ("s14a", .45), ("s15a", .85), ("s15b", .22), ("s16a", .35), ("s16b", .22), ("s17a", .30), ("s17b", .30), ("s17c", .22), ("s18a", .45), ("fin", .80)], "LA SALLE DE SPORT", "ils comptent sur ton absence")
telephone_de("salle"); EP.update(num=37, nom="EP37_La_salle_de_sport_de_janvier", titre_fin=T["s02a"] - .30); r = HB.ressort; TOUR = lambda t, k=1., v=4.: k * math.sin(t * v)
def pop(im, c, t, t0, x, y, deg=0., k=1., d=.4, op=1.): HB.tourne(im, c, x, y, k * r(seg(t, t0, t0 + d)), deg, op) if t > t0 else None
XT, YT = 312, ep37_rig.YTAB                                              # le tabouret du renard
CADRES.update({"sport": (1.46, 770, 1040), "sport_serre": (1.70, 790, 960), "sol": (1.62, 780, 1230), "quiz": (1.04, 566, 850), "deux": (1.04, 566, 850), "perche": (1.50, 372, 890), "perche_serre": (1.86, 352, 830), "debout": (1.55, 372, 890), "debout_large": (1.36, 392, 900)})
def m_(im, m, z, t, c, droite, gauche=None, corps="course", **o): mouton(im, m, z, t, c, droite, gauche, corps=corps, **o)
def r_perche(im, m, z, t, c, seq, gauche=None, x=XT, **o): meuble(im, m, z, "tabouret", x); renard(im, m, z, t, c, seq, x=x, y=YT, corps="tabouret", gauche=gauche or [(c, "genou")], **o)
def r_debout(im, m, z, t, c, seq, gauche=None, **o): renard(im, m, z, t, c, seq, gauche=gauche, **o)

# --------------------------------------------------------------- salon : l'abonnement
def p_inscrit(t):
    c = C["inscrit"]; q = "s01a"; im, m, z = salon(t, c, C["crois"] - c, "sport"); a_ = mot(q, "abonné") - .3; b_ = mot(q, "pour") - .15; m_(im, m, z, t, c, [(c, "haut"), (a_, "montre"), (b_, "un")], [(c, "tel"), (a_, "tel_haut")], k=q, muet="sourire", amp=1.2, base=-1); return im
def p_crois(t):
    c = C["crois"]; q = "s01b"; im, m, z = salon(t, c, C["paie"] - c, "perche_serre"); r_perche(im, m, z, t, c, [(c, "menton"), (mot(q, "abonner") - .2, "paume")], k=q, yeux=lambda v: "sourcil" if v < T[q] + .9 else "camera"); return im
def p_paie(t):
    """« Je paie tous les mois… et j'y vais quand je veux ! »"""
    c = C["paie"]; q = "s02a"; im, m, z = salon(t, c, C["quand"] - c, "sport"); v_ = mot(q, "quand") - .3; m_(im, m, z, t, c, [(c, "hanche"), (T[q] + .05, "ouvre"), (v_, "haut")], [(c, "tel"), (v_, "tel_bas")], corps="fente", k=q, muet="sourire", amp=1.15, g=11)
    pa = mot(q, "paie") - .1
    for i, n in enumerate(("JANVIER", "FÉVRIER", "MARS")): pop(im, X.mois(n, "PAYÉ", 270, False), t, pa + .28 * i, 230 + 310 * i, 230, (-4, 2, 5)[i] + TOUR(t + i))
    return im
def p_quand(t):
    c = C["quand"]; q = "s02b"; im, m, z = salon(t, c, C["allons"] - c, "perche"); e_ = mot(q, "et") - .15; r_perche(im, m, z, t, c, [(c, "ouvre"), (e_, "doigt")], k=q, yeux=lambda v: "sourcil" if v > e_ else "camera", g=12); return im
def p_allons(t): c = C["allons"]; q = "s02b"; return entre(t, c + .72, PLAN2, c + .30, lambda: HB.film(p_danse(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kR=q))
def p_quoi(t): c = C["quoi"]; return sort(t, c, lambda: HB.film(p_vide(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kM="s08a", g=42))
def p_venir(t):
    c = C["venir"]; q = "s08a"; im, m, z = salon(t, c, C["combien"] - c, "sport_serre"); m_(im, m, z, t, c, [(c, "tete")], [(c, "tete")], corps="droit", k=q, muet="o", yeux="choc", amp=1.3, g=13, oreilles_=6); return im
def p_combien(t):
    """« Et toi, l'année dernière, tu y es allé combien de fois ? »"""
    c = C["combien"]; q = "s08b"; im, m, z = salon(t, c, C["quiz"] - c, "perche"); a_ = mot(q, "combien") - .2; r_perche(im, m, z, t, c, [(c, "bas"), (T[q] + .05, "paume"), (a_, "menton")], [(c, "genou"), (a_, "croise")], k=q, g=14, yeux=lambda v: "sourcil" if v > a_ else "camera")
    pop(im, X.carnet(1 if t > a_ + .45 else 0), t, mot(q, "année") - .1, 690, 260, 3 + TOUR(t)); return im
def p_quiz(t):
    c = C["quiz"]
    def persos(im, m, z, t, c, q0, r0, kR):
        r_perche(im, m, z, t, c, [(c, "moi"), (T["s09a"] + .02, "ouvre"), (q0 + .1, "croise"), (r0 - .05, "haut")], [(c, "genou"), (q0 + .1, "croise"), (r0 - .05, "genou")], k=kR, yeux=lambda v: "camera" if v < q0 + 1.2 or v > r0 else "sourcil", amp=.8, g=3, fin=r0 + 3, x=300)
        m_(im, m, z, t, c, [(c, "genou"), (q0, "joue"), (r0 + .5, "haut")], [(c, "genou"), (r0 + .5, "ouvre")], corps="tailleur", y=1668, muet="ferme" if t < r0 + .45 else "o" if t < r0 + .7 else "sourire", g=4, fin=r0 + 3, base=2 if q0 < t < r0 else 0)
    return quiz(t, c, "s09a", "s10a", "Pourquoi l’année a l’air si avantageuse ?", ("Pour", "te motiver"), ("Beaucoup ne", "viendront pas"), None, persos=persos)
def p_absence(t):
    """« Si tout le monde venait, la salle serait trop petite. Ils comptent sur ton absence. »"""
    c = C["absence"]; q = "s10a"; im, m, z = salon(t, c, C["entree2"] - c, "perche"); a_ = mot(q, "comptent") - .2; p_ = mot(q, "petite") - .3; r_perche(im, m, z, t, c, [(c, "haut"), (p_, "ouvre"), (a_, "moi")], [(c, "genou"), (p_, "ouvre"), (a_, "hanche")], k=q, g=15, yeux="camera"); im[:520] *= (1 - .35 * np.clip((520 - np.arange(520)) / 240, 0, 1))[:, None, None]
    if t < a_: grille(im, t, mot(q, "monde") - .2, 540, 250, p_)
    else: pop(im, HB.carte(960, 260, (("ILS COMPTENT SUR", 96, HB.ENCRE, 78), ("TON ABSENCE", 124, HB.ROUGE, 186))), t, a_, 540, 230, -1.5 + TOUR(t, .7))
    return im
def grille(im, t, t0, x, y, trop):
    """trente petits abonnés qui se serrent dans une salle de dix places"""
    for i in range(30):
        d = t0 + .018 * i; u = seg(t, d, d + .2)
        if u > 0: HB.tourne(im, X.bonhomme(92), x + (i % 10 - 4.5) * (98 - 26 * ss(seg(t, trop, trop + .4))), y - 110 + 96 * (i // 10), r(u) if u < 1 else 1, TOUR(t + i, 2, 6))
    if t > trop: e = r(seg(t, trop, trop + .4)); l = int(380 * e); cv2.rectangle(im, (x - l, y - 172), (x + l, y + 146), (24, 18, 20), 16, cv2.LINE_AA); cv2.rectangle(im, (x - l, y - 172), (x + l, y + 146), (40, 44, 206), 9, cv2.LINE_AA)
def p_entree2(t): c = C["entree2"]; return entre(t, c + .14, SOIR, c - .12, lambda: HB.film(p_foule(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, g=44))

# --------------------------------------------------------------- salon : que faire ?
def p_sortie2(t): c = C["sortie2"]; return sort(t, c, lambda: HB.film(p_motiv(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kM="s15a", g=46))
def p_fais(t):
    """« Si ! Mais paie ce que tu fais… pas ce que tu promets. »"""
    c = C["fais"]; q = "s15b"; im, m, z = salon(t, c, C["comment"] - c, "debout"); f_ = mot(q, "paie") - .1; p_ = mot(q, "pas") - .1; r_debout(im, m, z, t, c, [(c, "haut"), (f_, "moi"), (p_, "doigt")], [(c, "hanche"), (p_, "poche")], k=q, g=17)
    pop(im, HB.carte(860, 130, (("CE QUE TU FAIS", 88, (255, 255, 255), 64),), (46, 125, 80)), t, f_ + .2, 540, 170, -1 + TOUR(t, .6)); pop(im, HB.carte(860, 130, (("CE QUE TU PROMETS", 88, (255, 255, 255), 64),), HB.ROUGE), t, p_ + .1, 540, 330, 1 + TOUR(t + 1, .6))
    X.croix(im, 540, 330, 120, ss(seg(t, p_ + .5, p_ + .85)), (24, 18, 20), 24) if t > p_ + .5 else None; return im
def p_comment(t): c = C["comment"]; q = "s16a"; im, m, z = salon(t, c, C["seance"] - c, "sport"); k_ = mot(q, "commence") - .3; m_(im, m, z, t, c, [(c, "haut"), (k_, "ouvre")], [(c, "hanche"), (k_, "ouvre")], corps="fente", k=q, muet="sourire", g=18, amp=1.2); return im
def p_seance(t):
    """« À la séance, pendant un mois. Et tu comptes tes visites. »"""
    c = C["seance"]; q = "s16b"; im, m, z = salon(t, c, C["signe"] - c, "debout_large"); v_ = mot(q, "comptes") - .1; r_debout(im, m, z, t, c, [(c, "poche"), (T[q] + .02, "ouvre"), (v_, "menton")], [(c, "ouvre"), (v_, "croise")], k=q, g=19); n = int(np.clip((t - v_) / .22 + 1, 0, 4)) if t > v_ else 0
    pop(im, X.carnet(n, 4, "À LA SÉANCE", 620, (46, 125, 80)), t, T[q] + .1, 650, 220, 2 + TOUR(t)); return im
def p_signe(t):
    """« Si tu y vas vraiment, abonne-toi. Mais avant de signer, lis comment on arrête. »"""
    c = C["signe"]; q = "s17a"; im, m, z = salon(t, c, C["jamais"] - c, "debout"); a_ = mot(q, "avant") - .25; r_debout(im, m, z, t, c, [(c, "paume"), (a_, "haut"), (mot(q, "lis") - .2, "tele")], [(c, "dos"), (a_, "hanche")], k=q, g=20, yeux=lambda v: "camera")
    pop(im, X.abonnement(460, False), t, mot(q, "abonne-toi") - .15, 700, 210, -4 + TOUR(t), op=1 - ss(seg(t, a_, a_ + .2))) if t < a_ + .2 else None; pop(im, X.contrat(430), t, a_ + .1, 832, 325, 4 + TOUR(t, .8)); return im
def p_jamais(t):
    c = C["jamais"]; q = "s17b"; im, m, z = salon(t, c, C["marche"] - c, "sol"); m_(im, m, z, t, c, [(c, "joue"), (T[q] + .1, "ouvre")], [(c, "genou")], corps="tailleur", y=1668, k=q, muet="ferme", g=21, oreilles_=9); return im
def p_marche(t):
    """« Alors, va marcher. C'est gratuit… et c'est toujours ouvert. »"""
    c = C["marche"]; q = "s17c"; im, m, z = salon(t, c, C["toi"] - c, "debout_large"); g_ = mot(q, "gratuit") - .15; r_debout(im, m, z, t, c, [(c, "croise"), (T[q] + .05, "poche"), (g_, "coeur")], [(c, "croise"), (T[q] + .05, "ouvre")], k=q, g=22, yeux=lambda v: "camera")
    pop(im, X.ouvert(), t, g_, 690, 230, 2 + TOUR(t, 1.2)); return im
def p_toi(t):
    def persos(im, m, z, t, c, t2):
        k = "s18a"; r_perche(im, m, z, t, c, [(c, "menton"), (T[k] - .02, "moi"), (t2 - .02, "ouvre")], k=k, clin=(fin_de(k) - .02, fin_de(k) + .26), g=6, x=300)
        m_(im, m, z, t, c, [(c, "haut")] + [(c + .5 + .42 * i, ("ouvre", "haut")[i % 2]) for i in range(int((fin_de(k) + .4 - c - .5) / .42))], [(c, "hanche")], corps="course", muet="sourire", g=8, amp=1.3)
    return commentaire(t, C["toi"], "s18a", persos=persos)

# --------------------------------------------------------------- la fable : le professeur de danse
def SALLE(z, cx, cy, t, c, d, zoom=.03): return vue_nb(decor_nb("nb_decor_danse", "10\nPLACES", ep37_rig.TABLEAU, 430, (1100, 1270)), z, cx, cy, t, c, d, zoom)
PORTE = lambda z, cx, cy, t, c, d, zoom=.03: vue_nb(decor_nb("nb_decor_porte", "SALLE DE DANSE", ep37_rig.ENSEIGNE, 200), z, cx, cy, t, c, d, zoom)
def prof(im, m, z, t, c, gauche=None, droite=None, x=300, y=1705, e=.98, **o): return jeu_nb(im, m, z, "professeur", t, c, gauche, droite, x=x, y=y, e=e, **o)
def danseuse(im, m, z, t, c, gauche=None, droite=None, x=790, y=1705, e=.92, **o): return jeu_nb(im, m, z, "danseuse", t, c, gauche, droite, x=x, y=y, e=e, **o)
def p_danse(t):
    """« un professeur ouvre une salle de danse. Elle a dix places. »"""
    c = C["danse"]; q = "s03a"; im, m, z = SALLE(1.04, 545, 950, t, PLAN2, 6.); d_ = mot(q, "danse") - .4; p_ = mot(q, "dix") - .2; prof(im, m, z, t, c, [(c, "hanche")], [(c, "bas"), (d_, "ouvre"), (p_, "haut")], x=245, g=21, muet="base"); return im
def p_cent(t):
    """« tout le monde promet de danser. Le professeur vend cent abonnements. »"""
    c = C["cent"]; q = "s04a"; ve = mot(q, "vend") - .1; im, m, z = SALLE(1.06, 540, 950, t, c, C["places"] - c); prof(im, m, z, t, c, [(c, "hanche")], [(c, "ouvre"), (ve, "haut")], x=240, g=22, amp=1.3); rg = np.random.default_rng(5)
    pop(im, X.mois("JANVIER", None, 320), t, mot(q, "janvier") - .1, 790, 330, 4 + TOUR(t), op=1 - ss(seg(t, ve - .1, ve + .1))) if t < ve + .1 else None
    for i in range(26):
        d = ve + .055 * i; u = seg(t, d, d + .45); dx, dy, a_ = rg.uniform(-120, 120), rg.uniform(-8, 8), rg.uniform(-14, 14)
        if u > 0: X0, Y0 = m(430, 1080); X1, Y1 = m(790 + dx, 1640 - 21 * i + dy); HB.tourne(im, X.abonnement(270), X0 + (X1 - X0) * u, Y0 + (Y1 - Y0) * u - 260 * math.sin(math.pi * u) * (1 - .5 * u), z * min(1, .4 + u), a_ * u)
    if t > ve: n = int(100 * ss(seg(t, ve, ve + 1.6))); pop(im, HB.texte(f"{n}", 260, (250, 250, 250), 17), t, ve, 800, 330, -3 + TOUR(t))
    return im
def p_places(t):
    """« Cent abonnements ? Mais, professeur… vous n'avez que dix places ! »"""
    c = C["places"]; q = "s05a"; d_ = mot(q, "dix") - .25; im, m, z = SALLE(1.40, 720, 860, t, c, C["fevrier"] - c, .04); prof(im, m, z, t, c, [(c, "bas")], [(c, "hanche")], x=250, g=23); danseuse(im, m, z, t, c, [(c, "ouvre"), (d_, "haut")], [(c, "hanche")], k=q, amp=1.4, g=24)
    pop(im, X.bulle("CENT ?!", 130, 1), t, T[q] - .02, 380, 300, -3 + TOUR(t)) if t < d_ else pop(im, X.bulle("10 PLACES !", 110, 1), t, d_, 380, 300, -3 + TOUR(t)); return im
def p_fevrier(t):
    """« Rassurez-vous, madame ! En février, ils ne viendront plus ! »"""
    c = C["fevrier"]; q = "s06a"; f_ = mot(q, "février") - .3; im, m, z = SALLE(1.42, 400, 860, t, c, C["vide"] - c, .04); danseuse(im, m, z, t, c, [(c, "bas")], [(c, "hanche")], x=1080, muet="o", g=25); prof(im, m, z, t, c, [(c, "hanche")], [(c, "ouvre"), (f_, "haut"), (mot(q, "viendront") - .2, "ouvre")], k=q, amp=1.3, g=26)
    pop(im, X.mois("FÉVRIER", "PLUS\nPERSONNE", 380), t, f_, 800, 340, 4 + TOUR(t)); return im
def p_vide(t):
    """« la salle est presque vide. Mais les cent continuent de payer. » : la danseuse danse seule, les pièces tombent dans la main du professeur"""
    c = C["vide"]; q = "s07a"; co = mot(q, "continuent") - .2; im, m, z = SALLE(1.04, 545, 950, t, c, C["quoi"] + .9 - c); P = [("bas", "haut"), ("haut", "bas")]; danseuse(im, m, z, t, c, [(c + .55 * i, ("ouvre", "haut")[i % 2]) for i in range(int((C["quoi"] + 1 - c) / .55) + 1)], [(c + .55 * i, ("haut", "ouvre")[i % 2]) for i in range(int((C["quoi"] + 1 - c) / .55) + 1)], x=820, y=1500, e=.66, g=27, amp=1.6)
    prof(im, m, z, t, c, [(c, "hanche")], [(c, "bas"), (co - .3, "ouvre")], x=240, g=28, muet="base")
    for i in range(16):
        v = (t - co - .13 * i); 
        if 0 < v < .55: X_, Y_ = m(500 + 34 * math.sin(2.3 * i), 380 + 760 * (v / .55) ** 2); HB.tourne(im, X.piece(96), X_, Y_, z, 300 * v)
    if t > co: pop(im, HB.texte("100 PAIENT", 150, (250, 250, 250), 13), t, co + .1, 560, 300, -3 + TOUR(t))
    return im
def foule(im, m, z, t, x, y, k, g=1, amp=12.):
    """la foule qui danse : une seule image, balancée sans déformation"""
    c = net("nb_foule"); X_, Y_ = m(x, y); HB.tourne(im, c, X_ + amp * z * math.sin(t * 5.2 + g), Y_ - c.shape[0] * k * z / 2, k * z, 1.6 * math.sin(t * 5.2 + g + 1))
def p_foule(t):
    """« Un soir, les cent abonnés reviennent danser… tous en même temps. »"""
    c = C["foule"]; q = "s11a"; to = mot(q, "tous") - .2; im, m, z = PORTE(1.04, 545, 950, t, SOIR, 6.); u = ss(seg(t, SOIR - .2, to + .6)); v = ss(seg(t, to - .5, to + .9)); foule(im, m, z, t, -500 + 980 * v, 1560, .95, 3); foule(im, m, z, t, 1650 - 1060 * u, 1740, 1.12, 1)
    pop(im, HB.texte("TOUS EN MÊME TEMPS", 128, (250, 250, 250), 12), t, to, 540, 330, -3 + TOUR(t, 1.5, 6)) if t > to else None; return im
def p_pitie(t):
    """« Pitié ! Pas tous à la fois ! »"""
    c = C["pitie"]; q = "s12a"; im, m, z = SALLE(1.10, 545, 1000, t, c, C["court"] - c, .06); foule(im, m, z, t, 560, 1440, 1.0, 5); prof(im, m, z, t, c, [(c, "haut"), (mot(q, "Pas") - .1, "ouvre")], [(c, "haut"), (mot(q, "Pas") - .1, "salut")], x=540, y=1690, k=q, amp=1.6, g=29); foule(im, m, z, t, 520, 1890, 1.22, 1); return im

# --------------------------------------------------------------- aujourd'hui
def p_court(t):
    """« Aujourd'hui, on ne danse plus, on court. Mais le calcul est le même. »"""
    c = C["court"]; q = "s13a"; im = rayons(t, 16, 224, 178); co = mot(q, "court") - .2; ca = mot(q, "calcul") - .3; m = lambda x, y: (x, y); s = ss(seg(t, co - .15, co + .2))
    if s < 1: danseuse(im, lambda x, y: (x - 1100 * s, y), 1., t, c, [(c, "ouvre"), (c + .5, "haut"), (c + 1.0, "ouvre")], [(c, "haut"), (c + .5, "ouvre"), (c + 1.0, "haut")], x=540, y=1420, e=.86, g=31, amp=1.5)
    if s > 0: dx = 1100 * (1 - s); tapis(im, t, 540 + dx, 1330)
    pop(im, HB.texte("100 ABONNÉS, 10 PLACES", 92, (250, 250, 250), 11), t, ca, 540, 330, -2 + TOUR(t)); return im
def tapis(im, t, x, y):
    """quelqu'un qui marche vite sur un tapis de course"""
    cv2.rectangle(im, (int(x - 330), y), (int(x + 330), y + 46), (18,) * 3, -1); cv2.rectangle(im, (int(x - 318), y + 9), (int(x + 318), y + 37), (120,) * 3, -1)
    for i in range(8): X_ = x - 318 + (i * 80 + t * -420) % 636; cv2.line(im, (int(X_), y + 9), (int(X_), y + 37), (30,) * 3, 6, cv2.LINE_AA)
    cv2.line(im, (int(x + 300), y + 20), (int(x + 250), y - 560), (18,) * 3, 34, cv2.LINE_AA); cv2.line(im, (int(x + 300), y + 20), (int(x + 250), y - 560), (170,) * 3, 18, cv2.LINE_AA); cv2.rectangle(im, (int(x + 170), y - 620), (int(x + 330), y - 540), (18,) * 3, -1); cv2.rectangle(im, (int(x + 182), y - 608), (int(x + 318), y - 552), (225,) * 3, -1)
    ep37_rig.coureur(im, t, x - 60, y + 4)
def p_cher(t):
    """« Au mois, ils payaient en moyenne soixante-dix pour cent plus cher qu'à la séance. »"""
    c = C["cher"]; q = "s13b"; im = rayons(t, 16, 220, 174); m0 = mot(q, "mensuel") - .3; a_ = mot(q, "70") - .1; B0 = 1275; H1, H2 = 410, 410 * 1.7; e1, e2 = ss(seg(t, m0, m0 + .5)), ss(seg(t, a_ - .1, a_ + .7))
    if t < m0 + .1:
        u = 1 - ss(seg(t, m0 - .15, m0 + .1)); [HB.tourne(im, HB.carte(270, 300, (("CLUB", 84, HB.ENCRE, 96), (str(i + 1), 150, HB.ENCRE, 210)), (248, 248, 248)), 210 + 330 * i, 830, r(seg(t, mot(q, "trois") - .1 + .14 * i, mot(q, "trois") + .3 + .14 * i)) * u, TOUR(t + i, 2)) for i in range(3) if t > mot(q, "trois") - .1 + .14 * i]
    pop(im, HB.carte(960, 220, (("ÉTUDE AMÉRICAINE", 88, HB.ENCRE, 72), ("DellaVigna et Malmendier, 2006", 54, (90, 90, 90), 164)), (248, 248, 248)), t, c + .05, 540, 300, -1.5)
    if e1 > 0:
        cv2.line(im, (110, B0), (970, B0), (16, 16, 16), 10, cv2.LINE_AA)
        for x, hh, col, nom in ((320, H1 * e1, (206, 206, 206), "À LA SÉANCE"), (760, H1 * e1 + (H2 - H1) * e2, (250, 250, 250), "AU MOIS")): b_ = X.barre(hh, 280, col); HB.tourne(im, b_, x, B0 - b_.shape[0] / 2 + 6, 1); HB.tourne(im, HB.texte(nom, 82, (250, 250, 250), 10), x, B0 + 76, 1)
        HB.tourne(im, HB.texte("prix de chaque visite", 60, (250, 250, 250), 8), 540, 505, 1)
    pop(im, HB.texte("+ 70 %", 180, (250, 250, 250), 15), t, a_ + .35, 760, B0 - 300, -5 + TOUR(t)); return im
def p_motiv(t):
    """« Ils avaient surestimé une seule chose : leur motivation. » : la jauge se vide de janvier à mars"""
    c = C["motiv"]; q = "s14a"; im = rayons(t, 16, 214, 168); mo = mot(q, "motivation") - .5; e = 1 - .92 * ss(seg(t, mo, mo + 1.1)); n = 0 if t < mo + .15 else 1 if t < mo + .75 else 2; HB.tourne(im, X.mois(("JANVIER", "FÉVRIER", "MARS")[n], ("100 %", "30 %", "8 %")[n], 440), 540, 560, 1, TOUR(t, 1.5))
    HB.tourne(im, HB.texte("MOTIVATION", 150, (250, 250, 250), 13), 540, 940, 1); HB.tourne(im, X.jauge(round(e, 3)), 540, 1090, 1, 1.2 * math.sin(t * 30) * (mo < t < mo + 1.1)); return im

# --------------------------------------------------------------- montage
PLAN2 = mot("s02b", "Allons") - .12 + 2.05; SOIR = fin_de("s10a") + .10 + 1.05
prepare([("inscrit", 0., p_inscrit), ("crois", T["s01b"] - .14, p_crois), ("paie", T["s02a"] - .16, p_paie), ("quand", T["s02b"] - .14, p_quand), ("allons", mot("s02b", "Allons") - .12, p_allons), ("danse", PLAN2, p_danse), ("cent", T["s04a"] - .20, p_cent), ("places", T["s05a"] - .16, p_places),
         ("fevrier", T["s06a"] - .16, p_fevrier), ("vide", T["s07a"] - .22, p_vide), ("quoi", T["s08a"] - .60, p_quoi), ("venir", mot("s08a", "pour") - .16, p_venir), ("combien", T["s08b"] - .14, p_combien), ("quiz", T["s09a"] - .30, p_quiz), ("absence", mot("s10a", "Si") - .10, p_absence), ("entree2", fin_de("s10a") + .10, p_entree2),
         ("foule", SOIR, p_foule), ("pitie", T["s12a"] - .20, p_pitie), ("court", T["s13a"] - .25, p_court), ("cher", T["s13b"] - .20, p_cher), ("motiv", T["s14a"] - .20, p_motiv), ("sortie2", T["s15a"] - .62, p_sortie2), ("fais", T["s15b"] - .14, p_fais),
         ("comment", T["s16a"] - .16, p_comment), ("seance", T["s16b"] - .14, p_seance), ("signe", T["s17a"] - .14, p_signe), ("jamais", T["s17b"] - .16, p_jamais), ("marche", T["s17c"] - .14, p_marche), ("toi", T["s18a"] - .20, p_toi), ("fin", T["fin"] - .30, MO.fin)],
        {"danse", "cent", "places", "fevrier", "vide", "foule", "pitie", "court", "cher", "motiv"})
def bruits():
    """(nom, instant, volume) ; une seule cloche, sur la bonne réponse"""
    t, M = C, mot; F = [("vibre", .02, .3), ("swish", t["crois"], .16), ("swish", t["paie"], .16)] + [("pop", M("s02a", "paie") - .08 + .28 * i, .4) for i in range(3)] + [("swish", t["quand"], .16), ("tele", t["allons"] + .15, .5), ("souffle", t["allons"] + .9, .42)]
    F += [("pop", M("s04a", "janvier") - .1, .45), ("pop", M("s04a", "vend") - .1, .5)] + [("toc", M("s04a", "vend") + .30 + .11 * i, .16) for i in range(13)] + [("swish", t["places"], .16), ("pop", T["s05a"], .5), ("pop", M("s05a", "dix") - .25, .5), ("swish", t["fevrier"], .16), ("pop", M("s06a", "février") - .3, .5)]
    F += [("piece", M("s07a", "continuent") + .30 + .26 * i, .34) for i in range(8)] + [("pop", M("s07a", "continuent") - .1, .45), ("souffle", t["quoi"] + .05, .42), ("swish", t["combien"], .16), ("pop", M("s08b", "année") - .1, .45), ("toc", M("s08b", "combien") + .25, .5), ("swish", t["quiz"], .16), ("ding", T["s10a"] + .10, .42)]
    F += [("pop", M("s10a", "monde") - .2 + .10 * i, .26) for i in range(5)] + [("toc", M("s10a", "petite") - .3, .5), ("pop", M("s10a", "comptent") - .2, .5), ("tele", t["entree2"] + .02, .4), ("souffle", t["entree2"] + .3, .42)] + [("pas", M("s11a", "abonnés") + .30 * i, .34) for i in range(7)] + [("pop", M("s11a", "tous") - .2, .5), ("boing", T["s12a"] - .02, .26)]
    F += [("swish", M("s13a", "court") - .3, .26)] + [("pas", M("s13a", "court") + .1 + .27 * i, .26) for i in range(9)] + [("pop", M("s13a", "calcul") - .3, .45)] + [("pop", M("s13b", "trois") - .1 + .14 * i, .36) for i in range(3)] + [("swish", M("s13b", "mensuel") - .3, .24), ("pop", M("s13b", "70") + .25, .55), ("boing", M("s14a", "motivation") - .3, .24)]
    F += [("souffle", t["sortie2"] + .05, .42), ("swish", t["fais"], .16), ("pop", M("s15b", "paie") + .1, .45), ("pop", M("s15b", "pas"), .45), ("swish", t["comment"], .16), ("swish", t["seance"], .16), ("pop", T["s16b"] + .1, .45)] + [("toc", M("s16b", "comptes") - .1 + .22 * i, .4) for i in range(4)]
    return F + [("swish", t["signe"], .16), ("pop", M("s17a", "abonne-toi") - .15, .45), ("pop", M("s17a", "avant") - .15, .45), ("swish", t["jamais"], .16), ("swish", t["marche"], .16), ("pop", M("s17c", "gratuit") - .15, .5), ("swish", t["toi"], .16), ("pop", t["toi"] + .25, .4), ("tele", t["fin"] + .3, .35)]
def couverture():
    """le mouton plein d'énergie, et la vérité en bas"""
    c = C["inscrit"]; t = 1.; im, m, z = salon(t, c, 4., "sport", 0); m_(im, m, z, t, -3., [(-3., "haut")], [(-3., "tel_haut")], muet="sourire", amp=0); g = np.linspace(0, 1, H)[:, None, None]; im *= 1 - .5 * np.clip((.30 - g) / .30, 0, 1); HB.tourne(im, X.carnet(1), 540, 250, 1.05, -2)
    HB.tourne(im, HB.texte("ILS COMPTENT SUR", 128, (255, 255, 255), 14), 540, 1400, 1, -3); HB.tourne(im, HB.texte("TON ABSENCE", 178, HB.JAUNE, 17), 540, 1545, 1, -3); HB.tourne(im, HB.carte(420, 92, (("ÉPISODE 37", 62, (255, 255, 255), 45),), HB.ROUGE), 540, 1730, 1); return im
if __name__ == "__main__":
    if ARGS[:1] == ["--images"]: planche([float(x) for x in ARGS[1].split(",")], ARGS[2], int(ARGS[3]) if len(ARGS) > 3 else 6, float(ARGS[4]) if len(ARGS) > 4 else .3)
