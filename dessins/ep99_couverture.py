"""Couverture et story de l'épisode 15 en dessin animé."""
import sys; sys.argv = sys.argv[:1]
from ep99 import *
from PIL import Image, ImageDraw, ImageFont, ImageFilter
def scene():
    im, m = cadre(1.12, 556, 1000); im = im.astype(np.float32); z = 1.12; t = 0.
    acteur(im, m, z, "renard", 292, YR, KR, t, (L0, "r_repos"), (R0, "r_repos"), "base", "camera", 0, 3)
    acteur(im, m, z, "mouton", 772, YM, .84, t, ((217, 112, 248, 126, 194), "m_grille"), ((18, 108, 292, 90, 304), "m_ouverte"), "a", "choc", 0, -3, 6, 6); return im
def couverture():
    im = scene(); g = np.linspace(0, 1, H)[:, None, None]; im *= 1 - .55 * np.clip((.30 - g) / .30, 0, 1); HB.tourne(im, HB.etiquette("9,99 €", 215)[0], 540, 262, 1, -4); HB.tourne(im, HB.texte("= 10 € ?", 235, HB.JAUNE, 18), 540, 1475, 1, -3)
    c = HB.carte(420, 92, (("ÉPISODE 15", 62, (255, 255, 255), 45),), HB.ROUGE); HB.tourne(im, c, 540, 1690, 1); return im
def story(couv):
    s = Image.fromarray(couv[..., ::-1]); f = Image.blend(s.resize((1296, 2304)).crop((108, 192, 1188, 2112)).filter(ImageFilter.GaussianBlur(30)), Image.new("RGB", (W, H), (10, 8, 6)), .5); im = np.array(f)[..., ::-1].astype(np.float32)
    HB.tourne(im, HB.carte(420, 92, (("ÉPISODE 15", 62, (255, 255, 255), 45),), HB.ROUGE), 540, 185, 1); HB.tourne(im, HB.texte("LE PRIX EN 99", 132, (255, 255, 255), 10), 540, 325, 1)
    v = couv[60:1640, :]; v = cv2.copyMakeBorder(cv2.resize(v, (720, int(1580 * 720 / 1080)), interpolation=cv2.INTER_AREA), 14, 14, 14, 14, cv2.BORDER_CONSTANT, value=(255, 255, 255)); c = np.dstack([v.astype(np.float32), np.full(v.shape[:2], 255., np.float32)]); HB.tourne(im, c, 540, 1005, 1, 2.5)
    HB.tourne(im, HB.carte(800, 118, (("NOUVEL ÉPISODE  ·  LIEN EN BIO", 54, HB.ENCRE, 58),), (255, 255, 255), 0, 58), 540, 1690, 1); return im
if __name__ == "__main__":
    S = f"{ICI}/sortie/EP15_Le_prix_en_99"; c = couverture().clip(0, 255).astype(np.uint8); cv2.imwrite(S + "_couverture.png", c); cv2.imwrite(S + "_story.png", story(c).clip(0, 255).astype(np.uint8))
