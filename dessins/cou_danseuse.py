"""Danseuse sans tête : le bas du cou et le décolleté viennent du dessin complet (sinon le fond se voit entre le cou et la robe)"""
import cv2, numpy as np, os
B = os.path.dirname(os.path.abspath(__file__)) + "/brut"; f = f"{B}/nb_danseuse_corps.png"; c = cv2.imread(f); o = cv2.imread(f"{B}/nb_danseuse_sansbras.png"); k = c.shape[0] / o.shape[0]; assert k == 1
P = [(396, 334), (451, 334), (456, 342), (464, 350), (456, 368), (442, 384), (420, 392), (396, 390), (374, 380), (372, 366), (384, 350), (399, 344)]
m = np.zeros(c.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(P)], 255, cv2.LINE_AA); m = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), .8)[..., None]; cv2.imwrite(f, (c * (1 - m) + o * m).astype(np.uint8))
def epaule_prof():
    """professeur : le filet blanc de l'emmanchure devient noir comme la veste"""
    f = f"{B}/nb_professeur_corps.png"; c = cv2.imread(f); z = np.zeros(c.shape[:2], np.uint8); cv2.fillPoly(z, [np.int32([(502, 322), (518, 330), (526, 350), (529, 420), (516, 440), (506, 440), (508, 385), (506, 350)])], 1); g = c.max(2); x = (z > 0) & (g > 40); from scipy import ndimage as ndi
    lab, n = ndi.label(g > 90); bord = lab[0, 0]; x &= ~ndi.binary_dilation(lab == bord, iterations=4); c[ndi.binary_dilation(x, iterations=1) & (z > 0)] = (3, 3, 3); print(x.sum(), "points"); cv2.imwrite(f, c)
epaule_prof()
