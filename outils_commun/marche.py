"""Cycle de marche dessiné : chaque jambe est redessinée à chaque image (hanche, genou, cheville) avec bras.py, la chaussure est un vrai dessin. Le pied posé ne glisse pas, le corps suit le pied d'appui."""
import math, numpy as np
from scipy.interpolate import CubicSpline
import bras as AR
from dessin_vivant import pose_calque
per = lambda *k: CubicSpline(*zip(*(list(k) + [(1, k[0][1])])), bc_type="periodic")
CUISSE = per((0, 27), (.12, 20), (.30, 0), (.50, -22), (.62, -14), (.78, 22), (.90, 32))      # degrés vers l'avant
GENOU = per((0, 5), (.12, 13), (.30, 5), (.48, 9), (.62, 44), (.74, 58), (.88, 26))           # pliure vers l'arrière
PIED = per((0, -17), (.10, 0), (.25, 0), (.42, 3), (.56, 34), (.70, 30), (.86, -4))           # bout du pied vers le bas
class Marcheur:
    """hanche, l1, l2 : squelette ; style : AR.Style du pantalon ou du bas ; soulier : (calque, cheville, angle du dessin, talon, pointe) ; tout dans le repère du dessin, vers la droite"""
    def __init__(s, corps, hanche, l1, l2, style, soulier, ecart=14, angle=1.):
        s.c, s.h, s.l1, s.l2, s.st, s.so, s.e, s.k = corps, hanche, l1, l2, style, soulier, ecart, angle; u = np.linspace(.12, .46, 9); x = [s.jambe(p)[2][0] for p in u]; s.pas = abs(np.polyfit(u, x, 1)[0])      # chemin parcouru par cycle
        s.sol = np.mean([s.bas(p) for p in np.linspace(0, 1, 40, endpoint=False)])
    def jambe(s, p, dx=0.):
        a = 90 - float(CUISSE(p % 1)) * s.k; b = a + float(GENOU(p % 1)) * s.k; S = np.array([s.h[0] + dx, s.h[1]], float); E = S + s.l1 * AR.dirige(a); return S, E, E + s.l2 * AR.dirige(b), float(PIED(p % 1)) * s.k
    def pied(s, p, dx=0.):
        """matrice de la chaussure + point le plus bas"""
        *_, W, r = s.jambe(p, dx); _, an, a0, ta, po = s.so; M = AR.cale(an, a0, W, r, 1); return M, max((M @ np.array([*q, 1.]))[1] for q in (ta, po))
    def bas(s, p): return max(s.pied(p)[1], s.pied(p + .5)[1])
    def dessine(s, im, G, phase, tet=None):
        """G : repère du dessin → image, le sol du dessin étant à s.sol"""
        T = np.eye(3); T[1, 2] = s.sol - s.bas(phase); G = G @ T
        for p, dx in ((phase + .5, s.e), (phase, -s.e)):                 # jambe du fond, puis jambe de devant
            S, E, W, _ = s.jambe(p, dx); AR.manche(im, G, s.st, S, E, W, plis=0.); pose_calque(im, s.so[0], G @ s.pied(p, dx)[0])
        pose_calque(im, s.c, G)
