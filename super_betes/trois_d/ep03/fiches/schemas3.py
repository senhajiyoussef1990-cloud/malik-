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
def ell(d, x, y, a, b, c): d.ellipse(((x - a) * K, (y - b) * K, (x + a) * K, (y + b) * K), fill=c)
def poly(d, P, c): d.polygon([(x * K, y * K) for x, y in P], fill=c)
def barres(t, fond, L, dern=492):   # L : (y, nom, part, couleur, texte)
    m, d = toile(fond)
    for y, n, a, c, f in L:
        k = lis(.2, .6 + 1.2 * a, t); mot(d, 28, y - 34, n, 20, B, 'lm'); rect(d, 28, y - 16, 492, y + 20, tuple(int(v + 26) for v in fond), 8); rect(d, 28, y - 16, 28 + max(14, 464 * a * k), y + 20, c, 8)
        if k > .6: mot(d, dern, y - 34, f, 20, c, 'rm')
    return m
def morsure(t): return barres(t, (24, 34, 30), ((92, 'TOI', .055, (170, 190, 210), 'environ 900 N'), (206, 'BRUNO', 1, O, 'PLUS DE 16 000 N')))
def duel(t): return barres(t, (24, 34, 24), ((92, 'ROGER', 1141 / 1180, (170, 190, 210), '1 141 fois son poids'), (206, 'MIMI', 1, O, '1 180 fois son poids')))
def muscles(t):   # tête de crocodile : le gros muscle qui ferme, le petit qui ouvre
    m, d = toile((24, 34, 30)); o = .16 * (1 - lis(.4, 1., t)) + .16 * lis(1.25, 1.6, t) * (1 - lis(1.9, 2.3, t)); V = (92, 116, 84); V2 = (70, 92, 66); jx, jy = 372, 176
    r = lambda P, a: [(jx + (x - jx) * math.cos(a) - (y - jy) * math.sin(a), jy + (x - jx) * math.sin(a) + (y - jy) * math.cos(a)) for x, y in P]
    poly(d, r([(388, 178), (392, 214), (330, 212), (60, 200), (48, 188), (60, 182)], -o), V2); poly(d, [(420, 118), (440, 200), (388, 216), (366, 180), (330, 178), (58, 180), (40, 166), (52, 150), (90, 152), (230, 136), (286, 112), (310, 96), (336, 100), (350, 112)], V); ell(d, 314, 112, 9, 8, (236, 196, 70)); ell(d, 314, 112, 2.5, 7, (20, 20, 20))
    for i in range(11): x = 76 + 25 * i; poly(d, [(x, 178), (x + 11, 178), (x + 5, 193)], (240, 234, 214))
    a = lis(.35, .8, t); b = lis(1.25, 1.6, t); c1 = tuple(int(v * a + w * (1 - a)) for v, w in zip((214, 70, 58), V)); c2 = tuple(int(v * b + w * (1 - b)) for v, w in zip((120, 190, 240), V)); poly(d, [(362, 122), (408, 124), (414, 190), (384, 206), (356, 180)], c1); poly(d, [(424, 150), (434, 152), (434, 196), (426, 196)], c2)
    if a > .5: mot(d, 28, 48, 'POUR FERMER : ÉNORME', 20, (240, 120, 100), 'lm')
    if b > .5: mot(d, 28, 266, 'POUR OUVRIR : TOUT PETIT', 20, (150, 206, 246), 'lm')
    return m
def centri(t):   # vue de dessus : plus le disque tourne, plus la fourmi tire sur son cou
    m, d = toile((40, 32, 24)); cx, cy = 168, 150; w = 1.2 * t + 1.5 * t * t; ell(d, cx, cy, 128, 128, (84, 72, 58)); ell(d, cx, cy, 120, 120, (112, 96, 76))
    for i in range(12): a = w + i * math.pi / 6; d.line([((cx + 104 * math.cos(a)) * K, (cy + 104 * math.sin(a)) * K), ((cx + 116 * math.cos(a)) * K, (cy + 116 * math.sin(a)) * K)], fill=(150, 130, 104), width=4 * K)
    c, s = math.cos(w), math.sin(w); q = lambda r: (cx + r * c, cy + r * s)
    for r, g, col in ((44, 9, (150, 60, 36)), (62, 7, (150, 60, 36)), (84, 13, (60, 34, 26))): ell(d, *q(r), g, g, col)
    d.line([(q(44)[0] * K, q(44)[1] * K), (q(84)[0] * K, q(84)[1] * K)], fill=(120, 48, 30), width=5 * K); rect(d, q(32)[0] - 6, q(32)[1] - 6, q(32)[0] + 6, q(32)[1] + 6, O, 3); ell(d, cx, cy, 10, 10, (60, 50, 42)); k = lis(.3, 2.9, t)
    mot(d, 322, 70, 'ELLE EST FIXÉE', 17, O, 'lm'); mot(d, 322, 94, 'PAR LA TÊTE', 17, O, 'lm'); mot(d, 322, 160, 'VITESSE', 17, B, 'lm'); rect(d, 322, 176, 496, 202, (70, 58, 46), 6); rect(d, 322, 176, 322 + 12 + 162 * k, 202, (236, int(170 - 90 * k), 60), 6); return m
def tunnel(t):   # coupe : la bouse, le tunnel qui descend, les boules de ponte au fond
    m, d = toile((132, 170, 196)); rect(d, 0, 96, 520, 300, (104, 74, 48), 0); rect(d, 0, 90, 520, 100, (92, 124, 56), 0); ell(d, 214, 92, 112, 30, (78, 60, 34)); ell(d, 206, 80, 78, 20, (92, 72, 42)); P = [(214, 100), (218, 150), (238, 196), (290, 232), (372, 246)]; k = lis(.2, 1.7, t) * 4; F = (52, 34, 22)
    for i in range(4):
        u = min(1, max(0, k - i))
        if u > 0: (x0, y0), (x1, y1) = P[i], P[i + 1]; x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u; d.line([(x0 * K, y0 * K), (x * K, y * K)], fill=F, width=30 * K); ell(d, x0, y0, 15, 15, F); ell(d, x, y, 15, 15, F)
    if k > 3.9: ell(d, 392, 246, 40, 28, F)
    q = lis(1.7, 2.2, t)
    if q > .02: ell(d, 398, 248, 28 * q, 20 * q, (120, 92, 50)); ell(d, 392, 244, 9 * q, 5 * q, (244, 236, 206))
    mot(d, 28, 44, 'LA BOUSE', 19, (60, 40, 24), 'lm')
    if k > 1.5: mot(d, 196, 182, 'LE TUNNEL', 19, B, 'rm')
    if q > .5: mot(d, 384, 200, 'L’ŒUF, AVEC SON REPAS', 17, O)
    return m
def autobus(t):
    m, d = toile((34, 44, 58)); rect(d, 0, 262, 520, 300, (58, 60, 64), 0)
    for i in range(6):
        k = lis(.2 + .28 * i, .5 + .28 * i, t)
        if k < .02: continue
        x, y = 30 + 158 * (i % 3) - 60 * (1 - k), 84 + 92 * (i // 3); c = (222, 92, 62) if i % 2 else (236, 170, 60); rect(d, x, y, x + 144, y + 62, c, 9); [rect(d, x + 9 + 27 * j, y + 10, x + 31 + 27 * j, y + 32, (196, 222, 236), 3) for j in range(5)]; [(ell(d, x + q, y + 64, 11, 11, (24, 24, 26)), ell(d, x + q, y + 64, 4, 4, (150, 150, 150))) for q in (30, 114)]
    mot(d, 28, 42, 'SIX AUTOBUS PLEINS', 22, B, 'lm'); return m
def bulle(t):   # le coup part, l'eau ne suit pas : une bulle de vide se forme, puis s'écrase sur elle-même
    m, d = toile((14, 44, 70)); u = lis(.3, .55, t); r = lis(1.0, 2.3, t); e = lis(2.75, 2.87, t); x = 90 + 250 * u - 62 * lis(.95, 1.5, t); rect(d, 372, 70, 470, 270, (150, 124, 92), 16); rect(d, 0, 150, x, 188, (60, 140, 90), 14); ell(d, x, 170, 34, 30, (222, 96, 54)); x2 = 352
    if r > .02 and e < 1: R = 46 * r * (1 - e); ell(d, x2, 168, R, R, (206, 236, 250)); ell(d, x2, 168, R * .86, R * .86, (30, 70, 100))
    if e >= 1:
        q = min(1, (t - 2.87) / .9); [d.ellipse(((x2 - w) * K, (168 - w) * K, (x2 + w) * K, (168 + w) * K), outline=(255, 244, 200), width=int(max(1, 7 * (1 - q)) * K)) for w in (20 + 120 * q, 8 + 80 * q)]
        if q < .35: ell(d, x2, 168, 22, 22, (255, 250, 220))
    n, c = ('1. LE COUP', B) if t < 1. else ('2. UNE BULLE DE VIDE', (190, 230, 250)) if t < 2.8 else ('3. ELLE S’ÉCRASE : 2e CHOC', O); mot(d, 28, 40, n, 22, c, 'lm'); return m
SCH = dict(ressort=ressort, immeuble=immeuble, gravite=gravite, morsure=morsure, duel=duel, muscles=muscles, centri=centri, tunnel=tunnel, autobus=autobus, bulle=bulle)
