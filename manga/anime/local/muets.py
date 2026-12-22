"""muets.py NN[,NN…] OUT : le bas de chaque visage des images finales (nettes/) où personne ne parle : repère une bouche effacée par l'agrandissement"""
import sys, os, json, glob
from PIL import Image, ImageDraw
from levres import visages, parlants
L = []
for e in sys.argv[1].split(','):
    P = {c for c, *_ in parlants(f'ep{e}')}
    for f in sorted(glob.glob(f'../ep{e}/nettes/*.jpg')):
        c = os.path.basename(f)[:-4]
        if c in P: continue
        im = Image.open(f).convert('RGB')
        for v in visages(im)[:3]:
            x0, y0, x1, y1 = [float(a) for a in v[:4]]; w = x1 - x0; L.append((f'{e}:{c}', im.crop((int(x0 - .1 * w), int(y0), int(x1 + .1 * w), int(y1 + .2 * w))).resize((170, 185), Image.LANCZOS)))
N = 12; S = Image.new('RGB', (N * 172, (len(L) + N - 1) // N * 188)); d = ImageDraw.Draw(S)
for n, (t, i) in enumerate(L): x, y = n % N * 172, n // N * 188; S.paste(i, (x, y)); d.text((x + 3, y + 3), t, fill='magenta')
S.save(sys.argv[2]); print(S.size, len(L))
