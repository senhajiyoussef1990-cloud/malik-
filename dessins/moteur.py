"""Moteur commun des épisodes en dessin animé (style validé avec l'épisode 15) : gestes, têtes, lèvres et clignements automatiques calés sur les mots,
téléphone du mouton, filou aux casquettes, télé, quiz, écran de fin. Un épisode = un petit fichier de plans (voir ep34.py), rendu par montage.py."""
import sys, os, json
sys.argv = sys.argv[:1]
from ep99_plus import *
import ep99_base as _B
from ep99 import acteur9
from pantins import pantin, CORPS
import pantins
MOTS, T, C, PLANS, LEV, CLE = {}, {}, {}, [], {}, {}
EP = {}                                                                  # réglages de l'épisode : dossier, titre, sous-titre, TOTAL…

# --------------------------------------------------------------- texte minuté
def charge(dossier, ordre, titre, sous, fin_jeu=5.0):
    """ordre : [(réplique, silence avant)] ; « fin » = phrase finale du renard (enregistrement commun)"""
    J = json.load(open(f"{R}/{dossier}/mots.json")); D = {k: float(v) for k, v in json.load(open(f"{R}/{dossier}/durees.json")).items()}; J["fin"] = _B.MOTS["s16a"]; D["fin"] = 4.05; t = 0.
    for k, s in ordre: t += s; T[k] = round(t, 3); MOTS[k] = [tuple(m) for m in J[k]]; t += D[k]
    for k, v in MOTS.items(): LEV[k] = PA.levres(v)
    EP.update(dossier=dossier, titre=titre, sous=sous, TOTAL=round(T["fin"] + 4.75, 2), D=D); return EP
VOIX = lambda k: f"{R}/neuf99/voix/s16a.mp3" if k == "fin" else f"{R}/{EP['dossier']}/voix/{k}.mp3"
fin_de = lambda k: T[k] + EP["D"][k]
def mot(k, w, n=0):
    """instant (dans l'épisode) où commence le n-ième mot qui contient w"""
    r = [a for m, a, b in MOTS[k] if w.lower() in m.lower()]; assert len(r) > n, (k, w, [m[0] for m in MOTS[k]]); return T[k] + r[n]
def dit(q, k, t): f = PA.forme(LEV[k], t - T[k]) if T[k] <= t < fin_de(k) + .3 else None; return FORMES[q][f or "R"]
ENV = functools.lru_cache(None)(lambda k: voix(VOIX(k)) if os.path.exists(VOIX(k)) else np.zeros(1))
fort = lambda k, t: lire_env(ENV(k), t - T[k]) if k else 0.
@functools.lru_cache(None)
def accents(k, ecart=.30):
    """instants des mots appuyés : assez longs, espacés"""
    r = []
    for m, a, b in MOTS[k]:
        if b - a >= .20 and (not r or a - r[-1] >= ecart): r.append(a)
    return [T[k] + a for a in r]

# --------------------------------------------------------------- jeu automatique
def h01(*g): return float(np.random.default_rng(abs(hash(g)) % (2 ** 32) if not all(isinstance(x, int) for x in g) else list(g)).random())
def bat(t, c, fin, g=1):
    """clignements : le premier peu après la coupe, puis toutes les 1,8 à 3,4 s"""
    r, x, i = [], c + .55 + .9 * h01(g, 1), 2
    while x < fin: r.append(x); x += 1.8 + 1.6 * h01(g, i); i += 1
    return paupiere(t, *r)
def tete(k, c, amp=1., base=0., g=1):
    """fonction du temps : le cou tient la tête. Elle prend une pose, la garde sans bouger, puis en change d'un geste court ; jamais de balancement continu"""
    K = [(c, base)]
    if k is None:                                                        # elle écoute : un petit changement de pose de temps en temps
        x, i, s = c + 1.1 + .9 * h01(g, 11), 0, 1 if h01(g, 12) > .5 else -1
        while x < c + 40: K += [(x, K[-1][1]), (x + .34, base + amp * s * (.5 + .6 * h01(g, 20 + i)))]; x += 2.3 + 1.7 * h01(g, 60 + i); i += 1; s = -s
        return lambda v: cles(v, *K)
    der, i = c - 1, 0
    for a_ in accents(k):                                                # elle marque un mot appuyé, puis tient la pose jusqu'au suivant
        if a_ < der + .85 or a_ < c + .12: continue
        K += [(a_ - .06, K[-1][1]), (a_ + .14, base + 1.7 * amp * (1, -.5, .6, -.9)[i % 4])]; der = a_; i += 1
    K += [(max(K[-1][0] + .3, fin_de(k) + .05), K[-1][1])]; K.append((K[-1][0] + .35, base)); return lambda v: cles(v, *K)
def buste(k, c, amp=1.):
    A_ = accents(k)[::2] if k else []; K = [(c, 0.)] + [(a_ + .1, amp * (.9 if i % 2 == 0 else -.6)) for i, a_ in enumerate(A_) if a_ + .1 > c + .1]; K.append((K[-1][0] + 1., .2 * amp)); return lambda v: cles(v, *K)
def suite_bras(seq, k=None, battement=(4, 3, 10, 3, 13), nerf=1.):
    """seq : [(instant, pose)] → images clés du bras : élan, dépassement, retour, puis petits battements sur les mots appuyés"""
    v = lambda p: np.array(p, float); K = [(seq[0][0], v(seq[0][1]))]; bt = v(battement) * nerf; ac = accents(k) if k else []
    for i, (t0, p) in enumerate(seq):
        p = v(p); fin = seq[i + 1][0] if i + 1 < len(seq) else 1e9
        if i:
            a_ = v(seq[i - 1][1]); d = p - a_; grand = min(1., np.abs(d[2:]).max() / 60 + .2); K += [(t0, K[-1][1] if K[-1][0] < t0 - .3 else a_), (t0 + .10, a_ - .07 * d)]; K += [(t0 + .22 + .14 * grand, p + .13 * d * np.array([1, .4, 1, .4, 1])), (t0 + .38 + .16 * grand, p - .05 * d), (t0 + .60 + .12 * grand, p)]
        s = 1; der = K[-1][0]
        for a_ in ac:
            if a_ < der + .12 or a_ > fin - .22: continue
            K += [(a_ + .02, p - .35 * s * bt), (a_ + .17, p + s * bt)]; s = -s * .85 if abs(s) > .6 else (1 if s < 0 else -1); der = a_ + .17
        if der > t0 + .1 and k and i == len(seq) - 1: K.append((max(der + .45, fin_de(k) + .15), p))
    out = [K[0]]
    for a_, p in K[1:]:
        if a_ > out[-1][0] + .035: out.append((a_, p))
    return [(a_, tuple(p)) for a_, p in out]
def decale_bras(c, dx, dy=0.):
    """même geste, poignet déplacé de (dx, dy) : mêmes longueurs, coude du même côté"""
    a1, l1, a2, l2, ah = c; R_ = math.radians; x, y = l1 * math.cos(R_(a1)) + l2 * math.cos(R_(a2)) + dx, l1 * math.sin(R_(a1)) + l2 * math.sin(R_(a2)) + dy; d = min(max(math.hypot(x, y), abs(l1 - l2) + 1), l1 + l2 - 1); b = math.atan2(y, x)
    s = 1 if math.sin(R_(a2 - a1)) >= 0 else -1; u = math.acos((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)); n1 = b - s * u; n2 = math.atan2(d * math.sin(b) - l1 * math.sin(n1), d * math.cos(b) - l1 * math.cos(n1)); pres = lambda n, a: a + (math.degrees(n) - a + 180) % 360 - 180
    return (pres(n1, a1), l1, pres(n2, a2), l2, ah)
def main_de(seq, t, noms, d=.12):
    """main dessinée au bout du bras : celle de la pose visée, juste après le départ du geste"""
    r = noms[0]
    for (t0, _), n in zip(seq, noms):
        if t >= t0 + d: r = n
    return r
# poses du renard (bras à droite de l'image) ; le bras à gauche suit : croisé ou le long du corps
RD = {"croise": (R0, "r_repos"), "doigt": ((66, 130, 290, 109, 284), "r_doigt"), "haut": ((59, 130, 303, 111, 299), "r_doigt"), "moi": ((76, 130, 322, 107, 315), "r_doigt"), "tele": ((51, 129, 285, 123, 292), "r_doigt"), "paume": ((78, 130, 336, 99, 339), "r_paume"), "ouvre": ((62, 130, 330, 110, 338), "r_paume"), "coeur": ((74, 126, 192, 128, 196), "r_repos"), "bas": (REPOS_R, "r_repos")}
def gauche_renard(seq, t):
    """bras à gauche de l'image : croisé tant que l'autre l'est, puis le long du corps"""
    K = [(seq[0][0], L0 if seq[0][1] == "croise" else (95, 156, 94, 138, 93))]
    for (_, a_), (t0, b_) in zip(seq, seq[1:]):
        if a_ == "croise" != b_: K += [(t0, L0), (t0 + .10, (105, 131, -3, 150, -2)), (t0 + .40, (92, 156, 106, 138, 112)), (t0 + .58, (97, 156, 90, 138, 88)), (t0 + 1.0, (95, 156, 94, 138, 93))]
        elif b_ == "croise" != a_: K += [(t0, (95, 156, 94, 138, 93)), (t0 + .16, (92, 156, 106, 138, 112)), (t0 + .44, (105, 131, -3, 150, -2)), (t0 + .60, L0)]
    return canal(t, K)
# gestes en plus : mains sur les hanches, dans le dos, bras gauche indépendant (RG), assis dans le fauteuil
RD.update({"hanche": ((48, 128, 140, 112, 130), "r_repos"), "dos": ((68, 140, 116, 120, 120), None, "derriere")})
RG = {"corps": ((95, 156, 94, 138, 93), "r_repos"), "croise": (L0, "r_repos"), "hanche": ((132, 128, 40, 112, 50), "r_repos", False), "dos": ((112, 140, 64, 120, 60), None, "derriere"), "ouvre": ((118, 130, 210, 110, 202), "r_paume", True), "paume": ((102, 130, 204, 99, 201), "r_paume", True)}
RD.update({"menton": ((80, 72, 231, 128, 246), "r_repos"), "accoudoir": ((60, 124, 98, 72, 94), "r_repos"), "poche": ((68, 138, 124, 112, 110), None, "derriere")})
RG.update({"accoudoir": ((120, 124, 82, 72, 86), "r_repos"), "poche": ((112, 138, 56, 112, 70), None, "derriere"), "haut": ((121, 130, 237, 111, 241), "r_paume", True)})
RD.update({"genou": ((74, 130, 118, 100, 112), "r_repos")}); RG.update({"genou": ((106, 130, 64, 100, 70), "r_repos"), "moi": ((104, 130, 218, 107, 225), "r_paume", True)})
def main_pose(seq, t, table):
    """(main, miroir, derrière) de la pose visée"""
    return main_de([(a_, None) for a_, _ in seq], t, [table[n][1:] for _, n in seq])
@functools.lru_cache(None)
def menton(corps):
    """main au menton, réglée pour chaque corps : le bout des doigts touche le dessous du museau, jamais la truffe"""
    a, b = pantins.CORPS["renard"]["debout"], pantins.CORPS["renard"][corps]; f = lambda K: np.array(K["ep"][1], float) - np.array(K["cou"], float); d = f(a) - f(b); return decale_bras(RD["menton"][0], d[0], d[1] + 8)
def renard(im, m, z, t, c, seq, k=None, x=None, y=None, e=None, yeux="camera", base=0., amp=1., g=1, fin=None, clin=None, corps="debout", sens=1, gauche=None, devant=None):
    """seq : [(instant, nom de pose)] pour le bras à droite du dessin, gauche : idem pour l'autre bras (sinon il suit) ; k : réplique dite (None : il écoute) ; corps : voir pantins.CORPS ; sens=-1 : il regarde vers la gauche"""
    P = [(a_, menton(corps) if n == "menton" else RD[n][0]) for a_, n in seq]; Rb = canal(t, suite_bras(P, k)); f = tete(k, c, amp, base, g); y_ = "clin" if clin and clin[0] < t < clin[1] else bat(t, c, fin or c + 9, g) and "yeux" or (yeux(t) if callable(yeux) else yeux)
    G_ = (canal(t, suite_bras([(a_, RG[n][0]) for a_, n in gauche], k, (3, 1, 5, 2, 6))), *main_pose(gauche, t, RG)) if gauche else (gauche_renard(seq, t), "r_repos")
    return pantin(im, m, z, "renard", corps, XR if x is None else x, YR if y is None else y, KR if e is None else e, t, G_, (Rb, *main_pose(seq, t, RD)), dit("renard", k, t) if k else "base", y_, buste(k, c)(t), f(t), sens=sens, devant=devant)
# mouton : le téléphone dans une main, l'autre bras joue
import mains as _M
from PIL import ImageFilter
_M.FICHIERS["m_tel"] = ("main_mouton_tel", (70.8, 195), 270)
_M.FICHIERS["m_tel_inv"] = ("main_mouton_tel_inv", (70.8, 195), 270)
def telephone_de(nom):
    """écran du téléphone de l'épisode : zones/main_mouton_tel_<nom>.png (et _inv, à l'endroit quand le mouton est retourné)"""
    _M.FICHIERS["m_tel"] = (f"main_mouton_tel_{nom}", (70.8, 195), 270); _M.FICHIERS["m_tel_inv"] = (f"main_mouton_tel_{nom}_inv", (70.8, 195), 270)
MG = {"tel": (122, 128, 226, 96, 262), "tel_haut": (150, 122, 246, 104, 268), "tel_bas": (108, 132, 200, 84, 236)}
MD = {"haut": ((21, 108, 298, 90, 312), "m_ouverte"), "ouvre": ((30, 108, 318, 92, 334), "m_ouverte"), "montre": ((55, 117, 180, 99, 187), "m_doigt"), "joue": ((53, 112, 215, 98, 224), "m_doigt"), "bas": ((70, 117, 120, 88, 118), "m_ouverte"), "un": ((26, 108, 296, 90, 300), "m_doigt")}
MG_ = lambda n: (MG[n], "m_tel") if isinstance(MG[n][0], (int, float)) else MG[n]
MG.update({"tete": ((150, 122, 246, 104, 300), "m_ouverte", True), "hanche": ((130, 118, 40, 96, 60), "m_dos"), "bas": ((108, 122, 78, 96, 80), "m_dos"), "ouvre": ((150, 108, 222, 92, 206), "m_ouverte", True), "haut": ((159, 108, 242, 90, 228), "m_ouverte", True)})
MD.update({"tete": ((21, 108, 298, 90, 240), "m_ouverte"), "hanche": ((50, 108, 140, 92, 120), "m_ouverte")})
MD.update({"cote": ((80, 116, 90, 92, 90), "m_dos", True), "coeur": ((74, 112, 197, 92, 203), "m_dos", True), "genou": ((74, 112, 118, 88, 112), "m_dos", True)})
MG.update({"cote": ((100, 116, 90, 92, 90), "m_dos"), "genou": ((106, 112, 64, 88, 70), "m_dos"), "coeur": ((106, 112, -17, 92, -23), "m_dos")})
def mouton(im, m, z, t, c, droite, gauche=None, k=None, x=None, y=None, e=None, yeux="base", muet="ferme", base=0., amp=1., g=2, fin=None, oreilles_=0., saut=0., ecran=None, corps="debout", sens=1, devant=None):
    """droite / gauche : [(instant, nom)] ; muet : bouche au repos ; oreilles_ : degrés vers le bas ; corps, sens : voir renard()"""
    gauche = gauche or [(c, "tel")]; P = [(a_, MD[n][0]) for a_, n in droite]; G = [(a_, MG_(n)[0]) for a_, n in gauche]; Rb = canal(t, suite_bras(P, k)); Lb = canal(t, suite_bras(G, k, (3, 1, 5, 2, 6))); f = tete(k, c, amp, base, g); o = retard(f, t); b = dit("mouton", k, t) if k and T[k] - .02 <= t < fin_de(k) else muet(t) if callable(muet) else muet
    ye = bat(t, c, fin or c + 9, g) or (yeux(t) if callable(yeux) else yeux); XX, YY, EE = XM if x is None else x, YM if y is None else y, KM if e is None else e; mg = main_de(G, t, [MG_(n)[1:] for _, n in gauche]); md = main_de(P, t, [MD[n][1:] for _, n in droite])
    if saut > .5 and corps == "debout" and sens > 0: return acteur9(im, m, z, "mouton", XX, YY, EE, t, (Lb, *mg), (Rb, *md), b, ye, buste(k, c, .8)(t), f(t), o - oreilles_, o + oreilles_, saut)
    return pantin(im, m, z, "mouton", corps, XX, YY, EE, t, (Lb, *mg), (Rb, *md), b, ye, buste(k, c, .8)(t), f(t), o - oreilles_, o + oreilles_, sens=sens, devant=devant)

# --------------------------------------------------------------- le filou : le même homme, une casquette différente
@functools.lru_cache(None)
def dessin_chapeau(n):
    """dessin de la tête coiffée ; un petit colis est ajouté sur l'insigne du facteur"""
    b = lire(f"{B1}/nb_vendeur_tete_{n}.png").copy()
    if n != "facteur": return b
    f = 4; g = cv2.resize(b, None, fx=f, fy=f, interpolation=cv2.INTER_CUBIC); M_ = np.float32([[1, .03, 0], [-.05, 1, 0]]); P = lambda q: np.int32([(M_[:, :2] @ np.array(p) * f + np.array([251, 101]) * f) for p in q]); c = 25; A = P([(-c, -c * .5), (0, -c), (c, -c * .5), (c, c * .55), (0, c * 1.05), (-c, c * .55)]); cv2.fillPoly(g, [A], (150, 150, 150), cv2.LINE_AA)
    cv2.fillPoly(g, [P([(-c, -c * .5), (0, -c), (c, -c * .5), (0, 0)])], (205, 205, 205), cv2.LINE_AA); [cv2.polylines(g, [q], z, (8, 8, 8), 4 * f, cv2.LINE_AA) for q, z in ((A, True), (P([(-c, -c * .5), (0, 0), (c, -c * .5)]), False), (P([(0, 0), (0, c * 1.05)]), False))]; return cv2.resize(g, b.shape[1::-1], interpolation=cv2.INTER_AREA)
@functools.lru_cache(None)
def visage_chapeau(chapeau, bouche="base", yeux="base"):
    r = visage("vendeur", bouche, yeux)
    if not chapeau: return r
    x, y, l, h = TETE_NB["vendeur"]; o = lire(f"{B1}/nb_vendeur.png")[y:y + h, x:x + l]; v = accorde(o, cv2.resize(dessin_chapeau(chapeau), (l, h), interpolation=cv2.INTER_AREA)); a = zone_chapeau(chapeau)[..., None]; r = r.copy(); z = r[y:y + h, x:x + l]; z[:] = (z * (1 - a) + v * a).clip(0, 255); return r
@functools.lru_cache(None)
def zone_chapeau(chapeau):
    """partie de la tête prise dans le dessin avec chapeau (le visage reste celui du vendeur, pour les lèvres)"""
    x, y, l, h = TETE_NB["vendeur"]
    if chapeau in LIGNE: return cv2.GaussianBlur(cv2.resize(polygone((640, 640), [(0, 0), (0, LIGNE[chapeau][0][1]), *LIGNE[chapeau], (640, LIGNE[chapeau][-1][1]), (640, 0)]).astype(np.float32), (l, h), interpolation=cv2.INTER_AREA), (0, 0), .5)
    z = np.ones((640, 640), np.float32); z[polygone((640, 640), [(152, 290), (240, 275), (300, 275), (400, 300), (404, 392), (340, 404), (262, 398), (225, 380), (205, 402), (160, 392)])] = 0; return cv2.GaussianBlur(cv2.resize(z, (l, h), interpolation=cv2.INTER_AREA), (0, 0), 1.2)   # conseiller (muet) : tout le dessin au casque, sauf les yeux qui clignent
# bord inférieur du chapeau dans le dessin de 640 × 640, de gauche à droite ; tout ce qui est au-dessus vient du dessin coiffé, le visage reste celui du vendeur
LIGNE = {"facteur": [(60, 246), (101, 246), (109, 257), (125, 259), (160, 257), (205, 253), (240, 251), (268, 250), (300, 245), (340, 231), (370, 218), (389, 211), (405, 204), (420, 207), (440, 221), (455, 239), (470, 259), (475, 272), (479, 278), (500, 270.5), (520, 253), (533, 227), (538, 205), (600, 200)],
         "garde": [(60, 285), (120, 289), (127, 296), (150, 295), (170, 292.5), (200, 291), (240, 291), (280, 294), (305, 297.5), (330, 297), (360, 294), (385, 291), (408, 285), (430, 275), (438, 272), (446, 300), (452, 326), (462, 338), (478, 335), (487, 341), (492, 352), (600, 352)]}
SEULE = {"garde": LIGNE["garde"][:14] + [(441, 267), (448, 275), (458, 277), (470, 291), (474, 303), (478, 308), (489, 298), (493, 277), (496, 258), (492, 243), (530, 215), (600, 200)]}   # contour de la casquette sans les cheveux
CONTOUR_CHAPEAU = {}
def contour_casquette(n):
    """la casquette seule, dans le dessin net du personnage"""
    x, y, l, h = TETE_NB["vendeur"]; k = l / 640; return [(x + a_ * k, y + b_ * k) for a_, b_ in [(LIGNE[n][0][0], 0), *(SEULE.get(n) or LIGNE[n]), (600, 0)]]
@functools.lru_cache(None)
def tete_filou(chapeau, bouche, yeux): c = net_im(visage_chapeau(chapeau, bouche, yeux)); return calque(c, polygone(c.shape, CONTOUR_CHAPEAU.get(chapeau, CONTOUR["vendeur"])), .7)
def creux(G, S, c, d=46, h=0.):
    """creux de la main (point de l'image) : G place le personnage, S est l'épaule, c les angles du bras ; h : hauteur au-dessus"""
    a1, l1, a2, l2, ah = c; D = lambda a, l: np.array([math.cos(math.radians(a)) * l, math.sin(math.radians(a)) * l]); p = np.array(S, float) + D(a1, l1) + D(a2, l2) + D(ah, d); return (G @ np.array([p[0], p[1] - h, 1.]))[:2]
FD = {"ouvre": ((50, 118, -27, 101, -26), "paume", True), "hanche": ((54, 112, 132, 80, 118), "paume", True), "bas": ((82, 118, 70, 101, 72), "paume", True), "salut": ((-45, 104, -105, 100, -128), "paume", True), "haut": ((28, 118, -58, 101, -56), "paume", True)}
FG = {"ouvre": ((150, 118, 205, 101, 203), "paume", False), "doigt": ((160, 118, 214, 104, 216), "doigt", True), "tend": ((148, 118, 192, 104, 192), "paume", False), "recoit": ((110, 118, 192, 100, 190), "paume", False), "bas": ((100, 118, 112, 101, 110), "paume", False), "toc": ((146, 118, 196, 98, 200), "doigt", True), "haut": ((166, 118, 236, 104, 240), "doigt", True)}
def filou(im, m, z, t, c, gauche, droite, k=None, chapeau="facteur", x=800, y=1690, e=.96, muet="base", amp=1., base=0., g=5, fin=None, extra=None, yeux=None):
    PG = [(a_, FG[n][0]) for a_, n in gauche]; PD = [(a_, FD[n][0]) for a_, n in droite]; ng = main_de(PG, t, [FG[n] for _, n in gauche]); nd = main_de(PD, t, [FD[n] for _, n in droite]); f = tete(k, c, amp, base, g); L = canal(t, suite_bras(PG, k)) if extra is None else extra(canal(t, suite_bras(PG, k)))
    X, Y = m(x, y); G = place(X, Y, e * z, SOL_NB["vendeur"]) @ rot(SOL_NB["vendeur"], buste(k, c)(t)); S = ST["vendeur"]
    RR = canal(t, suite_bras(PD, k)); bras_nb(im, G, S, (338, 438), L, ng[1], ng[2], t, 0.); bras_nb(im, G, S, (532, 440), RR, nd[1], nd[2], t, 2.)
    b = dit("humain", k, t) if k and T[k] <= t < fin_de(k) else muet(t) if callable(muet) else muet; pose_calque(im, corps_nb("vendeur"), G); pose_calque(im, tete_filou(chapeau, b, "yeux" if bat(t, c, fin or c + 9, g) == "yeux" else "base"), G @ rot(COU_NB["vendeur"], f(t)))
    if ng is FG["salut"] and 280 < L[4] % 360 < 325: bras_nb(im, G, S, (338, 438), L, ng[1], ng[2], t, 0., main_seule=True)      # la main du salut passe devant la tempe
    if nd is FD["salut"] and 215 < RR[4] % 360 < 260: bras_nb(im, G, S, (532, 440), RR, nd[1], nd[2], t, 2., main_seule=True)
    return G
CD = {"doigt": ((14, 110, -64, 100, -62), "doigt", False), "haut": ((8, 110, -78, 100, -80), "doigt", False), "tend": ((34, 110, -10, 100, -8), "paume", True), "donne": ((74, 110, -16, 96, -12), "paume", True), "bas": ((66, 110, 58, 100, 60), "paume", True), "coeur": ((70, 110, 196, 92, 200), "paume", True)}
def cliente(im, m, z, t, c, droite, k=None, x=330, y=1700, e=.94, muet="base", amp=1., base=0., g=9, fin=None, extra=None):
    P = [(a_, CD[n][0]) for a_, n in droite]; n = main_de(P, t, [CD[n] for _, n in droite]); f = tete(k, c, amp, base, g); b = dit("humain", k, t) if k and T[k] <= t < fin_de(k) else muet(t) if callable(muet) else muet
    return humain(im, m, z, "cliente", x, y, e, t, b, "yeux" if bat(t, c, fin or c + 9, g) == "yeux" else "base", buste(k, c)(t), f(t), None, ((478, 458), canal(t, suite_bras(P, k)), n[1], n[2]))

# --------------------------------------------------------------- salon, télé, quiz, fin : plans communs
CADRES = {}                                                              # cadrages propres à l'épisode : nom → (zoom, x, y)
def salon(t, c, d, qui, zoom=.03):
    """cadrages du salon : « mouton », « renard », « renard_large », « deux »"""
    z, cx, cy = {"mouton": (1.55, 784, 1062), "mouton_serre": (1.62, 814, 1000), "renard": (1.92, 402, 872), "renard_large": (1.42, 432, 770), "deux": (1.04, 574, 860), "quiz": (1.0, 540, 716), **CADRES}[qui]; return vue(z, cx, cy, t, c, d, zoom)
@functools.lru_cache(None)
def titre_ep():
    im = Image.new("RGBA", (W, 330)); d = ImageDraw.Draw(im); y = 96
    for txt, sz, col in ((EP["titre"], 104, (255, 212, 59)), (EP["sous"], 58, "white")):
        f = HB.police(HB.OSW, sz); d.text(((W - d.textlength(txt, font=f)) / 2, y), txt, font=f, fill=col, stroke_width=8, stroke_fill=(18, 14, 20)); y += sz * 1.22
    a_ = np.asarray(im, np.float32); return a_[..., 2::-1], a_[..., 3:] / 255
def entre(t, t0, t1, tv, contenu, persos):
    """on allume la télé à tv, puis la caméra entre dans l'écran entre t0 et t1"""
    return traverse(ss(seg(t, t0, t1)), allume(t - tv, contenu), persos)
def sort(t, c, contenu, persos, d=.86): return traverse(1 - ss(seg(t, c + .04, c + .04 + d)), contenu(), persos)
def duo_tele(im, v, z, t, c, seqR, droite, kR=None, kM=None, muet="ferme", yeuxR="base", yeuxM="base", baseM=0., baseR=0., oreilles_=0.):
    mouton(im, v(1), z, t, c, droite, k=kM, x=806, y=1985, e=.92, muet=muet, yeux=yeuxM, base=baseM, oreilles_=oreilles_); renard(im, v(-1), z, t, c, seqR, k=kR, x=262, y=2010, e=.98, yeux=yeuxR, base=baseR)
def quiz(t, c, q, r, question, A_, B_, droite, attente=3., r0=None, persos=None):
    """q : réplique de la question, r : « Réponse B. » ; trois secondes de réflexion"""
    q0 = fin_de(q) + .08; r0 = T[r]; im, m, z = salon(t, c, r0 + 2.2 - c, "quiz", .02); rep = t >= r0 + .42; kR = q if t < q0 else r if t >= r0 - .05 else None
    if persos: persos(im, m, z, t, c, q0, r0, kR)                          # mise en scène propre à l'épisode
    else:
        seq = [(c, "doigt"), (q0 + .1, "croise"), (r0 - .05, "haut")] if T[q] < c else [(c, "croise"), (T[q] + .02, "doigt"), (q0 + .1, "croise"), (r0 - .05, "haut")]
        renard(im, m, z, t, c, seq, k=kR, yeux=lambda v: "camera" if v < q0 + 1.2 or v > r0 else "sourcil", amp=.8, g=3, fin=r0 + 3)
        mouton(im, m, z, t, c, droite, muet="ferme" if t < r0 + .45 else "o" if t < r0 + .7 else "sourire", g=4, fin=r0 + 3, base=2 if q0 < t < r0 else 0)
    HB.tourne(im, HB.carte(930, 200, (("À TON AVIS ?", 84, HB.ROUGE, 62), (question, 46, HB.ENCRE, 142))), 540, 175 - 330 * (1 - ss(seg(t, c, c + .28))), 1)
    for i, (le, li, d) in enumerate((("A", A_, .55), ("B", B_, .85))):
        e = HB.ressort(seg(t, c + d, c + d + .4)); juste = rep and le == "B"; k = e * (1 + (.10 * math.sin(math.pi * seg(t, r0 + .42, r0 + .72)) if le == "B" else 0)); op = 1 - .62 * ss(seg(t, r0 + .42, r0 + .7)) if le == "A" else 1; HB.tourne(im, HB.reponse(690, 168, le, li, 52, juste), 540, 390 + i * 188, k, 0, op)
    if q0 <= t < q0 + 3 and t < r0: n = int(t - q0); u = t - q0 - n; HB.tourne(im, _rond(str(3 - n)), 952, 480, HB.ressort(min(1, u * 2.6)), 0, 1 - ss(seg(u, .82, 1)))
    return im
@functools.lru_cache(8)
def _rond(txt):
    im, d, k = HB.toile(190, 190); d.ellipse([10 * k, 10 * k, 180 * k, 180 * k], fill=HB.JAUNE + (255,), outline=HB.ENCRE + (255,), width=8 * k); d.text((95 * k, 92 * k), txt, font=HB.police(HB.OSW, 112 * k), fill=HB.ENCRE + (255,), anchor="mm"); return HB.fini(im)
def commentaire(t, c, k, persos=None, cadre_="deux"):
    """« Dis-le en commentaire ! » : renard face à nous, mouton qui salue"""
    im, m, z = salon(t, c, fin_de(k) + .5 - c, cadre_, .02); t2 = mot(k, "Dis-le" if any(w[0].startswith("Dis") for w in MOTS[k]) else "Raconte-le")
    if persos: persos(im, m, z, t, c, t2)
    else:
        renard(im, m, z, t, c, [(c, "croise"), (T[k] - .02, "moi"), (t2 - .02, "paume")], k=k, x=XR - 46, clin=(fin_de(k) - .02, fin_de(k) + .26), g=6)
        mouton(im, m, z, t, c, [(c, "haut")] + [(c + .5 + .42 * i, ("ouvre", "haut")[i % 2]) for i in range(int((fin_de(k) + .4 - c - .5) / .42))], muet="sourire", x=XM - 26, g=8, amp=1.3)
    e = HB.ressort(seg(t, t2 - .06, t2 + .4))
    if e > 0: HB.tourne(im, HB.carte(860, 150, (("DIS-LE EN COMMENTAIRE", 78, HB.ENCRE, 74) if any(w[0].startswith("Dis") for w in MOTS[k]) else ("RACONTE EN COMMENTAIRE", 70, HB.ENCRE, 74),), HB.JAUNE), 540, 250, e, -1.5 + .8 * math.sin(t * 4)); HB.tourne(im, HB.fleche(110, 100, 90, (255, 255, 255)), 540, 400 + 14 * math.sin(t * 7), e)
    return im
def fin(t):
    """« Arrête de suivre les moutons… » : plan de l'épisode 15, le renard seul devant la télé"""
    d = C["fin"] - _B.C["fin"]; u = t - d; return p_fin(u)
FILM_ = set()                                                            # plans en noir et blanc
SCENES_ = {}
def plan_de(t): return [n for n, a_ in PLANS if t >= a_ - 1e-6][-1]
def prepare(plans, noirs):
    """plans : [(nom, début, fonction)] dans l'ordre"""
    for n, d, f in plans: C[n] = d; PLANS.append((n, d)); SCENES_[n] = f
    FILM_.update(noirs); EP["ST"] = HB.SousTitres([(T[k], MOTS[k]) for k in sorted(MOTS, key=T.get)]); EP["titre_fin"] = EP.get("titre_fin", 6.)
def image(t, st=True):
    n = plan_de(t); im = SCENES_[n](t)
    if t < EP["titre_fin"] + .35: c, a_ = titre_ep(); a_ = a_ * (1 - ss(seg(t, EP["titre_fin"], EP["titre_fin"] + .35))); im[:330] = im[:330] * (1 - a_) + c * a_
    if n in FILM_: im = HB.film(im, t)
    if st and not (n == "fin" and t > EP["TOTAL"] - .6): EP["ST"].pose(im, t)
    return im
def planche(ts, sortie, n=6, k=.3):
    vs = [cv2.resize(image(t).clip(0, 255).astype(np.uint8), None, fx=k, fy=k, interpolation=cv2.INTER_AREA) for t in ts]; vs += [np.zeros_like(vs[0])] * (-len(vs) % n); cv2.imwrite(sortie, np.vstack([np.hstack(vs[i:i + n]) for i in range(0, len(vs), n)]), [1, 90])
def story(couv):
    """story : la couverture en vignette, titre et « lien en bio »"""
    n = f"ÉPISODE {EP['num']}"; s = Image.fromarray(couv[..., ::-1]); f = Image.blend(s.resize((1296, 2304)).crop((108, 192, 1188, 2112)).filter(ImageFilter.GaussianBlur(30)), Image.new("RGB", (W, H), (10, 8, 6)), .5); im = np.array(f)[..., ::-1].astype(np.float32)
    HB.tourne(im, HB.carte(420, 92, ((n, 62, (255, 255, 255), 45),), HB.ROUGE), 540, 185, 1); HB.tourne(im, HB.texte(EP["titre"], 132 if len(EP["titre"]) < 15 else 108, (255, 255, 255), 10), 540, 325, 1)
    v = couv[0:1640, :]; v = cv2.copyMakeBorder(cv2.resize(v, (720, int(1640 * 720 / 1080)), interpolation=cv2.INTER_AREA), 14, 14, 14, 14, cv2.BORDER_CONSTANT, value=(255, 255, 255)); c = np.dstack([v.astype(np.float32), np.full(v.shape[:2], 255., np.float32)]); HB.tourne(im, c, 540, 1005, 1, 2.5)
    HB.tourne(im, HB.carte(800, 118, (("NOUVEL ÉPISODE  ·  LIEN EN BIO", 54, HB.ENCRE, 58),), (255, 255, 255), 0, 58), 540, 1690, 1); return im

# --------------------------------------------------------------- plans variés (épisode 35 et suivants)
def dos_tele(im, v, z, t, c, kR=None, kM=None, g=40, inverse=False, echelle=1.):
    """tous deux vus de dos, devant la télé ; celui qui parle marque les mots de la tête ; inverse : le mouton à gauche"""
    a, b = (278, 792) if inverse else (806, 262); fm = tete(kM, c, 1.1, 0, g); fr = tete(kR, c, .9, 0, g + 1)
    pantins.de_dos(im, v(-1 if inverse else 1), z, "mouton", a, 1985, .92 * echelle, t, fm(t) + (2.5 if inverse else -2.5), sens=1); pantins.de_dos(im, v(1 if inverse else -1), z, "renard", b, 2030, 1.0 * echelle, t, fr(t) + (-2 if inverse else 2))

# --------------------------------------------------------------- personnages de la fable : même jeu automatique pour tous
FD.update({"tend": ((32, 118, -12, 104, -12), "paume", True), "doigt": ((20, 118, -34, 104, -36), "doigt", False)}); FG.update({"hanche": ((126, 112, 48, 80, 62), "paume", False), "salut": ((214, 104, 281, 100, 300), "paume", False), "leve": ((152, 118, 238, 101, 236), "paume", False)})
# poing fermé : frapper à une porte (deux temps), tenir une anse ou une poignée bras baissé ou bras levé
FD.update({"frappe": (FD["tend"][0], "poing", False), "frappe2": (FD["haut"][0], "poing", False), "tient": (FD["bas"][0], "poing", False), "lampe": ((58, 118, -16, 98, -10), "poing", False)})
FG.update({"frappe": (FG["tend"][0], "poing", True), "frappe2": (FG["haut"][0], "poing", True), "tient": (FG["bas"][0], "poing", True), "lampe": ((122, 118, 196, 98, 190), "poing", True)})
SALUT = {"passeur": (66, -8), "professeur": (50, -4)}                                  # tête tournée de l'autre côté : la main du salut s'arrête à la tempe, sans cacher l'œil
EP_NB = {"vendeur": ((338, 438), (532, 440)), "cliente": ((338, 462), (478, 458))}      # épaules (à gauche, à droite de l'image)
def jeu_nb(im, m, z, n, t, c, gauche=None, droite=None, k=None, x=540, y=1700, e=.95, muet="base", amp=1., base=0., g=50, fin=None, sens=1, yeux="base", extra=None, corp=None, devant=None, long=1., tenu=None, avant=()):
    """personnage dessiné sans bras (dessins nb_<n>_corps, nb_<n>_tete_*) ; gauche / droite : [(instant, pose de FG / FD)] ; sens=-1 : retourné en entier
    tenu : {0 ou 1: f(im, x, y, k)}, objet dans la main de gauche / de droite, dessiné sous les doigts ; avant : bras (0, 1) qui passent devant le corps"""
    f = tete(k, c, amp, base, g); X, Y = m(x, y); p0 = SOL_NB[n]; G = place(X, Y, e * z, p0)
    if sens < 0: G = G @ np.array([[-1, 0, 2 * p0[0]], [0, 1, 0], [0, 0, 1.]])
    G = G @ rot(p0, buste(k, c)(t) if corp is None else corp)
    def bras_(i, dessus=False):
        seq, table, S = ((gauche, FG, EP_NB[n][0]), (droite, FD, EP_NB[n][1]))[i]
        if not seq: return
        L = lambda v: (v[0], v[1] * long, v[2], v[3] * long, v[4]); P = [(a_, L(decale_bras(table[q][0], *SALUT[n]) if q == "salut" and n in SALUT else table[q][0])) for a_, q in seq]; h = main_de(P, t, [table[q] for _, q in seq]); C_ = canal(t, suite_bras(P, k)); C_ = extra(i, C_) if extra else C_
        if dessus and not (h is table.get("salut") and 280 < (C_[4] if i == 0 else 180 - C_[4]) % 360 < 325): return      # la main du salut passe devant la tempe
        if tenu and i in tenu and not dessus:
            ph = i * 2.; a2 = C_[2] + 1.2 * math.sin(4.9 * t + ph + 1); q = AR.squelette(S, C_[0] + .8 * math.sin(4.1 * t + ph), C_[1], a2, C_[3]); u = AR.dirige(C_[4]); p = q[2] + np.asarray(AR.dirige(a2)) * 12 + np.asarray(u) * 62; tenu[i](im, *(G @ np.array([p[0], p[1], 1.]))[:2], e * z)
        bras_nb(im, G, ST[n], S, C_, h[1], h[2], t, i * 2., main_seule=dessus)
    for i in (0, 1): i in avant or bras_(i)
    b = dit("humain", k, t) if k and T[k] <= t < fin_de(k) else muet(t) if callable(muet) else muet; o = "yeux" if bat(t, c, fin or c + 9, g) == "yeux" else yeux(t) if callable(yeux) else yeux
    pose_calque(im, corps_nb(n), G); devant and devant(im, G)
    for i in (0, 1): i in avant and bras_(i)
    pose_calque(im, tete_nb(n, b, o), G @ rot(COU_NB[n], f(t))); bras_(0, True); bras_(1, True); return G
SIEGE = {"fauteuil": 1315, "pouf": 1392, "tabouret": 1180}                                 # hauteur où l'on s'assoit
MEUBLES = {"fauteuil": dict(ancre=(427, 760), k=1.16, y=1585), "pouf": dict(ancre=(322, 400), k=1.12, y=1632), "tabouret": dict(ancre=(256, 170), k=.95, y=1180)}
@functools.lru_cache(None)
def meuble_net(nom):
    f = f"{ICI}/zones/meuble_{nom}.png"
    if not os.path.exists(f): from corps_regle import decoupe; cv2.imwrite(f, decoupe(cv2.imread(f"{ICI}/brut/meuble_{nom}.png"), False))
    c = cv2.imread(f, cv2.IMREAD_UNCHANGED).astype(np.float32); c[..., :3] *= c[..., 3:] / 255; return c
def meuble(im, m, z, nom, x, y=None, k=None, sens=1):
    """fauteuil ou pouf posé au sol en x"""
    M = MEUBLES[nom]; X_, Y_ = m(x, M["y"] if y is None else y); G = place(X_, Y_, (M["k"] if k is None else k) * z, M["ancre"]); pose_calque(im, meuble_net(nom), G if sens > 0 else G @ np.array([[-1, 0, 2 * M["ancre"][0]], [0, 1, 0], [0, 0, 1.]]))
