"""Personnages dessinés d'un seul tenant : tête, cou, buste et jambes sont UN dessin. Rien n'est posé par-dessus : quand la tête bouge, le cou plie.
Chaque partie mobile est une zone de poids (1 : suit entièrement, 0 : ne bouge pas) aux bords très doux ; le dessin est déplacé en une seule fois, sans couture."""
import cv2, functools, math, os, numpy as np
from dessin_vivant_ import detoure_, rot
ICI = os.path.dirname(os.path.abspath(__file__)); BR = f"{ICI}/brut/"
def lis(n): return cv2.imread(f"{BR}{n}.png")
def poids(forme, P, s): m = np.zeros(forme[:2], np.uint8); cv2.fillPoly(m, [np.int32(P)], 255); return cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), s)
def plie(im, os_):
    """os_ : [(poids, matrice 3x3)] appliqués dans l'ordre (parent d'abord) ; un seul rééchantillonnage"""
    h, w = im.shape[:2]; Y, X = np.mgrid[0:h, 0:w].astype(np.float32); x, y = X, Y
    for W, M in os_:
        I = np.linalg.inv(M).astype(np.float32); w_ = cv2.remap(W, x, y, cv2.INTER_LINEAR) if x is not X else W; dx = I[0, 0] * x + I[0, 1] * y + I[0, 2] - x; dy = I[1, 0] * x + I[1, 1] * y + I[1, 2] - y; x, y = x + w_ * dx, y + w_ * dy
    return np.clip(cv2.remap(im, x, y, cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=0), 0, 255)
class Vivant:
    def __init__(s, q, corps, boite, tete, cou, pied, bouche, yeux, oreilles=(), doux=16):
        """corps : dessin entier ; boite : (x, y, côté) de la tête dans le dessin ; tete : contour large de la tête, qui passe au milieu du cou ; cou : point où le cou sort du col ; bouche, yeux : zones redessinées"""
        s.q, s.corps, s.boite, s.cou, s.pied, s.bouche, s.yeux = q, corps, boite, cou, pied, bouche, yeux; f = lis(corps).shape
        s.Wt = poids(f, tete, doux); s.Wo = [(poids(f, P, 7), p) for P, p in oreilles]
    @functools.lru_cache(64)
    def dessin(s, bouche="base", yeux="base"):
        b = lis(s.corps); x, y, c = s.boite; r = b.astype(np.float32)
        for e, zone in ((bouche, s.bouche), (yeux, s.yeux)):
            if e == "base": continue
            v = cv2.resize(lis(f"n_{s.q}_tete_{e}"), (c, c), interpolation=cv2.INTER_AREA).astype(np.float32); a = poids(b.shape, zone, 2.)[..., None]; p = r.copy(); p[y:y + c, x:x + c] = v; r = r * (1 - a) + p * a
        return detoure_(r.clip(0, 255).astype(np.uint8))
    def pose(s, bouche="base", yeux="base", tete=0., oreilles=(0., 0.), hoche=0.):
        T = rot(s.cou, tete) @ np.array([[1, 0, 0], [0, 1, hoche], [0, 0, 1.]]); return plie(s.dessin(bouche, yeux), [(s.Wt, T)] + [(W, T @ rot(p, o) @ np.linalg.inv(T)) for (W, p), o in zip(s.Wo, oreilles)])
