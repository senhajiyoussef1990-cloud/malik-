"""trombi.py : photo de classe de 30 JOURS (épisode 1, p28), faite avec les portraits officiels pour que chacun soit bien lui-même"""
from PIL import Image, ImageDraw, ImageFilter
from levres import visages
L = ['LUCAS', 'SARAH', 'THEO', 'ILYES', 'NOAH', 'JADE']; N = 1536; S = Image.new('RGB', (N, N), '#e9e2d2'); d = ImageDraw.Draw(S); m = 36; w = (N - 4 * m) // 3; h = (N - 3 * m) // 2
for i, k in enumerate(L):
    im = Image.open(f'../fiches/officielles/{k}_portrait.png').convert('RGB'); v = visages(im)[0]; fw = (v[2] - v[0]) * 1.75; cx = (v[0] + v[2]) / 2; fw = min(fw, 2 * cx, 2 * (im.width - cx)); fh = fw * h / w; y0 = max(0, (v[1] + v[3]) / 2 - fh * .5)
    x, y = m + (i % 3) * (w + m), m + (i // 3) * (h + m); S.paste(im.crop((int(cx - fw / 2), int(y0), int(cx + fw / 2), int(y0 + fh))).resize((w, h), Image.LANCZOS), (x, y)); d.rectangle((x - 3, y - 3, x + w + 2, y + h + 2), outline='#3a3430', width=5)
import os; os.makedirs('../epJ01/images', exist_ok=True); S.save('../epJ01/images/p28_c0.jpg', quality=95)
