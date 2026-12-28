"""Épisode 43 : images à nettoyer avant retouche.py (le poing du mouton se brouille quand il baisse le bras). Repart toujours des images calculées, gardées dans <plan>/_brut.
usage : /root/venvs/img/bin/python net43.py <plan…>      plans : s43_ouv, rou_a, gam_b, cpt_a, cpt_b"""
import sys, os, shutil, glob, cv2, numpy as np
D = "film/ici/"
def lit(n, k):
    b = f"{D}{n}/_brut/{k:03d}.png"; os.makedirs(os.path.dirname(b), exist_ok=True)
    if not os.path.exists(b): shutil.copyfile(f"{D}{n}/{k:03d}.png", b)
    return cv2.imread(b).astype(np.float32)
def masque(s, P, flou=.8): m = np.zeros(s[:2], np.float32); cv2.fillPoly(m, [np.round(np.array(P) * 16).astype(np.int32)], 1., cv2.LINE_AA, 4); return cv2.GaussianBlur(m, (0, 0), flou)[..., None]
def pose(i, src, P, dx, dy, a=0., c=None):                                       # morceau P de src posé sur i, décalé de (dx, dy), tourné de a degrés autour de c
    c = c or tuple(np.mean(P, 0)); A = cv2.getRotationMatrix2D(c, a, 1.); A[:, 2] += (dx, dy); s = i.shape; m = masque(s, P); w = lambda x: cv2.warpAffine(x, A, (s[1], s[0]), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); m = np.clip(w(m), 0, 1)[..., None]; return i * (1 - m) + np.clip(w(src), 0, 255) * m
AVANT = [(611, 447), (633, 439), (640, 427), (646, 424), (660, 433), (674, 443), (682, 456), (681, 470), (674, 487), (667, 500), (665, 517), (638, 514), (637, 502), (626, 491), (616, 473)]        # poing de l'image 16, vu de face
DOS = [(594, 583), (597, 573), (605, 570), (611, 561), (625, 557), (642, 561), (651, 574), (650, 600), (647, 634), (628, 634), (621, 620), (612, 619), (602, 604), (596, 593)]                  # poing de l'image 21, vu de dos
def s43_ouv():
    n = "s43_ouv"; I = {k: lit(n, k) for k in (14, 15, 16, 17, 18, 19, 20, 21, 22)}; Z = lambda i, src, x0, y0, x1, y1: pose(i, src, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 0, 0); O = {}
    O[15] = pose(Z(I[15], I[22], 610, 384, 702, 432), I[16], AVANT, 4, -25.5, 3)
    i = Z(I[17], I[22], 604, 446, 690, 500); i = Z(i, I[16], 585, 526, 617, 582); O[17] = pose(i, I[16], AVANT, -4, 25.5, 1)
    i = Z(I[18], I[22], 600, 470, 684, 530); i = Z(i, I[16], 585, 526, 617, 582); i = pose(i, I[16], [(600, 556), (618, 556), (618, 577), (600, 577)], 14, 0); O[18] = pose(i, I[16], AVANT, -10, 58, 6)
    i = Z(I[19], I[22], 600, 505, 672, 560); i = pose(i, I[22], [(570, 560), (596, 560), (596, 588), (570, 588)], 0, 0); O[19] = pose(i, I[21], DOS, 9, -36, -4)
    O[20] = pose(Z(I[20], I[22], 588, 528, 664, 556), I[21], DOS, 4, -13, -2)
    for k, i in O.items(): cv2.imwrite(f"{D}{n}/{k:03d}.png", i.round().clip(0, 255).astype(np.uint8))
def rou_a():                                                                       # la main du marchand se brouille sur une image, quand elle redescend
    n = "rou_a"; I = {k: lit(n, k) for k in (35, 36, 38)}; M = [(284, 503), (285, 493), (291, 485), (303, 485), (313, 494), (327, 506), (330, 503), (330, 494), (336, 491), (341, 503), (345, 524), (343, 538), (334, 554), (315, 548), (293, 525), (285, 514)]
    i = pose(I[35], I[38], [(290, 446), (352, 446), (352, 498), (290, 498)], 0, 0); i = pose(i, I[38], [(290, 497), (316, 497), (316, 512), (290, 512)], 0, 0); i = pose(i, I[36], M, 10, -8, -13, (339, 546)); cv2.imwrite(f"{D}{n}/035.png", i.round().clip(0, 255).astype(np.uint8))
def gam_b():                                                                     # derrière le gamin, une main inventée sort du décor dès l'image 33 : à gauche de sa manche, le décor reste celui de l'image 32
    B = lit("gam_b", 32).astype(np.float32); g = lambda i: cv2.cvtColor(i.astype(np.uint8), 6).astype(np.float32)[590:700, 60:150]
    Q = np.float32([[0, 600], [99, 600], [91.5, 620], [84, 640], [77, 660], [69, 680], [67, 690], [67, 700], [65, 720], [72.5, 735], [74.5, 750], [77, 757], [76, 770], [74.5, 780], [76, 790], [80, 800], [89, 808], [91, 813], [90, 820], [90, 836], [0, 836]])
    for k in range(33, 49):
        i = lit("gam_b", k); q = Q.copy(); q[1:-1, 0] += cv2.phaseCorrelate(g(B), g(i))[0][0]; m = masque(i.shape, q, .5); cv2.imwrite(f"{D}gam_b/{k:03d}.png", np.uint8(np.clip(i * (1 - m) + B * m + .5, 0, 255)))
def lumiere(n):                                                                  # la lumière dérive lentement : le rapport au dessin, mesuré sur le décor immobile et très adouci, est rendu à chaque image (les noirs ne bougent pas)
    import json; sys.path.insert(0, "../outils_commun"); from anime import cadre
    x = {x["nom"]: x for x in json.load(open("film/ep43.json"))}[n]; F = cadre(x["image"], x["l"], x["h"], x.get("gris")).astype(np.float32); z = [v * 16 for v in x["zone"]]; g = lambda i, e: cv2.GaussianBlur(i, (0, 0), e); d = []
    for c in sorted(glob.glob(f"{D}{n}/*.png")):
        i = cv2.imread(c).astype(np.float32); a, b = g(i[..., 0], 2) + 1e-3, g(F[..., 0], 2); m = ((np.abs(a - b) < 34) & (b > 40) & (b < 200)).astype(np.float32); m[:z[0]] = m[z[1]:] = 0; r = np.clip(g(np.clip(b / a, .8, 1.35) * m, 14) / (g(m, 14) + 1e-3) + 1e-3 / (g(m, 14) + 1e-3), .9, 1.35); r[:z[0]] = r[z[1]:] = 1; i *= r[..., None]; coin = np.zeros(F.shape, bool); coin[:520, 556:] = True; i = np.where((F > 238) & ((i > 212) | coin), F, i); cv2.imwrite(c, np.uint8(np.clip(i + .5, 0, 255))); d.append(np.abs(r - 1).max())
    print(n, "lumière rendue, correction la plus forte", round(float(max(d)), 3))
def cpt_a(): lumiere("cpt_a")
def cpt_b(): lumiere("cpt_b")
for n in sys.argv[1:]: globals()[n]()
