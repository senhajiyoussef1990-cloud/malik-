"""Les cous : le corps animé avait un col vide, donc la tête flottait au-dessus. On remet le cou du dessin d'origine dans le col.
P : zone reprise du dessin d'origine (sauf ce qui appartient à la tête) ; S : peau à l'ombre cachée sous le menton (visible seulement quand la tête penche) ;
traits : bords du cou prolongés sous le menton ; plein : la tête emporte déjà le haut du cou, on reprend tout."""
import cv2, numpy as np
NUQUE = {
 "vendeur": dict(P=[(366, 345), (440, 318), (462, 314), (474, 330), (482, 350), (480, 378), (456, 384), (430, 384), (416, 392), (402, 392), (388, 386), (376, 378), (366, 376)], S=[(396, 378), (398, 330), (464, 300), (465, 352), (440, 366), (406, 384)], traits=[[(464, 300), (465, 353)]], ton=205),
 "cliente": dict(P=[(326, 428), (326, 380), (360, 372), (384, 372), (400, 350), (440, 380), (446, 394), (440, 420), (417, 446), (390, 436), (352, 440)], S=[(386, 396), (396, 340), (440, 360), (436, 408), (430, 424), (417, 446), (396, 428)], traits=[], ton=222),
 "petitfils": dict(P=[(352, 420), (352, 380), (384, 352), (440, 330), (470, 345), (482, 392), (470, 400), (430, 400), (412, 420), (404, 470), (386, 470), (384, 420)], S=[(387, 372), (386, 330), (446, 320), (447, 362), (425, 392), (404, 414), (396, 470), (390, 470)], traits=[[(446, 320), (446, 360)]], ton=210),
 "grandmere": dict(P=[(356, 392), (380, 385), (452, 385), (453, 420), (447, 452), (444, 461), (430, 457), (400, 445), (378, 428), (362, 408)], S=[(372, 405), (372, 380), (456, 380), (454, 425), (446, 452), (440, 456), (404, 442), (384, 426)], traits=[], ton=222),
 "danseuse": dict(P=[(390, 318), (440, 318), (452, 330), (460, 350), (455, 368), (440, 384), (400, 388), (372, 380), (370, 368), (388, 348)], S=None, traits=[], ton=235, plein=True),
 "boulangere": dict(P=[(378, 360), (480, 350), (482, 368), (440, 392), (415, 404), (405, 420), (396, 408), (380, 402), (366, 390)], S=[(384, 392), (384, 355), (466, 350), (462, 374), (430, 394), (405, 416), (394, 402)], traits=[], ton=222),
 "facteur": dict(P=[(378, 352), (388, 326), (420, 290), (446, 284), (454, 300), (452, 316), (440, 332), (420, 350), (400, 366), (390, 360)], S=[(384, 350), (388, 322), (404, 300), (449, 284), (449, 314), (430, 338), (400, 362)], traits=[[(449, 280), (449, 312)]], ton=222),
 "inspecteur": dict(P=[(388, 334), (392, 268), (404, 296), (456, 340), (452, 354), (442, 380), (425, 368), (404, 354)], S=[(395, 330), (396, 290), (470, 325), (450, 352), (441, 377), (404, 352)], traits=[[(395, 290), (395, 331)]], ton=226),
}
def masque(f, P, flou=.7): m = np.zeros(f, np.uint8); cv2.fillPoly(m, [np.round(np.array(P) * 16.).astype(np.int32)], 255, cv2.LINE_AA, 4); return cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), flou)[..., None]
def remet(n, corps, origine, contour):
    """corps, origine : calques prémultipliés ; contour : découpe de la tête"""
    if n not in NUQUE: return corps
    N = NUQUE[n]; f = corps.shape[:2]; p = masque(f, N["P"]); o = origine[:f[0]]; r = corps * (1 - p * (1 - o[..., 3:] / 255))      # sans les faux bouts de col là où le dessin d'origine est vide
    if N["S"]:
        s = np.zeros(f + (4,), np.float32); a = masque(f, N["S"]); s[..., :3] = N["ton"]; s[..., 3] = 255; s *= a; t = np.zeros(f, np.uint8)
        for L in N["traits"]: cv2.polylines(t, [np.round(np.array(L) * 16.).astype(np.int32)], False, 255, 6, cv2.LINE_AA, 4)
        t = t[..., None] / 255.; s = s * (1 - t) + np.array([8, 8, 8, 255.]) * t; r = r * (1 - s[..., 3:] / 255) + s
    if not N.get("plein") and contour is not None:      # sans la mâchoire (elle bouge avec la tête), mais le cou passe un peu dessous : pas de fente
        h = np.zeros(f, np.uint8); cv2.fillPoly(h, [np.int32(contour)], 255); h = cv2.erode(h, np.ones((7, 7), np.uint8)); p = p * (1 - cv2.GaussianBlur(h.astype(np.float32) / 255, (0, 0), .8)[..., None])
    o = o * p; return (r * (1 - o[..., 3:] / 255) + o).astype(np.float32)
LISERE = {"vendeur": [(532, 470)], "passeur": [(300, 440)], "boulangere": [(520, 470)], "professeur": [(300, 400)], "inspecteur": [(300, 400)], "marieuse": [(300, 440), (500, 400)]}      # vêtements sombres : pas de liseré clair au bord de l'emmanchure
def sans_lisere(n, c, r=130):
    f = c.shape[:2]; a = c[..., 3]; lum = c[..., :3].max(2) / np.maximum(a / 255, .05); clair = ((a > 40) & (lum > 150)).astype(np.uint8); vide = cv2.dilate((a < 40).astype(np.uint8), np.ones((5, 5), np.uint8)); z = np.zeros(f, np.uint8)
    for x, y in LISERE[n]: cv2.circle(z, (x, y), r, 1, -1)
    nb, L, st, _ = cv2.connectedComponentsWithStats(clair & z, connectivity=8); g = np.zeros(f, np.uint8)
    for i in range(1, nb):
        if st[i, 4] < 1800 and (vide[L == i] > 0).mean() > .25: g[L == i] = 1
    g = cv2.GaussianBlur(cv2.dilate(g, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), .7)[..., None]; return c * (1 - np.clip(g * 1.3, 0, 1))
def sans_fils(c, centres, r=95, k=9):
    """efface les traits isolés qui dépassent autour des emmanchures (contour vide de l'ancienne manche, pointes)"""
    a = (c[..., 3] > 90).astype(np.uint8); o = cv2.dilate(cv2.morphologyEx(a, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))), np.ones((3, 3), np.uint8)); z = np.zeros(a.shape, np.uint8)
    for x, y in centres: cv2.circle(z, (int(x), int(y)), r, 1, -1)
    g = cv2.GaussianBlur((z & (1 - o)).astype(np.float32), (0, 0), .6)[..., None]; return c * (1 - np.where(z[..., None] > 0, np.clip(g * 1.2, 0, 1), 0))
FILS = {"passeur": [(330, 420)], "professeur": [(300, 400)], "inspecteur": [(320, 400)], "boulangere": [(520, 440)], "marieuse": [(330, 420)], "vendeur": [(540, 440)]}
