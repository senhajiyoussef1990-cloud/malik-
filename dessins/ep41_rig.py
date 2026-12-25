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
F.CONTOUR["horloger"] = [(262, 40), (575, 40), (575, 200), (555, 205), (541, 232), (536, 255), (520, 281), (500, 294), (484, 295), (470, 313), (459, 322), (457, 356), (441, 375), (426, 389), (414, 397), (407, 391), (404, 374), (402, 366), (392, 368), (370, 363), (355, 347), (342, 331), (321, 303), (319, 282), (299, 262), (291, 248), (291, 205), (266, 185)]
MO.EP_NB["horloger"] = ((345, 425), (512, 420)); F.ST["horloger"] = manche_nb(250, 216, 8, (40, 38, 32), 5., 29, 10)
for d_ in (F.TETE_NB, F.COU_NB, F.SOL_NB): v_ = d_["horloger"]; d_["horlogerbanc"] = (v_[0], v_[1] - 2) + tuple(v_[2:])                                      # le même, assis (tête 2 px plus haut)
F.SOL_NB["horlogerbanc"] = (330, 1130)
for d_ in (F.ZB, F.ZY, F.CONTOUR): d_["horlogerbanc"] = [(x, y - 2) for x, y in d_["horloger"]]
F.FERMES.add("horlogerbanc"); MO.EP_NB["horlogerbanc"] = ((345, 423), (512, 418)); F.ST["horlogerbanc"] = F.ST["horloger"]
AVANT = {"marieuse": (0,), "horloger": (1,), "horlogerbanc": (1,)}               # le bras le plus proche de nous passe devant
def jeu(im, m, z, n, *a, **o): return MO.jeu_nb(im, m, z, n, *a, **{"avant": AVANT[n], **o})
@functools.lru_cache(4)
def portrait(nom, h):
    """petit portrait ovale, comme les cadres au mur"""
    b = F.lire(f"{F.B1}/nb_{nom}.png")[45:425, 275:605]; k = h / len(b); b = cv2.resize(b, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); H, W = b.shape[:2]; m = np.zeros((H, W), np.uint8); c = (W // 2, H // 2)
    cv2.ellipse(m, c, (W // 2 - 8, H // 2 - 8), 0, 0, 360, 255, -1, cv2.LINE_AA); o = np.dstack([b, m]); cv2.ellipse(o, c, (W // 2 - 9, H // 2 - 9), 0, 0, 360, (25, 25, 25, 255), 7, cv2.LINE_AA); o = o.astype(np.float32); o[..., :3] *= o[..., 3:] / 255; return o

# --------------------------------------------------------------- la violoniste : l'archet glisse, le poignet et le coude suivent
SOL_V, EP_V, POIGNET, CORDE = (418, 1160), (354, 420), (199, 421), (455, 306); L1, L2 = 126, 102; DIR = F.AR.dirige(-14.)
ST_V = F.etat((38, 37, 31), 230, 206, 8, 5.5, None, 34, 7); TORSE = [(357, 374), (346, 397), (336, 424), (332, 447), (337, 478), (345, 508), (349, 530), (349, 560), (480, 560), (480, 400), (420, 385)]
@functools.lru_cache(None)
def pieces():
    a, b = (F.net(n) for n in ("nb_violonfond", "nb_violonfond_ferme")); return a, b, F.calque(a, F.polygone(a.shape, TORSE), .6), F.net("nb_violonmain")
def coude(E, P):
    """coude vers le bas : deux longueurs fixes, rien ne s'étire"""
    E, P = np.array(E, float), np.array(P, float); d = P - E; D = min(np.hypot(*d), L1 + L2 - 2); u = d / np.hypot(*d); a = (L1 ** 2 - L2 ** 2 + D * D) / (2 * D); h = math.sqrt(max(0, L1 ** 2 - a * a)); n = np.array((-u[1], u[0])); n = n if n[1] > 0 else -n; return E + u * a + n * h
def violoniste(im, m, z, t, x, y=1700, e=.95, ferme=False, vif=1.):
    fond, clos, torse, main = pieces(); X, Y = m(x, y); g = F.place(X, Y, e * z, SOL_V) @ F.rot(SOL_V, .8 * math.sin(1.7 * t)); s = vif * (48 * math.sin(3.4 * t) + 10 * math.sin(1.45 * t + 1)); p = 1.6 * math.sin(1.7 * t + .6)
    M = F.rot(CORDE, p); T_ = np.array([[1, 0, s * DIR[0]], [0, 1, s * DIR[1]], [0, 0, 1.]]); A = M @ T_; w = (A @ np.array([*POIGNET, 1.]))[:2]
    F.pose_calque(im, clos if ferme else fond, g); F.pose_calque(im, main, g @ A); F.AR.manche(im, g, ST_V, np.array(EP_V, float), coude(EP_V, w), w); F.pose_calque(im, torse, g); return g
@functools.lru_cache(4)
def banc(l=800, h=560): c = F.net("nb_banc"); a = c[..., 3] > 20; ys, xs = np.where(a); c = c[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; return cv2.resize(c, (l, h), interpolation=cv2.INTER_AREA)
