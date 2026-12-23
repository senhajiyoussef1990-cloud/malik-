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
    L = canal(t, [(c, (150, 118, 205, 101, 203)), (s(-.05), (147, 118, 200, 101, 198)), (s(.03), (128, 118, 168, 101, 172)), (s(.20), (170, 118, 204, 106, 206)), (s(.34), (160, 118, 192, 104, 193)), (s(.62), (168, 118, 201, 106, 202)), (s(.84), (161, 118, 193, 104, 194)), (s(1.12), (166, 118, 198, 105, 199)), (s(1.36), (162, 118, 194, 104, 195)), (s(1.50), (138, 118, 180, 100, 184)), (s(1.72), (152, 118, 214, 101, 214)), (s(2.0), (147, 118, 204, 101, 202)), (s(2.24), (153, 118, 216, 101, 217)), (s(2.7), (149, 118, 207, 101, 206))])
    Rb = canal(t, [(c, (55, 118, -20, 101, -18)), (s(.1), (80, 118, 60, 101, 58)), (s(.3), (64, 118, 140, 96, 146)), (s(.6), (67, 118, 146, 96, 152)), (s(1.36), (64, 118, 141, 96, 147)), (s(1.5), (70, 118, 90, 98, 88)), (s(1.72), (46, 118, -34, 101, -36)), (s(2.0), (51, 118, -24, 101, -22)), (s(2.24), (45, 118, -36, 101, -38)), (s(2.7), (50, 118, -27, 101, -26))])
    f = lambda v: cles(v, (c, 0), (s(0), 2), (s(.2), -5), (s(.5), 1), (s(.85), -4), (s(1.2), 2), (s(1.5), 4), (s(1.75), -3), (s(2.05), 3), (s(2.3), -4), (s(2.7), 0)) + 1.2 * fort("s03a", v); p = s(.06) < t < s(1.48)
    humain(im, m, z, "vendeur", 742, 1716, 1.0, t, dit_h("s03a", t), "yeux" if paupiere(t, c + .08, s(1.46)) == "yeux" else "base", cles(t, (c, 0), (s(.2), -1.3), (s(1.4), -.7), (s(1.7), .8), (s(2.6), 0)), f(t), ((325, 424), L, "doigt" if p else "paume", p), ((540, 418), Rb, "paume", True)); return im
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
    humain(im, m, z, "vendeur", 838, 1690, .96, t, "base", "yeux" if paupiere(t, s(.75)) == "yeux" else "base", cles(t, (c, 0), (s(1.4), .8), (s(1.6), -1), (s(2.4), 0)), f(t), ((325, 424), canal(t, [(c, (110, 118, 160, 101, 160)), (s(1.1), (112, 118, 163, 101, 163)), *coup(0), *coup(1), *coup(2), (s(2.5), (150, 118, 200, 101, 200))]), "paume", False), ((540, 418), canal(t, [(c, (62, 118, 140, 96, 146)), (s(1.3), (65, 118, 146, 96, 152)), (s(1.7), (50, 118, -26, 101, -24)), (s(2.1), (46, 118, -34, 101, -34)), (s(2.5), (50, 118, -26, 101, -25))]), "paume", True))
    g = lambda v: cles(v, (c, 0), (s(0), 1), (s(.2), -4), (s(.55), 2), (s(.85), -3), (s(1.3), 2), (s(1.55), -2), (s(1.95), 5), (s(2.2), 2), (s(2.5), 4)) + fort("s04a", v)
    Rb = canal(t, [(c, (58, 110, 60, 100, 62)), (s(-.02), (58, 110, 58, 100, 60)), (s(.22), (14, 110, -68, 100, -66)), (s(.42), (20, 110, -52, 100, -48)), (s(.62), (13, 110, -70, 100, -70)), (s(.86), (20, 110, -54, 100, -50)), (s(1.28), (16, 110, -62, 100, -60)), (s(1.46), (24, 110, -44, 100, -40)), (s(1.74), (8, 110, -82, 100, -84)), (s(1.98), (18, 110, -56, 100, -54)), (s(2.2), (10, 110, -74, 100, -74)), (s(2.5), (15, 110, -64, 100, -62))])
    xc, yc, kc = 392, 1745, .98; X, Y = m(xc, yc); ar = ((172, 672), (252, 690), (334, 716))
    def boites(im, G):
        for i in (0, 2, 1):
            u = (t - s(VOL[i][0])) / (VOL[i][1] - VOL[i][0]); x1, y1 = ar[i]
            if u < 0: continue
            v = min(1, u); x = 640 + (x1 - 640) * v; y = 430 + (y1 - 430) * v - 4 * 330 * v * (1 - v); q = 360 * (1 - v) * (1.2 if i % 2 else -1) + (-7, 4, 9)[i]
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
    if os.path.exists(f): b[:832] = accorde(b[:832], lire(f))
    else: print("manque", f)
    return net_im(b)
def p_cerveau(t):
    c = C["cerveau"]; s = lambda x: T["s06b"] + x; im = rayons(t); z = 1 + .03 * (t - c) / 4.4; m = lambda x, y: ((x - 540) * z + 540, (y - 960) * z + 960); ca = s(2.26); ok = s(2.62)
    # le prix : « ,99 » se décroche et tombe, il ne reste que 9 €
    ty = 215; k0 = HB.ressort(seg(t, c, c + .4)); e, px, my = HB.etiquette("9,99 €", ty, fond=GRIS["fond"], encre=GRIS["fond"]); ox = 540 - e.shape[1] / 2; HB.tourne(im, e, 540, 440, k0)
    gl = lambda txt, x, y, q=0., k=1., op=1.: HB.tourne(im, HB.texte(txt, ty, (20, 20, 20), 0), 540 + (x - 540) * k0, 440 + (y - 440) * k0, k * k0, q, op)
    u = max(0., t - ca); xm = ox + (px[1] + px[4]) / 2; xe = ox + px[5]; tre = 5 * math.sin(t * 60) * seg(t, s(2.02), ca) * (t < ca); gl(",99", xm + tre + 130 * u, my + 440 - e.shape[0] / 2 - 380 * u + 2600 * u * u, 260 * u) if u < 1.1 else None
    v = ss(seg(t, ca + .10, ca + .36)); x9 = xe * (1 - v) + (ox + px[1] + 70) * v; g = ss(seg(t, s(2.60), s(2.86))); yp = my + 440 - e.shape[0] / 2; kg = 1 + .28 * g; dx = 78 * g; gl("9", ox + (px[0] + px[1]) / 2 + dx, yp, 0, kg); gl("€", x9 + ty * .24 + dx + 26 * g, yp, 0, kg)
    f = lambda v: cles(v, (c, -2), (s(.3), 2), (s(.9), -2), (s(1.5), 2), (s(1.9), -3), (s(2.3), 2), (s(2.7), -3), (s(3.0), 3), (s(3.45), -3), (s(3.75), 3), (s(4.1), 0)); Y0 = 1690; X, Y = m(560, Y0); G = place(X, Y, .92 * z, (415, 1150)) @ rot((415, 1140), f(t) * .5)
    L = canal(t, [(c, (150, 120, 232, 110, 236)), (s(1.8), (150, 120, 232, 110, 236)), (s(2.2), (160, 120, 262, 110, 268)), (s(2.6), (152, 120, 240, 110, 246)), (s(3.4), (150, 120, 236, 110, 240)), (s(3.6), (166, 120, 268, 110, 275)), (s(3.8), (150, 120, 250, 110, 252)), (s(4), (162, 120, 268, 110, 274))])
    Rb = canal(t, [(c, (30, 118, -50, 100, -52)), (s(.8), (34, 118, -44, 100, -45)), (s(1.6), (30, 118, -52, 100, -54)), (s(2.2), (-6, 112, -118, 112, -120)), (s(2.7), (-4, 112, -114, 112, -116)), (s(3.3), (-6, 112, -117, 112, -119)), (s(3.6), (24, 118, -40, 100, -42)), (s(4), (28, 118, -46, 100, -47))])
    bras_nb(im, G, ST["cerveau"], (175, 560), L, "doigt", True, t, 0); bras_nb(im, G, ST["cerveau"], (690, 560), Rb, "paume", True, t, 2)
    pose_calque(im, cerveau("_yeux" if paupiere(t, c + .5, s(1.7), s(3.4)) == "yeux" else "_ouvert" if ok <= t < s(3.25) or t > s(3.66) else ""), G)
    if t > s(3.40): q = HB.ressort(seg(t, s(3.42), s(3.75))); HB.tourne(im, prix_nb("10 €", 110), 850, 760, q, 7); w = ss(seg(t, s(3.68), s(3.84))); P = lambda x, y: (int((850 + x) * 16), int((760 + y) * 16)); [cv2.line(im, P(-150 * sg, -80), P(-150 * sg + 300 * sg * w, -80 + 160 * w), v_, ep, cv2.LINE_AA, 4) for sg in ((1, -1) if w > 0 else ()) for v_, ep in (((245, 245, 245), 34), ((18, 18, 18), 20))]
    return im
SCENES = {"vendeur": p_vendeur, "epicier": p_epicier, "cliente": p_cliente, "cerveau": p_cerveau}
FILM = {"vendeur", "epicier", "cliente", "cerveau", "robes"}
