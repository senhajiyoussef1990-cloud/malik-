"""Découpe les nouveaux corps (brut/…) : fond blanc, ombre au sol et caisse verte effacés → zones/corps_<qui>_<nom>.png
usage : python corps_regle.py <qui> <nom> <dessin brut> """
import sys, cv2, numpy as np, os
from scipy import ndimage as ndi
ICI = os.path.dirname(os.path.abspath(__file__))
def decoupe(b, caisse=True):
    a = b.astype(int); h = cv2.cvtColor(b, cv2.COLOR_BGR2HSV); vert = (h[..., 0] > 36) & (h[..., 0] < 90) & (h[..., 1] > 60) & (h[..., 2] > 50); lab, n = ndi.label(vert); t = ndi.sum(vert, lab, range(1, n + 1)) if n else []; vert = np.isin(lab, 1 + np.where(np.array(t) > 400)[0]); vert = ndi.binary_dilation(vert, iterations=1) & caisse
    clair = (a.min(2) > 150) & (a.max(2) - a.min(2) < 20)                 # papier et ombre grise
    lab, n = ndi.label(clair | vert); bord = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}; v_ = set(np.unique(lab[vert])) - {0}; fond = np.isin(lab, list(bord | v_))
    # les zones claires fermées (chemise, pochette, chaussettes) restent ; les arêtes de la caisse sont trop fines pour rester
    o = ~fond; gros = ndi.binary_opening(o, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)).astype(bool)); garde = o & ndi.binary_dilation(gros, iterations=4)
    lab, n = ndi.label(garde); t = ndi.sum(garde, lab, range(1, n + 1)); garde = np.isin(lab, 1 + np.where(t > 900)[0]); garde = ndi.binary_fill_holes(garde) & ~fond
    al = cv2.GaussianBlur(garde.astype(np.float32), (0, 0), .8); al = np.clip((al - .35) / .5, 0, 1)
    r = b.astype(np.float32); bd = ndi.binary_dilation(~garde, iterations=3) & garde; g = r[..., 1] - np.maximum(r[..., 0], r[..., 2]); r[..., 1] -= np.clip(g, 0, 255) * bd * caisse        # reflet vert ou blanc du bord ramené au trait
    s = np.clip((r.mean(2) - 110) / 60, 0, 1) * (ndi.binary_dilation(~garde, iterations=2) & garde); al = al * (1 - .9 * s); return np.dstack([r, al * 255]).clip(0, 255).astype(np.uint8)
def vide(b, points):
    """emmanchures ouvertes (zone claire fermée) : effacées avec le blanc du fond ; renvoie le masque à rendre transparent"""
    a = b.astype(int); clair = (a.min(2) > 120) & (a.max(2) - a.min(2) < 40); lab, n = ndi.label(clair); z = np.isin(lab, [lab[y, x] for x, y in points if lab[y, x]]); assert z.sum() < 30000, z.sum(); return ndi.binary_fill_holes(ndi.binary_dilation(z, iterations=2))
def teinte(c, q):
    """ramène le tissu sur la couleur du costume d'origine (celle des manches animées)"""
    ref = cv2.imread(f"{ICI}/zones/nu_{q}.png")
    def m(i): h = cv2.cvtColor(i[..., :3], cv2.COLOR_BGR2HSV); return (h[..., 1] > 60) & (h[..., 2] > 40) & (h[..., 2] < 125) & ((h[..., 0] < 14) | (h[..., 0] > 168)) if q == "renard" else (h[..., 0] > 4) & (h[..., 0] < 17) & (h[..., 1] > 165) & (h[..., 2] > 130)
    A, B = m(ref), m(c) & (c[..., 3] > 250); A[840 if q == "renard" else 900:] = False; g = np.median(ref[A].astype(float), 0) / np.median(c[..., :3][B].astype(float), 0); w = cv2.GaussianBlur(ndi.binary_dilation(B, iterations=2).astype(np.float32), (0, 0), 1.5)[..., None]; o = c.astype(np.float32); o[..., :3] *= 1 + (g - 1) * w; print("teinte", q, g.round(2)); return o.clip(0, 255).astype(np.uint8)
def sans_manches(b, graines, cotes=None, q="mouton"):
    """retire les manches crème du mouton : zone claire partie des points donnés, et son trait extérieur ; le trait qui borde le gilet reste"""
    a = b.astype(int); creme = (a.min(2) > 118) & (a[..., 2] - a[..., 0] < 75); lab, n = ndi.label(creme); S = np.isin(lab, [lab[y, x] for x, y in graines]); assert S.sum() < 150000, "les points tombent dans le fond"
    S = ndi.binary_closing(S, iterations=4); hsv = cv2.cvtColor(b, cv2.COLOR_BGR2HSV); orange = ndi.binary_opening((hsv[..., 1] > 60) & (hsv[..., 2] > 40) & (hsv[..., 2] < 135) & ((hsv[..., 0] < 14) | (hsv[..., 0] > 168)) if q == "renard" else (hsv[..., 0] > 3) & (hsv[..., 0] < 18) & (hsv[..., 1] > 150) & (hsv[..., 2] > 110), iterations=2); garde = ndi.binary_dilation(orange, iterations=9)
    v = b.copy(); v[(ndi.binary_dilation(S, iterations=11) & ~garde) | (S & ~ndi.binary_dilation(orange, iterations=2))] = 255
    if cotes:                                                              # bords du gilet tracés à la main : plus de miettes de manche
        v = coupe_cotes(v, cotes)
    return v
def jambes_pleines(b):
    """mouton en tailleur : la peau des anciens avant-bras, entre les jambes, devient du tissu (pris à côté, un peu plus sombre)"""
    a = b.astype(np.float32); v = a.copy(); h = cv2.cvtColor(b, cv2.COLOR_BGR2HSV); peau = (h[..., 1] < 165) & (h[..., 2] > 95)
    for P, dx, dy in (([(255, 760), (335, 775), (430, 870), (440, 914), (415, 905), (330, 830)], -128, 34), ([(415, 880), (430, 866), (470, 862), (560, 768), (585, 768), (545, 830), (480, 890), (445, 916), (415, 912)], 112, 14)):
        z = np.zeros(b.shape[:2], np.uint8); cv2.fillPoly(z, [np.int32(P)], 1); z = ndi.binary_dilation((z > 0) & peau, iterations=1) & (z > 0); w = cv2.GaussianBlur(z.astype(np.float32), (0, 0), 1.)[..., None]; v = v * (1 - w) + np.roll(a, (-dy, -dx), (0, 1)) * .74 * w
    return v.clip(0, 255).astype(np.uint8)
def coupe_cotes(b, cotes):
    v = b.copy()
    for x0, P in zip((0, b.shape[1]), cotes): z = np.zeros(b.shape[:2], np.uint8); cv2.fillPoly(z, [np.int32([(x0, P[0][1]), *P, (x0, P[-1][1])])], 1); v[z > 0] = 255
    return v
VIDES = {"corps_renard_assis_sb": [(262, 412), (518, 372)], "corps_renard_pouf_sb": [(555, 387)], "corps_renard_pas_sb": [(548, 328)]}
COTES = {"corps_renard_pouf_sb": ([(145, 690), (145, 736)], [(700, 690), (700, 691)]),
         "corps_mouton_reveur_sb": ([(322, 258), (314, 289), (305, 316), (301, 347), (299, 384)], [(523, 254), (513, 285), (505, 316), (505, 347), (509, 376), (522, 397), (547, 409)]),
         "corps_mouton_affale_sb": ([(279, 392), (286, 415), (296, 450), (299, 487), (295, 523), (289, 545), (296, 566)], [(440, 380), (440, 384), (450, 405), (462, 432), (470, 452)]),
         "corps_mouton_tailleur_sb": ([(297, 380), (297, 408), (304, 480), (302, 560), (293, 608), (293, 645)], [(555, 380), (555, 408), (548, 480), (551, 560), (562, 608), (562, 645)]),
         "corps_mouton_assis2": ([(311, 200), (311, 258), (305, 330), (304, 395), (312, 480), (312, 520), (299, 582), (298, 590), (270, 612), (238, 645), (212, 680), (198, 712)], [(541, 200), (541, 254), (546, 330), (549, 395), (545, 480), (548, 520), (566, 578), (570, 598), (598, 640), (622, 676), (638, 715)]),
         "corps_mouton_debout": ([(304, 190), (303, 222), (299, 330), (304, 430), (301, 480), (297, 538)], [(528, 190), (529, 222), (528, 330), (526, 430), (533, 480), (543, 538)])}
COU = {"mouton": (462, 470), "renard": (418, 296)}
# taille du dessin (par rapport à la tête et aux bras) et point du dessin où tombe le pivot du cou
REGLE = {"droit": (.86, (418, 212)), "r_assis": (.80, (386, 318)), "r_appuye": (.86, (408, 232)), "tailleur": (.72, (430, 392)), "assis": (.84, (430, 250)),
         "fente": (.95, (390, 386)), "course": (.95, (402, 336)), "r_tabouret": (.86, (393, 262)), "affale": (1.08, (362, 390)), "reveur": (.90, (401, 256)), "r_pouf": (.83, (400, 308)), "r_pas": (.89, (402, 252))}
MANCHES = {"corps_renard_appuye_sb": [(280, 370), (545, 340), (560, 370), (265, 390), (290, 410)], "corps_mouton_debout": [(265, 400), (250, 600), (250, 645), (575, 400), (595, 580), (598, 645), (250, 677), (598, 677)], "corps_mouton_fente": [(495, 430), (320, 440)], "corps_mouton_course_sb2": [(313, 370), (530, 370)], "corps_renard_tabouret_sb": [(277, 335), (527, 335)]}
if __name__ == "__main__":
    q, n, f = sys.argv[1:4]; b = cv2.imread(f"{ICI}/brut/{f}.png"); b = jambes_pleines(b) if "tailleur" in f else b; b = sans_manches(b, MANCHES[f], COTES.get(f), q) if f in MANCHES else coupe_cotes(b, COTES[f]) if f in COTES else b; c = teinte(decoupe(b), q)
    if f in VIDES: z = vide(b, VIDES[f]).astype(np.float32); c[..., 3] = (c[..., 3] * (1 - cv2.GaussianBlur(z, (0, 0), .8))).astype(np.uint8)
    f_, (ax, ay) = REGLE.get(n if q == "mouton" else "r_" + n, (1., COU[q])); cx, cy = COU[q]; c = c.astype(np.float32); c[..., :3] *= c[..., 3:] / 255; c = cv2.warpAffine(c, np.float32([[f_, 0, cx - f_ * ax], [0, f_, cy - f_ * ay]]), (960, 1440), flags=cv2.INTER_AREA); c[..., :3] /= np.maximum(c[..., 3:] / 255, .02); c = c.clip(0, 255).astype(np.uint8)
    cv2.imwrite(f"{ICI}/zones/corps_{q}_{n}.png", c); ys, xs = np.where(c[..., 3] > 128); print(q, n, "cadre", xs.min(), ys.min(), xs.max(), ys.max())
