"""Réglages du professeur de danse, de la danseuse et du coureur (points relevés sur les dessins)"""
import functools, numpy as np, fable as F, moteur as MO
from fable import manche_nb, coupe, etat, MA
YTAB = 1180                                                              # assise du tabouret
TABLEAU = ((266, 364), (568, 364), (568, 712), (266, 712)); ENSEIGNE = ((240, 229), (646, 229), (646, 386), (240, 386))
# --- professeur
F.TETE_NB["professeur"] = (215, 10, 400, 400); F.COU_NB["professeur"] = (408, 288); F.SOL_NB["professeur"] = (445, 1150)
F.ZB["professeur"] = [(420, 216), (440, 212), (462, 214), (481, 222), (490, 228), (487, 240), (477, 254), (462, 259), (440, 257), (424, 242), (416, 237)]
F.ZY["professeur"] = [(412, 150), (507, 150), (507, 184), (497, 192), (478, 190), (452, 194), (412, 194)]
F.CONTOUR["professeur"] = [(310, 30), (530, 30), (530, 236), (492, 240), (486, 252), (480, 272), (474, 283), (463, 290), (450, 291), (444, 292), (443, 300), (438, 313), (433, 315), (420, 306), (405, 297), (390, 286), (381, 278), (376, 272), (374, 250), (372, 226), (362, 222), (340, 210), (310, 205)]
MO.EP_NB["professeur"] = ((302, 366), (512, 360)); F.ST["professeur"] = manche_nb(30, 14, 4, (42, 36, 28), 3.5, 27, 12)
# --- danseuse : manches courtes dessinées sur le corps, bras nus derrière
F.TETE_NB["danseuse"] = (230, 0, 416, 416); F.COU_NB["danseuse"] = (424, 334); F.SOL_NB["danseuse"] = (420, 1150)
F.ZB["danseuse"] = [(334, 262), (356, 258), (378, 266), (386, 284), (380, 304), (356, 306), (340, 296)]
F.ZY["danseuse"] = [(298, 188), (430, 184), (430, 246), (374, 248), (348, 238), (300, 238)]
F.CONTOUR["danseuse"] = [(260, 10), (625, 10), (625, 60), (560, 200), (572, 262), (540, 300), (500, 311), (441, 308), (443, 320), (449, 334), (450, 345), (400, 345), (398, 336), (393, 322), (370, 326), (353, 322), (339, 308), (324, 295), (300, 288), (278, 268), (262, 250)]
MO.EP_NB["danseuse"] = ((336, 398), (506, 398)); F.ST["danseuse"] = manche_nb(238, 214, 8, (27, 25, 21), 5., 27, 13)
# --- quelqu'un d'aujourd'hui qui court : jambes redessinées à chaque image, chaussure découpée dans le dessin
def coureur(im, t, x, y): pass
