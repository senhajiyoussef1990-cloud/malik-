# Découpage de Fabrice, version documentaire (mêmes conventions que plan_jessica_n)
DOSSIER = 'ep03_les_costauds'; FIN = 106.5
V = [('s5_00', 3.5), ('s5_01', 30.4), ('s5_02', 42.2), ('s5_03', 60.2), ('s5_04', 78.4), ('s5_05', 92.0)]
C = (.5, .5, .985)
S = [
 (0.0, 3.6, 'f_marche', 0, 0, 1, C, (.50, .50, .92), {}),
 (3.6, 5.6, 'f_toilette', 0, 0, 1, C, (.52, .50, .92), {}),                                   # séance de musculation
 (5.6, 7.7, 'f_miette', 0, 0, 1, C, (.52, .50, .92), {}),                                     # une miette
 (7.7, 11.0, 'f_miette', 50, 0, 1, (.56, .48, .74), (.58, .47, .68), {}),                     # non, deux miettes ; frimeur
 (11.0, 14.4, 'f_porte', 0, 0, 1, C, (.52, .50, .93), {}),                                    # numéro cinq
 (14.4, 17.0, 'f_gros', 0, 0, 1, C, (.51, .49, .92), {}),                                     # est une fourmi
 (17.0, 20.3, 'f_dome', 0, 0, 1, C, (.50, .47, .84), {}),                                     # en forme de dôme
 (20.3, 23.1, 'f_colonne', 0, 0, 1, C, (.51, .50, .92), {}),                                  # des milliers de collègues
 (23.1, 26.2, 'f_face', 0, 0, 1, C, (.50, .52, .90), {}),                                     # dans le transport, sans camion
 (26.2, 28.3, 'f_feuille', 0, 0, 1, C, (.52, .50, .92), {}),                                  # pas de permis, pas de pause
 (28.3, 30.4, 'f_rencontre', 0, 0, 1, C, (.50, .50, .90), {}),                                # pas de syndicat
 (30.4, 32.7, 'f_leve', 6, 0, 1, C, (.52, .50, .92), {}),                                     # costaudes
 (32.7, 33.95, 'f_porte', 30, 0, 1, (.60, .47, .70), (.63, .47, .68), {}),                    # des graines
 (33.95, 34.75, 'f_feuille', 34, 0, 1, (.60, .48, .74), (.63, .48, .73), {}),                 # des feuilles
 (34.75, 37.5, 'f_insecte', 0, 0, 1, C, (.51, .50, .90), {}),                                 # des insectes beaucoup plus lourds
 (37.5, 40.1, 'f_colonne', 20, 0, 1, (.56, .56, .72), (.60, .54, .66), {}),                   # plus de choses en une journée
 (40.1, 42.0, 'f_dome', 30, 0, 1, (.44, .55, .60), (.46, .53, .52), {}),
 (42.0, 45.4, 'f_cou2', 0, 0, 1, C, (.52, .52, .88), {}),                                     # où était le secret
 (45.4, 48.8, 'f_suspend', 0, 0, 1, C, (.49, .47, .90), {}),                                  # une expérience un peu cruelle
 (48.8, 53.0, 'f_pendu', 0, 0, 1, C, (.50, .50, .92), {}),                                    # de plus en plus vite
 (53.0, 55.0, 'f_cou', 0, 0, 1, C, (.51, .50, .90), {}),                                      # tirer sur leur cou
 (55.0, 57.7, 'f_rencontre', 20, 0, 1, (.40, .49, .78), (.42, .49, .72), {}),                 # c'était pour la science
 (57.7, 60.1, 'f_gros', 24, 0, 1, (.56, .47, .84), (.58, .46, .76), {}),                      # la fourmi n'a rien signé
 (60.1, 63.3, 'f_tire', 0, 0, 1, C, (.49, .50, .92), {}),                                     # le cou a tenu, encore
 (63.3, 65.7, 'f_tire', 77, 0, 1, (.52, .49, .70), (.54, .49, .66), {}),                      # et encore
 (65.7, 69.3, 'f_leve', 30, 0, 1, (.50, .50, .94), (.54, .47, .80), {}),                      # trois mille à cinq mille fois
 (69.3, 71.0, 'f_insecte', 30, 0, 1, (.62, .50, .66), (.64, .50, .62), {}),
 (71.0, 73.0, 'f_cou', 40, 0, 1, (.52, .50, .92), (.54, .50, .80), {}),                       # toute sa force passe par là
 (73.0, 76.3, 'f_cou2', 18, 0, 1, (.52, .47, .86), (.55, .44, .76), {}),                      # l'attache entre la tête qui porte
 (76.3, 78.3, 'f_porte', 26, 0, 1, (.42, .60, .74), (.46, .60, .72), {}),                     # et le corps qui marche
 (78.3, 82.8, 'f_suspend', 0, 0, 1, (.49, .47, .94), (.48, .55, .82), {}),                    # suspendre par la tête
 (82.8, 85.3, 'f_pendu', 14, 0, 1, (.52, .50, .86), (.52, .56, .76), {}),                     # un camion attaché aux pieds
 (85.3, 88.4, 'f_toilette', 14, 0, 1, (.54, .50, .90), (.57, .50, .80), {}),                  # on ne va pas tester
 (88.4, 91.8, 'f_face', 18, 0, 1, (.50, .50, .84), (.51, .52, .74), {}),                      # il n'avait rien demandé
 (91.8, 94.4, 'f_marche', 40, 0, 1, (.52, .50, .84), (.55, .50, .80), {}),                    # pas de salle de sport
 (94.4, 97.6, 'f_cou', 14, 0, 1, (.50, .50, .84), C, {}),                                     # une articulation parfaitement dessinée
 (97.6, 101.1, 'f_colonne', 0, 0, 1, (.44, .44, .76), (.48, .47, .90), {}),                   # des robots plus forts
 (101.1, 106.5, 'f_rentre', 0, 0, 1, C, (.52, .50, .84), {})]                                 # rentrer chez lui avec sa graine
T = [(11.5, 13.0, 'N° 5', ''), (13.1, 16.6, 'FABRICE', "Fourmi des bois  ·  Amérique du Nord"), (20.4, 22.8, 'DES MILLIERS', 'de collègues dans le même dôme'), (65.9, 69.1, '3 000 À 5 000 FOIS', "son poids : ce que son cou supporte"), (73.4, 76.1, 'LE COU', "l'attache entre la tête et le corps")]
MUSIQUES = [('Fluffing a Duck', 0.0, 42.0, .08), ('Sneaky Adventure', 42.4, 78.0, .08), ('Hillbilly Swing', 78.4, 106.3, .08)]
ACTION = [('Movement Proposition', 4, 48.7, 53.2, -21, 0), ('Volatile Reaction', 24, 60.0, 69.6, -21, 0)]
BOUCLE = {}
def besoin():
    N = {}
    for a, b, p, d, m, v, *_ in S: n = round(b * 24) - round(a * 24); N[p] = max(N.get(p, -1), m[1] if isinstance(m, tuple) else int(d + (n + 1) * v))
    return N
if __name__ == '__main__':
    N = besoin(); print(N); print('TOTAL', sum(N.values()) + len(N), '| plans', len(N), '| continuité', all(abs(x[1] - y[0]) < 1e-6 for x, y in zip(S, S[1:])), '| fin', S[-1][1] == FIN)
