"""Mains découpées dans les dessins clés, pour les bras articulés : MAIN[nom] = (calque BGRA prémultiplié, ancre au poignet, direction dans le dessin)"""
import functools, os, numpy as np
from essai import cle, PIED
from dessin_anime import detoure
from dessin_vivant import polygone, calque
DECOUPE = {   # nom : (dessin, contour, ancre au poignet, direction en degrés, fond blanc ?)
 "m_grille": ("mouton_presente", [(60, 368), (232, 368), (234, 440), (268, 455), (262, 556), (264, 570), (268, 581), (268.5, 592), (265.5, 604), (257, 613), (244, 620), (225, 622), (200, 620), (180, 618), (60, 602)], (256, 598), 195, True),
 "m_doigt": ("mouton_tendu", [(692, 430), (682, 437), (675, 447), (673.5, 458), (676, 471), (682, 482), (692, 491), (705, 493.5), (716, 490), (721, 480), (728, 478), (800, 520), (800, 360), (760, 360)], (688, 464), 335, True),
 "m_ouverte": ("mouton_leve", [(655, 372), (664, 350), (690, 330), (800, 330), (800, 450), (716, 454), (706, 463), (692, 467.5), (676, 462), (663, 451), (656, 436), (650, 420)], (681, 454), 304, True),
 "r_doigt": ("renard_doigt", [(655, 405), (700, 330), (760, 330), (760, 440), (686, 458), (678, 466), (669, 456), (662, 443), (658, 427)], (669, 446), 326, True),
 "r_paume": ("renard_paume", [(668, 479), (690, 428), (790, 428), (790, 548), (700, 545), (673, 528.5), (662, 521), (658.5, 508), (660, 494)], (664, 505), 0, True),
 "r_repos": ("renard_doigt", [(246, 688), (262, 690.5), (290, 683), (296, 692), (312, 720), (312, 782), (235, 782), (240, 720)], (269, 690), 90, True)}

FICHIERS = {"m_montre": ("main_mouton_montre", (131, 71), 182),
            "m_dos": ("main_mouton_dos", (249 * .38, 50 * .38), 90)}           # main droite au repos vue de dos : en miroir sur le bras gauche
# main gauche vue de dos, index vers la gauche (découpée dans mouton_presente) : jamais en miroir sur le bras gauche
@functools.lru_cache(None)
def main(nom):
    if nom in FICHIERS:
        import cv2; f, an, di = FICHIERS[nom]; b = cv2.imread(f"{os.path.dirname(os.path.abspath(__file__))}/zones/{f}.png", cv2.IMREAD_UNCHANGED).astype(np.float32); b[..., :3] *= b[..., 3:] / 255; return b, an, di
    d, pol, an, di, blanc = DECOUPE[nom]; b = cle(d); m = polygone(b.shape, [(round(x * 8) / 8, round(y * 8) / 8) for x, y in pol])
    c = detoure(b, PIED[d.split("_")[0]][1], None) if blanc else np.dstack([b, np.full(b.shape[:2], 255, np.uint8)]).astype(np.float32)
    if nom == "r_repos": c = c * np.clip((225 - b.min(2).astype(np.float32)) / 60, 0, 1)[..., None]      # le papier blanc entre le pouce et les doigts devient transparent
    return calque(c, m, .6), an, di

@functools.lru_cache(None)
def tissu_renard():
    """échantillon de tissu sans pli, raccordé par symétrie"""
    import cv2
    b = cle("renard_doigt").astype(np.float32); A = cv2.getRotationMatrix2D((281, 478), 11, 1); t = cv2.warpAffine(b, A, (832, 1216), flags=cv2.INTER_CUBIC)[446:510, 269:293]
    t = t - cv2.GaussianBlur(t, (0, 0), 9) + t.mean((0, 1)); h = np.hstack([t, t[:, ::-1]]); return np.vstack([h, h[::-1]])
