"""Fable en noir et blanc de l'épisode « Le prix en 99 » : personnages animés et plans vus à la télé."""
from essai3 import *
import habillage as HB, marche as MA, cous
def modele(c, f=.16):
    """volume : bord droit et bas légèrement ombrés, blanc pur ramené à un blanc de papier"""
    al = c[..., 3] / 255; o = np.clip(al - AR.decale(al, -26, -20), 0, 1); o = cv2.GaussianBlur(o, (0, 0), 9) * al; v = c.copy(); v[..., :3] = np.minimum(v[..., :3], 243 * al[..., None]) * (1 - f * o[..., None]); return v
def bouche_fuites(b, r=3):
    """le fond n'entre pas dans le dessin par une ouverture du trait plus étroite que 2 r pixels : ces zones deviennent un blanc très légèrement gris, que le détourage garde"""
    from scipy import ndimage as ndi
    a = b.astype(np.int16); clair = (a.min(2) >= 233) & (a.max(2) - a.min(2) < 16); e = np.pad(clair, r + 1, constant_values=True); e = ndi.binary_erosion(e, iterations=r)[r + 1:-r - 1, r + 1:-r - 1]; lab, n = ndi.label(e); bord = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    fond = ndi.binary_dilation(np.isin(lab, list(bord)), iterations=r + 3, mask=clair); v = b.copy(); v[clair & ~fond] = 231; return v, clair & ~fond
SERRE = set()                                                            # personnages au trait ouvert : détourage serré
def net_im(b, trous=(), serre=False):
    if not serre: return modele(detoure(b, list(trous), None, vides=False))
    v, z = bouche_fuites(b); c = detoure(v, list(trous), None, vides=False); k = z & (c[..., 3] > 250); c[k, :3] = np.minimum(b[k], 250); return modele(c)
@functools.lru_cache(None)
def net(nom, trous=()):
    """dessin en gris sur fond blanc → calque (les visages blancs restent pleins)"""
    return net_im(lire(f"{B1}/{nom}.png"), trous)
def coupe(nom, pol, trous=(), flou=.6): c = net(nom, trous); return calque(c, polygone(c.shape, pol), flou)
def etat(r, clair, ombre, trait, ep=5, man=None, r_man=None, l_man=2):
    """style d'une jambe / manche en gris"""
    g = lambda v: (v, v, v); return AR.Style(g(clair), g(ombre), g(min(255, clair + 22)), g(trait), r, ep, tuple(map(g, man or (clair, ombre))), r_man or r[2], l_man, 3)
@functools.lru_cache(None)
def passante():
    c = coupe("nb_passante", [(0, 0), (832, 0), (832, 969), (641, 971), (577, 1006), (502, 1031), (430, 1039), (348, 1027), (268, 1002), (207, 964), (117, 893), (0, 893)], ((600, 655),)); s = coupe("nb_passante", [(540, 1088), (560, 1092), (580, 1086), (594, 1074), (600, 1045), (625, 1044), (660, 1022), (700, 1020), (726, 1045), (690, 1092), (610, 1132), (560, 1154), (543, 1130)])
    return MA.Marcheur(c, (390, 800), 135, 155, etat((34, 29, 21), 246, 205, 18), (s, (572, 1070), -34, (562, 1148), (704, 1046)), 10, .92)
@functools.lru_cache(None)
def passant():
    c = coupe("nb_passant", [(0, 0), (832, 0), (832, 745), (512, 738), (500, 744), (430, 748), (370, 746), (378, 790), (421, 808), (375, 990), (268, 977), (103, 872), (0, 872)]); s = coupe("nb_passant", [(530, 1092), (555, 1090), (583, 1062), (594, 1034), (615, 1034), (640, 1024), (660, 1002), (692, 1003), (699, 1018), (662, 1076), (602, 1114), (562, 1152), (538, 1125)])
    return MA.Marcheur(c, (430, 712), 180, 178, etat((57, 48, 38), 66, 44, 16), (s, (560, 1058), -42, (562, 1148), (690, 1030)), 8, .95)

# --------------------------------------------------------------- mains gantées et manches
@functools.lru_cache(None)
def gant(nom):
    """(calque, poignet, direction) : paume ouverte du vendeur, doigt pointé de la cliente"""
    if nom == "poing":                                                   # poing fermé (main gauche, côté paume) : trait épaissi, puis mis à la taille des autres mains
        b = lire(f"{B1}/nb_main_poing_1.png").copy(); b = cv2.erode(b, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))); b[470:474, 182:334] = 0; b[474:] = 255; c = net_im(b); P = [(90, 30), (420, 30), (420, 364), (334, 384), (258, 392), (182, 384), (90, 364)]
        c = calque(c, polygone(c.shape, P), .8); c = c.copy(); c[..., :3] *= .97; return cv2.resize(c, None, fx=.35, fy=.35, interpolation=cv2.INTER_AREA), (258 * .35, 384 * .35), -90
    if nom == "dos":                                                     # main droite vue de dos, doigts vers le bas
        c = cv2.imread(f"{ICI}/zones/main_epicier_dos.png", cv2.IMREAD_UNCHANGED).astype(np.float32); a = c[..., 3:]; c = np.dstack([cv2.erode(np.where(a > 128, c[..., :3], 244), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))), cv2.dilate(a, np.ones((3, 3)))]).astype(np.float32); c[:10, :, 3] = 0; c[..., :3] *= c[..., 3:] / 255; k = .30; return cv2.resize(c, None, fx=k, fy=k, interpolation=cv2.INTER_AREA), (180 * k, 26 * k), 88
    if nom == "poingdos":                                                # poing droit vu de dos, bras baissé
        b = lire(f"{B1}/nb_main_poingdos_3.png").copy(); b = cv2.erode(b, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))); b[126:131, 180:324] = 0; b[:126] = 255; c = net_im(b); c = calque(c, polygone(c.shape, [(70, 126), (440, 126), (440, 490), (70, 490)]), .8).copy(); c[..., :3] *= .97; k = .33; return cv2.resize(c, None, fx=k, fy=k, interpolation=cv2.INTER_AREA), (252 * k, 140 * k), 90
    if nom == "paume": return coupe("nb_vendeur", [(18, 382), (125, 378), (150, 412), (159, 440), (157, 452), (150, 470), (145, 481), (138, 485), (105, 482), (80, 470), (34, 444), (18, 424)]), (150, 464), 203
    return coupe("nb_cliente", [(612, 262), (625, 256), (642, 268), (686, 222), (706, 226), (710, 246), (684, 280), (700, 284), (714, 304), (714, 320), (698, 332), (688, 346), (672, 357), (660, 362), (640, 354), (624, 343), (614, 320)]), (647, 352), -65
def raye(b, l, pas=25, ep=3):
    """tissu rayé (rayures dans le sens de la manche)"""
    a = np.full((64, pas * 4, 3), b, np.float32); x = np.arange(pas * 4) % pas; a[:, (x >= 6) & (x < 6 + ep)] = l; return cv2.GaussianBlur(a, (0, 0), .7) + np.random.default_rng(3).normal(0, 3, (64, pas * 4, 1)).astype(np.float32)
def manche_nb(clair, ombre, trait, r, ep, r_man, l_man, tissu=None): g = lambda v: (v, v, v); return AR.Style(g(clair), g(ombre), g(clair + 26), g(trait), r, ep, (g(246), g(196)), r_man, l_man, 8, tissu=tissu)
ST = {"vendeur": manche_nb(112, 74, 10, (37, 37, 33), 5, 30, 9, raye(108, 158)), "cliente": manche_nb(92, 66, 8, (39, 38, 30), 5.5, 30, 13), "cerveau": manche_nb(14, 8, 4, (15, 15, 15), 2, 24, 12)}
def main_nb_juste(nom, mir, ah):
    """jamais une main à l'envers : bras baissé, main sur la hanche ou ramenée devant soi → on voit le dos de la main ; bras tendu vers l'extérieur ou levé → la paume
    main droite (bras à gauche de l'image) : paume sans miroir, poing en miroir ; main gauche : l'inverse"""
    if nom == "doigt" and 50 < ah % 360 < 130: return "dos", not mir      # le bras part d'en bas : la main reste détendue, l'index sort en montant
    if nom not in ("paume", "poing"): return nom, mir
    droite = (nom == "paume") != bool(mir); v = (ah if droite else 180 - ah) % 360
    if 135 < v < 325: return nom, mir
    return "dos" if nom == "paume" else "poingdos", not droite
def bras_nb(im, G, st, S, c, nom, mir, t, ph=0., seul=False, k=1., main_seule=False):
    a1, l1, a2, l2, ah = c; a1 += .8 * math.sin(4.1 * t + ph); a2 += 1.2 * math.sin(4.9 * t + ph + 1); q = AR.squelette(S, a1, l1, a2, l2); main_seule or AR.manche(im, G, st, *q)
    if not seul: nom, mir = main_nb_juste(nom, mir, ah); g, an, di = gant(nom); pose_calque(im, g, G @ AR.cale(an, di, q[2] + AR.dirige(a2) * (st.l_man - 3), ah, k, mir))

# --------------------------------------------------------------- têtes et corps des humains
TETE_NB = {"vendeur": (228, 16, 400, 400), "cliente": (180, 60, 416, 416), "epicier": (220, 40, 400, 400)}
COU_NB = {"vendeur": (415, 352), "cliente": (405, 392), "epicier": (430, 372)}; SOL_NB = {"vendeur": (415, 1160), "cliente": (420, 1144), "epicier": (430, 1158)}
ZB = {"vendeur": [(300, 262), (470, 262), (470, 372), (330, 372), (300, 330)], "cliente": [(424, 306), (530, 306), (530, 390), (424, 390)]}
ZY = {"vendeur": [(300, 158), (460, 158), (460, 262), (300, 262)], "cliente": [(365, 212), (545, 212), (545, 304), (365, 304)], "epicier": [(400, 135), (585, 135), (585, 262), (400, 262)]}
CONTOUR_ = {"vendeur": [(200, 0), (600, 0), (600, 290), (512, 303), (494, 301), (485, 295), (477, 311), (467, 324), (442, 348), (414, 371), (402, 378), (385, 376), (366, 370), (355, 357), (352, 339), (343, 323), (328, 304), (312, 299), (200, 299)],
            "cliente": [(150, 0), (600, 0), (600, 330), (560, 350), (540, 380), (520, 387), (498, 392), (470, 404), (440, 406), (415, 398), (398, 390), (386, 382), (371, 372), (372, 385), (366, 394), (355, 398), (345, 403), (338, 409), (300, 409), (270, 396), (230, 386), (150, 386)],
            "epicier": [(240, 0), (700, 0), (700, 312), (556, 323), (541, 346), (527, 355), (510, 369), (484, 385), (455, 390), (428, 388), (398, 377), (362, 354), (341, 330), (328, 307), (324, 291), (323, 282), (300, 264), (240, 264)]}      # têtes découpées au ras du menton
CONTOUR = {n: P for n, P in CONTOUR_.items() if os.path.exists(f"{B1}/nb_{n}_corps.png")}
FERMES = {"macon", "passeur"}                                            # dessinés bouche fermée : la bouche ouverte vient de nb_<n>_tete_base
GRANDES = {"danseuse"}                                                    # bouche ouverte redessinée plus grande : nb_<n>_tete_base
@functools.lru_cache(None)
def visage(n, bouche="base", yeux="base"):
    """dessin complet avec la bouche et les yeux voulus"""
    b = lire(f"{B1}/nb_{n}.png").copy(); x, y, l, h = TETE_NB[n]; o = b[y:y + h, x:x + l].copy(); r = b.astype(np.float32)
    for e, zone in ((bouche, ZB.get(n)), (yeux, ZY[n])):
        f = f"{B1}/nb_{n}_tete_{e}.png"
        if e == "base" and (zone is not ZB.get(n) or n not in FERMES | GRANDES): continue
        if e == "ferme" and n in FERMES: continue
        if not os.path.exists(f): print("manque", n, e); continue
        v = accorde(o, cv2.resize(lire(f), (l, h), interpolation=cv2.INTER_AREA)); a = cv2.GaussianBlur(polygone(b.shape[:2], zone).astype(np.float32), (0, 0), 2.)[..., None]; p = r.copy(); p[y:y + h, x:x + l] = v; r = r * (1 - a) + p * a
    return r.clip(0, 255).astype(np.uint8)
@functools.lru_cache(None)
def tete_nb(n, bouche="base", yeux="base"): c = net_im(visage(n, bouche, yeux), serre=n in SERRE); return calque(c, polygone(c.shape, CONTOUR[n]), .7) if n in CONTOUR else c
@functools.lru_cache(None)
def corps_nb(n, sorte="corps"):
    b = lire(f"{B1}/nb_{n}.png").copy(); f = f"{B1}/nb_{n}_{sorte}.png"
    if os.path.exists(f):
        d_ = lire(f); h = len(d_); o_ = b[:h].astype(np.float32); v_ = accorde(b[:h], d_)
        if n in RACCORD:                                                  # fondu avec le bas du dessin d'origine, là où les deux se ressemblent
            v_ = v_.astype(np.float32); p_ = (np.abs(cv2.GaussianBlur(v_ - o_, (0, 0), 5)).max(2) < 40).astype(np.float32); a_ = (np.clip((np.arange(h) - h + 150) / 140, 0, 1)[:, None] * cv2.GaussianBlur(cv2.erode(p_, np.ones((9, 9))), (0, 0), 4))[..., None]; v_ = (v_ * (1 - a_) + o_ * a_).clip(0, 255).astype(np.uint8)
        b[:h] = v_
    c = net_im(b, serre=n in SERRE)
    for P in SANS.get(n, ()): c = calque(c, ~polygone(c.shape, P), .6)
    if sorte == "corps" and n in cous.LISERE: c = cous.sans_lisere(n, c)
    if sorte == "corps" and n in cous.FILS: c = cous.sans_fils(c, cous.FILS[n])
    if sorte == "corps" and n in cous.NUQUE: c = cous.remet(n, c, net_im(lire(f"{B1}/nb_{n}.png")), CONTOUR.get(n))      # le cou du dessin d'origine dans le col
    return c
RACCORD = {"fermiere", "veilleur"}
SANS = {"vendeur": ([(547, 401), (541, 412), (533, 426), (526, 444), (522, 466), (522, 482), (527, 496), (533, 504), (541, 509), (565, 509), (565, 401)], [(333, 397), (331, 421), (324, 446), (320, 466), (318, 473), (298, 473), (298, 397)])}      # emmanchures : la manche passe derrière la couture
def humain(im, m, z, n, x, y, k, t, bouche="base", yeux="base", corp=0., tet=0., L=None, R=None, retourne=False, devant=None):
    """L, R = (épaule, angles, main, miroir) ; devant(im, G) : ce qui se dessine entre le corps et la tête"""
    X, Y = m(x, y); G = place(X, Y, k * z, SOL_NB[n]) @ rot(SOL_NB[n], corp)
    for i, B_ in enumerate((L, R)):
        if B_: bras_nb(im, G, ST[n], B_[0], B_[1], B_[2], B_[3], t, i * 2.)
    pose_calque(im, corps_nb(n), G); pose_calque(im, tete_nb(n, bouche, yeux), G @ rot(COU_NB[n], tet))
    if devant: devant(im, G)
    return G

# --------------------------------------------------------------- décors en noir et blanc
@functools.lru_cache(None)
def decor_nb(nom, enseigne=None, coins=None, taille=150, dim=(1100, 520)):
    """décor agrandi (x1,5 de l'image finale pour les zooms), texte peint dans l'enseigne en perspective"""
    b = lire(f"{B1}/{nom}.png").astype(np.float32)
    k = 2.; b = cv2.resize(b, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
    if enseigne:
        Q = np.float32(coins) * k; l, h = dim; im, d, q = HB.toile(l, h, 2); ls = enseigne.split("\n")
        for i, s in enumerate(ls):
            f = HB.police(HB.OSW, taille * q); w = f.getlength(s); T_ = min(1., (l - 90) * q / w); d.text((l * q / 2, h * q * (i + .5) / len(ls)), s, font=HB.police(HB.OSW, int(taille * q * T_)), fill=(16, 16, 16, 255), anchor="mm")
        c = HB.fini(im, 2); M = cv2.getPerspectiveTransform(np.float32([[0, 0], [l, 0], [l, h], [0, h]]), Q); w = cv2.warpPerspective(c, M, (b.shape[1], b.shape[0]), flags=cv2.INTER_AREA); al = w[..., 3:] / (255 if w[..., 3].max() > 1.5 else 1); b = b * (1 - al) + w[..., :3]
    return (78 + b.clip(0, 255) * .66).astype(np.float32), k * 832 / 1085.        # décor adouci : les personnages ressortent
def cadre_nb(D, z, cx, cy):
    """caméra : repère = image finale 1080x1920 à z = 1"""
    b, q = D; s = z / q; M = np.float32([[s, 0, W / 2 - cx * z], [0, s, H / 2 - cy * z]]); im = cv2.warpAffine(b, M, (W, H), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); return im.astype(np.float32), lambda x, y: ((x - cx) * z + W / 2, (y - cy) * z + H / 2)
ENS_DUPONT = ((178, 118), (683, 62), (683, 308), (178, 343))
ENS_MARTIN = ((206, 134), (590, 134), (590, 382), (206, 382))
@functools.lru_cache(None)
def boite(i=0, l=74, h=88):
    """boîte de conserve dessinée"""
    im, d, k = HB.toile(l, h); e = 5 * k; r = 11 * k; x0, x1, y0, y1 = 4 * k, (l - 4) * k, 5 * k, (h - 5) * k; I = (16, 16, 16, 255); g = lambda v: (v, v, v, 255)
    d.ellipse([x0, y1 - 2 * r, x1, y1], fill=g(150), outline=I, width=e); d.rectangle([x0, y0 + r, x1, y1 - r], fill=g(214)); d.rectangle([x0, y0 + r + 13 * k, x1, y1 - r - 9 * k], fill=g(246)); d.rectangle([x1 - 16 * k, y0 + r, x1, y1 - r], fill=g(168))
    for y in (y0 + r + 13 * k, y1 - r - 9 * k): d.arc([x0, y - r, x1, y + r], 0, 180, fill=I, width=3 * k)
    d.line([x0 + e / 2, y0 + r, x0 + e / 2, y1 - r], fill=I, width=e); d.line([x1 - e / 2, y0 + r, x1 - e / 2, y1 - r], fill=I, width=e); d.arc([x0, y1 - 2 * r, x1, y1], 0, 180, fill=I, width=e); d.ellipse([x0, y0, x1, y0 + 2 * r], fill=g(232), outline=I, width=e)
    d.text(((l / 2) * k, (h * .57) * k), "99", font=HB.police(HB.OSW, 25 * k), fill=I, anchor="mm"); return HB.fini(im)
PANIER = [[(116, 698), (142, 707), (160, 720), (185, 731), (205, 737), (240, 746), (290, 756), (320, 758), (350, 752), (362, 744), (380, 758), (362, 800), (342, 862), (280, 878), (220, 868), (136, 828), (116, 730)],
          [(180, 736), (206, 742), (213, 702), (234, 662), (238, 636), (214, 640), (194, 680)], [(287, 760), (314, 762), (317, 700), (307, 646), (228, 618), (234, 660), (262, 682), (292, 684)]]
@functools.lru_cache(None)
def panier():
    """devant du panier, anse et main : ce qui passe devant les boîtes"""
    c = corps_nb("cliente"); m = np.zeros(c.shape[:2], bool)
    for p in PANIER: m |= polygone(c.shape, p)
    return calque(c, m, .6)
@functools.lru_cache(None)
def _angles(): yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); return np.arctan2(yy - 1010, xx - W / 2), np.hypot(yy - 1010, xx - W / 2)
def rayons(t, n=14, clair=222., sombre=186., vit=.10):
    """fond de carton de film muet : rayons qui tournent"""
    a, r = _angles(); v = np.clip(np.sin(a * n + t * vit * n) * (r * .045 + .5) + .5, 0, 1); f = (sombre + (clair - sombre) * v) * (1 - .22 * np.clip(r / 1100, 0, 1) ** 2); return np.repeat(f[..., None], 3, 2).astype(np.float32)
