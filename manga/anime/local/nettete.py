"""nettete.py epNN [cles] : images/ -> nettes/ en deux fois plus grand : traits redessinés (agrandit.py), voile retiré, couleurs plus franches"""
import sys, glob, os, time
from PIL import Image, ImageFilter, ImageEnhance, ImageOps
K = 2
def couleurs(im):
    im = im.filter(ImageFilter.UnsharpMask(60, 22, 0)).filter(ImageFilter.UnsharpMask(8, 38, 2)).filter(ImageFilter.UnsharpMask(1.5, 45, 2))   # voile, puis relief, puis trait
    im = Image.blend(im, ImageOps.autocontrast(im, cutoff=.4), .7); return ImageEnhance.Color(im).enhance(1.1)
def a_faire(f):
    o = f.replace('/images/', '/nettes/')
    if not os.path.exists(o) or os.path.getmtime(o) < os.path.getmtime(f): return True
    return Image.open(o).width != Image.open(f).width * K
if __name__ == '__main__':
    R = f'../{sys.argv[1]}'; os.makedirs(f'{R}/nettes', exist_ok=True); L = [f for f in sorted(glob.glob(f'{R}/images/*.jpg')) if (len(sys.argv) < 3 or os.path.basename(f)[:-4] in sys.argv[2].split(',')) and a_faire(f)]
    if L:
        import torch; from agrandit import charge, agrandit; from levres import visages; torch.set_num_threads(os.cpu_count()); r = charge('grand'); t = time.time()
        for f in L:
            im = Image.open(f).convert('RGB'); V = visages(im); petit = not V or V[0][2] - V[0][0] < .24 * im.width   # visage petit dans l'image : on garde plus de détail
            o = f.replace('/images/', '/nettes/'); couleurs(agrandit(r, im, (im.width * K, im.height * K), .7 if petit else .5)).save(o + '.tmp', 'JPEG', quality=93); os.replace(o + '.tmp', o)
        print(sys.argv[1], len(L), 'images nettes', round(time.time() - t), 's', flush=True)
