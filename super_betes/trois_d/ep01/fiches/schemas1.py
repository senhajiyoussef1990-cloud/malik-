# Schémas animés de l'épisode 1 (fenêtres de 520 x 300) : cycle de la méduse, papillon/chenille, cellule au gel, durée de vie, frise, thermomètre, patte qui repousse
import math
from PIL import Image, ImageDraw
from fiches import police, lis, OR, K
W, HI = 520, 300; F = (14, 34, 48); B = (255, 255, 255); O = OR[:3]
def toile(c=F): m = Image.new('RGB', (W * K, HI * K), c); return m, ImageDraw.Draw(m)
def mot(d, x, y, s, t=18, c=B, a='mm', p='Black'): d.text((x * K, y * K), s, font=police(p, t * K), fill=c, anchor=a)
def mix(a, b, k): return tuple(int(u + (v - u) * k) for u, v in zip(a, b))
def fleche(d, x0, y0, x1, y1, k, c=O, e=5):   # flèche qui se trace
    if k <= .02: return
    x, y = x0 + (x1 - x0) * k, y0 + (y1 - y0) * k; d.line((x0 * K, y0 * K, x * K, y * K), fill=c, width=e * K); a = math.atan2(y1 - y0, x1 - x0)
    d.polygon([((x + 13 * math.cos(a + q)) * K, (y + 13 * math.sin(a + q)) * K) for q in (0, 2.3, -2.3)], fill=c)
def meduse(d, x, y, s, t=0):
    c = (200, 228, 240); q = 1 + .06 * math.sin(t * 5)
    for i in range(7): u = (i - 3) / 3 * .8; d.line([((x + u * s * q + 3 * math.sin(t * 4 + i + j)) * K, (y + j * s * .28) * K) for j in range(5)], fill=(150, 190, 210), width=2 * K)
    d.pieslice(((x - s * q) * K, (y - s * 1.15) * K, (x + s * q) * K, (y + s * 1.0) * K), 180, 360, fill=(88, 140, 170), outline=c, width=2 * K); d.ellipse(((x - s * .28) * K, (y - s * .75) * K, (x + s * .28) * K, (y - s * .12) * K), fill=(226, 92, 58))
def polype(d, x, y, s):
    d.line((x * K, y * K, x * K, (y - s * 1.5) * K), fill=(190, 140, 90), width=5 * K)
    for i in range(7): a = math.pi * (1.1 + .8 * i / 6); d.line((x * K, (y - s * 1.5) * K, (x + s * .8 * math.cos(a)) * K, (y - s * 1.5 + s * .8 * math.sin(a)) * K), fill=(240, 226, 206), width=3 * K)
    d.ellipse(((x - 7) * K, (y - s * 1.5 - 9) * K, (x + 7) * K, (y - s * 1.5 + 7) * K), fill=(222, 150, 100))
def cycle(t):   # la plupart des méduses : polype, méduse, fin
    m, d = toile(); polype(d, 95, 205, 52); mot(d, 95, 238, 'POLYPE'); fleche(d, 150, 160, 205, 160, lis(.3, .8, t))
    if t > .8: meduse(d, 262, 165, 34, t); mot(d, 262, 238, 'MÉDUSE')
    fleche(d, 318, 160, 373, 160, lis(1.3, 1.8, t))
    if t > 1.8: d.line((412 * K, 135 * K, 456 * K, 185 * K), fill=(235, 90, 80), width=7 * K); d.line((456 * K, 135 * K, 412 * K, 185 * K), fill=(235, 90, 80), width=7 * K); mot(d, 434, 238, 'FIN')
    mot(d, 260, 42, 'LES AUTRES MÉDUSES', 20, O); return m
def cellule(t):   # la glace se forme autour, le sucre reste dedans
    m, d = toile((26, 52, 78)); k = lis(.6, 2.6, t); import random; r = random.Random(4)
    for i in range(46):
        x, y = r.uniform(0, W), r.uniform(0, HI); s = r.uniform(12, 26) * k; a0 = r.uniform(0, 1)
        if ((x - 260) / 170) ** 2 + ((y - 150) / 112) ** 2 < 1.25 or s < 2 or (x < 125 and y < 66) or (320 < x < 450 and y > 236): continue
        for j in range(3): a = a0 + j * math.pi / 3; d.line(((x - s * math.cos(a)) * K, (y - s * math.sin(a)) * K, (x + s * math.cos(a)) * K, (y + s * math.sin(a)) * K), fill=(196, 230, 250), width=3 * K)
    d.ellipse((100 * K, 48 * K, 420 * K, 252 * K), fill=(196, 92, 84), outline=(246, 178, 160), width=5 * K); d.ellipse((222 * K, 112 * K, 298 * K, 188 * K), fill=(128, 48, 66))
    for i in range(16):
        a = i * 2.4; R = .45 + .42 * ((i * 7) % 5) / 5; x, y = 260 + 145 * R * math.cos(a), 150 + 88 * R * math.sin(a); q = 6 * lis(.05 * i, .05 * i + .4, t)
        if q > 1: d.rectangle(((x - q) * K, (y - q) * K, (x + q) * K, (y + q) * K), fill=(255, 244, 214))
    mot(d, 16, 26, 'GLACE', 19, (214, 238, 252), 'lm'); d.line((262 * K, 226 * K, 330 * K, 268 * K), fill=(255, 244, 214), width=2 * K); mot(d, 338, 274, 'SUCRE', 19, (255, 244, 214), 'lm'); return m
def ages(t):   # durée de vie : souris / Bernard
    m, d = toile((40, 28, 22))
    for y, n, a, c in ((92, 'SOURIS', 3, (170, 170, 176)), (206, 'BERNARD', 37, O)):
        k = lis(.2, .2 + .35 + 1.5 * a / 37, t); mot(d, 28, y - 34, n, 20, B, 'lm'); d.rounded_rectangle((28 * K, (y - 16) * K, 492 * K, (y + 20) * K), 8 * K, fill=(66, 50, 42)); d.rounded_rectangle((28 * K, (y - 16) * K, (28 + max(14, 464 * a / 37 * k)) * K, (y + 20) * K), 8 * K, fill=c)
        mot(d, 492, y - 34, f'{round(a * k)} ANS' + ('' if a < 9 else ' (RECORD)'), 20, c, 'rm')
    return m
def frise(t):   # ce que Jean-Claude a peut-être traversé
    m, d = toile((12, 30, 46)); k = lis(.1, 1.4, t); y = 158; d.line((30 * K, y * K, (30 + 460 * k) * K, y * K), fill=O, width=6 * K)
    for i, (a, n) in enumerate(((1643, 'LOUIS XIV'), (1879, 'AMPOULE'), (1926, 'TÉLÉ'), (1991, 'WEB'))):
        x = 55 + (a - 1643) / 348 * 405
        if 30 + 460 * k < x: continue
        h = -1 if i % 2 else 1; d.ellipse(((x - 9) * K, (y - 9) * K, (x + 9) * K, (y + 9) * K), fill=B); d.line((x * K, y * K, x * K, (y - h * 38) * K), fill=B, width=2 * K); q = max(62, min(x, 458)); mot(d, q, y - h * 84, str(a), 19, O); mot(d, q, y - h * 58, n, 19)
    return m
def thermo(t, a=-272, b=150):
    m, d = toile((30, 24, 34)); k = lis(.4, 2.0, t); y = lambda v: 250 - (v + 273) / 473 * 205; v = 20 + (a - 20) * k if b is None else 20 + (b - 20) * k; c = (110, 180, 255) if b is None else (240, 96, 60)
    d.rounded_rectangle((70 * K, 30 * K, 104 * K, 262 * K), 17 * K, fill=(70, 62, 78)); d.ellipse((60 * K, 236 * K, 114 * K, 290 * K), fill=c); d.rounded_rectangle((78 * K, y(v) * K, 96 * K, 262 * K), 8 * K, fill=c)
    for q, n in ((100, 'EAU BOUILLANTE  100 °C'), (0, 'GLACE  0 °C'), (-89, 'RECORD EN ANTARCTIQUE  -89 °C')): d.line((108 * K, y(q) * K, 124 * K, y(q) * K), fill=(190, 190, 200), width=2 * K); mot(d, 132, y(q), n, 16, (205, 205, 215), 'lm', 'SemiBold')
    mot(d, 492, 254 if b is None else 34, f'{round(v)} °C', 34, c, 'rm'); return m
froid = lambda t: thermo(t, b=None)
chaud = lambda t: thermo(t)
def metamorphose(t):   # deux vraies photos ; la flèche part du mauvais côté
    from fenetres import ICI, PH
    m, d = toile()
    for n, x in (('papillon.jpg', 0), ('chenille.jpg', 264)):
        if n not in PH: q = Image.open(ICI + n).convert('RGB'); w, h = q.size; r = 256 / HI; cw = min(w, h * r); ch = cw / r; PH[n] = q.resize((256 * K, HI * K), Image.LANCZOS, (max(0, (w - cw) / 2), max(0, (h - ch) / 2), min(w, (w + cw) / 2), min(h, (h + ch) / 2)))
        m.paste(PH[n], (x * K, 0))
    from credits import PHOTOS
    for n, x, a in (('papillon.jpg', 14, 'ls'), ('chenille.jpg', 504, 'rs')): d.text((x * K, 292 * K), PHOTOS.get(n, ''), font=police('SemiBold', 11 * K), fill=B, anchor=a, stroke_width=K, stroke_fill=(0, 0, 0))
    k = lis(.8, 1.5, t); d.ellipse((218 * K, 108 * K, 302 * K, 192 * K), fill=(14, 22, 18)); fleche(d, 234, 150, 280, 150, k, O, 9); return m
def pieces(t):   # le magasin de pièces détachées de Kévin : chaque pièce se coche
    m, d = toile((22, 40, 34)); mot(d, 260, 34, 'OUVERT 7 JOURS SUR 7', 20, O)
    for i, n in enumerate(('PATTE', 'QUEUE', 'MOELLE', 'CŒUR', 'YEUX', 'CERVEAU')):
        x, y = 26 + 246 * (i % 2), 66 + 74 * (i // 2); k = lis(.35 + .38 * i, .65 + .38 * i, t); d.rounded_rectangle((x * K, y * K, (x + 222) * K, (y + 60) * K), 10 * K, fill=mix((34, 56, 48), (44, 96, 66), k)); mot(d, x + 18, y + 30, n, 21, mix((130, 150, 142), B, k), 'lm')
        if k > .05: c = (150, 236, 150); P = [(x + 176, y + 31), (x + 187, y + 42), (x + 206, y + 19)]; q = min(1, k * 2.2); fleches = [P[0], (P[0][0] + (P[1][0] - P[0][0]) * q, P[0][1] + (P[1][1] - P[0][1]) * q)]; r = max(0, (k - .45) / .55); fleches += [(P[1][0] + (P[2][0] - P[1][0]) * r, P[1][1] + (P[2][1] - P[1][1]) * r)] if r else []; d.line([(a * K, b * K) for a, b in fleches], fill=c, width=6 * K, joint='curve')
    return m
SCH = dict(pieces=pieces, cycle=cycle, cellule=cellule, ages=ages, frise=frise, froid=froid, chaud=chaud, metamorphose=metamorphose)
