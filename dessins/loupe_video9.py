"""Plan 9 de l'épisode 39 : efface dans la vidéo le cercle de loupe resté sur le visage. Le visage est suivi image par image ; la vidéo commence quand la loupe est baissée."""
import cv2, numpy as np, subprocess, sys
from sans_montre_outils import courbe
V = "../Grok/episode_39/videos/plan_09.mp4"; c = cv2.VideoCapture(V); I = []
while True:
    ok, i = c.read()
    if not ok: break
    I.append(cv2.cvtColor(i, cv2.COLOR_BGR2GRAY))
REFI, D = 72, int(sys.argv[2]) if len(sys.argv) > 2 else 40; P = 244; K = 4; x, y, w, h = 200, 270, 260, 270
S = [([(273.5, 404), (273, 425), (277, 452), (285, 473), (296, 487), (312, 495)], 9, P), ([(306, 495), (325, 496), (343, 487), (358, 473), (371, 452), (381, 428), (386, 405), (386, 385), (380, 364), (370, 349)], 13, P), ([(374, 354), (362, 343), (348, 336), (333, 335), (320, 337), (306, 346), (296, 358), (293.5, 366)], 13, P), ([(322, 333), (300, 332), (283, 337)], 6, P),
     ([(340, 482), (352, 470), (362, 455)], 8, P), ([(269.5, 415), (270.5, 438), (277, 460), (287, 480), (301, 497)], 6.5, P), ([(366, 440), (354, 465), (341, 480), (320, 494)], 9, P), ([(297, 366), (312, 348), (333, 341), (352, 345), (365, 354)], 7, P), ([(376, 362), (382, 380), (384, 396), (381, 412)], 9, P),
     ([(313.4, 315), (313, 327), (307, 341), (297, 350), (284, 352.5)], 3.2, 12), ([(284, 352.5), (288, 363), (288.5, 375), (283, 387), (274, 395)], 3.2, 12), ([(309, 325.5), (325, 324), (342, 321)], 2.4, 12), ([(268.5, 404), (268, 415), (263, 427)], 2.8, 12)]
S = [(courbe(C), e, v) for C, e, v in S]
FIN_ = 122
def efface(i, A, tard=0.):
    z = cv2.resize(i[y:y + h, x:x + w], None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC).astype(np.float32); k = float(np.sqrt(abs(np.linalg.det(A[:, :2]))))
    for u, (C, e, v) in enumerate(S):
        if v < 100 and tard > .5 and u == len(S) - 2: continue                                                  # mèche déjà visible quand la tête est relevée
        if v > 100: e = e * (1 + .4 * tard)
        m = np.zeros(z.shape, np.uint8); cv2.polylines(m, [np.int32((C @ A[:, :2].T + A[:, 2] - (x, y) + .5) * K)], False, 255, int(e * k * K), cv2.LINE_AA); m = cv2.GaussianBlur(m, (0, 0), 2).astype(np.float32) / 255; z = z * (1 - m) + v * m
    o = i.copy(); o[y:y + h, x:x + w] = np.clip(cv2.resize(z, (w, h), interpolation=cv2.INTER_AREA), 0, 255).astype(np.uint8); return o
# suivi : l'anneau est recalé d'une image à la suivante (suite de petits déplacements), à demi-taille
flou = lambda i: cv2.GaussianBlur(cv2.resize(i, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), (0, 0), 1.2); AN = courbe([(273, 420), (285, 473), (312, 495), (343, 487), (371, 452), (386, 405), (380, 364), (350, 336), (320, 337), (296, 358), (285, 380), (273, 410)]); F = [flou(i) for i in I]
H3 = lambda A: np.vstack([A, [0, 0, 1]]); T = {REFI: np.float64([[1, 0, 0], [0, 1, 0]])}; CC = {}
def masque(A, e): m = np.zeros(F[0].shape, np.uint8); cv2.polylines(m, [np.int32((AN @ A[:, :2].T + A[:, 2]) * .5)], True, 255, e); return m
def ecc(a, b, W0, m, mode=cv2.MOTION_AFFINE, n=40):
    try: return cv2.findTransformECC(a, b, np.float32(W0), mode, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, n, 1e-5), m, 3)
    except cv2.error: return -1, np.float32(W0)
demi = lambda A: np.float64([[A[0, 0], A[0, 1], A[0, 2] * .5], [A[1, 0], A[1, 1], A[1, 2] * .5]]); plein = lambda A: np.float64([[A[0, 0], A[0, 1], A[0, 2] * 2], [A[1, 0], A[1, 1], A[1, 2] * 2]])
for sens in (1, -1):
    n = REFI + sens
    while D <= n <= FIN_:
        q = n - sens; c1, w_ = ecc(F[q], F[n], np.eye(2, 3), masque(T[q], 15)); A = (H3(plein(w_)) @ H3(T[q]))[:2]; c2, w2 = ecc(F[REFI], F[n], demi(A), masque(T[REFI], 13), n=25); B = plein(w2)
        T[n] = B if c2 > .8 and np.abs(AN @ B[:, :2].T + B[:, 2] - AN @ A[:, :2].T - A[:, 2]).max() < 4 else A; CC[n] = (round(c1, 2), round(c2, 2)); n += sens
print("corrélation la plus basse", sorted((v[0], n) for n, v in CC.items())[:4], "| recalées sur la référence", sum(v[1] > .8 for v in CC.values()), "/", len(CC))
CL = {n: efface(I[n], T[n], float(np.clip((n - 76) / 8, 0, 1))) for n in range(D, FIN_ + 1)}; SUITE = list(range(D, 79)) + list(range(77, D, -1)) + list(range(D, FIN_ + 1)); O = [CL[n] for n in SUITE]; p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{I[0].shape[1]}x{I[0].shape[0]}", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "11", "-pix_fmt", "yuv420p", "grok/39_plan_09_corrige.mp4"], stdin=subprocess.PIPE); [p.stdin.write(o.tobytes()) for o in O]; p.stdin.close(); p.wait()
print(len(O), "images", round(len(O) / 24, 2), "s"); L = [SUITE.index(n) for n in (40, 78)] + [len(O) - 1 - (FIN_ - n) for n in (82, 86, 90, 96, 102, 108, 115, 122)]; v = [cv2.putText(cv2.resize(O[q][250:560, 180:480], (360, 372)), str(SUITE[q]), (5, 25), 0, .8, 0, 2) for q in L]; cv2.imwrite(sys.argv[1], np.vstack([np.hstack(v[:5]), np.hstack(v[5:])]))
