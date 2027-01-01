# Découpage de Didier, version documentaire (mêmes conventions que plan_rocky_n)
DOSSIER = 'ep04_les_batisseurs'; FIN = 134.3
V = [('s6_00', 3.6), ('s6_01', 36.1), ('s6_02', 53.8), ('s6_03', 74.5), ('s6_04', 96.5), ('s6_05', 115.3)]
C = (.5, .5, .985)
S = [
 (0.0, 3.6, 'd_nage', 0, 0, 1, C, (.51, .49, .91), {}),   # (sans voix) il ramène une branche
 (3.6, 6.3, 'd_fuite', 0, 0, 1, C, (.49, .51, .90), {}),   # ce petit bruit d'eau qui coule
 (6.3, 8.9, 'd_ecoute', 0, 0, 1, (.51, .49, .91), C, {}),   # moi non plus… mais Didier, si
 (8.9, 11.3, 'd_barrage', 0, 0, 1, C, (.51, .49, .91), {}),   # ça le rend fou
 (11.3, 14.5, 'd_ronge', 0, 0, 1, C, (.49, .51, .90), {}),   # numéro 6, je vous présente Didier
 (14.5, 16.6, 'd_lac', 0, 0, 1, (.51, .49, .91), C, {}),   # Didier est un castor
 (16.6, 18.7, 'd_traine', 0, 0, 1, C, (.51, .49, .91), {}),   # une vingtaine de kilos
 (18.7, 21.2, 'd_queue', 0, 0, 1, C, (.49, .51, .90), {}),   # queue en forme de raquette
 (21.2, 23.3, 'd_dents', 0, 0, 1, (.51, .49, .91), C, {}),   # dents orange
 (23.3, 25.4, 'd_gros', 0, 0, 1, C, (.51, .49, .91), {}),   # pas un manque d'hygiène
 (25.4, 29.2, 'd_dents2', 0, 0, 1, C, (.49, .51, .90), {}),   # du fer dans les dents
 (29.2, 32.6, 'd_queue2', 0, 0, 1, (.51, .49, .91), C, {}),   # sourire en métal, queue de raquette
 (32.6, 36.0, 'd_ecoute2', 0, 0, 1, C, (.51, .49, .91), {}),   # dessiné par un comité
 (36.0, 38.7, 'd_barrage2', 0, 0, 1, C, (.49, .51, .90), {}),   # bloquer les rivières
 (38.7, 40.7, 'd_arbre', 0, 0, 1, (.51, .49, .91), C, {}),   # coupe des arbres
 (40.7, 42.0, 'd_traine2', 0, 0, 1, C, (.51, .49, .91), {}),   # les traîne dans l'eau
 (42.0, 44.4, 'd_pose', 0, 0, 1, C, (.49, .51, .90), {}),   # colle le tout avec de la boue
 (44.4, 47.1, 'd_lac2', 0, 0, 1, (.51, .49, .91), C, {}),   # pas de plan, pas de devis
 (47.1, 49.7, 'd_pose2', 0, 0, 1, C, (.51, .49, .91), {}),   # chantier jamais fini
 (49.7, 51.2, 'd_pose4', 0, 0, 1, C, (.51, .49, .91), {}),   # comme ma cuisine
 (51.2, 53.6, 'd_nage2', 0, 0, 1, (.51, .49, .91), C, {}),   # lui au moins il travaille
 (53.6, 55.4, 'd_canards', 0, 0, 1, C, (.51, .49, .91), {}),   # rire
 (55.4, 58.0, 'd_fuite2', 0, 0, 1, C, (.49, .51, .90), {}),   # le bruit de l'eau qui coule
 (58.0, 61.7, 'd_ecoute3', 0, 0, 1, (.51, .49, .91), C, {}),   # haut-parleur, bruit de ruisseau
 (61.7, 64.6, 'd_pose3', 0, 0, 1, C, (.51, .49, .91), {}),   # recouvert de branches et de boue
 (64.6, 67.4, 'd_bouchee', 0, 0, 0, (.50, .48, .84), (.50, .52, .97), {}),   # ne supporte pas les fuites
 (67.4, 69.3, 'd_gros2', 0, 0, 1, (.51, .49, .91), C, {}),   # même…
 (69.3, 71.6, 'd_final', 0, 0, 1, C, (.51, .49, .91), {}),   # Didier, si tu nous regardes
 (71.6, 74.3, 'd_ecoute4', 0, 0, 1, C, (.49, .51, .90), {}),   # tu as attaqué…
 (74.3, 76.2, 'd_ronge2', 0, 0, 1, (.51, .49, .91), C, {}),   # pourquoi tout ce travail
 (76.2, 78.8, 'd_lac3', 0, 0, 1, C, (.51, .49, .91), {}),   # le barrage crée un lac
 (78.8, 83.7, 'd_hutte', 0, 0, 1, C, (.49, .51, .90), {}),   # au milieu, la hutte
 (83.7, 86.2, 'd_plonge', 0, 0, 1, (.51, .49, .91), C, {}),   # l'entrée est sous l'eau
 (86.2, 88.4, 'd_sous', 0, 0, 1, C, (.51, .49, .91), {}),   # les loups peuvent frapper
 (88.4, 91.4, 'd_entree', 0, 0, 1, C, (.49, .51, .90), {}),   # personne n'ouvre
 (91.4, 94.2, 'd_chambre', 0, 0, 1, (.51, .49, .91), C, {}),   # maison avec piscine
 (94.2, 96.4, 'd_plonge2', 0, 0, 1, C, (.51, .49, .91), {}),   # la piscine est dans l'entrée
 (96.4, 98.5, 'd_chambre2', 0, 0, 1, C, (.49, .51, .90), {}),   # ça va trop loin
 (98.5, 102.0, 'd_sat', 0, 0, 0, (.30, .52, .52), (.66, .47, .50), {}),   # le long du barrage
 (102.0, 104.1, 'd_lac4', 0, 0, 1, C, (.51, .49, .91), {}),   # 850 mètres
 (104.1, 107.3, 'd_sat2', 0, 0, 0, (.50, .50, .70), (.50, .50, .985), {}),   # images satellites
 (107.3, 110.8, 'd_barrage3', 0, 0, 1, (.51, .49, .91), C, {}),   # retrouver le chantier
 (110.8, 115.1, 'd_traine3', 0, 0, 1, C, (.51, .49, .91), {}),   # permis de construire
 (115.1, 117.5, 'd_gros3', 0, 0, 1, C, (.49, .51, .90), {}),   # pas un génie
 (117.5, 119.6, 'd_fuite3', 0, 0, 1, (.51, .49, .91), C, {}),   # réagit au bruit de l'eau
 (119.6, 122.9, 'd_lac5', 0, 0, 1, C, (.51, .49, .91), {}),   # crée des lacs, des marais
 (122.9, 124.5, 'd_grenouille', 0, 0, 1, C, (.49, .51, .90), {}),   # des maisons pour des centaines
 (124.5, 126.0, 'd_canards2', 0, 0, 1, (.51, .49, .91), C, {}),   # d'autres espèces
 (126.0, 129.4, 'd_hutte2', 0, 0, 1, C, (.51, .49, .91), {}),   # il a construit un village
 (129.4, 134.3, 'd_final2', 0, 0, 1, C, (.49, .51, .90), {}),   # couper le bruit… l'ambition
]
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
