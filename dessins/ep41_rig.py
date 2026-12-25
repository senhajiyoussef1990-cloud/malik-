"""Réglages de la marieuse, de l'horloger et de la violoniste (points relevés sur les dessins)"""
import functools, math
import cv2, numpy as np
import fable as F, moteur as MO
from fable import manche_nb
XPAS = 325
F.TETE_NB["marieuse"] = (150, 30, 420, 420); F.COU_NB["marieuse"] = (425, 368); F.SOL_NB["marieuse"] = (448, 1160)
F.ZB["marieuse"] = [(424, 303), (440, 298), (455, 303), (480, 306), (493, 300), (498, 308), (488, 324), (482, 342), (462, 348), (445, 340), (432, 322)]
F.ZY["marieuse"] = [(405, 232), (430, 226), (455, 238), (470, 250), (485, 228), (505, 224), (528, 238), (530, 262), (512, 278), (490, 274), (475, 262), (460, 265), (445, 282), (425, 284), (408, 270)]
F.CONTOUR["marieuse"] = [(140, 40), (560, 40), (560, 258), (532, 264), (529, 300), (522, 322), (508, 340), (494, 354), (480, 371), (456, 379), (430, 375), (405, 364), (380, 348), (360, 331), (348, 322), (338, 331), (300, 332), (272, 305), (244, 280), (238, 215), (250, 165), (262, 148), (200, 130), (140, 80)]
MO.EP_NB["marieuse"] = ((290, 420), (540, 415)); F.ST["marieuse"] = manche_nb(110, 88, 8, (44, 42, 34), 5.5, 30, 10)
F.FERMES.add("horloger")
F.TETE_NB["horloger"] = (265, 45, 330, 330); F.COU_NB["horloger"] = (425, 350); F.SOL_NB["horloger"] = (426, 1155)
F.ZB["horloger"] = [(355, 305), (372, 310), (395, 310), (412, 300), (415, 288), (430, 290), (430, 305), (415, 330), (392, 338), (370, 332)]
F.ZY["horloger"] = [(308, 228), (330, 215), (352, 222), (362, 238), (376, 238), (384, 218), (404, 210), (428, 222), (434, 242), (422, 262), (402, 268), (382, 258), (372, 246), (360, 246), (352, 262), (332, 270), (312, 260)]
F.CONTOUR["horloger"] = [(262, 40), (575, 40), (575, 200), (555, 205), (541, 232), (536, 255), (520, 281), (500, 294), (484, 295), (470, 313), (460, 319), (452, 327), (432, 343), (410, 361), (392, 368), (370, 363), (355, 347), (342, 331), (321, 303), (319, 282), (299, 262), (291, 248), (291, 205), (266, 185)]
MO.EP_NB["horloger"] = ((345, 425), (512, 420)); F.ST["horloger"] = manche_nb(250, 216, 8, (40, 38, 32), 5., 29, 10)
AVANT = {"marieuse": (0,), "horloger": (1,)}                                     # le bras le plus proche de nous passe devant
def jeu(im, m, z, n, *a, **o): return MO.jeu_nb(im, m, z, n, *a, **{"avant": AVANT[n], **o})
@functools.lru_cache(4)
def portrait(nom, h):
    """petit portrait ovale, comme les cadres au mur"""
    b = F.lire(f"{F.B1}/nb_{nom}.png")[45:425, 275:605]; k = h / len(b); b = cv2.resize(b, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); H, W = b.shape[:2]; m = np.zeros((H, W), np.uint8); c = (W // 2, H // 2)
    cv2.ellipse(m, c, (W // 2 - 8, H // 2 - 8), 0, 0, 360, 255, -1, cv2.LINE_AA); o = np.dstack([b, m]); cv2.ellipse(o, c, (W // 2 - 9, H // 2 - 9), 0, 0, 360, (25, 25, 25, 255), 7, cv2.LINE_AA); o = o.astype(np.float32); o[..., :3] *= o[..., 3:] / 255; return o
