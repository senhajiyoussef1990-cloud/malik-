# Découpage de Bruno, crocodile marin, version documentaire (mêmes conventions que plan_jessica_n)
DOSSIER = 'ep03_les_costauds'; FIN = 112.4
V = [('s4_00', 3.6), ('s4_01', 33.3), ('s4_02', 46.2), ('s4_03', 65.9), ('s4_04', 79.4), ('s4_05', 97.2)]
C = (.5, .5, .985)
S = [
 (0.0, 3.4, 'b_dessus', 0, 0, 1, C, (.47, .52, .90), dict(noir=1)),
 (3.4, 5.8, 'b_tronc', 0, 0, 1, C, (.50, .52, .92), {}),                       # ceci est un tronc d'arbre
 (5.8, 7.9, 'b_oeil', 4, 0, 1, C, (.44, .50, .90), {}),                        # l'oeil s'ouvre
 (7.9, 9.4, 'b_dents', 8, (0, 60), 1, C, (.52, .49, .90), {}),                 # avec des dents
 (9.4, 11.3, 'b_claque', 9, 0, 1, C, C, {}),                                   # ne marchez pas dessus : la gueule jaillit
 (11.3, 14.4, 'b_face', 0, 0, 1, C, (.50, .52, .88), {}),                      # numéro quatre, Bruno
 (14.4, 17.9, 'b_nage', 0, 0, 1, C, (.52, .50, .92), {}),                      # crocodile marin
 (17.9, 20.1, 'b_large', 8, 0, 1, C, (.52, .50, .92), {}),                     # le plus grand reptile vivant
 (20.1, 24.0, 'b_marche', 0, 0, 1, C, (.50, .50, .94), {}),                    # cinq mètres et une tonne
 (24.0, 26.1, 'b_ferme', 0, (0, 74), 1, C, (.48, .50, .92), {}),               # pas un petit costaud
 (26.1, 28.9, 'b_face', 10, 0, 1, (.50, .54, .74), (.50, .55, .62), {}),       # un costaud. Point.
 (28.9, 33.0, 'b_gueule', 0, (0, 60), 1, C, (.52, .47, .86), {}),              # les régimes ont peur de lui
 (33.0, 35.7, 'b_nage', 18, 0, 1, (.62, .52, .72), (.64, .52, .66), {}),       # fleuves, mangroves
 (35.7, 39.0, 'b_mer', 0, 0, 1, C, (.51, .51, .93), {}),                       # et même en mer
 (39.0, 40.3, 'b_sous', 0, 0, 1, C, (.50, .49, .95), {}),                      # des bras de mer entiers
 (40.3, 43.5, 'b_plage', 0, 0, 1, C, (.52, .50, .94), {}),                     # en vacances à la plage
 (43.5, 46.0, 'b_face', 14, 0, 1, (.50, .52, .92), (.50, .53, .80), {}),       # ce sont les autres qui ont peur
 (46.0, 48.4, 'b_sous', 14, 0, 1, (.50, .46, .84), (.52, .46, .78), {}),       # en 2012
 (48.4, 50.3, 'b_gueule', 14, (0, 60), 1, (.58, .42, .70), (.60, .42, .64), {}),   # la force de sa morsure
 (50.3, 53.2, 'b_machoire', 6, 0, 1, C, C, {}),                                # la gueule s'ouvre lentement
 (53.2, 54.4, 'b_dents', 18, (0, 60), 1, (.44, .50, .76), (.46, .50, .72), {}),
 (54.4, 56.6, 'b_claque', 9, 0, 1, (.50, .48, .84), (.50, .48, .84), {}),      # plus de 16 000 newtons
 (56.6, 61.2, 'b_gueule', 6, (0, 60), 1, (.52, .46, .90), (.54, .44, .78), {}),    # la morsure la plus puissante
 (61.2, 63.4, 'b_oeil', 30, (30, 60), 1, (.42, .50, .84), (.41, .50, .76), {}),    # je ne sais pas qui tenait le capteur
 (63.4, 65.7, 'b_large', 8, 0, 1, (.58, .52, .80), (.62, .52, .72), {}),       # je respecte son courage
 (65.7, 69.4, 'b_marche', 4, 0, 1, (.54, .50, .84), (.55, .50, .78), {}),      # le poids d'une voiture entière
 (69.4, 72.6, 'b_machoire', 27, 0, 1, (.49, .50, .92), (.47, .50, .86), {}),   # dans une seule mâchoire : clac
 (72.6, 75.6, 'b_face', 2, 0, 1, (.50, .54, .66), (.50, .55, .58), {}),        # toi, à côté
 (75.6, 77.0, 'b_dents', 30, (0, 60), 1, (.58, .50, .86), (.60, .50, .82), {}),
 (77.0, 79.2, 'b_tronc', 4, 0, 1, (.60, .54, .74), (.62, .54, .68), {}),       # ce serait gênant
 (79.2, 82.3, 'b_ferme', 0, (0, 74), 1, (.40, .48, .80), (.36, .47, .70), {}),     # un secret un peu honteux
 (82.3, 85.3, 'b_machoire', 32, 0, 1, (.36, .54, .70), (.33, .55, .62), {}),   # les muscles qui ferment sa gueule
 (85.3, 88.4, 'b_dents', 0, (0, 60), 1, C, (.54, .48, .88), {}),               # ceux qui l'ouvrent
 (88.4, 92.5, 'b_ferme', 12, (0, 74), 1, C, (.45, .49, .86), {}),              # sa bouche fermée
 (92.5, 95.2, 'b_large', 0, 0, 1, C, (.51, .50, .90), {}),                     # le plus grand reptile du monde
 (95.2, 97.0, 'b_oeil', 41, (0, 60), 1, (.44, .50, .88), (.43, .50, .82), {}),     # vaincu : l'oeil se referme
 (97.0, 99.8, 'b_nage', 6, 0, 1, (.52, .52, .88), (.54, .52, .80), {}),        # quatrième parce qu'il est fort
 (99.8, 101.3, 'b_dessus', 30, 0, 1, (.46, .52, .92), (.44, .52, .84), {}),    # mais il est énorme
 (101.3, 103.9, 'b_plage', 12, 0, 1, (.50, .48, .84), (.52, .48, .76), {}),    # à sa taille, c'est normal
 (103.9, 106.3, 'b_marche', 34, 0, 1, (.42, .60, .60), (.44, .60, .56), {}),   # des animaux qu'on écrase
 (106.3, 108.5, 'b_mer', 12, 0, 1, (.52, .54, .84), (.53, .54, .76), {}),      # sans faire exprès
 (108.5, 112.4, 'b_plonge', 0, 0, 1, C, (.52, .52, .90), {})]                  # beaucoup plus forts que lui : il replonge
T = [(11.5, 13.7, 'N° 4', ''), (14.6, 17.6, 'BRUNO', 'Crocodile marin  ·  Asie du Sud-Est et Australie'), (21.0, 23.8, 'PLUS DE 5 MÈTRES', 'et plus d’une tonne pour les gros mâles'), (54.9, 57.6, '16 000 NEWTONS', 'la force de sa morsure'), (58.0, 61.0, 'RECORD MESURÉ', 'chez un animal vivant'), (89.0, 92.2, 'BOUCHE FERMÉE', 'les muscles qui l’ouvrent sont tout petits')]
MUSIQUES = [('Spy Glass', 0.0, 9.3, .09), ('Hep Cats', 11.6, 53.0, .08), ('Local Forecast - Elevator', 60.8, 78.9, .08), ('Sneaky Snitch', 79.2, 108.2, .08)]
ACTION = [('Movement Proposition', 4, 9.2, 13.2, -20, 0), ('Stormfront', 32, 49.2, 54.8, -21, 0), ('Movement Proposition', 4, 54.75, 61.2, -20, 0)]
BOUCLE = {}
SANS_POUSSIERE = ('b_mer', 'b_sous', 'b_plage')
def besoin():
    N = {}
    for a, b, p, d, m, v, *_ in S: n = round(b * 24) - round(a * 24); N[p] = max(N.get(p, -1), m[1] if isinstance(m, tuple) else int(d + (n + 1) * v))
    return N
if __name__ == '__main__':
    N = besoin(); print(N); print('TOTAL', sum(N.values()) + len(N), '| plans', len(N), '| continuité', all(abs(x[1] - y[0]) < 1e-6 for x, y in zip(S, S[1:])), '| pas deux fois de suite', all(x[2] != y[2] for x, y in zip(S, S[1:])), '| fin', S[-1][1] == FIN)
