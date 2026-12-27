"""Épisode 41, scènes du banc : l'archet va et vient (bras, main et archet découpés dans le dessin, glissés le long de l'archet), feuilles parasites effacées.
usage : archet41.py <dossier des images d'origine> <dossier de sortie> <images par coup d'archet> [mediane]"""
import sys, glob, os, numpy as np, cv2
A, O, N = sys.argv[1], sys.argv[2], int(sys.argv[3]); T = sorted(glob.glob(A + "/*.png")); I = [cv2.imread(f) for f in T]; h, l = I[0].shape[:2]
D = cv2.resize(cv2.imread("brut/g41_banc.png"), (l, h), interpolation=cv2.INTER_AREA)
if abs(D.mean() - I[0].mean()) > 6: print("attention, lumière", D.mean(), I[0].mean())
D = I[0].copy()                                                                                   # image 0 = le dessin passé au même moule que les autres : même grain, même lumière
def poly(p, flou=0):
    m = np.zeros((h * 4, l * 4), np.uint8); cv2.fillPoly(m, [np.int32(np.float32(p) * 4)], 255); m = cv2.resize(m, (l, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    return cv2.GaussianBlur(m, (0, 0), flou) if flou else m
B0, B1 = np.float32([400, 537]), np.float32([534.5, 407.5]); U = (B1 - B0) / np.linalg.norm(B1 - B0); V = np.float32([-U[1], U[0]])
MANCHE = [(391, 475.5), (380, 479), (365, 489), (348, 501.5), (335, 509.5), (323, 516.5), (310, 526), (302, 535), (298.7, 546), (300, 554), (306, 561), (316, 566), (328, 568.3), (339, 566.5), (347, 562), (358, 552), (362, 533), (372, 529), (381, 520), (386, 508), (390.5, 497)]
MAIN = [(336, 548), (338, 539), (344, 533), (357, 531), (370, 526.5), (384, 525.5), (394, 526.5), (400, 531), (401.5, 538), (401, 546), (394, 554), (387, 559.5), (377, 561.5), (373, 558), (369, 554.5), (364, 555.5), (358, 556.5), (352, 559), (346, 560.5), (341, 558), (337, 554)]
ARCHET = [B0 - V * 4.6 - U * 8, B0 - V * 4.6 + U * 162, B1 - V * 6.5 - U * 14, B1 - V * 7 + U * 1, B1 + U * 4.5, B1 + V * 6 + U * 1, B1 + V * 6 - U * 14, B0 + V * 4 + U * 162, B0 + V * 4 - U * 8]
mS, mM, mA = poly(MANCHE), poly(MAIN), poly(ARCHET); MB = np.maximum(np.maximum(mS, mM), mA)
# --- fond sans le bras ni l'archet : le banc prolongé, les cheveux, la robe ; bout de l'archet comblé
F = D.copy(); g = MB > .02; g = cv2.dilate(g.astype(np.uint8), np.ones((3, 3))) > 0; zb = cv2.dilate(((mS > .02) | (mM > .02)).astype(np.uint8), np.ones((9, 9))) > 0; zb |= poly([(366, 556), (383, 556), (383, 573), (368, 573)]) > .5
yy, xx = np.mgrid[0:h, 0:l]; ligne = np.median(D[:, 288:296], 1)[:, None].repeat(l, 1).astype(np.float32); f = F.astype(np.float32); robe = np.median(D[545:560, 412:425].reshape(-1, 3), 0)
noir = poly([(349, 480), (349, 500), (352, 566), (352, 572), (390, 580), (390, 480)])[..., None]; torse = poly([(383.5, 515), (384.5, 530), (387.5, 545), (388, 575), (430, 575), (430, 515)])[..., None]; bord = poly([(382, 515), (383, 530), (386, 545), (386.5, 575), (389, 575), (388.8, 545), (385.8, 530), (385.5, 515)])[..., None]
f = ligne * (1 - noir) + 4 * noir; f = f * (1 - torse) + robe * torse; f = f * (1 - bord) + 4 * bord; zb &= ~((xx >= 360) & (yy < 519)); q = cv2.GaussianBlur(zb.astype(np.float32), (0, 0), .8)[..., None]; F = np.clip(D * (1 - q) + f * q, 0, 255).astype(np.uint8)      # l'épaule ne bouge pas
F = cv2.inpaint(F, (g & ~zb & (mA > .01)).astype(np.uint8) * 255, 5, cv2.INPAINT_TELEA)
# --- poids du mouvement : 0 à la couture de l'épaule, 1 à la main et à l'archet, réparti en douceur dans la manche
W = np.zeros((h, l), np.float32); lib = cv2.dilate((mS > .02).astype(np.uint8), np.ones((31, 31))) > 0; un = (cv2.dilate((mM > .02).astype(np.uint8), np.ones((9, 9))) > 0) | (mA > .02); zero = (xx - 391) * .97 + (yy - 500) * .05 > -4; zero &= yy < 520; W[lib] = .5; W[zero & lib] = 0; W[un] = 1
for _ in range(1500):
    K = cv2.blur(W, (3, 3)); W = np.where(lib & ~un & ~(zero & ~un), K, W)
W = cv2.GaussianBlur(W, (0, 0), 1.5); W = np.where(un, 1, W).astype(np.float32); W[~lib] = 1
def pose(d):
    d1, d2 = np.float32(d * U[0]), np.float32(d * U[1]); w = W.copy(); X0, Y0 = xx.astype(np.float32), yy.astype(np.float32)
    for _ in range(6): w = cv2.remap(W, X0 - d1 * w, Y0 - d2 * w, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    mx, my = X0 - d1 * w, Y0 - d2 * w; a = cv2.remap(MB, mx, my, cv2.INTER_LINEAR)[..., None]; s = cv2.remap(D, mx, my, cv2.INTER_CUBIC); return F * (1 - a) + s * a
n = V * 14; Z = poly([(288, 480), (340, 480), (352, 476), (400, 470), (427, 467), (450, 459), B0 + U * 112 - n, B1 + U * 22 - n, (560, 380), (l, 380), (l, h), (288, h)], 2.5)[..., None]
med = len(sys.argv) > 4; os.makedirs(O, exist_ok=True); HO = 1 - poly([(48, 290), (240, 290), (240, 480), (200, 516), (178, 532), (150, 532), (118, 516), (48, 480)], 4)[..., None]; HO *= 1 - poly([(330, 280), (560, 280), (560, 480), (330, 480)], 4)[..., None]
for k in range(len(I)):
    i = I[k].astype(np.float32)
    if med: m = np.median(np.stack(I[max(0, min(k - 9, len(I) - 32)):max(19, min(k + 10, len(I) - 13))]), 0); i = m * HO + i * (1 - HO)
    d = float(4 - 9 * np.cos(np.pi * k / N)); cv2.imwrite(f"{O}/{os.path.basename(T[k])}", np.clip(pose(d) * Z + i * (1 - Z), 0, 255).round().astype(np.uint8))
print("ok", O, len(I))
if os.environ.get("VOIR"): c = lambda i: cv2.resize(np.clip(i, 0, 255).astype(np.uint8)[470:590, 290:440], None, fx=6, fy=6, interpolation=cv2.INTER_NEAREST); cv2.imwrite(os.environ["VOIR"], np.hstack([c(F), c(D * MB[..., None] + (1 - MB[..., None]) * (255, 0, 255))]))
