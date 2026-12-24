"""Pont écroulé de l'épisode 35 : la brèche est découpée dans le dessin intact, le long des joints, avec la tranche des pierres"""
import cv2, numpy as np
B = __import__("os").path.dirname(__import__("os").path.abspath(__file__)) + "/brut"; k = 4
G = [(262, 798), (258, 812), (268, 826), (266, 843), (238, 846), (246, 858), (240, 872), (247, 890), (228, 894), (233, 906), (250, 914), (268, 932), (276, 950), (293, 977), (300, 990), (314, 1004)]
D = [(574, 800), (580, 816), (572, 830), (577, 849), (604, 851), (598, 866), (606, 878), (600, 893), (616, 897), (612, 908), (600, 920), (588, 934), (578, 952), (563, 972), (551, 984), (534, 1010)]
b = cv2.imread(f"{B}/nb_decor_pont.png"); x0, y0, x1, y1 = 190, 780, 660, 1060; r = cv2.resize(b[y0:y1, x0:x1], None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
pt = lambda L: np.int32([((x - x0 + .5) * k, (y - y0 + .5) * k) for x, y in L])
ciel = tuple(float(v) for v in b[770:792, 300:560].reshape(-1, 3).mean(0)); trou = G + [(420, 1050), (440, 1050)] + D[::-1] + [(500, 786), (330, 786)]
m = np.zeros(r.shape[:2], np.uint8); cv2.fillPoly(m, [pt(trou)], 255); cv2.fillPoly(r, [pt(trou)], ciel, cv2.LINE_AA)
# la tranche des pierres, visible à droite de la brèche
T = [(x - 17 - 3 * (i % 2), y + 5) for i, (x, y) in enumerate(D[:-2])]; cv2.fillPoly(r, [pt(D[:-2] + T[::-1])], (150, 150, 150), cv2.LINE_AA); cv2.polylines(r, [pt(T)], False, (8, 8, 8), 4 * k, cv2.LINE_AA)
for i in range(0, len(T), 2): cv2.line(r, *map(tuple, pt([T[i], D[i]]).tolist()), (8, 8, 8), 2 * k + 2, cv2.LINE_AA)
for L in (G, D): cv2.polylines(r, [pt(L)], False, (8, 8, 8), 5 * k, cv2.LINE_AA)
for a, c in (((250, 800), (236, 838)), ((232, 850), (222, 884)), ((222, 912), (246, 944)), ((592, 806), (598, 842)), ((620, 856), (628, 886)), ((624, 914), (606, 946))):                 # éclats
    p = [a, ((a[0] + c[0]) / 2 + 5, (a[1] + c[1]) / 2 - 3), c]; cv2.polylines(r, [pt(p)], False, (20, 20, 20), 2 * k, cv2.LINE_AA)
b[y0:y1, x0:x1] = cv2.resize(r, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); cv2.imwrite(f"{B}/nb_decor_pont_casse.png", b)
