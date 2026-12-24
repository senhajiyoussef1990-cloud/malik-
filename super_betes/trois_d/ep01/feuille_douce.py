# feuille_douce.py : assombrit et bleuit la feuille verte toute proche du décor de jo_petite, et adoucit son bord (hors zone animée)
import cv2, numpy as np
B = cv2.imread('nt/brut_jo_petite/0040.png', cv2.IMREAD_UNCHANGED)[..., :3]; M = 65535. if B.dtype == np.uint16 else 255.; f = B / M; h, w = f.shape[:2]
b, g, r = [cv2.GaussianBlur(f[..., k], (0, 0), w / 400) for k in range(3)]
m = np.zeros((h, w), np.float32); X = int(.70 * w)
for y in range(h):   # bord gauche de la feuille : premier point où le vert dépasse nettement le bleu
    i = np.where(g[y, X:] + .5 * r[y, X:] > b[y, X:] * 1.0)[0]; m[y, X + i[0] if len(i) else w - 1] = 1
e = np.array([np.argmax(m[y]) for y in range(h)], float); k = np.polyfit(np.arange(h), e, 4); res = np.abs(e - np.polyval(k, np.arange(h))); k = np.polyfit(np.arange(h)[res < w * .01], e[res < w * .01], 4); e = np.polyval(k, np.arange(h)); print('bord', e.min() / w, e.max() / w)
x = np.arange(w)[None]; d = (x - e[:, None]) / w; a = np.clip(d / .006 + .5, 0, 1)[..., None]
flou = cv2.GaussianBlur(f, (0, 0), w / 260); gris = flou @ np.array([.11, .59, .30]); L = np.stack([gris * .62 + .055, gris * .70 + .03, gris * .30 + .008], -1) * .85 + flou * np.array([.5, .16, .12])
v = np.clip((d - .0) / .30, 0, 1)[..., None]; L = L * (1 - .35 * v)
bord = np.clip(1 - np.abs(d) / .02, 0, 1)[..., None]; base = f * (1 - bord) + flou * bord
o = base * (1 - a) + L * a; cv2.imwrite('rv_n/jo_petite/decor/0040.png', (np.clip(o, 0, 1) * M + .5).astype(B.dtype))
