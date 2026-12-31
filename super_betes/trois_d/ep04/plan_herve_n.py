# Découpage d'Hervé, version documentaire (mêmes conventions que plan_paulette_n)
DOSSIER = 'ep04_les_batisseurs'; FIN = 127.8
V = [('s1_00', 3.6), ('s1_01', 33.1), ('s1_02', 59.2), ('s1_03', 74.9), ('s1_04', 87.6), ('s1_05', 108.1)]
C = (.5, .5, .985)
S = [
 (0.0, 3.6, 'h_sillon', 0, 0, .85, C, (.50, .5, .90), {}),                            # (sans voix) il laboure le sable
 (3.6, 6.6, 'h_gonfle', 0, 0, 1, C, (.5, .5, .92), {}),                               # Hervé, dégonfle-toi
 (6.6, 9.4, 'h_face', 0, (0, 59), 1, C, (.5, .51, .90), {}),                          # l'architecture, pas les ballons
 (9.4, 13.2, 'h_rosace', 0, 0, .78, C, (.5, .53, .88), {}),                           # numéro 1, le chef-d'œuvre
 (13.2, 16.3, 'h_profil', 0, 0, .9, C, (.5, .5, .90), {}),                            # je vous présente Hervé
 (16.3, 18.5, 'h_face', 24, (0, 59), 1, (.5, .52, .82), (.5, .53, .76), {}),          # un poisson-globe
 (18.5, 20.5, 'h_rasant', 0, 0, 1, C, (.48, .5, .90), {}),                            # douze centimètres
 (20.5, 22.4, 'h_ventre', 0, 0, 1, C, (.47, .52, .88), {}),                           # gris, des taches blanches
 (22.4, 26.1, 'h_profil', 4, 0, .82, (.52, .5, .80), (.5, .5, .88), {}),              # le moins impressionnant
 (26.1, 29.6, 'h_crete', 0, 0, .8, C, (.52, .48, .88), {}),                           # c'est exprès
 (29.6, 32.6, 'h_face', 8, (0, 59), 1, C, (.5, .52, .84), {}),                        # faites-moi confiance
 (32.6, 36.6, 'h_ventre', 8, 0, .8, C, (.52, .5, .88), {}),                           # ni mains, ni pattes
 (36.6, 39.8, 'h_sillon', 8, 0, .8, (.44, .52, .76), (.45, .53, .68), {}),          # son ventre et ses nageoires
 (39.8, 43.0, 'h_neuf', 0, 0, .8, C, (.5, .5, .90), {}),                              # il se couche et nage en ligne droite
 (43.0, 45.7, 'h_ventre', 20, 0, .9, (.45, .54, .74), (.45, .55, .66), {}),           # en battant des nageoires
 (45.7, 48.6, 'h_sillon', 16, 0, .8, C, (.48, .5, .88), {}),                          # ça creuse un sillon
 (48.6, 52.2, 'h_etape1', 0, 0, .75, C, (.5, .51, .88), {}),                          # des dizaines de fois
 (52.2, 55.4, 'h_etape2', 0, 0, .75, C, (.5, .51, .90), {}),                          # dans toutes les directions
 (55.4, 57.2, 'h_etape1', 24, 0, 1, (.5, .52, .76), (.5, .53, .70), {}),              # n'importe quoi
 (57.2, 59.1, 'h_neuf', 30, 0, 1, (.52, .5, .78), (.53, .5, .72), {}),                # vu de près aussi
 (59.1, 61.2, 'h_etape2', 16, 0, 1, (.5, .52, .84), (.5, .52, .90), {}),              # au bout d'une semaine
 (61.2, 65.0, 'h_zenith', 0, 0, .72, (.5, .5, .90), C, {}),                           # une rosace parfaite de deux mètres
 (65.0, 67.0, 'h_rasant', 14, 0, .95, C, (.46, .5, .88), {}),                         # des cercles, des rayons
 (67.0, 70.5, 'h_rosace', 0, 0, .8, (.5, .55, .74), (.5, .53, .92), {}),              # les plongeurs
 (70.5, 72.3, 'h_face', 30, (0, 59), 1, C, (.5, .51, .92), {}),                       # c'était Hervé
 (72.3, 74.7, 'h_zenith', 20, 0, .9, (.5, .5, .70), (.5, .5, .62), {}),               # les extraterrestres vexés
 (74.7, 78.4, 'h_crete', 6, 0, .8, (.46, .53, .78), (.48, .52, .90), {}),             # le sens du détail
 (78.4, 82.0, 'h_coquille', 0, 0, .8, C, (.51, .53, .88), {}),                        # des petits morceaux de coquillage
 (82.0, 84.8, 'h_ventre', 0, 0, .8, (.55, .5, .84), (.57, .49, .76), {}),             # il n'a même pas de mains
 (84.8, 87.5, 'h_coquille', 12, 0, .8, (.5, .55, .74), (.5, .56, .68), {}),           # une fourmi dans la mousse d'un café
 (87.5, 89.5, 'h_rosace', 20, 0, 1, (.5, .56, .80), (.5, .57, .74), {}),              # évidemment
 (89.5, 93.6, 'h_femelle', 0, 0, .72, C, (.5, .51, .88), {}),                         # une femelle : elle vient, elle inspecte
 (93.6, 95.4, 'h_crete', 28, 0, 1, C, (.52, .5, .92), {}),                            # si l'œuvre lui plaît
 (95.4, 97.9, 'h_ponte', 0, 0, .9, C, (.5, .52, .88), {}),                            # elle pond au centre
 (97.9, 99.6, 'h_rasant', 24, 0, 1, (.5, .5, .80), (.47, .5, .76), {}),               # elle s'en va
 (99.6, 103.6, 'h_garde', 0, 0, .72, C, (.52, .53, .86), {}),                         # il reste seul pour garder les œufs
 (103.6, 105.4, 'h_femelle', 22, 0, 1, (.45, .52, .74), (.45, .53, .68), {}),         # elle prend l'œuvre
 (105.4, 108.0, 'h_garde', 14, 0, .9, (.46, .49, .74), (.46, .48, .66), {}),          # elle laisse l'artiste
 (108.0, 111.4, 'h_profil', 0, 0, .85, C, (.51, .5, .88), {}),                        # il ne garde rien
 (111.4, 114.8, 'h_courant', 0, 0, .95, C, (.5, .51, .92), {}),                       # le courant efface son œuvre
 (114.8, 117.4, 'h_face', 12, (0, 59), 1, C, (.5, .51, .88), {}),                     # pour la femelle suivante
 (117.4, 120.1, 'h_neuf', 4, 0, 1, (.5, .52, .88), C, {}),                            # un sable tout neuf
 (120.1, 123.0, 'h_sillon', 0, 0, .9, (.46, .52, .84), (.46, .53, .76), {}),          # douze centimètres
 (123.0, 125.2, 'h_etape2', 4, 0, .9, (.5, .52, .92), C, {}),                         # sans mains et sans diplôme
 (125.2, 127.8, 'h_rosace', 6, 0, .8, (.5, .53, .90), C, {})]                         # le plus grand artiste de la mer
T = [(10.2, 11.7, 'N° 1', ''), (14.0, 17.9, 'HERVÉ', 'Poisson-globe à taches blanches  ·  Japon'), (18.7, 20.4, '12 CENTIMÈTRES', 'du museau à la queue'), (61.6, 64.9, '2 MÈTRES DE LARGE', 'une semaine de travail')]
MUSIQUES = [('Local Forecast - Elevator', 13.2, 32.4, .08), ('Investigations', 33.0, 58.6, .08), ('Wallpaper', 67.0, 87.4, .08), ('Pamgaea', 88.6, 107.6, .08), ('Spy Glass', 114.8, 127.6, .08)]
ACTION = [('Chase', 24, 0.0, 6.3, -23, 0), ('Volatile Reaction', 24, 59.0, 66.4, -23, 0), ('Hitman', 52, 108.2, 115.0, -23, 0)]
SANS_POUSSIERE = tuple(sorted({s[2] for s in S}))
BOUCLE = {}
def besoin():
    N = {}
    for a, b, p, d, m, v, *_ in S:
        n = round(b * 24) - round(a * 24); N[p] = max(N.get(p, -1), m[1] if isinstance(m, tuple) else int(d + (n + 1) * v))
    return N
if __name__ == '__main__':
    N = besoin(); print(N); print('TOTAL', sum(N.values()) + len(N), '| plans', len(N), '| continuité', all(abs(x[1] - y[0]) < 1e-6 for x, y in zip(S, S[1:])), '| fin', S[-1][1] == FIN, '| doublons', [x[2] for x, y in zip(S, S[1:]) if x[2] == y[2]])
