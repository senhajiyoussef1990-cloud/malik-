"""Épisode 42 : ardoise de l'auberge (une, deux, trois pièces à la craie), zéro propre, écran du terminal (10 %, 15 %, 20 %)."""
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
S = "/tmp/claude-0/s/045238460676/scratchpad/"; R = np.random.default_rng(3); Q = 6
def craie(taille, trace):
    """dessin blanc sur noir à la craie : bord irrégulier et grain"""
    w, h = taille; a = np.zeros((h * Q, w * Q), np.uint8); trace(a); a = cv2.resize(a, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; g = cv2.GaussianBlur(R.normal(0, 1, (h, w)).astype(np.float32), (0, 0), .8); g /= g.std(); return np.clip(a * np.clip(.86 + .16 * g, 0, 1), 0, 1)
def piece(a, x, y, r):
    P = [(x + (r + .5 * np.sin(3 * t + x)) * np.cos(t), y + (r + .4 * np.cos(2 * t + y)) * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 60)]; cv2.polylines(a, [np.round(np.array(P) * Q).astype(np.int32)], True, 235, int(1.9 * Q), cv2.LINE_AA)
    cv2.ellipse(a, (int(x * Q), int(y * Q)), (int((r - 4.2) * Q), int((r - 4.2) * Q)), 0, 200, 330, 200, int(1.1 * Q), cv2.LINE_AA); cv2.line(a, (int(x * Q), int((y - 3.6) * Q)), (int(x * Q), int((y + 3.6) * Q)), 215, int(1.6 * Q), cv2.LINE_AA)
def pose(i, quad, m, c=(236, 236, 236)):
    h, w = m.shape; H = cv2.getPerspectiveTransform(np.float32([(0, 0), (w, 0), (w, h), (0, h)]), np.float32(quad)); k = cv2.warpPerspective(m, H, (i.shape[1], i.shape[0]), flags=cv2.INTER_AREA)[..., None]; return i * (1 - k) + np.float32(c) * k
def ardoise():
    i = cv2.imread(S + "g42_ardoise_origine.png").astype(np.float32); x0, y0, x1, y1 = 352, 594, 462, 722; z = i[y0:y1, x0:x1]; g = z.mean(2); fond = cv2.GaussianBlur(cv2.medianBlur(np.clip(z, 0, 255).astype(np.uint8), 5), (0, 0), 1); m = cv2.dilate((g > 78).astype(np.uint8), np.ones((9, 9), np.uint8)); n = cv2.inpaint(np.clip(z, 0, 255).astype(np.uint8), m, 5, cv2.INPAINT_TELEA).astype(np.float32); n = np.where(m[..., None] > 0, cv2.GaussianBlur(n, (0, 0), 4) + R.normal(0, 2, g.shape)[..., None], z); i[y0:y1, x0:x1] = n
    def t(a):
        for k, y in ((1, 24), (2, 69), (3, 114)):
            for q in range(k): piece(a, 60 + (q - (k - 1) / 2) * 34, y, 14)
    i = pose(i, [(352, 592), (466, 586), (468, 742), (354, 746)], craie((120, 150), t)); return i
def zero():
    i = cv2.imread(S + "g42_zero_origine.png"); x0, y0, x1, y1 = 304, 720, 352, 800; z = i[y0:y1, x0:x1]; g = z.mean(2); b = np.median(g); m = cv2.dilate((g > b + 14).astype(np.uint8), np.ones((5, 5), np.uint8)); i[y0:y1, x0:x1] = cv2.inpaint(z, m, 4, cv2.INPAINT_TELEA); return i
def terminal():
    """écran : trois boutons au-dessus de l'aubergiste, et une, deux, trois pièces sur sa petite ardoise"""
    i = cv2.imread(S + "g42_terminal_origine.png"); d = Image.fromarray(i[..., ::-1]).resize((i.shape[1] * 4, i.shape[0] * 4), Image.LANCZOS); g = ImageDraw.Draw(d); p = ImageFont.truetype("../neuf99/fonts/oswald-latin-700-normal.ttf", 30 * 4)
    for k, t in enumerate(("10 %", "15 %", "20 %")):
        x, y, w, h = 225 + k * 108, 424, 98, 44; g.rounded_rectangle([x * 4, y * 4, (x + w) * 4, (y + h) * 4], 11 * 4, fill=(58, 58, 58), outline=(16, 16, 16), width=10); g.text(((x + w / 2) * 4, (y + h / 2) * 4), t, font=p, fill=(248, 248, 248), anchor="mm")
    g.rectangle([386 * 4, 634 * 4, 406 * 4, 662 * 4], fill=tuple(int(v) for v in np.median(i[630:636, 370:385].reshape(-1, 3), 0)[::-1]))
    for k, y in ((1, 640), (2, 653), (3, 666)):
        for q in range(k): x = 396 + (q - (k - 1) / 2) * 13; g.ellipse([(x - 4) * 4, (y - 4) * 4, (x + 4) * 4, (y + 4) * 4], fill=(236, 236, 236))
    return np.asarray(d.resize((i.shape[1], i.shape[0]), Image.LANCZOS))[..., ::-1]
if __name__ == "__main__":
    e = terminal(); cv2.imwrite("brut/g42_terminal.png", e)
    a, z = ardoise(), zero(); cv2.imwrite("brut/g42_ardoise.png", np.clip(a, 0, 255).astype(np.uint8)); cv2.imwrite("brut/g42_zero.png", z); f = lambda i, x0, y0, x1, y1, s: cv2.resize(np.clip(i, 0, 255).astype(np.uint8)[y0:y1, x0:x1], None, fx=s, fy=s, interpolation=3)
    cv2.imwrite(S + "q1.jpg", np.hstack([f(a, 300, 540, 540, 800, 3), cv2.resize(f(e, 190, 390, 580, 890, 1.56), (608, 780))]))
    # mouton : le décor continue un peu à droite, pour que la main ne touche pas le bord ; petite boîte : le bout de main blanc derrière la pièce disparaît
    m = cv2.imread(S + "g42_mou2_origine.png"); d = np.repeat(np.median(m[:, -4:], 1, keepdims=True), 80, 1) + cv2.GaussianBlur(R.normal(0, 3, (m.shape[0], 80, 1)), (0, 0), .7).reshape(m.shape[0], 80, 1); m = np.clip(np.concatenate([m.astype(np.float32), d], 1), 0, 255).astype(np.uint8); cv2.imwrite("brut/g42_mou2.png", m)
    b = cv2.imread(S + "g42_boite2_origine.png"); o = b.astype(np.float32); P = lambda L: [np.round((np.float32(L) / 8 + (350, 600)) * 16).astype(np.int32)]
    def zone(L): k = np.zeros(b.shape[:2], np.uint8); cv2.fillPoly(k, P(L), 255, cv2.LINE_AA, 4); return k.astype(np.float32)[..., None] / 255
    tein = lambda x, y: np.median(b[600 + y // 8 - 3:604 + y // 8, 350 + x // 8 - 4:355 + x // 8].reshape(-1, 3), 0)
    for L, c in (([(163, 335), (240, 225), (365, 225), (365, 434), (78, 448)], tein(270, 200)), ([(365, 200), (612, 200), (612, 372), (365, 372)], tein(480, 150)), ([(365, 372), (742, 362), (742, 452), (590, 458), (365, 436)], tein(850, 420))): k = zone(L); o = o * (1 - k) + (c + R.normal(0, 4, b.shape[:2])[..., None]) * k
    for p, q in (((356, 195), (356, 436)), ((365, 374), (745, 366))): cv2.polylines(o, P([p, q]), False, (12, 12, 12), 2, cv2.LINE_AA, 4)
    k = np.zeros(b.shape[:2], np.uint8)
    for x, w, h in ((455, 78, 134), (512, 82, 142)): cv2.ellipse(k, tuple(P([(x, 400)])[0][0].tolist()), (int(w * 2), int(h * 2)), 0, 0, 360, 255, -1, cv2.LINE_AA, 4)
    k = k.astype(np.float32)[..., None] / 255; o = o * (1 - k) + b * k; o = np.clip(o, 0, 255).astype(np.uint8); cv2.imwrite("brut/g42_boite2.png", o); cv2.imwrite(S + "q1.jpg", np.hstack([cv2.resize(o[560:720, 330:490], (960, 960), interpolation=3), cv2.resize(m[200:920, 128:848], (960, 960))]))
