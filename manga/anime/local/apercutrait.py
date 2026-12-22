"""apercutrait.py OUT NN:cle,… … : bouche fermée actuelle (gauche) et trait redessiné (droite), sans rien enregistrer"""
import sys, json, numpy as np
from PIL import Image, ImageDraw
from sansbouche import *
T = [(a.partition(':')[0], c) for a in sys.argv[2:] for c in a.partition(':')[2].split(',')]; W = 7; S = Image.new('RGB', (W * 262, -(-len(T) // W) * 132)); d = ImageDraw.Draw(S)
for i, (e, cle) in enumerate(T):
    Q = json.load(open(f'../ep{e}/bouches/points.json')); k, act = next((k, a) for c, k, _, a in parlants(f'ep{e}') if c == cle); f, im, X, Y, c, P, FV, o, v = prepare(e, cle, k, act, Q[cle])
    n, m, (x0, y0, x1, y1) = Bouche(np.asarray(c, np.float32), P, FV, o, v).dessine('f'); s = np.dstack([n, (m * 255).astype(np.uint8)])[y0:y1, x0:x1]; b = c.copy(); b.paste(Image.fromarray(s[..., :3]), (int(x0), int(y0)), Image.fromarray(s[..., 3])); q = np.mean(P, 0); r = .5 * FV
    for j, t in enumerate((c, b)): S.paste(t.crop([int(q[0] - r), int(q[1] - r), int(q[0] + r), int(q[1] + r)]).resize((130, 130)), (i % W * 262 + j * 130, i // W * 132))
    d.text((i % W * 262 + 2, i // W * 132), f'{e}:{cle}', fill='magenta')
S.save(sys.argv[1])
