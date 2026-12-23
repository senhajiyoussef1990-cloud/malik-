"""traitmuet.py NN:cle[:sourire] … : redessine le trait d'une bouche fermée effacé par l'agrandissement, sur un plan où le personnage ne parle pas (nettes/)"""
import sys, json, os, numpy as np
from PIL import Image
import levres
from levres import Bouche, points
from sansbouche import prepare
if __name__ == '__main__':
    for a in sys.argv[1:]:
        e, cle, *s = a.split(':'); j = {q['cle']: q for q in json.load(open(f'../ep{e}/images.json'))}[cle]; Q = points(f'ep{e}', [(cle, j['perso'], None, j['action'])])
        f, im, X, Y, c, P, FV, o, v = prepare(e, cle, j['perso'], j['action'], Q[cle]); o = {**o, 'ouvert': False, **({'sourire': float(s[0])} if s else {})}
        n, m, (x0, y0, x1, y1) = Bouche(np.asarray(c, np.float32), P, FV, o, v).dessine('f'); z = np.dstack([n, (m * 255).astype(np.uint8)])[y0:y1, x0:x1]
        im.paste(Image.fromarray(z[..., :3]), (int(X + x0), int(Y + y0)), Image.fromarray(z[..., 3])); im.save(f, quality=95); print(e, cle, 'trait redessiné', P, flush=True)
