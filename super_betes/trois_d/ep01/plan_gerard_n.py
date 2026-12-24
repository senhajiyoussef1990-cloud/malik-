# Découpage de Gérard, version documentaire (mêmes conventions que plan_jessica_n)
import cv2, numpy as np
DOSSIER = 'ep01_les_immortels'; FIN = 175.7
V = [('s2_00', 3.4), ('s2_01', 25.8), ('s2_02', 36.4), ('s2_03', 59.8), ('s2_04', 81.2), ('s2_05', 106.0), ('s2_06', 127.2), ('s2_07', 149.7), ('s2_08', 161.8)]
C = (.5, .5, .985)
S = [
 (0.0, 3.9, 'g_large', 0, 0, 1, C, (0.47, 0.56, 0.82), dict(noir=1)),
 (3.9, 7.1, 'g_gros', 0, (0, 60), 1, C, (0.51, 0.49, 0.90), {}),
 (7.1, 10.0, 'g_marche', 0, 0, 1, C, (0.51, 0.51, 0.92), {}),
 (10.0, 11.5, 'g_face', 14, (0, 54), 1, C, (0.51, 0.50, 0.93), {}),
 (11.5, 14.3, 'g_dessus', 0, 0, 1, C, (0.49, 0.50, 0.88), {}),
 (14.3, 15.7, 'g_large', 50, 0, 1, (0.47, 0.60, 0.60), (0.48, 0.60, 0.56), {}),
 (15.7, 16.72, 'g_mer', 0, 0, 1, C, (0.49, 0.52, 0.94), {}),
 (16.72, 17.66, 'g_mont', 0, 0, 1, C, (0.50, 0.52, 0.94), {}),
 (17.66, 18.95, 'g_glace', 0, 0, 1, C, (0.50, 0.51, 0.93), {}),
 (18.95, 21.1, 'g_dos', 0, 0, 1, C, (0.49, 0.52, 0.92), {}),
 (21.1, 24.0, 'g_jardin', 0, 0, 1, C, (0.46, 0.60, 0.74), {}),
 (24.0, 25.45, 'g_face', 10, (0, 54), 1, (0.50, 0.49, 0.84), (0.50, 0.48, 0.70), {}),
 (25.45, 28.1, 'g_pattes', 0, 0, 1, C, (0.51, 0.53, 0.92), {}),
 (28.1, 29.9, 'g_griffes', 0, 0, 1, C, (0.48, 0.52, 0.93), {}),
 (29.9, 33.0, 'g_dos', 0, 0, 1, (0.48, 0.52, 0.84), (0.52, 0.52, 0.74), {}),
 (33.0, 35.9, 'g_marche', 0, 0, 1, (0.44, 0.51, 0.74), (0.52, 0.50, 0.70), {}),
 (35.9, 38.7, ('g_vert', 'g_sec'), 0, (0, 40), 1, C, (0.52, 0.50, 0.92), {}),
 (38.7, 41.7, 'g_tete', 0, 0, 1, C, (0.54, 0.51, 0.90), {}),
 (41.7, 43.7, 'g_rentre', 0, 0, 1, C, (0.52, 0.53, 0.93), {}),
 (43.7, 49.3, 'g_tonnelet', 0, 0, 1, C, (0.49, 0.51, 0.76), {}),
 (49.3, 52.6, 'g_grain', 0, 1, 1, (0.50, 0.50, 0.80), C, {}),
 (52.6, 55.7, 'g_tun', 0, 1, 1, C, (0.49, 0.52, 0.86), {}),
 (55.7, 59.2, 'g_tunh', 0, 1, 1, (0.50, 0.50, 0.88), C, {}),
 (59.2, 63.0, 'g_tunf', 0, 1, 1, C, (0.48, 0.53, 0.86), {}),
 (63.0, 68.0, ('g_jour', 'g_soir', 'g_nuit'), 0, 1, 1, C, (0.50, 0.53, 0.86), {}),
 (68.0, 71.7, 'g_tun', 0, 1, 1, (0.40, 0.52, 0.62), (0.58, 0.52, 0.62), {}),
 (71.7, 74.0, 'g_tunh', 0, 1, 1, (0.52, 0.47, 0.66), (0.52, 0.47, 0.58), {}),
 (74.0, 77.7, 'g_grain', 0, 1, 1, (0.50, 0.53, 0.50), (0.49, 0.52, 0.62), {}),
 (77.7, 80.9, 'g_tunf', 0, 1, 1, (0.48, 0.53, 0.74), (0.48, 0.53, 0.60), {}),
 (80.9, 84.9, 'g_jour', 0, 1, 1, (0.46, 0.66, 0.46), (0.49, 0.66, 0.54), {}),
 (84.9, 88.1, 'g_gel', 0, 1, 1, C, (0.50, 0.54, 0.86), {}),
 (88.1, 91.2, 'g_gelg', 0, 1, 1, (0.47, 0.50, 0.92), (0.47, 0.50, 0.78), {}),
 (91.2, 94.6, 'g_chaud', 0, 1, 1, C, (0.51, 0.54, 0.86), {}),
 (94.6, 97.4, 'g_chaud', 0, 1, 1, (0.50, 0.60, 0.62), (0.52, 0.60, 0.54), {}),
 (97.4, 101.7, 'g_uv', 0, 1, 1, C, (0.49, 0.52, 0.86), {}),
 (101.7, 104.2, 'g_uv', 0, 1, 1, (0.44, 0.50, 0.60), (0.54, 0.50, 0.56), {}),
 (104.2, 105.75, 'g_tunf', 0, 1, 1, (0.47, 0.52, 0.66), (0.47, 0.52, 0.62), {}),
 (105.75, 109.2, 'g_esp', 0, 0, 1, C, (0.49, 0.50, 0.90), {}),
 (109.2, 112.2, 'g_espg', 0, 0, 1, C, (0.49, 0.50, 0.93), {}),
 (112.2, 115.3, 'g_esps', 0, 0, 1, C, (0.51, 0.51, 0.92), {}),
 (115.3, 116.9, 'g_esp', 40, 0, 1, (0.36, 0.44, 0.62), (0.37, 0.45, 0.58), {}),
 (116.9, 120.6, 'g_retour', 0, 0, 1, C, (0.51, 0.51, 0.90), {}),
 (120.6, 122.8, 'g_oeufs', 0, 0, 1, C, (0.50, 0.52, 0.91), {}),
 (122.8, 124.7, 'g_espg', 26, 0, 1, (0.46, 0.48, 0.70), (0.46, 0.48, 0.78), {}),
 (124.7, 127.1, 'g_famille', 0, 0, 1, C, (0.50, 0.52, 0.91), {}),
 (127.1, 129.0, 'g_eau', 0, 0, 1, C, (0.50, 0.52, 0.92), {}),
 (129.0, 133.1, 'g_regonfle', 0, 0, 1, C, (0.51, 0.51, 0.93), {}),
 (133.1, 135.4, 'g_pattes', 4, 0, 1, (0.56, 0.56, 0.74), (0.57, 0.56, 0.70), {}),
 (135.4, 139.4, 'g_antar', 0, 1, 1, C, (0.51, 0.56, 0.80), {}),
 (139.4, 142.9, 'g_gelg', 0, 1, 1, (0.47, 0.50, 0.74), (0.48, 0.50, 0.92), {}),
 (142.9, 145.5, ('g_gelg', 'g_degel'), 0, 1, 1, (0.48, 0.50, 0.92), (0.48, 0.50, 0.90), {}),
 (145.5, 149.4, 'g_reveil', 0, (0, 60), 1, C, (0.49, 0.49, 0.90), {}),
 (149.4, 152.9, 'g_gros', 10, (0, 60), 1, (0.52, 0.48, 0.84), (0.53, 0.47, 0.76), {}),
 (152.9, 155.5, 'g_regonfle', 34, 0, 1, (0.49, 0.50, 0.80), (0.52, 0.49, 0.76), {}),
 (155.5, 158.3, 'g_esps', 6, 0, 1, (0.55, 0.52, 0.80), (0.57, 0.52, 0.74), {}),
 (158.3, 161.2, 'g_sel', 0, 0, 1, C, (0.51, 0.51, 0.92), {}),
 (161.2, 163.2, 'g_face', 0, (0, 54), 1, (0.50, 0.49, 0.74), (0.50, 0.49, 0.82), {}),
 (163.2, 165.5, 'g_mange', 0, (0, 40), 1, C, (0.51, 0.52, 0.92), {}),
 (165.5, 167.6, 'g_dessus', 18, 0, 1, (0.48, 0.49, 0.74), (0.50, 0.50, 0.70), {}),
 (167.6, 169.9, 'g_soir', 0, 1, 1, (0.48, 0.66, 0.50), (0.48, 0.66, 0.44), {}),
 (169.9, 172.3, 'g_reveil', 20, (0, 60), 1, (0.46, 0.48, 0.76), (0.46, 0.48, 0.70), {}),
 (172.3, 175.7, 'g_loin', 0, 0, 1, (0.48, 0.56, 0.88), C, {})]
T = [(3.9, 6.0, 'N° 2', ''), (7.4, 11.1, 'GÉRARD', 'Tardigrade, ou « ourson d’eau »  ·  presque partout'), (12.0, 14.2, 'MOINS D’UN MILLIMÈTRE', 'en général'), (27.3, 29.8, 'TARDIGRADE', '« celui qui marche lentement »'), (53.2, 55.5, 'TONNELET', 'le nom que lui donnent les scientifiques'), (85.4, 88.0, 'PRESQUE LE ZÉRO ABSOLU', 'il survit'), (106.2, 109.8, '2007', 'dehors, dans le vide spatial'), (139.6, 142.6, 'PLUS DE 30 ANS', 'congelés dans la mousse de l’Antarctique'), (158.8, 161.0, 'PLUS PETIT', 'qu’un grain de sel')]
MUSIQUES = [('Carefree', 0.0, 35.6, .11), ('Sneaky Adventure', 36.0, 59.6, .10), ('Local Forecast - Elevator', 59.8, 81.0, .13), ('Fluffing a Duck', 117.0, 149.0, .08), ('Carefree', 149.4, 175.4, .11)]
ACTION = [('Stormfront', 32, 81.1, 105.8, -21, 0), ('Volatile Reaction', 24, 105.7, 117.2, -21, 0)]
OUVERTURE = dict(g_ouv1=83, g_ouv2=95)   # deux plans larges en plus, pour l'ouverture de l'épisode
FIXES = ('g_grain', 'g_tun', 'g_tunh', 'g_tunf', 'g_jour', 'g_soir', 'g_nuit', 'g_gel', 'g_gelg', 'g_degel', 'g_chaud', 'g_uv', 'g_antar')   # tonnelet immobile : une seule image, la caméra bouge
BOUCLE = {p: 0 for p in FIXES}; PLAFOND = dict(g_rentre=46, g_tonnelet=92, g_eau=38); SANS_POUSSIERE = ('g_esp', 'g_espg', 'g_esps')
FONDU = dict(g_gros=0.045, g_marche=0.03, g_dessus=0.021, g_face=0.045, g_pattes=0.045, g_dos=0.032, g_griffes=0.045, g_mange=0.045, g_mer=0.024, g_mont=0.019, g_glace=0.025, g_gel=0.029, g_gelg=0.045, g_vert=0.029, g_sec=0.029, g_tete=0.045, g_rentre=0.045, g_tonnelet=0.035, g_grain=0.016, g_tun=0.045, g_tunh=0.045, g_tunf=0.045, g_jour=0.022, g_soir=0.022, g_nuit=0.022, g_chaud=0.028, g_uv=0.04, g_esp=0.034, g_espg=0.045, g_esps=0.041, g_retour=0.022, g_oeufs=0.045, g_famille=0.023, g_eau=0.032, g_regonfle=0.034, g_degel=0.045, g_reveil=0.045, g_sel=0.019)   # largeur du raccord entre la zone recalculée et le décor (ombre de contact fondue)
def effet(im, p, t):   # air brûlant qui ondule au-dessus de la roche (image de 1920 x 1080, avant les textes)
    if p != 'g_chaud': return im
    h, w = im.shape[:2]; y, x = np.mgrid[0:h, 0:w].astype(np.float32); a = 2.6 * np.clip(1.25 - y / h, .12, 1) * (1 + .5 * np.sin(x / w * 7 + t)); d = a * (np.sin(y / 21 + 7.5 * t + 1.7 * np.sin(x / 130 + t)) + .6 * np.sin(y / 9.5 + 12 * t + x / 60)); return cv2.remap(im, x + d, y + .5 * d, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) * (1 + .025 * np.sin(5.3 * t) + .018 * np.sin(11.7 * t + 1))
def besoin():
    N = dict(OUVERTURE)
    for a, b, p, d, m, v, *_ in S:
        n = round(b * 24) - round(a * 24)
        for q in (p if isinstance(p, tuple) else (p,)): N[q] = max(N.get(q, -1), 0 if q in FIXES else m[1] if isinstance(m, tuple) else int(d + (n + 1) * v))
    return {p: min(n, PLAFOND.get(p, n)) for p, n in N.items()}   # au-delà du plafond, Gérard ne bouge plus : dernière image tenue
if __name__ == '__main__':
    N = besoin(); print(N); print('TOTAL', sum(N.values()) + len(N), '| plans', len(N), '| continuité', all(abs(x[1] - y[0]) < 1e-6 for x, y in zip(S, S[1:])), '| fin', S[-1][1] == FIN)
