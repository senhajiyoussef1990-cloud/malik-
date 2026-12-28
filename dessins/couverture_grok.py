"""Couverture et story d'un épisode animé par Grok, à partir d'une image de la vidéo.
usage : /root/venvs/img/bin/python couverture_grok.py <épisode> <dossier de sortie/nom>"""
import sys; A2 = sys.argv[1:]; sys.argv = sys.argv[:1]
import cv2, numpy as np
from moteur import HB, W, H
from ep99_couverture import Image, ImageFilter
from assemble_clips_outils import agrandi
# épisode : (plan, image, zoom, centre x, centre y, titre jaune, taille, titre de la story, taille)
COUV = {34: (1, 80, 1.14, 590, 1010, "SEULEMENT 1,99 € ?", 122, "LE COLIS BLOQUÉ", 118),
        35: (1, 30, 1.0, 540, 960, "L’IA TE FLATTE ?", 138, "TOUJOURS D’ACCORD ?", 98),
        36: (1, 40, 1.0, 540, 960, "LIVRAISON OFFERTE ?", 118, "12 € DE CHAUSSETTES", 96),
        37: (1, 114, 1.0, 540, 960, "ABONNÉ POUR UN AN ?", 104, "LA SALLE DE JANVIER", 98),
        38: (1, 58, 1.0, 540, 960, "ALLÔ, C’EST TA BANQUE ?", 94, "LE FAUX CONSEILLER", 100),
        39: (1, 98, 1.14, 590, 1010, "C’EST QUI, « MOI » ?", 122, "MON NOUVEAU NUMÉRO", 102),
        40: (1, 204, 1.0, 540, 960, "42 SUR 100 ?", 150, "LA NOTE DE TON SOMMEIL", 88),
        41: (1, 170, 1.0, 540, 960, "300 PROFILS… ET TOI ?", 110, "L’APPLI DE RENCONTRE", 94),
        42: (1, 91, 1.0, 540, 960, "OÙ EST LE ZÉRO ?", 134, "LE POURBOIRE SUR L’ÉCRAN", 84),
        43: (1, 40, 1.0, 540, 960, "TOUJOURS GAGNANT ?", 106, "LA ROUE QUI FAIT GAGNER", 86)}
BULLE = {37: ("SALLE DE SPORT", "Offre de janvier !", "Engagement : 12 mois"), 38: ("APPEL ENTRANT", "Ici votre banque. Vite !", "Donnez-moi le code."),
         40: ("MA MONTRE", "Sommeil : 42 sur 100", "Tu as très mal dormi."), 41: ("NOUVEAU PROFIL", "Encore 300 personnes", "à découvrir près de toi !"), 42: ("TERMINAL DE PAIEMENT", "Un petit pourboire ?", "10 %, 15 % ou 20 %"), 43: ("FÉLICITATIONS !", "Tu as gagné - 20 % !", "Ton cadeau expire dans 10 min"), 36: ("TON PANIER", "Plus que 12 € d’achat", "pour la livraison offerte !"), 35: ("MON INTELLIGENCE ARTIFICIELLE", "Quelle excellente question !", "C’est toi qui as raison."), 39: ("NUMÉRO INCONNU", "Coucou ! Mon téléphone est cassé.", "Voici mon nouveau numéro"), 34: ("NOUVEAU MESSAGE", "Votre colis est bloqué.", "Payez 1,99 € pour le recevoir.")}
def bulle(im, ep):
    i, d, k = HB.toile(1000, 310); d.rounded_rectangle([10 * k, 10 * k, 990 * k, 300 * k], 46 * k, fill=(250, 250, 250, 255), outline=HB.ENCRE + (255,), width=6 * k)
    from PIL import ImageFont
    for y, s, c, f, t in ((58, BULLE[ep][0], (110, 110, 110), HB.INT, 44), (138, BULLE[ep][1], HB.ENCRE, HB.OSW, 62), (220, BULLE[ep][2], HB.ENCRE, HB.OSW, 62)): d.text((56 * k, y * k), s, font=HB.F(f, t * k) if hasattr(HB, "F") else ImageFont.truetype(f, int(t * k)), fill=c + (255,), anchor="lm")
    HB.tourne(im, HB.fini(i), 540, 235, 1.0, -2)
def rouge(ep): return HB.carte(420, 92, ((f"ÉPISODE {ep}", 62, (255, 255, 255), 45),), HB.ROUGE)
def couverture(ep):
    p, n, z, x, y, t, s, *_ = COUV[ep]; import os; f = f"grok/{ep}_plan_{p:02d}_corrige.mp4"; c = cv2.VideoCapture(f if os.path.exists(f) else f"../Grok/episode_{ep}/videos/plan_{p:02d}.mp4"); c.set(1, n); i = agrandi(c.read()[1])
    x = min(max(x, W / 2 / z), W - W / 2 / z); y = min(max(y, H / 2 / z), H - H / 2 / z); im = cv2.warpAffine(i, np.float32([[z, 0, W / 2 - z * x], [0, z, H / 2 - z * y]]), (W, H), flags=cv2.INTER_CUBIC).astype(np.float32); im *= 1.08; g = np.linspace(0, 1, H)[:, None, None]; im *= 1 - .5 * np.clip((.30 - g) / .30, 0, 1)
    ep in BULLE and bulle(im, ep); HB.tourne(im, HB.texte(t, s, HB.JAUNE, 16), 540, 1490, 1, -3); HB.tourne(im, rouge(ep), 540, 1700, 1); return im.clip(0, 255)
def story(ep, couv):
    s = Image.fromarray(couv[..., ::-1]); f = Image.blend(s.resize((1296, 2304)).crop((108, 192, 1188, 2112)).filter(ImageFilter.GaussianBlur(30)), Image.new("RGB", (W, H), (10, 8, 6)), .5); im = np.array(f)[..., ::-1].astype(np.float32)
    HB.tourne(im, rouge(ep), 540, 185, 1); HB.tourne(im, HB.texte(COUV[ep][7], COUV[ep][8], (255, 255, 255), 10), 540, 325, 1); v = couv[20:1600]
    v = cv2.copyMakeBorder(cv2.resize(v, (720, int(v.shape[0] * 720 / 1080)), interpolation=cv2.INTER_AREA), 14, 14, 14, 14, cv2.BORDER_CONSTANT, value=(255, 255, 255)); c = np.dstack([v.astype(np.float32), np.full(v.shape[:2], 255., np.float32)]); HB.tourne(im, c, 540, 1005, 1, 2.5)
    HB.tourne(im, HB.carte(800, 118, (("NOUVEL ÉPISODE  ·  LIEN EN BIO", 54, HB.ENCRE, 58),), (255, 255, 255), 0, 58), 540, 1690, 1); return im.clip(0, 255)
if __name__ == "__main__": ep = int(A2[0]); c = couverture(ep).astype(np.uint8); cv2.imwrite(A2[1] + "_couverture.png", c); cv2.imwrite(A2[1] + "_story.png", story(ep, c).astype(np.uint8))
