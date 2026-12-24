# fente.py plan … : comble la petite fente noire du sol (jour entre deux maillages), décor et images ; ne touche que les pixels noirs de la fente
import sys, os, glob, cv2, numpy as np
R = lambda f: [float(x) for x in open(f).read().split()]
def masque(p):
    d = cv2.imread(f'rv_n/{p}/decor/0040.png', -1)[..., :3].astype(np.float32); d /= 257 if d.max() > 255 else 1; m = (d.max(2) < 5).astype(np.uint8); m[:int(.52 * len(m))] = 0; n, l, s, _ = cv2.connectedComponentsWithStats(m, connectivity=8); o = np.zeros_like(m)
    for i in range(1, n):
        x, y, w, h, a = s[i]
        if w > 60 and h < 45 and w > 3 * h and a > 200: o[l == i] = 1
    return d, cv2.dilate(o, np.ones((7, 9), np.uint8))
def comble(im, m, tx, seuil=16, maxi=None):   # im en 0-255 flottant
    k = (m > 0) & (im.max(2) < seuil); k = cv2.dilate(k.astype(np.uint8), np.ones((3, 3), np.uint8)) & m
    if k.sum() < 5: return im, 0
    b = cv2.inpaint(np.clip(im, 0, 255).astype(np.uint8), k, 7, cv2.INPAINT_TELEA).astype(np.float32); b = cv2.GaussianBlur(b, (0, 0), 1.5) * tx; b = b if maxi is None else np.minimum(b, maxi); a = cv2.GaussianBlur(k.astype(np.float32), (0, 0), 1.)[..., None]; a = np.maximum(a, k[..., None]); return im * (1 - a) + b * a, int(k.sum())
if __name__ == '__main__':
    for p in sys.argv[1:]:
        d, m = masque(p); H, W = m.shape
        if os.path.exists(f'rv_n/{p}/fente') or not m.any(): print(p, 'rien à combler', int(m.sum())); continue
        q = np.roll(d, -26, 0).mean(2) + 2; tx = np.clip(q / cv2.GaussianBlur(q, (0, 0), 6), .6, 1.5)[..., None]; c, n = comble(d, m, tx); cv2.imwrite(f'rv_n/{p}/decor/0040.png', np.clip(c * 257, 0, 65535).astype(np.uint16)); t = 0
        for f in sorted(glob.glob(f'rv_n/{p}/animal/*.png') + [x for x in glob.glob(f'rv_n/{p}/animal/*.webp') if not os.path.exists(x[:-4] + 'png')]):
            z = R(os.path.splitext(f)[0] + '.txt'); a = cv2.imread(f).astype(np.float32); X, Y = max(0, round(z[0] * W)), max(0, round((1 - z[3]) * H)); h, w = min(len(a), H - Y), min(a.shape[1], W - X); r, k = comble(a[:h, :w], m[Y:Y + h, X:X + w], tx[Y:Y + h, X:X + w], maxi=c[Y:Y + h, X:X + w])
            if k: a[:h, :w] = r; cv2.imwrite(os.path.splitext(f)[0] + '.png', np.clip(a, 0, 255).round().astype(np.uint8)); t += 1
        open(f'rv_n/{p}/fente', 'w').write('ok'); print(p, 'fente', n, 'px, images retouchées', t)
