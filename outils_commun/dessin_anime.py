"""Moteur « vrai dessin animé », image par image : AUCUNE déformation des personnages (demande de l'utilisateur).
Un mouvement = une suite de dessins différents (clé, intermédiaire, clé) tenus 2 ou 3 images ; pieds et corps fixes ;
seuls la bouche, les yeux ou un bras changent, collés sur le même dessin de base pour que le reste ne bouge pas.
- detoure() : enlève le fond blanc   - recale() / colle() : pose une bouche ou des yeux redessinés sur le dessin de base
- Pose : un dessin + ses variantes   - rendre() : pose le dessin tel quel (position et taille, rien d'autre)"""
import cv2, numpy as np, math
from scipy import ndimage as ndi

W, H = 1080, 1350
def taille(h):
    """hauteur de l'image (1350 = 4:5, 1920 = plein écran vertical)"""
    global H; H = h

def detoure(img, trous=(), sol=None, tol=22, vides=True):
    """img BGR uint8 -> BGRA float prémultiplié. trous = points (x, y) à vider aussi ; sol = y sous lequel le gris clair (ombre) part avec le fond."""
    a = img.astype(np.int16); clair = a.min(2) >= 255 - tol

    if sol is not None:
        m = (a.max(2) - a.min(2) < 34) & (a.min(2) > 135); m[:sol] = False; clair |= m; large = m
    clair &= (a.max(2) - a.min(2) < 16) | (large if sol is not None else False)
    lab, n = ndi.label(clair); bord = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    for x, y in trous:
        if lab[y, x]: bord.add(lab[y, x])
    if vides: t = ndi.sum(clair, lab, range(1, n + 1)); bord |= {i + 1 for i in np.where(t > 2500)[0]}   # grands vides blancs enfermés (bras sur la hanche, jambes)
    fond = np.isin(lab, list(bord))
    fond |= ndi.binary_dilation(fond) & (a.min(2) > 205) & (a.max(2) - a.min(2) < 24)   # premier rang presque blanc
    alpha = np.where(fond, 0., 1.)
    bande = ndi.binary_dilation(fond, iterations=2) & ~fond            # bord : mélange trait noir / fond blanc
    lum = img.astype(np.float32).mean(2) / 255.
    alpha[bande] = np.clip((.97 - lum[bande]) * 1.12, 0, 1)
    f = img.astype(np.float32); al = alpha[..., None]
    f = np.where(bande[..., None], np.clip((f - 255. * (1 - al)), 0, 255 * al), f * al)
    lab, n = ndi.label(alpha > .3)                                      # miettes isolées
    if n > 1:
        t = ndi.sum(np.ones_like(lab), lab, range(1, n + 1)); petit = np.isin(lab, 1 + np.where(t < 60)[0]); f[petit] = 0; alpha[petit] = 0
    return np.dstack([f, alpha * 255]).astype(np.float32)

def recale(base, var, zone):
    """Aligne la variante sur le dessin de base (hors zone modifiée), puis renvoie la variante décalée."""
    g = lambda i: cv2.cvtColor(i, cv2.COLOR_BGR2GRAY)
    m = np.full(base.shape[:2], 255, np.uint8); x0, y0, x1, y1 = zone; m[y0:y1, x0:x1] = 0
    M = np.eye(2, 3, dtype=np.float32)
    try: _, M = cv2.findTransformECC(g(base), g(var), M, cv2.MOTION_AFFINE, (3, 80, 1e-5), m, 5)
    except cv2.error: pass
    return cv2.warpAffine(var, M, base.shape[1::-1], flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)

def colle(base, var, zone, flou=9):
    """Remplace une zone ovale du dessin par celle de la variante, bord fondu."""
    x0, y0, x1, y1 = zone; m = np.zeros(base.shape[:2], np.float32)
    cv2.ellipse(m, ((x0 + x1) // 2, (y0 + y1) // 2), ((x1 - x0) // 2, (y1 - y0) // 2), 0, 0, 360, 1., -1); m = cv2.GaussianBlur(m, (0, 0), flou / 2)[..., None]
    return (base * (1 - m) + var * m).astype(np.uint8)

class Pose:
    def __init__(s, img, pied, trous=(), sol=None):
        s.brut = img; s.trous, s.sol = trous, sol; s.pied = pied
        s.vues = {"base": detoure(img, trous, sol)}
    def ajoute(s, nom, img): s.vues[nom] = detoure(img, s.trous, s.sol)

smooth = lambda x: x * x * (3 - 2 * x)
borne = lambda x, a=0., b=1.: max(a, min(b, x))

def rendre(img, pose, vue="base", x=540, y=1250, k=1., miroir=False):
    """img : float32 BGR (modifiée). (x, y) = pieds du personnage, k = taille. Le dessin n'est jamais étiré ni plié."""
    src = pose.vues.get(vue, pose.vues["base"]); px, py = pose.pied; m = -1 if miroir else 1
    r = cv2.warpAffine(src, np.float32([[m * k, 0, x - m * k * px], [0, k, y - k * py]]), (W, H), flags=cv2.INTER_CUBIC if k >= 1 else cv2.INTER_AREA)
    r = np.clip(r, 0, 255); img *= 1 - r[..., 3:] / 255.; img += r[..., :3]; return img

def ombre(img, x, y, l, f=.28):
    if y - l * .3 >= H - 2: return img                                  # pieds hors cadre
    m = np.zeros((H, W), np.float32); cv2.ellipse(m, (int(x), int(y)), (max(2, int(l)), max(2, int(l * .13))), 0, 0, 360, f, -1, cv2.LINE_AA)
    y0, y1 = max(0, int(y - l * .3)), min(H, int(y + l * .3)); m[y0:y1] = cv2.GaussianBlur(m[y0:y1], (0, 0), 5)
    img[y0:y1] *= (1 - m[y0:y1, :, None]); return img

def trait(img, pts, l, col=(24, 22, 30)):
    cv2.polylines(img, [np.round(np.array(pts) * 8).astype(np.int32)], False, tuple(float(c) for c in col), int(l), cv2.LINE_AA, 3)

def accorde(base, var, seuil=30):
    """Ramène les couleurs de la variante sur celles de la base (mesurées là où le dessin n'a pas changé)."""
    b, v = base.astype(np.float32), var.astype(np.float32); m = (np.abs(b - v).max(2) < seuil) & (b.min(2) < 235)
    for c in range(3):
        p = np.polyfit(v[..., c][m], b[..., c][m], 1); v[..., c] = v[..., c] * p[0] + p[1]
    v[var.min(2) > 246] = 255; return np.clip(v, 0, 255).astype(np.uint8)

def change(base, var, zone=None, seuil=16, marge=4, flou=2.2):
    """Ne garde de la variante QUE ce qui a vraiment changé (dans la zone) : tout le reste reste le dessin de base, au pixel près."""
    v = accorde(base, var); d = cv2.GaussianBlur(np.abs(base.astype(np.float32) - v).max(2), (0, 0), 1.2) > seuil
    if zone: z = np.zeros_like(d); x0, y0, x1, y1 = zone; z[y0:y1, x0:x1] = True; d &= z
    d = ndi.binary_opening(d); lab, n = ndi.label(ndi.binary_dilation(d, iterations=marge))
    if n:
        t = ndi.sum(d, lab, range(1, n + 1)); d = np.isin(lab, 1 + np.where(t > 60)[0])
    m = cv2.GaussianBlur(ndi.binary_fill_holes(d).astype(np.float32), (0, 0), flou)[..., None]
    return (base * (1 - m) + v * m).astype(np.uint8)
