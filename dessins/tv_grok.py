"""Entrée et sortie de la télé sans coupure : la caméra avance dans l'écran allumé du plan « la télé s'allume », où la fable joue déjà"""
import cv2, numpy as np
E_ = max(1080 / 704, 1920 / 1280); V_ = (1280 * E_ - 1920) / 2; C0 = np.float32([540, 960])
ECR = np.float32([258 * E_, 598 * E_ - V_, 437 * E_, 772 * E_ - V_]); CIB = np.float32([379 * E_, 685 * E_ - V_]); ZF = 8.0; T0, T1 = 2.25, 3.45      # bords de l'écran, point visé (à droite de la main), zoom final, partie immobile du plan
def ecran(piece):
    """forme exacte de l'écran, d'après une image où il est bien allumé : la zone claire qui touche le point visé, trou de la main rebouché"""
    z = (piece.astype(np.float32).min(2) > 150).astype(np.uint8); z[:, :int(ECR[0]) - 8] = 0; z[:, int(ECR[2]) + 8:] = 0; z[:int(ECR[1]) - 10] = 0; z[int(ECR[3]) + 10:] = 0; z = cv2.erode(z, np.ones((3, 3), np.uint8)); n, l = cv2.connectedComponents(z); c = (l == l[int(CIB[1]), int(CIB[0])]).astype(np.uint8)
    h = cv2.convexHull(np.vstack([q for q in cv2.findContours(c, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]])); m = np.zeros(z.shape, np.uint8); cv2.fillConvexPoly(m, h, 255, cv2.LINE_AA); return cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3), np.uint8)), (0, 0), .8).astype(np.float32) / 255
def allume(piece, forme):
    """partie visible de l'écran : sa forme, moins la main et la télécommande qui passent devant"""
    z = cv2.erode(cv2.GaussianBlur(piece, (0, 0), .8).astype(np.float32).min(2), np.ones((3, 3), np.uint8)); return forme * np.clip((z - 95) / 50, 0, 1)
def trajet(k): k = float(np.clip(k, 0, 1)); s = k * k * (3 - 2 * k); return ZF ** s, s
def image(piece, m, fable, k, fondu=1.):
    """k = 0 : toute la pièce ; k = 1 : la fable plein cadre"""
    z, s = trajet(k)
    if k >= 1: return fable.astype(np.float32)
    c = C0 + (CIB - C0) * (1 - 1 / z) / (1 - 1 / ZF); M = np.float32([[z, 0, C0[0] - c[0] * z], [0, z, C0[1] - c[1] * z]]); f = cv2.INTER_CUBIC; o = cv2.warpAffine(piece, M, (1080, 1920), flags=f, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); a = cv2.warpAffine(m, M, (1080, 1920), flags=cv2.INTER_LINEAR)
    p = (CIB - c) * z + C0; b = (ECR.reshape(2, 2) - c) * z + C0; L = 2 * max(min(p[0] - b[0, 0], p[0]), min(b[1, 0] - p[0], 1080 - p[0])); H = 2 * max(min(p[1] - b[0, 1], p[1]), min(b[1, 1] - p[1], 1920 - p[1])); e = max(L / 1080, H / 1920) * 1.004
    g = cv2.warpAffine(cv2.GaussianBlur(fable, (0, 0), max(.01, .42 / e)) if e < .8 else fable, np.float32([[e, 0, p[0] - 540 * e], [0, e, p[1] - 960 * e]]), (1080, 1920), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    g = g * (1 - (1 - s) * np.float32([.02, .06, .14])) + (1 - s) * 10; a = np.clip(a * fondu, 0, 1); a = np.maximum(a, np.clip((s - .86) / .12, 0, 1))[..., None]; return o * (1 - a) + g * a
