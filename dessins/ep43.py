"""Épisode 43 « La roue qui te fait gagner » : le marchand de casseroles et sa roue. usage : python ep43.py --images t1,t2,… sortie.jpg [colonnes] [échelle]
Mise en scène : le mouton saute de joie à droite, sous les confettis, puis s'assoit par terre à côté de sa pile de casseroles ; le renard, à gauche, a un pied sur le pouf, puis s'appuie contre le mur."""
import sys; ARGS = sys.argv[1:]
from moteur import *
from PIL import Image, ImageDraw
import moteur as MO, accessoires as X, ep43_rig
from ep34_formes import etape
charge("roue", [("s01a", .30), ("s01b", .20), ("s02a", .24), ("s02b", .22), ("s03a", 1.10), ("s04a", .45), ("s05a", .40), ("s06a", .30), ("s07a", .45), ("s08a", .85), ("s08b", .25), ("s09a", .50), ("s10a", 3.12), ("s11a", 1.15),
                ("s12a", .35), ("s13a", .55), ("s13b", .45), ("s14a", .45), ("s15a", .85), ("s15b", .22), ("s16a", .35), ("s16b", .22), ("s17a", .30), ("s17b", .30), ("s17c", .22), ("s18a", .45), ("fin", .80)], "LA ROUE DE LA CHANCE", "gagné ! … comme tout le monde")
telephone_de("roue"); EP.update(num=43, nom="EP43_La_roue_qui_te_fait_gagner", titre_fin=T["s02a"] - .30); r = HB.ressort; TOUR = lambda t, k=1., v=4.: k * math.sin(t * v)
def pop(im, c, t, t0, x, y, deg=0., k=1., d=.4, op=1.): HB.tourne(im, c, x, y, k * r(seg(t, t0, t0 + d)), deg, op) if t > t0 else None
XG, XD = 330, 800
CADRES.update({"joie": (1.46, 760, 960), "joie_g": (1.36, 640, 960), "joie_serre": (1.74, 790, 890), "r_pas": (1.56, 372, 890), "r_pas_serre": (1.86, 372, 830), "mur": (1.62, 352, 880), "pots": (1.50, 760, 1180), "quiz": (1.04, 545, 850), "deux": (1.04, 545, 850)})
def m_joie(im, m, z, t, c, droite, gauche=None, **o): mouton(im, m, z, t, c, droite, gauche, corps="course", x=XD, **o)
def m_pots(im, m, z, t, c, droite, gauche=None, **o):
    """assis par terre à côté de la pile de casseroles"""
    mouton(im, m, z, t, c, droite, gauche or [(c, "genou")], corps="tailleur", x=XD - 60, y=1668, **o); g = ep43_rig.pile(); HB.tourne(im, g, *m(1006, 1690 - g.shape[0] / 2), z)
def r_pas(im, m, z, t, c, seq, gauche=None, **o): meuble(im, m, z, "pouf", ep43_rig.XPAS); renard(im, m, z, t, c, seq, corps="pas", x=XG, gauche=gauche or [(c, "hanche")], **o)
def r_mur(im, m, z, t, c, seq, gauche=None, **o): renard(im, m, z, t, c, seq, x=XG - 8, corps="appuye", gauche=gauche or [(c, "poche")], **o)
def grande_roue(im, x, y, l, a, cases=("− 20 %",) * 8, nb=False, k=1.):
    HB.tourne(im, X.roue(cases, l, nb), x, y, k, a); HB.tourne(im, X.fleche_roue(int(l * .16), nb), x, y - l * .5 * k, k)
def lance(t, t0, d, tours=4., fin_=22.):
    """angle d'une roue lancée à t0 qui s'arrête en douceur d secondes plus tard"""
    u = seg(t, t0, t0 + d); return fin_ - 360 * tours * (1 - u) ** 3

# --------------------------------------------------------------- salon : gagné !
def p_gagne(t):
    """« J'ai gagné ! J'ai gagné ! La roue s'est arrêtée sur moins vingt pour cent ! »"""
    c = C["gagne"]; q = "s01a"; im, m, z = salon(t, c, C["crois"] - c, "joie"); X.confettis(im, t, -.6, 70); ro = mot(q, "roue") - .2; v_ = mot(q, "vingt") - .3; m_joie(im, m, z, t, c, [(c, "haut"), (c + .5, "ouvre"), (c + 1., "haut"), (ro, "montre"), (v_, "haut")], [(c, "tel_haut")], k=q, muet="sourire", amp=1.4, g=10, base=-1); X.confettis(im, t, -.6, 22, graine=6); return im
def p_crois(t):
    c = C["crois"]; q = "s01b"; im, m, z = salon(t, c, C["bam"] - c, "r_pas_serre"); r_pas(im, m, z, t, c, [(c, "menton"), (mot(q, "chance") - .4, "paume")], k=q, yeux=lambda v: "sourcil" if v < T[q] + .9 else "camera"); X.confettis(im, t, c - 1.6, 26, graine=5); return im
def p_bam(t):
    """« J'ai tourné une seule fois, et bam ! Le gros lot ! »"""
    c = C["bam"]; q = "s02a"; b_ = mot(q, "bam") - .05; im, m, z = salon(t, c, C["perd"] - c, "joie_g"); X.confettis(im, t, b_, 60, graine=7) if t > b_ else None; m_joie(im, m, z, t, c, [(c, "ouvre"), (b_, "haut")], [(c, "tel_haut")], k=q, muet="sourire", amp=1.3, g=11, base=-1); grande_roue(im, 262, 470, 440, lance(t, c + .2, max(.6, b_ - c - .2)), k=r(seg(t, c, c + .4))); X.confettis(im, t, b_, 24, graine=8) if t > b_ else None; return im
def p_perd(t):
    """« Et il y avait une case où l'on perd ? »"""
    c = C["perd"]; q = "s02b"; im, m, z = salon(t, c, C["allons"] - c, "r_pas"); p_ = mot(q, "perd") - .3; r_pas(im, m, z, t, c, [(c, "doigt"), (p_, "ouvre")], k=q, yeux=lambda v: "sourcil" if v > p_ else "camera", g=12); grande_roue(im, 820, 420, 460, 22 + 26 * ss(seg(t, c + .3, p_ + .6)), k=r(seg(t, c, c + .4))); return im
def p_allons(t): c = C["allons"]; q = "s02b"; return entre(t, c + .72, PLAN2, c + .30, lambda: HB.film(p_ennui(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kR=q))
def p_quoi(t): c = C["quoi"]; return sort(t, c, lambda: HB.film(p_chance(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kM="s08a", g=42))
def p_vraiment(t): c = C["vraiment"]; q = "s08a"; im, m, z = salon(t, c, C["suivant"] - c, "joie_serre"); m_joie(im, m, z, t, c, [(c, "ouvre"), (mot(q, "gagné") - .3, "haut")], [(c, "hanche")], k=q, muet="ferme", amp=1.2, g=13); return im
def p_suivant(t): c = C["suivant"]; q = "s08b"; im, m, z = salon(t, c, C["quiz"] - c, "mur"); e_ = mot(q, "Et") - .1; r_mur(im, m, z, t, c, [(c, "paume"), (e_, "doigt")], k=q, g=14, yeux=lambda v: "sourcil" if v > e_ else "camera"); return im
def p_quiz(t):
    c = C["quiz"]
    def persos(im, m, z, t, c, q0, r0, kR):
        r_pas(im, m, z, t, c, [(c, "doigt"), (T["s09a"] + .02, "paume"), (q0 + .1, "menton"), (r0 - .05, "haut")], k=kR, yeux=lambda v: "camera" if v < q0 + 1.2 or v > r0 else "sourcil", amp=.8, g=3, fin=r0 + 3)
        m_pots(im, m, z, t, c, [(c, "genou"), (q0, "joue"), (r0 + .5, "haut")], [(c, "genou"), (r0 + .5, "ouvre")], muet="ferme" if t < r0 + .45 else "o", g=4, fin=r0 + 3, base=2 if q0 < t < r0 else 0)
    return quiz(t, c, "s09a", "s10a", "Pourquoi la roue te fait toujours gagner ?", ("Par", "gentillesse"), ("Pour que tu", "aies envie d’acheter"), None, persos=persos)
def p_cadeau(t):
    """« Une remise, tu l'oublies. Mais un cadeau que tu as gagné, tu veux t'en servir. »"""
    c = C["cadeau"]; q = "s10a"; im, m, z = salon(t, c, C["entree2"] - c, "r_pas"); a_ = mot(q, "remise") - .2; b_ = mot(q, "cadeau") - .2; r_pas(im, m, z, t, c, [(c, "bas"), (a_, "paume"), (b_, "haut")], k=q, g=15, yeux="camera"); pop(im, HB.carte(900, 130, (("UNE REMISE : TU L’OUBLIES", 76, HB.ENCRE, 64),), (226, 226, 226)), t, a_, 540, 170, -1 + TOUR(t, .6)); pop(im, HB.carte(940, 130, (("UN CADEAU GAGNÉ : TU T’EN SERS", 70, (255, 255, 255), 64),), HB.ROUGE), t, b_, 540, 330, 1 + TOUR(t + 1, .6)); return im
def p_entree2(t): c = C["entree2"]; return entre(t, c + .14, SOIR, c - .12, lambda: HB.film(p_derriere(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, g=44))

# --------------------------------------------------------------- salon : que faire ?
def p_sortie2(t): c = C["sortie2"]; return sort(t, c, lambda: HB.film(p_adresse(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kM="s15a", g=46))
def p_marche(t):
    """« Non, elle marche peut-être. Mais si tout le monde gagne, ce n'est pas un cadeau. »"""
    c = C["marche"]; q = "s15b"; im, m, z = salon(t, c, C["affaire"] - c, "mur"); a_ = mot(q, "tout") - .2; r_mur(im, m, z, t, c, [(c, "ouvre"), (mot(q, "Mais") - .1, "doigt"), (mot(q, "cadeau") - .5, "paume")], k=q, g=17); pop(im, HB.carte(980, 250, (("SI TOUT LE MONDE GAGNE", 92, HB.ENCRE, 74), ("CE N’EST PAS UN CADEAU", 98, HB.ROUGE, 176))), t, a_, 540, 215, -1.5 + TOUR(t, .7)); return im
def p_affaire(t): c = C["affaire"]; q = "s16a"; im, m, z = salon(t, c, C["compare"] - c, "pots"); m_pots(im, m, z, t, c, [(c, "ouvre"), (mot(q, "bonne") - .3, "montre")], [(c, "genou")], k=q, muet="ferme", g=18, oreilles_=6); return im
def p_compare(t):
    """« Compare le prix final ailleurs. Et demande-toi : est-ce que je le voulais, avant la roue ? »"""
    c = C["compare"]; q = "s16b"; im, m, z = salon(t, c, C["presser"] - c, "r_pas"); b_ = mot(q, "voulais") - .5; r_pas(im, m, z, t, c, [(c, "haut"), (mot(q, "Et") - .05, "moi"), (b_, "paume")], k=q, g=19); pop(im, etape(0, "Compare le prix final ailleurs", "oui"), t, T[q], 540, 180, 0, 1, .36); pop(im, etape(1, "Je le voulais, avant la roue ?", "oui"), t, b_, 540, 330, 0, 1, .36); return im
def p_presser(t):
    """« Si c'est non, ferme la page. Et si c'est oui, prends la remise sans te presser. »"""
    c = C["presser"]; q = "s17a"; im, m, z = salon(t, c, C["compteur"] - c, "mur"); a_ = mot(q, "non") - .2; b_ = mot(q, "oui") - .2; r_mur(im, m, z, t, c, [(c, "haut"), (b_, "ouvre")], k=q, g=20, yeux=lambda v: "camera"); pop(im, etape(0, "NON : ferme la page", "non"), t, a_, 540, 180, 0, 1, .36); pop(im, etape(1, "OUI : prends la remise, sans te presser", "oui"), t, b_, 540, 330, 0, 1, .36); return im
def compteur(s, l=620, nb=False): return X.chrono(f"{int(s) // 60}:{int(s) % 60:02d}\nVITE", l, nb)
def p_compteur(t): c = C["compteur"]; q = "s17b"; im, m, z = salon(t, c, C["demain"] - c, "pots"); d_ = mot(q, "deux") - .3; m_pots(im, m, z, t, c, [(c, "tete"), (d_, "un")], [(c, "tel")], k=q, muet="o", g=21, amp=1.3, yeux=lambda v: "choc" if v > T[q] + .2 else "base"); pop(im, compteur(120 - max(0, int(t - c)), 300), t, T[q], 260, 330, -5 + TOUR(t, 3, 14)); return im
def p_demain(t):
    c = C["demain"]; q = "s17c"; im, m, z = salon(t, c, C["toi"] - c, "r_pas"); ro = mot(q, "roue") - .3; r_pas(im, m, z, t, c, [(c, "paume"), (ro, "haut")], k=q, g=22, yeux=lambda v: "camera"); grande_roue(im, 820, 420, 440, 40 * (t - ro) if t > ro else 0, k=r(seg(t, ro, ro + .4))) if t > ro else None; return im
def p_toi(t):
    def persos(im, m, z, t, c, t2):
        k = "s18a"; r_pas(im, m, z, t, c, [(c, "menton"), (T[k] - .02, "moi"), (t2 - .02, "ouvre")], k=k, clin=(fin_de(k) - .02, fin_de(k) + .26), g=6)
        m_pots(im, m, z, t, c, [(c, "haut")] + [(c + .5 + .42 * i, ("ouvre", "haut")[i % 2]) for i in range(int((fin_de(k) + .4 - c - .5) / .42))], [(c, "genou")], muet="sourire", g=8, amp=1.3)
    return commentaire(t, C["toi"], "s18a", persos=persos)

# --------------------------------------------------------------- la fable : le marchand de casseroles
FOIRE = lambda z, cx, cy, t, c, d, zoom=.03: vue_nb(decor_nb("nb_decor_foire"), z, cx, cy, t, c, d, zoom)
def forain(im, m, z, t, c, gauche=None, droite=None, x=290, y=1705, e=.96, **o): return ep43_rig.jeu(im, m, z, "forain", t, c, gauche, droite, x=x, y=y, e=e, **o)
def dame(im, m, z, t, c, gauche=None, droite=None, x=810, y=1705, e=.95, **o): return ep43_rig.jeu(im, m, z, "dame43", t, c, gauche, droite, x=x, y=y, e=e, **o)
def gamin(im, m, z, t, c, gauche=None, droite=None, x=780, y=1705, e=.74, **o): return ep43_rig.jeu(im, m, z, "gamin", t, c, gauche, droite, x=x, y=y, e=e, **o)
@functools.lru_cache(8)
def objet_nb(nom, h, e=0): c = X.reduit(net(nom), h); return X.contour(c, e) if e else c
def roue_nb(im, m, z, a, x=560, y=820, l=560, cases=("GAGNÉ",) * 8, sol=1690):
    """la roue de la foire sur son pied"""
    p = objet_nb("nb_roue_pied", int(sol - y + l * .56)); HB.tourne(im, p, *m(x, sol - p.shape[0] / 2), z); X_, Y_ = m(x, y); HB.tourne(im, X.roue(cases, l, True), X_, Y_, z, a); HB.tourne(im, X.fleche_roue(int(l * .16), True), *m(x, y - l * .5), z)
MUET = ("?",) * 8
def p_ennui(t):
    """« un marchand de casseroles s'ennuie. Personne ne s'arrête devant son étal. »"""
    c = C["ennui"]; q = "s03a"; pe = mot(q, "Personne") - .2; im, m, z = FOIRE(1.04, 545, 950, t, PLAN2, 6.); forain(im, m, z, t, c, [(c, "hanche")], [(c, "bas"), (pe, "ouvre")], x=420, g=21, muet="ferme", base=4); [HB.tourne(im, objet_nb("nb_casserole", 210), *m(760 + 40 * (i % 2), 1610 - 150 * i), z, (-3, 4, -2)[i]) for i in range(3)]; return im
def p_roue(t):
    """« il installe une grande roue en bois. Un tour gratuit pour tout le monde ! »"""
    c = C["roue"]; q = "s04a"; ro = mot(q, "roue") - .5; gr = mot(q, "gratuit") - .2; im, m, z = FOIRE(1.04, 545, 950, t, c, C["approchez"] - c); u = seg(t, ro, ro + .45); roue_nb(im, m, z, 60 * max(0, t - ro - .5), x=690, y=820 - 900 * (1 - ss(u)), cases=MUET, sol=1690 - 900 * (1 - ss(u))) if u > 0 else None; forain(im, m, z, t, c, [(c, "bas"), (gr, "leve")], [(c, "bas"), (ro, "tend"), (gr, "haut")], x=230, g=22, muet="base"); pop(im, HB.texte("GRATUIT !", 210, (250, 250, 250), 15), t, gr, 540, 330, -4 + TOUR(t, 1.4)); return im
def p_approchez(t):
    c = C["approchez"]; q = "s05a"; to = mot(q, "Tournez") - .1; im, m, z = FOIRE(1.12, 520, 940, t, c, C["gagnee"] - c, .06); roue_nb(im, m, z, 70 * (t - c) + (240 * max(0, t - to)), x=700, cases=MUET); forain(im, m, z, t, c, [(c, "leve"), (to, "hanche"), (to + 1., "leve")], [(c, "haut"), (to, "tend"), (to + 1., "ouvre")], k=q, x=240, amp=1.6, g=24); return im
def p_gagnee(t):
    """« J'ai gagné ! Une remise sur une casserole ! Moi qui ne gagne jamais ! »"""
    c = C["gagnee"]; q = "s06a"; ca = mot(q, "casserole") - .4; im, m, z = FOIRE(1.12, 560, 960, t, c, C["chance"] - c, .05); roue_nb(im, m, z, lance(t, c - 1.2, 1.4, 3), x=330, y=800, l=500); dame(im, m, z, t, c, [(c, "leve"), (ca, "tend"), (mot(q, "Moi") - .1, "leve")], [(c, "haut")], k=q, amp=1.6, g=25, x=780); HB.tourne(im, objet_nb("nb_casserole", 220), *m(520, 1170), z * r(seg(t, ca, ca + .4)), TOUR(t, 3)) if t > ca else None; X.confettis(im, t, c - .2, 70, True, graine=9); return im
def p_chance(t):
    """« Elle n'avait pas besoin de casserole. Mais on ne laisse pas passer… un coup de chance. »"""
    c = C["chance"]; q = "s07a"; ch = mot(q, "passer") - .3; im, m, z = FOIRE(1.04, 545, 950, t, c, C["quoi"] + .9 - c); dame(im, m, z, t, c, [(c, "tend"), (ch, "leve")], [(c, "bas"), (ch, "haut")], x=640, g=26, muet="base"); [HB.tourne(im, objet_nb("nb_casserole", 220), *m(330 + 24 * (i % 2), 1600 - 160 * i), z * r(seg(t, c + .25 * i, c + .25 * i + .35)), (-3, 4, -4, 3)[i]) for i in range(4) if t > c + .25 * i]; pop(im, X.bulle("QUELLE CHANCE !", 110, 1), t, ch, 540, 330, -2 + TOUR(t)); return im
def p_derriere(t):
    """« un gamin curieux passe derrière la roue. Toutes les cases disent la même chose. »"""
    c = C["derriere"]; q = "s11a"; to = mot(q, "Toutes") - .2; im, m, z = FOIRE(1.04, 545, 950, t, SOIR, 6.); im *= .84; roue_nb(im, m, z, 24 * (t - c), x=400, y=800, l=620); gamin(im, m, z, t, c, [(c, "bas"), (to, "doigt")], [(c, "hanche"), (to, "salut")], g=31, x=860, muet=lambda v: "ferme" if v < to else "o")
    if t > to:
        for i in range(8): a = 24 * (t - c) + 45 * (i + .5) - 90; X_, Y_ = m(400 + 186 * math.cos(math.radians(a)), 800 + 186 * math.sin(math.radians(a))); e = seg(t, to + .16 * i, to + .16 * i + .4); cv2.ellipse(im, (int(X_), int(Y_)), (int(112 * z), int(52 * z)), a, 0, 360 * ss(e), (250, 250, 250), 8, cv2.LINE_AA) if e > 0 else None
    return im
def p_tous(t): c = C["tous"]; q = "s12a"; im, m, z = FOIRE(1.42, 700, 1080, t, c, C["ouvre"] - c, .05); im *= .84; roue_nb(im, m, z, 24 * (t - c) + 90, x=400, y=800, l=620); gamin(im, m, z, t, c, [(c, "leve")], [(c, "haut")], k=q, amp=1.5, g=32, x=800); pop(im, X.bulle("TOUT LE MONDE !", 104, 1), t, mot(q, "Tout") - .1, 440, 330, -2 + TOUR(t)); return im

# --------------------------------------------------------------- aujourd'hui
def p_ouvre(t):
    """« la roue s'ouvre toute seule sur les sites de vente. »"""
    c = C["ouvre"]; q = "s13a"; im = rayons(t, 16, 214, 166); o_ = mot(q, "ouvre") - .3 if any("ouvre" in w for w, *_ in MOTS[q]) else T[q] + 1.; ph, b = X.telephone(620, nb=True); HB.tourne(im, ph, 540, 830, r(seg(t, c, c + .4)), 0); [HB.tourne(im, objet_nb("nb_casserole", 130), 430 + 220 * (i % 2), 560 + 220 * (i // 2), r(seg(t, c, c + .4)), 0) for i in range(6)]; grande_roue(im, 540, 830, 640, 90 * (t - o_), nb=True, k=r(seg(t, o_, o_ + .5))) if t > o_ else None; return im
def p_adresse_(t):
    """« Pour la faire tourner, tu donnes ton adresse. Et un compteur te dit que ton cadeau disparaît dans dix minutes. »"""
    c = C["donnes"]; q = "s13b"; im = rayons(t, 16, 220, 172); a_ = mot(q, "adresse") - .4; k_ = mot(q, "compteur") - .3
    if t < k_ + .3: u = 1 - ss(seg(t, k_, k_ + .3)); grande_roue(im, 540, 640, 620, lance(t, a_ + .5, 1.6), nb=True, k=u); pop(im, formulaire(min(1., max(0., (t - a_) / .9))), t, c + .1, 540, 1130, 0, u)
    if t > k_: s = 600 - max(0, t - k_) * 3; pop(im, X.chrono(f"{int(s) // 60}:{int(s) % 60:02d}\nVITE !", 640, True), t, k_ + .15, 540, 800, TOUR(t, 2, 16))
    return im
def formulaire(e, l=800):
    n = int(e * 12); return _form(n, l)
@functools.lru_cache(32)
def _form(n, l=800):
    im, d, k = HB.toile(l + 20, 260); d.rounded_rectangle([10 * k, 10 * k, (l + 10) * k, 250 * k], 28 * k, fill=(248, 248, 248, 255), outline=X.I, width=7 * k); X._txt(d, k, l / 2 + 10, 64, "TON ADRESSE E-MAIL", 60, HB.ENCRE); d.rounded_rectangle([50 * k, 116 * k, (l - 30) * k, 222 * k], 16 * k, fill=(255, 255, 255, 255), outline=X.I, width=5 * k); X._txt(d, k, 78, 168, "mouton@mail "[:n], 62, HB.ENCRE, HB.OSW, "lm"); return HB.fini(im)
def p_adresse(t):
    """« Le cadeau, ce n'est pas toi qui le reçois. C'est toi qui le donnes : ton adresse. »"""
    c = C["adresse"]; q = "s14a"; im = rayons(t, 16, 212, 164); d_ = mot(q, "donnes") - .3; pop(im, ep43_rig.cadeau(440), t, c, 540, 830, TOUR(t, 1.4)); pop(im, HB.texte("TON ADRESSE", 180, (250, 250, 250), 14), t, d_, 540, 380, -3 + TOUR(t)); return im

# --------------------------------------------------------------- montage
PLAN2 = mot("s02b", "Allons") - .12 + 2.05; SOIR = fin_de("s10a") + .10 + 1.05
prepare([("gagne", 0., p_gagne), ("crois", T["s01b"] - .14, p_crois), ("bam", T["s02a"] - .16, p_bam), ("perd", T["s02b"] - .14, p_perd), ("allons", mot("s02b", "Allons") - .12, p_allons), ("ennui", PLAN2, p_ennui), ("roue", T["s04a"] - .20, p_roue), ("approchez", T["s05a"] - .16, p_approchez), ("gagnee", T["s06a"] - .16, p_gagnee),
         ("chance", T["s07a"] - .22, p_chance), ("quoi", T["s08a"] - .60, p_quoi), ("vraiment", mot("s08a", "vraiment") - .16, p_vraiment), ("suivant", T["s08b"] - .14, p_suivant), ("quiz", T["s09a"] - .30, p_quiz), ("cadeau", mot("s10a", "Une") - .10, p_cadeau), ("entree2", fin_de("s10a") + .10, p_entree2), ("derriere", SOIR, p_derriere), ("tous", T["s12a"] - .20, p_tous),
         ("ouvre", T["s13a"] - .25, p_ouvre), ("donnes", T["s13b"] - .20, p_adresse_), ("adresse", T["s14a"] - .20, p_adresse), ("sortie2", T["s15a"] - .62, p_sortie2), ("marche", T["s15b"] - .14, p_marche), ("affaire", T["s16a"] - .16, p_affaire), ("compare", T["s16b"] - .14, p_compare), ("presser", T["s17a"] - .14, p_presser), ("compteur", T["s17b"] - .16, p_compteur),
         ("demain", T["s17c"] - .14, p_demain), ("toi", T["s18a"] - .20, p_toi), ("fin", T["fin"] - .30, MO.fin)], {"ennui", "roue", "approchez", "gagnee", "chance", "derriere", "tous", "ouvre", "donnes", "adresse"})
def crans(t0, d, tours=4., n=None):
    """le « tac » de la roue à chaque case, de plus en plus lent"""
    a = [t0 + d * k / 240 for k in range(241)]; r_ = []; k0 = None
    for x in a:
        k = int((lance(x, t0, d, tours) + 3600) // 45)
        if k0 is not None and k != k0 and (not r_ or x - r_[-1] > .055): r_.append(x)
        k0 = k
    return [("toc", x, .2) for x in r_]
def bruits():
    """(nom, instant, volume) ; une seule cloche, sur la bonne réponse"""
    t, M = C, mot; F = [("vibre", .02, .3), ("pop", .15, .4), ("swish", t["crois"], .16), ("swish", t["bam"], .16)] + crans(t["bam"] + .2, max(.6, M("s02a", "bam") - .25 - t["bam"])) + [("pop", M("s02a", "bam") - .05, .55), ("swish", t["perd"], .16), ("tele", t["allons"] + .15, .5), ("souffle", t["allons"] + .9, .42)]
    F += [("toc", M("s04a", "roue") - .05, .6), ("pop", M("s04a", "gratuit") - .2, .45)] + [("toc", M("s05a", "Tournez") + .16 * i, .2) for i in range(14)] + [("pop", T["s06a"], .5), ("pop", M("s06a", "casserole") - .4, .4)] + [("toc", t["chance"] + .1 + .25 * i, .4) for i in range(4)] + [("pop", M("s07a", "passer") - .3, .45), ("souffle", t["quoi"] + .05, .42), ("swish", t["suivant"], .16)]
    F += [("swish", t["quiz"], .16), ("ding", T["s10a"] + .10, .42), ("pop", M("s10a", "remise") - .2, .42), ("pop", M("s10a", "cadeau") - .2, .42), ("tele", t["entree2"] + .02, .4), ("souffle", t["entree2"] + .3, .42)] + [("pop", M("s11a", "Toutes") - .2 + .16 * i, .22) for i in range(8)] + [("pop", M("s12a", "Tout") - .1, .5), ("pop", t["ouvre"] + .1, .4), ("pop", T["s13a"] + 1.0, .45)]
    F += [("toc", M("s13b", "adresse") - .4 + .09 * i, .16) for i in range(9)] + crans(M("s13b", "adresse") + .1, 1.6) + [("pop", M("s13b", "compteur") - .15, .5)] + [("toc", M("s13b", "compteur") + .4 + .5 * i, .24) for i in range(6)] + [("pop", t["adresse"] + .05, .42), ("pop", M("s14a", "donnes") - .25, .5), ("souffle", t["sortie2"] + .05, .42), ("swish", t["marche"], .16), ("pop", M("s15b", "tout") - .2, .45)]
    return F + [("swish", t["affaire"], .16), ("swish", t["compare"], .16), ("pop", T["s16b"], .42), ("pop", M("s16b", "voulais") - .5, .42), ("swish", t["presser"], .16), ("pop", M("s17a", "non") - .2, .42), ("pop", M("s17a", "oui") - .2, .42), ("swish", t["compteur"], .16), ("pop", T["s17b"], .42), ("swish", t["demain"], .16), ("pop", M("s17c", "roue") - .3, .42), ("swish", t["toi"], .16), ("pop", t["toi"] + .25, .4), ("tele", t["fin"] + .3, .35)]
def couverture():
    """le mouton qui saute de joie devant la roue où toutes les cases sont pareilles"""
    c = C["gagne"]; t = 1.2; im, m, z = salon(t, c, 4., "joie", 0); g = np.linspace(0, 1, H)[:, None, None]; grande_roue(im, 330, 520, 640, 22); m_joie(im, m, z, t, -3., [(-3., "haut")], [(-3., "tel_haut")], muet="sourire", amp=0); im *= 1 - .4 * np.clip((.16 - g) / .16, 0, 1); X.confettis(im, 1.6, -.6, 80)
    HB.tourne(im, HB.texte("TOUT LE MONDE", 150, (255, 255, 255), 16), 540, 1335, 1, -3); HB.tourne(im, HB.texte("GAGNE ?!", 220, HB.JAUNE, 20), 540, 1490, 1, -3); HB.tourne(im, HB.carte(420, 92, (("ÉPISODE 43", 62, (255, 255, 255), 45),), HB.ROUGE), 540, 1765, 1); return im
if __name__ == "__main__":
    if ARGS[:1] == ["--images"]: planche([float(x) for x in ARGS[1].split(",")], ARGS[2], int(ARGS[3]) if len(ARGS) > 3 else 6, float(ARGS[4]) if len(ARGS) > 4 else .3)
