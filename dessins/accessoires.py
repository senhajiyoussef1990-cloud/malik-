"""Accessoires dessinés au trait, communs aux épisodes : téléphone, SMS, carte bancaire, pièce, tampon, bulle, hameçon, objets découpés. Calques BGRA prémultipliés (comme habillage.py)."""
import functools, math, cv2, numpy as np
import habillage as HB
from habillage import toile, fini, police, OSW, INT, ENCRE
I = ENCRE + (255,)
def _txt(d, k, x, y, t, s, c, f=OSW, a="mm"): d.text((x * k, y * k), t, font=police(f, int(s * k)), fill=tuple(c) + (255,), anchor=a)
@functools.lru_cache(64)
def telephone(l=300, fond=(232, 238, 246), titre=None, nb=False):
    """téléphone vu de face ; l'écran est vide : (calque, (x0, y0, x1, y1) de l'écran)"""
    h = int(l * 2.02); im, d, k = toile(l + 16, h + 16); r = l * .15; e = l * .055; o = 8
    d.rounded_rectangle([o * k, o * k, (o + l) * k, (o + h) * k], r * k, fill=(34, 34, 40, 255), outline=(12, 12, 14, 255), width=int(max(4, l * .02) * k)); b = (o + e, o + e, o + l - e, o + h - e)
    d.rounded_rectangle([v * k for v in b], (r - e * .8) * k, fill=((236,) * 3 if nb else fond) + (255,)); d.rounded_rectangle([(o + l * .36) * k, (o + e * 1.5) * k, (o + l * .64) * k, (o + e * 1.5 + l * .055) * k], l * .03 * k, fill=(20, 20, 24, 255))
    return fini(im), tuple(int(v) for v in b)
@functools.lru_cache(16)
def sms(l=900, nb=False):
    """le message reçu"""
    h = int(l * .47); im, d, k = toile(l + 24, h + 24); o = 12; v = (70, 70, 70) if nb else (214, 34, 34); s = l / 900
    d.rounded_rectangle([o * k, o * k, (o + l) * k, (o + h) * k], 44 * s * k, fill=(255, 255, 255, 255), outline=I, width=int(6 * k)); d.rounded_rectangle([(o + 34 * s) * k, (o + 34 * s) * k, (o + 124 * s) * k, (o + 124 * s) * k], 22 * s * k, fill=((120, 120, 120) if nb else (246, 166, 35)) + (255,), outline=I, width=int(4 * k))
    x, y, c = o + 79 * s, o + 79 * s, 25 * s; d.polygon([(a * k, b * k) for a, b in ((x - c, y - c * .5), (x, y - c), (x + c, y - c * .5), (x + c, y + c * .6), (x, y + c * 1.1), (x - c, y + c * .6))], fill=(255, 246, 226, 255), outline=I); d.line([(a * k, b * k) for a, b in ((x - c, y - c * .5), (x, y), (x + c, y - c * .5), (x, y), (x, y + c * 1.1))], fill=I, width=int(3 * k))
    _txt(d, k, o + 150 * s, o + 62 * s, "LIVRAISON", 46 * s, ENCRE, OSW, "lm"); _txt(d, k, o + 150 * s, o + 108 * s, "SMS · maintenant", 30 * s, (120, 116, 122), INT, "lm")
    _txt(d, k, o + 40 * s, o + 184 * s, "Votre colis est bloqué !", 56 * s, ENCRE, INT, "lm"); _txt(d, k, o + 40 * s, o + 250 * s, "Frais à régler avant ce soir.", 44 * s, (70, 66, 74), INT, "lm")
    d.rounded_rectangle([(o + 40 * s) * k, (o + 298 * s) * k, (o + l - 40 * s) * k, (o + 392 * s) * k], 26 * s * k, fill=v + (255,), outline=I, width=int(5 * k)); _txt(d, k, o + l / 2, o + 344 * s, "PAYER 1,99 €", 58 * s, (255, 255, 255)); return fini(im)
@functools.lru_cache(16)
def carte_bancaire(l=420, nb=False):
    h = int(l * .63); im, d, k = toile(l + 20, h + 20); o = 10; g = lambda c: ((int(c[0] * .3 + c[1] * .59 + c[2] * .11),) * 3 if nb else c) + (255,)
    d.rounded_rectangle([o * k, o * k, (o + l) * k, (o + h) * k], l * .07 * k, fill=g((52, 98, 176)), outline=I, width=int(l * .016 * k)); d.polygon([(a * k, b * k) for a, b in ((o + l * .55, o + l * .012), (o + l * .93, o + l * .012), (o + l * .62, o + h - l * .012), (o + l * .24, o + h - l * .012))], fill=g((72, 122, 204)))
    d.rounded_rectangle([(o + l * .08) * k, (o + h * .30) * k, (o + l * .22) * k, (o + h * .50) * k], l * .02 * k, fill=g((236, 196, 84)), outline=I, width=int(l * .008 * k)); d.line([(o + l * .15) * k, (o + h * .30) * k, (o + l * .15) * k, (o + h * .50) * k], fill=I, width=int(l * .006 * k)); d.line([(o + l * .08) * k, (o + h * .40) * k, (o + l * .22) * k, (o + h * .40) * k], fill=I, width=int(l * .006 * k))
    _txt(d, k, o + l * .08, o + h * .15, "BANQUE", l * .075, (255, 255, 255), OSW, "lm"); _txt(d, k, o + l * .5, o + h * .66, "1234  5678  9012  3456", l * .078, (255, 255, 255)); _txt(d, k, o + l * .08, o + h * .86, "LE MOUTON", l * .062, (255, 255, 255), OSW, "lm"); return fini(im)
@functools.lru_cache(16)
def piece(d_=120, txt="1", nb=True):
    im, d, k = toile(d_ + 12, d_ + 12); o = 6; c = (222, 222, 222, 255) if nb else (246, 200, 70, 255); c2 = (180, 180, 180, 255) if nb else (222, 164, 40, 255); d.ellipse([o * k, o * k, (o + d_) * k, (o + d_) * k], fill=c, outline=I, width=int(d_ * .05 * k)); d.ellipse([(o + d_ * .12) * k, (o + d_ * .12) * k, (o + d_ * .88) * k, (o + d_ * .88) * k], outline=c2, width=int(d_ * .04 * k)); _txt(d, k, o + d_ / 2, o + d_ * .49, txt, d_ * .5, ENCRE); return fini(im)
@functools.lru_cache(64)
def tampon(txt, taille=110, coul=(206, 44, 40)):
    p = police(OSW, taille); l = int(p.getlength(txt) + taille * .7); h = int(taille * 1.35); im, d, k = toile(l + 20, h + 20); d.rounded_rectangle([10 * k, 10 * k, (10 + l) * k, (10 + h) * k], 18 * k, fill=(255, 250, 240, 235), outline=tuple(coul) + (255,), width=int(taille * .09 * k)); _txt(d, k, 10 + l / 2, 10 + h * .48, txt, taille, coul); return fini(im)
@functools.lru_cache(64)
def bulle(txt, taille=70, cote=-1):
    """bulle de bande dessinée ; cote : -1 la pointe descend à gauche, 1 à droite ; plusieurs lignes possibles"""
    ls = txt.split("\n"); p = police(OSW, taille); l = int(max(p.getlength(s) for s in ls) + taille * .9); h = int(taille * (1.18 * len(ls) + .55)); q = int(taille * .75); im, d, k = toile(l + 20, h + q + 20); x = 10 + l * (.3 if cote < 0 else .7)
    d.rounded_rectangle([10 * k, 10 * k, (10 + l) * k, (10 + h) * k], taille * .5 * k, fill=(252, 252, 252, 255), outline=I, width=6 * k); P = [(x - taille * .3, 10 + h - 5), (x + cote * taille * .35, 10 + h + q), (x + taille * .3, 10 + h - 5)]; d.polygon([(a * k, b * k) for a, b in P], fill=(252, 252, 252, 255)); d.line([(a * k, b * k) for a, b in P], fill=I, width=6 * k, joint="curve")
    for i, s in enumerate(ls): _txt(d, k, 10 + l / 2, 10 + h / 2 + (i - (len(ls) - 1) / 2) * taille * 1.18 - taille * .04, s, taille, ENCRE)
    return fini(im)
@functools.lru_cache(4)
def hamecon(h=420):
    """hameçon au bout de son fil ; l'anneau est à 20 % de la hauteur"""
    l = int(h * .5); im, d, k = toile(l, h); f = lambda c, e: (d.line([(l * .62 * k, 0), (l * .62 * k, h * .2 * k)], fill=c, width=int(e * .45 * k)), d.line([(l * .62 * k, h * .2 * k), (l * .62 * k, h * .70 * k)], fill=c, width=int(e * k)), d.arc([l * .10 * k, h * .52 * k, (l * .62 + e / 2) * k, (h * .90) * k], -9, 185, fill=c, width=int(e * k)), d.polygon([(a * k, b * k) for a, b in ((l * .10 - e * .3, h * .72), (l * .10 + e * 1.3, h * .72), (l * .10 + e * .2, h * .60))], fill=c))
    f(I, h * .075); f((206, 212, 220, 255), h * .038); d.ellipse([(l * .62 - h * .03) * k, h * .165 * k, (l * .62 + h * .03) * k, h * .225 * k], fill=(206, 212, 220, 255), outline=I, width=int(h * .012 * k)); return fini(im)
def croix(im, x, y, r, e, coul=(40, 44, 206), ep=22):
    """grande croix tracée en deux gestes ; e : avancement 0 à 1"""
    for i, sg in enumerate((1, -1)):
        u = min(1., max(0., e * 2 - i))
        if u > 0: a, b = (x - r * sg, y - r), (x - r * sg + 2 * r * sg * u, y - r + 2 * r * u); [cv2.line(im, tuple(int(v * 16) for v in a), tuple(int(v * 16) for v in b), c, w, cv2.LINE_AA, 4) for c, w in (((245, 245, 245), ep + 12), (coul, ep))]
def contour(c, e=7, coul=(255, 255, 255)):
    """liseré clair autour d'un objet découpé"""
    c = cv2.copyMakeBorder(c, e + 2, e + 2, e + 2, e + 2, cv2.BORDER_CONSTANT); a = cv2.GaussianBlur(cv2.dilate(c[..., 3], cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * e + 1,) * 2)), (0, 0), .8); f = np.dstack([np.full(a.shape, v, np.float32) * a / 255 for v in coul] + [a]); r = f * (1 - c[..., 3:] / 255) + c; r[..., 3] = np.maximum(a, c[..., 3]); return r
def reduit(c, h):
    ys, xs = np.where(c[..., 3] > 8); c = c[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; return cv2.resize(c, (max(2, int(c.shape[1] * h / c.shape[0])), int(h)), interpolation=cv2.INTER_AREA)

# --------------------------------------------------------------- intelligence artificielle (épisode 35) : visages inventés, aucune marque
VIOLET = (120, 92, 214)
def _sourire(d, k, x, y, r, nb=False, forme=0, coul=VIOLET):
    """petit visage de robot souriant ; forme : 0 rond, 1 carré arrondi, 2 hexagone, 3 bulle, 4 losange arrondi"""
    c = ((96 + 22 * (forme % 4),) * 3 if nb else coul) + (255,); b = [(x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k]; w = int(max(3, r * .09) * k)
    if forme == 1: d.rounded_rectangle(b, r * .45 * k, fill=c, outline=I, width=w)
    elif forme == 2:
        P = [((x + 1.1 * r * math.cos(math.radians(60 * i + 30))) * k, (y + 1.1 * r * math.sin(math.radians(60 * i + 30))) * k) for i in range(7)]; d.polygon(P, fill=c); d.line(P + P[1:2], fill=I, width=w, joint="curve")
    elif forme == 3: d.polygon([((x + dx * r) * k, (y + dy * r) * k) for dx, dy in ((-.5, .6), (-.85, 1.35), (.2, .9))], fill=c, outline=I); d.ellipse(b, fill=c, outline=I, width=w); d.polygon([((x + dx * r) * k, (y + dy * r) * k) for dx, dy in ((-.45, .6), (-.7, 1.15), (.1, .82))], fill=c)
    else: d.ellipse(b, fill=c, outline=I, width=w)
    for s in (-1, 1): d.ellipse([(x + s * r * .36 - r * .13) * k, (y - r * .32) * k, (x + s * r * .36 + r * .13) * k, (y + r * .04) * k], fill=(255,) * 4)
    d.arc([(x - r * .5) * k, (y - r * .3) * k, (x + r * .5) * k, (y + r * .56) * k], 22, 158, fill=(255,) * 4, width=int(r * .13 * k))
@functools.lru_cache(32)
def robot(d_=150, forme=0, nb=False):
    r = d_ / 2; im, d, k = toile(int(d_ * 1.3), int(d_ * 1.45)); _sourire(d, k, d_ * .65, d_ * .65, r, nb, forme); return fini(im)
@functools.lru_cache(16)
def message_ia(lignes, l=900, taille=78, vert=None):
    """bulle de conversation écrite par l'IA (visage à gauche) ; vert : numéro de la ligne en couleur"""
    ls = lignes.split("\n"); h = int(56 + len(ls) * taille * 1.22); im, d, k = toile(l + 20, h + 20); o = 10; x0 = o + 150
    d.rounded_rectangle([x0 * k, o * k, (o + l) * k, (o + h) * k], 42 * k, fill=(255, 255, 255, 255), outline=I, width=6 * k); d.polygon([(a * k, b * k) for a, b in ((x0 + 4, o + h - 88), (x0 - 34, o + h - 30), (x0 + 40, o + h - 44))], fill=(255, 255, 255, 255)); d.line([(a * k, b * k) for a, b in ((x0 + 3, o + h - 88), (x0 - 34, o + h - 30), (x0 + 3, o + h - 37))], fill=I, width=6 * k, joint="curve"); d.rectangle([(x0 + 3) * k, (o + h - 86) * k, (x0 + 30) * k, (o + h - 42) * k], fill=(255, 255, 255, 255))
    _sourire(d, k, o + 58, o + h - 62, 54)
    for i, s in enumerate(ls):
        w = police(OSW, taille * k).getlength(s) / k; T_ = min(1., (l - 150 - 60) / w); _txt(d, k, x0 + (l - 150) / 2, o + 28 + taille * 1.22 * (i + .5), s, taille * T_, (28, 128, 60) if vert == i else ENCRE)
    return fini(im)
@functools.lru_cache(16)
def question_moi(lignes, l=900, taille=74):
    """bulle que l'on écrit soi-même à l'IA (violette, à droite)"""
    ls = lignes.split("\n"); h = int(52 + len(ls) * taille * 1.22); im, d, k = toile(l + 50, h + 20); o = 10
    d.rounded_rectangle([o * k, o * k, (o + l) * k, (o + h) * k], 42 * k, fill=VIOLET + (255,), outline=I, width=6 * k); d.polygon([(a * k, b * k) for a, b in ((o + l - 4, o + h - 88), (o + l + 34, o + h - 26), (o + l - 40, o + h - 44))], fill=VIOLET + (255,)); d.line([(a * k, b * k) for a, b in ((o + l - 3, o + h - 88), (o + l + 34, o + h - 28), (o + l - 3, o + h - 36))], fill=I, width=6 * k, joint="curve"); d.rectangle([(o + l - 32) * k, (o + h - 86) * k, (o + l - 3) * k, (o + h - 42) * k], fill=VIOLET + (255,))
    for i, s in enumerate(ls): w = police(OSW, taille * k).getlength(s) / k; T_ = min(1., (l - 70) / w); _txt(d, k, o + l / 2, o + 26 + taille * 1.22 * (i + .5), s, taille * T_, (255, 255, 255))
    return fini(im)
def barre(h, l=230, coul=(214, 214, 214), nb=True):
    """barre d'un graphique, coin arrondi en haut ; redessinée à chaque hauteur (rien n'est étiré)"""
    h = max(14, int(h)); im, d, k = toile(l + 12, h + 12, 2); d.rounded_rectangle([6 * k, 6 * k, (6 + l) * k, (6 + h + 40) * k], 22 * k, fill=tuple(coul) + (255,), outline=I, width=6 * k); d.line([6 * k, (h + 8) * k, (6 + l) * k, (h + 8) * k], fill=I, width=6 * k); return fini(im, 2)
@functools.lru_cache(8)
def couronne(l=200):
    """petite couronne dessinée"""
    h = l * .62; im, d, k = toile(int(l + 16), int(h + 16)); P = [(8 + l * a, 8 + h * b) for a, b in ((0, .22), (.24, .58), (.5, 0), (.76, .58), (1, .22), (.9, 1), (.1, 1))]; d.polygon([(x * k, y * k) for x, y in P], fill=(236, 236, 236, 255)); d.line([(x * k, y * k) for x, y in P + P[:2]], fill=I, width=int(max(4, l * .03) * k), joint="curve")
    for a, b in ((0, .22), (.5, 0), (1, .22)): r = l * .055; x, y = 8 + l * (.03 + .94 * a), 8 + h * (.06 + .94 * b); d.ellipse([(x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k], fill=(250,) * 3 + (255,), outline=I, width=int(4 * k))
    d.line([(8 + l * .12) * k, (8 + h * .8) * k, (8 + l * .88) * k, (8 + h * .8) * k], fill=I, width=int(4 * k)); return fini(im)
@functools.lru_cache(16)
def eclat(r=50, coul=(255, 255, 255)):
    """étincelle à quatre branches"""
    im, d, k = toile(int(2 * r + 16), int(2 * r + 16)); c = r + 8; P = [((c + (r if i % 2 == 0 else r * .24) * math.cos(math.radians(45 * i))) * k, (c + (r if i % 2 == 0 else r * .24) * math.sin(math.radians(45 * i))) * k) for i in range(8)]; d.polygon(P, fill=tuple(coul) + (255,)); d.line(P + P[:2], fill=I, width=5 * k, joint="curve"); return fini(im)
@functools.lru_cache(8)
def goutte(h=46, coul=(226, 226, 226)):
    im, d, k = toile(int(h * .8 + 10), int(h + 10)); x, y, r = h * .4 + 5, h * .64 + 5, h * .32; d.polygon([(a * k, b * k) for a, b in ((x, 5), (x + r * .95, y - r * .3), (x - r * .95, y - r * .3))], fill=I); d.ellipse([(x - r - 3) * k, (y - r - 3) * k, (x + r + 3) * k, (y + r + 3) * k], fill=I); d.polygon([(a * k, b * k) for a, b in ((x, 14), (x + r * .8, y - r * .3), (x - r * .8, y - r * .3))], fill=tuple(coul) + (255,)); d.ellipse([(x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k], fill=tuple(coul) + (255,)); return fini(im)
@functools.lru_cache(8)
def feuillet(jour, l=260):
    """feuille d'éphéméride"""
    h = int(l * 1.1); im, d, k = toile(l + 16, h + 16); d.rounded_rectangle([8 * k, 8 * k, (l + 8) * k, (h + 8) * k], 16 * k, fill=(250, 250, 250, 255), outline=I, width=6 * k); d.rounded_rectangle([8 * k, 8 * k, (l + 8) * k, (8 + h * .30) * k], 16 * k, fill=(60, 60, 60, 255), outline=I, width=6 * k); _txt(d, k, 8 + l / 2, 8 + h * .15, jour, l * .20, (255, 255, 255))
    _txt(d, k, 8 + l / 2, 8 + h * .66, "OUI !", l * .42, ENCRE); return fini(im)
def fissure(im, m, z, P, e, ep=9, coul=12.):
    """trait de fissure qui avance de 0 à 1 ; P : points de la scène ; épais au début, fin au bout"""
    if e <= 0: return
    Q = np.array([m(*p) for p in P], float); L_ = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; n = max(2, int(60 * e)); s = np.linspace(0, L_[-1] * e, n); X_, Y_ = np.interp(s, L_, Q[:, 0]), np.interp(s, L_, Q[:, 1])
    for i in range(n - 1): cv2.line(im, (int(X_[i] * 8), int(Y_[i] * 8)), (int(X_[i + 1] * 8), int(Y_[i + 1] * 8)), (coul,) * 3, max(2, int(ep * z * (1 - .7 * s[i] / L_[-1]))), cv2.LINE_AA, 3)

# --------------------------------------------------------------- livraison offerte (épisode 36)
def barre_seuil(e, manque="12 €", l=940, nb=False):
    """barre « plus que … pour la livraison offerte », remplie de 0 à 1"""
    h = 230; im, d, k = toile(l + 20, h + 20, 2); o = 10; v = (110, 110, 110) if nb else (46, 160, 84); d.rounded_rectangle([o * k, o * k, (o + l) * k, (o + h) * k], 40 * k, fill=(255, 252, 244, 255), outline=I, width=6 * k)
    _txt(d, k, o + l / 2, o + 68, "LIVRAISON OFFERTE !" if e >= 1 else f"PLUS QUE {manque} POUR LA LIVRAISON OFFERTE", 74 if e >= 1 else 46, v if e >= 1 else ENCRE); x0, x1, y0, y1 = o + 40, o + l - 40, o + 128, o + 192; d.rounded_rectangle([x0 * k, y0 * k, x1 * k, y1 * k], 30 * k, fill=(224, 220, 212, 255), outline=I, width=5 * k)
    if e > .06: d.rounded_rectangle([x0 * k, y0 * k, (x0 + (x1 - x0) * min(1, e)) * k, y1 * k], 30 * k, fill=v + (255,), outline=I, width=5 * k)
    return fini(im, 2)
@functools.lru_cache(16)
def ticket(lignes, total, l=440, coul=ENCRE):
    """ticket de caisse : lignes ((texte, prix), …) et total"""
    h = 96 + 64 * len(lignes) + 120; im, d, k = toile(l + 20, h + 30); o = 10; n = 11; P = [(o, o), (o + l, o), (o + l, o + h)] + [(o + l - l * (i + 1) / (2 * n), o + h + (14 if i % 2 == 0 else 0)) for i in range(2 * n)]; P = [(a * k, b * k) for a, b in P]; d.polygon(P, fill=(255, 255, 252, 255)); d.line(P + P[:2], fill=I, width=5 * k, joint="curve")
    for i, (a, b) in enumerate(lignes): y = o + 56 + 64 * i; _txt(d, k, o + 28, y, a, 42, ENCRE, OSW, "lm"); _txt(d, k, o + l - 28, y, b, 42, ENCRE, OSW, "rm")
    y = o + 56 + 64 * len(lignes); d.line([(o + 24) * k, (y - 14) * k, (o + l - 24) * k, (y - 14) * k], fill=I, width=5 * k); _txt(d, k, o + l / 2, y + 62, total, 104, coul); return fini(im)
@functools.lru_cache(4)
def bonhomme(h):
    im, d, k = toile(h, h); f = lambda a_: a_ * h * k; d.pieslice([f(.12), f(.52), f(.88), f(1.3)], 180, 360, fill=(120, 120, 120, 255), outline=I, width=5 * k); d.ellipse([f(.28), f(.05), f(.72), f(.49)], fill=(240, 240, 240, 255), outline=I, width=5 * k); return fini(im)

# --------------------------------------------------------------- épisode 37 : la salle de sport
@functools.lru_cache(None)
def carnet(n, total=8, titre="MES VISITES", l=640, coul=(206, 44, 40)):
    """carte de fidélité : n visites tamponnées sur total"""
    c = l / 4; h = 130 + c * ((total + 3) // 4) + 24; im, d, k = HB.toile(l + 20, int(h) + 20); d.rounded_rectangle([10 * k, 10 * k, (l + 10) * k, (h + 10) * k], 34 * k, fill=(255, 250, 236, 255), outline=I, width=6 * k); _txt(d, k, l / 2 + 10, 72, titre, 78, ENCRE)
    for i in range(total):
        x, y, r = 10 + c * (i % 4 + .5), 130 + c * (i // 4 + .5), c * .36; d.ellipse([(x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k], fill=(255, 255, 255, 255), outline=(150, 142, 132, 255), width=4 * k)
        if i < n: d.line([((x + a * r) * k, (y + b * r) * k) for a, b in ((-.55, .05), (-.12, .50), (.66, -.52))], fill=coul + (255,), width=17 * k, joint="curve")
    return HB.fini(im)
@functools.lru_cache(None)
def mois(nom, sous=None, l=360, nb=True):
    """feuillet de calendrier : le mois, et ce qui s'y passe"""
    h = l * 1.05; im, d, k = HB.toile(l + 20, int(h) + 20); R = (40, 40, 40) if nb else (206, 44, 40); d.rounded_rectangle([10 * k, 10 * k, (l + 10) * k, (h + 10) * k], 24 * k, fill=(250, 250, 250, 255), outline=I, width=6 * k); d.rounded_rectangle([13 * k, 13 * k, (l + 7) * k, (h * .36) * k], 22 * k, fill=R + (255,)); d.rectangle([13 * k, h * .22 * k, (l + 7) * k, h * .36 * k], fill=R + (255,)); _txt(d, k, l / 2 + 10, h * .20, nom, l * .22, (255, 255, 255))
    for x in (.28, .72): d.rounded_rectangle([(10 + l * x - 9) * k, 0, (10 + l * x + 9) * k, 46 * k], 8 * k, fill=(120, 120, 120, 255), outline=I, width=4 * k)
    if sous:
        L = sous.split("\n"); [_txt(d, k, l / 2 + 10, h * (.68 + (i - (len(L) - 1) / 2) * .26) + 6, s, l * (.30 if len(L) == 1 else .22), ENCRE) for i, s in enumerate(L)]
    return HB.fini(im)
@functools.lru_cache(None)
def abonnement(l=330, nb=True):
    """carte d'abonné"""
    h = l * .62; im, d, k = HB.toile(l + 16, int(h) + 16); d.rounded_rectangle([8 * k, 8 * k, (l + 8) * k, (h + 8) * k], 26 * k, fill=((244, 244, 244) if nb else (255, 236, 200)) + (255,), outline=I, width=6 * k); d.rectangle([11 * k, h * .20 * k, (l + 5) * k, h * .56 * k], fill=((60, 60, 60) if nb else (206, 44, 40)) + (255,)); _txt(d, k, l / 2 + 8, h * .39 + 2, "ABONNÉ", l * .17, (255, 255, 255)); _txt(d, k, l / 2 + 8, h * .78, "1 AN", l * .19, ENCRE); return HB.fini(im)
@functools.lru_cache(None)
def contrat(l=560, loupe=False):
    """contrat dont une seule ligne est surlignée : la résiliation"""
    h = l * 1.18; im, d, k = HB.toile(l + 20, int(h) + 20); d.rounded_rectangle([10 * k, 10 * k, (l + 10) * k, (h + 10) * k], 20 * k, fill=(255, 253, 246, 255), outline=I, width=6 * k); _txt(d, k, l / 2 + 10, 78 * l / 560 + 4, "CONTRAT", int(84 * l / 560), ENCRE)
    e = l / 560
    for i in range(8):
        y = 160 * e + i * 58 * e
        if i == 5: d.rounded_rectangle([40 * k, (y - 32 * e) * k, (l - 20) * k, (y + 32 * e) * k], 10 * k, fill=(255, 222, 80, 255)); _txt(d, k, l / 2 + 10, y, "COMMENT ARRÊTER ?", int(l * .092), (206, 44, 40)); continue
        d.rounded_rectangle([56 * k, (y - 7) * k, (l * (.92 if i % 3 else .74)) * k, (y + 7) * k], 7 * k, fill=(196, 192, 186, 255))
    return HB.fini(im)
@functools.lru_cache(256)
def jauge(e, titre="MOTIVATION", l=900, nb=True):
    """jauge horizontale (0 à 1)"""
    im, d, k = HB.toile(l + 20, 220); _txt(d, k, l / 2 + 10, 52, titre, 84, (250, 250, 250)) if False else None; d.rounded_rectangle([10 * k, 100 * k, (l + 10) * k, 200 * k], 48 * k, fill=(250, 250, 250, 255), outline=I, width=8 * k); w = (l - 28) * max(.0, min(1., e))
    if w > 60: d.rounded_rectangle([24 * k, 114 * k, (24 + w) * k, 186 * k], 36 * k, fill=((70, 70, 70) if nb else (46, 160, 84)) + (255,))
    return HB.fini(im)
@functools.lru_cache(None)
def ouvert(l=620):
    """plaque « gratuit, toujours ouvert »"""
    h = l * .56; im, d, k = HB.toile(l + 20, int(h) + 60); d.line([(l * .25 * k, 60 * k), (l / 2 * k, 8 * k), (l * .78 * k, 60 * k)], fill=I, width=7 * k); d.rounded_rectangle([10 * k, 50 * k, (l + 10) * k, (h + 50) * k], 34 * k, fill=(46, 125, 80, 255), outline=I, width=7 * k); _txt(d, k, l / 2 + 10, 50 + h * .32, "GRATUIT", l * .23, (255, 226, 90)); _txt(d, k, l / 2 + 10, 50 + h * .74, "OUVERT 24 H/24", l * .13, (255, 255, 255)); return HB.fini(im)
# --------------------------------------------------------------- épisode 38 : le faux conseiller
@functools.lru_cache(4)
def _ecran_banque(l, h):
    """écran d'appel « MA BANQUE » en noir et blanc, aux coins arrondis"""
    im, d, k = HB.toile(l, h); u = l / 100; d.rounded_rectangle([0, 0, l * k, h * k], int(l * .105 * k), fill=(52, 52, 52, 255)); d.polygon([(a * u * k, b * u * k) for a, b in ((50, 24), (76, 40), (24, 40))], fill=(245,) * 3 + (255,)); [d.rectangle([x * u * k, 44 * u * k, (x + 7) * u * k, 62 * u * k], fill=(245,) * 3 + (255,)) for x in (29, 46.5, 64)]; d.rectangle([24 * u * k, 65 * u * k, 76 * u * k, 70 * u * k], fill=(245,) * 3 + (255,))
    _txt(d, k, l / 2, 88 * u, "MA", 21 * u, (250, 250, 250)); _txt(d, k, l / 2, 111 * u, "BANQUE", 25 * u, (250, 250, 250)); d.ellipse([12 * u * k, 146 * u * k, 40 * u * k, 174 * u * k], fill=(120,) * 3 + (255,), outline=(250,) * 3 + (255,), width=int(2 * u * k)); d.ellipse([60 * u * k, 146 * u * k, 88 * u * k, 174 * u * k], fill=(235,) * 3 + (255,), outline=(250,) * 3 + (255,), width=int(2 * u * k)); return HB.fini(im)
# --------------------------------------------------------------- épisode 40 : la montre qui note le sommeil
@functools.lru_cache(64)
def montre(n, l=420, nb=False, sous="SOMMEIL", sur="/ 100"):
    """montre connectée vue de face, avec sa note"""
    im, d, k = toile(l + 20, int(l * 1.9)); cx, cy = l / 2 + 10, l * .95; b = (70, 70, 70) if nb else (38, 42, 66); r_ = lambda x0, y0, x1, y1, q, c, e=6: d.rounded_rectangle([x0 * k, y0 * k, x1 * k, y1 * k], q * k, fill=tuple(c) + (255,), outline=I, width=int(e * k))
    r_(cx - l * .27, 8, cx + l * .27, l * 1.9 - 10, l * .07, (120,) * 3 if nb else (206, 96, 40)); r_(cx + l * .45, cy - l * .10, cx + l * .5, cy + l * .06, l * .02, (160,) * 3); r_(cx - l * .47, cy - l * .52, cx + l * .47, cy + l * .52, l * .20, (208,) * 3); r_(cx - l * .41, cy - l * .46, cx + l * .41, cy + l * .46, l * .16, b, 4)
    c = (250,) * 3 if nb else ((232, 74, 60) if n < 60 else (70, 190, 110)); R_ = l * .33; bx = [(cx - R_) * k, (cy - R_) * k, (cx + R_) * k, (cy + R_) * k]; w = int(l * .052 * k); d.arc(bx, 0, 360, fill=((120,) * 3 if nb else (80, 86, 120)) + (255,), width=w); d.arc(bx, -90, -90 + 3.6 * n, fill=c + (255,), width=w)
    _txt(d, k, cx, cy - l * .155, sous, l * .072, (220, 224, 240)); _txt(d, k, cx, cy + l * .01, str(n), l * .24, (255, 255, 255)); _txt(d, k, cx, cy + l * .175, sur, l * .08, (220, 224, 240)); return fini(im)
@functools.lru_cache(16)
def fiche_note(note, l=520, titre="NUIT N° 1", coul=ENCRE):
    """page du carnet de l'inspecteur : une note sur dix"""
    h = int(l * .82); im, d, k = toile(l + 20, h + 20); d.rounded_rectangle([10 * k, 10 * k, (l + 10) * k, (h + 10) * k], 16 * k, fill=(248, 248, 246, 255), outline=I, width=6 * k); [d.line([(34 * k, y * k), ((l - 14) * k, y * k)], fill=(206, 206, 206, 255), width=3 * k) for y in range(int(h * .36), h, int(h * .13))]
    _txt(d, k, l / 2 + 10, h * .19, titre, l * .115, (90, 90, 90)); _txt(d, k, l / 2 + 10, h * .62, note, l * .34, coul); return fini(im)
@functools.lru_cache(16)
def note_musique(h=110, coul=(250, 250, 250), double=False):
    im, d, k = toile(int(h * (1.25 if double else .8)), h + 16); e = h * .07; P = [(h * .22, h * .82)] + ([(h * .82, h * .74)] if double else [])
    for cz, w in ((I, e), (tuple(coul) + (255,), 0)):
        for x, y in P: d.ellipse([(x - h * .17 - w) * k, (y - h * .12 - w) * k, (x + h * .17 + w) * k, (y + h * .12 + w) * k], fill=cz); d.line([((x + h * .13) * k, y * k), ((x + h * .13) * k, (y - h * .62) * k)], fill=cz, width=int((h * .07 + 2 * w) * k))
        if double: d.line([((P[0][0] + h * .13) * k, (P[0][1] - h * .60) * k), ((P[1][0] + h * .13) * k, (P[1][1] - h * .60) * k)], fill=cz, width=int((h * .13 + 2 * w) * k))
        else: d.line([((P[0][0] + h * .13) * k, (P[0][1] - h * .60) * k), ((P[0][0] + h * .38) * k, (P[0][1] - h * .38) * k)], fill=cz, width=int((h * .10 + 2 * w) * k))
    return fini(im)
# --------------------------------------------------------------- épisode 41 : l'appli de rencontre
@functools.lru_cache(32)
def coeur(h=120, coul=(226, 60, 84), nb=False):
    im, d, k = toile(int(h * 1.2), int(h * 1.15)); t = np.linspace(0, 2 * np.pi, 90); X_ = 16 * np.sin(t) ** 3; Y_ = -(13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t)); s = h / 34; P = [((h * .6 + x * s) * k, (h * .53 + y * s) * k) for x, y in zip(X_, Y_)]
    d.polygon(P, fill=((236,) * 3 if nb else coul) + (255,)); d.line(P + P[:2], fill=I, width=int(max(4, h * .05) * k), joint="curve"); return fini(im)
@functools.lru_cache(64)
def profil(i, l=360, nb=False):
    """carte de profil inventée : une silhouette, un prénom, un cœur et une croix"""
    h = int(l * 1.36); im, d, k = toile(l + 20, h + 20); F_ = ((196, 214, 240), (246, 214, 190), (206, 232, 206), (238, 206, 226), (250, 232, 176)); f = (lambda c: ((int(sum(c) / 3),) * 3 if nb else c) + (255,)); d.rounded_rectangle([10 * k, 10 * k, (l + 10) * k, (h + 10) * k], l * .09 * k, fill=(250, 250, 250, 255), outline=I, width=6 * k); d.rounded_rectangle([(10 + l * .07) * k, (10 + l * .07) * k, (10 + l * .93) * k, (10 + l * .86) * k], l * .06 * k, fill=f(F_[i % 5]), outline=I, width=4 * k)
    cx = 10 + l / 2; g = f(((92, 74, 66), (60, 60, 84), (150, 96, 56), (70, 92, 84), (120, 70, 90))[(i * 3) % 5]); d.pieslice([(cx - l * .27) * k, (10 + l * .56) * k, (cx + l * .27) * k, (10 + l * 1.16) * k], 180, 360, fill=g, outline=I, width=4 * k); d.ellipse([(cx - l * .145) * k, (10 + l * .19) * k, (cx + l * .145) * k, (10 + l * .53) * k], fill=f((250, 222, 200)), outline=I, width=4 * k)
    d.chord([(cx - l * .155) * k, (10 + l * .16) * k, (cx + l * .155) * k, (10 + l * .44) * k], 180 + 12 * (i % 3), 360 - 10 * (i % 2), fill=g, outline=I, width=3 * k); y = 10 + l * 1.12; [d.ellipse([(x - l * .13) * k, (y - l * .13) * k, (x + l * .13) * k, (y + l * .13) * k], fill=f(c), outline=I, width=4 * k) for x, c in ((cx - l * .2, (240, 240, 240)), (cx + l * .2, (226, 60, 84)))]
    q = l * .055; [d.line([((cx - l * .2 - q) * k, (y - q * s) * k), ((cx - l * .2 + q) * k, (y + q * s) * k)], fill=I, width=int(l * .03 * k)) for s in (1, -1)]; t = np.linspace(0, 2 * np.pi, 60); s = l * .0045; d.polygon([((cx + l * .2 + 16 * np.sin(a) ** 3 * s) * k, (y - (13 * np.cos(a) - 5 * np.cos(2 * a) - 2 * np.cos(3 * a) - np.cos(4 * a)) * s) * k) for a in t], fill=(255, 255, 255, 255)); return fini(im)
@functools.lru_cache(16)
def chrono(txt, l=330, nb=False):
    """petit minuteur rond"""
    im, d, k = toile(l + 20, l + 60); c = l / 2 + 10; y = l / 2 + 46; d.rounded_rectangle([(c - 26) * k, 8 * k, (c + 26) * k, 60 * k], 8 * k, fill=(180, 180, 180, 255), outline=I, width=5 * k); d.ellipse([12 * k, 48 * k, (l + 8) * k, (l + 44) * k], fill=((130,) * 3 if nb else (206, 44, 40)) + (255,), outline=I, width=7 * k); q = l * .10; d.ellipse([(12 + q) * k, (48 + q) * k, (l + 8 - q) * k, (l + 44 - q) * k], fill=(252, 252, 248, 255), outline=I, width=4 * k)
    ls = txt.split("\n"); [_txt(d, k, c, y + (i - (len(ls) - 1) / 2) * l * .25, s, l * (.29 if i == 0 else .17), ENCRE) for i, s in enumerate(ls)]; return fini(im)
# --------------------------------------------------------------- épisode 42 : le pourboire sur l'écran
@functools.lru_cache(32)
def terminal(boutons=("10 %", "15 %", "20 %"), sans=False, l=430, nb=False, choix=-1):
    """terminal de paiement avec ses boutons ; sans : la petite ligne « sans pourboire » en bas ; choix : bouton enfoncé"""
    h = int(l * 1.62); im, d, k = toile(l + 20, h + 20); g = lambda c: ((int(c[0] * .3 + c[1] * .59 + c[2] * .11),) * 3 if nb else c) + (255,); R = lambda x0, y0, x1, y1, q, c, e=6: d.rounded_rectangle([x0 * k, y0 * k, x1 * k, y1 * k], q * k, fill=g(c), outline=I, width=int(e * k)); R(10, 10, l + 10, h + 10, l * .10, (58, 62, 78), 8); R(10 + l * .08, 10 + l * .09, 10 + l * .92, 10 + l * 1.33, l * .05, (240, 244, 250), 5); _txt(d, k, l / 2 + 10, 10 + l * .20, "POURBOIRE ?", l * .115, ENCRE)
    for i, s in enumerate(boutons): y = 10 + l * (.31 + .265 * i); R(10 + l * .15, y, 10 + l * .85, y + l * .225, l * .05, (250, 200, 60) if i == choix else (46, 125, 80), 5); _txt(d, k, l / 2 + 10, y + l * .105, s, l * .15, ENCRE if i == choix else (255, 255, 255))
    if sans: _txt(d, k, l / 2 + 10, 10 + l * 1.21, "sans pourboire", l * .075, (120, 124, 136), INT)
    for i in range(3): R(10 + l * (.16 + .25 * i), 10 + l * 1.41, 10 + l * (.34 + .25 * i), 10 + l * 1.53, l * .03, ((206, 44, 40), (236, 180, 50), (46, 150, 80))[i], 4)
    return fini(im)
@functools.lru_cache(16)
def addition(l=460, nb=False):
    """l'addition : le service est déjà dedans"""
    h = int(l * 1.05); im, d, k = toile(l + 20, h + 30); d.polygon([(10 * k, 10 * k), ((l + 10) * k, 10 * k)] + [((l + 10 - i * l / 14) * k, (h + (0 if i % 2 else 18)) * k) for i in range(15)], fill=(252, 252, 250, 255), outline=I); d.line([(10 * k, h * k), (10 * k, 10 * k), ((l + 10) * k, 10 * k), ((l + 10) * k, h * k)], fill=I, width=6 * k)
    _txt(d, k, l / 2 + 10, l * .15, "ADDITION", l * .13, ENCRE)
    for i, (a, b) in enumerate((("1 café", "2,00 €"), ("Total", "2,00 €"))): y = l * (.36 + .17 * i); _txt(d, k, 44, y, a, l * .10, ENCRE, OSW, "lm"); _txt(d, k, l - 24, y, b, l * .10, ENCRE, OSW, "rm")
    d.rounded_rectangle([30 * k, l * .66 * k, (l - 10) * k, l * .90 * k], 14 * k, fill=(206,) * 3 + (255,) if nb else (255, 222, 90, 255)); _txt(d, k, l / 2 + 10, l * .775, "SERVICE COMPRIS", l * .115, ENCRE); return fini(im)
# --------------------------------------------------------------- épisode 43 : la roue de la chance
from PIL import Image, ImageDraw
@functools.lru_cache(16)
def roue(cases=("− 20 %",) * 8, l=700, nb=False):
    """roue de la chance vue de face (sans pied) ; une case par texte ; on la fait tourner avec HB.tourne"""
    im, d, k = toile(l + 20, l + 20); n = len(cases); c = l / 2 + 10; C_ = ((206, 44, 40), (250, 200, 60), (46, 125, 80), (64, 120, 200)) if not nb else ((70,) * 3, (236,) * 3, (128,) * 3, (250,) * 3); b = [10 * k, 10 * k, (l + 10) * k, (l + 10) * k]; d.ellipse(b, fill=I); e = l * .035; q = [(10 + e) * k, (10 + e) * k, (l + 10 - e) * k, (l + 10 - e) * k]
    for i in range(n): d.pieslice(q, 360 * i / n - 90, 360 * (i + 1) / n - 90, fill=C_[i % 4] + (255,), outline=I, width=int(l * .008 * k))
    for i, s in enumerate(cases):
        a_ = 360 * (i + .5) / n; t_ = Image.new("RGBA", (int(l * k), int(l * .16 * k)), (0, 0, 0, 0)); dd = ImageDraw.Draw(t_); g = int(l * .085 * k); f = police(OSW, g); w = f.getlength(s); f = police(OSW, int(g * min(1., l * .27 * k / w))); clair = sum(C_[i % 4]) < 420; dd.text((l * k * .5 + l * k * .30, l * .08 * k), s, font=f, fill=((255,) * 3 if clair else ENCRE) + (255,), anchor="mm"); R_ = t_.rotate(90 - a_, expand=True, resample=Image.BICUBIC); im.alpha_composite(R_, (int(c * k - R_.width / 2), int(c * k - R_.height / 2)))
    d = ImageDraw.Draw(im); [d.ellipse([(c + (l / 2 - e / 2) * math.cos(j * math.pi / 12) - e * .3) * k, (c + (l / 2 - e / 2) * math.sin(j * math.pi / 12) - e * .3) * k, (c + (l / 2 - e / 2) * math.cos(j * math.pi / 12) + e * .3) * k, (c + (l / 2 - e / 2) * math.sin(j * math.pi / 12) + e * .3) * k], fill=(255, 236, 160, 255) if not nb else (250, 250, 250, 255)) for j in range(24)]
    d.ellipse([(c - l * .075) * k, (c - l * .075) * k, (c + l * .075) * k, (c + l * .075) * k], fill=(250, 250, 250, 255), outline=I, width=int(l * .012 * k)); return fini(im)
@functools.lru_cache(4)
def fleche_roue(l=110, nb=False):
    im, d, k = toile(l + 16, int(l * 1.25)); P = [(8, 8), (l + 8, 8), (l / 2 + 8, l * 1.15)]; d.polygon([(x * k, y * k) for x, y in P], fill=((60,) * 3 if nb else (28, 30, 40)) + (255,)); d.line([(x * k, y * k) for x, y in P + P[:2]], fill=(250, 250, 250, 255), width=5 * k, joint="curve"); return fini(im)
CONF_ = ((226, 60, 84), (250, 200, 60), (46, 160, 84), (64, 132, 214), (240, 140, 40), (150, 90, 200))
def confettis(im, t, t0, n=70, nb=False, x0=0, x1=1080, y0=-60, graine=3, duree=3.4):
    """petits papiers qui tombent en tournoyant"""
    g = np.random.default_rng(graine); A_ = g.random((n, 6))
    for i in range(n):
        u = (t - t0 - A_[i, 0] * 1.1) / (duree * (.7 + .5 * A_[i, 1]))
        if not 0 < u < 1: continue
        x = x0 + (x1 - x0) * A_[i, 2] + 46 * math.sin(u * 9 + 6 * A_[i, 3]); y = y0 + 1500 * u; a = 720 * u * (A_[i, 4] - .5) + 360 * A_[i, 5]; w, h = 15, 9 + 14 * abs(math.cos(u * 16 + i)); c = (235 - 60 * (i % 3),) * 3 if nb else CONF_[i % 6][::-1]; o = 1 - max(0, (u - .85) / .15)
        P = np.int32([[(x + math.cos(math.radians(a)) * p - math.sin(math.radians(a)) * q) * 16, (y + math.sin(math.radians(a)) * p + math.cos(math.radians(a)) * q) * 16] for p, q in ((-w, -h), (w, -h), (w, h), (-w, h))])
        if o > .5: cv2.fillPoly(im, [P], c, cv2.LINE_AA, 4); cv2.polylines(im, [P], True, (20, 18, 24), 3, cv2.LINE_AA, 4)
@functools.lru_cache(8)
def cadeau(l=440, nb=False, ouvert=False):
    """paquet cadeau : boîte, couvercle, ruban et nœud"""
    h = int(l * 1.12); im, d, k = toile(l + 20, h + 20); w = int(l * .018 * k); B_, V_, R_ = ((236,) * 3, (250,) * 3, (70,) * 3) if nb else ((206, 44, 40), (226, 66, 58), (250, 200, 60)); r = lambda x0, y0, x1, y1, c, q=.02: d.rounded_rectangle([(10 + l * x0) * k, (10 + l * y0) * k, (10 + l * x1) * k, (10 + l * y1) * k], l * q * k, fill=c + (255,), outline=I, width=w)
    r(.07, .46, .93, 1.10, B_); r(.42, .46, .58, 1.10, R_, .005); r(.02, .30, .98, .50, V_); r(.42, .30, .58, .50, R_, .005)
    for s in (-1, 1):
        P = [(10 + l * (.5 + s * x), 10 + l * y) for x, y in ((0, .26), (.10, .09), (.24, .02), (.33, .08), (.33, .18), (.22, .28), (.08, .30))]; T_ = np.linspace(0, 1, 12, endpoint=False); Q = []
        for i in range(len(P)):
            a, b, c, e = (np.array(P[(i + j) % len(P)]) for j in (-1, 0, 1, 2)); Q += [tuple((.5 * ((2 * b) + (c - a) * u + (2 * a - 5 * b + 4 * c - e) * u * u + (3 * b - a - 3 * c + e) * u ** 3)) * k) for u in T_]
        d.polygon(Q, fill=R_ + (255,)); d.line(Q + Q[:2], fill=I, width=w, joint="curve"); x = lambda v: (10 + l * (.5 + s * v)) * k; d.line([(x(.05), (10 + l * .23) * k), (x(.17), (10 + l * .14) * k)], fill=I, width=int(w * .8))
    d.ellipse([(10 + l * .43) * k, (10 + l * .20) * k, (10 + l * .57) * k, (10 + l * .34) * k], fill=R_ + (255,), outline=I, width=w); return fini(im)
def colle(c, o, x, y):
    """pose un calque prémultiplié sur un autre (centre en x, y), sur place"""
    h, l = o.shape[:2]; x0, y0 = int(round(x - l / 2)), int(round(y - h / 2)); a, b, u, v = max(0, y0), min(c.shape[0], y0 + h), max(0, x0), min(c.shape[1], x0 + l)
    if a < b and u < v: p = o[a - y0:b - y0, u - x0:v - x0]; z = c[a:b, u:v]; z[:] = z * (1 - p[..., 3:] / 255) + p
