# Découpage de Fabrice, version documentaire (mêmes conventions que plan_jessica_n)
DOSSIER = 'ep03_les_costauds'; FIN = 106.5
V = [('s5_00', 3.5), ('s5_01', 30.4), ('s5_02', 42.2), ('s5_03', 60.2), ('s5_04', 78.4), ('s5_05', 92.0)]
C = (.5, .5, .985)
S = [
 (0.0, 3.6, 'f_marche', 0, 0, 1, C, (.50, .50, .92), {}),
 (3.6, 5.6, 'f_leve', 4, 0, 1, C, (.52, .50, .92), {}),                                       # séance de musculation
 (5.6, 7.7, 'f_miette', 0, 0, 1, C, (.52, .50, .92), {}),                                     # une miette
 (7.7, 10.6, 'f_miette', 50, 0, 1, (.56, .48, .74), (.58, .47, .68), {}),                     # non, deux miettes ; frimeur
 (10.6, 14.1, 'f_porte', 0, 0, 1, C, (.52, .50, .93), {}),                                    # numéro cinq
 (14.1, 16.8, 'f_gros', 0, 0, 1, C, (.51, .49, .92), {}),                                     # est une fourmi
 (16.8, 19.8, 'f_dome', 0, 0, 1, C, (.50, .47, .84), {}),                                     # en forme de dôme
 (19.8, 22.9, 'f_colonne', 0, 0, 1, C, (.51, .50, .92), {}),                                  # des milliers de collègues
 (22.9, 26.0, 'f_porte', 8, 0, 1, (.52, .48, .78), (.58, .47, .72), {}),                      # dans le transport, sans camion
 (26.0, 28.2, 'f_feuille', 0, 0, 1, C, (.52, .50, .92), {}),                                  # pas de permis, pas de pause
 (28.2, 30.4, 'f_rencontre', 0, 0, 1, C, (.50, .50, .90), {}),                                # pas de syndicat
 (30.4, 32.7, 'f_tire', 0, 0, 1, (.47, .49, .80), (.49, .49, .74), {}),                       # costaudes
 (32.7, 33.95, 'f_gros', 30, 0, 1, (.60, .46, .80), (.61, .46, .77), {}),                     # des graines
 (33.95, 34.75, 'f_feuille', 34, 0, 1, (.60, .48, .74), (.63, .48, .73), {}),                 # des feuilles
 (34.75, 37.5, 'f_insecte', 0, 0, 1, C, (.51, .50, .90), {}),                                 # des insectes beaucoup plus lourds
 (37.5, 40.1, 'f_colonne', 12, 0, 1, (.56, .56, .72), (.60, .54, .66), {}),                   # plus de choses en une journée
 (40.1, 42.0, 'f_dome', 26, 0, 1, (.44, .55, .60), (.46, .53, .52), {}),
 (42.0, 45.4, 'f_cou2', 0, 0, 1, C, (.52, .52, .88), {}),                                     # où était le secret
 (45.4, 48.8, 'f_suspend', 0, (0, 48), 1, C, (.49, .47, .90), {}),                            # une expérience un peu cruelle
 (48.8, 53.0, 'f_pendu', 0, 0, 1, C, (.50, .50, .92), {}),                                    # de plus en plus vite
 (53.0, 55.0, 'f_cou', 0, 0, 1, C, (.51, .50, .90), {}),                                      # tirer sur leur cou
 (55.0, 57.7, 'f_rencontre', 18, (16, 60), 1, (.40, .49, .78), (.42, .49, .72), {}),          # c'était pour la science
 (57.7, 60.1, 'f_marche', 20, 0, 1, (.52, .52, .80), (.55, .52, .76), {}),                    # la fourmi n'a rien signé
 (60.1, 63.2, 'f_tire', 0, 0, 1, C, (.49, .50, .92), {}),                                     # le cou a tenu, encore
 (63.2, 65.4, 'f_tire', 74, 0, 1, (.52, .49, .70), (.54, .49, .66), {}),                      # et encore
 (65.4, 69.0, 'f_leve', 4, 0, 1, (.50, .50, .94), (.54, .47, .80), {}),                       # trois mille à cinq mille fois
 (69.0, 71.0, 'f_insecte', 16, 0, 1, (.62, .50, .66), (.64, .50, .62), {}),
 (71.0, 73.0, 'f_cou', 24, 0, 1, (.52, .50, .92), (.54, .50, .80), {}),                       # toute sa force passe par là
 (73.0, 76.3, 'f_cou2', 3, 0, 1, (.52, .47, .86), (.55, .44, .76), {}),                       # l'attache entre la tête qui porte
 (76.3, 78.3, 'f_porte', 26, 0, 1, (.42, .60, .74), (.46, .60, .72), {}),                     # et le corps qui marche
 (78.3, 82.2, 'f_suspend', 10, (0, 48), 1, (.49, .47, .94), (.48, .55, .82), {}),             # suspendre par la tête
 (82.2, 85.3, 'f_pendu', 14, 0, 1, (.52, .50, .86), (.52, .56, .76), {}),                     # un camion attaché aux pieds
 (85.3, 87.9, 'f_gros', 0, 0, 1, (.52, .48, .84), (.54, .47, .76), {}),                       # on ne va pas tester
 (87.9, 91.4, 'f_rencontre', 30, (16, 60), 1, (.60, .50, .84), (.60, .50, .74), {}),          # il n'avait rien demandé
 (91.4, 94.4, 'f_leve', 16, 0, 1, (.46, .50, .82), (.52, .48, .78), {}),                      # pas de salle de sport
 (94.4, 97.6, 'f_cou', 0, 0, 1, (.50, .50, .84), C, {}),                                      # une articulation parfaitement dessinée
 (97.6, 101.1, 'f_colonne', 0, 0, 1, (.44, .44, .76), (.48, .47, .90), {}),                   # des robots plus forts
 (101.1, 106.5, 'f_rentre', 0, 0, 1, C, (.52, .50, .84), {})]                                 # rentrer chez lui avec sa graine
T = [(11.5, 12.9, 'N° 5', ''), (13.1, 16.6, 'FABRICE', "Fourmi des bois  ·  Amérique du Nord"), (20.0, 22.6, 'DES MILLIERS', 'de collègues dans le même dôme'), (65.7, 68.8, '3 000 À 5 000 FOIS', "son poids : ce que son cou supporte"), (73.4, 76.1, 'LE COU', "l'attache entre la tête et le corps")]
MUSIQUES = [('Fluffing a Duck', 0.0, 42.0, .08), ('Sneaky Adventure', 42.4, 78.0, .08), ('Hillbilly Swing', 78.4, 106.3, .08)]
ACTION = [('Movement Proposition', 4, 48.7, 53.2, -21, 0), ('Volatile Reaction', 24, 60.0, 69.6, -21, 0)]
BOUCLE = {}
def besoin():
    N = {}
    for a, b, p, d, m, v, *_ in S: n = round(b * 24) - round(a * 24); N[p] = max(N.get(p, -1), m[1] if isinstance(m, tuple) else int(d + (n + 1) * v))
    return N
if __name__ == '__main__':
    N = besoin(); print(N); print('TOTAL', sum(N.values()) + len(N), '| plans', len(N), '| continuité', all(abs(x[1] - y[0]) < 1e-6 for x, y in zip(S, S[1:])), '| fin', S[-1][1] == FIN)
