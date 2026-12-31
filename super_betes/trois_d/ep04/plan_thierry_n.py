# Découpage de Thierry, version documentaire (mêmes conventions que plan_nadine_n)
DOSSIER = 'ep04_les_batisseurs'; FIN = 142.4
V = [('s2_00', 3.6), ('s2_01', 33.2), ('s2_02', 55.2), ('s2_03', 74.9), ('s2_04', 95.7), ('s2_05', 114.5)]
C = (.5, .5, .985)
S = [
 (0.0, 3.6, 't_danse', 0, 0, .74, C, (.5, .5, .90), {}),                              # (sans voix) il danse, plume bleue au bec
 (3.6, 6.7, 't_gros', 0, (0, 59), 1, C, (.51, .48, .88), {}),                         # Thierry, tu danses pour qui, là ?
 (6.7, 8.5, 't_seul', 0, (0, 59), 1, C, (.5, .5, .94), {}),                           # il n'y a personne
 (8.5, 11.4, 't_danse', 10, 0, .8, (.44, .54, .72), (.45, .53, .64), {}),             # il répète, c'est mignon
 (11.4, 14.9, 't_pose', 0, 0, .74, C, (.49, .52, .90), {}),                           # numéro deux, voici Thierry
 (14.9, 17.9, 't_branche', 0, (0, 59), 1, C, (.5, .46, .88), {}),                     # un jardinier satiné
 (17.9, 20.1, 't_allee', 0, 0, 1, C, (.5, .5, .92), {}),                              # un oiseau d'Australie
 (20.1, 22.7, 't_branche', 14, (0, 59), 1, (.48, .42, .74), (.47, .40, .64), {}),     # noir avec des reflets bleus
 (22.7, 25.0, 't_gros', 24, (0, 59), 1, (.57, .40, .66), (.59, .38, .54), {}),        # des yeux violets
 (25.0, 29.5, 't_pose', 4, 0, .56, (.44, .56, .72), (.45, .55, .80), {}),             # il le sait
 (29.5, 33.1, 't_flaque', 0, 0, .72, C, (.52, .52, .88), {}),                         # se recoiffe dans les flaques
 (33.1, 35.4, 't_construit', 0, 0, 1, C, (.5, .51, .92), {}),                         # il construit une allée
 (35.4, 37.7, 't_allee', 8, 0, 1, (.5, .48, .86), (.5, .5, .76), {}),                 # deux murets bien droits
 (37.7, 40.9, 't_construit', 14, 0, .62, (.46, .54, .76), (.47, .53, .68), {}),       # ce n'est pas une maison
 (40.9, 44.0, 't_seul', 10, (0, 59), 1, (.5, .52, .80), (.48, .55, .70), {}),         # ce n'est pas un nid non plus
 (44.0, 46.4, 't_allee', 0, 0, 1, (.5, .52, .70), (.5, .54, .64), {}),                # une garçonnière
 (46.4, 49.2, 't_femelle', 0, (0, 59), 1, C, (.5, .5, .88), {}),                      # séduire les dames
 (49.2, 52.6, 't_danse', 6, 0, .7, (.5, .52, .86), C, {}),                            # on parle de ça pour toute la famille
 (52.6, 55.2, 't_gros', 0, (0, 59), 1, (.54, .44, .80), (.55, .42, .74), {}),         # restez calmes
 (55.2, 59.0, 't_tresor', 0, 0, .64, C, (.5, .5, .92), {}),                           # de la déco
 (59.0, 62.7, 't_objets', 0, 0, .62, (.42, .54, .84), (.40, .56, .74), {}),           # plumes, fleurs
 (62.7, 65.6, 't_tresor', 14, 0, .66, (.60, .60, .66), (.62, .62, .58), {}),          # baies bleues, et quand il en trouve
 (65.6, 69.0, 't_objets', 6, 0, .68, C, (.48, .52, .88), {}),                         # bouchons, pailles, stylos
 (69.0, 71.4, 't_gros', 30, (0, 59), 1, (.57, .42, .72), (.57, .41, .66), {}),        # il ne sait pas ce qu'est un stylo
 (71.4, 74.8, 't_objets', 14, 0, .56, (.44, .58, .68), (.43, .60, .60), {}),          # mais il est bleu
 (74.8, 77.1, 't_peint', 0, 0, 1, C, (.49, .5, .92), {}),                             # il fait même de la peinture
 (77.1, 78.7, 't_fruit', 0, 0, 1, C, (.49, .48, .92), {}),                            # il mâche des fruits
 (78.7, 81.8, 't_peint', 6, 0, .72, (.42, .46, .70), (.41, .46, .62), {}),            # un bout d'écorce comme un pinceau
 (81.8, 84.6, 't_construit', 28, 0, .5, (.48, .50, .84), C, {}),                      # il repeint ses murs
 (84.6, 88.1, 't_peint', 0, 0, .7, (.44, .47, .60), (.45, .48, .70), {}),             # un des rares oiseaux qui utilise un outil
 (88.1, 91.3, 't_pose', 8, 0, .66, C, (.52, .5, .86), {}),                            # la décoration intérieure
 (91.3, 93.4, 't_fruit', 8, 0, .95, (.46, .44, .74), (.46, .43, .68), {}),            # pas de mains
 (93.4, 95.6, 't_tresor', 0, 0, 1, (.52, .54, .86), (.54, .57, .74), {}),             # mais un nuancier
 (95.6, 98.1, 't_branche', 0, (0, 59), 1, (.48, .43, .84), (.47, .41, .72), {}),      # un côté sombre
 (98.1, 101.7, 't_allee', 0, 0, .66, C, (.5, .51, .90), {}),                          # le voisin a une plus belle allée
 (101.7, 103.5, 't_vole', 4, 0, 1, C, (.48, .5, .94), {}),                            # il vole ses décorations
 (103.5, 107.9, 't_demolit', 0, 0, .56, C, (.5, .52, .86), {}),                       # il démolit ses murs
 (107.9, 109.4, 't_vole', 8, 0, 1, (.42, .54, .74), (.40, .54, .72), {}),             # c'est sans pitié
 (109.4, 111.2, 't_gros', 0, (0, 59), 1, C, (.5, .49, .92), {}),                      # un oiseau magnifique
 (111.2, 114.5, 't_demolit', 10, 0, .62, (.52, .52, .74), (.53, .50, .64), {}),       # la mentalité du voisin
 (114.5, 118.1, 't_femelle', 0, (0, 59), 1, (.5, .50, .86), (.5, .46, .74), {}),      # une femelle passe
 (118.1, 119.7, 't_seul', 0, (0, 59), 1, C, (.5, .5, .95), {}),                       # elle inspecte
 (119.7, 123.7, 't_duo', 0, 0, .62, C, (.49, .5, .90), {}),                           # elle observe la danse
 (123.7, 127.1, 't_part', 0, 0, .72, C, (.52, .49, .94), {}),                         # elle s'en va
 (127.1, 129.2, 't_construit', 0, 0, 1, (.5, .51, .92), C, {}),                       # Thierry recommencera demain
 (129.2, 131.8, 't_duo', 8, 0, .8, (.34, .55, .66), (.34, .54, .60), {}),             # il a du goût
 (131.8, 134.7, 't_tresor', 0, 0, .8, C, (.51, .54, .84), {}),                        # encore plein de bouchons
 (134.7, 137.4, 't_gros', 20, (0, 59), 1, (.55, .43, .76), (.56, .42, .66), {}),      # Thierry, si tu nous regardes
 (137.4, 139.6, 't_flaque', 14, 0, .8, (.5, .5, .84), (.5, .5, .78), {}),             # ce n'est peut-être pas la déco
 (139.6, 142.4, 't_seul', 0, (0, 59), 1, (.5, .53, .86), C, {})]                      # c'est peut-être toi
T = [(11.5, 13.2, 'N° 2', ''), (13.4, 17.7, 'THIERRY', 'Jardinier satiné  ·  est de l’Australie'), (22.8, 24.9, 'YEUX VIOLETS', ''), (59.1, 62.5, 'TOUT EN BLEU', 'plumes, fleurs, baies, bouchons'), (85.0, 88.0, 'UN OUTIL', 'un pinceau d’écorce')]
MUSIQUES = [('Smooth Lovin', 11.2, 33.0, .08), ('Local Forecast - Elevator', 37.6, 55.0, .08), ('Quirky Dog', 57.0, 74.6, .08), ('Fluffing a Duck', 76.0, 95.0, .08), ('Bossa Antigua', 114.6, 142.2, .08)]
ACTION = [('Hep Cats', 8, 0.0, 9.0, -23, 0), ('Hitman', 52, 95.6, 114.2, -23, 0)]
SANS_POUSSIERE = ()
BOUCLE = {}
def besoin():
    N = {}
    for a, b, p, d, m, v, *_ in S:
        n = round(b * 24) - round(a * 24); N[p] = max(N.get(p, -1), m[1] if isinstance(m, tuple) else int(d + (n + 1) * v))
    return N
if __name__ == '__main__':
    N = besoin(); print(N); print('TOTAL', sum(N.values()) + len(N), '| plans', len(N), '| continuité', all(abs(x[1] - y[0]) < 1e-6 for x, y in zip(S, S[1:])), '| fin', S[-1][1] == FIN, '| doublons', [x[2] for x, y in zip(S, S[1:]) if x[2] == y[2]])
