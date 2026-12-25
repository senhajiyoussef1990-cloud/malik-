"""Pièces de l'épisode 41 tirées des dessins : la violoniste sans son bras d'archet, sa main avec l'archet, l'horloger assis sans sa caisse"""
import cv2, numpy as np
B = "/home/user/malik-/dessins/brut/"; L = lambda n: cv2.imread(f"{B}{n}.png"); N = (12, 12, 12)
def masque(f, P): m = np.zeros(f, np.uint8); cv2.fillPoly(m, [np.round(np.array(P) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m[..., None] / 255.
def peint(b, P, c): a = masque(b.shape[:2], P); return b * (1 - a) + np.array(c, float) * a
def trait(b, P, e, c=N): u = b.clip(0, 255).astype(np.uint8).copy(); cv2.polylines(u, [np.round(np.array(P) * 16).astype(np.int32)], False, c, e, cv2.LINE_AA, 4); return u.astype(float)
def violon():
    j, s, f = (L(n).astype(float) for n in ("nb_violonjoue", "nb_violonjoue_sansarchet", "nb_violonjoue_ferme"))
    a = masque(s.shape[:2], [(548, 448), (566, 412), (585, 398), (640, 398), (640, 560), (500, 560), (520, 500)]); b = s * (1 - a) + j * a        # poignet de la main du manche : dessin d'origine
    b = peint(b, [(0, 300), (299, 300), (299, 384), (309, 410), (352, 372), (345, 395), (334, 425), (330, 450), (336, 482), (344, 512), (350, 530), (300, 560), (0, 560)], (255,) * 3)
    b = peint(b, [(330, 300), (303, 335), (299, 350), (301, 378), (309, 408), (314, 440), (319, 468), (323, 482), (331, 492), (341, 499), (344, 499), (336, 470), (332, 445), (336, 424), (346, 396), (354, 374), (350, 350), (352, 330)], N)
    b = trait(b, [(354, 372), (345, 397), (335, 424), (331, 447), (336, 478), (344, 508), (347, 530)], 5)
    cv2.imwrite(B + "nb_violonfond.png", b.clip(0, 255).astype(np.uint8))
    y = cv2.GaussianBlur(masque(s.shape[:2], [(305, 190), (450, 180), (462, 240), (400, 246), (360, 240), (345, 250), (305, 246)]), (0, 0), 2.)[..., None]; cv2.imwrite(B + "nb_violonfond_ferme.png", (b * (1 - y) + f * y).clip(0, 255).astype(np.uint8))
    # la main et l'archet, d'une seule pièce
    M = masque(j.shape[:2], [(86, 350), (86, 373), (118, 375), (152, 374), (157, 390), (168, 405), (181, 412), (185, 424), (194, 432), (206, 425), (220, 405), (219, 397), (213, 390), (219, 375), (220, 362), (224, 362), (224, 343), (215, 343), (211, 328), (201, 323), (180, 319), (165, 318), (145, 321), (138, 334), (139, 348), (120, 348), (106, 352), (96, 357)])
    X = np.linspace(212, 646, 60); C = np.polyval(np.polyfit((212, 300, 400, 500, 600, 646), (350.5, 338, 313, 285, 254, 239), 2), X); D = np.polyval(np.polyfit((212, 300, 400, 500, 600, 646), (363, 353, 328, 300, 270, 255), 2), X)      # le bois et les crins, en courbe douce
    q = lambda Y, d: list(zip(X, Y + d)); h = 255 * (1 - M) + j * M; h = peint(h, q(C, 0) + q(D, 0)[::-1], (247,) * 3); h = trait(h, q(D, 0), 3); h = trait(h, q(D, -4.5), 1, (120,) * 3)
    h = trait(h, q(C, 0), 11); h = peint(h, [(X[-1] - 2, C[-1] - 6), (658, 234), (669, 243), (664, 252), (650, 257), (X[-1] - 4, D[-1])], N); h = trait(h, q(C, -1)[3:-3], 2, (84,) * 3)
    cv2.imwrite(B + "nb_violonmain.png", h.clip(0, 255).astype(np.uint8))
JAMBES = [(341, 655), (300, 684), (250, 704), (200, 732), (172, 752), (162, 780), (165, 820), (173, 880), (181, 960), (183, 1008), (192, 1016), (176, 1030), (147, 1045), (117, 1060), (108, 1080), (114, 1100), (150, 1107), (181, 1102), (207, 1090), (230, 1079), (238, 1084), (264, 1077), (282, 1068), (283, 1040), (281, 1003), (280, 960), (273, 900), (268, 840), (262, 816), (256, 808), (276, 804), (312, 794), (332, 786), (318, 797), (308, 820), (306, 850), (312, 900), (316, 980), (314, 1052), (322, 1062), (314, 1068), (296, 1084), (262, 1103), (247, 1118), (246, 1148), (278, 1163), (311, 1166), (338, 1160), (359, 1139), (374, 1125), (382, 1130), (405, 1119), (412, 1102), (410, 1065), (413, 1050), (412, 1000), (411, 900), (405, 850), (400, 844), (422, 834), (472, 818), (503, 806), (530, 785), (546, 757), (551, 725), (547, 690), (542, 664)]
def col(b, dy):
    """intérieur du col vide : ton de la peau à l'ombre, le cou de la tête se pose dessus"""
    m = masque(b.shape[:2], [(388, 345 + dy), (470, 345 + dy), (470, 372 + dy), (425, 398 + dy), (405, 398 + dy), (388, 380 + dy)])[..., 0] > .5; g = b.min(2); z = m & (g > 60) & (g < 175); z = cv2.morphologyEx(z.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); a = cv2.GaussianBlur(cv2.dilate(z, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), .8)[..., None]; return b * (1 - a) + 214. * a
def epaule(b, dy): D = [(524, 411 + dy), (535, 432 + dy), (539, 460 + dy), (537, 486 + dy), (529, 505 + dy)]; b = peint(b, D + [(513, 510 + dy), (503, 502 + dy), (499, 485 + dy), (500, 462 + dy), (509, 435 + dy)], (250,) * 3); return trait(b, D, 5)          # chemise sous le bras levé
def assis():
    P = JAMBES + [(545, 640), (832, 640), (832, 0), (0, 0), (0, 640), (341, 640)]
    for n in ("nb_horlogerassis", "nb_horlogerassis_corps"):
        b = L(n); m = (masque(b.shape[:2], P)[..., 0] > .5); g = b.min(2); clair = (g > 95).astype(np.uint8); z = np.zeros((b.shape[0], b.shape[1]), np.uint8); z[~m] = 1; z[:642] = 0          # ce qui est dehors entre jusqu'au trait noir, jamais au-delà
        for _ in range(9): z = np.where(m, z | (cv2.dilate(z, np.ones((3, 3), np.uint8)) & clair), z); z[:642] = 0
        z[(z < 1) & ~m] = 1; c_ = cv2.morphologyEx(1 - z, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))); z[642:] = 1 - c_[642:]          # restes de la caisse accrochés au pantalon
        a = cv2.GaussianBlur((z > 0).astype(np.float32), (0, 0), .7)[..., None]; r = b * (1 - a) + 255 * a
        if n.endswith("corps"):
            r = peint(r, [(376, 394), (361, 409), (355, 430), (344, 470), (342, 505), (318, 505), (318, 440), (340, 400)], (255,) * 3); r = trait(r, [(361, 408), (356, 428), (347, 466), (345, 500)], 5)
            r = peint(r, [(525, 408), (508, 428), (498, 452), (496, 480), (501, 503), (510, 511), (524, 509), (512, 494), (580, 494), (580, 400)], (255,) * 3); r = trait(r, [(524, 409), (508, 428), (498, 452), (495, 480), (501, 503), (511, 512), (526, 510)], 5)
            r = epaule(r, 0); r = col(r, 0)
        cv2.imwrite(B + n.replace("assis", "banc") + ".png", r.clip(0, 255).astype(np.uint8))
def corps():
    """restes de manches effacés sur les corps debout, sol gris effacé sous les chaussures"""
    b = L("nb_marieuse_corps").astype(float); b = peint(b, [(205, 510), (205, 410), (250, 384), (282, 387), (300, 385), (314, 391), (327, 410), (336, 440), (336, 470), (327, 487), (318, 490), (300, 500)], (255,) * 3); cv2.imwrite(B + "nb_marieuse_corps.png", b.clip(0, 255).astype(np.uint8))
    b = L("nb_horloger_corps").astype(float); b = peint(b, [(376, 402), (363, 412), (356, 440), (347, 472), (342, 503), (318, 503), (318, 420), (345, 402)], (255,) * 3); b = trait(b, [(363, 409), (357, 432), (348, 468), (344, 500)], 5)
    b = peint(b, [(525, 411), (508, 436), (499, 470), (501, 495), (510, 506), (523, 500), (533, 506), (560, 506), (560, 400)], (255,) * 3); b = trait(b, [(524, 411), (508, 434), (498, 465), (498, 490), (503, 505), (513, 512), (527, 506)], 5); b = epaule(b, 0); cv2.imwrite(B + "nb_horloger_corps.png", col(b, 0).clip(0, 255).astype(np.uint8))
    b = L("nb_horloger"); z = b[1105:]; z[z.min(2) > 140] = 255; cv2.imwrite(B + "nb_horloger.png", b)
if __name__ == "__main__": violon(); assis(); corps()
