"""Épisode 42 « Le pourboire sur l'écran » : l'aubergiste et son ardoise. usage : python ep42.py --images t1,t2,… sortie.jpg [colonnes] [échelle]
Mise en scène : tous deux attablés à un petit guéridon de café (renard à gauche sur le tabouret bas, mouton à droite sur le pouf), la table entre eux ; à la fin, le mouton se lève."""
import sys; ARGS = sys.argv[1:]
from moteur import *
from PIL import Image, ImageDraw
import moteur as MO, accessoires as X, ep42_rig
from ep34_formes import etape
charge("pourboire", [("s01a", .30), ("s01b", .20), ("s02a", .24), ("s02b", .22), ("s03a", 1.10), ("s04a", .45), ("s05a", .40), ("s06a", .30), ("s07a", .45), ("s08a", .85), ("s08b", .25), ("s09a", .50), ("s10a", 3.12), ("s11a", 1.15),
                     ("s12a", .35), ("s13a", .55), ("s13b", .45), ("s14a", .45), ("s15a", .85), ("s15b", .22), ("s16a", .35), ("s16b", .22), ("s17a", .30), ("s17b", .30), ("s17c", .22), ("s18a", .45), ("fin", .80)], "LE POURBOIRE SUR L’ÉCRAN", "10, 15 ou 20 % ?")
telephone_de("pourboire"); EP.update(num=42, nom="EP42_Le_pourboire_sur_l_ecran", titre_fin=T["s02a"] - .30); r = HB.ressort; TOUR = lambda t, k=1., v=4.: k * math.sin(t * v)
def pop(im, c, t, t0, x, y, deg=0., k=1., d=.4, op=1.): HB.tourne(im, c, x, y, k * r(seg(t, t0, t0 + d)), deg, op) if t > t0 else None
XR_, XM_, XT = 292, 812, 548                                             # renard, mouton, guéridon
CADRES.update({"table": (1.22, 550, 960), "m_table": (1.66, 780, 1010), "m_serre": (1.92, 800, 960), "r_table": (1.72, 330, 1010), "r_serre": (1.98, 322, 980), "quiz": (1.04, 545, 850), "deux": (1.04, 545, 850), "m_debout": (1.60, 790, 900)})
def table(im, m, z): meuble(im, m, z, "gueridon", XT)
def m_table(im, m, z, t, c, droite, gauche=None, **o): meuble(im, m, z, "pouf", XM_); mouton(im, m, z, t, c, droite, gauche, corps="assis", x=XM_, y=SIEGE["pouf"], **o)
def r_table(im, m, z, t, c, seq, gauche=None, **o): meuble(im, m, z, "pouf", XR_); renard(im, m, z, t, c, seq, x=XR_, y=SIEGE["pouf"], corps="pouf", gauche=gauche or [(c, "genou")], **o)

# --------------------------------------------------------------- salon : le café
def p_vingt(t):
    """« J'ai laissé vingt pour cent de pourboire ! Pour un café… que je suis allé chercher moi-même ! »"""
    c = C["vingt"]; q = "s01a"; im, m, z = salon(t, c, C["crois"] - c, "table"); ca = mot(q, "café") - .5; mm = mot(q, "moi-même") - .5; r_table(im, m, z, t, c, [(c, "genou"), (ca, "menton")], amp=.7, g=11, yeux=lambda v: "camera" if v < mm else "sourcil"); m_table(im, m, z, t, c, [(c, "haut"), (ca, "montre"), (mm, "coeur")], [(c, "tel_haut"), (ca, "tel")], k=q, muet="sourire", amp=1.25, g=10); table(im, m, z); return im
def p_crois(t):
    c = C["crois"]; q = "s01b"; im, m, z = salon(t, c, C["ecran"] - c, "r_serre"); r_table(im, m, z, t, c, [(c, "menton"), (mot(q, "obligé") - .4, "paume")], k=q, yeux=lambda v: "sourcil" if v < T[q] + .9 else "camera"); table(im, m, z); return im
def p_ecran(t):
    """« Sur l'écran, il y avait trois boutons : dix, quinze ou vingt ! »"""
    c = C["ecran"]; q = "s02a"; im, m, z = salon(t, c, C["zero"] - c, "m_table"); tr = mot(q, "trois") - .2; m_table(im, m, z, t, c, [(c, "ouvre"), (tr, "montre"), (mot(q, "vingt") - .2, "haut")], [(c, "tel_haut")], k=q, muet="sourire", amp=1.2, g=12); table(im, m, z)
    for i, w in enumerate(("dix", "quinze", "vingt")): pop(im, HB.carte(290, 150, ((("10 %", "15 %", "20 %")[i], 104, (255, 255, 255), 76),), (46, 125, 80)), t, mot(q, w) - .12, 215 + 325 * i, 220, (-3, 2, 4)[i] + TOUR(t + i, .8))
    return im
def p_zero(t):
    """« Trois boutons. Et le quatrième, il était où ? »"""
    c = C["zero"]; q = "s02b"; im, m, z = salon(t, c, C["allons"] - c, "r_table"); a_ = mot(q, "quatrième") - .3; r_table(im, m, z, t, c, [(c, "paume"), (a_, "haut")], k=q, yeux=lambda v: "sourcil" if v > a_ else "camera", g=12); table(im, m, z)
    for i in range(3): HB.tourne(im, HB.carte(230, 130, ((("10 %", "15 %", "20 %")[i], 86, (255, 255, 255), 66),), (46, 125, 80)), 150 + 255 * i, 220, 1, TOUR(t + i, .8))
    pop(im, HB.carte(230, 130, (("?", 104, HB.ROUGE, 66),), (255, 255, 255)), t, a_, 915, 220, 4 + TOUR(t, 2.4, 6)); return im
def p_allons(t): c = C["allons"]; q = "s02b"; return entre(t, c + .72, PLAN2, c + .30, lambda: HB.film(p_boite(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kR=q))
def p_quoi(t): c = C["quoi"]; return sort(t, c, lambda: HB.film(p_milieu(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kM="s08a", g=42))
def p_non(t): c = C["non"]; q = "s08a"; im, m, z = salon(t, c, C["ecrit"] - c, "m_serre"); m_table(im, m, z, t, c, [(c, "ouvre"), (mot(q, "non") - .3, "haut")], [(c, "genou")], k=q, muet="ferme", amp=1.2, g=13, oreilles_=6); table(im, m, z); return im
def p_ecrit(t): c = C["ecrit"]; q = "s08b"; im, m, z = salon(t, c, C["quiz"] - c, "r_table"); a_ = mot(q, "écrit") - .3; r_table(im, m, z, t, c, [(c, "bas"), (T[q], "paume"), (a_, "doigt")], k=q, g=14, yeux=lambda v: "sourcil" if v > a_ else "camera"); table(im, m, z); return im
def p_quiz(t):
    c = C["quiz"]
    def persos(im, m, z, t, c, q0, r0, kR):
        r_table(im, m, z, t, c, [(c, "doigt"), (T["s09a"] + .02, "paume"), (q0 + .1, "menton"), (r0 - .05, "haut")], k=kR, yeux=lambda v: "camera" if v < q0 + 1.2 or v > r0 else "sourcil", amp=.8, g=3, fin=r0 + 3)
        m_table(im, m, z, t, c, [(c, "genou"), (q0, "joue"), (r0 + .5, "haut")], [(c, "genou"), (r0 + .5, "ouvre")], muet="ferme" if t < r0 + .45 else "o", g=4, fin=r0 + 3, base=2 if q0 < t < r0 else 0); table(im, m, z)
    return quiz(t, c, "s09a", "s10a", "Pourquoi « sans pourboire » est si petit ?", ("Pour gagner", "de la place"), ("Pour que tu", "l’oublies"), None, persos=persos)
def p_manque(t):
    """« Ce qu'on ne te montre pas, tu oublies de le choisir. Il manque un bouton : zéro. »"""
    c = C["manque"]; q = "s10a"; im, m, z = salon(t, c, C["entree2"] - c, "r_table"); a_ = mot(q, "manque") - .3; b_ = mot(q, "zéro") - .15; r_table(im, m, z, t, c, [(c, "paume"), (a_, "doigt"), (b_, "haut")], k=q, g=15, yeux="camera"); table(im, m, z)
    if t > a_: pop(im, X.terminal(l=300), t, a_, 830, 330, 4 + TOUR(t)); pop(im, HB.carte(330, 170, (("0 €", 124, HB.ROUGE, 86),), (255, 255, 255)), t, b_, 290, 270, -5 + TOUR(t, 1.4, 5))
    return im
def p_entree2(t): c = C["entree2"]; return entre(t, c + .14, FILLE, c - .12, lambda: HB.film(p_fillette(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, g=44))

# --------------------------------------------------------------- salon : que faire ?
def p_sortie2(t): c = C["sortie2"]; return sort(t, c, lambda: HB.film(p_compris(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kM="s15a", g=46))
def p_merci(t):
    """« Si, si tu en as envie ! Un pourboire, c'est un merci. Pas une taxe. »"""
    c = C["merci"]; q = "s15b"; im, m, z = salon(t, c, C["devant"] - c, "r_table"); a_ = mot(q, "merci") - .2; b_ = mot(q, "Pas") - .1; r_table(im, m, z, t, c, [(c, "ouvre"), (a_, "moi"), (b_, "haut")], k=q, g=17); table(im, m, z); pop(im, HB.carte(760, 130, (("UN MERCI", 92, (255, 255, 255), 64),), (46, 125, 80)), t, a_, 540, 170, -1 + TOUR(t, .6)); pop(im, HB.carte(760, 130, (("UNE TAXE", 92, (255, 255, 255), 64),), HB.ROUGE), t, b_, 540, 330, 1 + TOUR(t + 1, .6)); X.croix(im, 540, 330, 110, ss(seg(t, b_ + .4, b_ + .75)), (24, 18, 20), 24) if t > b_ + .4 else None; return im
def p_devant(t): c = C["devant"]; q = "s16a"; im, m, z = salon(t, c, C["cherche"] - c, "m_table"); m_table(im, m, z, t, c, [(c, "genou"), (T[q] + .3, "ouvre")], [(c, "tel")], k=q, muet="ferme", g=18, oreilles_=6); table(im, m, z); return im
def p_cherche(t):
    """« Tu cherches la ligne : sans pourboire, ou autre montant. Et tu prends ton temps. »"""
    c = C["cherche"]; q = "s16b"; im, m, z = salon(t, c, C["serveur"] - c, "r_table"); a_ = mot(q, "sans") - .2; b_ = mot(q, "prends") - .3; r_table(im, m, z, t, c, [(c, "doigt"), (b_, "ouvre")], k=q, g=19); table(im, m, z); pop(im, etape(0, "« Sans pourboire »", "oui"), t, a_, 540, 170, 0, 1, .36); pop(im, etape(1, "« Autre montant »", "oui"), t, mot(q, "autre") - .15, 540, 315, 0, 1, .36); pop(im, etape(2, "Prends ton temps", "oui"), t, b_, 540, 460, 0, 1, .36); return im
def p_serveur(t):
    c = C["serveur"]; q = "s17a"; im, m, z = salon(t, c, C["regarde"] - c, "r_serre"); a_ = mot(q, "demande") - .2; r_table(im, m, z, t, c, [(c, "paume"), (a_, "haut"), (mot(q, "serveur") - .5, "ouvre")], k=q, g=20, yeux=lambda v: "camera"); table(im, m, z); pop(im, X.bulle("ÇA VA AU SERVEUR ?", 88, -1), t, a_ + .3, 560, 220, -2 + TOUR(t)); return im
def p_regarde(t): c = C["regarde"]; q = "s17b"; im, m, z = salon(t, c, C["souris"] - c, "m_debout"); mouton(im, m, z, t, c, [(c, "joue"), (T[q] + .3, "tete")], [(c, "bas")], corps="droit", k=q, muet="ferme", g=21, oreilles_=10, yeux=lambda v: "choc" if v > T[q] + .6 else "base"); return im
def p_souris(t):
    c = C["souris"]; q = "s17c"; im, m, z = salon(t, c, C["toi"] - c, "r_serre"); s_ = mot(q, "souris") - .3; r_table(im, m, z, t, c, [(c, "genou"), (T[q], "doigt"), (s_, "moi")], k=q, g=22, yeux=lambda v: "camera", clin=(s_ + .2, s_ + .5)); table(im, m, z); return im
def p_toi(t):
    def persos(im, m, z, t, c, t2):
        k = "s18a"; r_table(im, m, z, t, c, [(c, "menton"), (T[k] - .02, "moi"), (t2 - .02, "ouvre")], k=k, clin=(fin_de(k) - .02, fin_de(k) + .26), g=6)
        m_table(im, m, z, t, c, [(c, "haut")] + [(c + .5 + .42 * i, ("ouvre", "haut")[i % 2]) for i in range(int((fin_de(k) + .4 - c - .5) / .42))], [(c, "genou")], muet="sourire", g=8, amp=1.3); table(im, m, z)
    return commentaire(t, C["toi"], "s18a", persos=persos)

# --------------------------------------------------------------- la fable : l'aubergiste et son ardoise
AUBERGE = lambda z, cx, cy, t, c, d, zoom=.03: vue_nb(decor_nb("nb_decor_auberge"), z, cx, cy, t, c, d, zoom)
def aub(im, m, z, t, c, gauche=None, droite=None, x=290, y=1705, e=1.0, **o): return ep42_rig.jeu(im, m, z, "aubergiste42", t, c, gauche, droite, x=x, y=y, e=e, **o)
def cli(im, m, z, t, c, gauche=None, droite=None, x=800, y=1705, e=.92, **o): return ep42_rig.jeu(im, m, z, "client42", t, c, gauche, droite, x=x, y=y, e=e, **o)
def fille(im, m, z, t, c, gauche=None, droite=None, x=780, y=1705, e=.72, **o): return ep42_rig.jeu(im, m, z, "fillette", t, c, gauche, droite, x=x, y=y, e=e, **o)
@functools.lru_cache(8)
def objet_nb(nom, h, e=0): c = X.reduit(net(nom), h); return X.contour(c, e) if e else c
@functools.lru_cache(16)
def ardoise(n, zero=False, h=430):
    """l'ardoise de l'aubergiste : une, deux, trois pièces (dessinées à la craie), et le zéro de la petite fille"""
    c = objet_nb("nb_ardoise", h).copy(); lg = c.shape[1]; R_ = h * .115; P = [(lg * (.24 + .26 * i), h * (.38 if zero else .5)) for i in range(3)]
    for i in range(n):
        for j in range(i + 1): x, y = P[i][0] + (j - i / 2) * R_ * .75, P[i][1] - (h * .02 * j); cv2.circle(c, (int(x), int(y)), int(R_ * .62), (238, 238, 238, 255), 5, cv2.LINE_AA)
    if zero: cv2.ellipse(c, (int(lg * .5), int(h * .72)), (int(R_ * .8), int(R_ * 1.1)), 0, 0, 360, (250, 250, 250, 255), 9, cv2.LINE_AA)
    return c
def p_boite(t):
    """« il y a une petite boîte sur le comptoir. Chacun y met ce qu'il veut. »"""
    c = C["boite"]; q = "s03a"; im, m, z = AUBERGE(1.04, 545, 950, t, PLAN2, 6.); bo = mot(q, "boîte") - .3; me = mot(q, "Chacun") - .1; aub(im, m, z, t, c, [(c, "hanche")], [(c, "ouvre")], g=21, muet="base"); cli(im, m, z, t, c, [(c, "bas"), (me, "tend")], [(c, "bas")], g=22, muet="mi"); HB.tourne(im, objet_nb("nb_tirelire", 210), *m(550, ep42_rig.YCOMPTOIR - 90), z * r(seg(t, bo, bo + .4)), 0)
    for i in range(3):
        u = seg(t, me + .4 + .5 * i, me + .9 + .5 * i)
        if 0 < u < 1: HB.tourne(im, X.piece(84), *m(640 - 90 * u, ep42_rig.YCOMPTOIR - 260 + 150 * u * u), z, 200 * u)
    return im
def p_ardoise(t):
    """« l'aubergiste enlève la boîte. À la place, il tend une ardoise à chaque client. »"""
    c = C["ardoise"]; q = "s04a"; en = mot(q, "enlève") - .1; ar = mot(q, "ardoise") - .5; im, m, z = AUBERGE(1.04, 545, 950, t, c, C["pieces"] - c); aub(im, m, z, t, c, [(c, "bas")], [(c, "tend"), (en + .3, "bas"), (ar, "tend")], g=23, muet="base"); cli(im, m, z, t, c, [(c, "bas"), (ar + .5, "leve")], [(c, "bas")], g=24, muet=lambda v: "ferme" if v < ar + .4 else "o"); u = ss(seg(t, en, en + .7)); HB.tourne(im, objet_nb("nb_tirelire", 210), *m(550 - 460 * u, ep42_rig.YCOMPTOIR - 90 + 260 * u * u), z, -14 * u, 1 - ss(seg(u, .8, 1))) if u < 1 else None
    HB.tourne(im, ardoise(0), *m(545, 1130), z * r(seg(t, ar, ar + .4)), 2 + TOUR(t)) if t > ar else None; return im
def p_pieces(t):
    """« une pièce, deux pièces… ou trois pièces ? »"""
    c = C["pieces"]; q = "s05a"; W_ = [a_ for w, a_, _ in [(w, T[q] + a, b) for w, a, b in MOTS[q]] if w.lower().startswith("pièce")]; W_ = (W_ + [T[q] + 1.2, T[q] + 2., T[q] + 2.8])[:3]; n = sum(t > a_ - .25 for a_ in W_); im, m, z = AUBERGE(1.34, 430, 880, t, c, C["euh"] - c, .04); aub(im, m, z, t, c, [(c, "hanche")], [(c, "tend")], k=q, amp=1.3, g=25, x=250); cli(im, m, z, t, c, [(c, "bas")], [(c, "bas")], x=900, muet="o", g=26); HB.tourne(im, ardoise(n), *m(600, 1080), z * 1.1, -2 + TOUR(t)); return im
def p_euh(t):
    """« Euh… eh bien… deux pièces, alors. »"""
    c = C["euh"]; q = "s06a"; d_ = mot(q, "deux") - .2; im, m, z = AUBERGE(1.42, 730, 860, t, c, C["milieu"] - c, .04); aub(im, m, z, t, c, [(c, "hanche")], [(c, "tend")], x=190, g=27, muet="base"); HB.tourne(im, ardoise(3), *m(470, 1130), z * .8, 2); cli(im, m, z, t, c, [(c, "leve"), (d_, "doigt")], [(c, "salut"), (d_, "bas")], k=q, amp=1.2, g=28); [HB.tourne(im, X.goutte(52), *m(ep42_rig.FRONT[0] + 26 * i, ep42_rig.FRONT[1] + 60 * (((t - c) * .7 + i * .5) % 1.)), z, 0, 1 - ss(seg(((t - c) * .7 + i * .5) % 1., .7, 1))) for i in range(2)]; return im
def p_milieu(t):
    """« Derrière lui, toute la file regarde. Il voulait ne rien donner. Il a choisi le milieu. »"""
    c = C["milieu"]; q = "s07a"; mi = mot(q, "choisi") - .2; im, m, z = AUBERGE(1.04, 545, 950, t, c, C["quoi"] + .9 - c); u = ss(seg(t, c + .1, c + .7)); HB.tourne(im, objet_nb("nb_file", 620), *m(720 + 700 * (1 - u), 1180), z, 0); cli(im, m, z, t, c, [(c, "bas"), (mi, "tend")], [(c, "salut"), (mi, "bas")], x=430, g=29, muet="o", sens=1)
    if t > mi: pop(im, ardoise(3, h=360), t, mi, 700, 420, 2 + TOUR(t)); e = seg(t, mi + .3, mi + .8); cv2.ellipse(im, (700 + 6, 420), (96, 110), 0, -90, -90 + 360 * ss(e), (250, 250, 250), 14, cv2.LINE_AA)
    return im
def p_fillette(t):
    """« une petite fille arrive au comptoir. Elle prend la craie, et elle écrit un zéro. »"""
    c = C["fillette"]; q = "s11a"; cr = mot(q, "craie") - .3; ze = mot(q, "zéro") - .4; im, m, z = AUBERGE(1.04, 545, 950, t, FILLE, 6.); aub(im, m, z, t, c, [(c, "hanche")], [(c, "tend")], x=260, g=31, muet=lambda v: "base" if v < ze + .3 else "o"); fille(im, m, z, t, c, [(c, "bas"), (cr, "leve"), (ze, "doigt")] + [(ze + .16 * i, ("doigt", "leve")[i % 2]) for i in range(1, 5)], [(c, "hanche")], g=32, muet="base"); HB.tourne(im, ardoise(3, t > ze + .35), *m(560, 1080), z * 1.05, -2 + TOUR(t)); return im
def p_soupe(t):
    """« Voilà ! Et merci pour la soupe ! »"""
    c = C["soupe"]; q = "s12a"; im, m, z = AUBERGE(1.40, 660, 1040, t, c, C["terminal"] - c, .05); aub(im, m, z, t, c, [(c, "hanche")], [(c, "salut")], x=200, g=33, muet="o"); HB.tourne(im, ardoise(3, True), *m(500, 1180), z, 3 + TOUR(t)); fille(im, m, z, t, c, [(c, "leve")], [(c, "haut"), (T[q] + .5, "salut"), (T[q] + .8, "haut"), (T[q] + 1.1, "salut")], k=q, amp=1.4, g=34, e=.82); return im

# --------------------------------------------------------------- aujourd'hui
def p_terminal(t):
    c = C["terminal"]; q = "s13a"; im = rayons(t, 16, 214, 166); te = mot(q, "terminal") - .3; u = ss(seg(t, te - .1, te + .3)); HB.tourne(im, ardoise(3, h=520), 540, 830, r(seg(t, c, c + .4)) * (1 - u), 0) if u < 1 else None; HB.tourne(im, X.terminal(l=600, nb=True), 540, 830, r(seg(t, te, te + .45)), TOUR(t, 1.2)) if t > te else None; return im
def p_double(t):
    """« les paiements avec pourboire ont plus que doublé en France, entre 2023 et 2025. »"""
    c = C["double"]; q = "s13b"; im = rayons(t, 16, 220, 172); d_ = mot(q, "doublé") - .4; B0 = 1275; H1 = 250; H2 = H1 * 9.54 / 4.19; e1 = ss(seg(t, T[q] + 1.0, T[q] + 1.6)); e2 = ss(seg(t, d_, d_ + .9)); pop(im, HB.carte(960, 220, (("PAIEMENTS AVEC POURBOIRE", 72, HB.ENCRE, 72), ("France, Lightspeed", 60, (90, 90, 90), 164)), (248, 248, 248)), t, c + .05, 540, 290, -1.5)
    if e1 > 0:
        cv2.line(im, (110, B0), (970, B0), (16, 16, 16), 10, cv2.LINE_AA)
        for x, hh, col, nom, v, e in ((320, H1 * e1, (206, 206, 206), "2023", "4,2 %", e1), (760, H2 * e2, (250, 250, 250), "2025", "9,5 %", e2)):
            if hh > 8: b_ = X.barre(hh, 280, col); HB.tourne(im, b_, x, B0 - b_.shape[0] / 2 + 6, 1)
            HB.tourne(im, HB.texte(nom, 82, (250, 250, 250), 10), x, B0 + 76, 1)
            if e > .9: HB.tourne(im, HB.texte(v, 120, (250, 250, 250), 12), x, B0 - hh - 76, 1, TOUR(t))
    return im
def p_compris(t):
    """« en France, le service est déjà compris dans l'addition. »"""
    c = C["compris"]; q = "s14a"; im = rayons(t, 16, 212, 164); HB.tourne(im, X.addition(700, True), 540, 800, r(seg(t, c, c + .45)), -2 + TOUR(t)); co = mot(q, "compris") - .3; pop(im, X.tampon("DÉJÀ PAYÉ", 150, (30, 30, 30)), t, co, 640, 560, -9, d=.22); return im

# --------------------------------------------------------------- montage
PLAN2 = mot("s02b", "Allons") - .12 + 2.05; FILLE = fin_de("s10a") + .10 + 1.05
prepare([("vingt", 0., p_vingt), ("crois", T["s01b"] - .14, p_crois), ("ecran", T["s02a"] - .16, p_ecran), ("zero", T["s02b"] - .14, p_zero), ("allons", mot("s02b", "Allons") - .12, p_allons), ("boite", PLAN2, p_boite), ("ardoise", T["s04a"] - .20, p_ardoise), ("pieces", T["s05a"] - .16, p_pieces), ("euh", T["s06a"] - .16, p_euh),
         ("milieu", T["s07a"] - .22, p_milieu), ("quoi", T["s08a"] - .60, p_quoi), ("non", mot("s08a", "pouvait") - .16, p_non), ("ecrit", T["s08b"] - .14, p_ecrit), ("quiz", T["s09a"] - .30, p_quiz), ("manque", mot("s10a", "Ce") - .10, p_manque), ("entree2", fin_de("s10a") + .10, p_entree2), ("fillette", FILLE, p_fillette), ("soupe", T["s12a"] - .20, p_soupe),
         ("terminal", T["s13a"] - .25, p_terminal), ("double", T["s13b"] - .20, p_double), ("compris", T["s14a"] - .20, p_compris), ("sortie2", T["s15a"] - .62, p_sortie2), ("merci", T["s15b"] - .14, p_merci), ("devant", T["s16a"] - .16, p_devant), ("cherche", T["s16b"] - .14, p_cherche), ("serveur", T["s17a"] - .14, p_serveur), ("regarde", T["s17b"] - .16, p_regarde),
         ("souris", T["s17c"] - .14, p_souris), ("toi", T["s18a"] - .20, p_toi), ("fin", T["fin"] - .30, MO.fin)], {"boite", "ardoise", "pieces", "euh", "milieu", "fillette", "soupe", "terminal", "double", "compris"})
def bruits():
    """(nom, instant, volume) ; une seule cloche, sur la bonne réponse"""
    t, M = C, mot; F = [("toc", .05, .3), ("swish", t["crois"], .16), ("swish", t["ecran"], .16)] + [("pop", M("s02a", w) - .1, .42) for w in ("dix", "quinze", "vingt")] + [("swish", t["zero"], .16), ("pop", M("s02b", "quatrième") - .3, .45), ("tele", t["allons"] + .15, .5), ("souffle", t["allons"] + .9, .42)]
    F += [("pop", M("s03a", "boîte") - .3, .4)] + [("piece", M("s03a", "Chacun") + .75 + .5 * i, .4) for i in range(3)] + [("swish", M("s04a", "enlève") - .1, .26), ("toc", M("s04a", "ardoise") - .4, .4), ("toc", T["s05a"] + 1.0, .3), ("swish", t["euh"], .16), ("swish", t["milieu"] + .1, .24), ("pop", M("s07a", "choisi") - .15, .45), ("souffle", t["quoi"] + .05, .42), ("swish", t["ecrit"], .16)]
    F += [("swish", t["quiz"], .16), ("ding", T["s10a"] + .10, .42), ("pop", M("s10a", "manque") - .25, .42), ("pop", M("s10a", "zéro") - .1, .5), ("tele", t["entree2"] + .02, .4), ("souffle", t["entree2"] + .3, .42)] + [("toc", M("s11a", "zéro") - .35 + .16 * i, .28) for i in range(3)] + [("swish", t["soupe"], .16), ("pop", M("s13a", "terminal") - .25, .5), ("pop", t["double"] + .05, .4)]
    F += [("swish", T["s13b"] + 1.0, .24), ("swish", M("s13b", "doublé") - .4, .28), ("pop", M("s13b", "doublé") + .45, .45), ("toc", M("s14a", "compris") - .25, .7), ("souffle", t["sortie2"] + .05, .42), ("swish", t["merci"], .16), ("pop", M("s15b", "merci") - .2, .42), ("pop", M("s15b", "Pas") - .1, .42), ("swish", t["devant"], .16), ("swish", t["cherche"], .16)]
    return F + [("pop", M("s16b", "sans") - .2, .42), ("pop", M("s16b", "autre") - .15, .42), ("pop", M("s16b", "prends") - .3, .42), ("swish", t["serveur"], .16), ("pop", M("s17a", "demande") + .1, .42), ("swish", t["regarde"], .16), ("swish", t["souris"], .16), ("swish", t["toi"], .16), ("pop", t["toi"] + .25, .4), ("tele", t["fin"] + .3, .35)]
def couverture():
    """le mouton attablé, le terminal géant, le bouton qui manque"""
    c = C["vingt"]; t = 1.2; im, m, z = salon(t, c, 4., "m_table", 0); m_table(im, m, z, t, -3., [(-3., "haut")], [(-3., "tel_haut")], muet="o", amp=0); table(im, m, z); g = np.linspace(0, 1, H)[:, None, None]; im *= 1 - .5 * np.clip((.30 - g) / .30, 0, 1); HB.tourne(im, X.terminal(l=400), 260, 420, 1, -6)
    HB.tourne(im, HB.texte("IL MANQUE", 180, (255, 255, 255), 18), 540, 1325, 1, -3); HB.tourne(im, HB.texte("UN BOUTON", 198, HB.JAUNE, 18), 540, 1485, 1, -3); HB.tourne(im, HB.carte(420, 92, (("ÉPISODE 42", 62, (255, 255, 255), 45),), HB.ROUGE), 540, 1745, 1); return im
if __name__ == "__main__":
    if ARGS[:1] == ["--images"]: planche([float(x) for x in ARGS[1].split(",")], ARGS[2], int(ARGS[3]) if len(ARGS) > 3 else 6, float(ARGS[4]) if len(ARGS) > 4 else .3)
