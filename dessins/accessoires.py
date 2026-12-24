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
