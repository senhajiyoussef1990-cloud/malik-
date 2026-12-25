"""Fenêtre explicative (coin haut de l'image) : une vraie photo de l'animal auquel la voix compare, ou un petit schéma animé.
Entrée de FICHES : (début, fin, x, y, 'fenetre', titre, sous-titre, contenu) ; contenu = 'photo:nom.jpg' (avec crédit dans PHOTOS) ou 'schema:nom'."""
import os, math, numpy as np
from PIL import Image, ImageDraw
from fiches import police, lis, OR, BL, GR, K
W, HI = 520, 300; H = HI + 96; ICI = os.path.dirname(os.path.abspath(__file__)) + '/photos/'
try: from credits import PHOTOS
except ImportError: PHOTOS = {}
def cadre(x):
    f = Image.new('RGBA', (W * K, H * K)); d = ImageDraw.Draw(f); d.rounded_rectangle((0, 0, W * K - 1, H * K - 1), 18 * K, fill=(14, 22, 18, 225)); y = HI + 14
    d.text((24 * K, y * K), x[5], font=police('Black', 27 * K), fill=OR); d.text((24 * K, (y + 38) * K), x[6], font=police('SemiBold', 21 * K), fill=GR); return f
def masque():
    m = Image.new('L', (W * K, H * K)); ImageDraw.Draw(m).rounded_rectangle((8 * K, 8 * K, (W - 8) * K, HI * K), 13 * K, fill=255); return m
def photo(nom, k, credit):   # léger zoom
    m = PH.setdefault(nom, Image.open(ICI + nom).convert('RGB')); r = W / HI; w, h = m.size; cw = min(w, h * r) / (1 + .1 * k); ch = cw / r
    m = m.resize((W * K, HI * K), Image.LANCZOS, (max(0, (w - cw) / 2), max(0, (h - ch) / 2), min(w, (w + cw) / 2), min(h, (h + ch) / 2))); d = ImageDraw.Draw(m); f = police('SemiBold', 12 * K); d.text(((W - 18) * K, (HI - 6) * K), credit, font=f, fill=(255, 255, 255), anchor='rs', stroke_width=K, stroke_fill=(0, 0, 0)); return m
PH = {}
def codes(t):   # trois espèces, trois rythmes de flashs
    m = Image.new('RGB', (W * K, HI * K), (10, 18, 34)); d = ImageDraw.Draw(m); g = Image.new('L', m.size); e = ImageDraw.Draw(g)
    for i, (n, c) in enumerate((('ESPÈCE 1', (0,)), ('ESPÈCE 2', (0, .45)), ('ESPÈCE 3', (0, .3, .6)))):
        y = 62 + i * 88; d.text((28 * K, y * K), n, font=police('Black', 20 * K), fill=(255, 255, 255), anchor='lm'); u = t % 2.1
        for j, a in enumerate(c):
            on = lis(a, a + .08, u) * (1 - lis(a + .16, a + .4, u)); x = 210 + 90 * j; q = int(60 + 195 * on); d.ellipse(((x - 15) * K, (y - 15) * K, (x + 15) * K, (y + 15) * K), fill=(int(q * .82), q, int(q * .25)))
            e.ellipse(((x - 30) * K, (y - 30) * K, (x + 30) * K, (y + 30) * K), fill=int(150 * on))
    from PIL import ImageFilter
    a = np.asarray(m).astype(np.float32); h = np.asarray(g.resize((W, HI)).filter(ImageFilter.GaussianBlur(11)).resize(m.size)).astype(np.float32)[..., None] / 255
    return Image.fromarray((a + h * np.array([170, 210, 60])).clip(0, 255).astype(np.uint8))
def coeur(t):   # tracé du cœur : les battements s'espacent
    m = Image.new('RGB', (W * K, HI * K), (12, 26, 20)); d = ImageDraw.Draw(m)
    for x in range(0, W, 40): d.line((x * K, 0, x * K, HI * K), fill=(24, 46, 36), width=K)
    for y in range(0, HI, 40): d.line((0, y * K, W * K, y * K), fill=(24, 46, 36), width=K)
    B = [45, 105, 165, 225, 320, 440]; P = []; X = min(W - 14, 14 + t / 3.2 * W)
    for i in range(int(14 * 2), int(X * 2)):
        x = i / 2; y = 165
        for b in B: u = x - b; y -= 95 * math.exp(-(u / 3.2) ** 2) - 34 * math.exp(-((u - 8) / 3.5) ** 2) + 13 * math.exp(-((u + 14) / 5) ** 2) * 1
        P.append((x * K, y * K))
    if len(P) > 1: d.line(P, fill=(120, 240, 140), width=4 * K, joint='curve'); x, y = P[-1]; d.ellipse((x - 7 * K, y - 7 * K, x + 7 * K, y + 7 * K), fill=(220, 255, 220))
    return m
def oeufs(t):   # l'œuf du coucou s'entoure
    m = PH.setdefault('nid', Image.open(ICI + 'nid.jpg').convert('RGB').resize((W * K, HI * K), Image.LANCZOS)).copy(); k = lis(.7, 1.2, t)
    if k > 0: d = ImageDraw.Draw(m); d.arc((238 * K, 143 * K, 462 * K, 268 * K), -90, -90 + 360 * k, fill=OR[:3], width=5 * K)
    if k > .9: d.text((350 * K, 128 * K), 'COUCOU', font=police('Black', 22 * K), fill=OR[:3], anchor='ms', stroke_width=2 * K, stroke_fill=(20, 24, 18))
    return m
S = dict(codes=codes, coeur=coeur, oeufs=oeufs)
try: from schemas3 import SCH; S.update(SCH)
except ImportError: pass
M = None; CA = {}
def dessine(x, t):
    global M
    if M is None: M = masque()
    f = CA.setdefault(x[:7], cadre(x)).copy(); g, n = x[7].split(':'); c = photo(n, t / (x[1] - x[0]), PHOTOS.get(n, '')) if g == 'photo' else S[n](max(0, t - .4)); z = Image.new('RGBA', f.size); z.paste(c.convert('RGBA'), (0, 0)); f.paste(z, (0, 0), M)
    return np.asarray(f.resize((W, H), Image.LANCZOS)).astype(np.float32)
def pose_fenetre(im, x, t):   # la fenêtre s'ouvre et se referme
    dur = x[1] - x[0]; k = lis(0, .35, t) * (1 - lis(dur - .35, dur, t))
    if k <= 0.02: return
    m = dessine(x, t); e = x[8] if len(x) > 8 else 1; s = (.8 + .2 * k) * e   # 9e valeur, facultative : taille
    if s < .995: q = Image.fromarray(m.astype(np.uint8), 'RGBA').resize((int(W * s), int(H * s)), Image.LANCZOS); m = np.asarray(q).astype(np.float32)
    h, w = m.shape[:2]; X = int(x[2] + (W * e - w) / 2); Y = int(x[3] + (H * e - h) / 2); a = m[..., 3:] / 255 * k; z = im[Y:Y + h, X:X + w]; z[:] = z * (1 - a) + m[..., :3] * a
