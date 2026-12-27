"""Épisode 42, dessin d'ouverture : efface la main en trop posée sur la table et referme le bas de la manche."""
import cv2, numpy as np
A = "/tmp/claude-0/s/045238460676/scratchpad/g42_ouv_origine.png"; i = cv2.imread(A); h = cv2.cvtColor(i, cv2.COLOR_BGR2HSV); x0, y0, x1, y1 = 444, 786, 512, 826
o = np.zeros(i.shape[:2], np.uint8); z = h[y0:y1, x0:x1]; o[y0:y1, x0:x1] = ((z[..., 0] < 16) & (z[..., 1] > 150) & (z[..., 2] > 110)).astype(np.uint8)
n, l, s, _ = cv2.connectedComponentsWithStats(o); o = (l == 1 + int(np.argmax(s[1:, 4]))).astype(np.uint8); m = cv2.dilate(cv2.morphologyEx(o, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
B = np.array([(436, 803), (455, 803.4), (470, 805.5), (486, 806.8), (500, 806), (512, 804)], np.float32)                  # bas de la manche
xs = np.arange(i.shape[1]); yb = np.interp(xs, B[:, 0], B[:, 1]); Y = np.arange(i.shape[0])[:, None]; bas = (m > 0) & (Y > yb[None]); hau = (m > 0) & (Y <= yb[None]); r = i.astype(np.float32)
omb = np.percentile(i[818:823, 452:472].reshape(-1, 3), 75, axis=0); r[bas] = omb                                          # la table reste à l'ombre sous la manche
man = np.median(i[772:784, 462:500].reshape(-1, 3), 0); r[hau] = man; v = r.copy(); R = np.random.default_rng(2); v += R.normal(0, 1.5, v.shape[:2])[..., None]; r[m > 0] = v[m > 0]
b = cv2.GaussianBlur(r, (0, 0), 1.6); bord = (cv2.dilate(m, np.ones((5, 5), np.uint8)) > 0) & (cv2.erode(m, np.ones((5, 5), np.uint8)) == 0) & (np.abs(Y - yb[None]) > 3); r[bord] = b[bord]; r = np.clip(r, 0, 255).astype(np.uint8)
cv2.fillPoly(r, [np.array([(444, 792), (454, 792), (453, 802), (443, 802)])], (214, 222, 226), cv2.LINE_AA); cv2.polylines(r, [np.round(np.array([(452.5, 785), (455.5, 793), (454.5, 803)]) * 8).astype(np.int32)], False, (14, 14, 18), 2, cv2.LINE_AA, 3)
P = np.stack([xs[447:506], yb[447:506]], 1); cv2.polylines(r, [np.round(P * 8).astype(np.int32)], False, (14, 14, 18), 2, cv2.LINE_AA, 3)
cv2.imwrite("brut/g42_ouv.png", r); q = "/tmp/claude-0/s/045238460676/scratchpad/q1.jpg"; f = lambda a: cv2.resize(a[740:840, 400:560], None, fx=6, fy=6, interpolation=3); cv2.imwrite(q, np.hstack([f(i), f(r)]))
