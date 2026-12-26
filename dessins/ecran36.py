"""Écran d'ordinateur de l'épisode 36 : le panier, « PLUS QUE 12 € » et la barre qui se remplit au rythme de la voix, redessinés par-dessus le plan animé.
usage : /root/venvs/img/bin/python ecran36.py <plan.mp4> <sortie.mp4> <a|b> <instant 1> [instant 2]      (a : la barre avance puis bloque à 23 € sur 35 ; b : une chaussette tombe dans le panier, la barre se remplit)   |  --test <image.png> <a|b> <t1> <t2> <t>"""
import sys; A = sys.argv[1:]; sys.argv = sys.argv[:1]
import subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from moteur import HB
LE, HE, K = 640, 420, 2; Q = np.float32([(438.5, 421.5), (728, 422), (726, 653.5), (438, 612.5)]) * (1088 / 1344) - np.float32([7, 0]); D = cv2.imread("brut/g36_barre.png")
P0 = cv2.getPerspectiveTransform(np.float32([(438.5, 421.5), (728, 422), (726, 653.5), (438, 612.5)]), np.float32([(0, 0), (LE * K, 0), (LE * K, HE * K), (0, HE * K)])); PAN = cv2.warpPerspective(cv2.cvtColor(D, cv2.COLOR_BGR2GRAY), P0, (LE * K, HE * K), flags=cv2.INTER_CUBIC)
PAN = PAN[95 * K // 2 + 40:, 300:1160]; PAN = cv2.resize(PAN, None, fx=.64, fy=.64, interpolation=cv2.INTER_AREA).astype(np.float32); PAN = np.clip((PAN - 20) / 205, 0, 1); PAN[-34:] = 1      # trait du panier, posé en transparence
ss = lambda x: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, x)))
def ecran(q, t, t1, t2):
    """contenu de l'écran à l'instant t"""
    im = Image.new("L", (LE * K, HE * K), 246); d = ImageDraw.Draw(im)
    f = lambda s: ImageFont.truetype(HB.OSW, s); r = .66 * ss((t - t1) / 1.3) if q == "a" else .66 + .34 * ss((t - t1 - .55) / .7)
    if q == "b":                                                                                             # la chaussette tombe dans le panier
        u = (t - t1) / .55
        if 0 < u:
            x, y = LE * K // 2 - 104, int(-190 + 268 * min(1, u) ** 2); C = [(x, y), (x + 78, y), (x + 78, y + 96), (x + 158, y + 134), (x + 158, y + 180), (x + 34, y + 180), (x, y + 134)]; d.polygon(C, fill=214); [d.line([(x + 5, y + j), (x + 73, y + j)], fill=96, width=15) for j in (24, 56, 88)]; d.line(C + [C[0]], fill=20, width=9, joint="curve")
    N = np.array(im).astype(np.float32); h, l = PAN.shape; x0 = (LE * K - l) // 2; N[24:24 + h, x0:x0 + l] *= PAN; im = Image.fromarray(N.astype(np.uint8)); d = ImageDraw.Draw(im)
    B = (110, HE * K - 170, LE * K - 110, HE * K - 74); d.rounded_rectangle(B, 48, fill=222); w = (B[2] - B[0]) * r
    if w > 8: m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle(B, 48, fill=255); M = np.array(m); M[:, int(B[0] + w):] = 0; im.paste(70 if r < .999 else 40, (0, 0), Image.fromarray(M)); d = ImageDraw.Draw(im)
    d.rounded_rectangle(B, 48, outline=20, width=10)
    fini = q == "b" and r > .98; a = 1 if q == "b" else ss((t - t2) / .25)
    if a > 0: s = "LIVRAISON OFFERTE !" if fini else "PLUS QUE 12 €"; g = int(118 * (1 if q == "b" and not fini else .85 + .15 * ss((t - (t1 + 1.25 if fini else t2)) / .2))); d.text((LE * K // 2, B[1] - 88), s, font=f(g), fill=int(246 - 226 * a), anchor="mm")
    return np.array(im)
def pose(i, q, t, t1, t2):
    h, l = i.shape[:2]; s = 2; e = cv2.GaussianBlur(ecran(q, t, t1, t2), (0, 0), 1.1); M = cv2.getPerspectiveTransform(np.float32([(0, 0), (LE * K, 0), (LE * K, HE * K), (0, HE * K)]), Q * s); w = cv2.warpPerspective(e, M, (l * s, h * s), flags=cv2.INTER_AREA).astype(np.float32); m = np.zeros((h * s, l * s), np.float32); cv2.fillConvexPoly(m, np.round(Q * s).astype(np.int32), 1.)
    w = cv2.resize(w * m, (l, h), interpolation=cv2.INTER_AREA)[..., None]; m = cv2.resize(m, (l, h), interpolation=cv2.INTER_AREA)[..., None]; return (i * (1 - m) + w).clip(0, 255).astype(np.uint8)
if __name__ == "__main__":
    if A[0] == "--test": i = cv2.resize(D, None, fx=1088 / 1344, fy=1088 / 1344, interpolation=cv2.INTER_AREA)[:, 7:615]; cv2.imwrite(A[1], pose(i, A[2], float(A[5]), float(A[3]), float(A[4]))); sys.exit()
    c = cv2.VideoCapture(A[0]); fps, l, h = c.get(5), int(c.get(3)), int(c.get(4)); t1 = float(A[3]); t2 = float(A[4]) if len(A) > 4 else t1
    w = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{l}x{h}", "-r", str(fps), "-i", "-", "-i", A[0], "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "fast", "-crf", "12", "-pix_fmt", "yuv420p", "-c:a", "copy", A[1]], stdin=subprocess.PIPE); n = 0
    while 1:
        o, i = c.read()
        if not o: break
        w.stdin.write(pose(i, A[2], n / fps, t1, t2).tobytes()); n += 1
    w.stdin.close(); assert w.wait() == 0; print("ok", A[1], n, "images")
