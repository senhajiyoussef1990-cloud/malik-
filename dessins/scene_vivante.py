"""Anime une scène entière (décor et personnages dessinés ensemble). Chaque personnage reste UN dessin : la tête, les oreilles et l'avant-bras plient autour de leurs articulations, sans couture ;
le décor caché derrière un bord mobile est reconstruit, et la bouche et les paupières viennent de variantes du même dessin."""
import cv2, functools, math, os, numpy as np
from vivant import plie, poids, lis
from ep99_plus import rot
VERT = "Replace the whole background with one plain flat pure bright green color (#00FF00), no scenery, no furniture, no lamp, no curtain, no shadow. Keep the character exactly identical: same drawing, same position, same size, same framing, same line style, same colors, same light on the character, same hands and objects in the hands."
def detoure_vert(v):
    """alpha du personnage sur fond vert : distance au vert, bords doux"""
    f = v.astype(np.float32); g = f[..., 1] - np.maximum(f[..., 0], f[..., 2]); a = 1 - np.clip((g - 28) / 70, 0, 1); n, lab, st, _ = cv2.connectedComponentsWithStats((a > .5).astype(np.uint8)); k = 1 + int(np.argmax(st[1:, 4])); m = cv2.dilate((lab == k).astype(np.uint8), np.ones((5, 5))); return a * m
class Perso:
    """boite : (x, y, l, h) du personnage dans la scène ; tete : contour large de la tête, passant au milieu du cou ; cou : pivot ; membres : [(contour, pivot)] ; visage : (x, y, côté) ; bouche, yeux : zones"""
    def __init__(s, scene, q, boite, tete, cou, visage, bouche, yeux, oreilles=(), membres=(), doux=9):
        s.scene, s.q, s.boite, s.cou, s.visage, s.bouche, s.yeux, s.membres_ = scene, q, boite, cou, visage, bouche, yeux, membres; f = lis(scene).shape; s.Wt = poids(f, tete, doux); s.Wo = [(poids(f, P, 5), p) for P, p in oreilles]; s.Wm = [(poids(f, P, d), p) for P, p, d in membres]
    @functools.cached_property
    def alpha(s):
        x, y, l, h = s.boite; f = lis(s.scene).shape; a = np.zeros(f[:2], np.float32); a[y:y + h, x:x + l] = cv2.resize(detoure_vert(lis(f"{s.scene}_{s.q}_vert")), (l, h), interpolation=cv2.INTER_AREA); return a
    @functools.lru_cache(64)
    def dessin(s, bouche="base", yeux="base"):
        r = lis(s.scene).astype(np.float32); x, y, c = s.visage
        for e, zone in ((bouche, s.bouche), (yeux, s.yeux)):
            if e == "base": continue
            v = cv2.resize(lis(f"{s.scene}_{s.q}_{e}"), (c, c), interpolation=cv2.INTER_AREA).astype(np.float32); a = poids(r.shape, zone, 2.)[..., None]; p = r.copy(); p[y:y + c, x:x + c] = v; r = r * (1 - a) + p * a
        return np.dstack([r * s.alpha[..., None], s.alpha * 255])
    @functools.cached_property
    def mobile(s):
        """zone où le personnage peut bouger : derrière elle, le décor est reconstruit"""
        w = s.Wt.copy()
        for W, _ in s.Wo + s.Wm: w = np.maximum(w, W)
        return (w > .02) & (cv2.dilate(s.alpha, np.ones((7, 7))) > .02)
    def pose(s, bouche="base", yeux="base", tete=0., hoche=0., oreilles=(0., 0.), membres=()):
        T = np.array([[1, 0, 0], [0, 1, hoche], [0, 0, 1.]]) @ rot(s.cou, tete); return plie(s.dessin(bouche, yeux), [(s.Wt, T)] + [(W, T @ rot(p, o) @ np.linalg.inv(T)) for (W, p), o in zip(s.Wo, oreilles)] + [(W, rot(p, o)) for (W, p), o in zip(s.Wm, membres)])
class Scene:
    def __init__(s, nom, *persos): s.nom, s.persos = nom, persos
    @functools.cached_property
    def fond(s):
        b = lis(s.nom); m = np.zeros(b.shape[:2], np.uint8)
        for p in s.persos: m |= p.mobile.astype(np.uint8)
        return cv2.inpaint(b, m, 5, cv2.INPAINT_TELEA).astype(np.float32)
    def image(s, poses, z=1., cx=.5, cy=.5, L=1080, H=1920):
        """poses : un dictionnaire par personnage ; z, cx, cy : cadrage"""
        im = s.fond.copy()
        for p, o in zip(s.persos, poses): c = p.pose(**o); im = im * (1 - c[..., 3:] / 255) + c[..., :3]
        h, w = im.shape[:2]; k = max(L / w, H / h) * z; X, Y = np.clip(cx * w, L / 2 / k, w - L / 2 / k), np.clip(cy * h, H / 2 / k, h - H / 2 / k); g = cv2.warpAffine(im, np.float32([[k, 0, L / 2 - k * X], [0, k, H / 2 - k * Y]]), (L, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); return (g + .55 * (g - cv2.GaussianBlur(g, (0, 0), 1.6))).clip(0, 255)
