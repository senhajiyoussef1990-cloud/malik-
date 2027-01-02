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
def dents(t):   # une incisive en coupe : l'émail orange, chargé de fer, devant ; la dentine, plus tendre, s'use derrière : biseau toujours coupant
    m, d = toile((34, 48, 42)); k = lis(.3, 1.0, t); q = lis(1.2, 1.9, t); rect(d, 196, 0, 348, 74, (196, 112, 108), 0); E = [(226, 60), (250, 60), (250, 262), (240, 246)]; h = 262 - 90 * lis(.9, 2.2, t)
    poly(d, [(250, 60), (318, 60), (318, h - 40 if h < 262 else 222), (250, 256)], (238, 226, 198)); poly(d, E, (226, 122, 34)); poly(d, [(226, 60), (231, 60), (243, 248), (240, 246)], (246, 164, 76))
    if k > .5: d.line((150 * K, 150 * K, 232 * K, 150 * K), fill=O, width=3 * K); mot(d, 142, 138, 'ÉMAIL + FER', 20, (255, 176, 90), 'rm'); mot(d, 142, 162, 'très dur', 17, B, 'rm', 'SemiBold')
    if q > .5: d.line((296 * K, 120 * K, 372 * K, 120 * K), fill=O, width=3 * K); mot(d, 380, 108, 'DENTINE', 20, (238, 226, 198), 'lm'); mot(d, 380, 132, 's’use plus vite', 17, B, 'lm', 'SemiBold')
    if t > 2.0: mot(d, 268, 282, 'LE BORD RESTE COUPANT', 19, B)
    return m
def castor(d, x, y, s=1, c=(112, 72, 42)):   # petite silhouette, tête à droite
    poly(d, [(x - 20 * s, y), (x - 44 * s, y - 5 * s), (x - 50 * s, y + 2 * s), (x - 44 * s, y + 8 * s), (x - 20 * s, y + 6 * s)], (62, 46, 38)); ell(d, x, y, 25 * s, 14 * s, c); ell(d, x + 25 * s, y - 6 * s, 12 * s, 10 * s, c); ell(d, x + 20 * s, y - 15 * s, 4 * s, 4 * s, (84, 54, 32)); ell(d, x + 29 * s, y - 9 * s, 1.8 * s, 1.8 * s, (20, 14, 10)); ell(d, x + 36 * s, y - 5 * s, 2.5 * s, 2.5 * s, (40, 26, 20))
def hutte(t):   # la hutte en coupe : chambre au sec au-dessus de l'eau, tunnel d'entrée noyé
    m, d = toile((176, 206, 222)); rect(d, 0, 160, 520, 300, (52, 104, 124), 0); rect(d, 0, 268, 520, 300, (92, 72, 50), 0); P = [(290 + 190 * math.cos(a), 272 - 226 * math.sin(a) ** .9) for a in [math.pi * i / 40 for i in range(41)]]; poly(d, P, (124, 92, 58))
    for i in range(90):
        a = math.pi * (.04 + .92 * ((i * 53) % 90) / 90); r = .55 + .4 * ((i * 37) % 11) / 11; x, y = 290 + 190 * r * math.cos(a), 272 - 226 * r * math.sin(a); g = ((i * 29) % 17 - 8) / 9; d.line(((x - 16) * K, (y - 9 * g) * K, (x + 16) * K, (y + 9 * g) * K), fill=(160, 124, 82) if i % 2 else (90, 64, 40), width=3 * K)
    V = (48, 34, 24); ell(d, 300, 116, 74, 38, V); rect(d, 228, 116, 372, 154, V, 8); k = lis(.5, 1.0, t)
    T = [(252, 150), (206, 196), (158, 236), (96, 240)]; poly(d, [(238, 156), (274, 156), (232, 214), (176, 258), (88, 260), (88, 222), (154, 220), (196, 186)], (40, 84, 102))
    castor(d, 312, 139, .95)
    if t > .5: u = lis(.7, 2.3, t) * 2.999; i = int(u); f = u - i; x = T[3 - i][0] + (T[2 - i][0] - T[3 - i][0]) * f; y = T[3 - i][1] + (T[2 - i][1] - T[3 - i][1]) * f; castor(d, x, y, .5)
    if k > .5: mot(d, 300, 64, 'CHAMBRE AU SEC', 18, B)
    if t > 1.3: mot(d, 16, 282, 'ENTRÉE SOUS L’EAU', 19, B, 'lm')
    return m
def araignee(d, x, y, s=1, c=(92, 66, 46)):
    for j in range(4):
        for q in (-1, 1): a = (.35, .1, -.25, -.6)[j]; d.line((x * K, y * K, (x + q * 13 * s) * K, (y - (9 + 16 * a) * s) * K, (x + q * 21 * s) * K, (y + (7 - 14 * a) * s) * K), fill=(54, 38, 28), width=max(1, int(2.4 * s * K)), joint='curve')
    ell(d, x, y - 4 * s, 9 * s, 10 * s, c); ell(d, x, y + 7 * s, 5 * s, 5 * s, (70, 50, 36))
def bus(d, x, y, l=150): rect(d, x, y - 46, x + l, y - 9, (236, 176, 52), 7); [rect(d, x + 9 + i * (l - 14) / 5, y - 40, x + 3 + (i + 1) * (l - 14) / 5, y - 26, (70, 96, 112), 3) for i in range(5)]; [(ell(d, x + u, y - 9, 9, 9, (40, 40, 44)), ell(d, x + u, y - 9, 4, 4, (170, 170, 174))) for u in (28, l - 28)]
def pont(t):   # la rivière en coupe : un fil de 25 m, deux autobus bout à bout
    m, d = toile((176, 208, 214)); rect(d, 0, 236, 520, 300, (58, 108, 120), 0); poly(d, [(0, 150), (62, 156), (96, 300), (0, 300)], (104, 82, 52)); poly(d, [(520, 150), (458, 156), (424, 300), (520, 300)], (104, 82, 52)); poly(d, [(0, 142), (60, 148), (66, 160), (0, 162)], (92, 138, 62)); poly(d, [(520, 142), (460, 148), (454, 160), (520, 162)], (92, 138, 62))
    for x in (30, 490): rect(d, x - 7, 60, x + 7, 152, (92, 70, 48), 3); [ell(d, x + u, v, 27, 22, (72, 120, 54)) for u, v in ((-10, 62), (12, 54), (0, 40))]
    k = lis(.3, 1.3, t); P = [((40 + 440 * u) * K, (92 + 26 * math.sin(math.pi * u)) * K) for u in [k * i / 40 for i in range(41)]]; d.line(P, fill=B, width=3 * K, joint='curve')
    if t > .9: u = .5; araignee(d, 260, 132, .7)
    if t > 1.2: mot(d, 260, 74, '25 MÈTRES', 26, (34, 52, 44))
    if t > 1.6: bus(d, 106, 236); bus(d, 264, 236); mot(d, 260, 272, 'COMME 2 AUTOBUS', 20, B)
    return m
def energie(t):   # énergie absorbée avant de casser, à volume égal (Agnarsson 2010) : plus de dix fois le kevlar
    m, d = toile((26, 38, 46)); k = lis(.5, 1.0, t); q = lis(.9, 2.0, t); mot(d, 24, 40, 'ÉNERGIE ABSORBÉE', 20, O, 'lm'); mot(d, 24, 66, 'avant de casser', 17, B, 'lm', 'SemiBold')
    mot(d, 24, 118, 'KEVLAR', 19, B, 'lm'); rect(d, 24, 134, 24 + 42 * k, 166, (230, 196, 70), 5); mot(d, 24, 206, 'FIL DE NADINE', 19, B, 'lm'); rect(d, 24, 222, 24 + 1 + 440 * q, 254, (206, 226, 236), 5)
    if t > 1.9: mot(d, 250, 239, 'PLUS DE 10 FOIS', 20, (30, 44, 52))
    return m
SCH = dict(coupe=coupe_nid, nuit=nuit_froide, dents=dents, hutte=hutte, pont=pont, energie=energie)
if __name__ == '__main__':
    P = Image.new('RGB', (1560, 300 * len(SCH)))
    for j, f in enumerate(SCH.values()):
        for i, t in enumerate((.8, 1.6, 2.6)): P.paste(f(t).resize((520, 300)), (i * 520, j * 300))
    P.save('k/schemas.jpg')
