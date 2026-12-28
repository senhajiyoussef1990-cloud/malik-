"""Roue de la foire (épisode 43) : disque à huit cases dessiné par calcul, qui tourne derrière les personnages dans un clip déjà monté.
usage : /root/venvs/img/bin/python roue43.py <clip.mp4> <tours par seconde> [arrêt à la seconde x] [ecran]"""
import cv2, sys, os, subprocess, numpy as np
GEO = (391., 399., 180., 219., 28 / 219); ECR = (244., 651., 79., 80.5, 0.)               # dessin 768x1344 : centre, rayons, décalage du moyeu (la foire, puis l'écran de l'ordinateur)
def disque(s, geo, tours=0., f=3):                                                    # gris du disque et opacité (ellipse intérieure), sur une image de taille s
    cx, cy, rx, ry, v = geo; W, l1, l2, l3 = (200, 9, 7.4, 10) if rx > 100 else (80, 3.2, 2.4, 4.2); x0, x1, y0, y1 = int(cx - rx - 4), int(cx + rx + 5), int(cy - ry - 4), int(cy + ry + 5); Y, X = np.mgrid[y0 * f:y1 * f, x0 * f:x1 * f]; x = ((X + .5) / f - .5 - cx) / rx; y = ((Y + .5) / f - .5 - cy) / ry
    d = 1 - v * y; a, b = x * np.sqrt(1 - v * v) / d, (y - v) / d; r = np.hypot(a, b); A = (np.arctan2(b, a) / (2 * np.pi) - tours) * 8; k = np.round(A); e = r * np.abs(np.sin((A - k) * np.pi / 4)) * W   # e : distance au rayon le plus proche, en pixels
    i = np.where(np.floor(A).astype(int) % 2 == 0, 236., 128.); i = np.where((e < l1) & (np.cos((A - k) * np.pi / 4) > 0), 156., i); i = np.where((e >= l2) & (e < l3), 22., i); i = np.where(r > (.985 if W > 100 else .975), 22., i); m = (x * x + y * y <= 1).astype(np.float32)
    q = lambda z: cv2.resize(z.astype(np.float32), (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); I, M = np.zeros(s, np.float32), np.zeros(s, np.float32); I[y0:y1, x0:x1] = q(i); M[y0:y1, x0:x1] = q(m); return I, M
def visible(g, F, S, geo, seuil=42):                                                  # partie du disque qui n'est pas cachée par un personnage : ce qui ressemble au disque immobile (dessin de départ F ou disque calculé S), d'un seul tenant autour du moyeu
    cx, cy, rx, ry, v = geo; e = cv2.ellipse(np.zeros(g.shape, np.uint8), (int(round(cx)), int(round(cy))), (int(rx) + 1, int(ry) + 1), 0, 0, 360, 1, -1); h = cv2.ellipse(np.zeros(g.shape, np.uint8), (int(cx + 2 * rx / 180), int(cy + v * ry + 1)), (int(rx * .155), int(ry * .123)) if rx > 100 else (6, 6), 0, 0, 360, 1, -1)
    q = lambda z: cv2.GaussianBlur(np.abs(g.astype(np.float32) - z), (0, 0), 1.); D = np.minimum(np.where(cv2.GaussianBlur(np.abs(F - S), (0, 0), 1.) < 45, q(F), 255), q(S)); b = cv2.morphologyEx(((D < seuil) & (e > 0)).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)); o = cv2.erode(b, np.ones((5, 5), np.uint8))
    n, L = cv2.connectedComponents(o | h); keep = (L == L[int(cy + v * ry), int(cx)]).astype(np.uint8); k = cv2.dilate(keep, np.ones((5, 5), np.uint8)) & b; t = cv2.morphologyEx(k, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)); c = e & (1 - t) & (1 - h); K = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)); r = cv2.morphologyEx(c, cv2.MORPH_OPEN, K); return e & (1 - h) & (1 - (cv2.dilate(r, K) & c))      # les traits fins qui restent sont l'ancien rayon
def echelle(geo, s, d=(1344, 768)): k = max(s[1] / d[1], s[0] / d[0]); u, v = (round(d[1] * k) - s[1]) // 2, (round(d[0] * k) - s[0]) // 2; return ((geo[0] + .5) * k - .5 - u, (geo[1] + .5) * k - .5 - v, geo[2] * k, geo[3] * k, geo[4])      # même cadrage que anime.cadre : mise à l'échelle puis bords coupés
def main():
    sys.path.insert(0, "../outils_commun"); from anime import cadre
    f, w = sys.argv[1], float(sys.argv[2]); fin = float(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3] != "ecran" else 0.; ecran = "ecran" in sys.argv; c = cv2.VideoCapture(f); fps = c.get(5); s = (int(c.get(4)), int(c.get(3))); N = int(c.get(7)); geo = echelle(ECR if ecran else GEO, s); rng = np.random.default_rng(1)
    F = cv2.cvtColor(cadre("brut/g43_ecran_a.png" if ecran else "brut/g43_roue_b.png", s[1], s[0], True), 6).astype(np.float32); S = disque(s, geo)[0]; d = 1.3
    if fin: w = max(1, round(w * (fin - d / 2) * 4)) / 4 / (fin - d / 2)                # la roue ralentit et s'arrête à « fin », une case pile en haut comme sur le dessin
    angle = lambda t: w * t if not fin or t < fin - d else w * (fin - d) + w * (min(t, fin) - fin + d) - w * (min(t, fin) - fin + d) ** 2 / (2 * d)
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{s[1]}x{s[0]}", "-r", str(fps), "-i", "-", "-i", f, "-map", "0:v", "-map", "1:a?", "-c:a", "copy", "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", f + ".tmp.mp4"], stdin=subprocess.PIPE); n = 0; B = rng.normal(0, 2, s); A0 = None
    while True:
        ok, i = c.read()
        if not ok: break
        if not fin or n / fps < fin:
            m = visible(cv2.cvtColor(i, 6), F, S, geo).astype(np.float32); m = cv2.GaussianBlur(m, (0, 0), .7); T, A = disque(s, geo, angle(n / fps), 2); a = (m * A)[..., None]; i = (i * (1 - a) + np.clip(T + B, 0, 255)[..., None] * a).round().astype(np.uint8)
        p.stdin.write(i.tobytes()); n += 1
    p.stdin.close(); p.wait(); os.replace(f + ".tmp.mp4", f); print("roue", f, n, "images,", round(w, 3), "tour par seconde")
if __name__ == "__main__": main()
