"""Bouche dessinée par calcul (épisode 43) : quand l'animation laisse un personnage parler avec un sourire figé, la bouche est redessinée et s'ouvre avec le son du clip. Le visage est suivi image par image.
usage : /root/venvs/img/bin/python bouche43.py <clip.mp4> <marchand|dame> [de la seconde a] [à la seconde b] [son.wav]"""
import cv2, sys, os, subprocess, numpy as np
P = dict(marchand=dict(image="brut/g43_roue_b.png", suivi=(526, 494, 600, 552),
    peau=[(541, 559.5), (546, 557), (553, 558), (560, 560), (569, 560), (577, 554.5), (585, 549), (584, 560), (576, 574), (564, 585), (550, 586), (543, 580), (540, 569)],
    haut=[(545.5, 563), (553, 563.5), (561, 561.5), (569, 557.5), (573, 555)], bas=((547, 566), (553, 569, 14), (562, 566, 13), (570, 558, 5)), levre=(549, 561, 577, 9.5), gris=248, encre=15))
def courbe(L, n=14):
    L = [np.array(p, float) for p in [L[0], *L, L[-1]]]; o = []
    for a in range(1, len(L) - 2): p0, p1, p2, p3 = L[a - 1:a + 3]; o += [.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3) for t in np.linspace(0, 1, n, endpoint=False)]
    return o + [L[-1]]
def calque(q, o, A, s, k=4):                                                          # peau, bouche ouverte de o (0 à 1) et opacité, posées à leur place dans l'image (A : dessin -> image)
    T = lambda L: np.round((np.array(L, float) @ A[:, :2].T + A[:, 2] + .5) * k * 16 - 8).astype(np.int32); e = np.sqrt(abs(np.linalg.det(A[:, :2]))) * k; pts = np.array(q["peau"]) @ A[:, :2].T + A[:, 2]; x0, y0 = np.floor(pts.min(0)).astype(int) - 3; x1, y1 = np.ceil(pts.max(0)).astype(int) + 4; d = np.array([x0, y0]) * k * 16
    c = np.full(((y1 - y0) * k, (x1 - x0) * k), float(q["gris"]), np.float32); m = np.zeros_like(c); cv2.fillPoly(m, [T(q["peau"]) - d], 1., cv2.LINE_AA, 4)
    (g, *B) = q["bas"]; b = courbe([(g[0], g[1]), *[(x, y + h * o) for x, y, h in B], q["haut"][-1]]); h = courbe(q["haut"]); F = T(h + b[::-1]) - d; M = np.zeros_like(c); cv2.fillPoly(M, [F], 1., cv2.LINE_AA, 4)
    f = np.full_like(c, 28.); xl, yl = B[0][0] + 5, B[0][1] + B[0][2] * o + 3; cv2.ellipse(f, tuple(int(v) for v in (T([(xl, yl)])[0] - d) / 16), (int(9 * e), int((2 + 7 * o) * e)), 0, 0, 360, 150., -1, cv2.LINE_AA); c = c * (1 - M) + f * M
    cv2.polylines(c, [F], True, float(q["encre"]), max(1, int(round(1.9 * e))), cv2.LINE_AA, 4); l = q["levre"]; cv2.polylines(c, [T(courbe([(l[0], l[2] + l[3] * o), ((l[0] + l[1]) / 2, l[2] + .8 + l[3] * o), (l[1], l[2] + l[3] * o)])) - d], False, 60., max(1, int(round(1.3 * e))), cv2.LINE_AA, 4)
    r = lambda z: cv2.resize(z, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); return r(c), cv2.GaussianBlur(r(m), (0, 0), .7), (x0, y0, x1, y1)
def ouverture(son, fps, n, a, b):                                                     # ouverture de la bouche image par image, d'après le volume de la voix entre a et b
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", son, "-ac", "1", "-ar", "24000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32); w = int(.045 * 24000); v = np.array([np.sqrt((x[max(0, int(k / fps * 24000) - w):int(k / fps * 24000) + w] ** 2).mean() + 1e-9) if k / fps * 24000 < len(x) else 0 for k in range(n)])
    t = np.arange(n) / fps; v *= (t >= a) & (t <= b); r = np.percentile(v[v > v.max() * .05], 85); o = np.clip((v / r - .12) / .88, 0, 1) ** .8; return np.convolve(np.pad(o, 2, "edge"), [.1, .2, .4, .2, .1], "valid")
def main():
    f, q = sys.argv[1], P[sys.argv[2]]; c = cv2.VideoCapture(f); fps = c.get(5); s = (int(c.get(4)), int(c.get(3))); N = int(c.get(7)); a = float(sys.argv[3]) if len(sys.argv) > 3 else 0.; b = float(sys.argv[4]) if len(sys.argv) > 4 else 1e9; O = ouverture(sys.argv[5] if len(sys.argv) > 5 else f, fps, N, a, b)
    R = cv2.cvtColor(cv2.imread(q["image"]), 6).astype(np.float32); z = max(s[1] / R.shape[1], s[0] / R.shape[0]); u = (round(R.shape[1] * z) - s[1]) // 2; x0, y0, x1, y1 = q["suivi"]; rng = np.random.default_rng(1); W = None; H = []
    M0 = np.float32([[1 / z, 0, x0], [0, 1 / z, y0]]); w, h = int((x1 - x0) * z), int((y1 - y0) * z); ref = cv2.GaussianBlur(cv2.warpAffine(R, M0, (w, h), flags=cv2.INTER_AREA | cv2.WARP_INVERSE_MAP), (0, 0), 1.2); V = []                                           # repère du visage à l'échelle du clip
    while True:
        ok, i = c.read()
        if not ok: break
        V.append(i)
    D = []; w0 = np.float32([[1, 0, x0 * z - u], [0, 1, y0 * z]])
    for n, i in enumerate(V):
        if n / fps <= b + .3:
            g = cv2.GaussianBlur(cv2.cvtColor(i, 6).astype(np.float32), (0, 0), 1.2)
            try: cc, w0 = cv2.findTransformECC(ref, g, w0.copy(), cv2.MOTION_EUCLIDEAN, (3, 60, 1e-4), None, 3)
            except cv2.error as e: cc = 0; print("image", n, "non suivie", str(e)[-90:].strip())
        D.append((*w0.ravel(), cc))
    D = np.array(D);  H = np.pad(D, ((2, 2), (0, 0)), "edge"); L = sum(H[k:len(D) + k] * p for k, p in enumerate((.1, .2, .4, .2, .1)))
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{s[1]}x{s[0]}", "-r", str(fps), "-i", "-", "-i", f, "-map", "0:v", "-map", "1:a?", "-c:a", "copy", "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", f + ".tmp.mp4"], stdin=subprocess.PIPE)
    for n, i in enumerate(V):
        if a - .2 <= n / fps <= b + .3:
            E = L[n, :6].reshape(2, 3); A = np.zeros((2, 3)); A[:, :2] = E[:, :2] * z; A[:, 2] = E[:, 2] - E[:, :2] @ np.array([x0, y0]) * z; d, m, (X0, Y0, X1, Y1) = calque(q, O[n], A, s); m = m[..., None]; i = i.copy(); j = i[Y0:Y1, X0:X1].astype(np.float32); i[Y0:Y1, X0:X1] = (j * (1 - m) + np.clip(d + rng.normal(0, 1.5, d.shape), 0, 255)[..., None] * m).round().clip(0, 255).astype(np.uint8)
        p.stdin.write(i.tobytes())
    p.stdin.close(); p.wait(); os.replace(f + ".tmp.mp4", f); print("bouche", f, N, "images, suivi", D[:, 6].min().round(3), "ouverture", " ".join(str(int(o * 9)) for o in O[::4]))
if __name__ == "__main__": main()
