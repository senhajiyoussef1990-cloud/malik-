"""Roue de la foire (épisode 43) : disque à huit cases dessiné par calcul, qui tourne derrière les personnages dans un clip déjà monté.
usage : /root/venvs/img/bin/python roue43.py <clip.mp4> <tours par seconde> [départ en tours] [jusqu'à la seconde x] [ecran]"""
import cv2, sys, os, subprocess, numpy as np
GEO = (391., 399., 180., 219., 28 / 219); ECR = (244., 651., 79., 80.5, 0.)               # dessin 768x1344 : centre, rayons, décalage du moyeu (la foire, puis l'écran de l'ordinateur)
def disque(s, geo, tours=0., f=3):                                                    # gris du disque et opacité (ellipse intérieure), sur une image de taille s
    cx, cy, rx, ry, v = geo; W, l1, l2, l3 = (200, 9, 7.4, 10) if rx > 100 else (80, 3.2, 2.4, 4.2); x0, x1, y0, y1 = int(cx - rx - 4), int(cx + rx + 5), int(cy - ry - 4), int(cy + ry + 5); Y, X = np.mgrid[y0 * f:y1 * f, x0 * f:x1 * f]; x = ((X + .5) / f - .5 - cx) / rx; y = ((Y + .5) / f - .5 - cy) / ry
    d = 1 - v * y; a, b = x * np.sqrt(1 - v * v) / d, (y - v) / d; r = np.hypot(a, b); A = (np.arctan2(b, a) / (2 * np.pi) - tours) * 8; k = np.round(A); e = r * np.abs(np.sin((A - k) * np.pi / 4)) * W   # e : distance au rayon le plus proche, en pixels
    i = np.where(np.floor(A).astype(int) % 2 == 0, 236., 128.); i = np.where((e < l1) & (np.cos((A - k) * np.pi / 4) > 0), 156., i); i = np.where((e >= l2) & (e < l3), 22., i); i = np.where(r > (.985 if W > 100 else .975), 22., i); m = (x * x + y * y <= 1).astype(np.float32)
    q = lambda z: cv2.resize(z.astype(np.float32), (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); I, M = np.zeros(s, np.float32), np.zeros(s, np.float32); I[y0:y1, x0:x1] = q(i); M[y0:y1, x0:x1] = q(m); return I, M
def visible(g, S, M, geo, seuil=42):                                                  # partie du disque qui n'est pas cachée par un personnage : ce qui ressemble au disque immobile, d'un seul tenant autour du moyeu
    cx, cy, rx, ry, v = geo; e = cv2.ellipse(np.zeros(g.shape, np.uint8), (int(cx), int(cy)), (int(rx), int(ry)), 0, 0, 360, 1, -1); h = cv2.ellipse(np.zeros(g.shape, np.uint8), (int(cx + 2 * rx / 180), int(cy + v * ry + 1)), (int(rx * .155), int(ry * .123)) if rx > 100 else (6, 6), 0, 0, 360, 1, -1)
    D = cv2.GaussianBlur(np.abs(g.astype(np.float32) - S), (0, 0), 1.); b = cv2.erode(cv2.dilate(((D < seuil) & (e > 0)).astype(np.uint8), np.ones((3, 3))), np.ones((3, 3))); o = cv2.erode(b, np.ones((5, 5)))
    n, L = cv2.connectedComponents(o | h); keep = (L == L[int(cy + v * ry), int(cx)]).astype(np.uint8); return cv2.dilate(keep, np.ones((5, 5))) & b & (1 - h)
def echelle(geo, s, d=(1344, 768)): a, b = s[1] / d[1], s[0] / d[0]; return ((geo[0] + .5) * a - .5, (geo[1] + .5) * b - .5, geo[2] * a, geo[3] * b, geo[4])
def main():
    f, w = sys.argv[1], float(sys.argv[2]); t0 = float(sys.argv[3]) if len(sys.argv) > 3 else 0.; fin = float(sys.argv[4]) if len(sys.argv) > 4 else 1e9; c = cv2.VideoCapture(f); fps = c.get(5); s = (int(c.get(4)), int(c.get(3))); geo = echelle(ECR if 'ecran' in sys.argv else GEO, s); S, _ = disque(s, geo); rng = np.random.default_rng(1)
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{s[1]}x{s[0]}", "-r", str(fps), "-i", "-", "-i", f, "-map", "0:v", "-map", "1:a?", "-c:a", "copy", "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", f + ".tmp.mp4"], stdin=subprocess.PIPE); n = 0; V = None; B = rng.normal(0, 3, s)
    while True:
        ok, i = c.read()
        if not ok: break
        if n / fps < fin:
            m = visible(cv2.cvtColor(i, 6), S, _, geo).astype(np.float32); m = cv2.GaussianBlur(m, (0, 0), .7); T, A = disque(s, geo, t0 + w * n / fps, 2); a = (m * A)[..., None]; i = (i * (1 - a) + np.clip(T + B, 0, 255)[..., None] * a).round().astype(np.uint8)
        p.stdin.write(i.tobytes()); n += 1
    p.stdin.close(); p.wait(); os.replace(f + ".tmp.mp4", f); print("roue", f, n, "images")
if __name__ == "__main__": main()
