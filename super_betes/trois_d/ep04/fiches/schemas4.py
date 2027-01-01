# Schémas animés de l'épisode 4 (fenêtres de 520 x 300)
import math
from PIL import Image, ImageDraw
from fiches import police, lis, OR, K
W, HI = 520, 300; B = (255, 255, 255); O = OR[:3]
def toile(c): m = Image.new('RGB', (W * K, HI * K), c); return m, ImageDraw.Draw(m)
def mot(d, x, y, s, t=18, c=B, a='mm', p='Black'): d.text((x * K, y * K), s, font=police(p, t * K), fill=c, anchor=a)
def rect(d, x0, y0, x1, y1, c, r=6): d.rounded_rectangle((x0 * K, y0 * K, x1 * K, y1 * K), r * K, fill=c)
def ell(d, x, y, a, b, c): d.ellipse(((x - a) * K, (y - b) * K, (x + a) * K, (y + b) * K), fill=c)
def poly(d, P, c): d.polygon([(x * K, y * K) for x, y in P], fill=c)
def oiseau(d, x, y, s=1): ell(d, x, y, 11 * s, 8 * s, (196, 160, 120)); ell(d, x + 9 * s, y - 7 * s, 6 * s, 6 * s, (150, 104, 66)); poly(d, [(x + 14 * s, y - 9 * s), (x + 21 * s, y - 6 * s), (x + 14 * s, y - 4 * s)], (40, 40, 46)); poly(d, [(x - 9 * s, y - 3 * s), (x - 20 * s, y + 3 * s), (x - 9 * s, y + 4 * s)], (130, 96, 66))
def coupe_nid(t):   # le nid vu en coupe : un toit commun, des chambres séparées, une entrée par dessous pour chacune
    m, d = toile((150, 186, 206)); rect(d, 0, 272, 520, 300, (176, 128, 78), 0); rect(d, 246, 210, 274, 300, (92, 70, 52), 4); P = [(260 + 226 * math.cos(a), 176 - 132 * math.sin(a)) for a in [math.pi * i / 40 for i in range(41)]]; poly(d, P + [(40, 216), (482, 216)], (186, 146, 84))
    for i in range(70): a = math.pi * (i + .5) / 70; r = .80 + .17 * ((i * 37) % 10) / 10; x, y = 260 + 226 * r * math.cos(a), 176 - 132 * r * math.sin(a); d.line((x * K, y * K, (x + 15 * math.cos(a + .5)) * K, (y - 9 * math.sin(a + .5)) * K), fill=(214, 178, 112) if i % 2 else (148, 112, 62), width=2 * K)
    for i in range(7):
        k = lis(.5 + .2 * i, .8 + .2 * i, t); x = 80 + 60 * i; y = 176 - 26 * math.sin(math.pi * i / 6)
        if k > .02: rect(d, x - 7, y, x + 7, 222, (74, 52, 32), 2); ell(d, x, y, 24 * k, 19 * k, (74, 52, 32))
        if k > .9: oiseau(d, x - 2, y + 5, .85)
    if t > .2: mot(d, 260, 84, 'UN SEUL TOIT', 20, (52, 34, 16))
    if t > 2.1: mot(d, 260, 250, 'UNE CHAMBRE PAR COUPLE', 20, B)
    return m
def thermo(d, x, v, c, k): rect(d, x - 13, 62, x + 13, 226, (236, 240, 244), 13); ell(d, x, 232, 24, 24, (236, 240, 244)); ell(d, x, 232, 17, 17, c); h = 150 * v * k; rect(d, x - 7, 222 - h, x + 7, 236, c, 5)
def nuit_froide(t):   # nuit froide : dehors moins de 10 degrés, plus de 20 dans la chambre où les oiseaux se serrent
    m, d = toile((20, 28, 52)); k = lis(.3, 1.5, t); q = lis(.9, 1.3, t); rect(d, 260, 0, 520, 300, (92, 66, 38), 0)
    for i in range(16): ell(d, 18 + (i * 67) % 230, 14 + (i * 41) % 250, 1.5, 1.5, (190, 200, 230))
    thermo(d, 62, .30, (110, 180, 245), k); thermo(d, 322, .80, (240, 130, 70), k); mot(d, 130, 34, 'DEHORS', 20, B); mot(d, 390, 34, 'LA CHAMBRE', 20, B)
    if q > .5: mot(d, 166, 128, 'MOINS', 19, (160, 206, 250)); mot(d, 166, 160, 'DE 10 °C', 24, (160, 206, 250)); mot(d, 428, 112, 'PLUS', 19, (255, 190, 130)); mot(d, 428, 144, 'DE 20 °C', 24, (255, 190, 130))
    for x, y in ((390, 220), (430, 220), (470, 220), (410, 204), (450, 204)): oiseau(d, x, y, 1.1)
    return m
SCH = dict(coupe=coupe_nid, nuit=nuit_froide)
if __name__ == '__main__':
    P = Image.new('RGB', (1560, 600))
    for j, f in enumerate(SCH.values()):
        for i, t in enumerate((.8, 1.6, 2.6)): P.paste(f(t).resize((520, 300)), (i * 520, j * 300))
    P.save('k/schemas.jpg')
