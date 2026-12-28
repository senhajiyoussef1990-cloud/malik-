"""Retouches des dessins de l'épisode 43, avant l'animation. usage : /root/venvs/img/bin/python objets43.py   (repart toujours des dessins d'origine)
g43_roue : la roue n'a que des rayons ; ses huit cases sont remplies, une claire et une foncée -> g43_roue_a.png
g43_gamin : les huit cafetières deviennent la même casserole, et la petite moustache du gamin disparaît -> g43_gamin_a.png
g43_ouv  : un morceau de roue de couleur dépasse derrière le téléphone du mouton -> g43_ouv_a.png"""
import cv2, numpy as np, roue43
rng = np.random.default_rng(3); poly = lambda s, *p: cv2.fillPoly(np.zeros(s, np.uint8), [np.array(p, np.int32)], 255) > 0
def roue():
    i = cv2.imread("brut/g43_roue.png"); g = cv2.cvtColor(i, 6); s = g.shape; C = np.array([393., 427.]); r = i.copy()
    R = [((401, 404), (401, 178), (383, 404), (383, 178)), ((412, 414), (533, 258), (398, 404), (521, 247)), ((418, 425), (568, 339), (412, 413), (566, 327)), ((406, 449), (520, 543), (414, 442), (523, 522)), ((386, 451), (386, 620), (402, 451), (402, 620)), ((370, 441), (258, 531), (377, 450), (267, 545)), ((371, 411), (220, 323), (368, 425), (217, 337)), ((382, 404), (261, 245), (371, 412), (251, 253))]  # rayons dans le sens des aiguilles : bord suivant (dedans, dehors), bord précédent
    E = cv2.ellipse(np.zeros(s, np.uint8), (391, 399), (180, 219), 0, 0, 360, 255, -1) > 0; H = cv2.ellipse(np.zeros(s, np.uint8), (393, 428), (27, 26), 0, 0, 360, 255, -1) > 0
    P = poly(s, (200, 425), (222, 445), (240, 446), (256, 456), (258, 466), (253, 480), (246, 488), (250, 500), (248, 515), (243, 530), (235, 560), (190, 560), (190, 425)) | poly(s, (583, 388), (560, 418), (541, 452), (489, 459), (488, 466), (497, 474), (525, 487), (530, 508), (522, 528), (514, 541), (518, 555), (537, 562), (600, 562), (600, 388))
    loin = lambda a, b: np.array(a) + (np.array(b) - np.array(a)) * 1.7
    for k in range(8):
        a, b = R[k][:2]; c, d = R[(k + 1) % 8][2:]; u, v = loin(a, b), loin(c, d); m = (u + v) / 2; m = C + (m - C) * 1.5; M = poly(s, a, u, m, v, c) & E & ~H & ~P
        bord = cv2.dilate(P.astype(np.uint8), np.ones((9, 9))) > 0; M &= ~((g < 95) & bord); t = (236 if k % 2 == 0 else 128) + rng.normal(0, 3, s); r[M] = np.clip(t, 0, 255)[M][:, None].round()
    I, A = roue43.disque(s, roue43.GEO); Z = (cv2.GaussianBlur((~P).astype(np.float32), (0, 0), .7) * A * (~H))[..., None]; r = np.clip(r * (1 - Z) + (I + rng.normal(0, 3, s))[..., None] * Z, 0, 255).round().astype(np.uint8)
    G = (cv2.ellipse(np.zeros(s, np.uint8), (391, 399), (190, 229), 0, 0, 360, 255, -1) > 0) & (A < .9) & ~cv2.dilate(P.astype(np.uint8), np.ones((5, 5))).astype(bool) & (cv2.dilate(cv2.cvtColor(r, 6), np.ones((3, 3))) > 185); r[G] = 66   # jour clair resté entre le cercle et le disque
    cv2.imwrite("brut/g43_roue_a.png", r)
def ouv():
    i = cv2.imread("brut/g43_ouv.png"); s = i.shape[:2]; r = i.copy(); M = poly(s, (481, 713), (488, 707), (498, 704), (507, 706), (515, 713), (522, 723), (527, 735), (530, 748), (530, 760), (527, 772), (521, 782), (514, 790), (512, 782), (505, 760), (500, 742), (496, 728), (491, 717), (485, 714)); src = i[766:808, 536:590]; T = np.tile(np.vstack([src, src[::-1]]), (2, 2, 1))[:100, :60]; r[700:800, 476:536][M[700:800, 476:536]] = T[M[700:800, 476:536]]
    for p in ([(501, 704), (512, 726), (522, 743), (528, 756)], [(529, 744), (529, 758), (526, 772), (521, 786), (517, 798)]): cv2.polylines(r, [np.array(p, np.int32)], False, (12, 14, 22), 2, cv2.LINE_AA)
    cv2.polylines(r, [np.array([(478, 714), (483, 712), (488, 706)], np.int32)], False, (12, 14, 22), 2, cv2.LINE_AA)
    F = poly(s, (464, 725), (490, 725), (499, 752), (504, 768), (489, 768), (486, 752), (464, 748)) | poly(s, (458, 740), (471, 740), (470, 749), (459, 749)); r[F] = np.clip(np.array([30, 28, 29]) + rng.normal(0, 1.2, (F.sum(), 1)), 0, 255)
    r = np.where(cv2.dilate((M | F).astype(np.uint8), np.ones((3, 3)))[..., None] > 0, cv2.GaussianBlur(r, (0, 0), .6), r); cv2.imwrite("brut/g43_ouv_a.png", r)
def casserole(l=46):
    k = 8; w = l * k; h = int(l * .84) * k; a = np.zeros((h, w), np.float32); c = np.zeros((h, w), np.float32); X = lambda v: int(v * w); Y = lambda v: int(v * h); t = int(2.1 * k); O = (cv2.LINE_AA,)
    def forme(f, g):
        m = np.zeros((h, w), np.uint8); f(m, -1); n = np.zeros((h, w), np.uint8); f(n, t); c[m > 0] = g; a[(m > 0) | (n > 0)] = 1; c[n > 0] = 22
    for x in (.115, .885): n = np.zeros((h, w), np.uint8); cv2.ellipse(n, (X(x), Y(.52)), (X(.075), Y(.1)), 0, 0, 360, 255, t); c[n > 0] = 22; a[n > 0] = 1
    corps = np.array([(X(.17), Y(.4)), (X(.83), Y(.4)), (X(.82), Y(.84)), (X(.76), Y(.95)), (X(.24), Y(.95)), (X(.18), Y(.84))]); forme(lambda m, e: cv2.fillPoly(m, [corps], 255) if e < 0 else cv2.polylines(m, [corps], True, 255, e), 104)
    r = np.array([(X(.25), Y(.47)), (X(.34), Y(.47)), (X(.34), Y(.88)), (X(.26), Y(.88))]); cv2.fillPoly(c, [r], 168)
    couv = cv2.ellipse2Poly((X(.5), Y(.4)), (X(.37), Y(.2)), 0, 180, 360, 5); forme(lambda m, e: cv2.fillPoly(m, [couv], 255) if e < 0 else cv2.polylines(m, [couv], True, 255, e), 128); forme(lambda m, e: cv2.circle(m, (X(.5), Y(.13)), X(.055), 255, e), 60)
    q = lambda v: cv2.resize(v, (w // k, h // k), interpolation=cv2.INTER_AREA); A = q(a); return q(c * a) / np.maximum(A, 1e-3), A
def gamin():
    i = cv2.imread("brut/g43_gamin.png"); s = i.shape[:2]; r = i.copy(); g0 = cv2.cvtColor(i, 6)
    D = cv2.fillPoly(np.zeros(s, np.uint8), [np.array([(438, 640), (400, 634), (440, 628), (470, 580), (520, 580), (520, 690), (400, 690)], np.int32)], 255)
    for (x, y), (a, b), *q in (((552, 317), (26, 34), (525, 264), (581, 254), (576, 380), (536, 380)), ((651, 378), (28, 38), (650, 292), (700, 376), (662, 430), (619, 425)), ((698, 580), (24, 31), (650, 548), (727, 526), (727, 620), (650, 608)), ((640, 797), (29, 37), (597, 690), (645, 700), (697, 778), (690, 820), (659, 858)), ((640, 797), (29, 37), (585, 700), (592, 690), (654, 858), (632, 858)), ((553, 857), (26, 30), (528, 760), (570, 760), (584, 895), (528, 890)), ((468, 787), (24, 32), (431, 778), (478, 702), (495, 725), (487, 768), (472, 845), (440, 800)), ((418, 606), (19, 26), (399, 562), (470, 575), (440, 628), (401, 640)), ((475, 402), (23, 33), (436, 398), (478, 335), (510, 430), (500, 460))):
        F = poly(s, *q); m = cv2.ellipse(np.zeros(s, np.uint8), (x, y), (a, b), 0, 0, 360, 255, -1) > 0; m2 = m & F & ~(D > 0); v = np.median(g0[F & ~m & (D == 0)]); Z = cv2.GaussianBlur(m2.astype(np.float32), (0, 0), 1.2) * m2; r = (r * (1 - Z[..., None]) + np.clip(v + rng.normal(0, 5, s), 0, 255)[..., None] * Z[..., None]).round().astype(np.uint8)
    cv2.line(r, (615, 768), (654, 852), (30, 30, 30), 2, cv2.LINE_AA)
    for x, y, l in ((552, 318, 46), (654, 380, 46), (700, 582, 46), (664, 792, 46), (553, 850, 46), (457, 786, 38), (417, 605, 38), (478, 398, 46)):
        c, A = casserole(l); h, w = c.shape; y0, x0 = y - h // 2, x - w // 2; A = A[..., None]; r[y0:y0 + h, x0:x0 + w] = (r[y0:y0 + h, x0:x0 + w] * (1 - A) + (c + rng.normal(0, 4, c.shape))[..., None] * A).clip(0, 255).round()
    r = np.where(D[..., None] > 0, i, r)                                             # la main reste devant
    P = np.array([(290, 606), (291, 616), (292, 626), (292, 636), (290, 648)], np.int32); g = poly(s, (276, 619), (290, 619), (293, 626), (293, 640), (276, 640)); d = poly(s, (293, 616), (300, 618), (300, 640), (293, 642)); r[g] = np.clip(238 + rng.normal(0, 2.5, (g.sum(), 1)), 0, 255); r[d] = r[616:642, 306:315][rng.integers(0, 26, d.sum()), rng.integers(0, 9, d.sum())]; cv2.polylines(r, [P], False, (18, 18, 18), 2, cv2.LINE_AA)
    cv2.imwrite("brut/g43_gamin_a.png", r)
def compteur():                                                                        # « @ » à l'encre sur la feuille que tient le jeune homme -> g43_compteur_a.png
    from PIL import Image, ImageDraw, ImageFont
    k = 400; im = Image.new("L", (k, k), 0); ImageDraw.Draw(im).text((k / 2, k / 2), "@", 255, ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 300), anchor="mm"); a = np.array(im); i = cv2.imread("brut/g43_compteur.png"); s = i.shape[:2]
    c = np.array([389., 648.]); u = np.array([68., 10.]); v = np.array([-29., 67.]); u, v = u / np.hypot(*u) * 29, v / np.hypot(*v) * 29; f = 4; M = cv2.getAffineTransform(np.float32([[0, 0], [k, 0], [0, k]]), np.float32([(c - u - v) * f, (c + u - v) * f, (c - u + v) * f]))
    m = cv2.resize(cv2.warpAffine(cv2.GaussianBlur(a, (0, 0), 2), M, (s[1] * f, s[0] * f)), s[::-1], interpolation=cv2.INTER_AREA)[..., None] / 255.; cv2.imwrite("brut/g43_compteur_a.png", (i * (1 - m) + 30 * m).round().astype(np.uint8))
def foire():                                                                           # g43_roue2 : la dame a une troisième main, qui sort d'une deuxième manche -> coude plié, main du marchand redessinée -> g43_roue_b.png
    i = cv2.imread("brut/g43_roue2.png"); X0, Y0, X1, Y1, k = 230, 620, 430, 790, 6; c = cv2.resize(cv2.cvtColor(i, 6)[Y0:Y1, X0:X1], None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); q = lambda L: np.array([((x - X0) * k, (y - Y0) * k) for x, y in L], np.int32)
    def lisse(L, n=12):                                                              # courbe qui passe par les points
        L = [L[0]] + list(L) + [L[-1]]; o = []
        for a in range(1, len(L) - 2):
            p0, p1, p2, p3 = (np.array(L[a + d], float) for d in (-1, 0, 1, 2)); o += [tuple(.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3)) for t in np.linspace(0, 1, n, endpoint=False)]
        return o + [L[-1]]
    F = lambda L, g: cv2.fillPoly(c, [q(L)], g, cv2.LINE_AA); T = lambda L, e, g=14: cv2.polylines(c, [q(lisse(L))], False, g, int(e * k), cv2.LINE_AA)
    F([(289, 657), (318, 657), (318, 700), (289, 700)], 170); F([(317, 654), (358, 664), (358, 702), (317, 702)], 166); T([(305, 641), (314, 657), (317, 675), (318, 702)], 1.1, 105); T([(270, 687), (290, 688), (318, 688)], 1, 110); T([(318, 702), (330, 702), (338, 702)], 1, 120); F([(317, 703), (335, 703), (335, 735), (317, 735)], 226); T([(337, 702), (336, 712), (336, 718)], 1, 90)
    H = lisse([(287, 692), (300, 695), (311, 704), (316, 717), (314, 731), (305, 742)]); F([(262, 703), (275, 699)] + H + [(290, 748), (262, 745)], 80); F([(262, 733)] + lisse([(266, 734), (290, 728), (315, 716)]) + lisse([(315, 716), (314, 731), (305, 742)]) + [(290, 752), (262, 760)], 60); T([(272, 700), (287, 692), (300, 695), (311, 704), (316, 717), (314, 731), (305, 742), (298, 747)], 3.2)
    D = [[(380, 665.5), (355, 665), (329, 665), (321.5, 669), (324, 673.5), (331, 674)], [(331, 674), (322, 674.5), (317, 678.5), (320, 682.5), (328, 683)], [(328, 683), (323, 684.5), (321.5, 688), (325, 691.5), (334, 691.5)], [(334, 691.5), (330, 694), (332, 698), (338, 700), (346, 701), (366, 703.5)]]; F(sum((lisse(d) for d in D), []) + [(392, 704), (392, 672)], 251)
    for d in (D[0] + [(353, 673.5)], D[1] + [(354, 682.5)], D[2] + [(354, 690.5)], D[3]): T(d, 2.1)
    T([(364, 684), (370, 690), (373, 699)], 1.1)
    p = cv2.resize(c, (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_AREA); o = cv2.cvtColor(i, 6)[Y0:Y1, X0:X1]; b = np.abs(p.astype(int) - o) > 6; p = np.clip(p + rng.normal(0, 3, p.shape) * b, 0, 255); r = i.copy(); r[Y0:Y1, X0:X1] = np.where(cv2.dilate(b.astype(np.uint8), np.ones((3, 3)))[..., None] > 0, p[..., None], r[Y0:Y1, X0:X1]).round(); cv2.imwrite("brut/g43_roue_b.png", r)
def dame_seule():                                                                      # la dame et sa casserole découpées sur fond blanc, modèle pour le dessin de la cuisine -> nb_dame43.png
    i = cv2.imread("brut/g43_dame.png"); L = [(104, 520), (108, 470), (118, 440), (135, 412), (170, 393), (202, 393), (217, 412), (228, 430), (255, 438), (266, 452), (260, 468), (266, 480), (268, 500), (266, 530), (258, 545), (256, 560), (242, 574), (262, 608), (277, 640), (282, 660), (296, 658), (296, 648), (322, 648), (324, 660), (365, 668), (369, 690), (370, 737), (350, 750), (340, 754), (342, 764), (295, 766), (286, 762), (294, 790), (297, 808), (292, 812), (302, 900), (320, 1070), (311, 1084), (282, 1100), (262, 1108), (258, 1140), (270, 1165), (300, 1183), (314, 1205), (306, 1217), (270, 1217), (240, 1206), (225, 1206), (209, 1190), (211, 1170), (215, 1112), (190, 1115), (186, 1150), (197, 1185), (216, 1215), (216, 1233), (190, 1245), (165, 1241), (143, 1215), (135, 1190), (140, 1160), (138, 1106), (100, 1087), (94, 1075), (102, 900), (118, 830), (139, 777), (110, 745), (104, 720), (108, 660), (114, 640), (133, 613), (158, 593), (166, 568), (140, 562), (112, 545), (108, 528)]
    m = cv2.GaussianBlur(poly(i.shape[:2], *L).astype(np.float32), (0, 0), 1)[..., None]; cv2.imwrite("brut/nb_dame43.png", (i * m + 250 * (1 - m)).round().astype(np.uint8)[340:1290, 0:470])
def ecran():                                                                           # la même roue à huit cases sur l'écran de l'ordinateur -> g43_ecran_a.png
    i = cv2.imread("brut/g43_ecran2.png"); s = i.shape[:2]; I, A = roue43.disque(s, roue43.ECR); P = poly(s, (271, 688), (288, 688), (300, 696), (313, 692), (314, 676), (323, 670), (331, 688), (346, 705), (340, 750), (276, 750), (270, 715)); H = cv2.circle(np.zeros(s, np.uint8), (244, 651), 7, 255, -1) > 0
    Z = (cv2.GaussianBlur((~(P | H)).astype(np.float32), (0, 0), .6) * A)[..., None]; cv2.imwrite("brut/g43_ecran_a.png", (i * (1 - Z) + I[..., None] * Z).round().astype(np.uint8))
if __name__ == "__main__": ecran(); compteur(); foire(); dame_seule(); roue(); ouv(); gamin()
