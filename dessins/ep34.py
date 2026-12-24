"""Épisode 34 « Le colis bloqué » : le SMS à 1,99 €. usage : python ep34.py --images t1,t2,… sortie.jpg [colonnes] [échelle] | --plans sortie.jpg (3 images par plan)"""
import sys; ARGS = sys.argv[1:]
from moteur import *
from PIL import Image, ImageDraw
import moteur as MO, accessoires as X
charge("colis", [("s01a", .30), ("s01b", .20), ("s02a", .24), ("s02b", .22), ("s03a", 1.10), ("s04a", .40), ("s05a", 1.05), ("s06a", .40), ("s07a", .55), ("s07b", .30), ("s08a", .85), ("s08b", .25), ("s09a", .50), ("s10a", 3.12), ("s11a", 1.15),
                 ("s12a", .45), ("s13a", .55), ("s13b", .45), ("s14a", .45), ("s15a", .85), ("s15b", .22), ("s16a", .35), ("s16b", .22), ("s17a", .30), ("s17b", .30), ("s17c", .22), ("s18a", .45), ("fin", .80)], "LE COLIS BLOQUÉ", "1,99 €… et c’est réglé ?")
EP.update(num=34, nom="EP34_Le_colis_bloque", titre_fin=T["s02a"] - .30); r = HB.ressort; TOUR = lambda t, k=1., v=4.: k * math.sin(t * v)
@functools.lru_cache(None)
def objet(nom, h, e=7):
    c = net(nom).copy()
    if nom == "nb_cle": z = c[:150]; z *= 1 - np.clip((z.min(2, keepdims=True) - 205) / 35, 0, 1)   # l'anneau est vide
    return X.contour(X.reduit(c, h), e)
def vole(im, c, t, t0, t1, a_, b_, haut=160, k=1., tours=1.):
    """objet lancé d'une main à l'autre"""
    if t0 <= t <= t1: u = seg(t, t0, t1); HB.tourne(im, c, a_[0] + (b_[0] - a_[0]) * u, a_[1] + (b_[1] - a_[1]) * u - 4 * haut * u * (1 - u), k, 360 * tours * u)
def pop(im, c, t, t0, x, y, deg=0., k=1., d=.4, op=1.): HB.tourne(im, c, x, y, k * r(seg(t, t0, t0 + d)), deg, op) if t > t0 else None

# --------------------------------------------------------------- salon : le message
def p_colis(t):
    c = C["colis"]; q = "s01a"; im, m, z = salon(t, c, C["crois"] - c, "mouton"); d = mot(q, "dois") - .05; p = mot(q, "euro") - .05
    mouton(im, m, z, t, c, [(c, "haut"), (d, "montre"), (mot(q, "recevoir") - .3, "ouvre")], [(c, "tel_haut"), (d + .1, "tel")], k=q, muet="sourire", yeux=lambda v: "choc" if v < d - .3 else "base", amp=1.2, base=-1); return im
def p_crois(t):
    c = C["crois"]; q = "s01b"; im, m, z = salon(t, c, C["ecrit"] - c, "renard"); renard(im, m, z, t, c, [(c, "croise"), (mot(q, "colis") - .25, "doigt"), (mot(q, "deux") - .2, "ouvre")], k=q, yeux=lambda v: "sourcil" if v < T[q] + .9 else "camera"); return im
def p_ecrit(t):
    c = C["ecrit"]; q = "s02a"; im, m, z = salon(t, c, C["piege"] - c, "mouton"); e = mot(q, "Et") - .1
    mouton(im, m, z, t, c, [(c, "haut"), (T[q] + .1, "montre"), (e, "ouvre")], [(c, "tel"), (e + .1, "tel_bas")], k=q, amp=1.15, g=11)
    y0 = ss(seg(t, mot(q, "message") - .55, mot(q, "message") - .2)); HB.tourne(im, X.sms(), 540, 262 - 560 * (1 - y0), 1 + .05 * math.sin(math.pi * seg(t, mot(q, "deux") - .05, mot(q, "deux") + .35)), TOUR(t, .8, 3)); return im
def p_piege(t):
    c = C["piege"]; q = "s02b"; im, m, z = salon(t, c, C["allons"] - c, "renard"); renard(im, m, z, t, c, [(c, "croise"), (mot(q, "justement") - .28, "haut")], k=q, yeux=lambda v: "camera" if v > mot(q, "justement") else "base", g=12)
    pop(im, HB.texte("LE PIÈGE", 170), t, mot(q, "piège") - .12, 540, 175, -4 + TOUR(t)); return im
def p_allons(t):
    c = C["allons"]; q = "s02b"; t0, t1 = C["allons"] + .72, PLAN2
    return entre(t, t0, t1, c + .30, lambda: HB.film(p_chapeau(t), t), lambda im, v, z: duo_tele(im, v, z, t, c, [(c, "haut"), (c + .10, "tele")], [(c, "bas"), (c + .55, "haut")], kR=q, muet="o" if t > c + .6 else "ferme", yeuxM="choc" if .6 < t - c < 1.3 else "base", baseM=-3))

# --------------------------------------------------------------- la fable : une casquette suffit
CHAP = functools.lru_cache(None)(lambda n: _chap(n))
def _chap(n):
    """la casquette seule (découpée dans le dessin de la tête coiffée) et son centre dans le repère du personnage"""
    c = tete_filou(n, "base", "base"); a_ = polygone(c.shape, MO.contour_casquette(n)); s = calque(c, a_, .6); ys, xs = np.where(s[..., 3] > 8); b = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1); return s[b[1]:b[3], b[0]:b[2]], ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)
RUE_C = lambda z, cx, cy, t, c, d, zoom=.03: vue_nb(decor_nb("nb_decor_martin", "CHAPEAUX", ENS_MARTIN, 260), z, cx, cy, t, c, d, zoom)
MAISON = lambda z, cx, cy, t, c, d, zoom=.03: vue_nb(decor_nb("nb_decor_maison"), z, cx, cy, t, c, d, zoom)
def p_chapeau(t):
    """« un filou s'achète une casquette de facteur » : il la lève, puis se la pose sur la tête"""
    c = C["chapeau"]; q = "s03a"; im, m, z = RUE_C(1.12, 560, 930, t, PLAN2, 4.2); a_ = mot(q, "achète") - .15; po = mot(q, "casquette"); x, y, e = 640, 1720, 1.0; s, (cx, cy) = CHAP("facteur")
    G = filou(im, m, z, t, c, [(c, "bas"), (a_ - .35, "haut"), (po + .55, "ouvre")], [(c, "hanche"), (a_ + .1, "bas"), (po + .2, "salut"), (po + 1.3, "hanche")], chapeau="facteur" if t >= po + .12 else None, x=x, y=y, e=e, base=-1, g=21)
    P = lambda a__, b__: (G @ np.array([a__, b__, 1.]))[:2]; tenu = np.array(P(8, 318)); tete_ = np.array(P(cx, cy)); boutique = np.array(m(395, 640))
    if a_ - .45 < t < po + .12:
        u = ss(seg(t, a_ - .45, a_)); v = ss(seg(t, po - .32, po + .12)); p = boutique * (1 - u) + tenu * u; p = p * (1 - v) + tete_ * v - np.array([0, 190 * math.sin(math.pi * v)]); HB.tourne(im, s, p[0], p[1], e * z * (.35 + .65 * u), -14 * (1 - v) + TOUR(t, 4, 6) * (1 - v))
    return im
def feuille(im, m, z, u, D="nb_decor_maison", entre=None):
    """porte de la maison ouverte de u (0 à 1), vers l'intérieur, charnière à gauche ; entre() : la personne derrière le battant"""
    if u <= 0: return
    b, q = decor_nb(D); x0, y0, x1, y1 = PORTE; S = 832 / 1085.; A = m(x0 / S, y0 / S); B_ = m(x1 / S, y1 / S); l, h = B_[0] - A[0], B_[1] - A[1]; X0, Y0, X1, Y1 = int(max(0, A[0])), int(max(0, A[1])), int(min(W, B_[0])), int(min(H, B_[1]))
    if X1 <= X0 or Y1 <= Y0: return
    g = np.linspace(30, 74, Y1 - Y0, dtype=np.float32)[:, None, None]; im[Y0:Y1, X0:X1] = g; fd = im.copy() if entre else None; entre() if entre else None; an = u * math.radians(74); w = l * math.cos(an); k = 1 - .20 * math.sin(an); f = 2.; p = b[int(y0 * f):int(y1 * f), int(x0 * f):int(x1 * f)] * (1 - .35 * u)
    Q = np.float32([[A[0], A[1]], [A[0] + w, A[1] + h * (1 - k) * .55], [A[0] + w, B_[1] - h * (1 - k) * .45], [A[0], B_[1]]]) - np.float32([X0, Y0]); M = cv2.getPerspectiveTransform(np.float32([[0, 0], [p.shape[1], 0], [p.shape[1], p.shape[0]], [0, p.shape[0]]]), Q); r_ = cv2.warpPerspective(np.dstack([p, np.full(p.shape[:2], 255., np.float32)]), M, (X1 - X0, Y1 - Y0), flags=cv2.INTER_AREA); al = r_[..., 3:] / 255; im[Y0:Y1, X0:X1] = im[Y0:Y1, X0:X1] * (1 - al) + r_[..., :3] * al
    if entre: q_ = im[Y0:Y1, X0:X1].copy(); im[:] = fd; im[Y0:Y1, X0:X1] = q_                                   # rien ne dépasse de l'embrasure
    x = int(A[0] + w); cv2.line(im, (x, int(Q[1][1] + Y0)), (x, int(Q[2][1] + Y0)), (14, 14, 14), max(2, int(4 * z)), cv2.LINE_AA)
def trois_portes(t, c, ouv, gens=None, fond=None):
    """écran coupé en trois : la même porte, trois maisons"""
    im = np.full((H, W, 3), 16, np.float32) if fond is None else fond; S = 832 / 1085.; cx = (PORTE[0] + PORTE[2]) / 2 / S; k = 1.05
    for i in range(3):
        e = ss(seg(t, c + .10 * i, c + .28 + .10 * i)); zz = k * (1 + .012 * (t - c)); v, mm = cadre_nb(decor_nb("nb_decor_maison"), zz, cx, 1920 - 962 / zz); X0 = 366 * i; dx = X0 + 174 - W / 2; m = lambda x, y: mm(x, y)
        u = ouv(i); feuille(v, m, zz, u, entre=(lambda: gens(i, v, m, zz)) if gens and u < .85 else None)
        if gens and u >= .85: gens(i, v, m, zz)
        dy = int(round((1 - e) * (H if i % 2 else -H))); f = cv2.warpAffine(v * (.90, 1., .95)[i], np.float32([[1, 0, dx], [0, 1, 0]]), (W, H), borderValue=(16, 16, 16)); f[:, :X0] = f[:, X0 + 348:] = 16; A, B_ = max(0, X0 - 18), min(W, X0 + 366)
        if dy < H and dy > -H: im[max(0, dy):min(H, H + dy), A:B_] = f[max(0, -dy):min(H, H - dy), A:B_]
    return im
def p_portes(t):
    """« Il n'a aucun colis. Mais avec la casquette, toutes les portes s'ouvrent. »"""
    c = C["portes"]; q = "s04a"; b = mot(q, "toutes") - .12
    if t < b + .5:
        im, m, z = MAISON(1.24, 640, 930, t, c, b - c); k = mot(q, "casquette"); filou(im, m, z, t, c, [(c, "bas"), (mot(q, "aucun") - .2, "ouvre")], [(c, "bas"), (mot(q, "aucun") - .2, "ouvre"), (k - .3, "salut")], x=650, y=1700, amp=1.3, base=-1, g=22, k=None)
        a_ = mot(q, "aucun"); s = 1 - ss(seg(t, k - .5, k - .2)); pop(im, objet("nb_paquet", 250), t, a_ - .1, 330, 420, -4 + TOUR(t, 2), s); X.croix(im, 330, 420, 120 * s, seg(t, mot(q, "colis") + .05, mot(q, "colis") + .4) if s > .9 else 0, (30, 30, 30), 24)
        if t < b: return im
    o = mot(q, "ouvrent"); im = trois_portes(t, b, fond=im if t < b + .5 else None, ouv=lambda i: ss(seg(t, o - .42 + .20 * i, o - .10 + .20 * i)))
    for i in range(3): pop(im, HB.texte("!", 210, (250, 250, 250), 13), t, o - .05 + .20 * i, 174 + 366 * i, 380, 6 * (i - 1) + TOUR(t + i, 3, 6))
    return im
def p_toc(t):
    """« Toc toc toc ! Votre paquet est bloqué au dépôt. Un sou, et il est à vous ! »"""
    c = C["toc"]; q = "s05a"; im, m, z = MAISON(1.10, 560, 940, t, c, C["maisons"] - c); v = mot(q, "Votre"); s = mot(q, "sou") - .28
    coups = [T[q] - .62, T[q] - .42, T[q] - .22, T[q] + .04, T[q] + .30, T[q] + .56]; fr = sum(16 * math.exp(-((t - a_) / .055) ** 2) for a_ in coups)
    filou(im, m, z, t, c, [(c, "toc"), (v - .05, "ouvre"), (s, "doigt")], [(c, "hanche"), (v, "ouvre"), (s, "hanche")], k=q, x=760, y=1700, extra=lambda L: (L[0], L[1], L[2] - fr, L[3], L[4] - fr), g=23)
    if t < v - .1:
        for i, a_ in enumerate(coups[3:]): pop(im, HB.texte("TOC", 130, (250, 250, 250), 12), t, a_ - .04, 330 + 210 * i, 420 - 60 * (i % 2), -10 + 9 * i)
    else:
        o = 1 - ss(seg(t, s - .25, s)); pop(im, objet("nb_paquet", 260), t, v, 330, 440, -4 + TOUR(t, 2), max(.01, o)); pop(im, X.tampon("BLOQUÉ", 120, (30, 30, 30)), t, mot(q, "bloqué") - .05, 372, 470, -12, max(.01, o), .25)
        if t > s: pop(im, X.piece(230), t, s, 320, 420, TOUR(t, 6, 3)); pop(im, HB.texte("1 SOU", 150, (250, 250, 250), 13), t, s + .12, 700, 420, -4 + TOUR(t))
    return im
def p_maisons(t):
    """« Il répète la même chose à chaque maison. Et il y a toujours quelqu'un qui attend un paquet. »"""
    c = C["maisons"]; q = "s06a"; o = (T[q] + .25, mot(q, "même") - .1, mot(q, "chaque") - .1); a_ = mot(q, "toujours")
    def gens(i, im, m, z):
        X_, Y_ = PORTE_BAS; zf = z
        if i == 0: epicier(im, m, zf, X_ - 6, Y_ + 34, .60, t, "base", "yeux" if bat(t, c, c + 9, 31) == "yeux" else "surpris" if t < o[0] + 1.2 else "base", 0, 9 * math.sin((t - o[0]) * 7) * seg(t, o[0] + .9, o[0] + 1.2) * (1 - seg(t, o[0] + 2.2, o[0] + 2.6)))
        elif i == 1: humain(im, m, zf, "cliente", X_, Y_ + 30, .60, t, "o" if t < a_ else "base", "yeux" if bat(t, c, c + 9, 32) == "yeux" else "base", 0, 5 * math.sin(t * (7 if t > a_ else 2)))
        else: pose_calque(im, net("nb_passante"), place(*m(X_ - 40, Y_ + 34), .56 * zf, (430, 1150)) @ rot((430, 800), 2.5 * math.sin(t * 2.2)))
    im = trois_portes(t, c - .5, lambda i: ss(seg(t, o[i] - .1, o[i] + .2)), gens)
    for i in range(3):
        if t < a_ - .15 or i != 1: pop(im, X.bulle("PAQUET\nBLOQUÉ !", 62, 1), t, o[i] - .3, 174 + 366 * i, 470, TOUR(t + i, 1.5), 1 - .6 * ss(seg(t, a_ - .3, a_)), op=1 - .7 * ss(seg(t, a_ - .3, a_)))
    if t > a_ - .15: im[:, 348:366] = im[:, 714:732] = 16; f = np.ones((1, W, 1), np.float32); f[:, :348] = f[:, 732:] = 1 - .55 * ss(seg(t, a_ - .15, a_ + .15)); im *= f; pop(im, X.bulle("MON\nPAQUET !", 92, 1), t, a_, 540, 400, -3 + TOUR(t, 2, 5))
    return im
MAIN_C = lambda G, h=0.: tuple(MO.creux(G, (478, 458), MO.CD["donne"][0], h=h)); MAIN_F = lambda G, h=0.: tuple(MO.creux(G, (338, 438), MO.FG["recoit"][0], h=h))
def p_sou(t):
    """« Mon paquet ? Enfin ! Un sou ? Tenez, ce n'est rien ! »"""
    c = C["sou"]; q = "s07a"; te = mot(q, "Tenez"); im, m, z = MAISON(1.08, 560, 960, t, c, C["cle"] - c); feuille(im, m, z, 1)
    GF = filou(im, m, z, t, c, [(c, "bas"), (te - .45, "recoit")], [(c, "hanche"), (te + .60, "salut")], x=868, y=1700, muet="base", g=24)
    GC = cliente(im, m, z, t, c, [(c, "coeur"), (mot(q, "Enfin") - .15, "haut"), (te - .30, "donne")], k=q, x=282, y=1710, amp=1.3); p = X.piece(76); a_, b_ = MAIN_C(GC, 30), MAIN_F(GF, 30)
    if te < t < te + .20: HB.tourne(im, p, *a_, z * r(seg(t, te, te + .20)))
    vole(im, p, t, te + .20, te + .60, a_, b_, 230, z, 2)
    if t > te + .60: HB.tourne(im, p, b_[0], b_[1] - 12 * math.exp(-6 * (t - te - .60)), z)
    if t > te + .5: pop(im, HB.texte("1 SOU", 150, (250, 250, 250), 13), t, te + .6, 600, 380, -4 + TOUR(t))
    return im
def p_cle(t):
    """« Merci ! Il me faut aussi la clé de votre coffre. C'est pour le dossier. »"""
    c = C["cle"]; q = "s07b"; k = mot(q, "clé"); do = mot(q, "dossier"); w = mot(q, "pour") - .22; im, m, z = MAISON(1.45, 708, 880, t, c, w - c, .05) if t < w else MAISON(1.08, 560, 960, t, w, C["quoi"] + .9 - w, .03); feuille(im, m, z, 1)
    GF = filou(im, m, z, t, c, [(c, "recoit"), (mot(q, "faut") - .2, "doigt"), (w - .25, "recoit")], [(c, "salut"), (mot(q, "faut") - .2, "hanche"), (mot(q, "coffre") + .1, "ouvre")], k=q, x=868, y=1700, g=25)
    GC = cliente(im, m, z, t, c, [(c, "donne"), (c + .4, "bas"), (do - .35, "donne")], muet=lambda v: "o" if k < v < do else "ferme", x=282, y=1710, amp=.8); g = objet("nb_cle", 170); a_, b_ = MAIN_C(GC, 62), MAIN_F(GF, 62)
    if t < c + .75: HB.tourne(im, X.piece(76), b_[0], b_[1] + 32 * z, z * (1 - ss(seg(t, c + .45, c + .75))))          # le sou file dans sa poche
    if t < w: pop(im, objet("nb_cle", 360), t, k - .1, 215, 400, 18 + TOUR(t, 5)); pop(im, objet("nb_coffre", 280), t, mot(q, "coffre") - .1, 225, 760, TOUR(t, 2))
    if t > do: HB.tourne(im, g, *a_, z * r(seg(t, do, do + .25)) * (t < do + .32), 20)
    vole(im, g, t, do + .32, do + .74, a_, b_, 240, z, 1); HB.tourne(im, g, *b_, z, 20) if t > do + .74 else None
    return im
def p_quoi(t):
    """retour au salon : « Quoi ? Elle lui donne la clé ? »"""
    c = C["quoi"]; return sort(t, c, lambda: HB.film(p_cle(t), t), lambda im, v, z: duo_tele(im, v, z, t, c, [(c, "croise")], [(c, "joue"), (T["s08a"] - .05, "haut"), (mot("s08a", "donne") - .1, "joue")], kM="s08a", muet="o", yeuxM="choc", baseR=2, oreilles_=0))
def p_carte(t):
    """« Et toi, tu allais lui donner le numéro de ta carte. » : la clé devient une carte bancaire"""
    c = C["carte"]; q = "s08b"; im, m, z = salon(t, c, C["quiz"] - c, "renard_large"); ca = mot(q, "numéro") - .1; renard(im, m, z, t, c, [(c, "croise"), (mot(q, "toi") - .3, "moi"), (ca - .15, "paume")], k=q, yeux=lambda v: "camera" if v > T[q] + .3 else "base", g=13)
    u = seg(t, ca, ca + .34); kx = max(.03, abs(math.cos(math.pi * u))); o = objet("nb_cle", 330) if u < .5 else X.carte_bancaire(540); o = cv2.resize(o, (max(2, int(o.shape[1] * kx)), o.shape[0]), interpolation=cv2.INTER_AREA) if 0 < u < 1 else o
    HB.tourne(im, o, 540, 285, r(seg(t, T[q] + .1, T[q] + .5)) * (1 + .12 * math.sin(math.pi * seg(t, ca + .17, ca + .55))), (22 if u < .5 else -5) + TOUR(t, 1.5)); return im
def p_quiz(t): c = C["quiz"]; return quiz(t, c, "s09a", "s10a", "Pourquoi le filou ne demande qu’un sou ?", ("Il est", "vraiment gentil"), ("Pour qu’on ne", "se méfie pas"), [(c, "bas"), (fin_de("s09a"), "joue"), (T["s10a"] + .5, "haut")])
def p_paie(t):
    """« Pour cent francs, on réfléchit. Pour un sou, on paie. »"""
    c = C["paie"]; q = "s10a"; im, m, z = salon(t, c, C["entree2"] - c, "renard_large"); s = mot(q, "Pour", 1) - .1; renard(im, m, z, t, c, [(c, "haut"), (mot(q, "réfléchit") - .3, "moi"), (s, "ouvre")], k=q, g=14)
    d = ss(seg(t, s - .1, s + .2)); pop(im, HB.etiquette("100 F", 150)[0], t, c + .1, 330 - 0 * d, 220 - 40 * d, -4 + TOUR(t, 1.4), 1 - .25 * d, op=1 - .45 * d); pop(im, X.bulle("Hmm…", 84, -1), t, mot(q, "réfléchit") - .05, 800, 200 - 40 * d, TOUR(t, 2), 1 - .25 * d, op=1 - .45 * d)
    pop(im, HB.etiquette("1 SOU", 150)[0], t, s + .1, 350, 460, -4 + TOUR(t, 1.4)); pop(im, X.tampon("PAYÉ !", 130), t, mot(q, "paie") - .05, 800, 460, -9, d=.25); return im
def p_entree2(t):
    c = C["entree2"]; return entre(t, c + .14, NUIT, c - .12, lambda: HB.film(p_garde(t), t), lambda im, v, z: duo_tele(im, v, z, t, c, [(c, "haut"), (c + .02, "tele")], [(c, "joue")], muet="o", baseM=-4))
def nuit(im, m, z, k=.40):
    """la même rue, la nuit : ombre, lanterne allumée"""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); X_, Y_ = m(*LANTERNE); d = np.hypot(xx - X_, (yy - Y_) * .85) / (620 * z); g = np.clip(1 - d, 0, 1) ** 1.6; im *= (k + (1.10 - k) * g)[..., None]; cv2.circle(im, (int(X_), int(Y_)), int(30 * z), (252, 252, 252), -1, cv2.LINE_AA)
def p_garde(t):
    """« Le lendemain, on frappe encore. C'est le même filou… avec une autre casquette. »"""
    c = C["garde"]; q = "s11a"; me = mot(q, "même") - .1; au = mot(q, "autre"); a_ = mot(q, "encore") + .14; s = ss(seg(t, me - .1, me + .55)); im, m, z = MAISON(1.10 + .42 * s, 560 + 130 * s, 940 - 170 * s, t, NUIT, 5.); nuit(im, m, z); fr = sum(16 * math.exp(-((t - x) / .055) ** 2) for x in (a_, a_ + .2, a_ + .4))
    G = filou(im, m, z, t, c, [(c, "bas"), (a_ - .45, "toc"), (me + .1, "ouvre")], [(c, "bas"), (a_ - .3, "hanche"), (au - .35, "salut")], chapeau="garde" if t > au + .02 else None, x=760, y=1700, extra=lambda L: (L[0], L[1], L[2] - fr, L[3], L[4] - fr), base=1, g=26, muet="base"); im_ = im
    if t < au + .02: k_, (cx, cy) = CHAP("garde"); v = ss(seg(t, au - .38, au + .02)); p = (G @ np.array([cx, cy, 1.]))[:2]; HB.tourne(im, k_, p[0], p[1] - 900 * (1 - v), z * .96, -20 * (1 - v)) if v > 0 else None
    if t < mot(q, "filou") - .02: [pop(im, HB.texte("TOC", 130, (250, 250, 250), 12), t, a_ + .2 * i - .04, 330 + 210 * i, 420 - 60 * (i % 2), -10 + 9 * i) for i in range(3)]
    if t > au: pop(im, HB.texte("GARDE ?", 170, (250, 250, 250), 13), t, au + .2, 540, 300, -4 + TOUR(t))
    return im
def p_alarme(t):
    """« Garde du village ! On a volé votre clé ! Vite, confiez-moi vos économies ! »"""
    c = C["alarme"]; q = "s12a"; vo = mot(q, "volé"); vi = mot(q, "Vite"); ec = mot(q, "économies"); im, m, z = MAISON(1.10, 560, 960, t, c, C["logo"] - c); feuille(im, m, z, 1); nuit(im, m, z, .5)
    GF = filou(im, m, z, t, c, [(c, "bas"), (T[q] + .55, "haut"), (vi - .1, "ouvre"), (ec - .2, "recoit")], [(c, "salut"), (vo - .2, "ouvre"), (ec - .2, "ouvre")], k=q, chapeau="garde", x=868, y=1700, amp=1.3, g=27)
    GC = cliente(im, m, z, t, c, [(c, "bas"), (vo + .1, "coeur"), (ec - .35, "donne")], muet=lambda v: "ferme" if v < vo else "o", x=282, y=1710, base=-2 if t > vo else 0)
    if t < vi: pop(im, HB.texte("VOLÉE !", 180, (250, 250, 250), 14), t, vo - .02, 540, 370, -5 + TOUR(t, 2, 14)) if t > vo else None
    k = objet("nb_coffre", 190); a_, b_ = MAIN_C(GC, 70), MAIN_F(GF, 70)
    if t > ec - .15: u = ss(seg(t, ec + .35, ec + .8)); HB.tourne(im, k, a_[0] + (b_[0] - a_[0]) * u, a_[1] + (b_[1] - a_[1]) * u - 60 * math.sin(math.pi * u), z * r(seg(t, ec - .15, ec + .25)), TOUR(t, 2, 9))
    return im

# --------------------------------------------------------------- aujourd'hui
def ecran_tel(im, x, y, k, deg, contenu, l=300):
    t_, b = X.telephone(l, nb=True); HB.tourne(im, t_, x, y, k, deg)
    if k > .5 and contenu: contenu(x, y - 0, k)
def p_logo(t):
    """« Aujourd'hui, la casquette, c'est le logo du transporteur. Et la porte, c'est ton téléphone. »"""
    c = C["logo"]; q = "s13a"; im = rayons(t, 16, 224, 178); m = lambda x, y: (x, y); a_, b_, p, tl = mot(q, "casquette"), mot(q, "logo"), mot(q, "porte"), mot(q, "téléphone")
    filou(im, m, 1., t, c, [(c, "ouvre"), (a_ - .3, "haut"), (p - .3, "ouvre"), (tl - .3, "haut")], [(c, "ouvre"), (b_ - .3, "haut"), (p - .2, "ouvre"), (tl - .1, "haut")], x=540, y=2140, e=1.0, g=28)
    s = X.contour(CHAP("facteur")[0], 8); pop(im, s, t, a_ - .1, 270, 260, -6 + TOUR(t, 2), 1.15); pop(im, HB.fleche(120, 100), t, b_ - .25, 540, 260); pop(im, _logo(250), t, b_ - .05, 815, 260, TOUR(t, 3))
    pop(im, _porte(360), t, p - .1, 270, 640, TOUR(t, 1.2)); pop(im, HB.fleche(120, 100), t, tl - .3, 540, 640); e = r(seg(t, tl - .05, tl + .35)); HB.tourne(im, X.telephone(180, nb=True)[0], 815, 640, e, 4 + TOUR(t, 1.5) + (3 * math.sin(t * 70) if t < tl + .6 else 0)); HB.tourne(im, _logo(110), 815, 640, e, 4 + TOUR(t, 1.5)); return im
@functools.lru_cache(4)
def _logo(l):
    im, d, k = HB.toile(l + 16, l + 16); d.rounded_rectangle([8 * k, 8 * k, (8 + l) * k, (8 + l) * k], l * .24 * k, fill=(92, 92, 92, 255), outline=X.I, width=int(l * .035 * k)); x, y, c = 8 + l / 2, 8 + l / 2, l * .28; P = lambda q: [(a_ * k, b_ * k) for a_, b_ in q]
    d.polygon(P(((x - c, y - c * .5), (x, y - c), (x + c, y - c * .5), (x + c, y + c * .6), (x, y + c * 1.1), (x - c, y + c * .6))), fill=(248, 248, 248, 255)); d.line(P(((x - c, y - c * .5), (x, y), (x + c, y - c * .5))), fill=X.I, width=int(l * .03 * k)); d.line(P(((x, y), (x, y + c * 1.1))), fill=X.I, width=int(l * .03 * k)); d.line(P(((x - c, y - c * .5), (x, y - c), (x + c, y - c * .5), (x + c, y + c * .6), (x, y + c * 1.1), (x - c, y + c * .6), (x - c, y - c * .5))), fill=X.I, width=int(l * .03 * k), joint="curve"); return HB.fini(im)
@functools.lru_cache(4)
def _porte(h):
    b, q = decor_nb("nb_decor_maison"); x0, y0, x1, y1 = (int(v * 2) for v in PORTE); p = b[y0:y1, x0:x1]; p = cv2.resize(p, (int(p.shape[1] * h / p.shape[0]), h), interpolation=cv2.INTER_AREA); return X.contour(cv2.copyMakeBorder(np.dstack([p, np.full(p.shape[:2], 255., np.float32)]), 7, 7, 7, 7, cv2.BORDER_CONSTANT, value=(18, 18, 18, 255)), 7)
GRILLE = [(x, y, k) for y, n, k in ((150, 6, .60), (370, 5, .72), (620, 4, .88), (900, 3, 1.05)) for x in np.linspace(1080 / n / 2, 1080 - 1080 / n / 2, n)]
def p_milliers(t):
    """« Le message part à des milliers de gens. Et beaucoup attendent vraiment un colis. »"""
    c = C["milliers"]; q = "s13b"; im = rayons(t, 16, 214, 168); m = lambda x, y: (x, y); a_, at = mot(q, "part") - .15, mot(q, "beaucoup") - .1
    ph = X.telephone(150, nb=True)[0]; lg = _logo(84)
    for i, (x, y, k) in enumerate(GRILLE):
        d = a_ + .06 * i + .1; u = seg(t, d, d + .42); v = ss(u); att = i in (2, 7, 9, 12, 16)
        if u <= 0: continue
        px, py = 540 + (x - 540) * v, 1350 + (y - 1350) * v - 120 * math.sin(math.pi * v); g = ss(seg(t, at + .1 * (i % 5), at + .1 * (i % 5) + .2)); ko = k * (.3 + .7 * v) * (1 + .16 * g * att); op = 1 - .55 * g * (not att); HB.tourne(im, ph, px, py, ko, (i % 3 - 1) * 5 + 360 * (1 - v) + (4 * math.sin(t * 60) * (u >= 1 and t < d + .9)), op); HB.tourne(im, lg, px, py, ko, (i % 3 - 1) * 5, op * (u >= 1))
        if att and t > at: pop(im, X.bulle("Mon colis !", 50, (-1 if x > 540 else 1)), t, at + .1 * (i % 5) + .1, min(910, max(170, x + 10)), y - 118 * k, TOUR(t + i, 2))
    filou(im, m, 1., t, c, [(c, "bas"), (a_ - .2, "haut"), (a_ + .5, "ouvre"), (a_ + 1., "haut"), (a_ + 1.5, "ouvre")], [(c, "bas"), (a_ + .05, "haut"), (a_ + .75, "ouvre"), (a_ + 1.25, "haut"), (at, "hanche")], x=540, y=2230, e=1.0, g=29)
    if t < at: n = int(9999 * seg(t, a_ + .4, at - .2) ** 1.5); HB.tourne(im, HB.texte("× " + f"{n:,}".replace(",", " "), 170, (250, 250, 250), 14), 540, 1690, r(seg(t, a_ + .4, a_ + .8)), -3)
    return im
@functools.lru_cache(4)
def arrondi(l, h, r_):
    m = Image.new("L", (l * 2, h * 2), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 2 * l - 1, 2 * h - 1], r_ * 2, fill=255); return np.asarray(m.resize((l, h), Image.LANCZOS)).astype(np.float32) / 255
def p_conseil(t):
    """« Une fois ta carte volée, un faux conseiller de la banque peut t'appeler… pour prendre le reste. »"""
    c = C["conseil"]; q = "s14a"; im = rayons(t, 16, 216, 170); f = mot(q, "faux") - .15; ap = mot(q, "appeler"); re_ = mot(q, "prendre") - .1; vo = mot(q, "volée"); m = lambda x, y: (x, y)
    s = ss(seg(t, f - .15, f + .15)); k0 = r(seg(t, c + .05, c + .45)); HB.tourne(im, X.carte_bancaire(620, True), 540 - 900 * s, 560, k0, -6 + TOUR(t, 2)); pop(im, X.tampon("VOLÉE", 150, (30, 30, 30)), t, vo - .05, 560, 580, -14, d=.25) if s < .1 else None
    if s > 0:
        l = 640; ph, b = X.telephone(l, nb=True); e = r(seg(t, f, f + .45)); tr = 5 * math.sin(t * 62) * (f + .3 < t < ap + .1); x, y = 540 + tr, 830; HB.tourne(im, ph, x, y, e)
        if e > .75:
            v = rayons(t, 10, 236, 208); filou(v, m, 1., t, c, [(c, "bas"), (ap - .4, "ouvre"), (re_, "tend")], [(c, "bas"), (ap - .2, "ouvre"), (re_, "ouvre")], chapeau="conseiller", x=540, y=2130, e=1.28, g=30)
            hx, hy = (b[2] - b[0]) // 2, (b[3] - b[1]) // 2; g_ = arrondi(2 * hx, 2 * hy, int(l * .105)); HB.tourne(im, np.dstack([v[830 - hy:830 + hy, 540 - hx:540 + hx] * g_[..., None], g_ * 255]).astype(np.float32), x, y, e)
            HB.tourne(im, HB.carte(470, 118, (("« LA BANQUE »", 74, HB.ENCRE, 57),), (248, 248, 248), 6, 40), 540, 370, r(seg(t, f + .25, f + .6)), 0)
        for i in range(9):
            d = re_ + .10 * i; u = seg(t, d, d + .62)
            if 0 < u < 1: sg = 1 if i % 2 else -1; p0 = (540 + sg * (470 + 20 * (i % 3)), 1500 - 60 * (i % 4)); HB.tourne(im, X.piece(96), p0[0] + (540 - p0[0]) * ss(u), p0[1] + (1230 - p0[1]) * ss(u) - 220 * math.sin(math.pi * u), 1 - .5 * u, 400 * u * sg)
    return im

# --------------------------------------------------------------- salon : que faire ?
def p_sortie2(t):
    c = C["sortie2"]; return sort(t, c, lambda: HB.film(p_conseil(t), t), lambda im, v, z: duo_tele(im, v, z, t, c, [(c, "croise")], [(c, "joue"), (mot("s15a", "ne") - .1, "montre")], kM="s15a", muet="o", yeuxM="base", baseR=1))
def p_compris(t):
    c = C["compris"]; q = "s15a"; im, m, z = salon(t, c, C["appat"] - c, "mouton"); ca = mot(q, "carte") - .15; mouton(im, m, z, t, c, [(c, "ouvre"), (c + .1, "un"), (ca, "haut")], [(c, "tel_bas"), (ca, "tel")], k=q, muet="o", yeux=lambda v: "choc" if v > ca else "base", amp=1.3, g=15, oreilles_=6)
    pop(im, X.carte_bancaire(560), t, ca, 540, 265, -5 + TOUR(t, 2, 6)); return im
def p_appat(t):
    c = C["appat"]; q = "s15b"; im, m, z = salon(t, c, C["attends"] - c, "renard_large"); a_ = mot(q, "petit") - .1; ap = mot(q, "appât"); renard(im, m, z, t, c, [(c, "croise"), (T[q] + .02, "haut"), (a_, "moi"), (ap - .3, "paume")], k=q, g=16)
    y = -760 * (1 - ss(seg(t, a_ - .15, a_ + .35))) - 40 + 9 * math.sin(t * 2.4); de = TOUR(t, 4, 2.2); h = X.hamecon(400); x = 330; Q = math.radians(de); tr = lambda u, v: (x + u * math.cos(Q) - v * math.sin(Q), y + u * math.sin(Q) + v * math.cos(Q)); e_ = HB.etiquette("1,99 €", 150)[0]; b_ = tr(-52, 345)   # l'étiquette pend au creux de l'hameçon
    HB.tourne(im, e_, b_[0], b_[1], 1, de * 2 + 7, ancre=(150 * .42 * .72 + 10, e_.shape[0] / 2)); HB.tourne(im, h, x, y, 1, de, ancre=(h.shape[1] * .62, 0))
    pop(im, HB.texte("L’APPÂT", 150), t, ap - .05, 800, 125, 4 + TOUR(t)); return im
def p_attends(t):
    c = C["attends"]; q = "s16a"; im, m, z = salon(t, c, C["site"] - c, "mouton_serre"); mouton(im, m, z, t, c, [(c, "bas"), (T[q] + .05, "ouvre"), (mot(q, "colis") - .2, "joue")], [(c, "tel_bas"), (mot(q, "colis") - .2, "tel")], k=q, muet="ferme", g=17, base=2)
    pop(im, X.bulle("?", 150, -1), t, mot(q, "colis") + .1, 850, 300, 6 + TOUR(t, 3)); return im
@functools.lru_cache(8)
def etape(n, txt, sorte):
    """ligne de la marche à suivre ; sorte : non (rouge) ou oui (vert)"""
    c = (206, 44, 40) if sorte == "non" else (46, 125, 80); l = 960; im, d, k = HB.toile(l + 20, 150); d.rounded_rectangle([10 * k, 10 * k, (l + 10) * k, 136 * k], 34 * k, fill=HB.CREME + (255,), outline=X.I, width=6 * k); d.ellipse([28 * k, 26 * k, 122 * k, 120 * k], fill=c + (255,), outline=X.I, width=5 * k); q = lambda *P: [(x * k, y * k) for x, y in P]
    if sorte == "non": d.line(q((56, 54), (94, 92)), fill=(255, 255, 255, 255), width=13 * k); d.line(q((94, 54), (56, 92)), fill=(255, 255, 255, 255), width=13 * k)
    else: d.line(q((52, 74), (69, 92), (99, 54)), fill=(255, 255, 255, 255), width=13 * k, joint="curve")
    d.text((152 * k, 71 * k), txt, font=HB.police(HB.OSW, 60 * k), fill=X.I, anchor="lm"); return HB.fini(im)
def p_site(t):
    """la marche à suivre, une ligne à la fois"""
    c = C["site"]; q, q2 = "s16b", "s17a"; im, m, z = salon(t, c, C["deja"] - c, "renard_large", .05); im[:760] *= (1 - .38 * np.clip((760 - np.arange(760)) / 330, 0, 1))[:, None, None]; k = q if t < fin_de(q) + .1 else q2
    renard(im, m, z, t, c, [(c, "croise"), (T[q] + .02, "haut"), (mot(q, "Va") - .15, "ouvre"), (mot(q, "tape") - .15, "doigt"), (T[q2] - .05, "haut"), (mot(q2, "gratuit") - .25, "paume")], k=k, g=18, fin=C["deja"])
    for i, (tx, s, d) in enumerate((("Ne pas toucher au lien", "non", mot(q, "lien") - .3), ("Aller soi-même sur le vrai site", "oui", mot(q, "site") - .3), ("Taper son numéro de suivi", "oui", mot(q, "tape") - .05), ("Transférer le SMS au 33700", "oui", mot(q2, "33") - .15))): pop(im, etape(i, tx, s), t, d, 540, 140 + 146 * i, 0, 1, .36)
    return im
def p_deja(t):
    c = C["deja"]; q = "s17b"; im, m, z = salon(t, c, C["banque"] - c, "mouton_serre"); mouton(im, m, z, t, c, [(c, "bas"), (T[q] + .02, "haut"), (mot(q, "carte") - .3, "joue")], [(c, "tel"), (T[q] + .3, "tel_bas")], k=q, muet="o", yeux=lambda v: "choc" if v > mot(q, "donné") else "base", g=19, oreilles_=9)
    e = cles(t, (c, 0), (c + .3, 0), (c + .6, 1)); HB.tourne(im, X.carte_bancaire(420), 850 + 0 * e, 300, e, 8 + TOUR(t, 3, 7)); return im
def p_banque(t):
    c = C["banque"]; q = "s17c"; im, m, z = salon(t, c, C["toi"] - c, "renard_large"); o = mot(q, "opposition") - .05; renard(im, m, z, t, c, [(c, "croise"), (T[q] + .0, "haut"), (mot(q, "suite") - .1, "moi"), (o - .2, "ouvre")], k=q, g=20)
    HB.tourne(im, X.carte_bancaire(620), 540, 300, r(seg(t, c + .1, c + .5)), -5 + TOUR(t, 1.5)); pop(im, X.tampon("OPPOSITION", 124), t, o, 545, 310, -11, d=.22); return im

# --------------------------------------------------------------- montage
PORTE, LANTERNE, PORTE_BAS = (104, 450, 331, 1074), (269, 437), (283, 1401)      # porte : points du dessin ; lanterne et seuil : points de la scène
PLAN2 = mot("s02b", "Allons") - .12 + 2.05; NUIT = fin_de("s10a") + .10 + 1.05
prepare([("colis", 0., p_colis), ("crois", T["s01b"] - .14, p_crois), ("ecrit", T["s02a"] - .16, p_ecrit), ("piege", T["s02b"] - .14, p_piege), ("allons", mot("s02b", "Allons") - .12, p_allons), ("chapeau", PLAN2, p_chapeau), ("portes", T["s04a"] - .18, p_portes), ("toc", T["s05a"] - .95, p_toc),
         ("maisons", T["s06a"] - .18, p_maisons), ("sou", T["s07a"] - .22, p_sou), ("cle", T["s07b"] - .16, p_cle), ("quoi", T["s08a"] - .60, p_quoi), ("carte", T["s08b"] - .14, p_carte), ("quiz", T["s09a"] - .30, p_quiz), ("paie", mot("s10a", "Pour") - .10, p_paie), ("entree2", fin_de("s10a") + .10, p_entree2),
         ("garde", NUIT, p_garde), ("alarme", T["s12a"] - .22, p_alarme), ("logo", T["s13a"] - .25, p_logo), ("milliers", T["s13b"] - .20, p_milliers), ("conseil", T["s14a"] - .20, p_conseil), ("sortie2", T["s15a"] - .62, p_sortie2), ("compris", mot("s15a", "ils", 1) - .10, p_compris), ("appat", T["s15b"] - .14, p_appat),
         ("attends", T["s16a"] - .16, p_attends), ("site", T["s16b"] - .14, p_site), ("deja", T["s17b"] - .16, p_deja), ("banque", T["s17c"] - .14, p_banque), ("toi", T["s18a"] - .20, lambda t: commentaire(t, C["toi"], "s18a")), ("fin", T["fin"] - .30, MO.fin)],
        {"chapeau", "portes", "toc", "maisons", "sou", "cle", "garde", "alarme", "logo", "milliers", "conseil"})
def bruits():
    """(nom, instant, volume) ; une seule cloche, sur la bonne réponse"""
    t, M = C, mot; F = [("vibre", .02, .55), ("swish", t["crois"], .16), ("swish", t["ecrit"], .16), ("pop", M("s02a", "message") - .5, .5), ("swish", t["piege"], .16), ("boing", M("s02b", "piège") - .1, .28), ("tele", t["allons"] + .15, .5), ("souffle", t["allons"] + .9, .42)]
    F += [("swish", M("s03a", "achète") - .5, .22), ("pop", M("s03a", "casquette") + .1, .6), ("boing", M("s04a", "aucun") - .05, .26)] + [("porte", M("s04a", "ouvrent") - .30 + .2 * i, .13 if i < 2 else .2) for i in range(3)]
    F += [("toc", T["s05a"] - .66, .9), ("pop", M("s05a", "Votre"), .45), ("piece", M("s05a", "sou") - .25, .5)] + [("porte", x - .1, .32) for x in (T["s06a"] + .25, M("s06a", "même") - .1, M("s06a", "chaque") - .1)] + [("pop", M("s06a", "toujours"), .55)]
    F += [("piece", M("s07a", "Tenez") + .5, .7), ("pop", M("s07b", "clé") - .08, .5), ("pop", M("s07b", "coffre") - .08, .4), ("swish", M("s07b", "dossier") + .3, .22), ("souffle", t["quoi"] + .05, .42), ("swish", t["carte"], .16), ("swish", M("s08b", "numéro") - .1, .24)]
    F += [("swish", t["quiz"], .16), ("ding", T["s10a"] + .10, .42), ("boing", M("s10a", "réfléchit"), .2), ("piece", M("s10a", "paie") - .05, .55), ("tele", t["entree2"] + .02, .4), ("souffle", t["entree2"] + .3, .42)]
    F += [("toc", M("s11a", "encore") + .10, .5), ("pop", M("s11a", "autre") + .02, .6), ("pop", M("s12a", "volé") - .02, .5), ("swish", M("s12a", "économies") + .3, .22), ("pop", M("s13a", "logo") - .05, .45), ("porte", M("s13a", "porte") - .1, .35), ("vibre", M("s13a", "téléphone") - .05, .5)]
    F += [("swish", M("s13b", "part") - .1, .3), ("vibre", M("s13b", "gens") + .12, .36), ("pop", M("s13b", "beaucoup"), .45), ("pop", M("s14a", "volée") - .05, .5), ("vibre", M("s14a", "faux") + .1, .32), ("piece", M("s14a", "prendre"), .26), ("piece", M("s14a", "reste") + .45, .4)]
    F += [("souffle", t["sortie2"] + .05, .42), ("pop", M("s15a", "carte") - .12, .5), ("swish", t["appat"], .16), ("boing", M("s15b", "appât") + .34, .22), ("swish", t["attends"], .16), ("swish", t["site"], .16), ("pop", M("s16b", "lien") - .3, .42), ("pop", M("s16b", "site") - .3, .42), ("pop", M("s16b", "tape") - .05, .42), ("pop", M("s17a", "33") - .15, .42)]
    return F + [("swish", t["deja"], .16), ("swish", t["banque"], .16), ("pop", M("s17c", "opposition") - .02, .6), ("swish", t["toi"], .16), ("pop", t["toi"] + .25, .4), ("tele", t["fin"] + .3, .35)]
def couverture():
    """le mouton choqué, son téléphone, et le message en grand"""
    c = C["colis"]; t = mot("s01a", "bloqué") + .15; im, m, z = salon(t, c, 4., "mouton", 0); mouton(im, m, z, t, -3., [(-3., "ouvre")], [(-3., "tel_haut")], k="s01a", muet="o", yeux="choc", amp=1.2); g = np.linspace(0, 1, H)[:, None, None]; im *= 1 - .5 * np.clip((.30 - g) / .30, 0, 1)
    HB.tourne(im, X.sms(), 540, 270, 1.04, -3); HB.tourne(im, HB.texte("NE PAIE PAS !", 178, HB.JAUNE, 17), 540, 1475, 1, -3); HB.tourne(im, HB.carte(420, 92, (("ÉPISODE 34", 62, (255, 255, 255), 45),), HB.ROUGE), 540, 1690, 1); return im
if __name__ == "__main__":
    if ARGS[:1] == ["--images"]: planche([float(x) for x in ARGS[1].split(",")], ARGS[2], int(ARGS[3]) if len(ARGS) > 3 else 6, float(ARGS[4]) if len(ARGS) > 4 else .3)
