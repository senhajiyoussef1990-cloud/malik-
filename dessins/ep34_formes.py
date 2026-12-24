"""Petites formes de l'épisode 34 réutilisées ailleurs (sans charger l'épisode) : ligne de marche à suivre, masque arrondi."""
import functools, numpy as np
from PIL import Image, ImageDraw
import habillage as HB, accessoires as X
@functools.lru_cache(4)
def arrondi(l, h, r_):
    m = Image.new("L", (l * 2, h * 2), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 2 * l - 1, 2 * h - 1], r_ * 2, fill=255); return np.asarray(m.resize((l, h), Image.LANCZOS)).astype(np.float32) / 255
@functools.lru_cache(8)
def etape(n, txt, sorte):
    """ligne de la marche à suivre ; sorte : non (rouge) ou oui (vert)"""
    c = (206, 44, 40) if sorte == "non" else (46, 125, 80); l = 960; im, d, k = HB.toile(l + 20, 150); d.rounded_rectangle([10 * k, 10 * k, (l + 10) * k, 136 * k], 34 * k, fill=HB.CREME + (255,), outline=X.I, width=6 * k); d.ellipse([28 * k, 26 * k, 122 * k, 120 * k], fill=c + (255,), outline=X.I, width=5 * k); q = lambda *P: [(x * k, y * k) for x, y in P]
    if sorte == "non": d.line(q((56, 54), (94, 92)), fill=(255, 255, 255, 255), width=13 * k); d.line(q((94, 54), (56, 92)), fill=(255, 255, 255, 255), width=13 * k)
    else: d.line(q((52, 74), (69, 92), (99, 54)), fill=(255, 255, 255, 255), width=13 * k, joint="curve")
    w = HB.police(HB.OSW, 60 * k).getlength(txt) / k; d.text((152 * k, 71 * k), txt, font=HB.police(HB.OSW, int(60 * k * min(1., 795 / w))), fill=X.I, anchor="lm"); return HB.fini(im)
