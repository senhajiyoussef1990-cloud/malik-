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
if __name__ == "__main__": compteur(); roue(); ouv(); gamin()
