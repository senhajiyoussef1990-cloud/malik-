"""Réglages de la boulangère et de l'inspecteur du sommeil (points relevés sur les dessins), et du lit"""
import functools, math
import fable as F, moteur as MO
from fable import manche_nb, coupe, net, tete_nb
XPAS = 325; YAFF = 1315
F.TETE_NB["boulangere"] = (225, 25, 420, 420); F.COU_NB["boulangere"] = (405, 385); F.SOL_NB["boulangere"] = (417, 1165)
F.ZB["boulangere"] = [(334, 299), (345, 302), (390, 303), (410, 297), (422, 310), (414, 336), (398, 356), (380, 360), (362, 350), (348, 326)]
F.ZY["boulangere"] = [(330, 238), (345, 231), (368, 238), (372, 255), (392, 255), (394, 238), (415, 231), (448, 238), (446, 262), (436, 280), (405, 282), (392, 272), (372, 262), (366, 272), (345, 278), (332, 276)]
F.CONTOUR["boulangere"] = [(250, 20), (625, 20), (625, 308), (545, 308), (533, 328), (544, 355), (538, 378), (518, 388), (511, 401), (509, 421), (493, 437), (470, 440), (452, 427), (450, 401), (458, 386), (464, 374), (440, 379), (420, 381), (401, 381), (376, 377), (364, 382), (363, 401), (354, 422), (335, 431), (318, 419), (312, 399), (316, 382), (325, 376), (320, 360), (325, 345), (330, 337), (313, 305), (312, 289), (324, 274), (250, 262)]
F.TETE_NB["inspecteur"] = (260, 20, 345, 345); F.COU_NB["inspecteur"] = (425, 340); F.SOL_NB["inspecteur"] = (447, 1160)
F.ZB["inspecteur"] = [(425, 306), (440, 305), (470, 302), (497, 302), (500, 310), (494, 328), (486, 338), (468, 338), (445, 326), (428, 316)]
F.ZY["inspecteur"] = [(428, 214), (445, 208), (470, 214), (478, 226), (484, 226), (488, 214), (505, 212), (520, 222), (518, 236), (512, 252), (498, 248), (488, 236), (480, 236), (474, 240), (455, 248), (432, 246), (425, 232)]
F.CONTOUR["inspecteur"] = [(290, 20), (575, 20), (575, 180), (545, 197), (521, 202), (527, 213), (522, 235), (518, 253), (524, 277), (521, 288), (533, 305), (513, 315), (504, 312), (498, 330), (495, 353), (481, 369), (467, 366), (455, 357), (429, 339), (405, 321), (393, 303), (390, 283), (377, 283), (356, 268), (340, 242), (341, 232), (320, 232), (298, 215), (294, 200)]
MO.EP_NB["boulangere"] = ((332, 455), (520, 452)); F.ST["boulangere"] = manche_nb(250, 216, 8, (43, 41, 33), 5., 29, 10)
MO.EP_NB["inspecteur"] = ((322, 430), (500, 428)); F.ST["inspecteur"] = manche_nb(88, 66, 6, (38, 36, 30), 5., 28, 9)
MO.FG["basrobe"] = ((130, 116, 100, 100, 106), "paume", False)               # robe large : le bras pend un peu écarté, la main reste visible
AVANT = {"boulangere": (1,), "inspecteur": (0,)}                                 # le bras le plus proche de nous passe devant
def jeu(im, m, z, n, *a, **o): return MO.jeu_nb(im, m, z, n, *a, **{"avant": AVANT[n], **o})
COUETTE = [(600, 248), (636, 224), (680, 216), (716, 226), (762, 262), (793, 304), (809, 360), (816, 430), (820, 500), (806, 532), (100, 620), (100, 600), (140, 585), (150, 250), (300, 235)]
@functools.lru_cache(None)
def couette(): return coupe("nb_lit", COUETTE)
def au_lit(im, m, z, t, dort, x, y, h, lit):
    """le lit vu de côté ; la tête est posée sur l'oreiller, la couette passe devant"""
    X, Y = m(x, y); k = h / 640 * z; G = F.place(X, Y, k, (555, 580)); F.pose_calque(im, net("nb_lit"), G)
    b = "ferme" if dort else "o"; o = "yeux" if dort or MO.bat(t, 0., 1e4, 77) == "yeux" else "base"; e = .66; c0 = F.COU_NB["boulangere"]
    g = G @ F.place(742, 292, e, c0) @ F.rot(c0, 62 + (1.2 * math.sin(1.7 * t) if dort else 2.5 * math.sin(2.6 * t))); F.pose_calque(im, tete_nb("boulangere", b, o), g); F.pose_calque(im, couette(), G)
