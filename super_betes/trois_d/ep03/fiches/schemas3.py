# Schémas animés de l'épisode 3 (fenêtres de 520 x 300)
import math
from PIL import Image, ImageDraw
from fiches import police, lis, OR, K
W, HI = 520, 300; B = (255, 255, 255); O = OR[:3]
def toile(c): m = Image.new('RGB', (W * K, HI * K), c); return m, ImageDraw.Draw(m)
def mot(d, x, y, s, t=18, c=B, a='mm', p='Black'): d.text((x * K, y * K), s, font=police(p, t * K), fill=c, anchor=a)
def rect(d, x0, y0, x1, y1, c, r=6): d.rounded_rectangle((x0 * K, y0 * K, x1 * K, y1 * K), r * K, fill=c)
def ressort(t):   # le ressort se comprime, un verrou le bloque, puis il se détend d'un coup
    m, d = toile((40, 28, 20)); c = lis(.2, 1.4, t); v = lis(1.5, 1.8, t); u = lis(2.5, 2.58, t); h = 150 - 95 * c + 110 * u; sol = 258; y = sol - h; x = 190
    P = [((x + (44 if i % 2 else -44) * (0 if i in (0, 14) else 1)) * K, (sol - h * i / 14) * K) for i in range(15)]; d.line(P, fill=(236, 150, 74), width=7 * K, joint='curve'); rect(d, 90, sol, 290, sol + 12, (120, 96, 80)); rect(d, x - 62, y - 14, x + 62, y, O)
    q = v * (1 - u)
    if q > .02: rect(d, x + 130 - 62 * q, y - 24, x + 190 - 62 * q, y - 6, (230, 88, 70)); rect(d, x + 130, y - 24, x + 142, sol, (120, 96, 80))
    n, k = ('COMPRIMÉ', c) if t < 1.5 else ('BLOQUÉ', v) if t < 2.5 else ('LIBÉRÉ !', 1); mot(d, 492, 44, n, 28, (150, 236, 150) if t >= 2.5 else O if t < 1.5 else (240, 120, 100), 'rm'); return m
def immeuble(t):   # le même saut à la taille d'un humain : on passe par-dessus 50 étages
    m, d = toile((24, 38, 62)); rect(d, 0, 268, 520, 300, (46, 58, 52), 0); x0, x1, y0 = 222, 298, 74; rect(d, x0, y0, x1, 268, (120, 132, 152), 3)
    for i in range(25):
        for j in range(5): d.rectangle(((x0 + 7 + 13.4 * j) * K, (y0 + 6 + 7.6 * i) * K, (x0 + 15 + 13.4 * j) * K, (y0 + 10 + 7.6 * i) * K), fill=(250, 224, 140) if (i * 7 + j * 5) % 4 else (84, 96, 118))
    k = lis(.3, 1.9, t); f = lambda u: (60 + 400 * u, 262 - 4 * u * (1 - u) * 232)
    for i in range(int(40 * k)): x, y = f(i / 40); d.ellipse(((x - 3) * K, (y - 3) * K, (x + 3) * K, (y + 3) * K), fill=O)
    x, y = f(k); d.ellipse(((x - 9) * K, (y - 9) * K, (x + 9) * K, (y + 9) * K), fill=(236, 110, 60)); mot(d, 312, 150, '50 ÉTAGES', 21, B, 'lm'); return m
def gravite(t):
    m, d = toile((40, 28, 22))
    for y, n, a, c, f in ((92, 'PILOTE DE CHASSE', 9, (170, 190, 210), '9 g'), (206, 'GINETTE', 100, O, 'PLUS DE 100 g')):
        k = lis(.2, .5 + 1.4 * a / 100, t); mot(d, 28, y - 34, n, 20, B, 'lm'); rect(d, 28, y - 16, 492, y + 20, (66, 50, 42), 8); rect(d, 28, y - 16, 28 + max(14, 464 * a / 100 * k), y + 20, c, 8)
        if k > .6: mot(d, 492, y - 34, f, 20, c, 'rm')
    return m
SCH = dict(ressort=ressort, immeuble=immeuble, gravite=gravite)
