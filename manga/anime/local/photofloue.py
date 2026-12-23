"""photofloue.py : épisode 15. À relancer si p10 ou p06 est redessiné.
p10 (l'inconnu, net) reçoit ses cordons blancs ; p03_2 et p06_2 sont le même plan avant nettoyage (flou) ; p06 : la vraie photo de classe dans les mains de Noah."""
from pathlib import Path
import random
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops
I = Path(__file__).resolve().parent.parent / 'epJ15/images'; flou = lambda im, r: im.filter(ImageFilter.GaussianBlur(r)); random.seed(15)
net = Image.open(I / 'p10.jpg').convert('RGB'); W, H = net.size
def calque(dessin, r):
    m = Image.new('L', (W, H), 0); dessin(ImageDraw.Draw(m)); return flou(m, r)
# cordons blancs
def cordons(d):
    for x, y0, y1 in ((335, 778, 962), (447, 782, 964)): d.line([(x, y0), (x + 2, y1)], fill=235, width=6); d.rounded_rectangle([x - 3, y1 - 4, x + 7, y1 + 18], 3, fill=235)
net.paste((246, 247, 250), (0, 0), calque(cordons, .8)); net.save(I / 'p10.jpg', quality=95)
def grain(im, a):
    n = Image.effect_noise((W // 3, H // 3), 60).resize((W, H)).convert('RGB'); return Image.blend(im, ImageChops.overlay(im, n), a)
# la vitre du gymnase, avant nettoyage : silhouette floue derrière les montants
s = flou(net, 15); s = ImageEnhance.Brightness(ImageEnhance.Color(s).enhance(.5)).enhance(.85); s = Image.blend(s, Image.new('RGB', (W, H), (150, 160, 175)), .28)
def montants(d):
    for x in (0, W // 2 + 175, W): d.rectangle([x - 13, 0, x + 13, H], fill=255)
    for y in (0, 330, H): d.rectangle([0, y - 13, W, y + 13], fill=255)
s.paste((38, 42, 52), (0, 0), calque(montants, 3)); grain(s, .1).save(I / 'p03_2.jpg', quality=95)
# zoom : trois taches, deux yeux, une bouche
g = net.copy(); cx, cy = 392, 645; g.paste((112, 119, 134), (0, 0), calque(lambda d: [d.line([(x, 790), (x, 985)], fill=255, width=26) for x in (337, 449)], 6))   # cordons cachés : on ne les découvre qu’après
g.paste((150, 155, 165), (0, 0), calque(lambda d: d.ellipse([cx - 118, cy - 140, cx + 118, cy + 150], fill=255), 14))
def taches(d):
    for x, y, a, b in ((-47, -38, 25, 32), (49, -34, 27, 30), (3, 58, 38, 24)): d.ellipse([cx + x - a, cy + y - b, cx + x + a, cy + y + b], fill=240)
g.paste((22, 22, 28), (0, 0), calque(taches, 9)); w = 400; h = int(w * H / W); g = g.crop((cx - w // 2, cy - int(h * .48), cx + w // 2, cy - int(h * .48) + h)).resize((W, H), Image.LANCZOS)
g = flou(g, 11); g = Image.blend(ImageEnhance.Color(g).enhance(.45), Image.new('RGB', (W, H), (140, 150, 165)), .18); grain(g, .1).save(I / 'p06_2.jpg', quality=95)
# la photo de classe dans les mains
p = Image.open(I / 'p06.jpg').convert('RGB'); x0, y0, x1, y1 = 337, 834, 501, 1031; c = Image.new('RGB', ((x1 - x0) * 4, (y1 - y0) * 4), (226, 224, 220)); t = (x1 - x0) * 4 - 40
c.paste(Image.open(I / 'p01_c0.jpg').convert('RGB').resize((t, t), Image.LANCZOS), (20, 20)); c = ImageEnhance.Brightness(c.resize((x1 - x0, y1 - y0), Image.LANCZOS)).enhance(.92); m = Image.new('L', c.size, 255); d = ImageDraw.Draw(m)
for k in range(10): d.line([(0, c.height - 1 - k), (c.width, c.height - 1 - k)], fill=int(255 * k / 10))
p.paste(c, (x0, y0), m); p.save(I / 'p06.jpg', quality=95)
