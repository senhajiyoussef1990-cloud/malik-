# Découpage de Mimi l'acarien, version documentaire (mêmes conventions que plan_gilbert_n)
DOSSIER = 'ep03_les_costauds'; FIN = 134.5
V = [('s2_00', 3.6), ('s2_01', 38.0), ('s2_02', 59.1), ('s2_03', 75.4), ('s2_04', 100.1), ('s2_05', 118.8)]
C = (.5, .5, .985); ACTION = [('Movement Proposition', 4, 62.0, 75.0, -21, 0), ('Volatile Reaction', 24, 107.2, 118.4, -21, 0)]
S = [
 (0.0, 3.6, 'm_ventg', 0, 0, 1, (.44, .58, .80), (.40, .64, .64), dict(noir=1)),   # des griffes, sans dire de qui
 (3.6, 7.4, 'm_tapis', 0, 0, 1, C, (.50, .52, .90), {}),                # il y a un animal
 (7.4, 10.2, 'm_tapis', 4, 0, 1, (.70, .62, .50), (.36, .66, .50), {}),  # cherchez bien : on balaie la mousse
 (10.2, 13.4, 'm_tapis', 10, 0, 1, (.50, .52, .74), (.50, .53, .36), {}),
 (13.4, 15.1, 'm_foret', 0, 0, 1, C, (.49, .50, .92), {}),              # numéro deux
 (15.1, 18.2, 'm_approche', 0, 0, 1, C, (.47, .52, .88), {}),           # Mimi
 (18.2, 20.8, 'm_tapis', 0, 0, 1, (.52, .50, .60), (.53, .50, .70), {}),   # vous la voyez ?
 (20.8, 23.5, 'm_foret', 20, 0, 1, (.45, .50, .62), (.46, .50, .54), {}),
 (23.5, 25.9, 'm_contre', 0, 0, 1, C, (.48, .52, .90), {}),             # un acarien
 (25.9, 29.0, 'm_dos', 0, 0, 1, C, (.52, .48, .92), {}),                # un millimètre
 (29.0, 32.1, 'm_tapis', 4, 0, 1, (.50, .52, .40), (.50, .51, .80), {}),   # la taille de ce point, là
 (32.1, 35.1, 'm_marche', 0, 0, 1, C, (.52, .52, .92), {}),             # pas une saleté
 (35.1, 37.8, 'm_face', 0, 0, 1, C, (.52, .52, .88), {}),               # c'est elle
 (37.8, 40.8, 'm_terre', 0, 0, 1, C, (.51, .53, .90), {}),              # la terre et la mousse
 (40.8, 43.3, 'm_mange', 0, 0, 1, C, (.55, .54, .88), {}),              # champignons microscopiques
 (43.3, 45.0, 'm_terre', 44, 0, 1, (.52, .62, .66), (.52, .62, .60), {}),   # algues
 (45.0, 47.4, 'm_face', 20, 0, 1, (.52, .62, .62), (.52, .60, .72), {}),   # ne pique pas, ne mord pas
 (47.4, 50.2, 'm_foret', 6, 0, 1, C, (.52, .52, .86), {}),              # ne gêne personne
 (50.2, 53.5, 'm_tapis', 2, 0, 1, (.52, .54, .80), C, {}),              # toute sa vie sans le savoir
 (53.5, 55.5, 'm_soies', 0, 0, 1, C, (.47, .50, .92), {}),
 (55.5, 58.8, 'm_contre', 14, 0, 1, (.54, .54, .66), C, {}),            # un monstre
 (58.8, 62.0, 'm_pattes', 0, 0, 1, C, (.53, .54, .84), {}),             # la force de ses griffes
 (62.0, 65.2, 'm_tire', 0, 0, 1, C, (.48, .48, .88), {}),               # tirer
 (65.2, 67.5, 'm_griffe', 20, 0, 1, C, (.55, .58, .84), {}),            # résisté
 (67.5, 70.9, 'm_tire', 26, 0, 1, (.52, .40, .74), (.54, .36, .60), {}),   # 1180 fois son poids
 (70.9, 74.9, 'm_vent', 0, 0, 1, C, (.52, .56, .80), {}),               # cinq fois plus
 (74.9, 77.2, 'm_ventg', 10, 0, 1, C, (.52, .52, .90), {}),             # 1180
 (77.2, 80.3, 'r_pose', 0, 0, 1, C, (.49, .52, .90), {}),               # 1141 pour Roger
 (80.3, 83.4, 'r_gros', 0, 0, 1, C, (.49, .51, .88), {}),               # le plus fort des insectes
 (83.4, 86.1, 'm_approche', 20, 0, 1, (.46, .54, .60), (.46, .53, .70), {}),   # une poussière
 (86.1, 88.8, 'm_marche', 10, 0, 1, (.44, .52, .68), (.57, .52, .68), {}),
 (88.8, 91.0, 'm_dos', 10, 0, 1, (.46, .50, .90), (.44, .47, .84), {}),   # huit pattes
 (91.0, 93.3, 'm_pattes', 12, 0, 1, (.56, .52, .74), (.60, .54, .66), {}),   # cousine des araignées
 (93.3, 95.6, 'r_gros', 10, 0, 1, (.56, .64, .70), (.57, .67, .62), {}),   # Roger, si tu nous regardes
 (95.6, 97.3, 'm_face', 40, 0, 1, (.52, .56, .74), (.52, .56, .70), {}),   # désolés
 (97.3, 99.9, 'm_soies', 14, 0, 1, (.44, .48, .76), (.42, .46, .66), {}),
 (99.9, 102.4, 'm_tire', 0, 0, 1, (.48, .54, .84), (.46, .52, .92), {}),   # pourquoi une telle force
 (102.4, 107.2, 'm_goutte', 0, 0, 1, C, (.54, .50, .88), {}),           # une goutte, une piscine
 (107.2, 110.6, 'm_vent', 0, 0, 1, (.50, .54, .86), C, {}),             # une tornade
 (110.6, 114.4, 'm_ventg', 0, 0, 1, C, (.54, .56, .80), {}),            # elle s'accroche
 (114.4, 118.4, 'm_griffe', 0, 0, 1, C, (.54, .60, .76), {}),           # ses griffes
 (118.4, 120.4, 'm_foret', 8, 0, 1, (.46, .50, .78), (.47, .50, .72), {}),   # pas célèbre
 (120.4, 123.2, 'm_mange', 10, 0, 1, (.48, .50, .78), (.46, .50, .70), {}),
 (123.2, 126.0, 'm_goutte', 30, 0, 1, (.46, .60, .66), (.50, .60, .66), {}),
 (126.0, 128.8, 'm_contre', 0, 0, 1, (.46, .50, .86), C, {}),           # l'un des plus forts
 (128.8, 131.4, 'm_approche', 0, 0, 1, (.44, .50, .80), C, {}),
 (131.4, 134.5, 'm_tapis', 8, 0, 1, (.50, .53, .60), C, {})]            # respecte la mousse
T = [(13.6, 15.1, 'N° 2', ''), (15.3, 18.2, 'MIMI', 'Acarien des mousses  ·  régions tropicales'), (26.6, 29.0, '1 MILLIMÈTRE', "à peu près la taille d'un point"), (67.8, 70.9, '1 180 FOIS', 'son propre poids, retenu par ses griffes'), (89.1, 91.0, '8 PATTES', 'une cousine des araignées')]
MUSIQUES = [('Sneaky Snitch', 0.0, 37.4, .11), ('Bossa Antigua', 37.8, 61.6, .13), ('Carefree', 75.4, 106.8, .13), ('Bossa Antigua', 118.8, 134.4, .13)]
BOUCLE = {}
PLUME = {'m_foret': {'g': .010, 'd': .012, 'h': .010, 'b': .010}, 'm_approche': {'g': .012, 'd': .012, 'h': .012, 'b': .012}, 'm_goutte': {'g': .02, 'd': .025}, 'm_tire': {'g': .03, 'd': .025}, 'm_pattes': {'d': .03}, 'm_terre': {'g': .015, 'd': .015, 'h': .015, 'b': .015}, 'm_mange': {'d': .03}, 'm_marche': {'g': .015, 'd': .015, 'h': .015, 'b': .015}, 'm_dos': {'g': .015, 'd': .015}, 'm_soies': {'h': .03}, 'm_contre': {'h': .03}, 'm_tapis': {'g': .004, 'd': .004, 'h': .006, 'b': .006}}   # raccord fondu au bord de la zone animée
FOND_TEXTE = ('1 MILLIMÈTRE', '1 180 FOIS', '8 PATTES')
def besoin():
    N = {}
    for a, b, p, d, m, v, *_ in S:
        for q in (p if isinstance(p, tuple) else (p,)): n = round(b * 24) - round(a * 24); N[q] = max(N.get(q, -1), m[1] if isinstance(m, tuple) else int(d + (n + 1) * v))
    return N
if __name__ == '__main__':
    N = besoin(); print(N); print('TOTAL', sum(N.values()) + len(N), '| plans', len(N), '| continuité', all(abs(x[1] - y[0]) < 1e-6 for x, y in zip(S, S[1:])), '| fin', S[-1][1] == FIN)
    print('cadres hors image', [(x[0], x[2]) for x in S for c in x[6:8] if min(c[0], c[1]) - c[2] / 2 < -.001 or max(c[0], c[1]) + c[2] / 2 > 1.001])
