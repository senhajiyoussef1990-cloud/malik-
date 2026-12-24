# Découpage de Rocky, version documentaire (mêmes conventions que plan_gilbert_n)
DOSSIER = 'ep03_les_costauds'; FIN = 133.0
V = [('s1_00', 3.5), ('s1_01', 25.5), ('s1_02', 46.6), ('s1_03', 70.2), ('s1_04', 90.3), ('s1_05', 104.4), ('s1_06', 118.8)]
C = (.5, .5, .985)
S = [
 (0.0, 3.5, 'r_sort', 8, 0, 1, C, (.50, .52, .92), dict(noir=1)),                  # sort de son terrier (sans voix)
 (3.5, 6.1, 'r_marche', 0, 0, 1, C, (.52, .5, .92), {}),                           # s'échauffe, jeu de jambes
 (6.1, 8.3, 'r_menace', 28, 0, 1, C, (.51, .5, .92), {}),                          # petits coups dans le vide
 (8.3, 10.5, 'r_crabe', 0, 0, 1, C, (.52, .5, .92), {}),                           # le crabe d'en face est déjà parti
 (10.5, 13.8, 'r_large', 0, 0, 1, C, (.53, .52, .90), {}),                         # numéro un, toutes catégories
 (13.8, 17.1, 'r_face', 0, (0, 63), 1, C, (.52, .49, .88), {}),                    # je vous présente… Rocky
 (17.1, 19.8, 'r_marche', 12, 0, .9, (.58, .47, .80), (.62, .46, .72), {}),        # crevette-mante paon
 (19.8, 22.0, 'r_dos', 0, 0, 1, C, (.51, .5, .94), {}),                            # quinzaine de centimètres
 (22.0, 25.2, 'r_coul', 0, 0, 1, C, (.52, .5, .88), {}),                           # plus de couleurs
 (25.2, 28.1, 'r_terrier', 0, (0, 63), 1, C, (.54, .5, .90), {}),                  # ni crevette, ni mante
 (28.1, 30.0, 'r_crabeg', 0, (0, 59), 1, C, (.51, .5, .92), {}),                   # cousin des crabes
 (30.0, 32.3, 'r_face', 24, (0, 63), 1, (.50, .44, .74), (.51, .43, .66), {}),     # une arnaque
 (32.3, 35.9, 'r_sous', 0, 0, 1, C, (.48, .5, .90), {}),                           # sous sa tête, deux petits bras repliés
 (35.9, 38.0, 'r_sous', 30, 0, .9, (.34, .52, .60), (.32, .50, .52), {}),         # des massues
 (38.0, 40.6, 'r_menace', 18, 0, 1, (.56, .48, .74), (.58, .49, .68), {}),         # pour boxer
 (40.6, 43.5, 'r_coul', 4, 0, .95, (.58, .50, .80), (.52, .5, .74), {}),           # les couleurs d'un perroquet
 (43.5, 46.4, 'r_terrier', 12, (0, 63), 1, (.60, .48, .76), (.62, .46, .68), {}),  # videur de boîte
 (46.4, 48.1, 'r_crabeg', 14, (0, 59), 1, (.55, .5, .80), (.57, .5, .74), {}),     # des crabes
 (48.1, 51.1, 'r_escargot', 0, 0, .95, C, (.51, .5, .90), {}),                     # des escargots, une armure
 (51.1, 53.7, 'r_frappe', 0, 0, 1, C, (.52, .5, .95), {}),                         # alors Rocky frappe
 (53.7, 57.0, 'r_ralenti', 0, 0, 1, C, (.52, .5, .92), {}),                        # quatre-vingts kilomètres heure, dans l'eau
 (57.0, 61.1, 'r_onde', 0, 0, .75, C, (.50, .5, .90), {}),                         # accélère, dix mille fois la gravité
 (61.1, 64.3, 'r_large', 4, 0, 1, (.62, .53, .72), (.64, .54, .66), {}),           # de tout le monde animal
 (64.3, 66.9, 'r_crabe', 0, 0, .92, (.46, .52, .82), (.50, .52, .82), {}),         # les crabes appellent ça le lundi
 (66.9, 70.0, 'r_frappe', 8, 0, .95, (.56, .52, .80), (.60, .53, .74), {}),        # (sans voix) le coup
 (70.0, 73.3, 'r_mange', 0, (0, 71), 1, C, (.5, .5, .92), {}),                     # le plus fou, c'est après
 (73.3, 77.0, 'r_ralenti', 0, 0, .95, (.47, .50, .78), (.55, .50, .72), {}),       # l'eau n'a pas le temps de suivre
 (77.0, 83.0, 'r_bulle', 0, 0, 1, C, (.48, .5, .94), {}),                          # une bulle se forme… elle explose
 (83.0, 86.6, 'r_onde', 10, 0, .85, (.45, .5, .82), (.44, .5, .80), {}),           # deuxième onde de choc
 (86.6, 90.2, 'r_mange', 24, (0, 71), 1, (.40, .5, .82), (.44, .48, .74), {}),     # deux fois avec un seul coup
 (90.2, 94.4, 'r_large', 0, 0, .8, C, (.52, .52, .88), {}),                        # (propriétaires d'aquarium)
 (94.4, 97.0, 'r_sous', 10, 0, .9, (.46, .5, .80), (.42, .5, .72), {}),            # fêler
 (97.0, 101.0, 'r_terrier', 24, (0, 63), 1, C, (.54, .5, .88), {}),                # si tu en adoptes une
 (101.0, 104.2, 'r_face', 40, (0, 63), 1, (.51, .47, .82), (.52, .45, .70), {}),   # l'air d'une crevette
 (104.2, 107.5, 'r_yeux', 0, 0, 1, C, (.51, .5, .90), {}),                         # des yeux extraordinaires
 (107.5, 109.6, 'r_yeux', 28, 0, 1, (.36, .36, .60), (.36, .36, .56), {}),         # chacun de leur côté
 (109.6, 112.7, 'r_coul', 0, 0, .9, (.44, .55, .74), (.50, .54, .78), {}),         # des couleurs, une lumière
 (112.7, 114.9, 'r_menace', 30, 0, .95, (.46, .50, .84), (.50, .5, .76), {}),      # le poing le plus rapide
 (114.9, 118.6, 'r_yeux', 6, 0, .9, (.66, .36, .62), (.62, .38, .72), {}),         # la meilleure vue
 (118.6, 121.8, 'r_dos', 6, 0, .8, C, (.5, .5, .90), {}),                          # pas grande, pas lourde
 (121.8, 124.5, 'r_marche', 6, 0, 1, (.52, .5, .90), (.55, .49, .82), {}),         # la vraie formule
 (124.5, 126.6, 'r_frappe', 14, 0, 1, (.52, .5, .92), (.55, .51, .86), {}),        # la vitesse
 (126.6, 129.2, 'r_face', 10, (0, 63), 1, (.5, .48, .94), (.51, .46, .80), {}),    # championne du monde
 (129.2, 133.0, 'r_terrier', 0, (0, 63), 1, (.56, .5, .86), C, {})]                # personne n'ose lui serrer la main
T = [(10.9, 13.5, 'N° 1', ''), (14.3, 17.0, 'ROCKY', 'Crevette-mante paon  ·  océans Indien et Pacifique'), (20.0, 21.9, '15 CM', 'environ'), (54.0, 56.8, '80 KM/H', 'dans l’eau, et même un peu plus'), (58.6, 61.0, '10 000 FOIS', 'la gravité'), (87.0, 90.0, '2 CHOCS', 'pour un seul coup')]
MUSIQUES = [('Hep Cats', 10.3, 45.9, .08), ('Local Forecast - Elevator', 61.2, 66.8, .08), ('Hep Cats', 90.0, 104.2, .08), ('Smooth Lovin', 104.2, 118.6, .08), ('Quirky Dog', 118.6, 132.8, .08)]
ACTION = [('Movement Proposition', 4, 0.0, 10.4, -20, 0), ('Stormfront', 32, 48.4, 61.0, -23, 0), ('Volatile Reaction', 24, 66.6, 70.4, -19, 0), ('Hitman', 12, 73.0, 87.0, -25, 0)]
BOUCLE = {}
def besoin():
    N = {}
    for a, b, p, d, m, v, *_ in S:
        n = round(b * 24) - round(a * 24); N[p] = max(N.get(p, -1), m[1] if isinstance(m, tuple) else int(d + (n + 1) * v))
    return N
if __name__ == '__main__':
    N = besoin(); print(N); print('TOTAL', sum(N.values()) + len(N), '| plans', len(N), '| continuité', all(abs(x[1] - y[0]) < 1e-6 for x, y in zip(S, S[1:])), '| fin', S[-1][1] == FIN, '| doublons', [x[2] for x, y in zip(S, S[1:]) if x[2] == y[2]])
