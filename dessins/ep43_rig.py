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
