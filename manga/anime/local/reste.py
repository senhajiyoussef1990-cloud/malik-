"""reste.py NN[:cle,…]… : part du trait de la bouche fermée qui reste visible à côté des bouches ouvertes (en %, pire position). Au-dessus de 4 : relancer levres.py sur l'image"""
import sys, os, json, numpy as np
from PIL import Image, ImageFilter
OPT = json.load(open('levres_opt.json'))
for a in sys.argv[1:]:
    e, _, C = a.partition(':'); C = C.split(',') if C else None; J = json.load(open(f'../ep{e}/bouches/bouches.json')); R = []
    for c, v in J.items():
        if not v or v[4] != 'f' or C and c not in C: continue
        im = Image.open(f'../ep{e}/nettes/{c}.jpg').convert('L'); x0, y0 = round(v[0] * im.width), round(v[1] * im.height); P = {k: Image.open(f'../ep{e}/bouches_n/{c}_{k}.png') for k in 'meou'}; w, h = P['m'].size
        g = im.crop((x0, y0, x0 + w, y0 + h)); r = max(3, w // 30) | 1; g2 = np.asarray(g.filter(ImageFilter.GaussianBlur(.8))).astype(float); ferme = np.asarray(g.filter(ImageFilter.GaussianBlur(.8)).filter(ImageFilter.MaxFilter(r)).filter(ImageFilter.MinFilter(r))).astype(float); trait = ferme - g2 > 14   # traits fins sombres
        A = {k: np.asarray(p)[..., 3] / 255 for k, p in P.items()}; zone = np.maximum.reduce(list(A.values())) > .5; ys, xs = np.where(zone)
        if not len(ys): continue
        z = np.zeros_like(zone); z[ys.min():ys.max() + 1, max(0, xs.min() - w // 12):xs.max() + 1 + w // 12] = 1; t = trait & z; L = {k: 100 * (t & (A[k] < .5)).sum() / max(1, t.sum()) for k in 'meou'}; k = max(L, key=L.get); R.append((round(L[k]), k, c, int(t.sum())))
    print(e, ' '.join(f'{c}_{k}:{p}%/{n}' for p, k, c, n in sorted(R, reverse=True) if p > 4), '|', len(R), flush=True)
