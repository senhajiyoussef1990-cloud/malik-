# Découpage de Nadine, version documentaire (mêmes conventions que plan_didier_n)
DOSSIER = 'ep04_les_batisseurs'; FIN = 139.8
V = [('s4_00', 3.6), ('s4_01', 34.1), ('s4_02', 59.9), ('s4_03', 77.9), ('s4_04', 99.75), ('s4_05', 117.0)]
C = (.5, .5, .985)
S = [
 (0.0, 3.6, 'n_choc', 0, 0, .78, C, (.52, .48, .90), {}),                             # (sans voix) une libellule frappe la toile, qui tient
 (3.6, 6.0, 'n_face', 0, (0, 59), 1, C, (.51, .5, .90), {}),                          # Nadine regarde la rivière
 (6.0, 9.2, 'n_large', 0, 0, .8, C, (.5, .49, .92), {}),                              # vingt-cinq mètres de large
 (9.2, 11.4, 'n_lance', 0, 0, 1, C, (.48, .5, .92), {}),                              # je vais tendre un fil
 (11.4, 14.8, 'n_toile', 0, (0, 59), 1, C, (.5, .5, .90), {}),                        # numéro quatre, Nadine
 (14.8, 18.7, 'n_riviere', 0, 0, .65, C, (.48, .5, .92), {}),                         # une araignée de Madagascar
 (18.7, 20.9, 'n_tisse', 0, 0, 1, C, (.51, .5, .92), {}),                             # deux centimètres
 (20.9, 22.3, 'n_dos', 0, (0, 59), 1, C, (.5, .5, .93), {}),                          # brune
 (22.3, 25.0, 'n_ecorce', 0, (0, 59), 1, C, (.5, .5, .92), {}),                       # un bout d'écorce
 (25.0, 26.4, 'n_face', 20, (0, 59), 1, (.5, .52, .80), (.5, .52, .74), {}),          # pas de quoi crier
 (26.4, 28.6, 'n_insectes', 0, 0, 1, C, (.5, .49, .92), {}),                          # sauf si on est un moustique
 (28.6, 31.4, 'n_toile', 10, (0, 59), 1, (.46, .5, .74), (.46, .52, .66), {}),        # ou moi
 (31.4, 34.0, 'n_dos', 24, (0, 59), 1, (.46, .52, .80), (.44, .52, .88), {}),         # un choix de vie
 (34.0, 37.0, 'n_dessous', 0, 0, .9, C, (.49, .5, .92), {}),                          # des toiles au-dessus des rivières
 (37.0, 39.4, 'n_large', 14, 0, 1, (.5, .56, .82), (.5, .58, .76), {}),               # elle ne nage pas
 (39.4, 41.9, 'n_ecorce', 30, (0, 59), 1, (.55, .5, .76), (.56, .5, .70), {}),        # elle ne vole pas
 (41.9, 44.9, 'n_lance', 0, 0, .82, C, (.53, .5, .92), {}),                           # elle lance un fil dans le vent
 (44.9, 47.4, 'n_accroche', 0, 0, 1, C, (.51, .5, .92), {}),                          # qu'il s'accroche en face
 (47.4, 49.8, 'n_lance', 4, 0, .95, (.40, .53, .72), (.42, .52, .78), {}),            # de la pêche à la ligne
 (49.8, 52.2, 'n_fil', 0, 0, 1, C, (.5, .49, .92), {}),                               # à l'envers
 (52.2, 54.9, 'n_face', 0, (0, 59), 1, (.5, .52, .78), (.5, .54, .70), {}),           # c'est tout son plan
 (54.9, 56.4, 'n_fil', 26, 0, 1, (.52, .46, .80), (.54, .45, .76), {}),               # et espérer
 (56.4, 58.3, 'n_accroche', 18, 0, 1, (.48, .54, .74), (.48, .55, .68), {}),          # et ça marche
 (58.3, 59.9, 'n_toile', 30, (0, 59), 1, (.5, .5, .84), (.5, .5, .90), {}),           # c'est vexant
 (59.9, 64.8, 'n_fil', 0, 0, .56, C, (.54, .48, .88), {}),                            # le fil traverse la rivière entière
 (64.8, 67.0, 'n_traverse', 0, 0, 1, C, (.51, .5, .92), {}),                          # vingt-cinq mètres
 (67.0, 69.2, 'n_riviere', 0, 0, 1, (.5, .5, .90), C, {}),                            # la plus grande toile connue
 (69.2, 71.9, 'n_dos', 0, (0, 59), 1, (.5, .5, .90), (.48, .52, .80), {}),            # une araignée de deux centimètres
 (71.9, 75.6, 'n_tisse', 0, 0, .70, (.5, .5, .90), C, {}),                            # trois semaines pour une étagère
 (75.6, 77.9, 'n_traverse', 8, 0, 1, (.47, .54, .76), (.53, .54, .72), {}),           # à l'envers
 (77.9, 81.9, 'n_macro', 0, 0, .68, C, (.5, .53, .88), {}),                           # la soie la plus résistante jamais mesurée
 (81.9, 85.0, 'n_choc', 4, 0, .85, C, (.56, .46, .86), {}),                           # elle encaisse plus d'énergie
 (85.0, 87.4, 'n_macro', 12, 0, .9, (.52, .55, .74), (.52, .60, .68), {}),            #
 (87.4, 90.0, 'n_choc', 24, 0, .75, (.62, .40, .66), (.62, .38, .60), {}),            #
 (90.0, 93.1, 'n_tisse', 0, 0, .85, C, (.45, .56, .80), {}),                          # si on fabriquait un gilet
 (93.1, 96.6, 'n_dessous', 0, 0, .75, (.45, .47, .72), (.45, .47, .64), {}),          # beaucoup de Nadine
 (96.6, 99.7, 'n_face', 0, (0, 59), 1, C, (.5, .53, .80), {}),                        # et beaucoup de courage
 (99.7, 101.9, 'n_riviere', 0, 0, 1, C, (.5, .53, .92), {}),                          # pourquoi au-dessus de l'eau
 (101.9, 104.2, 'n_large', 0, 0, 1, C, (.5, .5, .90), {}),                            # l'autoroute des insectes
 (104.2, 108.7, 'n_insectes', 0, 0, .56, C, (.51, .5, .90), {}),                      # libellules, éphémères, moucherons
 (108.7, 112.0, 'n_repas', 0, 0, .78, C, (.5, .52, .90), {}),                         # le restaurant au péage
 (112.0, 114.0, 'n_insectes', 12, 0, 1, (.56, .52, .74), (.58, .53, .70), {}),        # les moucherons ont vu un pont
 (114.0, 116.9, 'n_repas', 6, 0, .8, (.5, .60, .76), (.5, .64, .68), {}),             # un plateau-repas
 (116.9, 119.6, 'n_ecorce', 0, (0, 59), 1, C, (.53, .5, .88), {}),                    # découverte en 2009
 (119.6, 121.6, 'n_dos', 30, (0, 59), 1, C, (.5, .5, .92), {}),                       # Charles Darwin
 (121.6, 125.7, 'n_riviere', 0, 0, .62, (.52, .5, .80), (.5, .5, .985), {}),          # cent cinquante ans après son livre
 (125.7, 127.1, 'n_large', 0, 0, 1, (.52, .5, .90), (.52, .5, .86), {}),              # pendant des siècles
 (127.1, 129.5, 'n_traverse', 0, 0, 1, C, (.52, .52, .88), {}),                       # elle a tendu des ponts
 (129.5, 132.7, 'n_dessous', 0, 0, .8, (.5, .5, .88), C, {}),                         # personne n'avait levé la tête
 (132.7, 134.0, 'n_toile', 0, (0, 59), 1, (.5, .5, .84), (.5, .5, .80), {}),          # deux centimètres
 (134.0, 136.0, 'n_fil', 8, 0, 1, (.5, .5, .92), C, {}),                              # vingt-cinq mètres de pont
 (136.0, 139.8, 'n_face', 0, (0, 59), 1, (.5, .53, .82), C, {})]                      # et vous, cette semaine ?
T = [(11.5, 13.0, 'N° 4', ''), (13.1, 17.6, 'NADINE', 'Araignée de Darwin  ·  Madagascar'), (18.9, 20.8, '2 CENTIMÈTRES', 'le corps, sans les pattes'), (65.0, 66.9, '25 MÈTRES', 'd’une rive à l’autre'), (78.9, 81.8, 'LA PLUS RÉSISTANTE', 'des soies jamais mesurées'), (117.1, 119.4, '2009', 'découverte par la science')]
MUSIQUES = [('Investigations', 11.2, 34.0, .08), ('Spy Glass', 37.0, 59.8, .08), ('Wallpaper', 65.0, 77.6, .08), ('Local Forecast - Elevator', 99.6, 116.7, .08), ('Pamgaea', 117.0, 139.6, .08)]
ACTION = [('Chase', 24, 0.0, 6.2, -23, 0), ('Volatile Reaction', 24, 58.9, 66.0, -23, 0), ('Hitman', 52, 77.7, 92.0, -23, 0)]
SANS_POUSSIERE = ('n_large', 'n_riviere', 'n_fil', 'n_dessous', 'n_insectes')
BOUCLE = {}
def besoin():
    N = {}
    for a, b, p, d, m, v, *_ in S:
        n = round(b * 24) - round(a * 24); N[p] = max(N.get(p, -1), m[1] if isinstance(m, tuple) else int(d + (n + 1) * v))
    return N
if __name__ == '__main__':
    N = besoin(); print(N); print('TOTAL', sum(N.values()) + len(N), '| plans', len(N), '| continuité', all(abs(x[1] - y[0]) < 1e-6 for x, y in zip(S, S[1:])), '| fin', S[-1][1] == FIN, '| doublons', [x[2] for x, y in zip(S, S[1:]) if x[2] == y[2]])
