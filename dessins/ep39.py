"""Épisode 39 « J'ai changé de numéro » : la fausse lettre du petit-fils. usage : python ep39.py --images t1,t2,… sortie.jpg [colonnes] [échelle]
Mise en scène : le renard lit dans le fauteuil (à gauche), le mouton se penche par-dessus le dossier ; ensuite le mouton s'assoit sur le pouf à droite et le renard se lève."""
import sys; ARGS = sys.argv[1:]
from moteur import *
from PIL import Image, ImageDraw
import moteur as MO, accessoires as X, ep39_rig
from ep34_formes import etape
charge("numero", [("s01a", .30), ("s01b", .20), ("s02a", .24), ("s02b", .22), ("s03a", 1.10), ("s04a", .45), ("s05a", .40), ("s06a", .30), ("s07a", .45), ("s08a", .85), ("s08b", .25), ("s09a", .50), ("s10a", 3.12), ("s11a", 1.15),
                  ("s12a", .35), ("s13a", .55), ("s13b", .45), ("s14a", .45), ("s15a", .85), ("s15b", .22), ("s16a", .35), ("s16b", .22), ("s17a", .30), ("s17b", .30), ("s17c", .22), ("s18a", .45), ("fin", .80)], "MON NOUVEAU NUMÉRO", "coucou… c’est qui, « moi » ?")
telephone_de("numero"); EP.update(num=39, nom="EP39_Coucou_j_ai_change_de_numero", titre_fin=T["s02a"] - .30); r = HB.ressort; TOUR = lambda t, k=1., v=4.: k * math.sin(t * v)
def pop(im, c, t, t0, x, y, deg=0., k=1., d=.4, op=1.): HB.tourne(im, c, x, y, k * r(seg(t, t0, t0 + d)), deg, op) if t > t0 else None
XF, XB, XP = 392, 772, 800                                               # fauteuil, mouton debout derrière le dossier, pouf
CADRES.update({"duo": (1.30, 575, 905), "duo_serre": (1.52, 590, 830), "r_assis": (1.86, 420, 880), "m_dossier": (1.72, 770, 800), "pouf": (1.60, 790, 1010), "pouf_serre": (1.86, 800, 930), "r_debout": (1.60, 380, 900), "quiz": (1.04, 560, 850), "deux": (1.04, 560, 850)})
def r_assis(im, m, z, t, c, seq, gauche=None, **o): meuble(im, m, z, "fauteuil", XF); renard(im, m, z, t, c, seq, x=XF, y=SIEGE["fauteuil"], corps="assis", gauche=gauche or [(c, "genou")], **o)
def m_dos(im, m, z, t, c, droite, gauche=None, **o): mouton(im, m, z, t, c, droite, gauche, corps="droit", x=XB, y=1560, **o)
def m_pouf(im, m, z, t, c, droite, gauche=None, **o): meuble(im, m, z, "pouf", XP); mouton(im, m, z, t, c, droite, gauche, corps="assis", x=XP, y=SIEGE["pouf"], **o)
def r_debout(im, m, z, t, c, seq, gauche=None, **o): renard(im, m, z, t, c, seq, gauche=gauche, **o)

# --------------------------------------------------------------- salon : le message
def p_frere(t):
    """« Mon frère a changé de numéro ! Il a un gros problème, je dois lui envoyer de l'argent ! »"""
    c = C["frere"]; q = "s01a"; im, m, z = salon(t, c, C["crois"] - c, "duo"); pb = mot(q, "gros") - .2; ar = mot(q, "envoyer") - .2; m_dos(im, m, z, t, c, [(c, "haut"), (pb, "tete"), (ar, "ouvre")], [(c, "tel_haut")], k=q, muet="o", yeux=lambda v: "choc" if pb < v < ar else "base", amp=1.35, g=10)
    r_assis(im, m, z, t, c, [(c, "accoudoir"), (T[q] + 1.2, "menton")], yeux=lambda v: "camera" if v < T[q] + 1.2 else "sourcil", amp=.7, g=11); return im
def p_crois(t):
    c = C["crois"]; q = "s01b"; im, m, z = salon(t, c, C["ecrit"] - c, "r_assis"); r_assis(im, m, z, t, c, [(c, "menton"), (mot(q, "frère") - .3, "paume")], k=q, yeux=lambda v: "sourcil" if v < T[q] + .9 else "camera"); return im
def p_ecrit(t):
    """« Il m'a écrit : coucou, mon téléphone est cassé, voici mon nouveau numéro ! »"""
    c = C["ecrit"]; q = "s02a"; im, m, z = salon(t, c, C["prenom"] - c, "m_dossier"); n = mot(q, "écrit") - .1; m_dos(im, m, z, t, c, [(c, "ouvre"), (n, "montre"), (mot(q, "nouveau") - .2, "haut")], [(c, "tel_haut")], k=q, muet="sourire", amp=1.2, g=12); meuble(im, m, z, "fauteuil", XF)
    pop(im, message(), t, n + .15, 540, 235, -1.5 + TOUR(t, .8)); return im
@functools.lru_cache(4)
def message(l=980, h=290, nb=False):
    """le message reçu : numéro inconnu, pas de prénom"""
    im, d, k = HB.toile(l + 20, h + 20); d.rounded_rectangle([10 * k, 10 * k, (l + 10) * k, (h + 10) * k], 46 * k, fill=(250, 250, 250, 255), outline=X.I, width=6 * k); X._txt(d, k, 56, 58, "NUMÉRO INCONNU", 44, (110, 110, 110), HB.INT, "lm")
    for i, s in enumerate(("Coucou ! Mon téléphone est cassé.", "Voici mon nouveau numéro")): X._txt(d, k, 56, 138 + 82 * i, s, 62, HB.ENCRE, HB.OSW, "lm")
    return HB.fini(im)
def p_prenom(t):
    """« Et il a signé de son prénom ? Non ? »"""
    c = C["prenom"]; q = "s02b"; im, m, z = salon(t, c, C["allons"] - c, "duo_serre"); n = mot(q, "Non") - .1; m_dos(im, m, z, t, c, [(c, "bas"), (n, "tete")], [(c, "tel")], muet=lambda v: "ferme" if v < n else "o", yeux=lambda v: "base" if v < n else "choc", g=13, oreilles_=5); r_assis(im, m, z, t, c, [(c, "ouvre"), (n, "haut")], k=q, g=14, yeux=lambda v: "sourcil" if v > n else "camera"); return im
def p_allons(t): c = C["allons"]; q = "s02b"; return entre(t, c + .72, PLAN2, c + .30, lambda: HB.film(p_lettre(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kR=q))
def p_quoi(t): c = C["quoi"]; return sort(t, c, lambda: HB.film(p_partie(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kM="s08a", g=42))
def p_vrai(t): c = C["vrai"]; q = "s08a"; im, m, z = salon(t, c, C["dimanche"] - c, "pouf_serre"); m_pouf(im, m, z, t, c, [(c, "joue"), (T[q] + .3, "ouvre")], [(c, "genou")], k=q, muet="ferme", amp=1.2, g=15, oreilles_=6); return im
def p_dimanche(t):
    """« Il n'a jamais déménagé. Il vient tous les dimanches. »"""
    c = C["dimanche"]; q = "s08b"; im, m, z = salon(t, c, C["quiz"] - c, "r_debout"); d_ = mot(q, "tous") - .1; r_debout(im, m, z, t, c, [(c, "bas"), (T[q], "doigt"), (d_, "paume")], [(c, "poche")], k=q, g=16, yeux=lambda v: "sourcil" if v > d_ else "camera")
    pop(im, X.mois("DIMANCHE", "14 H", 340, False), t, d_, 800, 250, 4 + TOUR(t)); return im
def p_quiz(t):
    c = C["quiz"]
    def persos(im, m, z, t, c, q0, r0, kR):
        r_debout(im, m, z, t, c, [(c, "doigt"), (T["s09a"] + .02, "paume"), (q0 + .1, "menton"), (r0 - .05, "haut")], [(c, "poche")], k=kR, x=300, yeux=lambda v: "camera" if v < q0 + 1.2 or v > r0 else "sourcil", amp=.8, g=3, fin=r0 + 3)
        m_pouf(im, m, z, t, c, [(c, "genou"), (q0, "joue"), (r0 + .5, "tete")], [(c, "genou"), (r0 + .5, "ouvre")], muet="ferme" if t < r0 + .45 else "o", g=4, fin=r0 + 3, base=2 if q0 < t < r0 else 0)
    return quiz(t, c, "s09a", "s10a", "Pourquoi le message n’a pas de prénom ?", ("C’est un", "oubli"), ("Pour que tu", "le donnes"), None, persos=persos)
@functools.lru_cache(4)
def bulle_c(txt, l=620, g=88):
    im, d, k = HB.toile(l + 20, 170); d.rounded_rectangle([8 * k, 8 * k, (l + 8) * k, 158 * k], 50 * k, fill=(250, 250, 250, 255), outline=X.I, width=6 * k); X._txt(d, k, l / 2 + 8, 82, txt, g, HB.ENCRE); return HB.fini(im)
def p_paul(t):
    """« Tu demandes : c'est toi, Paul ? Et le voleur n'a plus qu'à répondre oui. »"""
    c = C["paul"]; q = "s10a"; im, m, z = salon(t, c, C["entree2"] - c, "r_debout"); p_ = mot(q, "Paul") - .5; o_ = mot(q, "oui") - .2; r_debout(im, m, z, t, c, [(c, "paume"), (p_, "ouvre"), (o_, "haut")], [(c, "hanche")], k=q, g=17, yeux="camera")
    pop(im, X.question_moi("C’est toi, PAUL ?", 760, 92), t, p_, 640, 170, 1); pop(im, bulle_c("Oui, c’est moi !"), t, o_, 420, 360, -1); return im
def p_entree2(t): c = C["entree2"]; return entre(t, c + .14, SECONDE, c - .12, lambda: HB.film(p_porte(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, g=44))

# --------------------------------------------------------------- salon : que faire ?
def p_sortie2(t): c = C["sortie2"]; return sort(t, c, lambda: HB.film(p_voix(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kM="s15a", g=46))
def p_ancien(t):
    """« Appelle son ancien numéro. S'il décroche, tu as ta réponse. »"""
    c = C["ancien"]; q = "s15b"; im, m, z = salon(t, c, C["repond"] - c, "duo"); a_ = mot(q, "ancien") - .3; d_ = mot(q, "décroche") - .2; m_dos(im, m, z, t, c, [(c, "bas"), (d_, "joue")], [(c, "tel_haut")], muet="ferme", g=18); r_assis(im, m, z, t, c, [(c, "haut"), (a_, "paume"), (d_, "ouvre")], k=q, g=19)
    pop(im, etape(0, "Appelle l’ancien numéro", "oui"), t, a_, 540, 200, 0, 1, .36); return im
def p_repond(t): c = C["repond"]; q = "s16a"; im, m, z = salon(t, c, C["question"] - c, "m_dossier"); m_dos(im, m, z, t, c, [(c, "bas"), (T[q] + .1, "ouvre")], [(c, "tel")], k=q, muet="ferme", g=20, oreilles_=7); meuble(im, m, z, "fauteuil", XF); return im
def p_question(t):
    """« Pose une question que lui seul connaît. Et tant que tu doutes, tu ne paies rien. »"""
    c = C["question"]; q = "s16b"; im, m, z = salon(t, c, C["bloque"] - c, "r_assis"); a_ = mot(q, "question") - .2; b_ = mot(q, "tant") - .1; r_assis(im, m, z, t, c, [(c, "accoudoir"), (T[q], "doigt"), (b_, "ouvre")], k=q, g=21); pop(im, etape(1, "Une question que lui seul connaît", "oui"), t, a_, 540, 180, 0, 1, .36); pop(im, etape(2, "Un doute ? Tu ne paies rien", "oui"), t, b_ + .2, 540, 330, 0, 1, .36); return im
def p_bloque(t):
    """« bloque le numéro. Et si tu as déjà payé, appelle ta banque, puis porte plainte. »"""
    c = C["bloque"]; q = "s17a"; im, m, z = salon(t, c, C["vraiment"] - c, "r_assis"); a_ = mot(q, "bloque") - .15; b_ = mot(q, "banque") - .4; p_ = mot(q, "plainte") - .4; r_assis(im, m, z, t, c, [(c, "accoudoir"), (a_, "haut"), (b_, "ouvre"), (p_, "paume")], k=q, g=22)
    for i, (s, d0) in enumerate((("Bloque le numéro", a_), ("Déjà payé ? Appelle ta banque", b_), ("Porte plainte", p_))): pop(im, etape(i, s, "oui"), t, d0, 540, 150 + 138 * i, 0, 1, .36)
    return im
def p_vraiment(t): c = C["vraiment"]; q = "s17b"; im, m, z = salon(t, c, C["content"] - c, "m_dossier"); m_dos(im, m, z, t, c, [(c, "coeur"), (T[q] + .4, "ouvre")], [(c, "tel")], k=q, muet="ferme", g=23, oreilles_=9, yeux="base"); meuble(im, m, z, "fauteuil", XF); return im
def p_content(t):
    c = C["content"]; q = "s17c"; im, m, z = salon(t, c, C["toi"] - c, "r_assis"); v_ = mot(q, "content") - .3; r_assis(im, m, z, t, c, [(c, "menton"), (T[q] + .05, "paume"), (mot(q, "méfies") - .5, "moi")], k=q, g=24, yeux=lambda v: "camera"); return im
def p_toi(t):
    def persos(im, m, z, t, c, t2):
        k = "s18a"; m_dos(im, m, z, t, c, [(c, "haut")] + [(c + .5 + .42 * i, ("ouvre", "haut")[i % 2]) for i in range(int((fin_de(k) + .4 - c - .5) / .42))], [(c, "tel")], muet="sourire", g=8, amp=1.3)
        r_assis(im, m, z, t, c, [(c, "menton"), (T[k] - .02, "moi"), (t2 - .02, "ouvre")], k=k, clin=(fin_de(k) - .02, fin_de(k) + .26), g=6)
    return commentaire(t, C["toi"], "s18a", persos=persos, cadre_="duo")

# --------------------------------------------------------------- la fable : la grand-mère et la lettre
CUISINE = lambda z, cx, cy, t, c, d, zoom=.03: vue_nb(decor_nb("nb_decor_cuisine"), z, cx, cy, t, c, d, zoom)
RUE = lambda z, cx, cy, t, c, d, zoom=.03: vue_nb(decor_nb("nb_decor_porte39"), z, cx, cy, t, c, d, zoom)
def mamie(im, m, z, t, c, gauche=None, droite=None, x=290, y=1705, e=.86, **o): return ep39_rig.jeu(im, m, z, "grandmere", t, c, gauche, droite, x=x, y=y, e=e, **o)
def poste(im, m, z, t, c, gauche=None, droite=None, x=800, y=1705, e=1.0, **o): return ep39_rig.jeu(im, m, z, "facteur", t, c, gauche, droite, x=x, y=y, e=e, **o)
def fils(im, m, z, t, c, gauche=None, droite=None, x=790, y=1705, e=.98, **o): return ep39_rig.jeu(im, m, z, "petitfils", t, c, gauche, droite, x=x, y=y, e=e, **o)
@functools.lru_cache(8)
def objet_nb(nom, h, e=0): c = X.reduit(net(nom), h); return X.contour(c, e) if e else c
@functools.lru_cache(8)
def feuille(lignes, l=820, g=78):
    """la lettre, écrite à la main"""
    h = 90 + int(g * 1.35 * len(lignes)); im, d, k = HB.toile(l + 20, h + 20); d.polygon([(a_ * k, b_ * k) for a_, b_ in ((14, 22), (l * .5, 12), (l + 6, 20), (l + 2, h + 4), (l * .55, h + 12), (12, h))], fill=(246, 246, 246, 255), outline=X.I); d.line([(a_ * k, b_ * k) for a_, b_ in ((14, 22), (l * .5, 12), (l + 6, 20), (l + 2, h + 4), (l * .55, h + 12), (12, h), (14, 22))], fill=X.I, width=6 * k, joint="curve")
    for i, s in enumerate(lignes): X._txt(d, k, l / 2 + 10, 70 + g * 1.35 * i + g * .4, s, g, (22, 22, 22), HB.OSW)
    return HB.fini(im)
def en_main(nom, h, dx=0, dy=0, deg=0., ech=lambda t: 1.):
    """objet tenu : le bas de l'objet est dans la main"""
    return lambda im, x, y, k: HB.tourne(im, objet_nb(nom, h), x + dx * k, y + dy * k, k, deg)
BOURSE = "nb_bourse_seule" if os.path.exists("brut/nb_bourse_seule.png") else "nb_bourse_nue"
def p_lettre(t):
    """« une grand-mère reçoit une lettre. Grand-mère, c'est moi. J'ai changé d'adresse. »"""
    c = C["lettre"]; q = "s03a"; im, m, z = CUISINE(1.04, 545, 950, t, PLAN2, 6.); le = mot(q, "lettre") - .3; mo = mot(q, "moi") - .8; ch = mot(q, "changé") - .3; mamie(im, m, z, t, c, [(c, "bas"), (ch, "leve")], [(c, "ouvre"), (le, "tend")], x=300, g=21, muet=lambda v: "ferme" if v < mo else "o", tenu={1: en_main("nb_lettre", 260, 20, -80, 5)} if t > le + .1 else None)
    pop(im, feuille(("Grand-mère, c’est moi.",) + (("J’ai changé d’adresse.",) if t > ch else ())), t, mo, 560, 420, -2 + TOUR(t, .7)); return im
def p_dix(t):
    """« Ne viens pas, ne dis rien à personne, et envoie-moi vite dix pièces d'or. »"""
    c = C["dix"]; q = "s04a"; im, m, z = CUISINE(1.34, 400, 900, t, c, C["facteur"] - c, .05); P = (("Ne viens pas.", T[q] - .05), ("Ne dis rien.", mot(q, "dis") - .2), ("Vite : 10 pièces d’or !", mot(q, "envoie-moi") - .1)); mamie(im, m, z, t, c, [(c, "bas"), (P[2][1], "leve")], [(c, "tend"), (P[1][1], "haut"), (P[2][1], "ouvre")], x=330, g=22, muet="o", yeux="base")
    pop(im, feuille(tuple(s for s, d0 in P if t > d0) or ("Ne viens pas.",)), t, c + .02, 570, 380, -2 + TOUR(t, .7)); return im
def p_facteur(t):
    """« Mon pauvre petit ! Vite, facteur, portez-lui cet argent ! » : la bourse passe de sa main à celle du facteur"""
    c = C["facteur"]; q = "s05a"; v_ = mot(q, "facteur") - .3; p_ = mot(q, "portez-lui") - .1; im, m, z = CUISINE(1.04, 545, 950, t, c, C["lequel"] - c, .05); pris = p_ + .55; b_ = en_main(BOURSE, 230, 0, -62)
    poste(im, m, z, t, c, [(c, "hanche"), (p_, "prend"), (pris + .2, "recoit")], [(c, "bas")], muet="ferme", g=24, tenu={0: en_main(BOURSE, 230, 70 * (1 - ss(seg(t, pris, pris + .3))), -62 + 60 * (1 - ss(seg(t, pris, pris + .3))))} if t >= pris else None); mamie(im, m, z, t, c, [(c, "leve"), (v_, "bas")], [(c, "haut"), (v_, "tend"), (pris + .25, "ouvre")], k=q, amp=1.5, g=23, tenu={1: b_} if v_ + .1 < t < pris else None); return im
def p_lequel(t):
    """« Bien, madame ! Mais… lequel de vos petits-fils ? »"""
    c = C["lequel"]; q = "s06a"; l_ = mot(q, "lequel") - .2; im, m, z = CUISINE(1.40, 690, 860, t, c, C["partie"] - c, .04); poste(im, m, z, t, c, [(c, "recoit")], [(c, "bas"), (l_, "hanche")], k=q, amp=1.3, g=26, x=760, tenu={0: en_main(BOURSE, 230, 0, -62)})
    pop(im, X.bulle("LEQUEL ?", 130, 1), t, l_, 400, 300, -3 + TOUR(t)); return im
def p_partie(t):
    """« Sur la lettre, il n'y a pas de prénom. Trop tard : les dix pièces sont déjà parties. »"""
    c = C["partie"]; q = "s07a"; tr = mot(q, "Trop") - .15; im, m, z = CUISINE(1.04, 545, 950, t, c, C["quoi"] + .9 - c); mamie(im, m, z, t, c, [(c, "bas"), (tr, "leve")], [(c, "tend"), (tr, "ouvre")], x=300, g=27, muet=lambda v: "ferme" if v < tr else "o"); pop(im, feuille(("C’est moi !", "Signé : ?")), t, T[q] - .1, 640, 480, 2 + TOUR(t), op=1 - ss(seg(t, tr, tr + .2))) if t < tr + .2 else None
    for i in range(10):
        u = seg(t, tr + .1 + .12 * i, tr + .9 + .12 * i)
        if 0 < u < 1: HB.tourne(im, X.piece(104), *m(520 + 640 * u, 1150 - 520 * u + 420 * u * u), z, 300 * u, 1)
    return im
def p_porte(t):
    """« une autre lettre arrive. Cette fois, la grand-mère va frapper à l'ancienne porte. »"""
    c = C["porte"]; q = "s11a"; fr = mot(q, "frapper") - .3; im, m, z = RUE(1.04, 545, 950, t, SECONDE, 6.); n = max(1, int((fin_de(q) + .3 - fr) / .17)); mamie(im, m, z, t, c, [(c, "bas")], [(c, "hanche")] + [(fr + .17 * i, ("frappe2", "frappe")[i % 2]) for i in range(n)], x=270, g=31, muet="ferme", amp=1.2, tenu={0: en_main("nb_lettre", 190, 0, 60, -6)})
    for i in range(5):
        u = (t - fr - .1 - .3 * i) / .55
        if 0 < u < 1: HB.tourne(im, HB.texte("TOC !", 120, (250, 250, 250), 11), 640 + (-62, 62)[i % 2] + 30 * (h01(7, i) - .5), 760 - 110 * u + (-95, 95)[i % 2], r(min(1, u * 3)), 24 * (h01(9, i) - .5), 1 - ss(seg(u, .6, 1)))
    return im
def p_surprise(t):
    """« Grand-mère ! Quelle bonne surprise ! »"""
    c = C["surprise"]; q = "s12a"; im, m, z = RUE(1.05, 545, 960, t, c, C["petit"] - c, .06); mamie(im, m, z, t, c, [(c, "leve")], [(c, "haut")], x=280, g=32, muet="base", amp=1.4); fils(im, m, z, t, c, [(c, "ouvre"), (mot(q, "Quelle") - .1, "leve")], [(c, "hanche"), (mot(q, "Quelle") - .1, "haut")], k=q, amp=1.5, g=33, x=750); return im

# --------------------------------------------------------------- aujourd'hui
@functools.lru_cache(4)
def bulle_nb(txt, l=430, g=54):
    im, d, k = HB.toile(l + 20, 120); d.rounded_rectangle([8 * k, 8 * k, (l + 8) * k, 108 * k], 40 * k, fill=(248, 248, 248, 255), outline=X.I, width=6 * k); X._txt(d, k, l / 2 + 8, 58, txt, g, (22, 22, 22)); return HB.fini(im)
def p_petit(t):
    """« la lettre est un petit message. Et il part chez des milliers de gens en même temps. »"""
    c = C["petit"]; q = "s13a"; im = rayons(t, 16, 214, 166); me = mot(q, "message") - .4; mi = mot(q, "milliers") - .4; e = r(seg(t, c + .05, c + .5))
    if t > mi:
        for i in range(42):
            a_ = i * 2.399; u = seg(t, mi + .018 * i, mi + .8 + .018 * i); R_ = (190 + 88 * math.sqrt(i)) * ss(u); HB.tourne(im, bulle_nb("Coucou !", 230, 50), 540 + R_ * math.cos(a_), 830 + R_ * .95 * math.sin(a_), .9 * min(1, u * 3), 6 * math.sin(t * 3 + i)) if u > 0 else None
    ph, b = X.telephone(430, nb=True); HB.tourne(im, ph, 540, 830, e, TOUR(t, 1.5)); HB.tourne(im, objet_nb("nb_lettre", 300), 540, 830, e * (1 - ss(seg(t, me, me + .25))), 3) if t < me + .25 else HB.tourne(im, bulle_nb("Coucou !", 330, 70), 540, 800, r(seg(t, me + .1, me + .5)), TOUR(t, 1.5)); return im
def p_gentil(t):
    """« D'abord, il est gentil. Puis il a une facture urgente. Et il ne peut jamais parler au téléphone. »"""
    c = C["gentil"]; q = "s13b"; im = rayons(t, 16, 220, 172); K = (("Coucou, tu vas bien ?", T[q]), ("J’ai une facture urgente !", mot(q, "facture") - .4), ("Je ne peux pas appeler…", mot(q, "jamais") - .4)); ph, b = X.telephone(760, nb=True); HB.tourne(im, ph, 540, 860, 1, 0)
    for i, (s, d0) in enumerate(K): pop(im, bulle_nb(s, 640, 58), t, d0, 540, 520 + 190 * i, TOUR(t + i, .6))
    return im
def p_voix(t):
    """« Parce que sa voix, tu ne la reconnaîtrais pas. »"""
    c = C["voix"]; q = "s14a"; im = rayons(t, 16, 210, 160); ph, b = X.telephone(430, nb=True); HB.tourne(im, ph, 540, 900, 1, TOUR(t, 1.2)); v_ = mot(q, "voix") - .1
    for i in range(9): h_ = 40 + 170 * abs(math.sin(t * 7 + i * 1.3)) * (.5 + .5 * math.sin(math.pi * (i + 1) / 10)); cv2.line(im, (int(400 + 35 * i), int(860 - h_ / 2)), (int(400 + 35 * i), int(860 + h_ / 2)), (24, 24, 24), 18, cv2.LINE_AA)
    pop(im, HB.texte("C’EST QUI ?", 190, (250, 250, 250), 14), t, v_ + .2, 540, 330, -4 + TOUR(t, 1.4)); return im

# --------------------------------------------------------------- montage
PLAN2 = mot("s02b", "Allons") - .12 + 2.05; SECONDE = fin_de("s10a") + .10 + 1.05
prepare([("frere", 0., p_frere), ("crois", T["s01b"] - .14, p_crois), ("ecrit", T["s02a"] - .16, p_ecrit), ("prenom", T["s02b"] - .14, p_prenom), ("allons", mot("s02b", "Allons") - .12, p_allons), ("lettre", PLAN2, p_lettre), ("dix", T["s04a"] - .20, p_dix), ("facteur", T["s05a"] - .16, p_facteur), ("lequel", T["s06a"] - .16, p_lequel),
         ("partie", T["s07a"] - .22, p_partie), ("quoi", T["s08a"] - .60, p_quoi), ("vrai", mot("s08a", "vrai") - .30, p_vrai), ("dimanche", T["s08b"] - .14, p_dimanche), ("quiz", T["s09a"] - .30, p_quiz), ("paul", mot("s10a", "Tu") - .10, p_paul), ("entree2", fin_de("s10a") + .10, p_entree2), ("porte", SECONDE, p_porte), ("surprise", T["s12a"] - .20, p_surprise),
         ("petit", T["s13a"] - .25, p_petit), ("gentil", T["s13b"] - .20, p_gentil), ("voix", T["s14a"] - .20, p_voix), ("sortie2", T["s15a"] - .62, p_sortie2), ("ancien", T["s15b"] - .14, p_ancien), ("repond", T["s16a"] - .16, p_repond), ("question", T["s16b"] - .14, p_question), ("bloque", T["s17a"] - .14, p_bloque), ("vraiment", T["s17b"] - .16, p_vraiment),
         ("content", T["s17c"] - .14, p_content), ("toi", T["s18a"] - .20, p_toi), ("fin", T["fin"] - .30, MO.fin)], {"lettre", "dix", "facteur", "lequel", "partie", "porte", "surprise", "petit", "gentil", "voix"})
def bruits():
    """(nom, instant, volume) ; une seule cloche, sur la bonne réponse"""
    t, M = C, mot; F = [("vibre", .02, .4), ("swish", t["crois"], .16), ("swish", t["ecrit"], .16), ("pop", M("s02a", "écrit") + .05, .45), ("swish", t["prenom"], .16), ("tele", t["allons"] + .15, .5), ("souffle", t["allons"] + .9, .42), ("swish", M("s03a", "lettre") - .3, .24), ("pop", M("s03a", "moi") - .8, .4)]
    F += [("toc", T["s04a"], .24), ("toc", M("s04a", "dis") - .15, .24), ("pop", M("s04a", "envoie-moi"), .45), ("swish", t["facteur"], .16), ("piece", M("s05a", "portez-lui") + .2, .5), ("swish", t["lequel"], .16), ("pop", M("s06a", "lequel") - .15, .5)] + [("piece", M("s07a", "Trop") + .05 + .24 * i, .34) for i in range(5)]
    F += [("souffle", t["quoi"] + .05, .42), ("swish", t["dimanche"], .16), ("pop", M("s08b", "tous") - .1, .4), ("swish", t["quiz"], .16), ("ding", T["s10a"] + .10, .42), ("pop", M("s10a", "Paul") - .5, .4), ("pop", M("s10a", "oui") - .2, .5), ("tele", t["entree2"] + .02, .4), ("souffle", t["entree2"] + .3, .42)] + [("toc", M("s11a", "frapper") - .2 + .3 * i, .6) for i in range(5)]
    F += [("porte", T["s12a"] - .3, .4), ("pop", t["petit"] + .1, .4)] + [("pop", M("s13a", "milliers") - .4 + .12 * i, .24) for i in range(6)] + [("pop", T["s13b"], .4), ("pop", M("s13b", "facture") - .4, .4), ("pop", M("s13b", "jamais") - .4, .4), ("pop", M("s14a", "voix") + .1, .45), ("souffle", t["sortie2"] + .05, .42), ("swish", t["ancien"], .16), ("pop", M("s15b", "ancien") - .3, .42)]
    return F + [("swish", t["repond"], .16), ("swish", t["question"], .16), ("pop", M("s16b", "question") - .2, .42), ("pop", M("s16b", "tant") + .1, .42), ("swish", t["bloque"], .16), ("pop", M("s17a", "bloque") - .15, .42), ("pop", M("s17a", "banque") - .4, .42), ("pop", M("s17a", "plainte") - .4, .42), ("swish", t["vraiment"], .16), ("swish", t["content"], .16), ("swish", t["toi"], .16), ("pop", t["toi"] + .25, .4), ("tele", t["fin"] + .3, .35)]
def couverture():
    """le mouton derrière le fauteuil, le renard qui doute"""
    c = C["frere"]; t = 1.2; im, m, z = salon(t, c, 4., "duo", 0); m_dos(im, m, z, t, -3., [(-3., "tete")], [(-3., "tel_haut")], muet="o", yeux="choc", amp=0); r_assis(im, m, z, t, -3., [(-3., "menton")], yeux="sourcil", amp=0); g = np.linspace(0, 1, H)[:, None, None]; im *= 1 - .5 * np.clip((.30 - g) / .30, 0, 1); HB.tourne(im, message(), 540, 245, 1.02, -2)
    HB.tourne(im, HB.texte("C’EST QUI, « MOI » ?", 116, HB.JAUNE, 15), 540, 1500, 1, -3); HB.tourne(im, HB.carte(420, 92, (("ÉPISODE 39", 62, (255, 255, 255), 45),), HB.ROUGE), 540, 1690, 1); return im
if __name__ == "__main__":
    if ARGS[:1] == ["--images"]: planche([float(x) for x in ARGS[1].split(",")], ARGS[2], int(ARGS[3]) if len(ARGS) > 3 else 6, float(ARGS[4]) if len(ARGS) > 4 else .3)
