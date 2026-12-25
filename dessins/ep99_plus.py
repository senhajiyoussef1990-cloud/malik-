"""Épisode 15, version longue : entrée et sortie de la télé sans coupure, nouvelles répliques du salon."""
from ep99_nb import *
L_GRILLE = (119, 130, 206, 80, 195); DOIGT_G = (54, 117, 180, 98, 187)    # le mouton tient le grille-pain ; il le montre du doigt
@functools.lru_cache(4)
def globe():
    """œil qui lit (blanc bombé, sans pupille) et sa pupille"""
    im, d, k = HB.toile(250, 190); d.ellipse([10 * k, 14 * k, 240 * k, 176 * k], fill=(255, 255, 255, 255), outline=HB.ENCRE + (255,), width=8 * k); p, e, k = HB.toile(96, 96); e.ellipse([4 * k, 4 * k, 92 * k, 92 * k], fill=(126, 74, 36, 255), outline=HB.ENCRE + (255,), width=6 * k); e.ellipse([26 * k, 26 * k, 70 * k, 70 * k], fill=HB.ENCRE + (255,)); e.ellipse([28 * k, 22 * k, 48 * k, 42 * k], fill=(255, 255, 255, 255)); return HB.fini(im), HB.fini(p)

# --------------------------------------------------------------- la caméra traverse l'écran (q = 0 : salon et télé ; q = 1 : la fable occupe toute l'image)
EX, EY = (ECRAN[0] + ECRAN[2]) / 2 * KT, (ECRAN[1] + ECRAN[3]) / 2 * KT; Z1 = W / ((ECRAN[2] - ECRAN[0]) * KT)
def traverse(q, contenu, persos):
    """contenu : image de la fable en cours (ou None : télé éteinte) ; persos(im, vue, zoom) : renard à gauche, mouton à droite ; plus proches, ils sortent du cadre plus vite que la télé"""
    z = Z1 ** q; im, m = cadre_nb(tele(), z, 540 + (EX - 540) * q, 930 + (EY - 930) * q)
    if contenu is not None: im = dans_ecran(im, m, z, contenu, z / Z1, ss(seg(q, .66, 1.)))
    if q < .985:
        zp = z ** 2.7; X0, Y0 = m(EX, EY); persos(im, lambda s: (lambda x, y: ((x - EX) * zp + X0 + s * 560 * q * q, (y - EY) * zp + Y0)), zp)
    return im
def allume(u, contenu):
    """l'écran s'allume : trait blanc, neige, puis l'image (déjà animée)"""
    if u < 0: return None
    if u < .13: n = np.full((H, W, 3), 26, np.float32); n[np.abs(np.arange(H) - 960) < 6 + 900 * (u / .13) ** 3] = 250; return n
    n = neige(u + 7) if u < .42 else None; o = ss(seg(u, .26, .42))
    return n if o <= 0 else contenu() if n is None else n * (1 - o) + contenu() * o
def duo(im, vue_, z, t, L, Rr, main_r, yr, br, fr, cr, Rm, main_m, mir, ym, bm, fm, cm, om=None, Lr=None):
    """renard et mouton devant la télé (mêmes places qu'au plan final)"""
    r = om or (0, 0); acteur(im, vue_(1), z, "mouton", 838, 1985, .92, t, (L, "m_grille"), (Rm, main_m, mir), bm, ym, cm, fm, *r); acteur(im, vue_(-1), z, "renard", 262, 2010, .98, t, (Lr or (95, 156, 94, 138, 93), "r_repos"), (Rr, main_r), br, yr, cr, fr)

def p_allons(t):
    """« Allons voir pourquoi » : le renard montre la télé, elle s'allume, on entre dedans"""
    s = lambda x: T["o02b"] + x; c = C["allons"]; q = ss(seg(t, 13.50, RONDS)); nb = allume(t - 13.02, lambda: HB.film(p_ronds(t), t))
    def persos(im, v, z):
        Rr = canal(t, [(c, (80, 125, 174, 150, 176)), (s(1.42), (76, 126, 186, 136, 188)), (s(1.72), (44, 128, 276, 128, 282)), (s(1.88), (54, 130, 290, 120, 297)), (s(2.1), (48, 128, 281, 125, 288)), (s(3), (51, 129, 285, 123, 292))])
        f = tenue(lambda v_: cles(v_, (c, 0), (s(1.4), -3), (s(1.75), 5), (s(2.1), 1), (s(2.5), 4), (s(3.2), 2)), c); g = tenue(lambda v_: cles(v_, (c, 2), (s(1.5), 0), (s(1.9), -6), (s(2.3), -3), (s(3), -7)), c); o = retard(g, t)
        Lr = canal(t, [(c, L0), (s(1.42), (105, 131, -3, 150, -2)), (s(1.7), (92, 156, 106, 138, 112)), (s(1.9), (97, 156, 90, 138, 88))])
        duo(im, v, z, t, L_GRILLE, Rr, "r_repos" if Rr[2] < 250 and t < s(1.62) else "r_doigt", "yeux" if paupiere(t, s(2.35)) else "base", dit("renard", "o02b", t), f(t), cles(t, (c, 0), (s(1.7), 1.2), (s(2.4), .5)),
            canal(t, [(c, (70, 117, 120, 88, 118)), (s(1.9), (70, 117, 120, 88, 118)), (s(2.2), (30, 108, 296, 90, 308)), (s(2.5), (24, 108, 288, 90, 298)), (s(3), (29, 108, 296, 90, 308))]), "m_ouverte", False, paupiere(t, s(1.62)) or "base", "o" if t > s(2.0) else "ferme", g(t), cles(t, (c, 0), (s(2.1), -.9), (s(3), -.4)), (o, o), Lr)
    return traverse(q, nb, persos)
def p_sortie1(t):
    """retour au salon : la cliente et ses trois boîtes restent à l'écran, le mouton n'en revient pas"""
    c = C["sortie1"]; q = 1 - ss(seg(t, c + .04, c + .92))
    def persos(im, v, z):
        g = tenue(lambda v_: cles(v_, (c, 0), (c + .5, -3), (c + 1, 3)), c); o = retard(g, t)
        duo(im, v, z, t, L_GRILLE, canal(t, [(c, R0)]), "r_repos", "yeux" if paupiere(t, c + .55) else "base", "base", cles(t, (c, 0), (c + .6, 3), (c + 1, 2)), .3, canal(t, [(c, DOIGT_G)]), "m_doigt", True, "choc", "o", g(t), cles(t, (c, 0), (c + 1, -.8)), (o, o), L0)
    return traverse(q, HB.film(p_cliente(t), t), persos)
def p_entree2(t):
    """deuxième plongée dans la télé : ce qui se passe dans le cerveau"""
    c = C["entree2"]; q = ss(seg(t, c + .16, CERV))
    def persos(im, v, z):
        g = tenue(lambda v_: cles(v_, (c, 3), (c + .4, -4), (c + 1, -6)), c); o = retard(g, t)
        duo(im, v, z, t, L_GRILLE, canal(t, [(c, (60, 130, 300, 114, 305)), (c + .3, (47, 128, 279, 126, 286)), (c + .8, (51, 129, 285, 123, 292))]), "r_doigt", "base", "base", cles(t, (c, 0), (c + .4, 4), (c + 1, 2)), .5, canal(t, [(c, (52, 112, 214, 98, 222)), (c + .6, (55, 112, 218, 98, 228))]), "m_doigt", True, "base", "o", g(t), -.4, (o, o))
    return traverse(q, allume(t - c + .12, lambda: HB.film(p_cerveau(t), t)), persos)
def p_sortie2(t):
    """dernier retour au salon : le mouton a compris"""
    c = C["sortie2"]; q = 1 - ss(seg(t, c + .04, c + .88))
    def persos(im, v, z):
        g = tenue(lambda v_: cles(v_, (c, 0), (c + .5, 4), (c + 1, -2)), c); o = retard(g, t)
        duo(im, v, z, t, L_GRILLE, canal(t, [(c, R0)]), "r_repos", "base", "base", cles(t, (c, 0), (c + .6, 3), (c + 1, 2)), .3, canal(t, [(c, (70, 117, 120, 88, 118))]), "m_ouverte", False, paupiere(t, c + .5) or "base", "ferme", g(t), cles(t, (c, 0), (c + 1, .6)), (o - 6 * seg(t, c + .3, c + .8), o + 6 * seg(t, c + .3, c + .8)), L0)
    return traverse(q, HB.film(p_effet(t), t), persos)

# --------------------------------------------------------------- nouvelles répliques du salon
def p_mais(t):
    """« Oui, mais ça fait neuf euros, pas dix. C'est moins cher, non ? »"""
    c = C["mais"]; s = lambda x: T["o02a"] + x; im, m, z = vue(1.55, 752, 1062, t, c, 3.5)
    G = canal(t, [(c, L_GRILLE), (s(.5), (124, 130, 211, 81, 199)), (s(.9), (117, 130, 203, 80, 192)), (s(1.15), (124, 130, 211, 82, 200)), (s(1.7), L_GRILLE), (s(2.3), (126, 130, 214, 84, 202)), (s(3.1), (119, 130, 206, 80, 195))])
    D = canal(t, [(c, (24, 108, 300, 90, 316)), (s(.06), (18, 108, 288, 90, 300)), (s(.30), (26, 108, 302, 90, 318)), (s(.42), (18, 108, 296, 92, 312)), (s(.72), (61, 117, 171, 100, 178)), (s(.88), (53, 117, 180, 97, 187)), (s(1.0), (57, 117, 185, 107, 192)), (s(1.18), (51, 117, 177, 91, 184)), (s(1.36), (56, 117, 182, 105, 189)), (s(1.6), (52, 117, 178, 93, 185)), (s(1.94), (57, 117, 183, 101, 190)), (s(2.08), (62, 117, 172, 98, 178)), (s(2.38), (12, 108, 286, 90, 294)), (s(2.54), (25, 108, 304, 90, 320)), (s(2.86), (17, 108, 288, 90, 299)), (s(3.05), (25, 108, 303, 90, 319)), (s(3.4), (20, 108, 294, 90, 306))])
    f = tenue(lambda v: cles(v, (c, 0), (s(.1), 3), (s(.4), -4), (s(.8), 2), (s(1.05), 5), (s(1.5), -3), (s(1.7), 3), (s(2.1), 0), (s(2.4), -4), (s(2.75), 2), (s(3.0), 7), (s(3.4), 5)), c); o = retard(f, t); bas = s(.56) < t < s(2.22)
    acteur(im, m, z, "mouton", XM, YM, KM, t, (G, "m_grille"), (D, "m_doigt" if bas else "m_ouverte", bas), dit("mouton", "o02a", t) if t < s(3.14) else "sourire", paupiere(t, s(.36), s(2.02)) or "base", cles(t, (c, 0), (s(.4), -.7), (s(1.1), .8), (s(2.4), -.6), (s(3), .5)), f(t), o, o); return im
def p_croit(t):
    """« C'est ce que ton œil croit. »"""
    c = C["croit"]; s = lambda x: T["o02b"] + x; im, m, z = vue(1.92, 402, 872, t, c, 1.5)
    Rb = canal(t, [(c, R0), (s(-.06), R0), (s(.04), (81, 125, 172, 150, 174)), (s(.32), (68, 130, 338, 112, 334)), (s(.48), (77, 130, 322, 106, 315)), (s(.66), (70, 130, 306, 112, 300)), (s(.84), (77, 130, 320, 106, 314)), (s(1.3), (74, 130, 312, 108, 308))]); Lb = canal(t, [(s(-.06), L0), (s(.04), (105, 131, -3, 150, -2)), (s(.32), (92, 156, 106, 138, 112)), (s(.5), (97, 156, 90, 138, 88)), (s(1.2), (95, 156, 94, 138, 93))])
    f = tenue(lambda v: cles(v, (c, 0), (s(.15), -4), (s(.45), 2), (s(.7), 5), (s(1.0), -1), (s(1.4), 2)), c)
    acteur(im, m, z, "renard", XR, YR, KR, t, (Lb, "r_repos"), (Rb, "r_repos" if Rb[2] < 250 and t < s(.24) else "r_doigt"), dit("renard", "o02b", t), "yeux" if paupiere(t, s(.92)) else "sourcil" if t > s(.5) else "base", cles(t, (c, 0), (s(.1), -.8), (s(.6), 1), (s(1.3), .4)), f(t)); return im
def barre(im, x, y, l, h, e, coul=(40, 44, 206), ep=16):
    """trait rouge qui raye un mot"""
    if e > 0: cv2.line(im, (int((x - l / 2) * 16), int((y + h) * 16)), (int((x - l / 2 + l * e) * 16), int((y + h - 2 * h * e) * 16)), coul, ep, cv2.LINE_AA, 4)
def p_autre(t):
    """« Elle n'a pas vu un centime de différence. Elle a vu un autre prix. »"""
    c = C["autre"]; s = lambda x: T["o08a"] + x; im, m, z = vue(1.42, 432, 770, t, c, 3.8, .03); q = "o08a"
    Rb = canal(t, [(c, R0), (s(-.06), R0), (s(.04), (81, 125, 172, 150, 174)), (s(.30), (62, 130, 304, 107, 300)), (s(.46), (70, 130, 282, 112, 274)), (s(.64), (60, 130, 310, 107, 308)), (s(.84), (69, 130, 284, 112, 277)), (s(1.1), (61, 130, 307, 107, 304)), (s(1.5), (68, 130, 290, 110, 284)), (s(2.1), (66, 130, 294, 109, 288)), (s(2.32), (72, 130, 344, 104, 350)), (s(2.56), (80, 130, 330, 98, 332)), (s(2.86), (74, 130, 346, 102, 351)), (s(3.2), (80, 130, 334, 98, 337)), (s(3.7), (77, 130, 340, 99, 343))])
    Lb = canal(t, [(s(-.06), L0), (s(.04), (105, 131, -3, 150, -2)), (s(.32), (92, 156, 106, 138, 112)), (s(.5), (97, 156, 90, 138, 88)), (s(2.3), (95, 156, 94, 138, 93)), (s(3.5), (97, 156, 90, 138, 89))])
    f = tenue(lambda v: cles(v, (c, 0), (s(.1), -2), (s(.32), 4), (s(.6), -5), (s(.9), 3), (s(1.3), -3), (s(1.9), 0), (s(2.3), -4), (s(2.7), 3), (s(3.05), 6), (s(3.6), 2)), c)
    acteur(im, m, z, "renard", XR, YR, KR, t, (Lb, "r_repos"), (Rb, "r_repos" if Rb[2] < 250 and t < s(.24) else "r_doigt" if t < s(2.2) else "r_paume"), dit("renard", q, t), "yeux" if paupiere(t, s(.55), s(2.05)) else "camera" if t > s(2.2) else "base", cles(t, (c, 0), (s(.3), 1), (s(1.4), -.4), (s(2.5), 1.2), (s(3.6), .5)), f(t))
    e = HB.ressort(seg(t, s(.58), s(.96))); v = ss(seg(t, s(2.12), s(2.36))); HB.tourne(im, HB.texte("1 CENTIME", 132, (255, 255, 255)), 540, 230 - 60 * v, e * (1 - .32 * v), -2, 1 - .35 * v); barre(im, 540, 230 - 60 * v, 560 * (1 - .32 * v), 34, ss(seg(t, s(1.30), s(1.56))))
    if t > s(2.5): HB.tourne(im, HB.texte("UN AUTRE PRIX !", 146), 540, 350, HB.ressort(seg(t, s(2.60), s(3.0))), -2 + 1.0 * math.sin(t * 4))
    return im
def p_illusion(t):
    """« À un centime près, oui. Le reste, c'est de l'illusion. »"""
    c = C["illusion"]; s = lambda x: T["o11b"] + x; im, m, z = vue(1.42, 432, 770, t, c, 3.3, .03); q = "o11b"
    Rb = canal(t, [(c, R0), (s(-.04), R0), (s(.06), (81, 125, 172, 150, 174)), (s(.34), (64, 130, 300, 108, 296)), (s(.52), (71, 130, 286, 111, 280)), (s(.80), (64, 130, 300, 107, 296)), (s(1.02), (72, 130, 284, 112, 278)), (s(1.45), (68, 130, 292, 109, 287)), (s(1.72), (70, 130, 346, 104, 352)), (s(1.95), (80, 130, 330, 98, 332)), (s(2.42), (66, 130, 338, 108, 344)), (s(2.62), (54, 130, 322, 112, 330)), (s(3.1), (60, 130, 328, 108, 335))])
    Lb = canal(t, [(s(-.04), L0), (s(.06), (105, 131, -3, 150, -2)), (s(.36), (92, 156, 106, 138, 112)), (s(.54), (97, 156, 90, 138, 88)), (s(2.0), (95, 156, 94, 138, 93)), (s(3), (97, 156, 90, 138, 89))])
    f = tenue(lambda v: cles(v, (c, 0), (s(.1), 3), (s(.5), -3), (s(.95), 1), (s(1.08), 7), (s(1.3), 1), (s(1.7), -4), (s(2.1), 2), (s(2.5), -3), (s(3.0), 4)), c)
    acteur(im, m, z, "renard", XR, YR, KR, t, (Lb, "r_repos"), (Rb, "r_repos" if Rb[2] < 250 and t < s(.26) else "r_doigt" if t < s(1.6) else "r_paume"), dit("renard", q, t), "yeux" if paupiere(t, s(1.25)) else "camera", cles(t, (c, 0), (s(.4), .9), (s(1.6), -.5), (s(2.6), 1.2)), f(t))
    # le « 9,99 » s'efface comme un mirage, le vrai prix reste
    v = ss(seg(t, s(2.30), s(2.72))); e = HB.ressort(seg(t, s(.10), s(.5))); HB.tourne(im, HB.etiquette("10 €", 170, (232, 74, 60), (255, 246, 226))[0], 540, 270, .7 + .3 * v if v > 0 else 0, -3, v)
    HB.tourne(im, HB.etiquette("9,99 €", 170)[0], 540, 270 - 120 * v, e * (1 + .35 * v), -5 + 1.6 * math.sin(t * 3) + 5 * v, (1 - v) * (1 - .35 * ss(seg(t, s(1.6), s(2.2))) * (.5 + .5 * math.sin(t * 26)))); return im
PRIX_T = (("19,99 €", 205, 600, 86, 0.), ("4,99 €", 545, 480, 96, .16), ("49,99 €", 885, 600, 84, .32), ("799 €", 270, 330, 78, .48), ("2,99 €", 830, 320, 82, .62))
def p_tete(t):
    """« Alors je dois arrondir tous les prix dans ma tête ? »"""
    c = C["tete"]; s = lambda x: T["o15a"] + x; im, m, z = vue(1.42, 752, 960, t, c, 2.7); q = "o15a"
    for i, (tx, x, y, k, d) in enumerate(PRIX_T): HB.tourne(im, HB.etiquette(tx, k)[0], x + 16 * math.sin(t * 2.1 + i * 1.7), y - 90 + 14 * math.sin(t * 2.7 + i * 2.3), HB.ressort(seg(t, s(1.0 + d), s(1.38 + d))), (-7, 3, 6, 4, -5)[i] + 3 * math.sin(t * 2.4 + i))
    D = canal(t, [(c, (24, 108, 300, 90, 316)), (s(.1), (16, 108, 286, 90, 297)), (s(.45), (25, 108, 302, 90, 318)), (s(.72), (56, 112, 208, 98, 216)), (s(1.05), (51, 112, 214, 98, 223)), (s(1.35), (55, 112, 219, 98, 229)), (s(1.7), (50, 112, 212, 98, 220)), (s(2.05), (55, 112, 219, 98, 229)), (s(2.6), (52, 112, 214, 98, 223))]); G = canal(t, [(c, L_GRILLE), (s(.5), (124, 130, 211, 81, 199)), (s(1.5), (117, 130, 203, 80, 192)), (s(2.4), L_GRILLE)])
    f = tenue(lambda v: cles(v, (c, 0), (s(.15), -5), (s(.5), 0), (s(.9), 4), (s(1.3), -3), (s(1.75), 5), (s(2.1), -2), (s(2.5), 6)), c); o = retard(f, t); pr = t > s(.58)
    acteur(im, m, z, "mouton", XM, YM, KM, t, (G, "m_grille"), (D, "m_doigt" if pr else "m_ouverte", pr), dit("mouton", q, t) if t < s(2.3) else "o", paupiere(t, s(.60), s(1.95)) or ("choc" if s(1.1) < t < s(1.9) else "base"), cles(t, (c, 0), (s(.3), -.8), (s(1.2), .6), (s(2.3), -.3)), f(t), o - 4, o + 4); return im

# --------------------------------------------------------------- l'épicier animé (parle, s'étonne, se réjouit, bouge les bras)
ZB["epicier"] = [(380, 274), (440, 266), (470, 256), (592, 262), (592, 385), (380, 385)]
PEAU = manche_nb(243, 204, 10, (40, 38, 25), 5, 25, 3); PEAU.man = [np.float32((246,) * 3), np.float32((214,) * 3)]
TOILE_E = manche_nb(126, 92, 10, (54, 51, 47), 5.5, 52, 17); TOILE_E.man = [np.float32((140,) * 3), np.float32((104,) * 3)]
SANS["epicier_bras"] = [(144, 343), (241, 367), (271, 391), (282, 452), (271, 504), (244, 534), (226, 569), (206, 592), (144, 592)]
EP_G, EP_D = (262, 412), (532, 412)                                       # épaules : près de nous, puis l'autre
@functools.lru_cache(None)
def main_dos():
    """main droite de l'épicier vue de dos (main_epicier.py), trait épaissi puis ramenée à l'échelle du personnage : (calque, poignet, direction)"""
    b = cv2.imread(f"{ICI}/zones/main_epicier_dos.png", cv2.IMREAD_UNCHANGED).astype(np.float32); a, c = b[..., 3], b[..., :3]; e = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    c = cv2.erode(np.where(a[..., None] > 128, c, 244), e); a = cv2.dilate(a, np.ones((3, 3))); a[:16] = 0; k = .42; h = np.dstack([c * a[..., None] / 255, a]); h = cv2.resize(h, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
    return h, (249 * k, 48 * k), 90
def bras_ep(im, G, S, c, nom, mir, t, ph=0., courte=True):
    """avant-bras nu, manche retroussée au coude"""
    a1, l1, a2, l2, ah = c; a1 += .8 * math.sin(4.1 * t + ph); a2 += 1.2 * math.sin(4.9 * t + ph + 1); q = AR.squelette(S, a1, l1, a2, l2); AR.manche(im, G, PEAU, *q, plis=0); g, an, di = main_dos() if nom == "dos" else gant(nom); pose_calque(im, g, G @ AR.cale(an, di, q[2], ah, 1. if nom == "dos" else 1.12, mir))
    if courte: AR.manche(im, G, TOILE_E, *AR.squelette(S, a1, l1 * .45, a1, l1 * .42), plis=0)
@functools.lru_cache(None)
def corps_ep():
    f = f"{B1}/nb_epicier_sansbras.png"; b = lire(f"{B1}/nb_epicier.png").copy()
    if os.path.exists(f): b[:768] = accorde(b[:768], lire(f))
    else: print("manque", f)
    c = net_im(b); return calque(c, ~polygone(c.shape, SANS["epicier_bras"]), .6)
def epicier(im, m, z, x, y, k, t, bouche="base", yeux="base", corp=0., tet=0., L=None, Rr=None):
    """L, Rr = (angles, main, miroir) ; sans bras donnés : mains jointes (dessin d'origine)"""
    if L is None: return humain(im, m, z, "epicier", x, y, k, t, bouche, yeux, corp, tet)
    L = (L[0], "dos" if L[0][4] < 135 else "paume", False)                # bras droit : vers le bas ou devant le tablier on voit le dos de la main ; bras écarté, la paume. Jamais de miroir (ce serait une main gauche)
    X, Y = m(x, y); G = place(X, Y, k * z, SOL_NB["epicier"]) @ rot(SOL_NB["epicier"], corp); bras_ep(im, G, EP_D, *Rr, t, 2.); pose_calque(im, corps_ep(), G); bras_ep(im, G, EP_G, *L, t, 0.); pose_calque(im, tete_nb("epicier", bouche, yeux), G @ rot(COU_NB["epicier"], tet)); return G
def dit_e(k, t, joie=False): b = dit("epicier", k, t); return "rire" if joie and b in ("base", "ferme", "mi") else b
MARTIN = lambda z, cx, cy, t, c, d, zoom=.03: vue_nb(decor_nb("nb_decor_martin", "CHEZ\nMARTIN", ENS_MARTIN, 230), z, cx, cy, t, c, d, zoom)
DUPONT = lambda z, cx, cy, t, c, d, zoom=.03: vue_nb(decor_nb("nb_decor_dupont", "CHEZ\nDUPONT", ENS_DUPONT, 230), z, cx, cy, t, c, d, zoom)
BAS_L = (100, 165, 78, 150, 80); BAS_R = (72, 160, 96, 150, 96)          # bras le long du tablier
ETAGE = ((850, 640), (850, 850), (850, 1060)); RONDS_P = (("1 F", 2.16), ("2 F", 3.04), ("10 F", 3.72))
def p_ronds(t):
    """« L'épicier affiche des prix ronds : un franc, deux francs, dix francs. »"""
    c = C["ronds"]; s = lambda x: T["o04a"] + x; im, m, z = MARTIN(1.05, 545, 955, t, RONDS, 5.7)
    for (x, y), (tx, d) in zip(ETAGE, RONDS_P): HB.tourne(im, prix_nb(tx, 130), x, y, HB.ressort(seg(t, s(d - .02), s(d + .38))), 4 + 1.2 * math.sin(t * 3 + y))
    D = canal(t, [(c, BAS_R), (s(1.90), BAS_R), (s(2.12), (18, 142, -52, 126, -46)), (s(2.45), (8, 142, -34, 132, -28)), (s(2.86), (10, 142, -32, 132, -26)), (s(3.06), (22, 142, -14, 136, -8)), (s(3.5), (20, 142, -16, 134, -11)), (s(3.72), (40, 142, 14, 136, 20)), (s(4.1), (36, 142, 10, 134, 14)), (s(4.6), (38, 142, 12, 134, 17))])
    G = canal(t, [(c, BAS_L), (s(.3), (104, 165, 70, 150, 72)), (s(.7), (126, 165, 24, 140, 20)), (s(1.1), (120, 165, 34, 142, 30)), (s(1.6), (127, 165, 22, 140, 18)), (s(2.2), (118, 165, 40, 142, 36)), (s(4.6), (122, 165, 32, 142, 28))])
    f = tenue(lambda v: cles(v, (c, 0), (c + 1.2, 3), (c + 2.2, -2), (s(.3), 2), (s(.8), -2), (s(1.5), 2), (s(2.2), -5), (s(2.7), -1), (s(3.1), 1), (s(3.4), 3), (s(3.75), 6), (s(4.4), 3)), c)
    epicier(im, m, z, 330, 1530, .80, t, "rire", "yeux" if paupiere(t, c + .9, c + 2.6, s(1.0), s(2.7)) == "yeux" else "rire", cles(t, (c, 0), (s(.6), -.6), (s(2.2), .6), (s(3.8), 1.0), (s(4.5), .5)), f(t), (G, "paume", True), (D, "doigt", False)); return im
def p_curieux(t):
    """« Un jour, il remarque une chose curieuse chez son concurrent » : au premier plan, il voit la foule entrer chez Dupont"""
    c = C["curieux"]; s = lambda x: T["o04b"] + x; im, m, z = DUPONT(1.05, 560, 945, t, c, 3.4)
    f = tenue(lambda v: cles(v, (c, 0), (c + .8, -3), (c + 1.6, 3), (c + 2.4, -3), (c + 3.4, 2)), c)
    humain(im, m, z, "vendeur", 800, 1560, .74, t, "base", "yeux" if paupiere(t, c + 1.3) == "yeux" else "base", 0., f(t), ((338, 438), canal(t, [(c, (150, 118, 205, 101, 203)), (c + .7, (164, 118, 226, 101, 229)), (c + 1.3, (150, 118, 206, 101, 204)), (c + 2.0, (163, 118, 224, 101, 227)), (c + 2.7, (150, 118, 206, 101, 204)), (c + 3.4, (160, 118, 220, 101, 222))]), "paume", False), ((532, 440), canal(t, [(c, (50, 118, -27, 101, -26)), (c + 1.7, (58, 118, -14, 101, -12)), (c + 3.4, (48, 118, -30, 101, -30))]), "paume", True))
    for w, x0, y, k, d, p_ in ((passante, 150, 1665, .74, 0., .84), (passant, -190, 1690, .80, .2, .92), (passante, -560, 1650, .72, .1, .80)): marche(im, m, z, w(), x0, y, k, t, c - d, p_)
    g = tenue(lambda v: cles(v, (c, -7), (s(.5), -5), (s(1.0), 3), (s(1.4), 6), (s(1.9), 1), (s(2.3), 5), (s(2.8), 8)), c); e = ss(seg(t, c - .1, c + .45)); mm = lambda x, y: (x - 240 * (1 - e), y)
    epicier(im, mm, 1., 235, 2230, 1.42, t, "o" if t > s(1.75) else "base", "yeux" if paupiere(t, s(.80), s(1.02)) == "yeux" else "surpris" if t > s(.94) else "base", cles(t, (c, 0), (s(1.0), 1.0), (s(1.9), 2.2), (s(2.8), 1.6)), g(t))
    if t > s(1.6): HB.tourne(im, HB.texte("?!", 230, (255, 255, 255), 14), 560, 760, HB.ressort(seg(t, s(1.66), s(2.06))), 9 + 2 * math.sin(t * 6))
    return im
def p_jaloux(t):
    """« Il écrit 99 centimes au lieu d'un franc… et il vend plus que moi ! »"""
    c = C["jaloux"]; s = lambda x: T["o05a"] + x; im, m, z = MARTIN(1.42, 384, 905, t, c, 4.0); q = "o05a"
    for tx, d, x, y in (("0,99 F", .40, 770, 330), ("1 F", 1.76, 800, 560)): HB.tourne(im, prix_nb(tx, 142 if d < 1 else 120), x, y, HB.ressort(seg(t, s(d), s(d + .38))) * (1 + .12 * math.sin(math.pi * seg(t, s(2.86), s(3.16))) if d < 1 else 1), -5 if d < 1 else 5 + 1.2 * math.sin(t * 3), 1 if d < 1 else 1 - .45 * ss(seg(t, s(2.7), s(3.0))))
    D = canal(t, [(c, BAS_R), (s(-.04), BAS_R), (s(.20), (20, 158, -56, 150, -50)), (s(.42), (6, 158, -38, 156, -30)), (s(.8), (16, 158, -48, 150, -42)), (s(1.2), (8, 158, -38, 156, -31)), (s(1.6), (14, 158, -44, 152, -38)), (s(1.8), (24, 158, -18, 156, -12)), (s(2.2), (20, 158, -24, 154, -18)), (s(2.6), (52, 160, 60, 150, 58)), (s(2.86), (10, 158, -58, 150, -62)), (s(3.1), (18, 158, -46, 150, -48)), (s(3.36), (6, 158, -64, 150, -70)), (s(3.9), (14, 158, -52, 150, -55))])
    G = canal(t, [(c, BAS_L), (s(2.5), (104, 165, 74, 150, 76)), (s(2.68), (128, 158, 160, 140, 165)), (s(2.88), (150, 150, 266, 138, 262)), (s(3.1), (142, 150, 252, 138, 247)), (s(3.36), (153, 150, 270, 138, 267)), (s(3.9), (146, 150, 258, 138, 254))])
    f = tenue(lambda v: cles(v, (c, 0), (s(.1), 3), (s(.4), -4), (s(.9), 2), (s(1.3), -2), (s(1.8), 4), (s(2.3), 6), (s(2.7), 1), (s(2.95), -6), (s(3.3), 3), (s(3.6), -5), (s(3.9), -3)), c)
    epicier(im, m, z, 330, 1530, .80, t, dit_e(q, t), "yeux" if paupiere(t, c + .1, s(1.62), s(2.42)) == "yeux" else "surpris" if t > s(2.66) else "base", cles(t, (c, 0), (s(.4), .6), (s(1.8), 1.0), (s(2.5), .2), (s(2.9), -1.0), (s(3.6), -.5)), f(t), (G, "paume", False), (D, "doigt" if t < s(2.56) else "paume", t >= s(2.56))); return im
def retourne(im, t, t0, x, y, taille, a_, b_, deg):
    """étiquette en gris qui se retourne : ancien prix → nouveau"""
    u = seg(t, t0, t0 + .32); e = prix_nb(a_ if u < .5 else b_, taille); k = max(.03, abs(math.cos(math.pi * u))); e = cv2.resize(e, (max(2, int(e.shape[1] * k)), e.shape[0]), interpolation=cv2.INTER_AREA) if 0 < u < 1 else e; HB.tourne(im, e, x, y, 1 + .18 * math.sin(math.pi * seg(t, t0 + .14, t0 + .52)), deg)
NEUFS = tuple((float(x), float(y), float(k), float(d), float(a_)) for x, y, k, d, a_ in zip(*(lambda g: ([110, 930, 505, 90, 985, 300, 640, 145, 960, 420, 560], [420, 330, 520, 760, 1490, 240, 1450, 1500, 1250, 1640, 780], g.uniform(120, 190, 11), np.sort(g.uniform(0, 1.05, 11)), g.uniform(-18, 18, 11)))(np.random.default_rng(9))))
def p_etiq(t):
    """« L'épicier change toutes ses étiquettes. Partout, des neuf apparaissent. »"""
    c = C["etiq"]; s = lambda x: T["o08b"] + x; im, m, z = MARTIN(1.05, 545, 955, t, c, 4.0)
    for (x, y), a_, b_, d in zip(ETAGE, ("1 F", "2 F", "10 F"), ("0,99 F", "1,99 F", "9,99 F"), (.58, .92, 1.26)): retourne(im, t, s(d), x - (14 if t > s(d) + .16 else 0), y, 114, a_, b_, 4 + 1.2 * math.sin(t * 3 + y))
    D = canal(t, [(c, BAS_R), (s(.30), BAS_R), (s(.52), (4, 142, -46, 128, -40)), (s(.70), (12, 142, -30, 134, -24)), (s(.88), (18, 142, -20, 134, -14)), (s(1.06), (22, 142, -8, 136, -2)), (s(1.24), (34, 142, 8, 136, 14)), (s(1.42), (40, 142, 18, 136, 24)), (s(1.9), (52, 160, 50, 150, 50)), (s(2.2), (34, 150, -78, 146, -82)), (s(2.6), (40, 150, -66, 146, -69)), (s(3.0), (32, 150, -82, 146, -87)), (s(3.8), (37, 150, -72, 146, -76))])
    G = canal(t, [(c, BAS_L), (s(1.8), (104, 165, 72, 150, 74)), (s(1.98), (128, 158, 160, 140, 165)), (s(2.2), (150, 150, 266, 138, 262)), (s(2.6), (142, 150, 252, 138, 247)), (s(3.0), (153, 150, 271, 138, 268)), (s(3.8), (146, 150, 259, 138, 255))])
    f = tenue(lambda v: cles(v, (c, 0), (s(.3), 3), (s(.62), -5), (s(.95), -1), (s(1.3), 4), (s(1.8), 0), (s(2.2), -6), (s(2.6), 2), (s(3.0), -4), (s(3.5), 3)), c); j = t > s(1.7)
    epicier(im, m, z, 330, 1530, .80, t, "ouvert" if s(2.1) < t < s(2.6) else "rire" if t > s(.4) else "base", "yeux" if paupiere(t, s(.12), s(1.62), s(3.1)) == "yeux" else "rire" if t > s(.2) else "base", cles(t, (c, 0), (s(.6), .7), (s(1.4), 1.0), (s(2.2), -1.0), (s(3.0), -.3)), f(t), (G, "paume", False), (D, "doigt" if t < s(1.9) else "paume", t >= s(1.9)))
    for x, y, k, d, a_ in NEUFS: HB.tourne(im, HB.texte("9", int(k), (250, 250, 250), 12), x, y - 10 * math.sin(t * 3 + x), HB.ressort(seg(t, s(2.10 + d), s(2.48 + d))), a_ + 4 * math.sin(t * 4 + y))
    return im
OBJETS = [(236, 905), (528, 868), (846, 742)]                            # étiquettes au-dessus du bocal, de la radio et du gramophone
def dirige_(deg): return np.array(AR.dirige(deg))
def p_prix9(t):
    """« 9,99 F. 99 F. 999 F. » : une étiquette par objet, la caméra glisse de l'un à l'autre"""
    c = C["prix9"]; s = lambda x: T["o09a"] + x; px = cles(t, (c, 384), (s(.6), 386), (s(1.35), 392), (s(1.8), 535), (s(2.4), 545), (s(2.85), 690), (s(4.2), 700)); im, m, z = vue_nb(decor_nb("nb_decor_objets"), 1.42, px, PY9, t, c, 4.4, .02)
    for (x, y), tx, d, k in zip(OBJETS, ("9,99 F", "99 F", "999 F"), (.10, 1.52, 2.64), (104, 112, 122)):
        a_ = s(d); X, Y = m(x, y); v = 1 - ss(seg(t, a_ - .38, a_)); w = ss(seg(t, a_ + .10, a_ + .50)); X += 0; YT = Y - 900 * v          # la main descend l'étiquette, la lâche et remonte
        if t > a_ - .38: HB.tourne(im, prix_nb(tx, k), X, YT, z * .86, -4 + (0 if t < a_ else 7 * math.exp(-3 * (t - a_)) * math.sin((t - a_) * 13)))
        if a_ - .38 < t < a_ + .50:
            q = 1.35; u = dirige_(112); P = np.array([(X + 34) / q, (YT - 232 - 900 * w) / q]); S0 = P - 330 * u; bras_ep(im, np.diag([q, q, 1.]), S0, (112, 165, 112, 165, 104), "doigt", False, t, 0., False); AR.manche(im, np.diag([q, q, 1.]), TOILE_E, *AR.squelette(S0 - 800 * u, 112, 440, 112, 436), plis=0)
    return im
PY9 = 930
def iris(im, t, t0, t1, x=540, y=900, ferme=False):
    """fermeture ou ouverture en rond, comme dans les vieux dessins animés"""
    u = seg(t, t0, t1); r = 1300 * (1 - ss(u) if ferme else ss(u))
    if (ferme and u > 0) or (not ferme and u < 1): yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); im *= np.clip(r - np.hypot(xx - x, yy - y), 0, 1)[..., None]
    return im
def p_joyeux(t):
    """« Un centime de moins, et ils ont l'impression de faire une affaire ! »"""
    c = C["joyeux"]; s = lambda x: T["o09b"] + x; q = "o09b"; im, m, z = MARTIN(1.30, 480, 960, t, c, 3.5)
    HB.tourne(im, prix_nb("0,99 F", 140), 780, 400, HB.ressort(seg(t, s(.10), s(.48))), 5 + 1.4 * math.sin(t * 3.4))
    D = canal(t, [(c, (52, 160, 60, 150, 58)), (s(-.02), (52, 160, 60, 150, 58)), (s(.22), (24, 158, -48, 150, -42)), (s(.46), (12, 158, -34, 156, -27)), (s(.75), (22, 158, -44, 152, -38)), (s(1.1), (16, 158, -36, 154, -30)), (s(1.36), (40, 158, 20, 150, 20)), (s(1.66), (10, 158, -56, 150, -60)), (s(2.0), (20, 158, -42, 150, -44)), (s(2.4), (10, 158, -58, 150, -62)), (s(2.7), (22, 158, -40, 150, -41)), (s(3.3), (14, 158, -52, 150, -55))])
    G = canal(t, [(c, (112, 165, 50, 146, 48)), (s(.3), (122, 165, 30, 142, 26)), (s(1.2), (116, 165, 42, 142, 38)), (s(1.48), (126, 158, 162, 140, 167)), (s(1.68), (149, 150, 264, 138, 260)), (s(2.0), (141, 150, 250, 138, 245)), (s(2.4), (151, 150, 268, 138, 265)), (s(3.3), (145, 150, 256, 138, 252))])
    f = tenue(lambda v: cles(v, (c, 0), (s(.1), 3), (s(.4), -5), (s(.8), 1), (s(1.3), 4), (s(1.7), -5), (s(2.1), 3), (s(2.45), -4), (s(2.8), 5), (s(3.3), 1)), c)
    epicier(im, m, z, 320, 1560, .80, t, dit_e(q, t, True), "yeux" if paupiere(t, s(1.12), s(2.55)) == "yeux" else "rire", cles(t, (c, 0), (s(.4), .7), (s(1.7), -.9), (s(2.5), .5), (s(3.2), -.2)), f(t), (G, "paume", t < s(1.45)), (D, "doigt" if t < s(1.32) else "paume", t >= s(1.32)))
    for w, x0, k, d, p_ in ((passante, 560, .76, 0., .84), (passant, 60, .82, .1, .92)): marche(im, m, z, w(), x0, 1600, k, t, c - d, p_)      # les passants sont plus près de nous que l'épicier : ils passent devant lui
    return iris(im, t, s(3.02), C["magasin"], 380, 830, True)
RAYON = ("4,99 €", "19,99 €", "1,99 €", "49,99 €", "799 €", "2,99 €", "9,99 €", "29,99 €", "0,99 €", "149 €")
def p_magasin(t):
    """« Aujourd'hui encore, presque tous les magasins utilisent cette astuce » : on avance dans l'allée, les prix défilent"""
    c = C["magasin"]; u = t - c; im, m, z = vue_nb(decor_nb("nb_decor_magasin"), 1.04 + .045 * u, 542, 960, t, c, 4.1, 0); L = []
    for i in range(16): v = (u * .23 + i / 16 + .03 * (i % 3)) % 1.; L.append((v, i))
    for v, i in sorted(L):
        cote = 1 if i % 2 else -1; p = v ** 2.1; k = .16 + 1.02 * p; x = 540 + cote * (78 + 560 * p); y = 850 + ((i * 7) % 5 - 2) * (26 + 210 * p); app = HB.ressort(seg(t, c + .30 + .10 * i, c + .66 + .10 * i)); HB.tourne(im, prix_nb(RAYON[i % 10], 100), x, y, k * app, cote * -4 + 2 * math.sin(t * 3 + i), min(1, v * 7) * min(1, (1 - v) * 9))
    return iris(im, t, c, c + .42, 540, 900)
def p_milliers(t):
    """« Elle ne coûte rien au vendeur, et elle trompe notre œil des milliers de fois »"""
    c = C["milliers"]; s = lambda x: T["o10b"] + x; im = rayons(t, 16, 220, 172); m = lambda x, y: (x, y); z = 1.; e2 = seg(t, s(1.62), s(2.04)); v = ss(seg(t, s(1.50), s(1.84)))
    f = tenue(lambda v_: cles(v_, (c, -2), (s(.4), 4), (s(.8), -4), (s(1.2), 3), (s(1.8), -5), (s(2.6), -8), (s(3.6), -5)), c)
    humain(im, m, z, "vendeur", 540, 1890, .86, t, "ferme" if t < s(1.7) else "base", "yeux" if paupiere(t, s(.62), s(2.3)) == "yeux" else "base", 0., f(t), ((338, 438), canal(t, [(c, (120, 118, 150, 101, 152)), (s(.3), (158, 118, 214, 101, 216)), (s(.9), (150, 118, 204, 101, 204)), (s(1.7), (160, 118, 226, 101, 229)), (s(2.4), (154, 118, 214, 101, 216)), (s(3.6), (161, 118, 226, 101, 230))]), "paume", False), ((532, 440), canal(t, [(c, (62, 118, 40, 101, 38)), (s(.3), (46, 118, -34, 101, -36)), (s(.9), (54, 118, -22, 101, -20)), (s(1.7), (44, 118, -46, 101, -48)), (s(2.4), (50, 118, -34, 101, -34)), (s(3.6), (43, 118, -46, 101, -50))]), "paume", True))
    if v < 1: HB.tourne(im, HB.texte("COÛT", 120, (250, 250, 250), 12), 540, 280, HB.ressort(seg(t, s(.22), s(.6))), -3, 1 - v); HB.tourne(im, prix_nb("0 F", 190), 540, 560, HB.ressort(seg(t, s(.52), s(.92))) * (1 - .3 * v), 3 + 1.5 * math.sin(t * 4), 1 - v)
    if e2 > 0:
        a_ = (t - s(1.6)) * 2.5; q = HB.ressort(e2); O = [(math.sin(a_ + i * math.pi / 4), i, a_ + i * math.pi / 4) for i in range(8)]; tour = lambda pr: [HB.tourne(im, prix_nb(RAYON[i], 74), 540 + 400 * q * math.cos(w), 440 + 205 * q * sn, q * (.78 + .26 * sn), 5 * math.cos(w)) for sn, i, w in sorted(O) if (sn > 0) == pr]
        tour(False); g, p = globe(); HB.tourne(im, g, 540, 440, 1.85 * q, 0); HB.tourne(im, p, 540 + 88 * q * math.cos(a_ * 1.5), 448 + 40 * q * math.sin(a_ * 1.5), 1.7 * q); tour(True)
        n = int(9999 * min(1, seg(t, s(2.30), s(3.35))) ** 1.6)
        if n > 0: HB.tourne(im, HB.texte("× " + f"{n:,}".replace(",", " "), 150, (250, 250, 250), 13), 540, 800, HB.ressort(seg(t, s(2.28), s(2.62))), -3)
    return im
def cerveau_nb(im, m, z, x, y, k, t, L, Rr, sorte="", tet=0.):
    X, Y = m(x, y); G = place(X, Y, k * z, (415, 1150)) @ rot((415, 1140), tet * .5); bras_nb(im, G, ST["cerveau"], (175, 560), L, "doigt", True, t, 0); bras_nb(im, G, ST["cerveau"], (690, 560), Rr, "paume", True, t, 2); pose_calque(im, cerveau(sorte), G)
def p_effet(t):
    """« Les chercheurs appellent ça l'effet du chiffre de gauche. Il marche même quand on le connaît. Il faut juste prendre le temps d'arrondir. »"""
    c = C["effet"]; s = lambda x: T["o12a"] + x; r = lambda x: T["o12b"] + x; im = rayons(t); m = lambda x, y: (x, y); z = 1.
    for tx, y, d in (("L’EFFET DU", 190, 1.40), ("CHIFFRE DE GAUCHE", 335, 1.84)): HB.tourne(im, HB.texte(tx, 112, (250, 250, 250), 12), 540, y, HB.ressort(seg(t, s(d), s(d + .38))), -2 + .6 * math.sin(t * 3))
    ex, ey, ty = 540, 610, 165; e, px, my = HB.etiquette("9,99 €", ty, **GRIS); ox = ex - e.shape[1] / 2; k = HB.ressort(seg(t, c + .04, c + .44)); tr = r(2.22); pale = ss(seg(t, r(.14), r(.5))) * (1 - ss(seg(t, r(1.5), r(1.8))))
    if t < tr + .16:
        u = seg(t, tr, tr + .32); kx = max(.03, math.cos(math.pi * u)); q = lambda i: cv2.resize(i, (max(2, int(i.shape[1] * kx)), i.shape[0]), interpolation=cv2.INTER_AREA) if u > 0 else i; HB.tourne(im, q(e), ex, ey, k)
        if pale > 0: HB.tourne(im, HB.etiquette("9,99 €", ty, **GRIS, pale=(196, 196, 196))[0], ex, ey, 1, 0, pale)
    else: u = seg(t, tr, tr + .32); kx = max(.03, -math.cos(math.pi * u)); i = prix_nb("10 €", ty * 1.12 if False else int(ty * 1.12)); i = cv2.resize(i, (max(2, int(i.shape[1] * kx)), i.shape[0]), interpolation=cv2.INTER_AREA) if u < 1 else i; HB.tourne(im, i, ex, ey, 1 + .14 * math.sin(math.pi * seg(t, tr + .16, tr + .54)))
    a_ = 92 * HB.ressort(seg(t, s(2.26), s(2.64))) * (1 - ss(seg(t, r(1.9), r(2.12))))
    if a_ > 2: cv2.ellipse(im, (int(ox + (px[0] + px[1]) / 2), int(ey - 8)), (int(a_ * .82) + 1, int(a_) + 1), 0, 0, 360, (18, 18, 18), 11, cv2.LINE_AA)
    f = tenue(lambda v: cles(v, (c, -2), (s(.4), 3), (s(1.0), -3), (s(1.5), 4), (s(2.0), -2), (s(2.4), 4), (s(2.9), 0), (r(.3), -5), (r(.7), 5), (r(1.1), -4), (r(1.5), 0), (r(2.0), -4), (r(2.4), 5), (r(3), 1)), c)
    L = canal(t, [(c, (150, 120, 232, 110, 236)), (s(1.1), (148, 120, 228, 110, 232)), (s(1.4), (164, 120, 266, 110, 273)), (s(1.8), (152, 120, 244, 110, 249)), (s(2.3), (166, 120, 270, 110, 277)), (r(0), (150, 120, 234, 110, 238)), (r(1.4), (150, 120, 236, 110, 240)), (r(1.7), (165, 120, 262, 110, 269)), (r(2.05), (152, 120, 238, 110, 243)), (r(2.35), (168, 120, 272, 110, 280)), (r(3), (160, 120, 262, 110, 268))])
    D = canal(t, [(c, (30, 118, -50, 100, -52)), (s(1.4), (36, 118, -40, 100, -41)), (s(2.6), (30, 118, -52, 100, -54)), (r(.1), (34, 118, -44, 100, -45)), (r(.4), (-4, 112, -114, 112, -116)), (r(1.2), (-6, 112, -118, 112, -120)), (r(1.6), (32, 118, -46, 100, -48)), (r(2.3), (14, 118, -66, 100, -72)), (r(3), (24, 118, -52, 100, -55))])
    y_ = paupiere(t, s(.7), s(2.5), r(1.30)) == "yeux" or r(.45) < t < r(.62); cerveau_nb(im, m, z, 555, 1760, .80, t, L, D, "_yeux" if y_ else "_ouvert" if s(1.42) < t < s(2.72) or t > r(2.32) else "", f(t)); return im
SCENES.update(allons=p_allons, sortie1=p_sortie1, entree2=p_entree2, sortie2=p_sortie2, mais=p_mais, croit=p_croit, autre=p_autre, illusion=p_illusion, tete=p_tete,
              ronds=p_ronds, curieux=p_curieux, jaloux=p_jaloux, etiq=p_etiq, prix9=p_prix9, joyeux=p_joyeux, magasin=p_magasin, milliers=p_milliers, effet=p_effet)
FILM |= {"ronds", "curieux", "jaloux", "etiq", "prix9", "joyeux", "magasin", "milliers", "effet"}
