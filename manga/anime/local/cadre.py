"""cadre.py JNN : un sous-titre ne doit jamais cacher une bouche. Simule le cadrage de chaque plan parlé et, si besoin, zoome en gardant le bas de l'image (cadrages.json).
Les recadrages déjà écrits à la main (sans « auto ») sont respectés. À lancer après levres.py ; le rendu lit episode.json, refait par preparer.py."""
import sys, json, re
from pathlib import Path
from PIL import Image, ImageFont
from serie import dossier
ICI = Path(__file__).resolve().parent; n = sys.argv[1]; E = json.loads((dossier(n) / 'travail/episode.json').read_text()); R = ICI.parent / f'ep{n}'
B = {k: v for k, v in json.loads((R / "bouches/bouches.json").read_text()).items() if v}; CAD = ICI / 'cadrages.json'; C = json.loads(CAD.read_text()); D = C.setdefault(n, {})
for k in [k for k, v in D.items() if v.get('auto')]: del D[k]
MOUV = [[1.0, 1.14, .5, .5, .3, .2], [1.16, 1.02, .5, .5, .2, .3], [1.12, 1.12, .4, .6, .2, .2], [1.12, 1.12, .6, .4, .2, .2], [1.12, 1.16, .5, .5, .62, .2]]   # les mêmes que dans moteur/anime.js
def hachage(s):
    h = 7
    for c in s: h = (h * 31 + ord(c)) & 0xffffffff
    return abs(h - (1 << 32) if h >> 31 else h)
F = {o: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-ExtraBold{"Italic" if o else ""}.otf', 50) for o in (0, 1)}
def lignes(t, off):
    L = ['']
    for m in t.split(): q = (L[-1] + ' ' + m).strip(); L = L[:-1] + [q] if F[off].getlength(q) <= 900 else L + [m]
    return len(L)
W, H = 1104, 1944   # marge de 12 px autour de l'image, comme dans le moteur
def ecran(im, M, mx, my):   # position à l'écran d'un point de l'image, au pire moment du mouvement
    P = []
    for u in (0, .25, .5, .75, 1):
        z, fx, fy = [M[i] + (M[i + 1] - M[i]) * u for i in (0, 2, 4)]; s = max(W / im[0], H / im[1]) * z; iw, ih = im[0] * s, im[1] * s
        x = min(max(540 - iw * fx, 540 + W / 2 - iw), 540 - W / 2); y = min(max(960 - ih * fy, 960 + H / 2 - ih), 960 - H / 2); P.append((x + mx * iw, y + my * ih))
    return max(p[1] for p in P), min(p[0] for p in P), max(p[0] for p in P)
visages = None; fait = []
for p in E['plans']:
    if 'voix' not in p or p['plan'] not in ('gros', 'scene') or p['id'] in D: continue
    L = [k for k in (p['id'], *(f"{p['id']}_{n}" for n in range(2, 8))) if (R / f'images/{k}.jpg').exists()]
    if not L: continue
    haut = 1660 - (lignes(p['voix']['texte'], int(bool(p['voix'].get('off')))) - 1) * 62 - 36; N = []; change = False
    for m, k in enumerate(L):
        im = Image.open(R / f'images/{k}.jpg'); M = MOUV[(hachage(p['id']) + m * 2) % 5]
        if k in B: b = B[k]; mx, my, bas = b[0] + b[2] / 2, b[1] + b[3] / 2, b[1] + b[3] * .72
        else:
            if visages is None: from levres import visages
            V = visages(im.convert('RGB')); V = V and max(V, key=lambda v: (v[2] - v[0]) * (v[3] - v[1]))
            if V is None or len(V) == 0: N.append(M); continue
            mx, my, bas = (V[0] + V[2]) / 2 / im.width, (V[1] + .84 * (V[3] - V[1])) / im.height, (V[1] + .88 * (V[3] - V[1])) / im.height
        y, _, _ = ecran(im.size, M, mx, bas)
        if y <= haut: N.append(M); continue
        change = True; z = 1.0
        while z < 1.62 and ecran(im.size, [z, z + .05, mx, mx, 1, 1], mx, bas)[0] > haut - 12: z += .02
        mx = round(float(mx), 3); N.append([round(z, 2), round(z + .05, 2), mx, mx, 1, 1]); fait.append(f"{k} {y:.0f}>{haut:.0f} zoom {z:.2f}" + (' INSUFFISANT, À REDESSINER' if z >= 1.62 else ''))
    if change: D[p['id']] = {'mouv': N, 'auto': 1}
if not D: del C[n]
CAD.write_text('{\n' + ',\n'.join(f' "{k}": {json.dumps(v)}' for k, v in sorted(C.items())) + '\n}\n'); print('CADRE', n, '|', ' ; '.join(fait) or 'rien à changer')
