"""Écrans du téléphone que tient le mouton, un par épisode → zones/main_mouton_tel_<nom>.png et …_inv.png (texte à l'endroit quand le mouton est retourné).
usage : python telephones.py [nom …]"""
import sys, cv2, numpy as np, os
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f"{ICI}/../outils_commun")
import habillage as HB
K = .46; L_, H_ = 167, 272; I = HB.ENCRE + (255,)
def bulle(d, k, x0, y0, x1, y1, col, trait=3): d.rounded_rectangle([x0 * k, y0 * k, x1 * k, y1 * k], 13 * k, fill=col + (255,), outline=I, width=int(trait * k))
def ecran_raison(d, k):
    """conversation avec une IA qui flatte"""
    f = lambda s: HB.police(HB.OSW, int(s * k)); d.rectangle([0, 0, L_ * k, H_ * k], fill=(236, 240, 252, 255)); d.ellipse([56 * k, 14 * k, 111 * k, 69 * k], fill=(120, 92, 214, 255), outline=I, width=3 * k); d.ellipse([70 * k, 32 * k, 78 * k, 42 * k], fill=(255,) * 4); d.ellipse([89 * k, 32 * k, 97 * k, 42 * k], fill=(255,) * 4); d.arc([69 * k, 36 * k, 98 * k, 59 * k], 20, 160, fill=(255,) * 4, width=4 * k)
    bulle(d, k, 12, 86, 155, 178, (255, 255, 255)); d.text((83.5 * k, 113 * k), "TU AS", font=f(35), fill=I, anchor="mm"); d.text((83.5 * k, 151 * k), "RAISON !", font=f(35), fill=(28, 128, 60, 255), anchor="mm"); bulle(d, k, 44, 196, 155, 248, (120, 92, 214)); d.text((99.5 * k, 221 * k), "Merci !", font=f(29), fill=(255,) * 4, anchor="mm")
def ecran_livraison(d, k):
    """panier : la barre de la livraison offerte est pleine"""
    f = lambda s: HB.police(HB.OSW, int(s * k)); T = lambda x, y, t, s, c=I: d.text((x * k, y * k), t, font=f(s), fill=c, anchor="mm"); d.rectangle([0, 0, L_ * k, H_ * k], fill=(255, 250, 238, 255)); T(83.5, 34, "PANIER", 34); T(83.5, 84, "35 €", 56)
    d.rounded_rectangle([14 * k, 122 * k, 153 * k, 146 * k], 12 * k, fill=(46, 160, 84, 255), outline=I, width=3 * k); bulle(d, k, 12, 164, 155, 250, (46, 160, 84)); T(83.5, 189, "LIVRAISON", 32, (255,) * 4); T(83.5, 226, "OFFERTE", 36, (255, 226, 90, 255))
def ecran_salle(d, k):
    """carte d'abonné de la salle de sport"""
    f = lambda s: HB.police(HB.OSW, int(s * k)); T = lambda x, y, t, s, c=I: d.text((x * k, y * k), t, font=f(s), fill=c, anchor="mm"); d.rectangle([0, 0, L_ * k, H_ * k], fill=(255, 236, 214, 255)); T(83.5, 32, "MA SALLE", 32)
    d.rounded_rectangle([44 * k, 82 * k, 123 * k, 94 * k], 5 * k, fill=(150, 154, 166, 255), outline=I, width=3 * k)
    for x0, x1, h in ((26, 44, 27), (123, 141, 27), (15, 27, 17), (140, 152, 17)): d.rounded_rectangle([x0 * k, (88 - h) * k, x1 * k, (88 + h) * k], 5 * k, fill=(206, 44, 40, 255), outline=I, width=3 * k)
    bulle(d, k, 12, 132, 155, 250, (46, 160, 84)); T(83.5, 161, "ABONNÉ", 38, (255,) * 4); T(83.5, 215, "1 AN", 58, (255, 226, 90, 255))
def ecran_banque(d, k):
    """appel entrant : « MA BANQUE »"""
    f = lambda s: HB.police(HB.OSW, int(s * k)); T = lambda x, y, t, s, c=(255,) * 4: d.text((x * k, y * k), t, font=f(s), fill=c, anchor="mm"); d.rectangle([0, 0, L_ * k, H_ * k], fill=(28, 52, 96, 255)); T(83.5, 26, "APPEL", 28, (190, 206, 236, 255))
    d.polygon([(a_ * k, b * k) for a_, b in ((83.5, 46), (126, 70), (41, 70))], fill=(255,) * 4); d.rectangle([42 * k, 74 * k, 125 * k, 80 * k], fill=(255,) * 4); [d.rectangle([x * k, 83 * k, (x + 11) * k, 108 * k], fill=(255,) * 4) for x in (48, 78, 108)]; d.rectangle([38 * k, 111 * k, 129 * k, 119 * k], fill=(255,) * 4)
    T(83.5, 144, "MA", 34); T(83.5, 180, "BANQUE", 42); d.ellipse([20 * k, 206 * k, 72 * k, 258 * k], fill=(214, 44, 40, 255), outline=I, width=3 * k); d.ellipse([95 * k, 206 * k, 147 * k, 258 * k], fill=(46, 160, 84, 255), outline=I, width=3 * k)
def ecran_numero(d, k):
    """message d'un numéro inconnu : « COUCOU ! »"""
    f = lambda s: HB.police(HB.OSW, int(s * k)); T = lambda x, y, t, s, c=I: d.text((x * k, y * k), t, font=f(s), fill=c, anchor="mm"); d.rectangle([0, 0, L_ * k, H_ * k], fill=(226, 236, 228, 255)); d.rectangle([0, 0, L_ * k, 62 * k], fill=(38, 120, 98, 255)); T(83.5, 32, "INCONNU", 34, (255,) * 4)
    bulle(d, k, 12, 80, 155, 158, (255, 255, 255)); T(83.5, 118, "COUCOU !", 37); bulle(d, k, 12, 172, 155, 256, (255, 255, 255)); T(83.5, 194, "NOUVEAU", 30); T(83.5, 231, "NUMÉRO", 34)
def ecran_montre(d, k):
    """note de sommeil : 42 / 100"""
    f = lambda s: HB.police(HB.OSW, int(s * k)); T = lambda x, y, t, s, c=(255,) * 4: d.text((x * k, y * k), t, font=f(s), fill=c, anchor="mm"); d.rectangle([0, 0, L_ * k, H_ * k], fill=(24, 26, 48, 255)); T(83.5, 34, "SOMMEIL", 36, (178, 190, 255, 255))
    d.arc([24 * k, 70 * k, 143 * k, 189 * k], 0, 360, fill=(70, 74, 110, 255), width=13 * k); d.arc([24 * k, 70 * k, 143 * k, 189 * k], -90, 61, fill=(232, 74, 60, 255), width=13 * k); T(83.5, 128, "42", 66); T(83.5, 228, "SUR 100", 34, (255, 140, 124, 255))
def ecran_rencontre(d, k):
    """un profil inventé, une croix et un cœur"""
    f = lambda s: HB.police(HB.OSW, int(s * k)); T = lambda x, y, t, s, c=I: d.text((x * k, y * k), t, font=f(s), fill=c, anchor="mm"); d.rectangle([0, 0, L_ * k, H_ * k], fill=(255, 224, 230, 255)); T(83.5, 28, "RENCONTRE", 29, (206, 44, 74, 255)); d.rounded_rectangle([26 * k, 50 * k, 141 * k, 184 * k], 12 * k, fill=(196, 214, 240, 255), outline=I, width=3 * k)
    d.pieslice([44 * k, 130 * k, 123 * k, 238 * k], 180, 360, fill=(92, 74, 66, 255), outline=I, width=3 * k); d.ellipse([61 * k, 72 * k, 106 * k, 126 * k], fill=(250, 222, 200, 255), outline=I, width=3 * k); d.chord([60 * k, 68 * k, 107 * k, 112 * k], 190, 350, fill=(92, 74, 66, 255), outline=I, width=3 * k)
    d.rectangle([20 * k, 186 * k, 147 * k, 246 * k], fill=(255, 224, 230, 255)); [d.ellipse([(x - 27) * k, 194 * k, (x + 27) * k, 248 * k], fill=c, outline=I, width=3 * k) for x, c in ((50, (255,) * 4), (117, (226, 60, 84, 255)))]; [d.line([(39 * k, (221 - 11 * s_) * k), (61 * k, (221 + 11 * s_) * k)], fill=I, width=6 * k) for s_ in (1, -1)]
    d.polygon([(117 * k, 236 * k), (101 * k, 218 * k), (103 * k, 208 * k), (111 * k, 206 * k), (117 * k, 213 * k), (123 * k, 206 * k), (131 * k, 208 * k), (133 * k, 218 * k)], fill=(255,) * 4)
def ecran_pourboire(d, k):
    """terminal : 10, 15, 20 %"""
    f = lambda s: HB.police(HB.OSW, int(s * k)); T = lambda x, y, t, s, c=I: d.text((x * k, y * k), t, font=f(s), fill=c, anchor="mm"); d.rectangle([0, 0, L_ * k, H_ * k], fill=(236, 240, 246, 255)); T(83.5, 30, "POURBOIRE", 31)
    for i, s in enumerate(("10 %", "15 %", "20 %")): d.rounded_rectangle([18 * k, (56 + 66 * i) * k, 149 * k, (114 + 66 * i) * k], 12 * k, fill=(46, 125, 80, 255), outline=I, width=3 * k); T(83.5, 84 + 66 * i, s, 42, (255,) * 4)
def ecran_roue(d, k):
    """« gagné ! − 20 % »"""
    f = lambda s: HB.police(HB.OSW, int(s * k)); T = lambda x, y, t, s, c=I: d.text((x * k, y * k), t, font=f(s), fill=c, anchor="mm"); d.rectangle([0, 0, L_ * k, H_ * k], fill=(255, 226, 120, 255)); C_ = ((226, 60, 84), (250, 250, 250), (64, 132, 214), (250, 250, 250), (46, 160, 84), (250, 250, 250), (240, 150, 40), (250, 250, 250))
    [d.pieslice([23 * k, 14 * k, 144 * k, 135 * k], 45 * i, 45 * i + 45, fill=c + (255,), outline=I, width=2 * k) for i, c in enumerate(C_)]; d.ellipse([70 * k, 61 * k, 97 * k, 88 * k], fill=I); d.polygon([(83.5 * k, 28 * k), (72 * k, 4 * k), (95 * k, 4 * k)], fill=I); T(83.5, 168, "GAGNÉ !", 46, (206, 44, 40, 255)); d.rounded_rectangle([16 * k, 196 * k, 151 * k, 252 * k], 10 * k, fill=(206, 44, 40, 255), outline=I, width=3 * k); T(83.5, 223, "− 20 %", 46, (255,) * 4)
ECRANS = {"rencontre": ecran_rencontre, "pourboire": ecran_pourboire, "roue": ecran_roue, "numero": ecran_numero, "montre": ecran_montre, "raison": ecran_raison, "livraison": ecran_livraison, "salle": ecran_salle, "banque": ecran_banque}
def fabrique(nom, inverse):
    b = cv2.imread(f"{ICI}/brut/main_mouton_tel_1.png").astype(np.float32); im, d, k = HB.toile(L_, H_); ECRANS[nom](d, k); c = HB.fini(im)[:H_, :L_, :3]
    if inverse: c = c[:, ::-1]
    gris = b[72:344, 176:343]; m = (np.abs(gris - np.median(gris, (0, 1))).max(2) < 26).astype(np.float32); m = cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3))), (0, 0), .8)[..., None]; b[72:344, 176:343] = gris * (1 - m) + c * m
    g = np.zeros((514, 514), np.uint8); q = b.clip(0, 255).astype(np.uint8).copy(); fl = cv2.FLOODFILL_FIXED_RANGE | (255 << 8) | cv2.FLOODFILL_MASK_ONLY
    for p in ((2, 2), (508, 2)): cv2.floodFill(q, g, p, 0, (14,) * 3, (14,) * 3, fl)
    a = cv2.GaussianBlur((g[1:-1, 1:-1] == 0).astype(np.float32), (0, 0), .9); a[438:] = 0; r = np.clip((b - 255 * (1 - a[..., None])) / np.maximum(a[..., None], .05), 0, 255); p = np.dstack([r * a[..., None], a * 255])
    p = cv2.resize(p[:446, 110:420], None, fx=K, fy=K, interpolation=cv2.INTER_AREA); p[..., :3] /= np.maximum(p[..., 3:] / 255, .02); f = f"{ICI}/zones/main_mouton_tel_{nom}{'_inv' if inverse else ''}.png"; cv2.imwrite(f, p.clip(0, 255).astype(np.uint8)); return f
if __name__ == "__main__":
    for n in sys.argv[1:] or ECRANS: print(fabrique(n, False), fabrique(n, True))
