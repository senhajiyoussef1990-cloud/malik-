"""boulon.py : épisode 24, p08_2 : une vis d'acier à moitié sortie du montant de la rambarde. À relancer si l'image est redessinée."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
f = Path(__file__).resolve().parent.parent / 'epJ24/images/p08_2.jpg'; im = Image.open(f).convert('RGB'); S = 4
def vis(cx, cy, L, r, tete, ang):
    """(cx, cy) : le trou ; la vis en sort vers la gauche, tournée de ang degrés"""
    N = int(L + tete * 3) * 2; c = Image.new('RGBA', (N * S, N * S)); d = ImageDraw.Draw(c); o = N * S / 2; T = (40, 24, 22, 255); w = int(1.8 * S)
    R, l, t = r * S, L * S, tete * S
    d.ellipse([o - R * .75, o - R * 1.5, o + R * .75, o + R * 1.5], fill=(26, 10, 8, 255))
    bandes = ((-1, -.55, (150, 146, 150)), (-.55, -.1, (222, 220, 218)), (-.1, .45, (134, 126, 128)), (.45, 1, (74, 62, 66)))
    for a, b, k in bandes: d.rectangle([o - l, o + a * R, o, o + b * R], fill=k + (255,))
    pas = R * .62; x = o - l
    while x < o - R * .1:                                                       # filets
        d.polygon([(x, o - R * 1.16), (x + pas * .42, o - R * 1.16), (x + pas * .42 + R * .42, o + R * 1.16), (x + R * .42, o + R * 1.16)], fill=(92, 78, 80, 255)); d.line([(x, o - R * 1.16), (x + R * .42, o + R * 1.16)], fill=T, width=int(S * 1.1)); x += pas
    d.line([(o - l, o - R * 1.1), (o - R * .2, o - R * 1.1)], fill=T, width=w); d.line([(o - l, o + R * 1.1), (o - R * .2, o + R * 1.1)], fill=T, width=w)
    x1, x0 = o - l, o - l - t * .95; H = t * 1.12                                    # tête à six pans, de profil : trois facettes
    d.polygon([(x1, o - H), (x1, o + H), (x0 + t * .16, o + H), (x0, o + H * .84), (x0, o - H * .84), (x0 + t * .16, o - H)], fill=(170, 164, 164, 255))
    for a, b, k in ((-1, -.5, (190, 186, 184)), (-.5, .42, (232, 229, 224)), (.42, 1, (112, 100, 102))): d.polygon([(x1, o + a * H), (x1, o + b * H), (x0 + (t * .16 if b == 1 else 0), o + b * H), (x0 + (t * .16 if a == -1 else 0), o + a * H)], fill=k + (255,))
    for y in (-.5, .42): d.line([(x0, o + y * H), (x1, o + y * H)], fill=T, width=int(S * 1.2))
    for q, y, u, v in ((.25, .1, .3, .1), (.6, -.75, .22, .08), (.5, .7, .3, .1), (.8, .2, .12, .12)): d.ellipse([x0 + q * t * .9 - u * t / 2, o + y * H - v * t, x0 + q * t * .9 + u * t / 2, o + y * H + v * t], fill=(176, 98, 56, 255))   # rouille
    d.line([(x1, o - H), (x0 + t * .16, o - H), (x0, o - H * .84), (x0, o + H * .84), (x0 + t * .16, o + H), (x1, o + H), (x1, o - H)], fill=T, width=w, joint='curve')
    c = c.rotate(-ang, Image.BICUBIC).resize((N, N), Image.LANCZOS); m = c.split()[3]; o = Image.new('L', im.size, 0); o.paste(m.point(lambda v: v * .62), (int(cx - N / 2 + 16), int(cy - N / 2 + 34)))
    im.paste((24, 10, 8), (0, 0), o.filter(ImageFilter.GaussianBlur(9))); chaud = Image.blend(c.convert('RGB'), Image.new('RGB', c.size, (214, 140, 84)), .16); im.paste(chaud, (int(cx - N / 2), int(cy - N / 2)), m)
vis(432, 700, 150, 25, 62, -18); im.save(f, quality=95)
