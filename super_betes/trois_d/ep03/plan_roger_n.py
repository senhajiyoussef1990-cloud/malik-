# Découpage de Roger, version documentaire (mêmes conventions que plan_gilbert_n)
DOSSIER = 'ep03_les_costauds'; FIN = 119.6
V = [('s3_00', 3.6), ('s3_01', 31.9), ('s3_02', 51.5), ('s3_03', 66.9), ('s3_04', 85.8), ('s3_05', 105.6)]
C = (.5, .5, .985)
S = [
 (0.0, 3.6, 'r_arrive', 0, 0, 1, C, (.52, .51, .90), dict(noir=1)),            # action sans parole : il marche vers la bouse
 (3.6, 7.0, 'r_grimpe', 0, 0, 1, C, (.48, .48, .88), {}),                      # il vient de trouver une bouse toute fraîche
 (7.0, 9.9, 'r_mange', 0, 1, 1, C, (.52, .53, .86), {}),                       # le plus beau jour de sa vie
 (9.9, 14.4, 'r_face', 0, 1, 1, C, (.50, .48, .82), {}),                       # numéro trois, je vous présente Roger
 (14.4, 18.7, 'r_profil', 0, 0, .9, C, (.54, .54, .90), {}),                   # scarabée noir d'un centimètre
 (18.7, 21.0, 'r_cornes', 0, 1, 1, C, (.52, .46, .88), {}),                    # deux cornes sur la tête
 (21.0, 24.2, 'r_dessus', 0, 1, 1, C, (.51, .49, .84), {}),                    # il vit dans les bouses de vache
 (24.2, 27.6, 'r_face', 20, 1, 1, (.50, .50, .66), (.50, .52, .58), {}),       # oui, volontairement ; personne ne l'a forcé
 (27.6, 31.7, 'r_arrive', 22, 0, .68, (.56, .54, .80), (.58, .54, .72), {}),   # il a choisi la plus fraîche
 (31.7, 35.3, 'r_profil', 30, 0, .7, (.55, .55, .68), (.58, .55, .74), {}),    # pas de boule
 (35.3, 38.8, 'r_creuse', 0, 0, 1, C, (.52, .52, .86), {}),                    # il creuse des tunnels sous les bouses
 (38.8, 40.9, 'r_oeuf', 0, 1, 1, C, (.56, .52, .84), {}),                      # madame pond ses oeufs
 (40.9, 44.6, 'r_larve', 0, 1, 1, C, (.50, .49, .86), {}),                     # les bébés mangent la bouse
 (44.6, 47.5, 'r_oeuf', 30, 1, 1, (.64, .52, .64), (.62, .54, .72), {}),       # une maison avec le frigo intégré
 (47.5, 51.0, 'r_larve', 14, 1, 1, (.44, .36, .58), (.43, .34, .50), {}),      # pas trop regardant sur le menu
 (51.0, 54.9, 'r_entre', 0, 0, 1, C, (.50, .54, .90), {}),                     # un tunnel, ça se défend ; un rival entre
 (54.9, 57.7, 'r_duel', 0, 0, 1, C, (.49, .54, .90), {}),                      # corne contre corne
 (57.7, 59.7, 'r_duel', 48, 0, 1, (.45, .56, .58), (.44, .56, .54), {}),       # le combat se passe sous terre
 (59.7, 62.2, 'r_ejecte', 0, 0, 1, C, (.48, .52, .90), {}),                    # le perdant se fait éjecter dehors
 (62.2, 66.1, 'r_sort', 0, 1, 1, C, (.50, .54, .82), {}),                      # catch sous une bouse : il garde l'entrée
 (66.1, 70.2, 'r_tire', 0, 0, 1, C, (.52, .52, .92), {}),                      # on a mesuré sa force
 (70.2, 73.2, 'r_tire2', 0, 0, 1, C, (.50, .52, .90), {}),                     # attachés à du poids
 (73.2, 75.7, 'r_tire', 50, 0, .7, (.44, .60, .60), (.43, .60, .56), {}),      # jusqu'à ce qu'il lâche
 (75.7, 79.0, 'r_tire2', 24, 0, .75, (.44, .58, .66), (.46, .56, .72), {}),    # 1141 fois son poids
 (79.0, 82.2, 'r_cornes', 20, 1, 1, (.46, .50, .74), (.50, .48, .84), {}),     # l'insecte le plus fort jamais mesuré
 (82.2, 85.9, 'r_tire', 14, 0, .95, (.54, .50, .84), C, {}),                   # six autobus pleins
 (85.9, 89.3, 'r_faible', 0, 1, 1, C, (.50, .52, .90), {}),                    # au régime
 (89.3, 92.0, 'r_dessus', 30, 1, 1, (.50, .50, .70), (.49, .50, .64), {}),     # pendant quelques jours
 (92.0, 95.1, 'r_faible', 34, 1, 1, (.50, .56, .64), (.52, .58, .58), {}),     # tout faibles
 (95.1, 98.2, 'r_tire2', 8, 0, .9, (.50, .50, .88), (.52, .52, .80), {}),      # le plus fort du monde
 (98.2, 101.4, 'r_mange', 12, 1, 1, (.50, .56, .72), (.52, .58, .64), {}),     # uniquement s'il mange sa bouse
 (101.4, 105.2, 'r_faible', 10, 1, 1, (.52, .52, .92), (.55, .55, .80), {}),   # les légumes, ça ne marche pas pour tout le monde
 (105.2, 107.8, 'r_face', 44, 1, 1, (.50, .46, .74), (.50, .47, .82), {}),     # un champion
 (107.8, 110.1, 'r_tire', 40, 0, 1, (.50, .54, .76), (.49, .54, .70), {}),     # plus de mille fois son poids
 (110.1, 112.4, 'r_sort', 20, 1, 1, (.48, .56, .66), (.48, .55, .72), {}),     # il défend sa famille
 (112.4, 115.4, 'r_profil', 8, 0, .9, C, (.52, .52, .92), {}),                 # il n'est que troisième
 (115.4, 119.6, 'r_grimpe', 0, 0, .8, (.44, .52, .82), C, {})]                 # quelqu'un de beaucoup plus petit l'attend
T = [(10.0, 11.4, 'N° 3', ''), (12.5, 14.3, 'ROGER', 'Bousier taureau  ·  Europe'), (16.0, 18.6, 'UN CENTIMÈTRE', ''), (76.0, 78.9, '1141 FOIS SON POIDS', 'insecte le plus fort jamais mesuré'), (83.4, 85.7, 'SIX AUTOBUS PLEINS', 'à notre échelle')]
MUSIQUES = [('Thatched Villagers', 0.0, 50.6, .085), ('Mining by Moonlight', 85.0, 119.4, .085)]
ACTION = [('Volatile Reaction', 24, 51.4, 62.6, -21, 0), ('Stormfront', 32, 66.2, 85.6, -22, 0)]
BOUCLE = dict(r_face=71, r_dessus=71, r_oeuf=71, r_faible=71, r_mange=47, r_cornes=47, r_larve=47, r_sort=47)
def besoin():
    N = {}
    for a, b, p, d, m, v, *_ in S: n = round(b * 24) - round(a * 24); N[p] = max(N.get(p, -1), m[1] if isinstance(m, tuple) else -1 if m == 1 else int(d + (n + 1) * v))
    return N
if __name__ == '__main__':
    N = besoin(); N = {p: max(n, BOUCLE.get(p, 0)) for p, n in N.items()}; print(N); print('TOTAL', sum(N.values()) + len(N), '| plans', len(N), '| continuité', all(abs(x[1] - y[0]) < 1e-6 for x, y in zip(S, S[1:])), '| fin', S[-1][1] == FIN)
    print('cadres identiques à la suite :', [x[0] for x, y in zip(S, S[1:]) if x[2] == y[2] and abs(x[7][2] - y[6][2]) < .15])
