"""Plan 9 de l'épisode 39 : nouvelle image de départ, sans le cercle de loupe dessiné par erreur sur le visage"""
import cv2, numpy as np, sys, os
from sans_montre_outils import courbe
i = cv2.cvtColor(cv2.imread(sys.argv[1]), cv2.COLOR_BGR2GRAY); K = 6; x, y, w, h = 230, 290, 200, 230; z = cv2.resize(i[y:y + h, x:x + w], None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC).astype(np.float32); p = lambda C: np.int32((np.float32(C) - (x, y) + .5) * K)
def trait(C, e, v, flou=3):
    global z; m = np.zeros(z.shape, np.uint8); cv2.polylines(m, [p(courbe(C))], False, 255, int(e * K), cv2.LINE_AA); m = cv2.GaussianBlur(m, (0, 0), flou).astype(np.float32) / 255; z = z * (1 - m) + v * m
P = 244
trait([(273.5, 404), (273, 425), (277, 452), (285, 473), (296, 487), (312, 495)], 9, P); trait([(306, 495), (325, 496), (343, 487), (358, 473), (371, 452), (381, 428), (386, 405), (386, 385), (380, 364), (370, 349)], 13, P); trait([(374, 354), (362, 343), (348, 336), (333, 335), (320, 337), (306, 346), (296, 358), (293.5, 366)], 13, P); trait([(322, 333), (300, 332), (283, 337)], 6, P)
trait([(340, 482), (352, 470), (362, 455)], 8, P)
trait([(269.5, 415), (270.5, 438), (277, 460), (287, 480), (301, 497)], 6.5, P); trait([(366, 440), (354, 465), (341, 480), (320, 494)], 9, P); trait([(297, 366), (312, 348), (333, 341), (352, 345), (365, 354)], 7, P); trait([(376, 362), (382, 380), (384, 396), (381, 412)], 9, P)
trait([(311, 300), (313.5, 314), (313, 327), (307, 341), (297, 350), (284, 352.5)], 3.2, 12, 2); trait([(284, 352.5), (288, 363), (288.5, 375), (283, 387), (274, 395)], 3.2, 12, 2); trait([(309, 325.5), (325, 324), (342, 321)], 2.4, 12, 2); trait([(268.5, 404), (268, 415), (263, 427)], 2.8, 12, 2)
q = i.copy(); q[y:y + h, x:x + w] = np.clip(cv2.resize(z, (w, h), interpolation=cv2.INTER_AREA), 0, 255).astype(np.uint8); g = cv2.resize(q, (768, 1396), interpolation=cv2.INTER_LANCZOS4)[26:1370]
if not os.path.exists("brut/g39_doute_loupe.png"): os.replace("brut/g39_doute.png", "brut/g39_doute_loupe.png")
cv2.imwrite("brut/g39_doute.png", cv2.cvtColor(g, cv2.COLOR_GRAY2BGR)); cv2.imwrite(sys.argv[2], np.hstack([cv2.resize(g, (629, 1100), interpolation=cv2.INTER_AREA), cv2.resize(q[290:560, 200:470], (1100, 1100), interpolation=cv2.INTER_CUBIC)]))
