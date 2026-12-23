"""Épisode 15 : plans en noir et blanc (la fable, vue à la télé)."""
from ep99_base import *
from fable import *
GRIS = dict(fond=(240, 240, 240), encre=(20, 20, 20))
def prix_nb(txt, taille): return HB.etiquette(txt, taille, **GRIS)[0]
def vue_nb(D, z, cx, cy, t, c, d, zoom=.03): z *= 1 + zoom * (t - c) / d; im, m = cadre_nb(D, z, cx, cy); return im, m, z
def dit_h(k, t, fin=9): return dit("humain", k, t) if t < T[k] + fin else "base"
def p_vendeur(t):
    c = C["vendeur"]; s = lambda x: T["s03a"] + x; im, m, z = vue_nb(decor_nb("nb_decor_dupont", "CHEZ\nDUPONT", ENS_DUPONT, 230), 1.06, 560, 935, t, c, 3.)
    HB.tourne(im, prix_nb("0,99 F", 150), 292, 770, HB.ressort(seg(t, s(.02), s(.42))), -6 + 1.4 * math.sin(t * 4))
    L = canal(t, [(c, (150, 118, 205, 101, 203)), (s(-.05), (147, 118, 200, 101, 198)), (s(.03), (128, 118, 168, 101, 172)), (s(.20), (172, 118, 228, 106, 232)), (s(.34), (161, 118, 212, 104, 214)), (s(.62), (170, 118, 224, 106, 227)), (s(.84), (162, 118, 214, 104, 216)), (s(1.12), (168, 118, 221, 105, 224)), (s(1.36), (163, 118, 215, 104, 217)), (s(1.50), (138, 118, 180, 100, 184)), (s(1.72), (152, 118, 214, 101, 214)), (s(2.0), (147, 118, 204, 101, 202)), (s(2.24), (153, 118, 216, 101, 217)), (s(2.7), (149, 118, 207, 101, 206))])
    Rb = canal(t, [(c, (55, 118, -20, 101, -18)), (s(.1), (80, 118, 60, 101, 58)), (s(.3), (64, 118, 140, 96, 146)), (s(.6), (67, 118, 146, 96, 152)), (s(1.36), (64, 118, 141, 96, 147)), (s(1.5), (70, 118, 90, 98, 88)), (s(1.72), (46, 118, -34, 101, -36)), (s(2.0), (51, 118, -24, 101, -22)), (s(2.24), (45, 118, -36, 101, -38)), (s(2.7), (50, 118, -27, 101, -26))])
    f = lambda v: cles(v, (c, 0), (s(0), 2), (s(.2), -5), (s(.5), 1), (s(.85), -4), (s(1.2), 2), (s(1.5), 4), (s(1.75), -3), (s(2.05), 3), (s(2.3), -4), (s(2.7), 0)) + 1.2 * fort("s03a", v); p = s(.06) < t < s(1.48)
    humain(im, m, z, "vendeur", 742, 1716, 1.0, t, dit_h("s03a", t), "yeux" if paupiere(t, c + .08, s(1.46)) == "yeux" else "base", cles(t, (c, 0), (s(.2), -1.3), (s(1.4), -.7), (s(1.7), .8), (s(2.6), 0)), f(t), ((338, 438), L, "doigt" if p else "paume", p), ((532, 440), Rb, "paume", True)); return im
def marche(im, m, z, w, x0, y, k, t, t0, per_): x = x0 + w.pas * k * (t - t0) / per_; X, Y = m(x, y); w.dessine(im, place(X, Y, k * z, (400, w.sol)), (t - t0) / per_) if -500 < X < W + 500 else None
def p_epicier(t):
    c = C["epicier"]; s = lambda x: T["s03b"] + x; im, m, z = vue_nb(decor_nb("nb_decor_martin", "CHEZ\nMARTIN", ENS_MARTIN, 230), 1.05, 545, 955, t, c, 4.6)
    HB.tourne(im, prix_nb("1 F", 150), 800, 640, HB.ressort(seg(t, s(1.66), s(2.06))), 5 + 1.2 * math.sin(t * 3))
    f = lambda v: cles(v, (c, -3), (c + 1.0, -1), (c + 1.7, 5), (c + 2.2, -2), (c + 2.9, 4), (c + 3.4, 5), (c + 3.9, 9), (c + 4.6, 8)); humain(im, m, z, "epicier", 330, 1530, .80, t, "base", "yeux" if paupiere(t, c + .9, c + 2.3, c + 3.55) == "yeux" else "base", cles(t, (c, 0), (c + 1.8, .5), (c + 3.6, .3), (c + 4.1, 1.1)), f(t))
    marche(im, m, z, passante(), 60, 1760, .92, t, c, .84); marche(im, m, z, passant(), -330, 1790, .98, t, c + .55, .92); return im
VOL = ((1.52, 1.93), (1.74, 2.13), (1.95, 2.33))                         # départ et arrivée de chaque boîte
def p_cliente(t):
    c = C["cliente"]; s = lambda x: T["s04a"] + x; im, m, z = vue_nb(decor_nb("nb_decor_dupont", "CHEZ\nDUPONT", ENS_DUPONT, 230), 1.05, 550, 975, t, c, 2.8)
    f = lambda v: cles(v, (c, 0), (s(.1), 2), (s(.5), -4), (s(.8), 3), (s(1.2), 0), (s(1.5), -3), (s(1.9), 4), (s(2.4), 5)) ; coup = lambda i: [(s(VOL[i][0] - .14), (118, 118, 150, 101, 152)), (s(VOL[i][0] + .03), (165, 118, 222, 101, 226))]
    humain(im, m, z, "vendeur", 838, 1690, .96, t, "base", "yeux" if paupiere(t, s(.75)) == "yeux" else "base", cles(t, (c, 0), (s(1.4), .8), (s(1.6), -1), (s(2.4), 0)), f(t), ((338, 438), canal(t, [(c, (110, 118, 160, 101, 160)), (s(1.1), (112, 118, 163, 101, 163)), *coup(0), *coup(1), *coup(2), (s(2.5), (150, 118, 200, 101, 200))]), "paume", False), ((532, 440), canal(t, [(c, (62, 118, 140, 96, 146)), (s(1.3), (65, 118, 146, 96, 152)), (s(1.7), (50, 118, -26, 101, -24)), (s(2.1), (46, 118, -34, 101, -34)), (s(2.5), (50, 118, -26, 101, -25))]), "paume", True))
    g = lambda v: cles(v, (c, 0), (s(0), 1), (s(.2), -4), (s(.55), 2), (s(.85), -3), (s(1.3), 2), (s(1.55), -2), (s(1.95), 5), (s(2.2), 2), (s(2.5), 4)) + fort("s04a", v)
    Rb = canal(t, [(c, (58, 110, 60, 100, 62)), (s(-.02), (58, 110, 58, 100, 60)), (s(.22), (14, 110, -68, 100, -66)), (s(.42), (20, 110, -52, 100, -48)), (s(.62), (13, 110, -70, 100, -70)), (s(.86), (20, 110, -54, 100, -50)), (s(1.28), (16, 110, -62, 100, -60)), (s(1.46), (24, 110, -44, 100, -40)), (s(1.74), (8, 110, -82, 100, -84)), (s(1.98), (18, 110, -56, 100, -54)), (s(2.2), (10, 110, -74, 100, -74)), (s(2.5), (15, 110, -64, 100, -62))])
    xc, yc, kc = 392, 1745, .98; X, Y = m(xc, yc); ar = ((172, 672), (252, 690), (334, 716))
    def boites(im, G):
        for i in (0, 2, 1):
            u = (t - s(VOL[i][0])) / (VOL[i][1] - VOL[i][0]); x1, y1 = ar[i]
            if u < 0: continue
            v = min(1, u); x = 660 + (x1 - 660) * v; y = 600 + (y1 - 600) * v - 4 * 165 * v * (1 - v); q = 360 * (1 - v) * (1.2 if i % 2 else -1) + (-7, 4, 9)[i]
            rb = max(0, math.sin(math.pi * min(1, (t - s(VOL[i][1])) / .16))) * 16 if u >= 1 else 0; P = G @ np.array([x, y - rb, 1.]); HB.tourne(im, boite(i), P[0], P[1], kc * z, q)
        pose_calque(im, panier(), G)
    humain(im, m, z, "cliente", xc, yc, kc, t, dit_h("s04a", t), "yeux" if paupiere(t, c + .1, s(1.30)) == "yeux" else "base", cles(t, (c, 0), (s(.2), .9), (s(.8), -.4), (s(1.6), .3), (s(2), -.8), (s(2.5), 0)), g(t), None, ((478, 458), Rb, "doigt", False), devant=boites)
    n = sum(t >= s(v[1]) for v in VOL)
    if n: HB.tourne(im, HB.texte(f"×{n}", 210, (250, 250, 250), 14), 575, 500, .6 + .4 * HB.ressort(seg(t, s(VOL[n - 1][1]), s(VOL[n - 1][1]) + .3)) if n < 3 else 1.12 * HB.ressort(max(.25, seg(t, s(VOL[2][1]), s(VOL[2][1]) + .3))), -7)
    return im

# --------------------------------------------------------------- le cerveau
@functools.lru_cache(None)
def cerveau(sorte=""):
    b = lire(f"{B1}/nb_cerveau.png").copy(); f = f"{B1}/nb_cerveau_corps{sorte}.png"
    if os.path.exists(f): b[:832] = accorde(b[:832], lire(f)); b[832:960, 575:] = 255      # reste de l'ancien gant
    else: print("manque", f)
    return net_im(b)
def p_cerveau(t):
    c = C["cerveau"]; s = lambda x: T["s06b"] + x; im = rayons(t); z = 1 + .03 * (t - c) / 4.4; m = lambda x, y: ((x - 540) * z + 540, (y - 960) * z + 960); ca = s(2.26); ok = s(2.62)
    # le prix : « ,99 » se décroche et tombe, il ne reste que 9 €
    ty = 215; k0 = HB.ressort(seg(t, c, c + .4)); e, px, my = HB.etiquette("9,99 €", ty, fond=GRIS["fond"], encre=GRIS["fond"]); ox = 540 - e.shape[1] / 2; HB.tourne(im, e, 540, 440, k0)
    gl = lambda txt, x, y, q=0., k=1., op=1.: HB.tourne(im, HB.texte(txt, ty, (20, 20, 20), 0), 540 + (x - 540) * k0, 440 + (y - 440) * k0, k * k0, q, op)
    u = max(0., t - ca); xm = ox + (px[1] + px[4]) / 2; xe = ox + px[5]; tre = 5 * math.sin(t * 60) * seg(t, s(2.02), ca) * (t < ca); gl(",99", xm + tre + 130 * u, my + 440 - e.shape[0] / 2 - 380 * u + 2600 * u * u, 150 * u) if u < 1.1 else None
    v = ss(seg(t, ca + .20, ca + .44)); x9 = xe * (1 - v) + (ox + px[1] + 70) * v; g = ss(seg(t, s(2.66), s(2.90))); yp = my + 440 - e.shape[0] / 2; kg = 1 + .28 * g; dx = 168 * g; gl("9", ox + (px[0] + px[1]) / 2 + dx, yp, 0, kg); gl("€", x9 + ty * .24 + dx + 26 * g, yp, 0, kg)
    f = lambda v: cles(v, (c, -2), (s(.3), 2), (s(.9), -2), (s(1.5), 2), (s(1.9), -3), (s(2.3), 2), (s(2.7), -3), (s(3.0), 3), (s(3.45), -3), (s(3.75), 3), (s(4.1), 0)); Y0 = 1690; X, Y = m(560, Y0); G = place(X, Y, .92 * z, (415, 1150)) @ rot((415, 1140), f(t) * .5)
    L = canal(t, [(c, (150, 120, 232, 110, 236)), (s(1.8), (150, 120, 232, 110, 236)), (s(2.2), (160, 120, 262, 110, 268)), (s(2.6), (152, 120, 240, 110, 246)), (s(3.4), (150, 120, 236, 110, 240)), (s(3.6), (166, 120, 268, 110, 275)), (s(3.8), (150, 120, 250, 110, 252)), (s(4), (162, 120, 268, 110, 274))])
    Rb = canal(t, [(c, (30, 118, -50, 100, -52)), (s(.8), (34, 118, -44, 100, -45)), (s(1.6), (30, 118, -52, 100, -54)), (s(2.2), (-6, 112, -118, 112, -120)), (s(2.7), (-4, 112, -114, 112, -116)), (s(3.3), (-6, 112, -117, 112, -119)), (s(3.6), (24, 118, -40, 100, -42)), (s(4), (28, 118, -46, 100, -47))])
    bras_nb(im, G, ST["cerveau"], (175, 560), L, "doigt", True, t, 0); bras_nb(im, G, ST["cerveau"], (690, 560), Rb, "paume", True, t, 2)
    pose_calque(im, cerveau("_yeux" if paupiere(t, c + .5, s(1.7), s(3.4)) == "yeux" else "_ouvert" if ok <= t < s(3.25) or t > s(3.66) else ""), G)
    if t > s(3.40): q = HB.ressort(seg(t, s(3.42), s(3.75))); HB.tourne(im, prix_nb("10 €", 110), 850, 760, q, 7); w = ss(seg(t, s(3.68), s(3.84))); P = lambda x, y: (int((850 + x) * 16), int((760 + y) * 16)); [cv2.line(im, P(-150 * sg, -80), P(-150 * sg + 300 * sg * w, -80 + 160 * w), v_, ep, cv2.LINE_AA, 4) for sg in ((1, -1) if w > 0 else ()) for v_, ep in (((245, 245, 245), 34), ((18, 18, 18), 20))]
    return im

# --------------------------------------------------------------- la même robe à deux prix
@functools.lru_cache(None)
def vitrine():
    """vitrine : la robe de droite est la copie exacte de celle de gauche ; renvoie aussi la petite robe découpée"""
    b = lire(f"{B1}/nb_vitrine.png").copy(); x0, x1, y0, y1, d = 158, 408, 436, 1212, 278; p = b[y0:y1, x0:x1].astype(np.float32); a = np.zeros(p.shape[:2], np.float32); a[10:-6, 10:-10] = 1; a = cv2.GaussianBlur(a, (0, 0), 4)[..., None]; z = b[y0:y1, x0 + d:x1 + d]; z[:] = (z * (1 - a) + p * a).clip(0, 255)
    P = [(228, 440), (308, 440), (314, 470), (366, 494), (398, 706), (368, 716), (358, 712), (400, 1048), (380, 1064), (284, 1074), (190, 1064), (168, 1046), (212, 712), (166, 712), (200, 494), (252, 470)]; m = polygone(b.shape[:2], P); r = np.dstack([b.astype(np.float32), np.full(b.shape[:2], 255.)])[430:1080, 160:406]; m = cv2.GaussianBlur(m[430:1080, 160:406].astype(np.float32), (0, 0), .8)
    r = r * m[..., None]; r = cv2.copyMakeBorder(r, 8, 8, 8, 8, cv2.BORDER_CONSTANT); o = cv2.dilate(r[..., 3], np.ones((9, 9))); r[..., 3] = np.maximum(r[..., 3], o); b2 = cv2.resize(b.astype(np.float32), None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC); return (b2.clip(0, 255), 2 * 832 / 1085.), HB.pre(r) if False else r
@functools.lru_cache(4)
def petite_robe(h): r = vitrine()[1]; return cv2.resize(r, (int(r.shape[1] * h / r.shape[0]), h), interpolation=cv2.INTER_AREA)
@functools.lru_cache(None)
def rideau():
    """moitié gauche du rideau de scène"""
    l = 700; x = np.arange(l); v = 22 + 20 * (np.sin(x / 21.) * .5 + .5) ** 2 + 10 * np.sin(x / 57.); v[(x % 66) < 5] = 6; v[-9:] = 4; return np.repeat(np.repeat(v[None, :, None], H, 0), 3, 2).astype(np.float32)
def p_robes(t):
    c = C["robes"]; s = lambda x: T["s07a"] + x; im, m, z = vue_nb(vitrine()[0], 1.0, 486, 960, t, c, 5.6, .04)
    o = ss(seg(t, c + .02, c + .62)); r = rideau(); w = int(560 * (1 - o))
    for x, i, txt, t0 in ((368, 3, "34 $", 1.60), (730, 4, "39 $", 2.98)):
        e = seg(t, s(t0 - .02), s(t0 + .38)); X, Y = m(x, 752)
        if e > 0: HB.tourne(im, prix_nb(txt, 92), X - 6, Y, z * HB.ressort(e), (-4 if i == 3 else 4) * (1 + math.exp(-3 * (t - s(t0))) * math.sin((t - s(t0)) * 14)))
        for j in range(i):                                               # robes vendues : un tiers de plus à 39 $
            e = seg(t, s(3.86 + .13 * j + (.18 if j == 3 else 0)), s(4.12 + .13 * j + (.22 if j == 3 else 0)))
            if e > 0: X, Y = m(x - (10 if i == 4 else 0) + (j - (i - 1) / 2) * 72, 378); HB.tourne(im, petite_robe(186), X, Y, z * HB.ressort(e), 0)
    if t > s(3.72): X, Y = m(549, 236); HB.tourne(im, HB.carte(330, 74, (("ROBES VENDUES", 42, HB.ENCRE, 36),), (244, 244, 244), 5, 14), X, Y, HB.ressort(seg(t, s(3.72), s(4.05))))
    if t > s(4.52): X, Y = m(715, 532); HB.tourne(im, HB.texte("MIEUX !", 120, (255, 255, 255), 12), X, Y, HB.ressort(seg(t, s(4.55), s(4.9))), -5 + math.sin(t * 5))
    f = lambda v: cles(v, (c, -3), (s(.6), -4), (s(1.6), -7), (s(2.2), -5), (s(2.9), 1), (s(3.3), 4), (s(3.8), 6), (s(4.2), 2), (s(4.6), 6), (s(5.2), 4))
    Rb = canal(t, [(c, (62, 110, 40, 100, 42)), (s(2.86), (62, 110, 40, 100, 42)), (s(2.98), (68, 110, 52, 100, 54)), (s(3.26), (6, 110, -74, 100, -74)), (s(3.46), (13, 110, -60, 100, -58)), (s(3.8), (6, 110, -72, 100, -72)), (s(4.1), (14, 110, -58, 100, -56)), (s(4.5), (4, 110, -78, 100, -80)), (s(4.8), (12, 110, -62, 100, -60)), (s(5.3), (8, 110, -70, 100, -70))])
    humain(im, m, z, "cliente", 150, 1800, .80, t, "ferme" if t < s(1.3) else "o" if t < s(1.62) else "base" if t > s(3.0) else "mi" if t < s(1.9) else "ferme", "yeux" if paupiere(t, c + .7, s(2.7), s(4.35)) == "yeux" else "base", cles(t, (c, 0), (s(1.6), -.6), (s(3.2), .8), (s(5), .2)), f(t), None, ((478, 458), Rb, "doigt", False))
    if w > 2: im[:, :w] = r[:, 700 - w:]; im[:, W - w:] = r[:, ::-1][:, :w]
    return im
SCENES = {"vendeur": p_vendeur, "epicier": p_epicier, "cliente": p_cliente, "cerveau": p_cerveau, "robes": p_robes}
FILM = {"vendeur", "epicier", "cliente", "cerveau", "robes"}

# --------------------------------------------------------------- la télé vue de face (en couleur)
ECRAN = (165, 411, 647, 772)                                              # écran dans le dessin (x0, y0, x1, y1)
KT = 1085. / 832
@functools.lru_cache(None)
def tele():
    f = f"{B1}/tele_face.png"; b = lire(f).astype(np.float32) if os.path.exists(f) else np.full((1472, 832, 3), 60, np.float32); b = 255 * (b / 255) ** .92; return cv2.resize(b, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC).clip(0, 255), 2 / KT
def verre(l, h, r):
    """forme bombée de l'écran"""
    yy, xx = np.mgrid[0:h, 0:l].astype(np.float32); u, v = np.abs(xx / l * 2 - 1), np.abs(yy / h * 2 - 1); d = (u ** r + v ** r) ** (1 / r); return np.clip((1 - d) * min(l, h) * .5, 0, 1)
def dans_ecran(im, m, z, contenu, k, ouvre=0.):
    """pose une image 1080x1920 dans l'écran ; k : son échelle ; ouvre : l'écran s'agrandit jusqu'au plein cadre"""
    x0, y0 = m(ECRAN[0] * KT, ECRAN[1] * KT); x1, y1 = m(ECRAN[2] * KT, ECRAN[3] * KT); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    c = cv2.warpAffine(contenu, np.float32([[k, 0, cx - W / 2 * k], [0, k, cy - H / 2 * k]]), (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_LINEAR); L = lambda a_, b_: a_ * (1 - ouvre) + b_ * ouvre
    x0, x1, y0, y1 = L(x0, -30), L(x1, W + 30), L(y0, -60), L(y1, H + 60); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); u, v = np.abs((xx - x0) / (x1 - x0) * 2 - 1), np.abs((yy - y0) / (y1 - y0) * 2 - 1); r = L(ARRONDI, 24); d = (np.clip(u, 0, 3) ** r + np.clip(v, 0, 3) ** r) ** (1 / r); a_ = np.clip((1 - d) * min(x1 - x0, y1 - y0) * .5 + .5, 0, 1)[..., None]
    return im * (1 - a_) + c * a_
ARRONDI = 4.4
def neige(t): g = np.random.default_rng(int(t * 30)); n = cv2.resize(g.uniform(40, 235, (H // 6, W // 6)).astype(np.float32), (W, H), interpolation=cv2.INTER_NEAREST); return np.repeat(n[..., None], 3, 2)
@functools.lru_cache(1)
def premiere(): return HB.film(p_vendeur(C["vendeur"]), C["vendeur"])
def p_tele(t):
    c = C["tele"]; u = t - c; ex, ey = (ECRAN[0] + ECRAN[2]) / 2 * KT, (ECRAN[1] + ECRAN[3]) / 2 * KT; z1 = W / ((ECRAN[2] - ECRAN[0]) * KT); p = ss(seg(u, .42, .88)); z = z1 ** p * (1 + .02 * u * (1 - p)); cx, cy = 540 + (ex - 540) * p, 960 + (ey - 960) * p; im, m = cadre_nb(tele(), z, cx, cy)
    if u < .07: return im
    if u < .20: k = seg(u, .07, .20); n = np.full((H, W, 3), 26, np.float32); yy = np.abs(np.arange(H) - 960); n[yy < 6 + 900 * k ** 3] = 250; return dans_ecran(im, m, z, n, z / z1)
    if u < .36: return dans_ecran(im, m, z, neige(t), z / z1)
    return dans_ecran(im, m, z, premiere(), z / z1, ss(seg(u, .76, 1.)))
@functools.lru_cache(1)
def logo():
    im = np.zeros((H, W, 4), np.float32); im = im[..., :3]
    return [(HB.texte("NE SUIS PAS", 138, (250, 250, 250), 14), -235), (HB.texte("LES MOUTONS", 138, (250, 250, 250), 14), -62)]
def p_fin(t):
    c = C["fin"]; s = lambda x: T["s16a"] + x; im, m = cadre_nb(tele(), 1.0 + .012 * (t - c), 540, 930); z = 1.0 + .012 * (t - c); n = rayons(t, 12, 214, 150, .16)
    n[:] = n * .92
    for (l, y), d in zip(logo(), (.10, .24)): HB.tourne(n, l, 540, 960 + y, HB.ressort(seg(t, c + d, c + d + .4)), -2)
    im = dans_ecran(im, m, z, HB.film(n, t), z * (ECRAN[2] - ECRAN[0]) * KT / 1080 * 1.08)
    g = lambda v: cles(v, (c, 0), (s(.6), -3), (s(1.0), -8), (s(1.6), -6), (s(2.0), 3), (s(2.6), 5), (s(3.2), 1), (s(3.6), 5), (s(4.3), 3)); o = retard(g, t); hon = cles(t, (s(.7), 0), (s(1.05), 13), (s(1.7), 11), (s(2.0), 0))
    acteur(im, m, z, "mouton", 838, 1985, .92, t, (canal(t, [(c, (119, 130, 206, 80, 195)), (s(1), (112, 130, 200, 80, 189)), (s(1.8), (112, 130, 200, 80, 189)), (s(2.1), (124, 130, 210, 80, 199)), (s(4.5), (119, 130, 206, 80, 195))]), "m_grille"), (canal(t, [(c, (70, 117, 120, 88, 118)), (s(1.9), (70, 117, 120, 88, 118)), (s(2.15), (22, 108, 290, 90, 302)), (s(2.5), (28, 108, 304, 90, 320)), (s(2.8), (21, 108, 290, 90, 302)), (s(3.1), (26, 108, 300, 90, 314)), (s(4.5), (23, 108, 295, 90, 307))]), "m_ouverte"), "ferme" if t < s(1.85) else "sourire", paupiere(t, c + .3, s(1.5), s(2.9)) or "base", cles(t, (c, 0), (s(1), .8), (s(2.1), -.5), (s(4), .2)), g(t), -hon + o, hon + o)
    f = lambda v: cles(v, (c, 0), (s(.1), -3), (s(.5), 3), (s(1.0), -2), (s(1.5), 1), (s(1.8), -3), (s(2.1), 4), (s(2.6), 1), (s(2.8), 5), (s(3.2), 7), (s(3.6), 5), (s(4.4), 6)) + .8 * fort("s16a", v)
    Rb = canal(t, [(c, R0), (s(.02), R0), (s(.12), (81, 125, 172, 150, 174)), (s(.36), (62, 130, 304, 107, 300)), (s(.62), (70, 130, 282, 112, 274)), (s(.86), (60, 130, 310, 107, 308)), (s(1.1), (68, 130, 288, 112, 282)), (s(1.55), (66, 130, 292, 110, 286)), (s(1.95), (74, 126, 192, 128, 196)), (s(2.5), (72, 126, 190, 130, 194)), (s(2.64), (74, 126, 206, 126, 208)), (s(2.90), (56, 130, 303, 116, 296)), (s(3.06), (64, 130, 290, 109, 280)), (s(3.24), (59, 130, 300, 113, 293)), (s(3.5), (62, 130, 294, 111, 286)), (s(4.6), (60, 130, 297, 112, 289))]); Lb = canal(t, [(s(.02), L0), (s(.12), (105, 131, -3, 150, -2)), (s(.42), (92, 156, 106, 138, 112)), (s(.6), (97, 156, 90, 138, 88)), (s(4), (95, 156, 94, 138, 93))])
    y = "clin" if s(3.42) < t < s(4.02) else paupiere(t, c + .12, s(1.65)) and "yeux" or "camera"; main_n = "r_repos" if t < s(.24) or s(1.78) < t < s(2.72) else "r_doigt"
    acteur(im, m, z, "renard", 262, 2010, .98, t, (Lb, "r_repos"), (Rb, main_n), "base" if t < T["s16a"] else "base", y, cles(t, (c, 0), (s(.5), .8), (s(2), -.6), (s(3), .8), (s(4.4), .4)), f(t))
    if t > TOTAL - .42:                                                   # fermeture à l'iris, comme dans les vieux dessins animés
        r = 1500 * (1 - ss(seg(t, TOTAL - .42, TOTAL - .06))); X, Y = m(300, 1180); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); im *= np.clip(r - np.hypot(xx - X, yy - Y), 0, 1)[..., None]
    return im
SCENES.update(tele=p_tele, fin=p_fin)
