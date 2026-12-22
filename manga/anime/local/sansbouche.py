"""sansbouche.py NN[:cle,…]… [refaire] : bouches fermées dont le trait a disparu (contraste du trait par rapport à la peau, 0-255). « refaire » redessine le trait dans nettes/ avec le pinceau de levres.py."""
import sys, os, json, numpy as np
from PIL import Image, ImageFilter
from levres import Bouche, PERSO, parlants
OPT = json.load(open('levres_opt.json'))
def prepare(e, cle, k, act, q):
    o = {'action': act, **PERSO.get(k, {}), **OPT.get(f'ep{e}:{cle}', {})}; f = f'../ep{e}/nettes/{cle}.jpg'; im = Image.open(f).convert('RGB'); z = im.width / Image.open(f'../ep{e}/images/{cle}.jpg').width / 1.5
    P = [q['p'][i] for i in range(4)]
    if 'coins' in o: P = [o['coins'][0], o.get('haut', np.mean(o['coins'], 0)), o['coins'][1], o.get('bas', o.get('haut', np.mean(o['coins'], 0)))]
    if P[0][0] > P[2][0]: P[0], P[2] = P[2], P[0]
    v = np.asarray(q['v'], float) * z; P = [np.asarray(p, float) * z for p in P]; FV = q['F'] * z; X, Y = np.maximum((np.mean(P, 0) - 1.1 * FV).astype(int), 0); c = im.crop((X, Y, min(im.width, int(X + 2.2 * FV)), min(im.height, int(Y + 2.2 * FV))))
    if 'peaux' in o: o = {**o, 'peaux': [np.asarray(p, float) * z - [X, Y] for p in o['peaux']]}
    return f, im, X, Y, c, [p - [X, Y] for p in P], FV, o, v - [X, Y]
def contraste(c, P, FV):   # pour chaque tranche de la bouche : profondeur de la ligne la plus sombre sous la peau voisine
    g = np.asarray(c.convert('L').filter(ImageFilter.GaussianBlur(max(1, FV / 400)))).astype(float); m = (P[0] + P[2]) / 2; d = P[2] - P[0]; L = max(np.hypot(*d), .10 * FV); u = d / (np.hypot(*d) + 1e-6); n = np.array([-u[1], u[0]]); R = []
    for t in np.linspace(-.38, .38, 21):
        q = [m + u * L * t + n * s for s in np.linspace(-.09 * FV, .09 * FV, 61)]; v = np.array([g[int(np.clip(y, 0, g.shape[0] - 1)), int(np.clip(x, 0, g.shape[1] - 1))] for x, y in q]); fond = np.minimum(np.maximum.accumulate(v), np.maximum.accumulate(v[::-1])[::-1]); R.append((fond - v).max())
    return float(np.median(R))
if __name__ == '__main__':
    ref = 'refaire' in sys.argv
    for a in sys.argv[1:]:
        if a == 'refaire': continue
        e, _, C = a.partition(':'); C = C.split(',') if C else None; Q = json.load(open(f'../ep{e}/bouches/points.json')); J = json.load(open(f'../ep{e}/bouches/bouches.json')); R = []
        for cle, k, _, act in parlants(f'ep{e}'):
            if C and cle not in C or OPT.get(f'ep{e}:{cle}') == 'non' or not J.get(cle) or J[cle][4] != 'f' or 'p' not in Q.get(cle, {}): continue
            f, im, X, Y, c, P, FV, o, v = prepare(e, cle, k, act, Q[cle]); R.append((round(contraste(c, P, FV)), cle))
            if ref:
                n, m, (x0, y0, x1, y1) = Bouche(np.asarray(c, np.float32), P, FV, o, v).dessine('f'); s = np.dstack([n, (m * 255).astype(np.uint8)])[y0:y1, x0:x1]; im.paste(Image.fromarray(s[..., :3]), (int(X + x0), int(Y + y0)), Image.fromarray(s[..., 3])); im.save(f, quality=95); print(e, cle, 'trait refait', flush=True)
        print(e, ' '.join(f'{c}:{k}' for k, c in sorted(R) if k < 40), '|', len(R), flush=True)
