# colle.py plan image sortie [larg] : décor + zone animée
import sys, cv2, numpy as np
p, i, o = sys.argv[1:4]; d = f'rv_n/{p}/'; l = lambda f: (lambda x: x[..., :3].astype(np.float32) / (257 if x.dtype == np.uint16 else 1))(cv2.imread(f, -1)); f = l(d + 'decor/0040.png'); h, w = f.shape[:2]; a = l(d + f'animal/{int(i):04d}.png'); z = [float(v) for v in open(d + f'animal/{int(i):04d}.txt').read().split()]; X, Y = round(z[0] * w), round((1 - z[3]) * h)
b = f[Y:Y + a.shape[0], X:X + a.shape[1]]; k = 6; print(p, f.shape, a.shape, 'écart au bord', [round(float(np.abs(a[s] - b[s]).mean()), 2) for s in (np.s_[:k], np.s_[-k:], np.s_[:, :k], np.s_[:, -k:])]); f[Y:Y + a.shape[0], X:X + a.shape[1]] = a; cv2.imwrite(o, cv2.resize(f, (1280, 720), interpolation=cv2.INTER_AREA))
