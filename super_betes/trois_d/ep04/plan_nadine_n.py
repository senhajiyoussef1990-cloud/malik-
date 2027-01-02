# Découpage de Nadine, version documentaire (mêmes conventions que plan_didier_n)
DOSSIER = 'ep04_les_batisseurs'; FIN = 139.8
V = [('s4_00', 3.6), ('s4_01', 34.1), ('s4_02', 59.9), ('s4_03', 77.9), ('s4_04', 99.75), ('s4_05', 117.0)]
C = (.5, .5, .985)
S = [
 (0.0, 3.6, 'n_choc', 0, 0, .78, C, (.51, .49, .91), {}),                             # (sans voix) une libellule frappe la toile, qui tient
 (3.6, 6.0, 'n_face', 0, 0, 1, C, (.49, .51, .90), {}),                          # Nadine regarde la rivière
 (6.0, 9.2, 'n_large', 0, 0, .8, (.51, .49, .91), C, {}),                              # vingt-cinq mètres de large
 (9.2, 11.4, 'n_lance', 0, 0, 1, C, (.51, .49, .91), {}),                              # je vais tendre un fil
 (11.4, 14.8, 'n_toile', 0, 0, 1, C, (.49, .51, .90), {}),                        # numéro quatre, Nadine
 (14.8, 18.7, 'n_riviere', 0, 0, .65, (.51, .49, .91), C, {}),                         # une araignée de Madagascar
 (18.7, 20.9, 'n_tisse', 0, 0, 1, C, (.51, .49, .91), {}),                             # deux centimètres
 (20.9, 22.3, 'n_dos', 0, 0, 1, C, (.49, .51, .90), {}),                          # brune
 (22.3, 25.0, 'n_ecorce', 0, 0, 1, (.51, .49, .91), C, {}),                       # un bout d'écorce
 (25.0, 26.4, 'n_face2', 0, 0, 1, C, (.51, .49, .91), {}),          # pas de quoi crier
 (26.4, 28.6, 'n_insectes', 0, 0, 1, C, (.49, .51, .90), {}),                          # sauf si on est un moustique
 (28.6, 31.4, 'n_toile2', 0, 0, 1, (.51, .49, .91), C, {}),        # ou moi
 (31.4, 34.0, 'n_dos2', 0, 0, 1, C, (.51, .49, .91), {}),         # un choix de vie
 (34.0, 37.0, 'n_dessous', 0, 0, .9, C, (.49, .51, .90), {}),                          # des toiles au-dessus des rivières
 (37.0, 39.4, 'n_large2', 0, 0, 1, (.51, .49, .91), C, {}),               # elle ne nage pas
 (39.4, 41.9, 'n_ecorce2', 0, 0, 1, C, (.51, .49, .91), {}),        # elle ne vole pas
 (41.9, 44.9, 'n_lance2', 0, 0, .82, C, (.49, .51, .90), {}),                           # elle lance un fil dans le vent
 (44.9, 47.4, 'n_accroche', 0, 0, 1, (.51, .49, .91), C, {}),                          # qu'il s'accroche en face
 (47.4, 49.8, 'n_lance3', 0, 0, .95, C, (.51, .49, .91), {}),            # de la pêche à la ligne
 (49.8, 52.2, 'n_fil', 0, 0, 1, C, (.49, .51, .90), {}),                               # à l'envers
 (52.2, 54.9, 'n_face3', 0, 0, 1, (.51, .49, .91), C, {}),           # c'est tout son plan
 (54.9, 56.4, 'n_fil2', 0, 0, 1, C, (.51, .49, .91), {}),               # et espérer
 (56.4, 58.3, 'n_accroche2', 0, 0, 1, C, (.49, .51, .90), {}),          # et ça marche
 (58.3, 59.9, 'n_toile3', 0, 0, 1, (.51, .49, .91), C, {}),           # c'est vexant
 (59.9, 64.8, 'n_fil3', 0, 0, .56, C, (.51, .49, .91), {}),                            # le fil traverse la rivière entière
 (64.8, 67.0, 'n_traverse', 0, 0, 1, C, (.49, .51, .90), {}),                          # vingt-cinq mètres
 (67.0, 69.2, 'n_riviere2', 0, 0, 1, (.51, .49, .91), C, {}),                            # la plus grande toile connue
 (69.2, 71.9, 'n_dos3', 0, 0, 1, C, (.51, .49, .91), {}),            # une araignée de deux centimètres
 (71.9, 75.6, 'n_tisse2', 0, 0, .70, C, (.49, .51, .90), {}),                            # trois semaines pour une étagère
 (75.6, 77.9, 'n_traverse2', 0, 0, 1, (.51, .49, .91), C, {}),           # à l'envers
 (77.9, 81.9, 'n_macro', 0, 0, .68, C, (.51, .49, .91), {}),                           # la soie la plus résistante jamais mesurée
 (81.9, 85.0, 'n_choc2', 0, 0, .85, C, (.49, .51, .90), {}),                           # elle encaisse plus d'énergie
 (85.0, 87.4, 'n_macro2', 0, 0, .9, (.51, .49, .91), C, {}),            #
 (87.4, 90.0, 'n_choc3', 0, 0, .75, C, (.51, .49, .91), {}),            #
 (90.0, 93.1, 'n_tisse3', 0, 0, .85, C, (.49, .51, .90), {}),                          # si on fabriquait un gilet
 (93.1, 96.6, 'n_dessous2', 0, 0, .75, (.51, .49, .91), C, {}),          # beaucoup de Nadine
 (96.6, 99.7, 'n_face4', 0, 0, 1, C, (.51, .49, .91), {}),                        # et beaucoup de courage
 (99.7, 101.9, 'n_riviere3', 0, 0, 1, C, (.49, .51, .90), {}),                          # pourquoi au-dessus de l'eau
 (101.9, 104.2, 'n_large3', 0, 0, 1, (.51, .49, .91), C, {}),                            # l'autoroute des insectes
 (104.2, 108.7, 'n_insectes2', 0, 0, .56, C, (.51, .49, .91), {}),                      # libellules, éphémères, moucherons
 (108.7, 112.0, 'n_repas', 0, 0, .78, C, (.49, .51, .90), {}),                         # le restaurant au péage
 (112.0, 114.0, 'n_insectes3', 0, 0, 1, (.51, .49, .91), C, {}),        # les moucherons ont vu un pont
 (114.0, 116.9, 'n_repas2', 0, 0, .8, C, (.51, .49, .91), {}),             # un plateau-repas
 (116.9, 119.6, 'n_ecorce3', 0, 0, 1, C, (.49, .51, .90), {}),                    # découverte en 2009
 (119.6, 121.6, 'n_dos4', 0, 0, 1, (.51, .49, .91), C, {}),                       # Charles Darwin
 (121.6, 125.7, 'n_riviere4', 0, 0, .62, C, (.51, .49, .91), {}),          # cent cinquante ans après son livre
 (125.7, 127.1, 'n_large4', 0, 0, 1, C, (.49, .51, .90), {}),              # pendant des siècles
 (127.1, 129.5, 'n_traverse3', 0, 0, 1, (.51, .49, .91), C, {}),                       # elle a tendu des ponts
 (129.5, 132.7, 'n_dessous3', 0, 0, .8, C, (.51, .49, .91), {}),                         # personne n'avait levé la tête
 (132.7, 134.0, 'n_toile4', 0, 0, 1, C, (.49, .51, .90), {}),          # deux centimètres
 (134.0, 136.0, 'n_fil4', 0, 0, 1, (.51, .49, .91), C, {}),                              # vingt-cinq mètres de pont
 (136.0, 139.8, 'n_face5', 0, 0, 1, C, (.51, .49, .91), {})]                      # et vous, cette semaine ?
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
