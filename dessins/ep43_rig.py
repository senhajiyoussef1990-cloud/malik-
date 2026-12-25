"""Réglages du forain, de la dame et du gamin (points à relever sur les dessins)"""
import functools, os, cv2, numpy as np, fable as F, moteur as MO, accessoires as X
from fable import manche_nb
XPAS = 452                                                               # le pouf sous le pied du renard
@functools.lru_cache(2)
def pile(h=560):
    """la pile de casseroles neuves, en couleur"""
    f = f"{MO.ICI}/zones/casseroles.png"
    if not os.path.exists(f): from corps_regle import decoupe; cv2.imwrite(f, decoupe(cv2.imread(f"{MO.ICI}/brut/casseroles.png"), False))
    c = cv2.imread(f, cv2.IMREAD_UNCHANGED).astype(np.float32); c[..., :3] *= c[..., 3:] / 255; return X.reduit(c, h)
@functools.lru_cache(2)
def cadeau(h): return X.cadeau(h, True)
import cous
TETE = {"forain": (225, 30, 370)}
F.TETE_NB["forain"] = (225, 30, 370, 370); F.COU_NB["forain"] = (425, 362); F.SOL_NB["forain"] = (425, 1155)
F.ZB["forain"] = [(420, 312), (440, 318), (460, 312), (478, 314), (484, 322), (476, 342), (472, 352), (450, 354), (432, 344), (418, 326)]
F.ZY["forain"] = [(400, 236), (412, 216), (430, 211), (447, 220), (456, 238), (470, 238), (474, 214), (490, 206), (503, 214), (506, 238), (500, 256), (484, 252), (472, 246), (456, 254), (440, 270), (420, 268), (404, 256)]
F.CONTOUR["forain"] = [(230, 25), (585, 25), (585, 215), (540, 225), (540, 300), (515, 322), (500, 340), (492, 360), (484, 374), (468, 382), (452, 384), (430, 378), (410, 366), (394, 353), (384, 347), (372, 348), (352, 342), (344, 328), (338, 310), (310, 296), (300, 268), (232, 268)]
MO.EP_NB["forain"] = ((312, 432), (516, 428)); F.ST["forain"] = manche_nb(214, 150, 8, (42, 40, 32), 5.5, 31, 10, F.raye(214, 120, 22, 9))
cous.NUQUE["forain"] = dict(P=[(374, 356), (384, 342), (420, 366), (455, 380), (470, 380), (452, 388), (440, 398), (400, 384), (378, 372)], S=None, traits=[], ton=236, plein=True)
AVANT = {"forain": (0,), "dame43": (1,), "gamin": (1,)}
def jeu(im, m, z, n, *a, **o): return MO.jeu_nb(im, m, z, n, *a, **{"avant": AVANT[n], **o})
