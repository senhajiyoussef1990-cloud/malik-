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
def trait(b, P, ton, ep): cv2.polylines(b, [np.round(np.array(P) * 16.).astype(np.int32)], False, (ton,) * 3, ep, cv2.LINE_AA, 4)
def peint(b, P, ton, s=.6): a = masque(b.shape[:2], P, s); b[:] = (b * (1 - a) + ton * a).clip(0, 255).astype(np.uint8)
def epaules():
    """les gilets sans moignon de manche : le bras animé se pose sur un bord de gilet net"""
    b = L("nb_aubergiste42_corps"); v = float(np.median(b[380:440, 345:360])); bord = [(271, 368), (267, 385), (264, 410), (262, 440), (261, 480), (262, 515), (265, 540), (268, 556)]
    peint(b, [(268, 368), (290, 366), (312, 380), (331, 420), (338, 460), (334, 495), (320, 514), (290, 522), (272, 545), (250, 542), (224, 512), (219, 470), (227, 430), (245, 395)], v); peint(b, [(200, 372), *bord[1:], (268, 562), (200, 562)], 253.); trait(b, bord, 6, 6)
    peint(b, [(514, 350), (516, 362), (523, 380), (531, 400), (539, 420), (547, 440), (553, 458), (575, 470), (575, 350)], 253.); cv2.imwrite(B + "nb_aubergiste42_corps.png", b)
    b = L("nb_client42_corps"); v = float(np.median(b[515:555, 484:494])); bord = [(546, 442), (551, 455), (553, 480), (553, 520), (551, 555), (548, 590)]
    peint(b, [(319, 428), (319, 440), (313, 450), (310, 470), (307, 500), (303, 530), (300, 552), (297, 564), (270, 564), (270, 428)], 253.)
    peint(b, [(540, 439), (520, 450), (506, 480), (498, 520), (502, 552), (512, 576), (528, 589), (546, 584), (558, 560), (572, 530), (576, 500), (570, 470), (552, 446)], v)
    for P in ([(508, 466), (551, 465)], [(499, 509), (552, 508)], [(503, 558), (550, 553)], [(521, 588), (522, 520), (524, 452)]): trait(b, P, 118, 2)
    peint(b, [(549, 436), *bord[1:], (549, 594), (610, 594), (610, 430)], 253.); trait(b, bord, 6, 6); cv2.imwrite(B + "nb_client42_corps.png", b)
    b = L("nb_client42_tete_base"); cv2.imwrite(B + "nb_client42_tete_base.png", cv2.cvtColor(cv2.cvtColor(b, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR))
if __name__ == "__main__": lanterne(); boite(); epaules()
