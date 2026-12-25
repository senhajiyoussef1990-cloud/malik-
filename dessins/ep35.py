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
XG, XF, YSIEGE = 340, 806, 1315                                                        # le mouton à gauche, le fauteuil à droite
CADRES.update({"quiz": (1.04, 560, 885), "deux": (1.04, 566, 850), "gauche": (1.52, XG + 10, 1010), "gauche_serre": (1.62, XG + 30, 975), "fauteuil": (1.50, XF - 40, 1060), "fauteuil_serre": (1.80, XF - 30, 960), "appuye": (1.40, 500, 830), "pouf": (1.54, XG + 14, 1100)})
def m_gauche(im, m, z, t, c, droite, gauche=None, corps="droit", **o): mouton(im, m, z, t, c, droite, gauche, x=o.pop("x", XG), corps=corps, sens=-1, **o)
def m_pouf(im, m, z, t, c, droite, gauche=None, **o): meuble(im, m, z, "pouf", XG); m_gauche(im, m, z, t, c, droite, gauche, corps="assis", y=MO.SIEGE["pouf"], **o)
def r_fauteuil(im, m, z, t, c, seq, gauche=None, **o): x = o.pop("x", XF); meuble(im, m, z, "fauteuil", x); renard(im, m, z, t, c, seq, x=x, y=YSIEGE, corps="assis", sens=-1, gauche=gauche or [(c, "accoudoir")], **o)
def r_appuye(im, m, z, t, c, seq, gauche=None, x=322, **o): meuble(im, m, z, "fauteuil", XF + 40); renard(im, m, z, t, c, seq, x=x, corps="appuye", gauche=gauche or [(c, "poche")], **o)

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
def portrait(qui):
    """tête seule du maçon, ou miroir entier"""
    if qui == "miroir": return mini_miroir(900)
    c = tete_nb("macon", "ferme"); ys, xs = np.where(c[..., 3] > 20); return c[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
@functools.lru_cache(4)
def avis(qui):
    """petit portrait et son avis : le maçon dit non, le miroir dit oui"""
    non = qui == "macon"; im, d, k = HB.toile(470, 420); d.rounded_rectangle([10 * k, 10 * k, 460 * k, 410 * k], 36 * k, fill=HB.CREME + (255,), outline=X.I, width=6 * k); c = HB.fini(im); p = X.reduit(portrait(qui), 262); y0, x0 = 28, (470 - p.shape[1]) // 2; z_ = c[y0:y0 + p.shape[0], x0:x0 + p.shape[1]]; z_[:] = z_ * (1 - p[..., 3:] / 255) + p; p = HB.texte("NON !" if non else "OUI !", 100, (206, 44, 40) if non else (46, 125, 80), 9); y0, x0 = max(0, 346 - p.shape[0] // 2), max(0, 235 - p.shape[1] // 2); p = p[:420 - y0, :470 - x0]; z_ = c[y0:y0 + p.shape[0], x0:x0 + p.shape[1]]; z_[:] = z_ * (1 - p[..., 3:] / 255) + p; return c
def p_quiz(t):
    c = C["quiz"]
    def persos(im, m, z, t, c, q0, r0, kR):
        r_fauteuil(im, m, z, t, c, [(c, "accoudoir"), (T["s09a"] + .02, "paume"), (q0 + .1, "menton"), (r0 - .05, "haut")], k=kR, yeux=lambda v: "camera" if v < q0 + 1.2 or v > r0 else "sourcil", amp=.8, g=3, fin=r0 + 3, x=836)
        m_gauche(im, m, z, t, c, [(c, "bas"), (q0, "joue"), (r0 + .5, "haut")], [(c, "tel_bas"), (r0 + .5, "tel")], corps="tailleur", x=286, y=1668, muet="ferme" if t < r0 + .45 else "o" if t < r0 + .7 else "sourire", g=4, fin=r0 + 3, base=2 if q0 < t < r0 else 0)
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
    c = C["servir"]; q = "s16a"; im, m, z = salon(t, c, C["change"] - c, "pouf"); m_pouf(im, m, z, t, c, [(c, "bas"), (T[q] + .1, "ouvre"), (mot(q, "servir") - .3, "joue")], [(c, "tel_bas"), (T[q] + .2, "tel")], k=q, muet="ferme", g=18, base=3, oreilles_=5); return im
def p_change(t):
    """« Demande-lui : donne-moi trois raisons de penser que j'ai tort. »"""
    c = C["change"]; q = "s16b"; im, m, z = salon(t, c, C["autre"] - c, "fauteuil"); d = mot(q, "donne-moi") - .15; r_fauteuil(im, m, z, t, c, [(c, "accoudoir"), (T[q] + .05, "haut"), (d, "paume"), (mot(q, "tort") - .3, "doigt")], k=q, g=19)
    pop(im, X.question_moi("Donne-moi 3 raisons\nde penser que j’ai tort.", 900, 88), t, d, 520, 210, TOUR(t, .8)); return im
def p_autre(t):
    c = C["autre"]; q = "s17a"; im, m, z = salon(t, c, C["dispute"] - c, "fauteuil_serre"); a_ = mot(q, "raconte") - .15; r_fauteuil(im, m, z, t, c, [(c, "doigt"), (a_, "ouvre"), (mot(q, "autre") - .2, "moi")], k=q, g=20)
    pop(im, X.question_moi("Voici l’histoire,\nvue par l’autre…", 860, 92), t, a_, 520, 210, TOUR(t, .8)); return im
def p_dispute(t):
    c = C["dispute"]; q = "s17b"; im, m, z = salon(t, c, C["appelle"] - c, "pouf"); m_pouf(im, m, z, t, c, [(c, "joue"), (T[q] + .05, "ouvre")], [(c, "tel")], k=q, muet="o", g=21, oreilles_=8); return im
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
        k = "s18a"; r_fauteuil(im, m, z, t, c, [(c, "accoudoir"), (T[k] - .02, "moi"), (t2 - .02, "ouvre")], k=k, clin=(fin_de(k) - .02, fin_de(k) + .26), g=6, x=850)
        m_gauche(im, m, z, t, c, [(c, "haut")] + [(c + .5 + .42 * i, ("ouvre", "haut")[i % 2]) for i in range(int((fin_de(k) + .4 - c - .5) / .42))], [(c, "tel_bas")], muet="sourire", g=8, amp=1.3, x=282)
    return commentaire(t, C["toi"], "s18a", persos=persos)

# --------------------------------------------------------------- la fable : le roi et le miroir flatteur
TRONE = lambda z, cx, cy, t, c, d, zoom=.03: vue_nb(decor_nb("nb_decor_trone"), z, cx, cy, t, c, d, zoom)
PONT = lambda z, cx, cy, t, c, d, zoom=.03, casse=False: vue_nb(decor_nb("nb_decor_pont_casse" if casse else "nb_decor_pont"), z, cx, cy, t, c, d, zoom)
import ep35_rig                                                          # réglages des personnages
PIED_MI = (323, 1032); VERRE = (172, 330, 474, 742); OVALE = (323, 536, 186, 338)      # pied du miroir, partie du verre montrée au téléphone, ovale du verre
ZM_ = {"b": [(228, 566), (412, 566), (412, 672), (228, 672)], "y": [(162, 412), (478, 412), (478, 528), (162, 528)]}
@functools.lru_cache(None)
def verre(bouche="base", yeux="base", vide=False):
    """dessin du miroir (calque) avec la bouche et les yeux voulus ; vide : le visage n'est pas encore apparu"""
    b = lire(f"{B1}/nb_miroir.png").copy(); r_ = b.astype(np.float32)
    def pose(nom, a): v = accorde(b, lire(f"{B1}/nb_miroir_{nom}.png")); return r_ * (1 - a) + v * a
    if vide: e = np.zeros(b.shape[:2], np.float32); cv2.ellipse(e, OVALE[:2], OVALE[2:], 0, 0, 360, 1., -1, cv2.LINE_AA); r_ = pose("vide", cv2.GaussianBlur(e, (0, 0), 1.5)[..., None])
    else:
        for nom, z in (("o" if bouche == "o" else "mi" if bouche == "mi" else None, "b"), ("yeux" if yeux == "yeux" else None, "y")):
            if nom: r_ = pose(nom, cv2.GaussianBlur(polygone(b.shape[:2], ZM_[z]).astype(np.float32), (0, 0), 2.)[..., None])
    return net_im(r_.clip(0, 255).astype(np.uint8))
KP = 1085 / 832; XPONT, YPONT, YEAU = 420 * KP, 856 * KP, 1262 * KP; PARAPET = (0, 803, 832, 1472); MILIEU = (232, 806, 612, 962); YDER = 1500      # le pont (points du dessin nb_decor_pont) ; YDER : sol de ceux qui sont derrière le parapet
FISSURES = [[(x * KP, y * KP) for x, y in P] for P in (((424, 805), (408, 832), (430, 858), (410, 884), (428, 912), (414, 940)), ((408, 832), (380, 846), (366, 872), (340, 884), (330, 920)), ((430, 858), (462, 868), (474, 892), (506, 904), (514, 936)))]
XM_, YM_, EM_ = 248, 1690, .88                                          # le miroir, à gauche
def roi(im, m, z, t, c, gauche=None, droite=None, x=790, y=1705, e=.98, **o): return jeu_nb(im, m, z, "roi", t, c, gauche, droite, x=x, y=y, e=e, **o)
def macon(im, m, z, t, c, gauche=None, droite=None, x=280, y=1705, e=.98, **o): return jeu_nb(im, m, z, "macon", t, c, gauche, droite, x=x, y=y, e=e, **o)
def etincelles(im, x, y, t, t0, n=7, R0=330, g=1, op=1.):
    """petites étoiles qui s'allument tour à tour autour du miroir"""
    for i in range(n):
        a_ = h01(g, i) * 6.28; v = (t - t0 - .11 * i) % (n * .11 + .35); u = v / .42
        if t > t0 + .11 * i and 0 < u < 1: HB.tourne(im, X.eclat(46), x + math.cos(a_ + i) * R0 * (.72 + .4 * h01(g, i, 2)), y + math.sin(a_ + i) * R0 * 1.25 * (.7 + .4 * h01(g, i, 3)), math.sin(math.pi * u), 40 * u, op)
def miroir(im, m, z, t, c, k=None, x=XM_, y=YM_, e=EM_, dort=None, muet="base", g=60, dy=0.):
    """miroir sur pied au visage animé ; dort : instant du réveil (avant, le verre est vide)"""
    X_, Y_ = m(x, y + dy); b = dit("humain", k, t) if k and T[k] <= t < fin_de(k) else muet(t) if callable(muet) else muet; o = "yeux" if bat(t, c, c + 9, g) == "yeux" else "base"; G = place(X_, Y_, e * z, PIED_MI)
    if dort and t < dort: pose_calque(im, verre("base", "base", True), G)
    else: pose_calque(im, verre(b, o), G)
    return G
def p_trone(t):
    """« un roi s'offre un miroir magique. Un miroir qui parle. »"""
    c = C["trone"]; q = "s03a"; mi = mot(q, "miroir") - .12; pa = mot(q, "miroir", 1) - .05; im, m, z = TRONE(1.04, 545, 950, t, PLAN2, 6.); u = seg(t, mi - .34, mi); dy = -1500 * (1 - u * u) if t < mi else -26 * abs(math.sin(9 * (t - mi))) * math.exp(-7 * (t - mi))
    if t > mi - .34: G = miroir(im, m, z, t, mi, dort=pa, muet=lambda v: ("mi", "o", "mi", "base")[int((v - pa) * 7) % 4] if pa < v < pa + 1.0 else "base", dy=dy)
    roi(im, m, z, t, c, [(c, "bas"), (mi - .6, "haut"), (mi + .25, "ouvre"), (pa + .2, "tend")], [(c, "hanche"), (mi + .25, "ouvre"), (pa + .1, "salut")], muet=lambda v: "o" if mi < v < mi + .6 or v > pa + .2 else "base", g=21)
    if t > pa: etincelles(im, *m(XM_, YM_ - 480), t, pa, g=3)
    return im
def p_solide(t):
    c = C["solide"]; q = "s04a"; im, m, z = TRONE(1.46, 690, 830, t, c, C["excellente"] - c, .04); miroir(im, m, z, t, c); roi(im, m, z, t, c, [(c, "ouvre"), (mot(q, "pont") - .3, "doigt"), (mot(q, "solide") - .2, "ouvre")], [(c, "hanche")], k=q, g=22, amp=1.2); return im
def p_excellente(t):
    """« Quelle excellente question, Majesté ! »"""
    c = C["excellente"]; q = "s05a"; ma = mot(q, "magnifique"); im, m, z = TRONE(1.62, 372, 1090, t, c, C["jours"] - c, .05); miroir(im, m, z, t, c, k=q); roi(im, m, z, t, c, [(c, "ouvre"), (ma - .1, "haut")], [(c, "hanche")], muet=lambda v: "o" if v > ma else "base", g=23)
    etincelles(im, *m(XM_, YM_ - 480), t, c, 9, 290 * z * .8, 5); pop(im, HB.texte("MAGNIFIQUE !", 170, (250, 250, 250), 14), t, ma - .05, 540, 300, -4 + TOUR(t)); return im
JOURS = ("LUNDI", "MARDI", "MERCREDI", "JEUDI", "VENDREDI", "SAMEDI", "DIMANCHE")
def p_jours(t):
    """« Il revient le lendemain, et tous les jours suivants. Et le miroir dit toujours oui. »"""
    c = C["jours"]; q = "s06a"; le = mot(q, "lendemain") - .15; su = mot(q, "tous") - .05; ou = mot(q, "miroir") - .1; im, m, z = TRONE(1.04, 545, 950, t, c, C["fendu"] - c); parle = lambda v: "mi" if any(a_ <= v < a_ + .2 for a_ in OUIS) else "base"; OUIS = [le + .1] + [su + .2 * i for i in range(6)] + [mot(q, "oui") - .05]
    miroir(im, m, z, t, c, muet=parle); n = int(np.searchsorted(OUIS[:7], t, "right")); roi(im, m, z, t, c, [(c, "haut"), (le, "ouvre"), (su, "haut"), (su + .7, "ouvre"), (ou, "tend")], [(c, "ouvre"), (le, "hanche"), (su, "ouvre"), (su + .7, "hanche"), (ou, "ouvre")], muet=lambda v: "o" if int((v - c) * 1.6) % 2 else "base", g=24, amp=1.3)
    for i in range(7):
        d = OUIS[i] - .05; u = seg(t, d, d + .22); w = seg(t, OUIS[i + 1] - .05, OUIS[i + 1] + .45) if i < 6 else 0
        if u > 0 and w < 1: HB.tourne(im, X.feuillet(JOURS[i], 300), 560 + 560 * w, 300 - 260 * w * (1 - w) * 2 + 420 * w * w, r(u) if u < 1 else 1, -4 + 70 * w, 1 - w ** 3)
    if t > OUIS[7] - .02: pop(im, HB.texte("TOUJOURS OUI", 160, (250, 250, 250), 13), t, OUIS[7], 540, 560, -4 + TOUR(t)); etincelles(im, *m(XM_, YM_ - 480), t, OUIS[7], g=6)
    return im
def p_fendu(t):
    """« Majesté, votre pont est fendu. Il faut le réparer ! »"""
    c = C["fendu"]; q = "s07a"; fe = mot(q, "fendu") - .1; im, m, z = PONT(1.06, 550, 950, t, c, C["dehors"] - c, .05)
    macon(im, m, z, t, c, [(c, "ouvre"), (fe - .4, "bas"), (mot(q, "réparer") - .3, "ouvre")], [(c, "haut"), (fe - .4, "ouvre"), (mot(q, "réparer") - .3, "haut")], k=q, g=25, amp=1.3, y=YDER); roi(im, m, z, t, c, [(c, "bas")], [(c, "hanche"), (fe + .2, "salut")], muet=lambda v: "base" if v < fe else "o", yeux="base", g=26, y=YDER)
    garde_corps(im, m, z); [X.fissure(im, m, z, P, ss(seg(t, fe - .25 + .15 * i, fe + .35 + .15 * i)), 12) for i, P in enumerate(FISSURES)]; return im
def p_dehors(t):
    """« Dehors ! Mon miroir, lui, le trouve magnifique ! »"""
    c = C["dehors"]; q = "s07b"; mi = mot(q, "Mon") - .1; im, m, z = PONT(1.06, 550, 950, t, c, C["quoi"] + .9 - c, .03); u = ss(seg(t, T[q] + .25, T[q] + 1.35))
    if u < 1: macon(im, m, z, t, c, [(c, "bas")], [(c, "bas")], x=280 - 640 * u, y=YDER - 14 * abs(math.sin(u * 15)) * (0 < u < 1), sens=1 if t < T[q] + .22 else -1, g=27, base=6 if u > 0 else 0, muet="o" if u == 0 else "base")
    roi(im, m, z, t, c, [(c, "tend"), (mi, "bas"), (mot(q, "trouve") - .2, "ouvre")], [(c, "hanche"), (mi, "salut"), (mot(q, "magnifique") - .3, "ouvre")], k=q, x=790 - 90 * ss(seg(t, mi - .2, mi + .4)) * 0, g=28, amp=1.4, y=YDER); garde_corps(im, m, z); [X.fissure(im, m, z, P, 1, 12) for P in FISSURES]
    if t < mi: pop(im, HB.texte("DEHORS !", 190, (250, 250, 250), 14), t, T[q] - .02, 560, 330, -5 + TOUR(t, 2, 14))
    else: pop(im, X.contour(mini_miroir(330), 7), t, mi + .1, 330, 480, -5 + TOUR(t, 2)); etincelles(im, 330, 480, t, mi + .2, 6, 200, 8)
    return im
EK = .66; YK = YPONT + (YDER - YPONT) * (EK - .36) / .59            # le roi marche derrière le parapet, un peu plus loin que dans les plans rapprochés
def p_traverse(t):
    """« Un matin, le roi traverse son pont. Et le pont s'écroule. »"""
    c = C["traverse"]; q = "s11a"; tr = mot(q, "traverse"); ec = mot(q, "écroule") - .05; s = 0 if t < ec - .5 else 6 * math.sin(t * 60) * seg(t, ec - .5, ec) * (t < ec + .5); im, m, z = PONT(1.0 + .10 * ss(seg(t, PONT2, ec)), 540 + s, 960, t, PONT2, 6., .02, casse=t >= ec); u = seg(t, PONT2 - .3, ec - .5); x = 1230 + (XPONT - 1230) * u; pas = abs(math.sin((t - PONT2) * 8.5)) * (u < 1)
    y = YK - 7 * pas; tb = t - ec - .12; chute = 0 if tb < 0 else 1500 * tb * tb; plouf = tb > 0 and YK + chute - 780 * EK / .66 > YEAU + 40
    if not plouf: roi(im, m, z, t, c, [(c, "bas"), (tr + .2, "haut"), (ec - .5, "ouvre")], [(c, "hanche"), (ec - .5, "ouvre"), (ec, "haut")], x=x if u < 1 else XPONT, y=y + chute, e=EK, muet="base" if t < ec - .5 else "o", g=29, base=0, amp=1.5)
    if t < ec: garde_corps(im, m, z); [X.fissure(im, m, z, P, ss(seg(t, ec - .75, ec - .05)), 12) for P in FISSURES]
    else:
        if not plouf and tb > 0: f_, Y_ = PONT(1.0 + .10 * ss(seg(t, PONT2, ec)), 540 + s, 960, t, PONT2, 6., .02, casse=True)[0], int(m(0, YEAU + 40)[1]); im[Y_:] = f_[Y_:]          # il s'enfonce derrière la surface de l'eau
        blocs(im, m, z, t - ec)
    tp = ec + .12 + math.sqrt(max(0, YEAU + 40 - YK) / 1500)
    if t > tp: eclabousse(im, m, z, t - tp)
    if t > ec - .02: pop(im, HB.texte("CRAC !", 210, (250, 250, 250), 15), t, ec - .02, 540, 330, -6 + TOUR(t, 2, 12))
    return im
def garde_corps(im, m, z):
    """le parapet passe devant les jambes du roi"""
    b, q = decor_nb("nb_decor_pont"); k = KP; x0, y0, x1, y1 = PARAPET; A_ = m(x0 * k, y0 * k); B_ = m(x1 * k, y1 * k); X0, Y0, X1, Y1 = max(0, int(A_[0])), max(0, int(A_[1])), min(W, int(B_[0])), min(H, int(B_[1])); im[Y0:Y1, X0:X1] = PONT_NET(im, m, z)[Y0:Y1, X0:X1]
def PONT_NET(im, m, z):
    o = m(0, 0); cx = (W / 2 - o[0]) / z; cy = (H / 2 - o[1]) / z; return cadre_nb(decor_nb("nb_decor_pont"), z, cx, cy)[0]
@functools.lru_cache(None)
def pierres():
    """le milieu du pont, découpé en blocs dans le dessin intact"""
    b = lire(f"{B1}/nb_decor_pont.png").astype(np.float32); b = 78 + b * .66; rg = np.random.default_rng(4); x0, y0, x1, y1 = MILIEU; nx, ny = 7, 3; R_ = []; gx = np.linspace(x0, x1, nx + 1); gy = np.linspace(y0, y1, ny + 1); J = rg.uniform(-9, 9, (ny + 1, nx + 1, 2)); J[0, :, 1] = 0
    for j in range(ny):
        for i in range(nx):
            P = np.array([[gx[i + a_] + J[j + b_, i + a_, 0], gy[j + b_] + J[j + b_, i + a_, 1]] for a_, b_ in ((0, 0), (1, 0), (1, 1), (0, 1))]); u, v = P.min(0).astype(int) - 4, P.max(0).astype(int) + 4; al = polygone(b.shape[:2], P)[u[1]:v[1], u[0]:v[0]].astype(np.float32); al = cv2.GaussianBlur(al, (0, 0), .7); s = b[u[1]:v[1], u[0]:v[0]] * al[..., None]; bo = np.zeros(s.shape[:2], np.uint8); cv2.polylines(bo, [np.int32(P - u)], True, 255, 4, cv2.LINE_AA); s = s * (1 - bo[..., None] / 255.) + 14 * (bo[..., None] / 255.); al = np.maximum(al, bo / 255.); R_.append((np.dstack([s, al * 255]).astype(np.float32), P.mean(0) * 1085 / 832, rg.uniform(-1, 1, 3), j))
    return R_
def blocs(im, m, z, u):
    for c_, p, g_, j in pierres():
        v = u - .05 * (2 - j) - .10 * abs(g_[2])
        x, y = p; y += 0 if v < 0 else 1350 * v * v; x += 60 * g_[0] * max(0, v)
        if y < YEAU + 60: HB.tourne(im, c_, *m(x, y), z * 1085 / 832, 190 * g_[1] * max(0, v))
    e = max(0, 1 - u / .9)
    for i in range(9): h_ = [h01(31, i, k_) for k_ in range(3)]; R_ = (40 + 90 * h_[0]) * (1 + 1.4 * u); X_, Y_ = m(XPONT + 460 * (h_[1] - .5), YPONT + 40 + 90 * h_[2]); v = np.zeros((H // 4, W // 4), np.float32); cv2.circle(v, (int(X_ / 4), int(Y_ / 4)), int(R_ * z / 4), 1., -1, cv2.LINE_AA); a_ = cv2.resize(cv2.GaussianBlur(v, (0, 0), 7), (W, H))[..., None] * .55 * e; im *= 1 - a_; im += 236 * a_
def eclabousse(im, m, z, u):
    X_, Y_ = m(XPONT, YEAU)
    for i in range(15):
        a_ = -math.pi * (.14 + .72 * (i + .5) / 15); v = 760 + 420 * h01(33, i); x = X_ + math.cos(a_) * v * u * z; y = Y_ + (math.sin(a_) * v * u + 1300 * u * u) * z
        if y < Y_ + 20: HB.tourne(im, X.goutte(56, (246, 246, 246)), x, y, z * (.7 + .6 * h01(34, i)), 0)
    for i in range(3):
        R_ = (60 + 260 * u - 70 * i) * z
        if R_ > 8 and u < 1.6: cv2.ellipse(im, (int(X_), int(Y_)), (int(R_), int(R_ * .22)), 0, 0, 360, (246,) * 3, max(2, int(7 * (1 - u / 1.6))), cv2.LINE_AA)
    if u > .25: HB.tourne(im, X.couronne(120), X_ + 10, Y_ - 26 * z * r(seg(u, .25, .7)) + 7 * math.sin(u * 5), z, 9 * math.sin(u * 4))
def p_trempe(t):
    """« Miroir ! Tu m'avais dit qu'il était magnifique ! » « Quelle excellente remarque, Majesté ! »"""
    c = C["trempe"]; q, q2 = "s12a", "s12b"; a_ = T[q2] - .12; im, m, z = TRONE(1.08, 550, 940, t, c, a_ - c, .05) if t < a_ else TRONE(1.62, 372, 1090, t, a_, C["poche"] - a_, .05)
    miroir(im, m, z, t, c, k=q2 if t >= a_ else None); roi(im, m, z, t, c, [(c, "haut"), (T[q] + .05, "tend"), (mot(q, "magnifique") - .3, "ouvre"), (a_ + .3, "bas")], [(c, "ouvre"), (T[q] + .1, "hanche"), (mot(q, "magnifique") - .3, "ouvre"), (a_ + .3, "bas")], k=q if t < a_ else None, muet="o", g=31, amp=1.4)
    for i in range(12):
        v = (t - c + h01(41, i) * .8) % .8; x = 790 + 330 * (h01(42, i) - .5); y0 = 980 + 420 * h01(43, i); y = y0 + 560 * v * v
        if y < 1690: HB.tourne(im, X.goutte(40, (246, 246, 246)), *m(x, y), z * min(1, v * 6), 0)
    cv2.ellipse(im, tuple(int(v) for v in m(800, 1712)), (int(250 * z * ss(seg(t, c - .2, c + 2.5))) + 4, int(26 * z)), 0, 0, 360, (232,) * 3, -1, cv2.LINE_AA) if False else None
    if t > a_: etincelles(im, *m(XM_, YM_ - 480), t, a_, 9, 290 * z * .8, 9)
    return im

# --------------------------------------------------------------- aujourd'hui
@functools.lru_cache(4)
def visage_miroir(l, bouche="base", yeux="base"):
    """le verre du miroir, seul (pour l'écran du téléphone)"""
    x0, y0, x1, y1 = VERRE; v = verre(bouche, yeux)[y0:y1, x0:x1, :3]; return cv2.resize(v, (l, int(l * (y1 - y0) / (x1 - x0))), interpolation=cv2.INTER_AREA)
@functools.lru_cache(4)
def mini_miroir(h): c = verre("base", "base"); ys, xs = np.where(c[..., 3] > 20); c = c[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; return X.reduit(c, h)
def p_poche(t):
    """« Aujourd'hui, le miroir tient dans ta poche. En 2026, des chercheurs ont testé onze intelligences artificielles. »"""
    c = C["poche"]; q = "s13a"; im = rayons(t, 16, 224, 178); po = mot(q, "poche") - .15; ch = mot(q, "2026") - .25 if any("2026" in w for w, *_ in MOTS[q]) else mot(q, "chercheurs") - .6; on = mot(q, "onze") - .1; s = ss(seg(t, ch - .15, ch + .25))
    if s < 1:
        dx = -1100 * s; u = ss(seg(t, po - .25, po + .25)); f, h_ = 1 - .0 * u, mini_miroir(1150); HB.tourne(im, h_, 540 + dx, 900, r(seg(t, c + .05, c + .45)) * (1 - .62 * u), TOUR(t, 1), 1 - ss(seg(t, po + .05, po + .25)))
        if t > po: l = 560; ph, b = X.telephone(l, nb=True); e = r(seg(t, po, po + .4)); HB.tourne(im, ph, 540 + dx, 900, e, TOUR(t, 1.2)); ecran_miroir(im, 540 + dx, 900, l, b, e, t, c)
    if s > 0:
        dx = 1100 * (1 - s); HB.tourne(im, HB.carte(900, 240, (("ÉTUDE 2026", 104, HB.ENCRE, 76), ("revue Science", 62, (90, 90, 90), 178)), (248, 248, 248)), 540 + dx, 300, 1, -2)
        for i in range(11): x, y = GR[i]; pop(im, X.robot(190, i % 4, True), t, on + .055 * i, x, y, TOUR(t + i, 3)) if t > on + .055 * i else None
        n = int(np.clip((t - on) / .055 + 1, 0, 11)); pop(im, HB.texte(f"{n} IA", 210, (250, 250, 250), 15), t, on, 540, 1300, -3)
    return im
GR = [(x, y) for y, n in ((580, 4), (825, 3), (1070, 4)) for x in np.linspace(540 - 125 * (n - 1), 540 + 125 * (n - 1), n)]
def ecran_miroir(im, x, y, l, b, e, t, c):
    if e < .7: return
    w, h_ = int(b[2] - b[0]), int(b[3] - b[1]); v = np.full((h_, w, 3), 232, np.float32); f = visage_miroir(w, ("mi", "o", "mi", "base")[int(t * 6) % 4], "yeux" if bat(t, c, c + 9, 61) == "yeux" else "base"); f = f[:, :w]; fh = min(h_, f.shape[0]); y0 = (h_ - fh) // 2; v = cv2.copyMakeBorder(f[:fh], y0, h_ - fh - y0, 0, w - f.shape[1], cv2.BORDER_REPLICATE); g0 = cv2.GaussianBlur(v, (0, 0), 14); a0 = np.ones((h_, 1, 1), np.float32); a0[y0:y0 + fh] = 0; a0 = cv2.GaussianBlur(a0[..., 0], (1, 31), 9)[..., None]; v = v * (1 - a0) + g0 * a0
    from ep34_formes import arrondi
    g_ = arrondi(w, h_, int(l * .105)); HB.tourne(im, np.dstack([v * g_[..., None], g_ * 255]).astype(np.float32), x, y, e, TOUR(t, 1.2))
def p_barres(t):
    """« Elles donnent raison aux gens presque 50 % plus souvent que d'autres humains. »"""
    c = C["barres"]; q = "s13b"; im = rayons(t, 16, 220, 174); h_ = mot(q, "Elles") + .15; a_ = mot(q, "50") - .3 if any("50" in w for w, *_ in MOTS[q]) else mot(q, "presque"); hu = mot(q, "humains") - .5; pop(im, HB.carte(960, 150, (("« TU AS RAISON »", 92, HB.ENCRE, 74),), (248, 248, 248)), t, c + .05, 540, 300, -1.5)
    B0 = 1275; H1, H2 = 440, 440 * 1.49; e1, e2 = ss(seg(t, h_, h_ + .5)), ss(seg(t, a_ - .1, a_ + .7)); cv2.line(im, (110, B0), (970, B0), (16, 16, 16), 10, cv2.LINE_AA)
    for x, hh, col, nom in ((320, H1 * e1, (206, 206, 206), "HUMAINS"), (760, H1 * e1 + (H2 - H1) * e2, (250, 250, 250), "IA")):
        if e1 > 0: b_ = X.barre(hh, 280, col); HB.tourne(im, b_, x, B0 - b_.shape[0] / 2 + 6, 1); HB.tourne(im, HB.texte(nom, 96, (250, 250, 250), 11), x, B0 + 80, 1)
    if e1 > 0: HB.tourne(im, X.robot(170, 0, True), 760, B0 - (H1 * e1 + (H2 - H1) * e2) - 96, r(e1) if e1 < 1 else 1, TOUR(t, 3)); HB.tourne(im, X.bonhomme(190), 320, B0 - H1 * e1 - 100, r(e1) if e1 < 1 else 1, TOUR(t + 1, 2))
    pop(im, HB.texte("+ 49 %", 170, (250, 250, 250), 15), t, a_ + .35, 760, B0 - 300, -5 + TOUR(t)); return im
def p_excuse(t):
    """« les gens sont plus sûrs d'avoir raison… et moins prêts à s'excuser. » : dos à dos"""
    c = C["excuse"]; q = "s14a"; im = rayons(t, 16, 218, 172); m = lambda x, y: (x, y); su = mot(q, "sûrs") - .15; mo = mot(q, "moins") - .15; ex = mot(q, "excuser")
    filou(im, m, 1., t, c, [(c, "ouvre"), (su, "doigt"), (mo, "bas")], [(c, "hanche")], chapeau=None, x=285, y=1760, e=1.0, g=32, base=0, muet=lambda v: "mi" if su < v < mo and int(v * 7) % 2 else "base", yeux=None); cliente(im, m, 1., t, c, [(c, "coeur"), (su, "doigt"), (mo, "bas")], x=800, y=1760, e=1.0, muet=lambda v: "mi" if su < v < mo and int(v * 7 + 1) % 2 else "base", g=33)
    for i, x in enumerate((285, 800)): pop(im, X.bulle("J’AI RAISON !", 74, 1 if i == 0 else -1), t, su + .1 + .15 * i, 280 + 520 * i, 350 + 40 * i, TOUR(t + i, 2), op=1 - ss(seg(t, mo - .1, mo + .1))) if t < mo + .1 else None
    if t > mo: pop(im, X.bulle("PARDON…", 130), t, mo + .15, 540, 330, TOUR(t, 1.5)); X.croix(im, 540, 310, 190, ss(seg(t, ex - .1, ex + .35)), (30, 30, 30), 26)
    return im

# --------------------------------------------------------------- montage
PLAN2 = mot("s02b", "Allons") - .12 + 2.05; PONT2 = fin_de("s10a") + .10 + 1.05
prepare([("raison", 0., p_raison), ("crois", T["s01b"] - .14, p_crois), ("ecrit", T["s02a"] - .16, p_ecrit), ("flatte", T["s02b"] - .14, p_flatte), ("allons", mot("s02b", "Allons") - .12, p_allons), ("trone", PLAN2, p_trone), ("solide", T["s04a"] - .20, p_solide), ("excellente", T["s05a"] - .16, p_excellente),
         ("jours", T["s06a"] - .20, p_jours), ("fendu", T["s07a"] - .22, p_fendu), ("dehors", T["s07b"] - .14, p_dehors), ("quoi", T["s08a"] - .60, p_quoi), ("chasse", mot("s08a", "chasse") - .16, p_chasse), ("ecoute", T["s08b"] - .14, p_ecoute), ("quiz", T["s09a"] - .30, p_quiz), ("evite", mot("s10a", "Celui") - .10, p_evite),
         ("entree2", fin_de("s10a") + .10, p_entree2), ("traverse", PONT2, p_traverse), ("trempe", T["s12a"] - .22, p_trempe), ("poche", T["s13a"] - .25, p_poche), ("barres", T["s13b"] - .18, p_barres), ("excuse", T["s14a"] - .20, p_excuse), ("sortie2", T["s15a"] - .62, p_sortie2), ("plaisir", mot("s15a", "Elle") - .12, p_plaisir),
         ("ami", T["s15b"] - .14, p_ami), ("servir", T["s16a"] - .16, p_servir), ("change", T["s16b"] - .14, p_change), ("autre", T["s17a"] - .14, p_autre), ("dispute", T["s17b"] - .16, p_dispute), ("appelle", T["s17c"] - .14, p_appelle), ("toi", T["s18a"] - .20, p_toi), ("fin", T["fin"] - .30, MO.fin)],
        {"trone", "solide", "excellente", "jours", "fendu", "dehors", "traverse", "trempe", "poche", "barres", "excuse"})
def bruits():
    """(nom, instant, volume) ; une seule cloche, sur la bonne réponse"""
    t, M = C, mot; F = [("vibre", .02, .4), ("swish", t["crois"], .16), ("swish", t["ecrit"], .16), ("pop", M("s02a", "quelle") - .15, .5), ("swish", t["flatte"], .16), ("boing", M("s02b", "flatte") - .1, .26), ("tele", t["allons"] + .15, .5), ("souffle", t["allons"] + .9, .42)]
    F += [("toc", M("s03a", "miroir") - .12, .6), ("pop", M("s03a", "miroir", 1) - .02, .5), ("swish", t["excellente"], .16), ("pop", M("s05a", "magnifique") - .05, .5)] + [("pop", M("s06a", "lendemain") - .1, .4)] + [("pop", M("s06a", "tous") - .05 + .2 * i, .34) for i in range(6)] + [("pop", M("s06a", "oui") - .05, .55)]
    F += [("eboule", M("s07a", "fendu") - .3, .22), ("boing", T["s07b"] - .02, .24), ("pas", T["s07b"] + .3, .4), ("pop", M("s07b", "Mon"), .45), ("souffle", t["quoi"] + .05, .42), ("swish", t["ecoute"], .16), ("pop", M("s08b", "maçon") - .1, .45), ("pop", M("s08b", "miroir") - .1, .45)]
    F += [("swish", t["quiz"], .16), ("ding", T["s10a"] + .10, .42), ("pop", t["evite"] + .1, .4), ("toc", M("s10a", "évites") - .02, .5), ("pop", M("s10a", "Celui", 1), .4), ("toc", M("s10a", "reviens"), .5), ("tele", t["entree2"] + .02, .4), ("souffle", t["entree2"] + .3, .42)]
    ec = M("s11a", "écroule") - .05; F += [("pas", M("s11a", "traverse"), .34), ("eboule", ec - .05, .95), ("plouf", ec + .12 + math.sqrt(max(0, YEAU + 40 - YK) / 1500), .8), ("swish", T["s12b"] - .12, .16), ("pop", M("s13a", "poche") - .1, .5), ("swish", M("s13a", "chercheurs") - .5, .22)] + [("pop", M("s13a", "onze") - .1 + .11 * i, .3) for i in range(6)]
    F += [("swish", M("s13b", "50") - .1 if any("50" in w for w, *_ in MOTS["s13b"]) else M("s13b", "presque"), .3), ("pop", M("s13b", "presque") + .3, .5), ("pop", M("s14a", "sûrs"), .45), ("pop", M("s14a", "moins"), .45), ("swish", M("s14a", "excuser"), .3), ("souffle", t["sortie2"] + .05, .42), ("swish", t["ami"], .16), ("pop", M("s15b", "miroir") - .1, .5)]
    F += [("swish", t["servir"], .16), ("swish", t["change"], .16), ("pop", M("s16b", "donne-moi") - .15, .5), ("pop", M("s17a", "raconte") - .15, .45), ("swish", t["dispute"], .16), ("swish", t["appelle"], .16), ("vibre", T["s17c"] + .15, .5), ("pop", M("s17c", "non") - .05, .6), ("swish", t["toi"], .16), ("pop", t["toi"] + .25, .4), ("tele", t["fin"] + .3, .35)]; return F
def couverture():
    """le mouton ravi, son téléphone, et ce que lui dit l'IA"""
    c = C["raison"]; t = mot("s01a", "raison") + .2; im, m, z = salon(t, c, 4., "gauche", 0); m_gauche(im, m, z, t, -3., [(-3., "hanche")], [(-3., "tel_haut")], muet="sourire", amp=0); g = np.linspace(0, 1, H)[:, None, None]; im *= 1 - .5 * np.clip((.30 - g) / .30, 0, 1)
    HB.tourne(im, X.message_ia("TU AS RAISON !", 980, 150, 0), 540, 250, 1, -3); HB.tourne(im, HB.texte("VRAIMENT ?", 190, HB.JAUNE, 19), 540, 1475, 1, -3); HB.tourne(im, HB.carte(420, 92, (("ÉPISODE 35", 62, (255, 255, 255), 45),), HB.ROUGE), 540, 1690, 1); return im
if __name__ == "__main__":
    if ARGS[:1] == ["--images"]: planche([float(x) for x in ARGS[1].split(",")], ARGS[2], int(ARGS[3]) if len(ARGS) > 3 else 6, float(ARGS[4]) if len(ARGS) > 4 else .3)
