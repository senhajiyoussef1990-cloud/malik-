"""Épisode 38 « Le faux conseiller bancaire » : le faux veilleur de nuit. usage : python ep38.py --images t1,t2,… sortie.jpg [colonnes] [échelle]
Mise en scène : le mouton, affolé, se cache derrière le fauteuil (à gauche), puis s'y assoit ; le renard, à droite, est appuyé contre le mur, puis perché sur le tabouret."""
import sys; ARGS = sys.argv[1:]
from moteur import *
from PIL import Image, ImageDraw
import moteur as MO, accessoires as X, ep38_rig
from ep34_formes import etape
charge("conseiller", [("s01a", .30), ("s01b", .20), ("s02a", .24), ("s02b", .22), ("s03a", 1.10), ("s04a", .45), ("s05a", .40), ("s06a", .30), ("s07a", .45), ("s08a", .85), ("s08b", .25), ("s09a", .50), ("s10a", 3.12), ("s11a", 1.15),
                      ("s12a", .35), ("s13a", .55), ("s13b", .45), ("s14a", .45), ("s15a", .85), ("s15b", .22), ("s16a", .35), ("s16b", .22), ("s17a", .30), ("s17b", .30), ("s17c", .22), ("s18a", .45), ("fin", .80)], "LE FAUX CONSEILLER", "« vite, votre compte se vide ! »")
telephone_de("banque"); EP.update(num=38, nom="EP38_Le_faux_conseiller_bancaire", titre_fin=T["s02a"] - .30); r = HB.ressort; TOUR = lambda t, k=1., v=4.: k * math.sin(t * v)
def pop(im, c, t, t0, x, y, deg=0., k=1., d=.4, op=1.): HB.tourne(im, c, x, y, k * r(seg(t, t0, t0 + d)), deg, op) if t > t0 else None
XG, XD, YTAB = 322, 800, ep38_rig.YTAB                                   # fauteuil à gauche, renard à droite
CADRES.update({"cache": (1.42, 372, 790), "assis": (1.62, 372, 930), "assis_serre": (1.86, 372, 880), "r_droite": (1.62, 716, 880), "r_serre": (1.92, 748, 850), "quiz": (1.04, 550, 850), "deux": (1.04, 550, 850)})
def m_cache(im, m, z, t, c, droite, gauche=None, bas=0., **o):
    """debout derrière le fauteuil : seuls la tête et les bras dépassent ; bas : il se baisse"""
    mouton(im, m, z, t, c, droite, gauche, corps="droit", sens=-1, x=XG, y=ep38_rig.YCACHE + bas, **o); meuble(im, m, z, "fauteuil", XG)
def m_assis(im, m, z, t, c, droite, gauche=None, **o): meuble(im, m, z, "fauteuil", XG); mouton(im, m, z, t, c, droite, gauche, corps="assis", sens=-1, x=XG, y=ep38_rig.YASSIS, **o)
def r_mur(im, m, z, t, c, seq, gauche=None, **o): renard(im, m, z, t, c, seq, x=XD, corps="appuye", sens=-1, gauche=gauche or [(c, "poche")], **o)
def r_perche(im, m, z, t, c, seq, gauche=None, **o): meuble(im, m, z, "tabouret", XD); renard(im, m, z, t, c, seq, x=XD, y=YTAB, corps="tabouret", sens=-1, gauche=gauche or [(c, "genou")], **o)

# --------------------------------------------------------------- salon : le coup de fil
def p_appel(t):
    """« Ma banque m'appelle ! Quelqu'un vide mon compte ! Je dois valider, vite, vite ! » : il surgit de derrière le fauteuil"""
    c = C["appel"]; q = "s01a"; im, m, z = salon(t, c, C["crois"] - c, "cache"); qu = mot(q, "Quelqu") - .2 if any(w.startswith("Quelqu") for w, *_ in MOTS[q]) else T[q] + 1.2; v_ = mot(q, "valider") - .2; m_cache(im, m, z, t, c, [(c, "tete"), (v_, "ouvre")], [(c, "tel_haut")], bas=150 * (1 - ss(seg(t, .05, .55))), k=q, muet="o", yeux=lambda v: "choc" if v < v_ else "base", amp=1.4, g=10, oreilles_=6); return im
def p_crois(t):
    c = C["crois"]; q = "s01b"; im, m, z = salon(t, c, C["numero"] - c, "r_serre"); r_mur(im, m, z, t, c, [(c, "menton"), (mot(q, "banque") - .3, "paume")], k=q, yeux=lambda v: "sourcil" if v < T[q] + .9 else "camera"); return im
def p_numero(t):
    """« C'est son numéro qui s'affiche… et il connaît mon nom ! »"""
    c = C["numero"]; q = "s02a"; im, m, z = salon(t, c, C["deguise"] - c, "cache"); n = mot(q, "numéro") - .2; no = mot(q, "nom") - .3; m_cache(im, m, z, t, c, [(c, "ouvre"), (n, "montre"), (no, "coeur")], [(c, "tel_haut")], k=q, muet="ferme", amp=1.2, g=11)
    pop(im, appelant("MA BANQUE"), t, n, 540, 230, TOUR(t, 1.4, 9)); return im
@functools.lru_cache(8)
def appelant(nom, sous="Appel entrant…", l=900, h=210, coul=(28, 52, 96)):
    im, d, k = HB.toile(l + 20, h + 20); d.rounded_rectangle([10 * k, 10 * k, (l + 10) * k, (h + 10) * k], 60 * k, fill=coul + (255,), outline=X.I, width=6 * k); d.ellipse([40 * k, 40 * k, 190 * k, 190 * k], fill=(240, 244, 252, 255), outline=X.I, width=5 * k); d.polygon([(a_ * k, b_ * k) for a_, b_ in ((115, 64), (166, 92), (64, 92))], fill=coul + (255,)); [d.rectangle([x * k, 100 * k, (x + 15) * k, 138 * k], fill=coul + (255,)) for x in (72, 107, 143)]; d.rectangle([64 * k, 144 * k, 166 * k, 156 * k], fill=coul + (255,))
    X._txt(d, k, 220, 84, nom, 86, (255, 255, 255), HB.OSW, "lm"); X._txt(d, k, 222, 160, sous, 46, (190, 206, 236), HB.INT, "lm"); return HB.fini(im)
def p_deguise(t):
    """« Un numéro, ça se déguise. Raccroche. »"""
    c = C["deguise"]; q = "s02b"; im, m, z = salon(t, c, C["allons"] - c, "r_droite"); d_ = mot(q, "déguise") - .15; ra = mot(q, "Raccroche") - .15; r_mur(im, m, z, t, c, [(c, "paume"), (d_, "ouvre"), (ra, "doigt")], k=q, yeux=lambda v: "sourcil" if v > d_ else "camera", g=12)
    pop(im, appelant("MA BANQUE"), t, c + .05, 540, 230, TOUR(t, .8)); pop(im, X.tampon("DÉGUISÉ ?", 130), t, d_, 690, 345, -7, d=.22); return im
def p_allons(t): c = C["allons"]; q = "s02b"; return entre(t, c + .72, PLAN2, c + .30, lambda: HB.film(p_coffre(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kR=q, inverse=True))
def p_quoi(t): c = C["quoi"]; return sort(t, c, lambda: HB.film(p_disparu(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kM="s08a", inverse=True, g=42))
def p_manteau(t):
    c = C["manteau"]; q = "s08a"; im, m, z = salon(t, c, C["conseiller"] - c, "assis"); m_assis(im, m, z, t, c, [(c, "ouvre"), (mot(q, "veilleur") - .3, "haut")], [(c, "genou")], k=q, muet="o", yeux="choc", amp=1.3, g=13, oreilles_=6); return im
def p_conseiller(t):
    c = C["conseiller"]; q = "s08b"; im, m, z = salon(t, c, C["quiz"] - c, "r_serre"); n = mot(q, "numéro") - .3; r_mur(im, m, z, t, c, [(c, "bas"), (T[q] + .05, "doigt"), (n, "paume")], k=q, g=14, yeux=lambda v: "sourcil" if v > n else "camera"); return im
def p_quiz(t):
    c = C["quiz"]
    def persos(im, m, z, t, c, q0, r0, kR):
        m_assis(im, m, z, t, c, [(c, "genou"), (q0, "joue"), (r0 + .5, "haut")], [(c, "genou"), (r0 + .5, "ouvre")], muet="ferme" if t < r0 + .45 else "o" if t < r0 + .7 else "sourire", g=4, fin=r0 + 3, base=2 if q0 < t < r0 else 0)
        r_perche(im, m, z, t, c, [(c, "doigt"), (T["s09a"] + .02, "paume"), (q0 + .1, "menton"), (r0 - .05, "haut")], k=kR, yeux=lambda v: "camera" if v < q0 + 1.2 or v > r0 else "sourcil", amp=.8, g=3, fin=r0 + 3)
    return quiz(t, c, "s09a", "s10a", "Pourquoi le faux conseiller te presse ?", ("Pour sauver", "ton argent"), ("Pour que tu ne", "vérifies pas"), None, persos=persos)
def p_presse(t):
    """« Quand tu as peur, tu ne vérifies plus rien. Celui qui te presse ne te protège pas. »"""
    c = C["presse"]; q = "s10a"; im, m, z = salon(t, c, C["entree2"] - c, "r_droite"); a_ = mot(q, "Celui") - .1; r_perche(im, m, z, t, c, [(c, "paume"), (mot(q, "vérifies") - .2, "ouvre"), (a_, "haut")], k=q, g=15, yeux="camera")
    pop(im, HB.carte(980, 270, (("CELUI QUI TE PRESSE", 100, HB.ENCRE, 80), ("NE TE PROTÈGE PAS", 112, HB.ROUGE, 192))), t, a_, 540, 230, -1.5 + TOUR(t, .7)); return im
def p_entree2(t): c = C["entree2"]; return entre(t, c + .14, NUIT2, c - .12, lambda: HB.film(p_nuit2(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, inverse=True, g=44))

# --------------------------------------------------------------- salon : que faire ?
def p_sortie2(t): c = C["sortie2"]; return sort(t, c, lambda: HB.film(p_faux(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kM="s15a", inverse=True, g=46))
def p_raccroche(t):
    """« Tu raccroches. Puis tu rappelles toi-même ta banque, avec le numéro que tu connais déjà. »"""
    c = C["raccroche"]; q = "s15b"; im, m, z = salon(t, c, C["code"] - c, "r_droite"); a_ = mot(q, "raccroches") - .15; b_ = mot(q, "rappelles") - .15; r_perche(im, m, z, t, c, [(c, "haut"), (b_, "ouvre"), (mot(q, "connais") - .3, "moi")], k=q, g=17); pop(im, etape(0, "Raccroche", "oui"), t, a_, 540, 180, 0, 1, .36); pop(im, etape(1, "Rappelle le numéro que tu connais", "oui"), t, b_, 540, 330, 0, 1, .36); return im
def p_code(t): c = C["code"]; q = "s16a"; im, m, z = salon(t, c, C["jamais"] - c, "assis"); m_assis(im, m, z, t, c, [(c, "genou"), (mot(q, "petit") - .3, "un")], [(c, "tel_bas"), (T[q] + .1, "tel")], k=q, muet="ferme", g=18, oreilles_=7); return im
def p_jamais(t):
    """« Jamais. Ton vrai conseiller ne te demandera jamais un code, ni un mot de passe. »"""
    c = C["jamais"]; q = "s16b"; im, m, z = salon(t, c, C["valide"] - c, "r_droite"); a_ = mot(q, "code") - .15; b_ = mot(q, "passe") - .35; r_perche(im, m, z, t, c, [(c, "doigt"), (T[q] + .9, "moi"), (a_, "doigt")], [(c, "genou"), (a_, "hanche")], k=q, g=19)
    for i, (x_, s, d0) in enumerate(((290, "CODE", a_), (790, "MOT DE PASSE", b_))):
        pop(im, HB.carte(460, 220, ((s, 72, HB.ENCRE, 62), ("• • • •", 110, HB.ENCRE, 156))), t, d0, x_, 250, (-2, 2)[i] + TOUR(t + i)); X.croix(im, x_, 300, 52, ss(seg(t, d0 + .35, d0 + .7)), ep=20) if t > d0 + .35 else None
    return im
def p_valide(t):
    """« Et si tu as déjà validé, préviens ta banque tout de suite, puis porte plainte. »"""
    c = C["valide"]; q = "s17a"; im, m, z = salon(t, c, C["fache"] - c, "r_droite"); a_ = mot(q, "préviens") - .15; b_ = mot(q, "porte") - .15; r_perche(im, m, z, t, c, [(c, "menton"), (a_, "haut"), (b_, "ouvre")], [(c, "croise"), (a_, "hanche")], k=q, g=20); pop(im, etape(0, "Préviens ta banque, vite", "oui"), t, a_, 540, 180, 0, 1, .36); pop(im, etape(1, "Porte plainte", "oui"), t, b_, 540, 330, 0, 1, .36); return im
def p_fache(t): c = C["fache"]; q = "s17b"; im, m, z = salon(t, c, C["mieux"] - c, "assis"); m_assis(im, m, z, t, c, [(c, "genou"), (T[q] + .1, "tete")], [(c, "tel")], k=q, muet="ferme", g=21, oreilles_=9, yeux=lambda v: "choc" if v > T[q] + .4 else "base"); return im
def p_mieux(t):
    c = C["mieux"]; q = "s17c"; im, m, z = salon(t, c, C["toi"] - c, "r_droite"); v_ = mot(q, "temps") - .3; r_perche(im, m, z, t, c, [(c, "genou"), (T[q] + .05, "ouvre"), (v_, "croise")], [(c, "genou"), (v_, "croise")], k=q, g=22, yeux=lambda v: "camera")
    pop(im, HB.carte(900, 240, (("UN VRAI CONSEILLER", 88, HB.ENCRE, 72), ("TE LAISSE LE TEMPS", 98, (46, 125, 80), 172))), t, v_, 540, 220, -1 + TOUR(t, .7)); return im
def p_toi(t):
    def persos(im, m, z, t, c, t2):
        k = "s18a"; m_assis(im, m, z, t, c, [(c, "haut")] + [(c + .5 + .42 * i, ("ouvre", "haut")[i % 2]) for i in range(int((fin_de(k) + .4 - c - .5) / .42))], [(c, "genou")], muet="sourire", g=8, amp=1.3)
        r_perche(im, m, z, t, c, [(c, "menton"), (T[k] - .02, "moi"), (t2 - .02, "ouvre")], k=k, clin=(fin_de(k) - .02, fin_de(k) + .26), g=6)
    return commentaire(t, C["toi"], "s18a", persos=persos)

# --------------------------------------------------------------- la fable : la fermière, le coffre et le faux veilleur
CHAMBRE = lambda z, cx, cy, t, c, d, zoom=.03: vue_nb(decor_nb("nb_decor_chambre_close" if os.path.exists("brut/nb_decor_chambre_close.png") else "nb_decor_chambre"), z, cx, cy, t, c, d, zoom)
FERME = lambda z, cx, cy, t, c, d, zoom=.03: vue_nb(decor_nb("nb_decor_ferme"), z, cx, cy, t, c, d, zoom)
def fermiere(im, m, z, t, c, gauche=None, droite=None, x=790, y=1705, e=.92, **o): return ep38_rig.jeu(im, m, z, "fermiere", t, c, gauche, droite, x=x, y=y, e=e, **o)
def veilleur(im, m, z, t, c, gauche=None, droite=None, x=290, y=1705, e=.98, **o): return ep38_rig.jeu(im, m, z, "veilleur", t, c, gauche, droite, x=x, y=y, e=e, **o)
@functools.lru_cache(8)
def objet_nb(nom, h, e=0): c = X.reduit(net(nom), h); return X.contour(c, e) if e else c
def coffre(im, m, z, x, y, h=330, deg=0.): HB.tourne(im, objet_nb("nb_coffre", h), *m(x, y - h / 2), z, deg)
def lampe(t, h=300, f=0.):
    """la lanterne pend à sa main et balance un peu ; elle éclaire doucement autour"""
    def pose(im, x, y, k):
        a_ = 5 * math.sin(t * 3.1); c_ = objet_nb("nb_lanterne", h); a = math.radians(a_); cx, cy = x - h * .44 * k * math.sin(a), y + h * .44 * k * math.cos(a); yy, xx = np.ogrid[:im.shape[0], :im.shape[1]]; d = np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * (210 * k) ** 2)).astype(np.float32)[..., None]; im += (255 - im) * d * (.26 + .34 * f + .03 * math.sin(t * 9)); HB.tourne(im, c_, cx, cy, k, a_)
    return pose
def porte_coffre(h=250, px=412, py=640):
    return lambda im, G, k: HB.tourne(im, objet_nb("nb_coffre", h), *(G @ np.array([px, py, 1.]))[:2], k, 0)
def toctoc(im, t, t0, x, y, n=5, d=.26):
    for i in range(n):
        u = (t - t0 - d * i) / .5
        if 0 < u < 1: HB.tourne(im, HB.texte("TOC !", 120, (250, 250, 250), 11), x + (-62, 62)[i % 2] + 30 * (h01(7, i) - .5), y - 110 * u + (-95, 95)[i % 2], r(min(1, u * 3)), 24 * (h01(9, i) - .5), 1 - ss(seg(u, .6, 1)))
def p_coffre(t):
    """« une fermière garde son or dans un coffre. La nuit, un veilleur protège le village. »"""
    c = C["coffre"]; q = "s03a"; nu = mot(q, "nuit") - .4
    if t < nu:
        im, m, z = CHAMBRE(1.04, 545, 950, t, PLAN2, 5.); co = mot(q, "coffre") - .2; coffre(im, m, z, 330, 1660, 380); fermiere(im, m, z, t, c, [(c, "basrobe"), (co - .2, "ouvre")], [(c, "hanche")], x=780, g=21, muet="ferme"); HB.tourne(im, X.piece(120), *m(330, 1190 - 40 * abs(math.sin(t * 4))), z * r(seg(t, co, co + .4)), 0) if t > co else None; return im
    im, m, z = FERME(1.04, 545, 950, t, nu, 5.); u = np.clip((t - nu) / 2.6, 0, 1); x_ = 40 + 330 * u; veilleur(im, m, z, t, c, [(c, "bas")], [(c, "lampe")], x=x_, g=22, muet="ferme", lampe=lampe(t), cote=1, pas=(t - nu) * .95 * (1 if u < 1 else 0) if u < 1 else None); return im
def p_tambourine(t):
    """« on tambourine à sa porte. L'homme porte la lanterne et le manteau du veilleur. »"""
    c = C["tambourine"]; q = "s04a"; im, m, z = FERME(1.04, 545, 950, t, c, C["vite"] - c); lh = mot(q, "homme") - .3; n = 9; veilleur(im, m, z, t, c, [(c, "lampe_bas")], [(c + .16 * i, ("frappe", "frappe2")[i % 2]) for i in range(n)] + [(lh, "hanche")], x=316, g=23, amp=1.3, lampe=lampe(t, f=ss(seg(t, lh, lh + .35)) * (1 - ss(seg(t, lh + 1.0, lh + 1.5))))); toctoc(im, t, c + .1, 690, 800)
    return im
def p_vite(t):
    c = C["vite"]; q = "s05a"; do = mot(q, "Donnez") - .15; im, m, z = FERME(1.04, 545, 950, t, c, C["prenez"] - c, .06); veilleur(im, m, z, t, c, [(c, "hanche"), (do, "ouvre")], [(c, "haut"), (do, "tend")], k=q, amp=1.6, g=24, x=250); fermiere(im, m, z, t, c, [(c, "basrobe")], [(c, "hanche")], x=830, muet="o", g=25)
    pop(im, HB.texte("VITE !", 230, (250, 250, 250), 16), t, T[q] - .02, 540, 320, -5 + TOUR(t, 2, 14)) if t < do else None; return im
def p_prenez(t):
    """« Mon Dieu ! Tenez, prenez tout ! » : elle lui donne le coffre, de ses bras aux siens"""
    c = C["prenez"]; q = "s06a"; te = mot(q, "Tenez") - .1; im, m, z = FERME(1.04, 545, 950, t, c, C["disparu"] - c, .04); u = ss(seg(t, te - .05, te + .6)); a_, b_ = (804, 1217), (262, 1195); X_ = a_[0] + (b_[0] - a_[0]) * u, a_[1] + (b_[1] - a_[1]) * u - 40 * math.sin(math.pi * u)
    tient = lambda im, G, k: HB.tourne(im, objet_nb("nb_coffre", 250), *m(*X_), z, -5 * math.sin(math.pi * u))
    fermiere(im, m, z, t, c, [(c, "basrobe"), (te, "tend")], [(c, "porte"), (te + .15, "haut")], x=830, k=q, amp=1.5, g=26, porte=tient if u < .5 else None); veilleur(im, m, z, t, c, [(c, "bas"), (te, "ouvre"), (te + .3, "porte")], [(c, "tend"), (te + .3, "porte")], x=280, muet="ferme", g=27, porte=tient if u >= .5 else None); return im
def p_disparu(t):
    """« Il prend le coffre… et il disparaît dans la nuit. Le voleur, c'était lui. »"""
    c = C["disparu"]; q = "s07a"; di = mot(q, "disparaît") - .5; vo = mot(q, "voleur") - .1; im, m, z = FERME(1.04, 545, 950, t, c, C["quoi"] + .9 - c); u = seg(t, di, di + 1.3); x = 280 - 640 * u * (.6 + .4 * u); s_ = 1 if t < di else -1
    fermiere(im, m, z, t, c, [(c, "tend"), (di + .4, "haut")], [(c, "hanche")], x=830, muet=lambda v: "ferme" if v < di + .3 else "o", g=28)
    if u < 1: veilleur(im, m, z, t, c, [(c, "porte")], [(c, "porte")], x=x, sens=s_, muet=lambda v: "base" if v > c + .9 else "ferme", g=29, corp=4. * (u > 0), porte=porte_coffre(), pas=2.6 * (t - di) if u > 0 else None)
    if t > vo: pop(im, X.tampon("VOLEUR !", 210, (30, 30, 30)), t, vo, 440, 560, -9, d=.22)
    return im
def p_nuit2(t):
    """« on tambourine encore. Mais cette fois, la fermière garde sa porte fermée. »"""
    c = C["nuit2"]; q = "s11a"; ta = mot(q, "tambourine") - .4; fo = mot(q, "fermière") - .3; im, m, z = CHAMBRE(1.04, 545, 950, t, NUIT2, 6.); fermiere(im, m, z, t, c, [(c, "haut"), (fo, "hanche")], [(c, "bas"), (fo, "hanche")], x=780, g=31, muet=lambda v: "o" if v < fo else "ferme"); toctoc(im, t, ta, 236, 760, 9, .24); return im
def p_attendez(t):
    c = C["attendez"]; q = "s12a"; v_ = mot(q, "vrai") - .2; im, m, z = CHAMBRE(1.46, 740, 860, t, c, C["tel"] - c, .05); fermiere(im, m, z, t, c, [(c, "haut"), (v_, "doigt")], [(c, "hanche")], x=780, k=q, amp=1.4, g=32); pop(im, X.bulle("ATTENDEZ LÀ !", 100, 1), t, T[q], 380, 300, -3 + TOUR(t)) if t < v_ else pop(im, X.bulle("AU VRAI VEILLEUR !", 84, 1), t, v_, 400, 300, -3 + TOUR(t)); return im

# --------------------------------------------------------------- aujourd'hui
def p_tel(t):
    """« le voleur ne frappe plus à la porte. Il téléphone. »"""
    c = C["tel"]; q = "s13a"; im = rayons(t, 16, 210, 160); m = lambda x, y: (x, y); te = mot(q, "téléphone") - .25; veilleur(im, m, 1., t, c, [(c, "bas")], [(c + .16 * i, ("tend", "haut")[i % 2]) for i in range(int(max(1, (te - c) / .16)))] + [(te, "haut")], x=330, y=1790, e=1.05, g=33, muet=lambda v: "ferme" if v < te else ("base", "mi")[int(v * 6) % 2])
    if t < te: toctoc(im, t, c + .1, 760, 800, 9, .24)
    else: ph, b = X.telephone(420, nb=True); e = r(seg(t, te, te + .4)); HB.tourne(im, ph, 780, 820, e, TOUR(t, 3, 12)); HB.tourne(im, X._ecran_banque(int(b[2] - b[0]), int(b[3] - b[1])), 780, 820, e, TOUR(t, 3, 12))
    return im
def p_millions(t):
    """« ces fraudes par manipulation ont coûté cinq cent seize millions d'euros. »"""
    c = C["millions"]; q = "s13b"; im = rayons(t, 16, 220, 174); a_ = mot(q, "coûté") - .1; f = mot(q, "millions") - .1; pop(im, HB.carte(960, 220, (("FRANCE, 2025", 100, HB.ENCRE, 76), ("source : Banque de France", 54, (90, 90, 90), 168)), (248, 248, 248)), t, c + .05, 540, 300, -1.5); n = int(516 * ss(seg(t, a_, f + .2)))
    for i in range(18):
        v = t - a_ - .11 * i
        if v > 0: x_ = 130 + 820 * h01(51, i); y_ = -80 + 900 * v + 500 * v * v; HB.tourne(im, X.piece(110), x_, y_, 1, 260 * v) if y_ < 2000 else None
    if t > a_: pop(im, HB.texte(f"{n}", 380, (250, 250, 250), 22), t, a_, 540, 800, -3 + TOUR(t))
    pop(im, HB.texte("MILLIONS D’EUROS", 124, (250, 250, 250), 12), t, f, 540, 1090, 2 + TOUR(t + 1)); return im
def p_faux(t):
    """« Et le plus souvent, c'est un faux conseiller bancaire. »"""
    c = C["faux"]; q = "s14a"; im = rayons(t, 16, 214, 168); m = lambda x, y: (x, y); fa = mot(q, "faux") - .15; veilleur(im, m, 1., t, c, [(c, "hanche")], [(c, "ouvre"), (fa, "hanche")], x=540, y=1800, e=1.06, g=34, muet="base"); pop(im, HB.carte(980, 250, (("FAUX CONSEILLER", 120, HB.ENCRE, 84), ("BANCAIRE", 104, HB.ENCRE, 192)), (248, 248, 248)), t, fa, 540, 300, -2 + TOUR(t)); return im

# --------------------------------------------------------------- montage
PLAN2 = mot("s02b", "Allons") - .12 + 2.05; NUIT2 = fin_de("s10a") + .10 + 1.05
prepare([("appel", 0., p_appel), ("crois", T["s01b"] - .14, p_crois), ("numero", T["s02a"] - .16, p_numero), ("deguise", T["s02b"] - .14, p_deguise), ("allons", mot("s02b", "Allons") - .12, p_allons), ("coffre", PLAN2, p_coffre), ("tambourine", T["s04a"] - .20, p_tambourine), ("vite", T["s05a"] - .16, p_vite),
         ("prenez", T["s06a"] - .16, p_prenez), ("disparu", T["s07a"] - .22, p_disparu), ("quoi", T["s08a"] - .60, p_quoi), ("manteau", mot("s08a", "avait") - .30, p_manteau), ("conseiller", T["s08b"] - .14, p_conseiller), ("quiz", T["s09a"] - .30, p_quiz), ("presse", mot("s10a", "Quand") - .10, p_presse), ("entree2", fin_de("s10a") + .10, p_entree2),
         ("nuit2", NUIT2, p_nuit2), ("attendez", T["s12a"] - .20, p_attendez), ("tel", T["s13a"] - .25, p_tel), ("millions", T["s13b"] - .20, p_millions), ("faux", T["s14a"] - .20, p_faux), ("sortie2", T["s15a"] - .62, p_sortie2), ("raccroche", T["s15b"] - .14, p_raccroche),
         ("code", T["s16a"] - .16, p_code), ("jamais", T["s16b"] - .14, p_jamais), ("valide", T["s17a"] - .14, p_valide), ("fache", T["s17b"] - .16, p_fache), ("mieux", T["s17c"] - .14, p_mieux), ("toi", T["s18a"] - .20, p_toi), ("fin", T["fin"] - .30, MO.fin)],
        {"coffre", "tambourine", "vite", "prenez", "disparu", "nuit2", "attendez", "tel", "millions", "faux"})
def bruits():
    """(nom, instant, volume) ; une seule cloche, sur la bonne réponse"""
    t, M = C, mot; F = [("vibre", .02, .5), ("vibre", 1.6, .3), ("swish", t["crois"], .16), ("swish", t["numero"], .16), ("vibre", M("s02a", "numéro") - .2, .4), ("swish", t["deguise"], .16), ("toc", M("s02b", "déguise") - .1, .7), ("tele", t["allons"] + .15, .5), ("souffle", t["allons"] + .9, .42)]
    F += [("piece", M("s03a", "coffre") - .1, .5), ("swish", M("s03a", "nuit") - .4, .2)] + [("pas", M("s03a", "nuit") + .1 + .34 * i, .32) for i in range(4)] + [("toc", t["tambourine"] + .1 + .26 * i, .75) for i in range(5)] + [("pop", M("s04a", "lanterne") - .1, .45), ("boing", T["s05a"] - .02, .22), ("swish", t["prenez"], .16), ("toc", M("s06a", "Tenez") + .5, .4)]
    F += [("pas", M("s07a", "disparaît") - .45 + .12 * i, .4) for i in range(7)] + [("toc", M("s07a", "voleur") - .05, .8), ("souffle", t["quoi"] + .05, .42), ("swish", t["conseiller"], .16), ("swish", t["quiz"], .16), ("ding", T["s10a"] + .10, .42), ("pop", M("s10a", "Celui") - .1, .5), ("tele", t["entree2"] + .02, .4), ("souffle", t["entree2"] + .3, .42)]
    F += [("toc", M("s11a", "tambourine") - .4 + .24 * i, .7) for i in range(9)] + [("pop", T["s12a"], .5), ("pop", M("s12a", "vrai") - .2, .45)] + [("toc", t["tel"] + .1 + .24 * i, .5) for i in range(int(max(1, (M("s13a", "téléphone") - .3 - t["tel"]) / .24)))] + [("vibre", M("s13a", "téléphone") - .25, .6)]
    F += [("piece", M("s13b", "coûté") + .15 + .24 * i, .34) for i in range(7)] + [("pop", M("s13b", "millions") - .1, .55), ("pop", M("s14a", "faux") - .15, .5), ("souffle", t["sortie2"] + .05, .42), ("swish", t["raccroche"], .16), ("pop", M("s15b", "raccroches") - .15, .42), ("pop", M("s15b", "rappelles") - .15, .42), ("swish", t["code"], .16)]
    return F + [("swish", t["jamais"], .16), ("pop", M("s16b", "code") - .15, .42), ("pop", M("s16b", "passe") - .35, .42), ("swish", t["valide"], .16), ("pop", M("s17a", "préviens") - .15, .42), ("pop", M("s17a", "porte") - .15, .42), ("swish", t["fache"], .16), ("swish", t["mieux"], .16), ("pop", M("s17c", "temps") - .3, .45), ("swish", t["toi"], .16), ("pop", t["toi"] + .25, .4), ("tele", t["fin"] + .3, .35)]
def couverture():
    """le mouton affolé derrière le fauteuil, l'appel de « MA BANQUE »"""
    c = C["appel"]; t = 1.2; im, m, z = salon(t, c, 4., "cache", 0); m_cache(im, m, z, t, -3., [(-3., "tete")], [(-3., "tel_haut")], muet="o", yeux="choc", amp=0); g = np.linspace(0, 1, H)[:, None, None]; im *= 1 - .5 * np.clip((.30 - g) / .30, 0, 1); HB.tourne(im, appelant("MA BANQUE"), 540, 250, 1.06, -2)
    HB.tourne(im, HB.texte("RACCROCHE !", 172, HB.JAUNE, 17), 540, 1475, 1, -3); HB.tourne(im, HB.carte(420, 92, (("ÉPISODE 38", 62, (255, 255, 255), 45),), HB.ROUGE), 540, 1690, 1); return im
if __name__ == "__main__":
    if ARGS[:1] == ["--images"]: planche([float(x) for x in ARGS[1].split(",")], ARGS[2], int(ARGS[3]) if len(ARGS) > 3 else 6, float(ARGS[4]) if len(ARGS) > 4 else .3)
