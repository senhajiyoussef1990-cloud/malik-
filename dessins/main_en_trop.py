"""Enlève la troisième main du voleur dans la scène « milliers » (coude, manteau, table et lettre redessinés dessous)"""
import cv2, numpy as np, os, sys
from sans_montre_outils import courbe
K = 8; s, o = "brut/g39_milliers.png", "brut/g39_milliers_3mains.png"
if not os.path.exists(o): os.replace(s, o)
g = cv2.cvtColor(cv2.imread(o), cv2.COLOR_BGR2GRAY); x, y, w, h = 210, 770, 260, 170
z = cv2.resize(g[y:y + h, x:x + w], None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC).astype(np.float32); p = lambda C: np.int32((np.float32(C) - (x, y) + .5) * K); R = np.random.default_rng(3)
def aire(C): m = np.zeros(z.shape, np.uint8); cv2.fillPoly(m, [p(C)], 255, cv2.LINE_AA); return m.astype(np.float32) / 255
def ton(cx, cy): return float(np.median(g[cy - 3:cy + 4, cx - 3:cx + 4]))
def plein(C, v):
    global z; m = aire(C); b = cv2.resize(R.normal(0, 5, (h, w)).astype(np.float32), (w * K, h * K), interpolation=cv2.INTER_CUBIC); z = z * (1 - m) + (v + b) * m
def trait(C, e):
    global z; m = np.zeros(z.shape, np.uint8); cv2.polylines(m, [p(courbe(C) if len(C) > 2 else C)], False, 255, int(e * K), cv2.LINE_AA); m = cv2.GaussianBlur(m, (0, 0), 3).astype(np.float32) / 255; z = z * (1 - m) + 9 * m
main = np.vstack([courbe([(300, 846), (317, 832), (347, 846), (368, 846), (372, 878), (364, 892), (350, 897), (335, 904), (312, 908), (292, 906)]), [(278, 905), (262, 880), (272, 850)]])
lettre = [(357, 877.5), (434, 890), (432, 902), (420, 920), (380, 925), (240, 925), (290, 903)]
m = aire(lettre); z = z * (1 - m) + np.clip((z - 60) / 85, 0, 1) * 243 * m                                   # l'ombre de la main sur la lettre s'en va, l'écriture reste
b = aire(main) * m; z = z * (1 - b) + 243 * b
coude = courbe([(286, 789), (297, 800), (305.5, 811), (311, 824), (313.8, 840), (313, 856), (306, 872), (293, 886), (274, 896), (252, 901)])
plein([(300, 866), (357, 876), (290, 903), (250, 918), (246, 901)], 84)                                        # table, à l'ombre du bras
plein([(334, 836), (366, 836), (380, 878), (357, 875), (334, 871)], ton(345, 825))                              # pan du manteau
plein([(318, 806), (330.5, 806), (332, 871), (300, 866), (313, 836)], ton(320, 803))                            # creux derrière le bras
plein(np.vstack([[(262, 836), (285, 812), (304, 812)], coude[36:], [(240, 893), (236, 860)]]), ton(285, 822))   # coude posé sur la table
plein([(232, 842), (262, 838), (268, 850), (254, 884), (250, 896), (238, 889), (247, 880), (244, 872), (234, 870)], ton(238, 858))
trait([(331.2, 806), (333, 830), (333.5, 871)], 3); trait([(361, 826), (379, 878)], 2); trait([(306, 867), (357, 876.5)], 2.6); trait([(357, 877), (434, 890)], 2.8); trait([(357, 877), (290, 903), (245, 920)], 2.6); trait(coude, 3)
q = g.copy(); q[y:y + h, x:x + w] = np.clip(cv2.resize(z, (w, h), interpolation=cv2.INTER_AREA), 0, 255).astype(np.uint8); cv2.imwrite(s, cv2.cvtColor(q, cv2.COLOR_GRAY2BGR))
cv2.imwrite(sys.argv[1], np.hstack([cv2.resize(q[700:960, 130:490], None, fx=2.6, fy=2.6, interpolation=cv2.INTER_CUBIC), cv2.resize(q[560:1000, 100:560], (707, 676), interpolation=cv2.INTER_AREA)]))
