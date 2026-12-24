# adoucit_droite.py plan [largeur] : fond le bord droit de la zone animée dans le décor, pour que l'ombre portée ne soit jamais coupée net
import sys, cv2, glob, os, numpy as np
p = sys.argv[1]; L = int(sys.argv[2]) if len(sys.argv) > 2 else 60; d = f'rv_n/{p}'; assert not os.path.exists(d + '/adouci_d'), 'déjà fait'
F = cv2.imread(d + '/decor/0040.png', cv2.IMREAD_UNCHANGED)[..., :3].astype(np.float32); F = F / 257 if F.max() > 255 else F; H, W = F.shape[:2]; os.makedirs(f'nt/brut_{p}', exist_ok=True)
for f in sorted(glob.glob(d + '/animal/*.png')):
    a = cv2.imread(f)[..., :3]; cv2.imwrite(f'nt/brut_{p}/' + os.path.basename(f), a); z = [float(v) for v in open(f[:-3] + 'txt').read().split()]; X, Y = round(z[0] * W), round((1 - z[3]) * H); h, w = a.shape[:2]
    if X + w > W - 3: continue
    h = min(h, H - Y); u = np.clip((w - 1 - np.arange(w)) / L, 0, 1); k = (u * u * (3 - 2 * u))[None, :, None]; b = a.astype(np.float32); b[:h] = F[Y:Y + h, X:X + w] * (1 - k) + b[:h] * k; cv2.imwrite(f, np.clip(b + .5, 0, 255).astype(np.uint8))
open(d + '/adouci_d', 'w').write('ok')
