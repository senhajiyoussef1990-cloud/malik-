"""Remplace les jambes du renard dans le dessin sA_duo et dans le clip de Grok (caméra fixe : la zone ne bouge presque pas)."""
import cv2, numpy as np, subprocess
B = "brut/"; o = cv2.imread(B + "sA_duo_pied_coupe.png")
if o is None: o = cv2.imread(B + "sA_duo.png"); cv2.imwrite(B + "sA_duo_pied_coupe.png", o)
n = o.astype(np.float32).copy(); v = cv2.resize(cv2.imread(B + "sA_jambes1.png"), (640, 640), interpolation=cv2.INTER_AREA).astype(np.float32)
Z = np.array([[250, 262], [300, 243], [420, 236], [520, 246], [560, 300], [582, 400], [586, 560], [592, 650], [430, 712], [250, 712], [225, 690], [232, 400]], np.float32) * 640 / 768 + [0, 704]
m = np.zeros(o.shape[:2], np.uint8); cv2.fillPoly(m, [Z.astype(np.int32)], 255); a = cv2.GaussianBlur(m, (0, 0), 3).astype(np.float32)[..., None] / 255; p = n.copy(); p[704:1344, :640] = v; n = n * (1 - a) + p * a; n = np.clip(n, 0, 255).astype(np.uint8); cv2.imwrite(B + "sA_duo.png", n)
c = cv2.VideoCapture("grok/plan_1_grok.mp4"); F = []
while True:
    ok, i = c.read()
    if not ok: break
    F.append(i)
h, w = F[0].shape[:2]; g = lambda i: cv2.cvtColor(i, cv2.COLOR_BGR2GRAY)
M = np.float32([[w / 756, 0, -6 * w / 756], [0, h / 1344, 0]]); r, M = cv2.findTransformECC(g(F[0]), g(o), cv2.invertAffineTransform(M).astype(np.float32), cv2.MOTION_AFFINE, (3, 200, 1e-6), None, 5); print("calage", round(r, 4), M.round(4).tolist())
W = lambda i, f=cv2.INTER_CUBIC: cv2.warpAffine(i, M, (w, h), flags=f | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
N, O, A = W(n).astype(np.float32), W(o).astype(np.float32), W(m, cv2.INTER_LINEAR); A = cv2.GaussianBlur(A, (0, 0), 2.5).astype(np.float32)[..., None] / 255; z = A[..., 0] > .5
S = np.stack([f[z] for f in F[::12]]).astype(np.float32); print("mouvement dans la zone (écart moyen à la première image)", [round(float(np.abs(s - S[0]).mean()), 1) for s in S])
d = cv2.erode(z.astype(np.uint8), np.ones((3, 3))) > 0
p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", "24", "-i", "-", "-i", "grok/plan_1_grok.mp4", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "12", "-pix_fmt", "yuv420p", "-c:a", "copy", "grok/plan_1_jambes.mp4"], stdin=subprocess.PIPE)
for f in F:
    f = f.astype(np.float32); s = cv2.GaussianBlur(z.astype(np.float32), (0, 0), 1); L = np.array([np.median(f[..., k][d]) - np.median(O[..., k][d]) for k in range(3)], np.float32)   # même lumière que le clip
    p.stdin.write(np.clip(f * (1 - A) + (N + L) * A, 0, 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
