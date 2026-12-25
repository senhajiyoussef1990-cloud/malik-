"""Réglages du professeur de danse, de la danseuse et du coureur (points relevés sur les dessins)"""
import functools, math, numpy as np, fable as F, moteur as MO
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
F.ZB["danseuse"] = [(330, 252), (412, 249), (412, 284), (396, 306), (372, 313), (346, 307), (330, 290)]
F.ZY["danseuse"] = [(298, 188), (430, 184), (430, 246), (374, 248), (348, 238), (300, 238)]
F.CONTOUR["danseuse"] = [(260, 10), (625, 10), (625, 60), (560, 200), (572, 262), (540, 300), (500, 311), (441, 308), (443, 320), (449, 334), (450, 345), (400, 345), (398, 336), (393, 322), (370, 326), (353, 322), (339, 308), (324, 295), (300, 288), (278, 268), (262, 250)]
MO.EP_NB["danseuse"] = ((336, 398), (506, 398)); F.ST["danseuse"] = manche_nb(238, 214, 8, (27, 25, 21), 5., 27, 13)
# --- quelqu'un d'aujourd'hui qui court : jambes redessinées à chaque image, chaussure découpée dans le dessin
@functools.lru_cache(None)
def coureur_():
    c = coupe("nb_coureur_tronc", [(285, 0), (540, 0), (540, 300), (830, 300), (830, 850), (0, 850), (0, 300), (285, 300)]); s = coupe("nb_coureur", [(495, 995), (560, 987), (563, 1022), (572, 1025), (581, 1039), (588, 1046), (600, 1063), (618, 1076), (642, 1081), (655, 1090), (662, 1106), (667, 1120), (662, 1128), (640, 1139), (612, 1147), (588, 1149), (565, 1145), (552, 1138), (538, 1129), (522, 1133), (500, 1130), (477, 1121), (469, 1112), (472, 1100), (478, 1090), (482, 1062), (487, 1040), (497, 1032), (500, 1030)])
    return MA.Marcheur(c, (418, 735), 150, 165, etat((40, 34, 28), 246, 214, 10, 5), (s, (530, 1004), 9, (482, 1130), (660, 1138)), 46, 1.35)
def coureur(im, t, x, y, k=.86):
    """au sol en (x, y) ; bras pliés qui se balancent à l'inverse des jambes"""
    M = coureur_(); G = F.place(x, y, k, (418, M.sol)); ph = t * 1.55; b = math.sin(2 * math.pi * ph); st = manche_nb(246, 214, 10, (27, 25, 22), 5., 25, 8)
    pose = lambda u: (102 + 34 * u, 96, 102 + 34 * u - 92, 92, 102 + 34 * u - 94)                      # coude plié à angle droit, poing fermé : le bras balance d'arrière en avant
    F.bras_nb(im, G, st, (548, 432), pose(-b), "poing", False, 0.); a1, l1, a2, l2, ah = pose(b); S_ = (276, 432); F.bras_nb(im, G, st, S_, pose(b), "poing", True, 0., seul=True); M.dessine(im, G, ph)
    E_ = (S_[0] + l1 * math.cos(math.radians(a1)), S_[1] + l1 * math.sin(math.radians(a1))); F.bras_nb(im, G, st, E_, (a2, 1., a2, l2, ah), "poing", True, 0.)      # l'avant-bras le plus proche de nous passe devant le tee-shirt
