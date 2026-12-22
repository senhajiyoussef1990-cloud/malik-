"""recolore.py NN cle[,cle…] : redonne à nettes/ la teinte du dessin d'origine (images/), sans toucher à la netteté ni à la vivacité des couleurs. Refaire ensuite levres.py sur ces images."""
import sys, os, shutil, numpy as np, cv2
e, C = sys.argv[1], sys.argv[2].split(',')
for c in C:
    n = f'../ep{e}/nettes/{c}.jpg'; b = cv2.imread(n); a = cv2.resize(cv2.imread(f'../ep{e}/images/{c}.jpg'), b.shape[1::-1], interpolation=cv2.INTER_CUBIC)
    A, B = (cv2.cvtColor(i.astype(np.float32) / 255, cv2.COLOR_BGR2LAB) for i in (a, b)); s = b.shape[1] / 90
    # moyenne locale limitée aux pixels de clarté et de couleur voisines (filtre guidé par la clarté), pour ne pas faire baver une couleur sur l'autre
    d = B[..., 1:]; f = lambda x: cv2.boxFilter(x, -1, (int(s) | 1,) * 2); L = B[..., 0]; mL = f(L); vL = f(L * L) - mL ** 2 + 4; R = []
    for k in (1, 2):
        x = A[..., k] - B[..., k]; mx = f(x); p = (f(x * L) - mx * mL) / vL; R.append(f(p) * L + f(mx - p * mL))
    q = d + np.dstack(R); r0 = np.hypot(d[..., 0], d[..., 1]); r1 = np.hypot(q[..., 0], q[..., 1]); q *= (np.clip(np.maximum(r0, r1) / (r1 + 1e-3), 1, 1.6))[..., None]   # garde la vivacité
    B[..., 1:] = q; cv2.imwrite(n, np.clip(cv2.cvtColor(B, cv2.COLOR_LAB2BGR) * 255, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 95]); print(e, c, 'teinte redonnée', flush=True)
