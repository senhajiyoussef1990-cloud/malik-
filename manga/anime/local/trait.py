"""trait.py NN:cle x1,y1 x2,y2 x3,y3 : redessine une bouche fermée effacée par l'agrandissement (coin, milieu, coin ; pixels de images/), trait fin aux extrémités effilées, dans nettes/"""
import sys, numpy as np, cv2
e, c = sys.argv[1].split(':'); n = f'../ep{e}/nettes/{c}.jpg'; b = cv2.imread(n).astype(np.float32); k = b.shape[1] / cv2.imread(f'../ep{e}/images/{c}.jpg').shape[1]
A, M, B = [np.array(list(map(float, p.split(',')))) * k for p in sys.argv[2:5]]; C = 2 * M - (A + B) / 2; L = np.linalg.norm(B - A); m = np.zeros(b.shape[:2], np.float32); S = 4
z = np.zeros((int(L * 1.6) * S,) * 2, np.uint8); o = (A + B) / 2 - L * .8
for t in np.linspace(0, 1, 400): p = ((1 - t) ** 2 * A + 2 * t * (1 - t) * C + t * t * B - o) * S; cv2.circle(z, tuple(int(v) for v in p), max(1, int(S * L * .013 * (.35 + .65 * np.sin(np.pi * t)))), 255, -1)
z = cv2.resize(z, None, fx=1 / S, fy=1 / S, interpolation=cv2.INTER_AREA).astype(np.float32) / 255; x, y = o.astype(int); m[y:y + z.shape[0], x:x + z.shape[1]] = z; m = cv2.GaussianBlur(m, (0, 0), .7)
cv2.imwrite(n, (b * (1 - .68 * m[..., None])).clip(0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 95]); print(e, c, 'trait refait')
