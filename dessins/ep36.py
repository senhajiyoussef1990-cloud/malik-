"""Épisode 36 « La livraison offerte » : le passeur et ses fromages. usage : python ep36.py --images t1,t2,… sortie.jpg [colonnes] [échelle]
Mise en scène : le mouton debout à droite puis assis sur le pouf, le renard debout à gauche (mains dans les poches, dans le dos), puis appuyé près de la lampe."""
import sys; ARGS = sys.argv[1:]
from moteur import *
from PIL import Image, ImageDraw
import moteur as MO, accessoires as X
charge("livraison", [("s01a", .30), ("s01b", .20), ("s02a", .24), ("s02b", .22), ("s03a", 1.10), ("s04a", .45), ("s05a", .40), ("s06a", .30), ("s07a", .45), ("s08a", .85), ("s08b", .25), ("s09a", .50), ("s10a", 3.12), ("s11a", 1.15),
                     ("s12a", .40), ("s13a", .55), ("s13b", .45), ("s14a", .45), ("s15a", .85), ("s15b", .22), ("s16a", .35), ("s16b", .22), ("s17a", .30), ("s17b", .30), ("s17c", .22), ("s18a", .45), ("fin", .80)], "LIVRAISON OFFERTE", "dès 35 €… vraiment ?")
telephone_de("livraison"); EP.update(num=36, nom="EP36_La_livraison_offerte", titre_fin=T["s02a"] - .30); r = HB.ressort; TOUR = lambda t, k=1., v=4.: k * math.sin(t * v)
def pop(im, c, t, t0, x, y, deg=0., k=1., d=.4, op=1.): HB.tourne(im, c, x, y, k * r(seg(t, t0, t0 + d)), deg, op) if t > t0 else None
CADRES.update({"debout": (1.50, 780, 1040), "pouf": (1.60, 780, 1120), "pouf_serre": (1.85, 790, 1040), "quiz": (1.04, 566, 850), "deux": (1.04, 566, 850), "r_gauche": (1.55, 372, 890), "r_serre": (1.92, 372, 872), "appuye": (1.42, 520, 800)})
objet = functools.lru_cache(None)(lambda nom, h, e=7: X.contour(X.reduit(decoupe_couleur(nom), h), e))
@functools.lru_cache(None)
def decoupe_couleur(nom):
    from corps_regle import decoupe; c = decoupe(cv2.imread(f"{B1}/{nom}.png"), False).astype(np.float32); c[..., :3] *= c[..., 3:] / 255; ys, xs = np.where(c[..., 3] > 8); return c[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
def m_droit(im, m, z, t, c, droite, gauche=None, **o): mouton(im, m, z, t, c, droite, gauche, corps="droit", **o)
def m_pouf(im, m, z, t, c, droite, gauche=None, **o): meuble(im, m, z, "pouf", XM + 4); mouton(im, m, z, t, c, droite, gauche, corps="assis", y=YPOUF, **o)
def r_debout(im, m, z, t, c, seq, gauche=None, **o): renard(im, m, z, t, c, seq, gauche=gauche or [(c, "poche")], **o)
def r_appuye(im, m, z, t, c, seq, gauche=None, x=560, **o): renard(im, m, z, t, c, seq, x=x, corps="appuye", gauche=gauche or [(c, "poche")], **o)
YPOUF = MO.SIEGE["pouf"]

# --------------------------------------------------------------- salon : les chaussettes
def p_eco(t):
    c = C["eco"]; q = "s01a"; im, m, z = salon(t, c, C["crois"] - c, "debout"); l = mot(q, "livraison") - .2; m_droit(im, m, z, t, c, [(c, "haut"), (l, "ouvre"), (mot(q, "trente") - .2, "un")], [(c, "tel_haut"), (l, "tel")], k=q, muet="sourire", amp=1.2, base=-1); return im
def p_crois(t):
    c = C["crois"]; q = "s01b"; im, m, z = salon(t, c, C["chauss"] - c, "r_serre"); r_debout(im, m, z, t, c, [(c, "poche"), (mot(q, "livraison") - .25, "paume")], k=q, yeux=lambda v: "sourcil" if v < T[q] + .9 else "camera"); return im
def p_chauss(t):
    """« Il me manquait douze euros… alors j'ai ajouté des chaussettes ! » : la barre se remplit"""
    c = C["chauss"]; q = "s02a"; im, m, z = salon(t, c, C["quatre"] - c, "debout"); b = mot(q, "manquait") - .3; a_ = mot(q, "ajouté") - .1; s = mot(q, "chaussettes") - .05
    m_droit(im, m, z, t, c, [(c, "bas"), (T[q] + .05, "ouvre"), (a_, "haut")], [(c, "tel"), (b, "tel_bas"), (a_, "tel_haut")], k=q, muet="sourire", amp=1.15, g=11); e = .66 + .34 * ss(seg(t, s + .15, s + .6))
    y = ss(seg(t, b, b + .3)); HB.tourne(im, X.barre_seuil(round(e, 3)), 540, 190 - 420 * (1 - y), 1 + .05 * math.sin(math.pi * seg(t, s + .55, s + .95)))
    if t > a_: pop(im, objet("chaussettes", 330), t, a_, 250, 560, -8 + TOUR(t, 3, 5)); pop(im, HB.etiquette("12 €", 120)[0], t, s, 330, 760, -6 + TOUR(t, 2)); return im
    return im
def p_quatre(t):
    """« Douze euros de chaussettes… pour ne pas payer quatre euros ? »"""
    c = C["quatre"]; q = "s02b"; im, m, z = salon(t, c, C["allons"] - c, "r_gauche"); p = mot(q, "payer") - .15; r_debout(im, m, z, t, c, [(c, "menton"), (p, "ouvre")], [(c, "poche"), (p, "ouvre")], k=q, yeux=lambda v: "sourcil" if v < p else "camera", g=12)
    pop(im, HB.etiquette("12 €", 190)[0], t, T[q] + .05, 330, 170, -5 + TOUR(t)); pop(im, HB.etiquette("4 €", 130)[0], t, mot(q, "quatre") - .1, 830, 190, 5 + TOUR(t + 1)); return im
def p_allons(t): c = C["allons"]; q = "s02b"; return entre(t, c + .72, PLAN2, c + .30, lambda: HB.film(p_fleuve(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kR=q))
def p_quoi(t): c = C["quoi"]; return sort(t, c, lambda: HB.film(p_paie(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kM="s08a", g=42))
def p_fromage(t):
    c = C["fromage"]; q = "s08a"; im, m, z = salon(t, c, C["ettoi"] - c, "pouf"); v_ = mot(q, "voulait") - .3; m_pouf(im, m, z, t, c, [(c, "ouvre"), (v_, "haut")], [(c, "tel_bas")], k=q, muet="o", yeux="choc", amp=1.3, g=13, oreilles_=6); return im
def p_ettoi(t):
    c = C["ettoi"]; q = "s08b"; im, m, z = salon(t, c, C["quiz"] - c, "r_serre"); s = mot(q, "chaussettes") - .3; r_debout(im, m, z, t, c, [(c, "dos"), (T[q] + .05, "doigt"), (s, "paume")], [(c, "dos")], k=q, g=14)
    pop(im, objet("chaussettes", 400), t, s, 800, 330, 8 + TOUR(t, 3, 5)); return im
def p_quiz(t):
    c = C["quiz"]
    def persos(im, m, z, t, c, q0, r0, kR):
        r_debout(im, m, z, t, c, [(c, "dos"), (T["s09a"] + .02, "paume"), (q0 + .1, "menton"), (r0 - .05, "haut")], [(c, "dos"), (T["s09a"] + .3, "poche")], k=kR, yeux=lambda v: "camera" if v < q0 + 1.2 or v > r0 else "sourcil", amp=.8, g=3, fin=r0 + 3)
        m_pouf(im, m, z, t, c, [(c, "bas"), (q0, "joue"), (r0 + .5, "haut")], [(c, "tel_bas"), (r0 + .5, "tel")], muet="ferme" if t < r0 + .45 else "o" if t < r0 + .7 else "sourire", g=4, fin=r0 + 3, base=2 if q0 < t < r0 else 0)
    return quiz(t, c, "s09a", "s10a", "Pourquoi offerte à partir d’une somme ?", ("Par", "gentillesse"), ("Pour que tu", "achètes plus"), None, persos=persos)
def p_barre(t):
    """« La barre est posée un peu plus haut que ce que tu allais dépenser. » : la barre recule devant le panier"""
    c = C["barre"]; q = "s10a"; im, m, z = salon(t, c, C["entree2"] - c, "r_gauche"); h_ = mot(q, "haut") - .1; al = mot(q, "allais") - .1; r_debout(im, m, z, t, c, [(c, "haut"), (h_, "ouvre"), (al, "moi")], k=q, g=15)
    im[:640] *= (1 - .3 * np.clip((640 - np.arange(640)) / 300, 0, 1))[:, None, None]; e = r(seg(t, c + .1, c + .5)); x0, x1 = 90, 990; Y = 330; k = 10
    if e > 0:
        u = 23 + 12 * r(seg(t, h_, h_ + .5)) if t > h_ else 23; X_ = lambda v: x0 + (x1 - x0) * v / 40; im2 = im; cv2.line(im2, (x0, Y), (int(x0 + (x1 - x0) * min(1, e)), Y), (24, 18, 20), 40, cv2.LINE_AA); cv2.line(im2, (x0, Y), (int(x0 + (x1 - x0) * min(1, e)), Y), (226, 236, 240), 26, cv2.LINE_AA); w = ss(seg(t, c + .3, c + .9)); cv2.line(im2, (x0, Y), (int(X_(23 * w)), Y), (84, 160, 46), 26, cv2.LINE_AA)
        pop(im, HB.texte("TON PANIER : 23 €", 82, (255, 255, 255), 10), t, al, X_(16), Y + 95, 0); xb = int(X_(u)); cv2.line(im, (xb, Y - 90), (xb, Y + 40), (24, 18, 20), 22, cv2.LINE_AA); cv2.line(im, (xb, Y - 90), (xb, Y + 40), (40, 44, 206), 12, cv2.LINE_AA); HB.tourne(im, HB.carte(330, 110, ((f"DÈS {int(round(u))} €", 74, (255, 255, 255), 54),), HB.ROUGE), min(xb, 860), Y - 140, min(1, e), TOUR(t, 1))
    return im
def p_entree2(t): c = C["entree2"]; return entre(t, c + .14, LENDEMAIN, c - .12, lambda: HB.film(p_file(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, g=44))

# --------------------------------------------------------------- salon : que faire ?
def p_sortie2(t): c = C["sortie2"]; return sort(t, c, lambda: HB.film(p_placard(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kM="s15a", g=46))
def p_compte(t):
    """« Sans les chaussettes, tu payais vingt-sept euros. Avec, tu en as payé trente-cinq. »"""
    c = C["compte"]; q = "s15b"; im, m, z = salon(t, c, C["comment"] - c, "appuye"); a_, b_ = mot(q, "Sans") - .1, mot(q, "Avec") - .1; im[:760] *= (1 - .35 * np.clip((760 - np.arange(760)) / 330, 0, 1))[:, None, None]; r_appuye(im, m, z, t, c, [(c, "bas"), (a_, "paume"), (b_, "ouvre")], k=q, g=17, y=YR + 60)
    pop(im, X.ticket((("Panier", "23 €"), ("Livraison", "4 €")), "27 €"), t, a_, 270, 260, -3 + TOUR(t, .8)); pop(im, X.ticket((("Panier", "23 €"), ("Chaussettes", "12 €"), ("Livraison", "0 €")), "35 €", 440, (206, 44, 40)), t, b_, 800, 290, 3 + TOUR(t + 1, .8)); return im
def p_comment(t): c = C["comment"]; q = "s16a"; im, m, z = salon(t, c, C["question"] - c, "pouf_serre"); m_pouf(im, m, z, t, c, [(c, "tete"), (mot(q, "comment") - .3, "ouvre")], [(c, "tete"), (mot(q, "comment") - .3, "ouvre")], k=q, muet="o", yeux=lambda v: "choc" if v < T[q] + .8 else "base", g=18, oreilles_=8, amp=1.2); return im
def p_question(t):
    c = C["question"]; q = "s16b"; im, m, z = salon(t, c, C["paye"] - c, "r_gauche"); a_ = mot(q, "est-ce") - .1; r_debout(im, m, z, t, c, [(c, "poche"), (T[q] + .02, "haut"), (a_, "menton"), (mot(q, "déjà") - .2, "paume")], k=q, g=19)
    pop(im, HB.carte(980, 270, (("JE L’ACHÈTERAIS…", 96, HB.ENCRE, 82), ("SI LA LIVRAISON ÉTAIT GRATUITE ?", 62, HB.ROUGE, 190))), t, a_, 540, 210, -1 + TOUR(t, .6)); return im
def p_paye(t):
    c = C["paye"]; q = "s17a"; im, m, z = salon(t, c, C["mes"] - c, "appuye"); p = mot(q, "paie") - .1; o = mot(q, "attends") - .15; r_appuye(im, m, z, t, c, [(c, "haut"), (p, "paume"), (o, "ouvre")], k=q, g=20); from ep34_formes import etape
    pop(im, etape(0, "NON ? Paie la livraison", "oui"), t, p, 540, 180, 0, 1, .36); pop(im, etape(1, "Ou attends d’avoir besoin", "oui"), t, o, 540, 330, 0, 1, .36); return im
def p_mes(t):
    c = C["mes"]; q = "s17b"; im, m, z = salon(t, c, C["retour"] - c, "pouf"); m_pouf(im, m, z, t, c, [(c, "joue"), (T[q] + .05, "ouvre")], [(c, "tel_bas")], k=q, muet="ferme", g=21, oreilles_=8); pop(im, objet("chaussettes", 360), t, mot(q, "chaussettes") - .1, 270, 400, -8 + TOUR(t, 3, 5)); return im
def p_retour(t):
    """« Tu as quatorze jours pour changer d'avis. Vérifie juste qui paie le retour. »"""
    c = C["retour"]; q = "s17c"; im, m, z = salon(t, c, C["toi"] - c, "r_gauche"); v_ = mot(q, "Vérifie") - .1; r_debout(im, m, z, t, c, [(c, "dos"), (T[q] + .02, "ouvre"), (v_, "haut")], [(c, "poche")], k=q, g=22)
    pop(im, HB.carte(620, 250, (("14 JOURS", 132, HB.ROUGE, 88), ("pour changer d’avis", 60, HB.ENCRE, 192))), t, mot(q, "quatorze") - .1, 700, 220, 2 + TOUR(t)); pop(im, HB.carte(560, 110, (("Qui paie le retour ?", 62, HB.ENCRE, 54),), HB.JAUNE), t, v_ + .2, 720, 430, -2 + TOUR(t + 1)); return im
def p_toi(t):
    def persos(im, m, z, t, c, t2):
        k = "s18a"; r_debout(im, m, z, t, c, [(c, "poche"), (T[k] - .02, "moi"), (t2 - .02, "ouvre")], [(c, "poche"), (t2 - .02, "ouvre")], k=k, clin=(fin_de(k) - .02, fin_de(k) + .26), g=6)
        m_pouf(im, m, z, t, c, [(c, "haut")] + [(c + .5 + .42 * i, ("ouvre", "haut")[i % 2]) for i in range(int((fin_de(k) + .4 - c - .5) / .42))], [(c, "tel_bas")], muet="sourire", g=8, amp=1.3)
    return commentaire(t, C["toi"], "s18a", persos=persos)

# --------------------------------------------------------------- la fable : le passeur et ses fromages
FLEUVE = lambda z, cx, cy, t, c, d, zoom=.03: vue_nb(decor_nb("nb_decor_fleuve"), z, cx, cy, t, c, d, zoom)
def passeur(im, m, z, t, c, gauche=None, droite=None, x=300, y=1720, e=.98, **o): return jeu_nb(im, m, z, "passeur", t, c, gauche, droite, x=x, y=y, e=e, **o)
def dame(im, m, z, t, c, droite, x=800, y=1720, e=.92, **o):
    """la cliente, tournée vers la gauche"""
    return cliente_sens(im, m, z, t, c, droite, x=x, y=y, e=e, **o)
def cliente_sens(im, m, z, t, c, droite, k=None, x=800, y=1720, e=.92, muet="base", amp=1., base=0., g=9, fin=None, sens=-1):
    P = [(a_, MO.CD[n][0]) for a_, n in droite]; n = main_de(P, t, [MO.CD[n] for _, n in droite]); f = tete(k, c, amp, base, g); b = dit("humain", k, t) if k and T[k] <= t < fin_de(k) else muet(t) if callable(muet) else muet; p0 = SOL_NB["cliente"]; X_, Y_ = m(x, y); G = place(X_, Y_, e * z, p0)
    if sens < 0: G = G @ np.array([[-1, 0, 2 * p0[0]], [0, 1, 0], [0, 0, 1.]])
    G = G @ rot(p0, buste(k, c)(t)); bras_nb(im, G, ST["cliente"], (478, 458), canal(t, suite_bras(P, k)), n[1], n[2], t, 2.); pose_calque(im, corps_nb("cliente"), G); pose_calque(im, tete_nb("cliente", b, "yeux" if bat(t, c, fin or c + 9, g) == "yeux" else "base"), G @ rot(COU_NB["cliente"], f(t))); return G
def barque(im, m, z, x, y, k, dedans=None, deg=0., enfonce=0.):
    """barque sur l'eau ; dedans(im) : passagers, dessinés derrière la coque ; enfonce : hauteur sous l'eau"""
    X_, Y_ = m(x, y); dedans and dedans(im); c = net("nb_barque"); h_, w = c.shape[:2]; G = place(X_, Y_ + enfonce * z, k * z, COQUE) @ rot(COQUE, deg); av = im.copy() if enfonce > 0 or True else None; pose_calque(im, c, G)
    yl = int(Y_ + 6 * z)                                                 # ligne d'eau : ce qui est dessous disparaît
    if 0 < yl < H: im[yl:] = im[yl:] * 0 + FOND_EAU["im"][yl:] if FOND_EAU.get("im") is not None else av[yl:]
    x0, x1 = int(X_ - 500 * k * z), int(X_ + 500 * k * z)
    for i in range(3): cv2.line(im, (x0 - 30 + 50 * i, yl + 8 + 12 * i), (x1 + 30 - 60 * i, yl + 8 + 12 * i), (244 - 30 * i,) * 3, max(2, int(5 * z)), cv2.LINE_AA)
FOND_EAU = {}
@functools.lru_cache(8)
def panneau(n):
    """le panneau du passeur : « 1 SOU », puis « OFFERTE… dès n fromages »"""
    c = net("nb_panneau").copy(); x0, y0, x1, y1 = PLANCHES; ls = (("TRAVERSÉE", .40), ("1 SOU", .72)) if n == 0 else (("TRAVERSÉE", .30), ("OFFERTE", .42), (f"dès {n} fromages", .16)); im, d, k = HB.toile(x1 - x0, y1 - y0); tot = sum(b for _, b in ls); y = 0
    for s, b in ls:
        h_ = (y1 - y0) * b / tot; f = HB.police(HB.OSW, int(h_ * .80 * k)); w = f.getlength(s) / k; T_ = min(1., (x1 - x0 - 30) / w); d.text(((x1 - x0) / 2 * k, (y + h_ / 2) * k), s, font=HB.police(HB.OSW, int(h_ * .80 * k * T_)), fill=(14, 14, 14, 255), anchor="mm"); y += h_
    q = HB.fini(im); z_ = c[y0:y1, x0:x1]; a_ = q[..., 3:] / 255; z_[..., :3] = z_[..., :3] * (1 - a_) + q[..., :3]; return c
def plante(im, m, z, t, t0, n, x, y, k=.62):
    """le panneau tombe et se plante, avec un petit tremblement"""
    if t < t0 - .30: return
    u = seg(t, t0 - .30, t0); de = 5 * math.sin(26 * (t - t0)) * math.exp(-6 * (t - t0)) if t > t0 else 0; X_, Y_ = m(x, y); pose_calque(im, panneau(n), place(X_, Y_ - 900 * (1 - u * u), k * z, POTEAU) @ rot(POTEAU, de))
def pile(im, m, z, x, y, n, t, h=120):
    """n fromages empilés"""
    for i in range(n): HB.tourne(im, objet_nb("nb_fromage", h), *m(x + 5 * math.sin(2.1 * i), y - h * .52 * i), z, TOUR(t + i, .8))
@functools.lru_cache(None)
def objet_nb(nom, h, e=6): return X.contour(X.reduit(net(nom), h), e)
def p_fleuve(t):
    """« un passeur fait traverser les gens. Une traversée coûte un sou. »"""
    c = C["fleuve"]; q = "s03a"; im, m, z = FLEUVE(1.04, 550, 950, t, PLAN2, 6.); FOND_EAU["im"] = im.copy(); tr = mot(q, "traverser"); u = seg(t, PLAN2 - .4, fin_de(q) + .8); xb = 330 + 520 * u; yb = YEAU_ + 5 * math.sin(t * 2.2)
    def gens(im): humain(im, m, z, "cliente", xb + 40, yb + 60, .30, t, "base", "base", 0, 3 * math.sin(t * 2)); humain(im, m, z, "vendeur", xb - 90, yb + 60, .30, t, "base", "base", 0, 3 * math.sin(t * 2.3 + 1))
    barque(im, m, z, xb, yb, .50, gens, 1.2 * math.sin(t * 2.2)); plante(im, m, z, c - 9 + 99, c, 0, 830, 1560); so = mot(q, "coûte") - .1
    passeur(im, m, z, t, c, [(c, "bas"), (so, "haut")], [(c, "hanche"), (tr - .1, "ouvre")], g=21); pop(im, X.piece(150), t, mot(q, "sou") - .1, 560, 640, TOUR(t, 6)); return im
def p_panneau(t):
    """« il plante un panneau : traversée offerte… dès trois fromages achetés. »"""
    c = C["panneau"]; q = "s04a"; pl = mot(q, "panneau") - .05; f = mot(q, "trois") - .1; s = ss(seg(t, pl + .1, pl + .7)); im, m, z = FLEUVE(1.04 + .5 * s, 550 + 190 * s, 950 + 180 * s, t, c, C["approchez"] - c); plante(im, m, z, t, pl, 3, 790, 1640, .82)
    passeur(im, m, z, t, c, [(c, "bas")], [(c, "ouvre"), (pl - .4, "haut"), (pl, "ouvre"), (f, "haut")], g=22)
    if t > f: pop(im, objet_nb("nb_fromage", 230), t, f, 300, 420, -6 + TOUR(t, 3)); pop(im, HB.texte("× 3", 190, (250, 250, 250), 14), t, f + .1, 560, 420, -3)
    return im
def p_approchez(t):
    c = C["approchez"]; q = "s05a"; of = mot(q, "offerte") - .25; im, m, z = FLEUVE(1.06, 560, 960, t, c, C["offerte"] - c, .05); plante(im, m, z, c + 99, c, 3, 600, 1600, .62); u = ss(seg(t, c - .3, c + 1.0)); passeur(im, m, z, t, c, [(c, "bas")], [(c, "salut"), (of, "ouvre")], k=q, g=23, amp=1.3)
    dame(im, m, z, t, c, [(c, "bas"), (of + .3, "coeur")], x=1180 - 330 * u, muet=lambda v: "ferme" if v < of + .2 else "o", g=24); return im
def p_offerte(t):
    c = C["offerte"]; q = "s06a"; tr = mot(q, "trois") - .2; im, m, z = FLEUVE(1.42, 700, 860, t, c, C["paie"] - c, .04); plante(im, m, z, c + 99, c, 3, 560, 1600, .62); passeur(im, m, z, t, c, [(c, "bas")], [(c, "ouvre")], g=25); dame(im, m, z, t, c, [(c, "coeur"), (tr, "haut")], k=q, x=850, amp=1.4, g=26)
    pop(im, X.bulle("OFFERTE ?", 110, 1), t, T[q] - .02, 380, 300, -3 + TOUR(t)) if t < tr else pop(im, X.bulle("TROIS !", 130, 1), t, tr, 380, 300, -3 + TOUR(t)); return im
def p_paie(t):
    """« Elle paie trois sous… pour en économiser un. Et elle est ravie. »"""
    c = C["paie"]; q = "s07a"; pa = mot(q, "paie") - .05; ec = mot(q, "économiser") - .1; ra = mot(q, "ravie") - .1; im, m, z = FLEUVE(1.06, 560, 960, t, c, C["quoi"] + .9 - c, .04); plante(im, m, z, c + 99, c, 3, 590, 1560, .5)
    GP = passeur(im, m, z, t, c, [(c, "bas")], [(c, "tend_"), (ec, "haut"), (ra, "ouvre")], g=27); GD = dame(im, m, z, t, c, [(c, "donne"), (ec + .1, "coeur"), (ra, "haut")], x=850, g=28, muet=lambda v: "base" if v > ra or v < ec else "ferme", amp=1.3)
    for i in range(3):
        a_ = pa + .16 * i; u = seg(t, a_, a_ + .42)
        if 0 < u < 1: A_, B_ = m(690, 1190), m(440, 1190); HB.tourne(im, X.piece(100), A_[0] + (B_[0] - A_[0]) * u, A_[1] - 4 * 230 * u * (1 - u), z, 420 * u)
        d = pa + .75 + .20 * i; v = seg(t, d, d + .25)
        if v > 0: HB.tourne(im, objet_nb("nb_fromage", 150), *m(700 + 6 * i, 1600 - 74 * i - 700 * (1 - v * v)), z, TOUR(t + i, .8))
    if t > pa + .3: pop(im, HB.texte("3 SOUS", 170, (250, 250, 250), 13), t, pa + .5, 300, 300, -4 + TOUR(t))
    if t > ec: pop(im, HB.texte("au lieu d’1", 120, (250, 250, 250), 11), t, ec + .2, 740, 320, 3 + TOUR(t + 1))
    return im
def p_file(t):
    """« Le lendemain, tout le monde achète trois fromages. Alors, le passeur change son panneau. »"""
    c = C["file"]; q = "s11a"; al = mot(q, "Alors") - .1; ch = mot(q, "change"); im, m, z = FLEUVE(1.04, 560, 950, t, LENDEMAIN, 6.); cin = ch + .30
    if t < cin: u = ss(seg(t, ch - .1, cin)); X_, Y_ = m(560, 1540); pose_calque(im, panneau(3), place(X_, Y_ - 900 * u, .62 * z, POTEAU))
    plante(im, m, z, t, cin + .55, 5, 560, 1540, .62) if t > cin else None
    for i, (n, x, y, e) in enumerate((("vendeur", 1010, 1610, .72), ("cliente", 850, 1690, .84))):
        if n == "cliente": dame(im, m, z, t, c, [(c, "donne")], x=x, y=y, e=e, g=29, muet=lambda v: "base" if v < al else "o")
        else: filou(im, m, z, t, c, [(c, "recoit")], [(c, "bas")], chapeau=None, x=x, y=y, e=e, g=30, muet="base" if t < al else "o")
        k_ = int(np.clip((t - LENDEMAIN - .2 * i) / .3, 0, 3)); pile(im, m, z, x - 205 * e, y - 560 * e, k_, t, 110)
    passeur(im, m, z, t, c, [(c, "bas")], [(c, "ouvre"), (al, "hanche"), (ch - .2, "haut"), (cin + .5, "ouvre")], g=31, amp=1.2); return im
def p_cinq(t):
    c = C["cinq"]; q = "s12a"; ci = mot(q, "cinq") - .12; im, m, z = FLEUVE(1.42, 430, 850, t, c, C["barre_tel"] - c, .04); plante(im, m, z, c + 99, c, 5, 690, 1600, .72); passeur(im, m, z, t, c, [(c, "bas")], [(c, "ouvre"), (ci, "haut")], k=q, g=32, amp=1.4)
    if t > ci: pop(im, HB.texte("5 !", 260, (250, 250, 250), 17), t, ci, 800, 330, -5 + TOUR(t, 2, 6))
    return im

# --------------------------------------------------------------- aujourd'hui
def p_barre_tel(t):
    """« le panneau, c'est une petite barre : plus que douze euros… »"""
    c = C["barre_tel"]; q = "s13a"; im = rayons(t, 16, 224, 178); b = mot(q, "barre") - .15; pl = mot(q, "plus") - .1; s = ss(seg(t, b - .25, b + .1))
    if s < 1: HB.tourne(im, X.reduit(panneau(3), 760), 540 - 1000 * s, 820, r(seg(t, c + .05, c + .45)), TOUR(t, 1))
    if s > 0:
        ph, bb = X.telephone(620, nb=True); dx = 1000 * (1 - s); HB.tourne(im, ph, 540 + dx, 900, 1, TOUR(t, .8)); HB.tourne(im, HB.texte("PANIER", 96, (40, 40, 40), 0) if False else HB.carte(420, 120, (("PANIER : 23 €", 66, HB.ENCRE, 58),), (250, 250, 250)), 540 + dx, 560, 1, TOUR(t, .8)); HB.tourne(im, objet("nb_colis_vide", 10) if False else X.reduit(net("nb_fromage"), 250), 540 + dx, 800, 1, TOUR(t, 2)); e = .66 * ss(seg(t, pl - .1, pl + .7)) + .008 * math.sin(t * 9)
        HB.tourne(im, X.barre_seuil(round(max(0, e), 3), l=980, nb=True), 540 + dx * .6, 1120, 1 + .04 * math.sin(math.pi * seg(t, pl, pl + .4)), 0)
    return im
def p_trois4(t):
    """« En France, trois personnes sur quatre se disent prêtes à ajouter un article pour l'obtenir. »"""
    c = C["trois4"]; q = "s13b"; im = rayons(t, 16, 220, 174); tr = mot(q, "trois") - .05; a_ = mot(q, "ajouter") - .2
    for i in range(4):
        x = 165 + 250 * i; d = c + .1 + .07 * i; oui = i < 3; k_ = 1 + .10 * ss(seg(t, tr + .12 * i, tr + .12 * i + .25)) * oui; pop(im, X.bonhomme(250), t, d, x, 900, TOUR(t + i, 2.5), k_, op=1 - .55 * ss(seg(t, tr, tr + .3)) * (not oui))
        if oui and t > a_ + .12 * i: v = seg(t, a_ + .12 * i, a_ + .12 * i + .3); HB.tourne(im, X.reduit(net("nb_fromage"), 170), x, 690 - 420 * (1 - v * v), 1, TOUR(t + i, 3))
    pop(im, HB.texte("3 SUR 4", 220, (250, 250, 250), 16), t, tr, 540, 390, -3 + TOUR(t)); pop(im, HB.carte(820, 96, (("Étude Sendcloud 2025 : 74 % des Français", 46, HB.ENCRE, 47),), (248, 248, 248)), t, tr + .4, 540, 1250, 0); return im
def p_placard(t):
    """« Et dans les placards, les fromages s'entassent. »"""
    c = C["placard"]; q = "s14a"; im = rayons(t, 16, 214, 168); X0, Y0, X1, Y1 = 170, 330, 910, 1480; cv2.rectangle(im, (X0 - 26, Y0 - 26), (X1 + 26, Y1 + 26), (18,) * 3, -1); cv2.rectangle(im, (X0 - 14, Y0 - 14), (X1 + 14, Y1 + 14), (150,) * 3, -1); cv2.rectangle(im, (X0, Y0), (X1, Y1), (58,) * 3, -1)
    f = X.reduit(net("nb_fromage"), 176); n = 0
    for r_ in range(4):
        y = Y1 - 40 - 287 * r_
        for i in range(4):
            d = c + .10 + .085 * n; v = seg(t, d, d + .16); n += 1
            if v > 0: HB.tourne(im, f, X0 + 100 + 180 * i, y - 70 - 40 * (1 - v), v, 0)
        cv2.rectangle(im, (X0, y + 12), (X1, y + 34), (150,) * 3, -1); cv2.rectangle(im, (X0, y + 12), (X1, y + 34), (18,) * 3, 5)
    e = mot(q, "entassent"); u = t - e
    for i in range(5):
        v = u - .10 * i
        if v > 0: HB.tourne(im, f, 300 + 120 * i, 420 + 260 * v + 1500 * v * v, 1.15, (120 + 40 * i) * v * (1 if i % 2 else -1))
    return im

# --------------------------------------------------------------- montage
YEAU_, COQUE, PLANCHES, POTEAU = 1090, (544, 330), (70, 90, 570, 420), (320, 800)      # à régler sur les dessins
PLAN2 = mot("s02b", "Allons") - .12 + 2.05; LENDEMAIN = fin_de("s10a") + .10 + 1.05
prepare([("eco", 0., p_eco), ("crois", T["s01b"] - .14, p_crois), ("chauss", T["s02a"] - .16, p_chauss), ("quatre", T["s02b"] - .14, p_quatre), ("allons", mot("s02b", "Allons") - .12, p_allons), ("fleuve", PLAN2, p_fleuve), ("panneau", T["s04a"] - .20, p_panneau), ("approchez", T["s05a"] - .25, p_approchez),
         ("offerte", T["s06a"] - .16, p_offerte), ("paie", T["s07a"] - .22, p_paie), ("quoi", T["s08a"] - .60, p_quoi), ("fromage", mot("s08a", "voulait") - .30, p_fromage), ("ettoi", T["s08b"] - .14, p_ettoi), ("quiz", T["s09a"] - .30, p_quiz), ("barre", mot("s10a", "La") - .10, p_barre), ("entree2", fin_de("s10a") + .10, p_entree2),
         ("file", LENDEMAIN, p_file), ("cinq", T["s12a"] - .20, p_cinq), ("barre_tel", T["s13a"] - .25, p_barre_tel), ("trois4", T["s13b"] - .20, p_trois4), ("placard", T["s14a"] - .20, p_placard), ("sortie2", T["s15a"] - .62, p_sortie2), ("compte", T["s15b"] - .14, p_compte),
         ("comment", T["s16a"] - .16, p_comment), ("question", T["s16b"] - .14, p_question), ("paye", T["s17a"] - .14, p_paye), ("mes", T["s17b"] - .16, p_mes), ("retour", T["s17c"] - .14, p_retour), ("toi", T["s18a"] - .20, p_toi), ("fin", T["fin"] - .30, MO.fin)],
        {"fleuve", "panneau", "approchez", "offerte", "paie", "file", "cinq", "barre_tel", "trois4", "placard"})
def bruits():
    """(nom, instant, volume) ; une seule cloche, sur la bonne réponse"""
    t, M = C, mot; F = [("vibre", .02, .4), ("swish", t["crois"], .16), ("swish", t["chauss"], .16), ("pop", M("s02a", "manquait") - .2, .45), ("pop", M("s02a", "ajouté") - .1, .45), ("caisse", M("s02a", "chaussettes") + .4, .4), ("swish", t["quatre"], .16), ("pop", T["s02b"] + .05, .4), ("pop", M("s02b", "quatre") - .1, .4), ("tele", t["allons"] + .15, .5), ("souffle", t["allons"] + .9, .42)]
    F += [("piece", M("s03a", "sou") - .05, .6), ("toc", M("s04a", "panneau") - .05, .8), ("pop", M("s04a", "trois") - .1, .45), ("swish", t["offerte"], .16), ("pop", M("s06a", "trois") - .2, .45)] + [("piece", M("s07a", "paie") + .3 + .16 * i, .4) for i in range(3)] + [("toc", M("s07a", "paie") + .95 + .20 * i, .3) for i in range(3)] + [("boing", M("s07a", "ravie") - .05, .2)]
    F += [("souffle", t["quoi"] + .05, .42), ("swish", t["ettoi"], .16), ("pop", M("s08b", "chaussettes") - .3, .45), ("swish", t["quiz"], .16), ("ding", T["s10a"] + .10, .42), ("swish", M("s10a", "haut") - .1, .35), ("pop", M("s10a", "allais") - .1, .4), ("tele", t["entree2"] + .02, .4), ("souffle", t["entree2"] + .3, .42)]
    F += [("swish", M("s11a", "change") - .1, .3), ("toc", M("s11a", "change") + .85, .8), ("boing", M("s12a", "cinq") - .1, .24), ("swish", M("s13a", "barre") - .3, .24), ("pop", M("s13a", "plus") - .1, .45)] + [("pop", M("s13b", "trois") + .12 * i, .34) for i in range(3)] + [("toc", t["placard"] + .15 + .17 * i, .2) for i in range(8)] + [("eboule", M("s14a", "entassent"), .4)]
    F += [("souffle", t["sortie2"] + .05, .42), ("swish", t["compte"], .16), ("pop", M("s15b", "Sans") - .1, .45), ("caisse", M("s15b", "Avec") - .1, .4), ("swish", t["comment"], .16), ("swish", t["question"], .16), ("pop", M("s16b", "est-ce") - .1, .45), ("swish", t["paye"], .16), ("pop", M("s17a", "paie") - .1, .42), ("pop", M("s17a", "attends") - .15, .42)]
    return F + [("swish", t["mes"], .16), ("swish", t["retour"], .16), ("pop", M("s17c", "quatorze") - .1, .45), ("pop", M("s17c", "Vérifie") + .1, .4), ("swish", t["toi"], .16), ("pop", t["toi"] + .25, .4), ("tele", t["fin"] + .3, .35)]
def couverture():
    c = C["eco"]; t = 1.; im, m, z = salon(t, c, 4., "debout", 0); m_droit(im, m, z, t, -3., [(-3., "haut")], [(-3., "tel_haut")], muet="sourire", amp=0); g = np.linspace(0, 1, H)[:, None, None]; im *= 1 - .5 * np.clip((.30 - g) / .30, 0, 1); HB.tourne(im, X.barre_seuil(.66), 540, 230, 1.06, -2); HB.tourne(im, objet("chaussettes", 400), 235, 1180, 1, -10)
    HB.tourne(im, HB.texte("+ 12 €… POUR 4 €", 160, HB.JAUNE, 16), 540, 1475, 1, -3); HB.tourne(im, HB.carte(420, 92, (("ÉPISODE 36", 62, (255, 255, 255), 45),), HB.ROUGE), 540, 1690, 1); return im
if __name__ == "__main__":
    if ARGS[:1] == ["--images"]: planche([float(x) for x in ARGS[1].split(",")], ARGS[2], int(ARGS[3]) if len(ARGS) > 3 else 6, float(ARGS[4]) if len(ARGS) > 4 else .3)
