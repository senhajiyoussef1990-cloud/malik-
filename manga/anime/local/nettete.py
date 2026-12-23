"""nettete.py epNN [cles] : images/ -> nettes/ en deux fois plus grand : traits redessinés (agrandit.py), voile retiré, couleurs plus franches"""
import sys, glob, os, time, json
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps
K = 2
def noirs(im, src):   # les cheveux noirs gardent leur matière : le contraste ne doit pas les écraser en tache
    import numpy as np
    A, O = np.asarray(im).astype(np.float32), np.asarray(src.resize(im.size, Image.BICUBIC)).astype(np.float32); L = np.asarray(src.resize(im.size, Image.BICUBIC).convert('L').filter(ImageFilter.GaussianBlur(6))).astype(np.float32)
    return Image.fromarray(np.maximum(A, .9 * O * np.clip((62 - L) / 30, 0, 1)[..., None]).clip(0, 255).astype(np.uint8))
def couleurs(im):
    src = im
    im = im.filter(ImageFilter.UnsharpMask(60, 22, 0)).filter(ImageFilter.UnsharpMask(8, 38, 2)).filter(ImageFilter.UnsharpMask(1.5, 45, 2))   # voile, puis relief, puis trait
    im = Image.blend(im, ImageOps.autocontrast(im, cutoff=.4, preserve_tone=True), .7); return noirs(ImageEnhance.Color(im).enhance(1.1), src)
def traits(im, src, V):   # l'agrandissement efface parfois une bouche très fine : on remet les traits sombres de l'original dans le bas du visage
    import cv2, numpy as np
    A = np.asarray(im).astype(np.float32); O = cv2.resize(np.asarray(src), im.size, interpolation=cv2.INTER_CUBIC); k = im.width / src.width
    for x0, y0, x1, y1 in V:
        w, h = x1 - x0, y1 - y0; a, b, c, d = [int(max(0, t) * k) for t in (x0 + .15 * w, y0 + .6 * h, x1 - .15 * w, y1 - .06 * h)]
        if c - a < 20 or d - b < 20: continue
        n = int(.09 * w * k) | 1; e = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n)); g = lambda z: cv2.GaussianBlur(cv2.cvtColor(z[b:d, a:c].clip(0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY), (0, 0), 1.2)
        creux = lambda z: cv2.morphologyEx(z, cv2.MORPH_BLACKHAT, e).astype(np.float32)
        m = np.clip(cv2.GaussianBlur(creux(g(O)) - creux(g(A)), (0, 0), 1.5), 0, 40); q, Z, C, _ = cv2.connectedComponentsWithStats((m > max(2.5, .3 * m.max())).astype(np.uint8))
        garde = np.isin(Z, [i for i in range(1, q) if C[i, 2] > .1 * w * k and C[i, 2] > 2.2 * C[i, 3] * .8]).astype(np.uint8)   # seulement les vrais traits allongés, pas le grain
        im.refait = getattr(im, 'refait', False) or bool(garde.any())
        m *= cv2.GaussianBlur(cv2.dilate(garde, np.ones((7, 7), np.uint8)).astype(np.float32), (0, 0), 2); f = np.ones_like(m); t = max(4, n); f[:t] *= np.linspace(0, 1, t)[:, None]; f[-t:] *= np.linspace(1, 0, t)[:, None]; f[:, :t] *= np.linspace(0, 1, t)[None]; f[:, -t:] *= np.linspace(1, 0, t)[None]
        A[b:d, a:c] -= (3.2 * m * f)[..., None] * (A[b:d, a:c] / (A[b:d, a:c].mean(2, keepdims=True) + 1))
    s = Image.fromarray(A.clip(0, 255).astype(np.uint8)); s.refait = getattr(im, 'refait', False); return s
def cases(im, n):   # image à plusieurs personnages : séparation nette et penchée, comme entre deux cases de manga
    W, H = im.size; k = 3; g = W * .011; p = W * .007; b = W * .0032
    for i in range(1, n):
        c = W * i / n; x0 = int(c - 4 * g); z = im.crop((x0, 0, int(c + 4 * g), H)); w = z.width; z = z.resize((w * k, H * k), Image.LANCZOS); d = ImageDraw.Draw(z); m = c - x0
        for q, coul in ((g + b, (14, 12, 18)), (g, (246, 243, 238))): d.polygon([(k * (m + p - q), 0), (k * (m + p + q), 0), (k * (m - p + q), k * H), (k * (m - p - q), k * H)], fill=coul)
        im.paste(z.resize((w, H), Image.LANCZOS), (x0, 0))
    return im
def recadre(f, n):   # plan à plusieurs personnages plus large que la vidéo : chaque case est recadrée sur le visage de son personnage, pour qu'aucun visage ne soit coupé par le bord
    from levres import visages
    im = Image.open(f).convert('RGB'); W, H = im.size; w = round(H * 9 / 16 / n)
    if w * n >= W - 8: return
    V = visages(im); s = Image.new('RGB', (w * n, H))
    for i in range(n):
        a, b = W * i / n, W * (i + 1) / n; F = [v for v in V if a < (v[0] + v[2]) / 2 < b]; c = (F[0][0] + F[0][2]) / 2 if F else (a + b) / 2
        x = round(min(max(c - w / 2, a), b - w)); s.paste(im.crop((x, 0, x + w, H)), (w * i, 0))
    s.save(f, quality=95); print(os.path.basename(f), 'recadré sur les', n, 'visages', flush=True)
def a_faire(f):
    o = f.replace('/images/', '/nettes/')
    if not os.path.exists(o) or os.path.getmtime(o) < os.path.getmtime(f): return True
    return Image.open(o).width != Image.open(f).width * K
if __name__ == '__main__':
    R = f'../{sys.argv[1]}'; os.makedirs(f'{R}/nettes', exist_ok=True); DUO = {q['cle']: len(q['duo']) for q in json.load(open(f'{R}/images.json')) if q.get('duo')}
    for c, n in DUO.items():
        if '_c' not in c and (len(sys.argv) < 3 or c in sys.argv[2].split(',')) and os.path.exists(f'{R}/images/{c}.jpg'): recadre(f'{R}/images/{c}.jpg', n)
    L = [f for f in sorted(glob.glob(f'{R}/images/*.jpg')) if (len(sys.argv) < 3 or os.path.basename(f)[:-4] in sys.argv[2].split(',')) and a_faire(f)]
    if L:
        import torch; from agrandit import charge, agrandit; from levres import visages; torch.set_num_threads(os.cpu_count()); r = charge('grand'); t = time.time()
        J = f'{R}/refaits.json'; REF = json.load(open(J)) if os.path.exists(J) else {}
        for f in L:
            im = Image.open(f).convert('RGB'); V = visages(im); petit = not V or V[0][2] - V[0][0] < .24 * im.width   # visage petit dans l'image : on garde plus de détail
            o = f.replace('/images/', '/nettes/'); T = traits(agrandit(r, im, (im.width * K, im.height * K), .7 if petit else .5), im, V); cle = os.path.basename(f)[:-4]; REF[cle] = T.refait   # bouche abîmée par l'agrandissement : levres.py la redessinera
            cases(couleurs(T), DUO.get(os.path.basename(f)[:-4], 1)).save(o + '.tmp', 'JPEG', quality=93); os.replace(o + '.tmp', o)
        json.dump(REF, open(J, 'w')); print(sys.argv[1], len(L), 'images nettes', round(time.time() - t), 's', flush=True)
