"""teinte.py NN… : visages dont la couleur de peau a dérivé entre images/ et nettes/ (écart de teinte en Lab, a<0 = vers le vert)"""
import sys, os, glob, numpy as np, cv2
from PIL import Image
from levres import visages
for e in sys.argv[1:]:
    R = []
    for f in sorted(glob.glob(f'../ep{e}/images/*.jpg')):
        n = f.replace('/images/', '/nettes/')
        if not os.path.exists(n): continue
        a = Image.open(f).convert('RGB'); b = Image.open(n).convert('RGB').resize(a.size, Image.BILINEAR)
        for v in visages(a)[:2]:
            x0, y0, x1, y1 = v[:4]; w, h = x1 - x0, y1 - y0; B = [int(max(0, t)) for t in (x0 + .25 * w, y0 + .45 * h, x1 - .25 * w, y1 - .12 * h)]
            m = [np.median(cv2.cvtColor(np.asarray(i.crop(B)), cv2.COLOR_RGB2LAB).reshape(-1, 3).astype(float), 0) for i in (a, b)]; R.append((os.path.basename(f)[:-4], m[1][1] - m[0][1], m[1][2] - m[0][2], m[1][1] - 128))
    print(e, ' '.join(f'{c}(a{da:+.0f} b{db:+.0f} ->{A:+.0f})' for c, da, db, A in sorted(R, key=lambda r: r[1]) if da < -5 or A < 0 and da < -2), '|', len(R), flush=True)
