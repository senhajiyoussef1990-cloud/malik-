# Découpage de Paulette, version documentaire (mêmes conventions que plan_nadine_n)
DOSSIER = 'ep04_les_batisseurs'; FIN = 142.9
V = [('s3_00', 3.6), ('s3_01', 31.6), ('s3_02', 55.3), ('s3_03', 77.5), ('s3_04', 100.9), ('s3_05', 125.5)]
C = (.5, .5, .985)
S = [
 (0.0, 3.6, 'p_defile', 0, 0, .80, C, (.51, .5, .88), {}),                            # (sans voix) des ouvrières chargées de terre défilent
 (3.6, 6.5, 'p_fiere', 0, (0, 59), 1, C, (.5, .5, .92), {}),                          # Paulette pose devant sa tour
 (6.5, 9.2, 'p_profil', 0, 0, .9, C, (.52, .5, .90), {}),                             # cinq millimètres
 (9.2, 12.0, 'p_tour', 0, 0, .9, C, (.5, .49, .92), {}),                              # huit mètres
 (12.0, 15.5, 'p_face', 0, (0, 59), 1, C, (.5, .5, .90), {}),                         # numéro trois, Paulette
 (15.5, 18.3, 'p_defile', 8, 0, .9, (.55, .5, .76), (.57, .5, .70), {}),              # une termite ouvrière
 (18.3, 20.2, 'p_profil', 14, 0, 1, (.42, .5, .74), (.44, .5, .80), {}),              # blanche, toute molle
 (20.2, 22.8, 'p_nodule', 0, 0, .8, C, (.5, .5, .92), {}),                            # quelques millimètres
 (22.8, 25.4, 'p_face', 20, (0, 59), 1, (.48, .53, .78), (.48, .54, .70), {}),        # aveugle
 (25.4, 28.3, 'p_tour', 6, 0, .85, (.5, .47, .84), C, {}),                            # pour une architecte
 (28.3, 31.4, 'p_fiere', 30, (0, 59), 1, (.42, .58, .74), (.42, .60, .66), {}),       # je ne juge pas
 (31.4, 34.5, 'p_foule', 0, 0, .85, C, (.5, .5, .90), {}),                            # elles sont des millions
 (34.5, 36.5, 'p_pose', 0, 0, 1, C, (.52, .5, .92), {}),                              # de la terre et de la salive
 (36.5, 40.4, 'p_girafe', 0, 0, .72, C, (.52, .5, .88), {}),                          # la taille d'une girafe
 (40.4, 42.8, 'p_foule', 12, 0, .9, (.46, .5, .74), (.44, .5, .68), {}),              # sans plan, sans chef
 (42.8, 44.7, 'p_face', 0, (0, 59), 1, (.5, .5, .90), (.5, .52, .82), {}),            # sans même se voir
 (44.7, 47.4, 'p_pose', 8, 0, 1, (.55, .5, .80), (.57, .5, .74), {}),                 # chacune pose sa boulette
 (47.4, 50.4, 'p_tour', 0, 0, .9, (.49, .45, .70), (.5, .47, .92), {}),               # un gratte-ciel
 (50.4, 53.1, 'p_profil', 0, 0, .85, C, (.54, .5, .84), {}),                          # sans plan
 (53.1, 55.1, 'p_foule', 0, 0, 1, (.56, .52, .70), (.58, .52, .64), {}),              # le supermarché
 (55.1, 57.6, 'p_coupe', 0, 0, .9, C, (.5, .5, .92), {}),                             # le plus fort, c'est l'intérieur
 (57.6, 60.7, 'p_tunnel', 0, 0, .9, C, (.5, .5, .93), {}),                            # des tunnels où circule l'air
 (60.7, 64.2, 'p_soir', 0, 0, .72, C, (.49, .49, .90), {}),                           # le vent, la chaleur du soleil
 (64.2, 67.0, 'p_trous', 0, 0, .8, C, (.5, .5, .90), {}),                             # la ventilation intégrée
 (67.0, 69.6, 'p_coupe', 8, 0, .9, (.44, .52, .72), (.46, .52, .78), {}),             # l'immeuble qui respire
 (69.6, 72.6, 'p_tunnel', 6, 0, .85, (.48, .5, .80), (.5, .5, .90), {}),              # avant le ventilateur
 (72.6, 75.6, 'p_defile', 0, 0, .85, C, (.46, .5, .84), {}),                          # la seule ouvrière du bâtiment
 (75.6, 77.4, 'p_trous', 20, 0, .9, (.30, .56, .58), (.29, .57, .50), {}),            # aux trous
 (77.4, 79.6, 'p_foule', 24, 0, .75, C, (.5, .5, .92), {}),                           # pourquoi autant d'efforts
 (79.6, 82.5, 'p_jardin', 0, 0, .8, C, (.5, .5, .90), {}),                            # pour le jardin
 (82.5, 84.8, 'p_nodule', 0, 0, .9, (.60, .48, .74), (.62, .47, .66), {}),            # elle cultive des champignons
 (84.8, 87.2, 'p_bois', 0, 0, .95, C, (.53, .5, .90), {}),                            # du bois mâché
 (87.2, 89.1, 'p_jardin', 20, 0, .8, (.38, .46, .66), (.38, .45, .60), {}),           # les champignons digèrent
 (89.1, 92.0, 'p_nodule', 6, 0, .8, (.44, .5, .80), (.48, .5, .72), {}),              # les termites mangent les champignons
 (92.0, 95.9, 'p_jardin', 0, 0, .62, (.52, .5, .92), C, {}),                          # agricultrice depuis des millions d'années
 (95.9, 97.8, 'p_bois', 14, 0, .9, (.52, .5, .74), (.54, .5, .68), {}),               # sans tracteur
 (97.8, 100.7, 'p_face', 4, (0, 59), 1, C, (.5, .53, .80), {}),                       # sans se plaindre
 (100.7, 103.4, 'p_coupe', 0, 0, .9, (.5, .52, .80), (.5, .62, .64), {}),             # tout en bas
 (103.4, 107.9, 'p_reine', 0, 0, .62, C, (.5, .5, .86), {}),                          # la reine, énorme
 (107.9, 112.2, 'p_ponte', 0, 0, .66, C, (.50, .52, .88), {}),                        # des milliers d'œufs par jour
 (112.2, 114.0, 'p_pose', 16, 0, 1, (.5, .5, .88), (.52, .5, .82), {}),               # construit la tour
 (114.0, 115.4, 'p_jardin', 24, 0, .9, (.58, .54, .78), (.58, .54, .74), {}),         # cultive le jardin
 (115.4, 117.8, 'p_reine', 10, 0, .9, (.60, .58, .56), (.62, .59, .50), {}),          # nourrit la reine
 (117.8, 120.6, 'p_ponte', 14, 0, .7, (.58, .42, .72), (.60, .40, .66), {}),          # ne se lève jamais
 (120.6, 123.1, 'p_reine', 0, 0, .8, (.44, .48, .72), (.42, .47, .64), {}),           # je ne dirai pas
 (123.1, 125.2, 'p_face', 26, (0, 59), 1, (.5, .52, .84), (.5, .52, .90), {}),        # mon producteur
 (125.2, 128.8, 'p_trous', 0, 0, .7, (.5, .5, .80), C, {}),                           # des architectes s'en sont inspirés
 (128.8, 132.0, 'p_tunnel', 0, 0, .8, (.46, .46, .74), (.45, .45, .66), {}),          # aérer sans climatisation
 (132.0, 134.7, 'p_soir', 8, 0, .85, (.48, .47, .84), C, {}),                         # jamais vu son chef-d'œuvre
 (134.7, 138.5, 'p_girafe', 6, 0, .66, (.44, .47, .74), (.45, .48, .84), {}),         # des cours à des ingénieurs
 (138.5, 142.9, 'p_fiere', 0, (0, 59), 1, (.44, .55, .80), C, {})]                    # la facture
T = [(7.6, 9.1, '5 MILLIMÈTRES', 'une ouvrière'), (10.3, 11.9, '8 MÈTRES', 'la tour'), (12.1, 13.4, 'N° 3', ''), (13.5, 17.6, 'PAULETTE', 'Termite champignonniste  ·  savanes d’Afrique'), (108.1, 111.8, 'DES MILLIERS D’ŒUFS', 'chaque jour, pendant des années')]
MUSIQUES = [('Investigations', 12.0, 31.3, .08), ('Local Forecast - Elevator', 34.6, 54.8, .08), ('Pamgaea', 57.6, 77.2, .08), ('Wallpaper', 79.4, 100.4, .08), ('Spy Glass', 107.8, 125.0, .08), ('Pamgaea', 125.4, 142.7, .08)]
ACTION = [('Chase', 24, 0.0, 6.3, -23, 0), ('Volatile Reaction', 24, 30.9, 35.6, -23, 0), ('Hitman', 52, 100.9, 107.6, -23, 0)]
SANS_POUSSIERE = ('p_tour', 'p_girafe', 'p_soir', 'p_fiere')
BOUCLE = {}
def besoin():
    N = {}
    for a, b, p, d, m, v, *_ in S:
        n = round(b * 24) - round(a * 24); N[p] = max(N.get(p, -1), m[1] if isinstance(m, tuple) else int(d + (n + 1) * v))
    return N
if __name__ == '__main__':
    N = besoin(); print(N); print('TOTAL', sum(N.values()) + len(N), '| plans', len(N), '| continuité', all(abs(x[1] - y[0]) < 1e-6 for x, y in zip(S, S[1:])), '| fin', S[-1][1] == FIN, '| doublons', [x[2] for x, y in zip(S, S[1:]) if x[2] == y[2]])
