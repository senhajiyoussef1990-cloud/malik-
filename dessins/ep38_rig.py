"""Réglages de la fermière et du faux veilleur (points relevés sur les dessins) ; hauteurs du salon"""
import functools, math, numpy as np, fable as F, moteur as MO
from fable import manche_nb
YTAB, YCACHE, YASSIS = 1180, 1370, 1330                                  # assise du tabouret, mouton debout derrière le fauteuil, mouton assis dedans
rond = lambda cx, cy, rx, ry, a0=0., n=24: [(cx + rx * math.cos(a0 + 2 * math.pi * i / n), cy + ry * math.sin(a0 + 2 * math.pi * i / n)) for i in range(n + 1)]
# --- fermière : les yeux sont dans les deux verres des lunettes ; le bras de droite passe devant la robe, sous l'écharpe
F.TETE_NB["fermiere"] = (225, 55, 416, 416); F.COU_NB["fermiere"] = (405, 372); F.SOL_NB["fermiere"] = (400, 1140)
F.ZB["fermiere"] = [(312, 312), (322, 306), (340, 304), (356, 302), (362, 292), (374, 294), (402, 330), (404, 350), (392, 360), (366, 364), (345, 362), (325, 350), (314, 332)]
F.ZY["fermiere"] = rond(308, 250, 25, 25) + rond(388, 254, 27, 27, math.pi) + [(333, 250)]
F.CONTOUR["fermiere"] = [(230, 60), (641, 60), (641, 260), (572, 288), (547, 310), (537, 320), (516, 324), (497, 319), (481, 322), (475, 328), (458, 350), (437, 366), (411, 379), (385, 387), (364, 387), (344, 379), (328, 370), (308, 356), (293, 342), (278, 312), (273, 290), (230, 290)]
MO.EP_NB["fermiere"] = ((300, 436), (540, 440))
g_ = lambda v: (v, v, v); F.ST["fermiere"] = F.AR.Style(g_(128), g_(100), g_(150), g_(8), (40, 38, 31), 5.5, (g_(112), g_(88)), 33, 10, 8)
# --- faux veilleur : les deux bras passent devant la longue cape, sous la petite
F.TETE_NB["veilleur"] = (240, 15, 400, 400); F.COU_NB["veilleur"] = (412, 345); F.SOL_NB["veilleur"] = (430, 1160)
F.ZB["veilleur"] = [(418, 285), (420, 262), (440, 254), (462, 250), (466, 262), (474, 270), (490, 280), (497, 287), (494, 300), (490, 318), (484, 332), (455, 334), (436, 318), (424, 300)]
F.ZY["veilleur"] = [(424, 200), (440, 192), (470, 190), (486, 190), (500, 192), (519, 194), (521, 212), (522, 232), (508, 232), (500, 222), (490, 215), (478, 222), (470, 238), (440, 242), (424, 232)]
F.CONTOUR["veilleur"] = [(245, 20), (640, 20), (640, 200), (545, 300), (505, 296), (498, 320), (496, 340), (488, 352), (470, 358), (452, 356), (444, 353), (438, 363), (431, 376), (424, 370), (405, 361), (390, 350), (380, 339), (382, 325), (384, 300), (376, 292), (366, 268), (340, 245), (245, 245)]
MO.EP_NB["veilleur"] = ((296, 452), (512, 446)); F.ST["veilleur"] = manche_nb(127, 92, 8, (39, 38, 33), 5., 28, 12)
DEVANT = {"fermiere": (False, True), "veilleur": (True, True)}
DESSUS = {"fermiere": [(296, 362), (330, 322), (400, 296), (500, 296), (530, 318), (547, 360), (577, 385), (590, 432), (578, 431), (572, 418), (558, 403), (540, 397), (522, 402), (502, 413), (482, 425), (430, 449), (380, 466), (340, 461), (315, 440), (299, 410)],
          "veilleur": [(275, 380), (285, 370), (340, 345), (355, 315), (370, 300), (440, 300), (460, 315), (490, 350), (526, 374), (514, 388), (530, 405), (550, 440), (572, 462), (560, 478), (545, 474), (520, 455), (498, 434), (480, 418), (462, 409), (440, 415), (420, 420), (400, 412), (378, 410), (345, 440), (320, 462), (290, 480), (255, 497), (222, 497), (222, 480), (250, 445), (270, 415), (280, 398)]}
@functools.lru_cache(None)
def dessus(n): c = F.corps_nb(n); return F.calque(c, F.polygone(c.shape, DESSUS[n]), .6)
# --------------------------------------------------------------- version complète : coffre dans les bras, lanterne à la main, jambes qui marchent
AR, HB = F.AR, MO.HB
MO.FG["porte"] = ((97, 126, 46, 100, 40), "paume", False); MO.FD["porte"] = ((85, 120, 134, 96, 140), "paume", True); MO.FG["lampe"] = ((122, 118, 196, 98, 190), "poing", True); MO.FD["lampe"] = ((58, 118, -16, 98, -10), "poing", False)
MO.FG["lampe_bas"] = (MO.FG["bas"][0], "poing", True); MO.FD["frappe"] = (MO.FD["tend"][0], "poing", False); MO.FD["frappe2"] = (MO.FD["haut"][0], "poing", False)
OURLET = [(262, 913), (300, 930), (340, 941), (400, 949), (460, 946), (510, 934), (556, 912)]; PIEDS = OURLET + [(640, 912), (640, 1216), (200, 1216), (200, 913)]
@functools.lru_cache(None)
def morceaux():
    """veilleur : (corps sans jambes, jambe de gauche, jambe de droite) ; chaque jambe est prolongée sous le manteau"""
    c = F.corps_nb("veilleur"); f = c.shape; L = []
    for x0, x1, a, b in ((200, 418, 303, 401), (418, 640, 435, 521)):
        j = F.calque(c, F.polygone(f, PIEDS) & F.polygone(f, [(x0, 880), (x1, 880), (x1, 1216), (x0, 1216)]), .6).copy(); y1 = 952; g = j[952, a + 6:b - 6, :3].mean(0) if j[952, a + 6:b - 6, 3].min() > 200 else np.array([128.] * 3)
        j[850:y1, a:b, :3] = g; j[850:y1, a:b, 3] = 255; j[850:y1, a:a + 5, :3] = 8; j[850:y1, b - 5:b, :3] = 8; L.append(j)
    return F.calque(c, ~F.polygone(f, PIEDS), .6), *L
def jeu(im, m, z, n, t, c, gauche=None, droite=None, k=None, x=540, y=1700, e=.95, muet="base", amp=1., base=0., g=50, fin=None, sens=1, yeux="base", corp=None, porte=None, lampe=None, cote=0, pas=None):
    """porte(im, G, k) : ce que le personnage tient contre lui (sous ses bras) ; lampe(im, x, y, k) : pendue à la main (cote 0 : à gauche de l'image, 1 : à droite) ; pas : phase de la marche (un tour = deux pas)"""
    f = MO.tete(k, c, amp, base, g); X, Y = m(x, y); p0 = F.SOL_NB[n]; G = F.place(X, Y, e * z, p0)
    if sens < 0: G = G @ np.array([[-1, 0, 2 * p0[0]], [0, 1, 0], [0, 0, 1.]])
    G = G @ F.rot(p0, MO.buste(k, c)(t) if corp is None else corp); K = e * z
    def un(i, seq):
        table = (MO.FG, MO.FD)[i]; P = [(a_, table[q][0]) for a_, q in seq]; h = MO.main_de(P, t, [table[q] for _, q in seq]); C_ = MO.canal(t, MO.suite_bras(P, k))
        if i == cote and lampe:
            ph = i * 2.; a1, l1, a2, l2, _ = C_; q = AR.squelette(MO.EP_NB[n][i], a1 + .8 * math.sin(4.1 * t + ph), l1, a2 + 1.2 * math.sin(4.9 * t + ph + 1), l2); p = q[2] + AR.dirige(a2) * 70; lampe(im, *(G @ np.array([*p, 1.]))[:2], K)
        F.bras_nb(im, G, F.ST[n], MO.EP_NB[n][i], C_, h[1], h[2], t, i * 2.)
    S_ = (gauche, droite)
    for i in (0, 1): un(i, S_[i]) if S_[i] and not DEVANT[n][i] else None
    if pas is None: F.pose_calque(im, F.corps_nb(n), G)
    else:
        co, *J = morceaux()
        for i, (j, pv) in enumerate(zip(J, ((352, 880), (478, 880)))): a = 2 * math.pi * (pas + .5 * i); F.pose_calque(im, j, G @ np.array([[1, 0, 0], [0, 1, -26 * max(0., math.cos(a))], [0, 0, 1.]]) @ F.rot(pv, -15 * math.sin(a)))
        F.pose_calque(im, co, G)
    porte(im, G, K) if porte else None
    for i in (0, 1): un(i, S_[i]) if S_[i] and DEVANT[n][i] else None
    F.pose_calque(im, dessus(n), G); T = MO.T; b = MO.dit("humain", k, t) if k and T[k] <= t < MO.fin_de(k) else muet(t) if callable(muet) else muet; o = "yeux" if MO.bat(t, c, fin or c + 9, g) == "yeux" else yeux(t) if callable(yeux) else yeux
    F.pose_calque(im, F.tete_nb(n, b, o), G @ F.rot(F.COU_NB[n], f(t))); return G
MO.FG["basrobe"] = ((130, 116, 100, 100, 106), "paume", False)               # robe large : le bras pend un peu écarté, la main reste visible devant le décor
