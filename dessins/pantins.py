"""Plusieurs corps pour le renard et le mouton (assis, debout, accoudé…) : la même tête et les mêmes bras animés sont posés sur des corps différents.
Un personnage entier peut aussi être retourné (sens=-1) : il regarde de l'autre côté, sa main gauche reste une main gauche sur le bon bras."""
import cv2, math, functools, os, numpy as np
from ep99_plus import *
import mains as _MM, cous
TR = lambda dx, dy: np.array([[1, 0, dx], [0, 1, dy], [0, 0, 1.]])
def vert_efface(b):
    """la caisse verte sur laquelle le corps est assis disparaît ; les contours sombres restent"""
    h = cv2.cvtColor(b, cv2.COLOR_BGR2HSV); m = (h[..., 0] > 38) & (h[..., 0] < 88) & (h[..., 1] > 70) & (h[..., 2] > 60); return m
@functools.lru_cache(None)
def corps_dessine(q, nom):
    f = f"{ICI}/zones/corps_{q}_{nom}.png"                                # corps découpé et réglé (voir corps_regle.py) : BGRA non prémultiplié
    c = cv2.imread(f, cv2.IMREAD_UNCHANGED).astype(np.float32); c[..., :3] *= c[..., 3:] / 255; return cous.sans_fils(c, CORPS[q][nom]["ep"])
# corps : pied (point posé au sol ou sur le siège), cou, épaules (gauche, droite à l'image), k (taille), r (inclinaison de la tête)
CORPS = {"renard": {"debout": dict(pied=PIED["renard"][0], cou=COU["renard"], ep=EPAULE["renard"])},
         "mouton": {"debout": dict(pied=PIED["mouton"][0], cou=COU["mouton"], ep=EPAULE["mouton"])}}
def ajoute_corps(q, nom, f, ancre, ep, pied, **o):
    """points relevés sur le dessin brut → repère du corps réglé (voir corps_regle.REGLE)"""
    c = COU[q]; P = lambda p: (c[0] + f * (p[0] - ancre[0]), c[1] + f * (p[1] - ancre[1])); CORPS[q][nom] = dict(cou=c, ep=tuple(P(p) for p in ep), pied=P(pied), **o)
from corps_regle import REGLE
ajoute_corps("mouton", "droit", *REGLE["droit"], ((322, 262), (512, 262)), (430, 1165))
ajoute_corps("renard", "assis", *REGLE["r_assis"], ((272, 385), (510, 372)), (398, 752))       # posé au creux du siège
ajoute_corps("renard", "appuye", *REGLE["r_appuye"], ((292, 318), (538, 310)), (400, 1180))
ajoute_corps("mouton", "tailleur", *REGLE["tailleur"], ((318, 448), (542, 448)), (430, 1090))
ajoute_corps("mouton", "assis", *REGLE["assis"], ((328, 306), (526, 306)), (424, 708))        # posé sur le pouf
ajoute_corps("mouton", "fente", *REGLE["fente"], ((338, 425), (494, 408)), (410, 1085))
ajoute_corps("mouton", "course", *REGLE["course"], ((326, 372), (512, 366)), (385, 1125))
ajoute_corps("renard", "tabouret", *REGLE["r_tabouret"], ((298, 335), (503, 319)), (420, 660))      # posé sur le tabouret haut
ajoute_corps("mouton", "affale", *REGLE["affale"], ((300, 452), (447, 420)), (430, 700))       # affalé au fond du fauteuil
ajoute_corps("mouton", "reveur", *REGLE["reveur"], ((318, 312), (512, 308)), (430, 1150))
ajoute_corps("renard", "pouf", *REGLE["r_pouf"], ((305, 385), (535, 368)), (405, 700))         # assis sur le pouf, les mains sur les cuisses
ajoute_corps("renard", "pas", *REGLE["r_pas"], ((330, 335), (529, 309)), (545, 1165))          # un pied posé sur le pouf
def image_corps(q, nom): return nu(q) if nom == "debout" else corps_dessine(q, nom)
def main_juste(q, a, n):
    """choisit le dessin de main qui convient à la direction (jamais une main à l'envers) ; a : angle de la main, bras à droite de l'image"""
    v = a % 360
    if n in ("r_doigt", "r_paume") and 45 < v < 258: n = "r_repos"         # tant que le bras est en bas ou devant la poitrine : une seule main, détendue, vue de dos
    if n == "r_repos": return (n, True)
    if n == "m_ouverte" and 60 < v < 170: return ("m_dos", True)
    if n == "m_doigt": return ("m_montre" if 45 < v < 262 else "m_doigt",)
    return (n,)
def main_juste_g(a, b):
    """la même règle pour le bras à gauche de l'image ; b : (main, miroir)"""
    v = (180 - a) % 360; n = b[0]
    if n == "r_paume" and 45 < v < 258: return ("r_repos",)
    if n == "m_ouverte" and 60 < v < 170: return ("m_dos",)
    return b
def pantin(im, m, z, q, corps, x, y, k, t, L, R, bouche="base", yeux="base", corp=0., tet=0., org=0., ord_=0., sens=1, hausse=0., devant=None):
    """L, R = (angles, main[, miroir][, "derriere"]) ; main None : la main est cachée (poche, dans le dos). devant(im, G) : objet posé par-dessus le corps"""
    K = CORPS[q][corps]; X, Y = m(x, y); px, py = K["pied"]; k = k * K.get("k", 1.) * z; G = place(X, Y, k, (px, py))
    if sens < 0: G = G @ np.array([[-1, 0, 2 * px], [0, 1, 0], [0, 0, 1.]])
    G = G @ rot((px, py), corp); c0, c1 = COU[q], K["cou"]; T_ = G @ TR(c1[0] - c0[0], c1[1] - c0[1]) @ rot(c0, tet + K.get("r", 0.)); sl, sr = ((a, b - hausse) for a, b in K["ep"]); st = BR if q == "renard" else CR
    der = [("derriere" in b[2:]) for b in (L, R)]; L, R = (tuple(v for v in b if v != "derriere") for b in (L, R))
    if R[1] and len(R) == 2: R = (R[0], *main_juste(q, R[0][4], R[1]))
    if L[1]: L = (L[0], *main_juste_g(L[0][4], L[1:]))
    if sens < 0: L, R = ((b[0], {"m_tel": "m_tel_inv"}.get(b[1], b[1]), *b[2:]) for b in (L, R))
    h = tete_nette(q, bouche, yeux); C = image_corps(q, corps)
    def bras(S, c, ph, avant=False, manche=True, seul=False): bras_(im, G, st, S, c[0], c[1], *(c[2:3]), ph=ph, t=t, avant=avant, manche=manche, seul=seul or not c[1])
    if q == "mouton":
        pose_calque(im, oreille(0), T_ @ rot(OREILLES[0][0], org)); dvt = not der[0] and not 76 <= L[0][2] % 360 < 330      # main ramenée devant soi : le bras passe devant le gilet
        if not dvt: bras(sl, L, 0)
        if der[1]: bras(sr, R, 2)
        pose_calque(im, C, G); devant and devant(im, G); dvt and bras(sl, L, 0); pose_calque(im, h, T_); pose_calque(im, oreille(1), T_ @ rot(OREILLES[1][0], ord_))
        if not der[1]: bras(sr, R, 2)
    else:
        for s_, c, ph in ((sl, L, 0), (sr, R, 2)): bras(s_, c, ph, seul=True)
        pose_calque(im, C, G); devant and devant(im, G)
        for s_, c, ph, dv, d in ((sl, L, 0, L[0][2] < 76 or L[0][2] > 255, der[0]), (sr, R, 2, 104 < R[0][2] < 285, der[1])):
            if d: continue
            if dv: bras(s_, c, ph, avant=True)
            elif c[1]: bras(s_, c, ph, manche=False)
        pose_calque(im, h, T_)
        if R[1] == "r_repos" and 212 < R[0][2] % 360 < 262: bras(sr, R, 2, manche=False)      # main au menton : devant le museau
    return G

# --------------------------------------------------------------- vus de dos (fiches d'origine) : la tête tourne un peu, le corps ne bouge pas
DOS = {"renard": dict(cou=(514, 366), pied=(526, 1486), coupe=[(0, 0), (1024, 0), (1024, 300), (700, 318), (590, 352), (572, 361), (514, 364), (462, 361), (440, 352), (330, 318), (0, 300)], k=.80, trous=((391, 654), (640, 654), (636, 684))),
       "mouton": dict(cou=(512, 500), pied=(512, 1440), coupe=[(0, 0), (1024, 0), (1024, 500), (640, 500), (612, 495), (600, 505), (584, 508), (566, 502), (560, 503), (546, 512), (534, 513), (518, 507), (508, 506), (496, 512), (482, 513), (464, 505), (458, 501), (444, 507), (430, 507), (412, 495), (384, 500), (0, 500)],
                      nuque=([(456, 480), (566, 480), (578, 521), (446, 521)], (104, 146, 200)), k=.80)}
@functools.lru_cache(None)
def dos_couches(q):
    b = cv2.imread(f"{ICI}/../anim_code/ref/{q}_dos.png"); c = detoure(b, DOS[q].get("trous", ()), None); p = polygone(c.shape, DOS[q]["coupe"]); h = calque(c, p, .7)
    if "nuque" not in DOS[q]: return h, calque(c, ~ndi.binary_erosion(p, iterations=3), .7)
    P, col = DOS[q]["nuque"]; n = np.zeros_like(c); cv2.fillPoly(n, [np.int32(P)], (*col, 255), cv2.LINE_AA); cv2.polylines(n, [np.int32([P[0], P[3]]), np.int32([P[1], P[2]])], False, (8, 8, 24, 255), 5, cv2.LINE_AA); v = calque(c, ~p, .6); return h, v + n * (1 - v[..., 3:] / 255)
def de_dos(im, m, z, q, x, y, k, t, tet=0., corp=0., sens=1):
    D = DOS[q]; h, c = dos_couches(q); X, Y = m(x, y); G = place(X, Y, k * D["k"] * z, D["pied"])
    if sens < 0: G = G @ np.array([[-1, 0, 2 * D["pied"][0]], [0, 1, 0], [0, 0, 1.]])
    G = G @ rot(D["pied"], corp); pose_calque(im, c, G); pose_calque(im, h, G @ rot(D["cou"], tet)); return G
