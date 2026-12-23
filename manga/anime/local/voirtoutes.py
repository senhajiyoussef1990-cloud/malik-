"""voirtoutes.py JNN sortie.jpg : chaque image parlante, bouche fermée puis ouverte, avec tout le visage : une bouche mal placée saute aux yeux"""
import json, sys
from PIL import Image, ImageDraw
R = f'../ep{sys.argv[1]}'; B = json.load(open(f'{R}/bouches/bouches.json')); P = json.load(open(f'{R}/bouches/points.json')); L = sorted(B); n = 8; T = 220
S = Image.new('RGB', (n * T, -(-len(L) * 2 // n) * T)); d = ImageDraw.Draw(S)
for i, k in enumerate(L):
    a = Image.open(f'{R}/nettes/{k}.jpg').convert('RGB'); W, H = a.size; b = B[k]
    for j, s in enumerate('fo'):
        q = a.copy(); x0, y0 = ((2 * i + j) % n) * T, (2 * i + j) // n * T
        if b:
            if s != b[4]: p = Image.open(f'{R}/bouches_n/{k}_{s}.png'); q.paste(p.convert('RGB'), (round(b[0] * W), round(b[1] * H)), p.split()[3])
            cx, cy, r = (b[0] + b[2] / 2) * W, (b[1] + b[3] / 2) * H, P[k]['F'] * W / Image.open(f'{R}/images/{k}.jpg').width / 1.5 * .62; q = q.crop((int(cx - r), int(cy - 1.35 * r), int(cx + r), int(cy + .65 * r)))
        S.paste(q.resize((T - 4, T - 4)), (x0, y0)); d.text((x0 + 4, y0 + 2), k + ('' if b else ' fixe'), fill='magenta')
S.save(sys.argv[2], quality=90)
