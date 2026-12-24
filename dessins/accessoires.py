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
