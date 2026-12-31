# Découpage de Didier, version documentaire (mêmes conventions que plan_rocky_n)
DOSSIER = 'ep04_les_batisseurs'; FIN = 134.3
V = [('s6_00', 3.6), ('s6_01', 36.1), ('s6_02', 53.8), ('s6_03', 74.5), ('s6_04', 96.5), ('s6_05', 115.3)]
C = (.5, .5, .985)
S = [
 (0.0, 3.6, 'd_nage', 0, 0, .82, C, (.51, .5, .92), {}),                              # (sans voix) il ramène une branche
 (3.6, 6.3, 'd_fuite', 0, 0, .9, C, (.50, .52, .92), {}),                             # ce petit bruit d'eau qui coule
 (6.3, 8.9, 'd_ecoute', 0, (0, 59), 1, C, (.52, .48, .90), {}),                       # moi non plus… mais Didier, si
 (8.9, 11.3, 'd_barrage', 0, 0, 1, C, (.48, .49, .93), {}),                           # ça le rend fou
 (11.3, 14.5, 'd_ronge', 0, 0, .9, C, (.52, .47, .90), {}),                           # numéro 6, je vous présente Didier
 (14.5, 16.6, 'd_lac', 0, 0, 1, C, (.49, .5, .92), {}),                               # Didier est un castor
 (16.6, 18.7, 'd_traine', 8, 0, 1, C, (.51, .5, .92), {}),                            # une vingtaine de kilos
 (18.7, 21.2, 'd_queue', 0, 0, 1, C, (.52, .53, .90), {}),                            # queue en forme de raquette
 (21.2, 23.3, 'd_dents', 0, 0, 1, C, (.53, .52, .88), {}),                            # dents orange
 (23.3, 25.4, 'd_gros', 6, 0, 1, C, (.54, .5, .90), {}),                              # pas un manque d'hygiène
 (25.4, 29.2, 'd_dents', 0, 0, .70, (.57, .54, .72), (.58, .54, .62), {}),            # du fer dans les dents
 (29.2, 32.6, 'd_queue', 6, 0, .68, (.48, .56, .74), (.50, .56, .80), {}),            # sourire en métal, queue de raquette
 (32.6, 36.0, 'd_ecoute', 24, (0, 59), 1, (.56, .46, .72), (.57, .44, .64), {}),      # dessiné par un comité
 (36.0, 38.7, 'd_barrage', 0, 0, .92, (.52, .5, .93), (.54, .5, .85), {}),            # bloquer les rivières
 (38.7, 40.7, 'd_arbre', 26, 0, 1, C, (.51, .5, .97), {}),                            # coupe des arbres
 (40.7, 42.0, 'd_traine', 28, 0, 1, (.50, .5, .92), (.51, .5, .88), {}),              # les traîne dans l'eau
 (42.0, 44.4, 'd_pose', 0, 0, 1, C, (.52, .52, .92), {}),                             # colle le tout avec de la boue
 (44.4, 47.1, 'd_lac', 8, 0, .75, (.56, .56, .72), (.58, .57, .64), {}),              # pas de plan, pas de devis
 (47.1, 49.7, 'd_pose', 26, 0, .72, (.55, .52, .82), (.57, .54, .74), {}),            # chantier jamais fini
 (49.7, 51.2, 'd_bouchee', 0, 0, 0, C, (.52, .52, .93), {}),                          # comme ma cuisine
 (51.2, 53.6, 'd_nage', 12, 0, 1, (.52, .5, .80), (.55, .5, .74), {}),                # lui au moins il travaille
 (53.6, 55.4, 'd_canards', 0, 0, 1, C, (.51, .5, .92), {}),                           # rire
 (55.4, 58.0, 'd_fuite', 6, 0, .85, (.45, .45, .72), (.46, .55, .72), {}),            # le bruit de l'eau qui coule
 (58.0, 61.7, 'd_ecoute', 0, (0, 59), .9, (.52, .5, .92), (.55, .47, .82), {}),       # haut-parleur, bruit de ruisseau
 (61.7, 64.6, 'd_pose', 0, 0, 1, (.52, .5, .90), (.54, .53, .80), {}),                # recouvert de branches et de boue
 (64.6, 67.4, 'd_bouchee', 0, 0, 0, (.48, .5, .85), (.50, .54, .72), {}),             # ne supporte pas les fuites
 (67.4, 69.3, 'd_gros', 0, 0, 1, (.52, .5, .92), (.55, .5, .84), {}),                 # même…
 (69.3, 71.6, 'd_final', 0, (0, 59), 1, C, (.51, .47, .88), {}),                      # Didier, si tu nous regardes
 (71.6, 74.3, 'd_ecoute', 30, (0, 59), .95, (.57, .43, .62), (.58, .42, .54), {}),    # tu as attaqué…
 (74.3, 76.2, 'd_ronge', 8, 0, 1, (.52, .5, .90), (.55, .48, .82), {}),               # pourquoi tout ce travail
 (76.2, 78.8, 'd_lac', 0, 0, .95, (.50, .54, .90), (.47, .46, .82), {}),              # le barrage crée un lac
 (78.8, 83.7, 'd_hutte', 0, 0, .52, C, (.51, .49, .86), {}),                          # au milieu, la hutte
 (83.7, 86.2, 'd_plonge', 4, 0, 1, C, (.50, .5, .92), {}),                            # l'entrée est sous l'eau
 (86.2, 88.4, 'd_sous', 0, 0, 1, C, (.52, .5, .94), {}),                              # les loups peuvent frapper
 (88.4, 91.4, 'd_entree', 0, 0, 1, C, (.53, .5, .88), {}),                            # personne n'ouvre
 (91.4, 94.2, 'd_chambre', 0, (0, 51), 1, C, (.51, .5, .90), {}),                     # maison avec piscine
 (94.2, 96.4, 'd_plonge', 14, 0, .95, (.50, .52, .82), (.48, .52, .78), {}),          # la piscine est dans l'entrée
 (96.4, 98.5, 'd_chambre', 20, (0, 51), .95, (.54, .46, .70), (.55, .45, .62), {}),   # ça va trop loin
 (98.5, 102.0, 'd_sat', 0, 0, 0, (.30, .52, .46), (.66, .47, .46), {}),               # le long du barrage
 (102.0, 104.1, 'd_lac', 0, 0, 1, (.55, .66, .62), (.52, .66, .60), {}),              # 850 mètres
 (104.1, 107.3, 'd_sat', 0, 0, 0, (.50, .50, .72), (.50, .50, .985), {}),             # images satellites
 (107.3, 110.8, 'd_barrage', 6, 0, .66, (.60, .52, .74), (.55, .51, .82), {}),        # retrouver le chantier
 (110.8, 115.1, 'd_traine', 0, 0, .58, (.52, .49, .84), (.55, .49, .74), {}),         # permis de construire
 (115.1, 117.5, 'd_gros', 6, 0, .9, C, (.53, .5, .92), {}),                           # pas un génie
 (117.5, 119.6, 'd_fuite', 4, 0, 1, (.52, .55, .84), (.50, .48, .84), {}),            # réagit au bruit de l'eau
 (119.6, 122.9, 'd_lac', 2, 0, .74, (.52, .48, .80), (.50, .5, .94), {}),             # crée des lacs, des marais
 (122.9, 124.5, 'd_grenouille', 0, 0, 1, C, (.51, .5, .92), {}),                      # des maisons pour des centaines
 (124.5, 126.0, 'd_canards', 8, 0, 1, (.52, .5, .82), (.53, .5, .76), {}),            # d'autres espèces
 (126.0, 129.4, 'd_hutte', 8, 0, .62, (.50, .5, .82), (.50, .5, .92), {}),            # il a construit un village
 (129.4, 134.3, 'd_final', 0, (0, 59), .9, (.52, .48, .90), (.51, .5, .985), {})]     # couper le bruit… l'ambition
T = [(11.4, 13.0, 'N° 6', ''), (13.2, 16.4, 'DIDIER', 'Castor du Canada  ·  rivières d’Amérique du Nord'), (16.9, 18.6, '20 KILOS', 'environ'), (26.4, 29.0, 'DU FER', 'dans l’émail des dents'), (101.2, 104.0, '850 MÈTRES', 'le plus long barrage de castors connu')]
MUSIQUES = [('Thatched Villagers', 11.0, 36.0, .08), ('Fig Leaf Rag', 42.2, 53.6, .08), ('Sneaky Snitch', 55.6, 74.3, .08), ('Bossa Antigua', 76.0, 96.4, .08), ('Carefree', 115.0, 134.0, .08)]
ACTION = [('Scheming Weasel faster', 4, 0.0, 9.0, -23, 0), ('Run Amok', 8, 36.0, 42.2, -23, 0), ('Movement Proposition', 24, 98.2, 111.0, -23, 0)]
SANS_POUSSIERE = ('d_sat', 'd_lac', 'd_sous', 'd_entree')
BOUCLE = {}
def besoin():
    N = {}
    for a, b, p, d, m, v, *_ in S:
        n = round(b * 24) - round(a * 24); N[p] = max(N.get(p, -1), m[1] if isinstance(m, tuple) else int(d + (n + 1) * v))
    return N
if __name__ == '__main__':
    N = besoin(); print(N); print('TOTAL', sum(N.values()) + len(N), '| plans', len(N), '| continuité', all(abs(x[1] - y[0]) < 1e-6 for x, y in zip(S, S[1:])), '| fin', S[-1][1] == FIN, '| doublons', [x[2] for x, y in zip(S, S[1:]) if x[2] == y[2]])
