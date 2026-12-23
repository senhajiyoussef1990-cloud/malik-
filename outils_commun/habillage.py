"""Habillage des épisodes en dessin animé : sous-titres (mot dit en jaune), textes chocs, étiquettes de prix, cartes, effet « vieux film ». Tous les calques sont BGRA prémultipliés (comme dessin_vivant)."""
import functools, math, os, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W, H = 1080, 1920
OSW, INT = f"{R}/neuf99/fonts/oswald-latin-700-normal.ttf", f"{R}/neuf99/fonts/inter-latin-700-normal.ttf"
JAUNE, ENCRE, CREME, ROUGE = (255, 212, 59), (24, 18, 22), (250, 240, 214), (206, 44, 40)
police = functools.lru_cache(None)(lambda f, s: ImageFont.truetype(f, s))
def pre(im):
    a = np.asarray(im, np.float32); al = a[..., 3:] / 255; return np.dstack([a[..., 2::-1] * al, a[..., 3:]])
def pose(im, c, x, y, op=1.):
    """pose un calque droit, coin haut-gauche entier"""
    x, y = int(round(x)), int(round(y)); h, w = c.shape[:2]; x0, y0, x1, y1 = max(0, x), max(0, y), min(im.shape[1], x + w), min(im.shape[0], y + h)
    if x1 <= x0 or y1 <= y0 or op <= 0: return
    z = c[y0 - y:y1 - y, x0 - x:x1 - x] * op; im[y0:y1, x0:x1] = im[y0:y1, x0:x1] * (1 - z[..., 3:] / 255) + z[..., :3]
def tourne(im, c, x, y, k=1., deg=0., op=1., ancre=None):
    """pose un calque agrandi et tourné autour de son ancre (centre par défaut), au point (x, y)"""
    if k <= .01 or op <= 0: return
    h, w = c.shape[:2]; ax, ay = ancre or (w / 2, h / 2); C, S = math.cos(math.radians(deg)) * k, math.sin(math.radians(deg)) * k; M = np.array([[C, -S, x - C * ax + S * ay], [S, C, y - S * ax - C * ay]])
    P = M @ np.array([[0, w, w, 0], [0, 0, h, h], [1, 1, 1, 1.]]); x0, y0 = np.maximum(np.floor(P.min(1)).astype(int) - 1, 0); x1, y1 = np.minimum(np.ceil(P.max(1)).astype(int) + 1, (im.shape[1], im.shape[0]))
    if x1 <= x0 or y1 <= y0: return
    M[:, 2] -= (x0, y0); z = cv2.warpAffine(c, M, (int(x1 - x0), int(y1 - y0)), flags=cv2.INTER_AREA if k < .8 else cv2.INTER_LINEAR) * op; im[y0:y1, x0:x1] = im[y0:y1, x0:x1] * (1 - z[..., 3:] / 255) + z[..., :3]
ressort = lambda u: 0. if u <= 0 else 1. if u >= 1 else 1 - math.exp(-5.5 * u) * math.cos(9.5 * u) * (1 - u)          # apparition avec un petit rebond

# ------------------------------------------------ sous-titres
def groupes(mots, maxw=4, maxc=20):
    out, cur = [], []
    for m in mots:
        if cur and (len(cur) >= maxw or len(" ".join(x[0] for x in cur + [m])) > maxc): out.append(cur); cur = []
        cur.append(m)
        if m[0][-1] in ".?!…:,": out.append(cur); cur = []
    out += [cur] if cur else []
    for i in range(1, len(out)):                                         # pas de mot tout seul à la ligne suivante
        if len(out[i]) == 1 and len(out[i - 1]) >= 3 and out[i - 1][-1][0][-1] not in ".?!…:,": out[i].insert(0, out[i - 1].pop())
    return out
@functools.lru_cache(4096)
def ligne(mots, actif, taille=74):
    f = police(OSW, taille); im = Image.new("RGBA", (W, taille * 2)); d = ImageDraw.Draw(im); esp = [0 if w.endswith("-") else 18 for w in mots]; esp[-1] = 0; x = (W - sum(d.textlength(w, font=f) + e for w, e in zip(mots, esp))) / 2
    for j, w in enumerate(mots): d.text((x, 14), w, font=f, fill=JAUNE if j == actif else "white", stroke_width=7, stroke_fill=ENCRE); x += d.textlength(w, font=f) + esp[j]
    return pre(im)
class SousTitres:
    def __init__(self, repliques, y=1400):
        """repliques : [(début, [(mot, a, b)])]"""
        self.y = y; self.g = []
        for t0, mots in repliques:
            gs = groupes(mots)
            for i, g in enumerate(gs):
                fin = g[-1][2] + .22; fin = min(fin, gs[i + 1][0][1]) if i + 1 < len(gs) else fin; self.g.append((t0 + g[0][1], t0 + fin, [(w, t0 + a) for w, a, b in g]))
    def pose(self, im, t):
        for a, b, g in self.g:
            if a <= t < b: pose(im, ligne(tuple(w for w, _ in g), max(k for k, (_, s) in enumerate(g) if t >= s)), 0, self.y); return
    def srt(self):
        f = lambda t: f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{int(t % 60):02d},{int(t % 1 * 1000):03d}"
        return "".join(f"{i}\n{f(a)} --> {f(b)}\n{' '.join(w for w, _ in g).replace('- ', '-')}\n\n" for i, (a, b, g) in enumerate(self.g, 1))

@functools.lru_cache(256)
def texte(txt, taille, coul=JAUNE, bord=9, f=OSW):
    p = police(f, taille); l, h = int(p.getlength(txt)) + 2 * bord + 8, int(taille * 1.45); im = Image.new("RGBA", (l, h)); ImageDraw.Draw(im).text((l / 2, h / 2), txt, font=p, fill=coul, stroke_width=bord, stroke_fill=ENCRE, anchor="mm"); return pre(im)

# ------------------------------------------------ dessins au trait (dessinés 3 fois plus grands, puis réduits)
def toile(l, h, k=3): im = Image.new("RGBA", (l * k, h * k)); return im, ImageDraw.Draw(im), k
def fini(im, k=3): return pre(im.resize((im.width // k, im.height // k), Image.LANCZOS))
@functools.lru_cache(256)
def etiquette(txt, taille=120, fond=(255, 214, 70), encre=(150, 24, 24), pale=None):
    """étiquette de prix en carton (trou à gauche) ; pale : couleur des caractères après le premier ; renvoie le calque et la position des caractères"""
    p = police(OSW, taille); lt = p.getlength(txt); l, h = int(lt + taille * 1.55), int(taille * 1.62); im, d, k = toile(l + 20, h + 20); P = lambda *q: [((x + 10) * k, (y + 10) * k) for x, y in q]; e = taille * .42; ep = max(4, taille * .055)
    pol = P((e, 0), (l, 0), (l, h), (e, h), (0, h * .70), (0, h * .30)); d.polygon(pol, fill=fond + (255,)); d.polygon(P((e, h * .84), (l, h * .84), (l, h), (e, h), (e * .62, h * .92)), fill=tuple(int(c * .84) for c in fond) + (255,)); d.line(pol + pol[:2], fill=ENCRE + (255,), width=int(ep * k), joint="curve")
    r = taille * .10; c = P((e * .72, h / 2))[0]; d.ellipse([c[0] - r * k, c[1] - r * k, c[0] + r * k, c[1] + r * k], fill=(255, 255, 255, 255), outline=ENCRE + (255,), width=int(ep * k * .8))
    x0 = e + taille * .36; pk = police(OSW, taille * k)
    for i, ch in enumerate(txt): d.text(((x0 + 10) * k + pk.getlength(txt[:i]), (h * .47 + 10 + taille * .39) * k), ch, font=pk, fill=(pale if pale and i else encre) + (255,), anchor="ls")
    return fini(im), [x0 + 10 + p.getlength(txt[:i]) for i in range(len(txt) + 1)], h / 2 + 10
@functools.lru_cache(16)
def fleche(l, h, deg=0, coul=(255, 255, 255), bord=7):
    """grosse flèche dessinée (la police n'en a pas) ; 0 = vers la droite, 90 = vers le bas"""
    n = max(l, h) + 40; im, d, k = toile(n, n); C, S = math.cos(math.radians(deg)), math.sin(math.radians(deg)); q = [(-l / 2, -h * .17), (l * .05, -h * .17), (l * .05, -h / 2), (l / 2, 0), (l * .05, h / 2), (l * .05, h * .17), (-l / 2, h * .17)]
    q = [((n / 2 + x * C - y * S) * k, (n / 2 + x * S + y * C) * k) for x, y in q]; d.polygon(q, fill=coul + (255,)); d.line(q + q[:2], fill=ENCRE + (255,), width=bord * k, joint="curve"); return fini(im)
@functools.lru_cache(64)
def carte(l, h, lignes, fond=CREME, bord=6, rayon=26):
    """carton illustré ; lignes : ((texte, taille, couleur, y), …) centrées"""
    im, d, k = toile(l + 24, h + 24); d.rounded_rectangle([12 * k, 12 * k, (l + 12) * k, (h + 12) * k], rayon * k, fill=fond + (255,), outline=ENCRE + (255,), width=bord * k)
    for t, s, c, y in lignes: d.text(((l / 2 + 12) * k, (y + 12) * k), t, font=police(OSW, s * k), fill=c + (255,), anchor="mm")
    return fini(im)
@functools.lru_cache(16)
def reponse(l, h, lettre, lignes, taille=50, juste=False):
    im, d, k = toile(l + 24, h + 24); f = (74, 150, 84) if juste else CREME; c = (255, 255, 255) if juste else ENCRE; d.rounded_rectangle([12 * k, 12 * k, (l + 12) * k, (h + 12) * k], 26 * k, fill=f + (255,), outline=ENCRE + (255,), width=6 * k)
    r = h * .33; x = h * .5; d.ellipse([(12 + x - r) * k, (12 + h / 2 - r) * k, (12 + x + r) * k, (12 + h / 2 + r) * k], fill=JAUNE + (255,), outline=ENCRE + (255,), width=5 * k); d.text(((12 + x) * k, (11 + h / 2) * k), lettre, font=police(OSW, int(r * 1.25 * k)), fill=ENCRE + (255,), anchor="mm")
    for i, t in enumerate(lignes): d.text(((12 + h) * k, (12 + h / 2 + (i - (len(lignes) - 1) / 2) * taille * 1.16) * k), t, font=police(OSW, taille * k), fill=c + (255,), anchor="lm")
    return fini(im)

# ------------------------------------------------ vieux film
_g = [cv2.GaussianBlur(np.random.default_rng(s).normal(0, 1, (H + 64, W + 64)).astype(np.float32), (0, 0), .9) for s in range(3)]
_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32); _u, _v = (_xx - W / 2) / (W / 2), (_yy - H / 2) / (H / 2)
_vig = 1 - .42 * np.clip((_u ** 2 * .75 + _v ** 2 * .85) - .35, 0, 1) ** 1.1
def _coins(r=70, m=10): a = np.zeros((H, W), np.uint8); cv2.rectangle(a, (m + r, m), (W - m - r, H - m), 255, -1); cv2.rectangle(a, (m, m + r), (W - m, H - m - r), 255, -1); [cv2.circle(a, (x, y), r, 255, -1, cv2.LINE_AA) for x in (m + r, W - m - r) for y in (m + r, H - m - r)]; return cv2.GaussianBlur(a.astype(np.float32) / 255, (0, 0), 3)
_co = _coins()
def film(im, t, grain=7.):
    """noir et blanc 1930 : gris contrasté, vignettage, grain léger, poussières (changent 15 fois par seconde), coins arrondis"""
    i = int(t * 15); g = np.random.default_rng(i); y = im[..., 0] * .114 + im[..., 1] * .587 + im[..., 2] * .299; y = np.clip((y - 16) * 1.12, 0, 255); y = 255 * (y / 255) ** .94; dx, dy = g.integers(0, 64, 2); y = y * _vig * (1 + .012 * math.sin(t * 9.1)) + _g[i % 3][dy:dy + H, dx:dx + W] * grain * 1.6
    if g.random() < .30: x = int(g.integers(60, W - 60)); y[:, x:x + 2] += 38 * (g.random() - .3)
    for _ in range(int(g.integers(0, 4))): cv2.circle(y, (int(g.integers(0, W)), int(g.integers(0, H))), int(g.integers(1, 4)), float(g.choice([25, 235])), -1, cv2.LINE_AA)
    y = np.clip(y, 0, 255) * _co; return np.dstack([y * .985, y, y * 1.0])
