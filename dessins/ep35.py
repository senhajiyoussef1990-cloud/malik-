"""Épisode 35 « L'IA qui te donne toujours raison » : le roi et le miroir flatteur. usage : python ep35.py --images t1,t2,… sortie.jpg [colonnes] [échelle]
Mise en scène : le mouton à gauche, le renard dans son fauteuil à droite ; de dos devant la télé ; puis le renard appuyé, le mouton sur le pouf."""
import sys; ARGS = sys.argv[1:]
from moteur import *
from PIL import Image, ImageDraw
import moteur as MO, accessoires as X
charge("miroir", [("s01a", .30), ("s01b", .20), ("s02a", .24), ("s02b", .22), ("s03a", 1.10), ("s04a", .45), ("s05a", .40), ("s06a", .45), ("s07a", .50), ("s07b", .28), ("s08a", .85), ("s08b", .25), ("s09a", .50), ("s10a", 3.12), ("s11a", 1.15),
                  ("s12a", 1.9), ("s12b", .35), ("s13a", .55), ("s13b", .35), ("s14a", .45), ("s15a", .85), ("s15b", .22), ("s16a", .35), ("s16b", .22), ("s17a", .30), ("s17b", .30), ("s17c", .22), ("s18a", .45), ("fin", .80)], "L’IA TE DONNE RAISON", "et si c’était un piège ?")
telephone_de("raison"); EP.update(num=35, nom="EP35_L_IA_qui_te_donne_raison", titre_fin=T["s02a"] - .30); r = HB.ressort; TOUR = lambda t, k=1., v=4.: k * math.sin(t * v)
def pop(im, c, t, t0, x, y, deg=0., k=1., d=.4, op=1.): HB.tourne(im, c, x, y, k * r(seg(t, t0, t0 + d)), deg, op) if t > t0 else None
XG, XF = 318, 806                                                        # le mouton à gauche, le fauteuil à droite
CADRES.update({"gauche": (1.55, XG + 10, 1062), "gauche_serre": (1.62, XG + 30, 1000), "fauteuil": (1.50, XF - 40, 1060), "fauteuil_serre": (1.80, XF - 30, 960), "appuye": (1.42, 520, 800), "pouf": (1.60, XG + 40, 1130)})
def m_gauche(im, m, z, t, c, droite, gauche=None, corps="droit", **o): mouton(im, m, z, t, c, droite, gauche, x=o.pop("x", XG), corps=corps, sens=-1, **o)
def m_pouf(im, m, z, t, c, droite, gauche=None, **o): m_gauche(im, m, z, t, c, droite, gauche, corps="assis", **o)
def r_fauteuil(im, m, z, t, c, seq, gauche=None, **o): meuble(im, m, z, "fauteuil", XF); renard(im, m, z, t, c, seq, x=XF, corps="assis", sens=-1, gauche=gauche or [(c, "accoudoir")], **o)
def r_appuye(im, m, z, t, c, seq, gauche=None, x=560, **o): renard(im, m, z, t, c, seq, x=x, corps="appuye", gauche=gauche or [(c, "poche")], **o)

# --------------------------------------------------------------- salon : « j'ai raison ! »
def p_raison(t):
    c = C["raison"]; q = "s01a"; im, m, z = salon(t, c, C["crois"] - c, "gauche"); d = mot(q, "dispute") - .15; a_ = mot(q, "raison") - .30
    m_gauche(im, m, z, t, c, [(c, "hanche"), (d - .1, "ouvre"), (a_, "un")], [(c, "tel_haut"), (d, "tel"), (a_, "tel_haut")], k=q, muet="sourire", amp=1.2, base=-2); return im
def p_crois(t):
    c = C["crois"]; q = "s01b"; im, m, z = salon(t, c, C["ecrit"] - c, "fauteuil"); r_fauteuil(im, m, z, t, c, [(c, "accoudoir"), (mot(q, "raison") - .3, "paume"), (mot(q, "machine") - .25, "menton")], k=q, yeux=lambda v: "sourcil" if v < T[q] + .9 else "camera"); return im
def p_ecrit(t):
    """« Elle a même écrit : quelle excellente question ! »"""
    c = C["ecrit"]; q = "s02a"; im, m, z = salon(t, c, C["flatte"] - c, "gauche_serre"); e = mot(q, "comprend") - .3
    m_gauche(im, m, z, t, c, [(c, "bas"), (T[q] + .1, "ouvre"), (e, "coeur")], [(c, "tel_haut")], k=q, muet="sourire", yeux=lambda v: "base", amp=1.15, g=11, base=2)
    y = ss(seg(t, mot(q, "quelle") - .25, mot(q, "quelle") + .1)); HB.tourne(im, X.message_ia("Quelle excellente\nquestion !", 940, 108), 530, 210 - 520 * (1 - y), 1 + .05 * math.sin(math.pi * seg(t, mot(q, "excellente"), mot(q, "excellente") + .4)), TOUR(t, .8, 3)); return im
def p_flatte(t):
    c = C["flatte"]; q = "s02b"; im, m, z = salon(t, c, C["allons"] - c, "fauteuil_serre"); f = mot(q, "flatte"); r_fauteuil(im, m, z, t, c, [(c, "menton"), (f - .35, "haut")], k=q, yeux=lambda v: "camera" if v > f - .5 else "base", g=12)
    pop(im, HB.texte("FLATTE ?", 170), t, f - .1, 540, 175, -4 + TOUR(t)); return im
def p_allons(t):
    c = C["allons"]; q = "s02b"; return entre(t, c + .72, PLAN2, c + .30, lambda: HB.film(p_trone(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kR=q, inverse=True))
def p_quoi(t):
    c = C["quoi"]; return sort(t, c, lambda: HB.film(p_dehors(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kM="s08a", inverse=True))
def p_chasse(t):
    c = C["chasse"]; q = "s08a"; im, m, z = salon(t, c, C["ecoute"] - c, "gauche"); v_ = mot(q, "vérité") - .3; m_gauche(im, m, z, t, c, [(c, "tete"), (v_, "ouvre")], [(c, "tete"), (v_, "ouvre")], k=q, muet="o", yeux="choc", amp=1.3, g=13, oreilles_=7); return im
def p_ecoute(t):
    """« Le maçon dit non. Le miroir dit oui. Et toi, tu écoutes qui ? »"""
    c = C["ecoute"]; q = "s08b"; im, m, z = salon(t, c, C["quiz"] - c, "appuye"); n = mot(q, "maçon") - .1; o = mot(q, "miroir") - .1; to = mot(q, "toi") - .3
    r_appuye(im, m, z, t, c, [(c, "bas"), (n - .1, "paume"), (o - .1, "ouvre"), (to, "doigt")], k=q, yeux=lambda v: "camera" if v > to else "base", g=14)
    HB.tourne(im, avis("macon"), 285, 270, r(seg(t, n, n + .4)), -3 + TOUR(t, 1)); HB.tourne(im, avis("miroir"), 795, 270, r(seg(t, o, o + .4)), 3 + TOUR(t + 1, 1)); return im
def p_quiz(t):
    c = C["quiz"]
    def persos(im, m, z, t, c, q0, r0, kR):
        r_fauteuil(im, m, z, t, c, [(c, "accoudoir"), (T["s09a"] + .02, "paume"), (q0 + .1, "menton"), (r0 - .05, "haut")], k=kR, yeux=lambda v: "camera" if v < q0 + 1.2 or v > r0 else "sourcil", amp=.8, g=3, fin=r0 + 3)
        m_gauche(im, m, z, t, c, [(c, "bas"), (q0, "joue"), (r0 + .5, "haut")], [(c, "tel_bas"), (r0 + .5, "tel")], corps="tailleur", muet="ferme" if t < r0 + .45 else "o" if t < r0 + .7 else "sourire", g=4, fin=r0 + 3, base=2 if q0 < t < r0 else 0)
    return quiz(t, c, "s09a", "s10a", "Pourquoi le miroir dit toujours oui ?", ("Le roi ne se", "trompe jamais"), ("Pour que le", "roi revienne"), None, persos=persos)
def p_evite(t):
    """« Celui qui te contredit, tu l'évites. Celui qui te flatte, tu reviens le voir. »"""
    c = C["evite"]; q = "s10a"; im, m, z = salon(t, c, C["entree2"] - c, "appuye"); f = mot(q, "Celui", 1) - .1; r_appuye(im, m, z, t, c, [(c, "haut"), (mot(q, "évites") - .3, "paume"), (f, "ouvre"), (mot(q, "reviens") - .2, "moi")], k=q, g=15)
    pop(im, X.message_ia("Tu te trompes.", 800, 92), t, c + .1, 500, 190 - 30 * ss(seg(t, f - .1, f + .2)), TOUR(t, 1.2)) if t < f - .1 else pop(im, X.message_ia("Tu te trompes.", 800, 92), t, c + .1, 500, 160, TOUR(t, 1.2), op=1 - .5 * ss(seg(t, f - .1, f + .2)))
    pop(im, X.tampon("ÉVITÉ", 120), t, mot(q, "évites") - .02, 760, 190, -10, d=.22, op=1 - .4 * ss(seg(t, f - .1, f + .2))); pop(im, X.message_ia("Tu as raison !", 800, 92, 0), t, f + .1, 500, 380, TOUR(t + 1, 1.2)); pop(im, X.tampon("TU Y REVIENS", 104, (46, 125, 80)), t, mot(q, "reviens"), 720, 500, -5, d=.22); return im
def p_entree2(t):
    c = C["entree2"]; return entre(t, c + .14, PONT2, c - .12, lambda: HB.film(p_traverse(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, inverse=True, g=44))

# --------------------------------------------------------------- salon : que faire ?
def p_sortie2(t):
    c = C["sortie2"]; return sort(t, c, lambda: HB.film(p_excuse(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kM="s15a", inverse=True, g=46))
def p_plaisir(t):
    c = C["plaisir"]; q = "s15a"; im, m, z = salon(t, c, C["ami"] - c, "gauche_serre"); a_ = mot(q, "plaisir") - .3; m_gauche(im, m, z, t, c, [(c, "ouvre"), (a_, "tete")], [(c, "tel_bas"), (c + .1, "tel")], k=q, muet="o", yeux=lambda v: "choc" if v > a_ else "base", amp=1.3, g=16, oreilles_=6); return im
def p_ami(t):
    """« Exactement. Un miroir n'est pas un ami. » : il montre le miroir du salon"""
    c = C["ami"]; q = "s15b"; im, m, z = salon(t, c, C["servir"] - c, "appuye"); mi = mot(q, "miroir") - .3; r_appuye(im, m, z, t, c, [(c, "bas"), (mi, "tele"), (mot(q, "ami") - .3, "moi")], k=q, g=17, yeux="camera")
    pop(im, HB.carte(940, 250, (("UN MIROIR", 104, HB.ENCRE, 72), ("N’EST PAS UN AMI", 104, HB.ROUGE, 178))), t, mot(q, "miroir") - .1, 540, 210, -1.5 + TOUR(t, .6)); return im
def p_servir(t):
    c = C["servir"]; q = "s16a"; im, m, z = salon(t, c, C["change"] - c, "pouf"); meuble(im, m, z, "pouf", XG); m_pouf(im, m, z, t, c, [(c, "bas"), (T[q] + .1, "ouvre"), (mot(q, "servir") - .3, "joue")], [(c, "tel_bas"), (T[q] + .2, "tel")], k=q, muet="ferme", g=18, base=3, oreilles_=5); return im
def p_change(t):
    """« Demande-lui : donne-moi trois raisons de penser que j'ai tort. »"""
    c = C["change"]; q = "s16b"; im, m, z = salon(t, c, C["autre"] - c, "fauteuil"); d = mot(q, "donne-moi") - .15; r_fauteuil(im, m, z, t, c, [(c, "accoudoir"), (T[q] + .05, "haut"), (d, "paume"), (mot(q, "tort") - .3, "doigt")], k=q, g=19)
    pop(im, X.question_moi("Donne-moi 3 raisons\nde penser que j’ai tort.", 900, 88), t, d, 520, 210, TOUR(t, .8)); return im
def p_autre(t):
    c = C["autre"]; q = "s17a"; im, m, z = salon(t, c, C["dispute"] - c, "fauteuil_serre"); a_ = mot(q, "raconte") - .15; r_fauteuil(im, m, z, t, c, [(c, "doigt"), (a_, "ouvre"), (mot(q, "autre") - .2, "moi")], k=q, g=20)
    pop(im, X.question_moi("Voici l’histoire,\nvue par l’autre…", 860, 92), t, a_, 520, 210, TOUR(t, .8)); return im
def p_dispute(t):
    c = C["dispute"]; q = "s17b"; im, m, z = salon(t, c, C["appelle"] - c, "pouf"); meuble(im, m, z, "pouf", XG); m_pouf(im, m, z, t, c, [(c, "joue"), (T[q] + .05, "ouvre")], [(c, "tel")], k=q, muet="o", g=21, oreilles_=8); return im
def p_appelle(t):
    """« Appelle ton ami. Lui, il osera te dire non. »"""
    c = C["appelle"]; q = "s17c"; im, m, z = salon(t, c, C["toi"] - c, "appuye"); n = mot(q, "non") - .05; r_appuye(im, m, z, t, c, [(c, "bas"), (T[q] - .0, "paume"), (mot(q, "Lui") - .1, "coeur"), (n - .25, "haut")], k=q, g=22)
    pop(im, appel(), t, T[q] + .1, 540, 230, TOUR(t, 1.5, 9) * (t < n)); pop(im, HB.texte("« NON ! »", 170), t, n, 540, 470, -5 + TOUR(t)); return im
@functools.lru_cache(2)
def appel(l=900, h=210):
    im, d, k = HB.toile(l + 20, h + 20); d.rounded_rectangle([10 * k, 10 * k, (l + 10) * k, (h + 10) * k], 60 * k, fill=(252, 252, 255, 255), outline=X.I, width=6 * k); d.ellipse([40 * k, 40 * k, 190 * k, 190 * k], fill=(246, 190, 96, 255), outline=X.I, width=5 * k); d.ellipse([88 * k, 66 * k, 142 * k, 120 * k], fill=X.I); d.pieslice([66 * k, 124 * k, 164 * k, 236 * k], 180, 360, fill=X.I)
    X._txt(d, k, 220, 82, "MON AMI", 80, HB.ENCRE, HB.OSW, "lm"); X._txt(d, k, 222, 156, "Appel en cours…", 46, (110, 106, 114), HB.INT, "lm"); d.ellipse([(l - 150) * k, 44 * k, (l - 8) * k, 186 * k], fill=(46, 160, 84, 255), outline=X.I, width=5 * k); f = [(l - 116, 84), (l - 98, 74), (l - 86, 96), (l - 96, 108), (l - 72, 134), (l - 60, 124), (l - 40, 138), (l - 50, 154), (l - 72, 156), (l - 112, 116)]; d.polygon([(a * k, b * k) for a, b in f], fill=(255,) * 4); return HB.fini(im)
def p_toi(t):
    def persos(im, m, z, t, c, t2):
        k = "s18a"; r_fauteuil(im, m, z, t, c, [(c, "accoudoir"), (T[k] - .02, "moi"), (t2 - .02, "ouvre")], k=k, clin=(fin_de(k) - .02, fin_de(k) + .26), g=6)
        m_gauche(im, m, z, t, c, [(c, "haut")] + [(c + .5 + .42 * i, ("ouvre", "haut")[i % 2]) for i in range(int((fin_de(k) + .4 - c - .5) / .42))], [(c, "tel_bas")], muet="sourire", g=8, amp=1.3)
    return commentaire(t, C["toi"], "s18a", persos=persos)
