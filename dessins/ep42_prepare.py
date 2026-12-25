"""Pièces de l'épisode 42 : la lanterne sans visage, la boîte sans ses pièces (elles sont animées à part)"""
import cv2, numpy as np
B = "/home/user/malik-/dessins/brut/"; L = lambda n: cv2.imread(f"{B}{n}.png")
def masque(f, P, s=.7): m = np.zeros(f, np.uint8); cv2.fillPoly(m, [np.round(np.array(P) * 16.).astype(np.int32)], 255, cv2.LINE_AA, 4); return cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), s)[..., None]
def lanterne():
    b = L("nb_decor_auberge").astype(float); a = masque(b.shape[:2], cv2.ellipse2Poly((734, 367), (29, 25), 0, 0, 360, 6)); b = b * (1 - a) + 244. * a
    a = masque(b.shape[:2], [(755, 345), (767, 349), (769, 360), (757, 364)]); b = b * (1 - a) + 244. * a; a = masque(b.shape[:2], [(706, 347), (714, 344), (716, 358), (706, 360)]); b = b * (1 - a) + 244. * a
    for k, c in ((1., 20), (.72, 252)):      # une flamme
        P = [(735 + k * x, 382 + k * y) for x, y in ((0, -30), (7, -17), (10, -7), (7, 3), (0, 7), (-7, 3), (-10, -7), (-6, -16))]; a = masque(b.shape[:2], P, .5); b = b * (1 - a) + c * a
    cv2.imwrite(B + "nb_decor_auberge.png", b.clip(0, 255).astype(np.uint8))
def boite(): b = L("nb_tirelire"); cv2.fillPoly(b, [np.int32([(290, 381), (390, 325), (511, 325), (511, 440), (290, 440)])], (255,) * 3); cv2.imwrite(B + "nb_tirelire.png", b)
if __name__ == "__main__": lanterne(); boite()
