# adoucit_bords.py plan [côtés] [largeur max] [largeurs imposées : D60 B50…] : fond les bords de la zone animée dans le décor (G gauche, D droite, H haut, B bas), sans jamais toucher l'animal ; originaux gardés dans nt/brut2_plan
import sys, cv2, glob, os, numpy as np
p = sys.argv[1]; C = sys.argv[2] if len(sys.argv) > 2 else 'GDHB'; LM = int(sys.argv[3]) if len(sys.argv) > 3 else 64; d = f'rv_n/{p}'; assert not os.path.exists(d + '/adouci_b'), 'déjà fait'
F = cv2.imread(d + '/decor/0040.png', cv2.IMREAD_UNCHANGED)[..., :3].astype(np.float32); F = F / 257 if F.max() > 255 else F; H, W = F.shape[:2]; os.makedirs(f'nt/brut2_{p}', exist_ok=True); I = []; m = dict.fromkeys(C, 999)
for f in sorted(glob.glob(d + '/animal/*.png')):
    a = cv2.imread(f)[..., :3]; cv2.imwrite(f'nt/brut2_{p}/' + os.path.basename(f), a); z = [float(v) for v in open(f[:-3] + 'txt').read().split()]; X, Y = round(z[0] * W), round((1 - z[3]) * H); h, w = min(a.shape[0], H - Y), min(a.shape[1], W - X); b = a.astype(np.float32); D = np.abs(cv2.GaussianBlur(b[:h, :w] - F[Y:Y + h, X:X + w], (0, 0), 3)).max(2) > 45
    s = dict(G=(X > 3, D.any(0)), D=(X + w < W - 3, D.any(0)[::-1]), H=(Y > 3, D.any(1)), B=(Y + h < H - 3, D.any(1)[::-1])); I.append((f, a, b, X, Y, h, w, {k: s[k][0] for k in C}))
    for k in C:
        if s[k][0] and s[k][1].any(): m[k] = min(m[k], int(np.argmax(s[k][1])))
L = {k: max(8, min(LM, m[k] - 5)) for k in C}; L.update({x[0]: int(x[1:]) for x in sys.argv[4:]}); r = lambda n, l: (lambda u: u * u * (3 - 2 * u))(np.clip((np.arange(n) + .0) / l, 0, 1))
for f, a, b, X, Y, h, w, ok in I:
    k = np.ones((h, w), np.float32)
    if ok.get('G'): k *= r(w, L['G'])[None]
    if ok.get('D'): k *= r(w, L['D'])[::-1][None]
    if ok.get('H'): k *= r(h, L['H'])[:, None]
    if ok.get('B'): k *= r(h, L['B'])[::-1][:, None]
    k = k[..., None]; b[:h, :w] = F[Y:Y + h, X:X + w] * (1 - k) + b[:h, :w] * k; cv2.imwrite(f, np.clip(b + .5, 0, 255).astype(np.uint8))
open(d + '/adouci_b', 'w').write('ok'); print(p, 'marges', m, 'fondus', L)
