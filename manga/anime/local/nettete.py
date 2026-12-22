"""nettete.py epNN [cles] : images/ -> nettes/ en deux fois plus grand : traits redessinés (agrandit.py), voile retiré, couleurs plus franches"""
import sys, glob, os, time, json
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps
K = 2
def couleurs(im):
    im = im.filter(ImageFilter.UnsharpMask(60, 22, 0)).filter(ImageFilter.UnsharpMask(8, 38, 2)).filter(ImageFilter.UnsharpMask(1.5, 45, 2))   # voile, puis relief, puis trait
    im = Image.blend(im, ImageOps.autocontrast(im, cutoff=.4), .7); return ImageEnhance.Color(im).enhance(1.1)
def cases(im, n):   # image à plusieurs personnages : séparation nette et penchée, comme entre deux cases de manga
    W, H = im.size; k = 3; g = W * .011; p = W * .007; b = W * .0032
    for i in range(1, n):
        c = W * i / n; x0 = int(c - 4 * g); z = im.crop((x0, 0, int(c + 4 * g), H)); w = z.width; z = z.resize((w * k, H * k), Image.LANCZOS); d = ImageDraw.Draw(z); m = c - x0
        for q, coul in ((g + b, (14, 12, 18)), (g, (246, 243, 238))): d.polygon([(k * (m + p - q), 0), (k * (m + p + q), 0), (k * (m - p + q), k * H), (k * (m - p - q), k * H)], fill=coul)
        im.paste(z.resize((w, H), Image.LANCZOS), (x0, 0))
    return im
def a_faire(f):
    o = f.replace('/images/', '/nettes/')
    if not os.path.exists(o) or os.path.getmtime(o) < os.path.getmtime(f): return True
    return Image.open(o).width != Image.open(f).width * K
if __name__ == '__main__':
    R = f'../{sys.argv[1]}'; os.makedirs(f'{R}/nettes', exist_ok=True); DUO = {q['cle']: len(q['duo']) for q in json.load(open(f'{R}/images.json')) if q.get('duo')}; L = [f for f in sorted(glob.glob(f'{R}/images/*.jpg')) if (len(sys.argv) < 3 or os.path.basename(f)[:-4] in sys.argv[2].split(',')) and a_faire(f)]
    if L:
        import torch; from agrandit import charge, agrandit; from levres import visages; torch.set_num_threads(os.cpu_count()); r = charge('grand'); t = time.time()
        for f in L:
            im = Image.open(f).convert('RGB'); V = visages(im); petit = not V or V[0][2] - V[0][0] < .24 * im.width   # visage petit dans l'image : on garde plus de détail
            o = f.replace('/images/', '/nettes/'); cases(couleurs(agrandit(r, im, (im.width * K, im.height * K), .7 if petit else .5)), DUO.get(os.path.basename(f)[:-4], 1)).save(o + '.tmp', 'JPEG', quality=93); os.replace(o + '.tmp', o)
        print(sys.argv[1], len(L), 'images nettes', round(time.time() - t), 's', flush=True)
