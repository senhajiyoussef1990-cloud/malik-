"""Réglages du passeur (points relevés sur le dessin)"""
import fable as F, moteur as MO, numpy as np, cv2
def anneaux(b, l, pas=46, ep=9):
    """tricot rayé en travers de la manche"""
    a = np.full((pas * 4, 64, 3), b, np.float32); y = np.arange(pas * 4) % pas; a[(y >= 8) & (y < 8 + ep)] = l; return cv2.GaussianBlur(a, (0, 0), .7) + np.random.default_rng(3).normal(0, 3, (pas * 4, 64, 1)).astype(np.float32)
F.TETE_NB["passeur"] = (205, 40, 400, 400); F.COU_NB["passeur"] = (432, 384); F.SOL_NB["passeur"] = (430, 1160)
F.ZB["passeur"] = [(425, 316), (470, 322), (498, 316), (518, 330), (512, 368), (495, 380), (440, 380), (425, 345)]; F.ZY["passeur"] = [(400, 196), (520, 196), (520, 244), (400, 244)]
F.CONTOUR["passeur"] = [(200, 30), (620, 30), (620, 262), (562, 268), (562, 330), (528, 338), (520, 352), (500, 374), (474, 389), (472, 402), (436, 396), (404, 376), (376, 352), (348, 330), (342, 316), (324, 306), (300, 284), (200, 284)]
MO.EP_NB["passeur"] = ((302, 446), (520, 436)); F.ST["passeur"] = F.manche_nb(62, 42, 10, (46, 40, 34), 5.5, 32, 12, anneaux(62, 150))
