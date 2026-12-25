# Découpage de Monique le tisserin républicain, version documentaire (mêmes conventions que plan_gilbert_n)
DOSSIER = 'ep04_les_batisseurs'; FIN = 133.7
V = [('s5_00', 3.6), ('s5_01', 34.81), ('s5_02', 64.19), ('s5_03', 88.55), ('s5_04', 111.77)]
C = (.5, .5, .985); ACTION = []
S = [
 (0.0, 3.6, 'm_vol', 0, 0, 1, (.50, .52, .94), (.52, .52, .82), dict(noir=1)),   # elle arrive avec un brin de paille
 (3.6, 6.2, 'n_vie', 0, 0, 1, C, (.50, .48, .93), {}),                    # une botte de foin dans un arbre
 (6.2, 9.9, 'n_bas', 0, 0, 1, C, (.52, .48, .90), {}),                    # c'est un immeuble
 (9.9, 12.3, 't_trous', 0, 0, 1, C, (.48, .50, .90), {}),                 # numéro cinq
 (12.3, 15.0, 'm_gros', 0, 0, 1, C, (.52, .48, .90), {}),                 # Monique
 (15.0, 18.2, 'm_profil', 0, 0, 1, C, (.48, .50, .90), {}),               # un tisserin républicain
 (18.2, 21.9, 'm_toit', 0, 0, 1, (.52, .54, .92), (.50, .50, .78), {}),   # quinze centimètres
 (21.9, 25.3, 'm_sol', 0, 0, 1, C, (.48, .52, .90), {}),                  # toute seule
 (25.3, 28.4, 'm_voisins', 0, 0, 1, (.40, .46, .72), (.48, .50, .96), {}),   # jamais seule
 (28.4, 31.0, 'm_gros', 34, 0, 1, (.52, .40, .72), (.53, .40, .64), {}),  # pas banale
 (31.0, 34.7, 'm_sol', 24, 0, 1, (.56, .58, .74), (.60, .60, .66), {}),   # même les cailloux
 (34.7, 37.1, 'n_vie', 30, 0, 1, (.50, .52, .66), (.50, .52, .58), {}),   # une colonie
 (37.1, 38.8, 'm_voisins', 50, 0, 1, (.62, .46, .66), (.60, .46, .70), {}),   # ses voisins
 (38.8, 42.1, 'n_bas', 30, 0, 1, (.50, .50, .76), C, {}),                 # le plus grand nid du monde
 (42.1, 46.7, 't_trous', 0, 0, 1, (.52, .52, .80), (.50, .50, .98), {}),  # des dizaines d'appartements
 (46.7, 49.2, 't_tete', 4, 0, 1, C, (.52, .44, .86), {}),                 # chacun sa chambre
 (49.2, 53.2, 'm_toit', 4, 0, 1, (.48, .50, .72), C, {}),                 # tout le monde partage le toit
 (53.2, 57.6, 'm_voisins', 4, 0, 1, C, (.50, .46, .82), {}),              # la copropriété
 (57.6, 59.7, 'm_perche', 0, 0, 1, C, (.50, .48, .92), {}),               # point numéro un
 (59.7, 64.0, 't_brin', 0, 0, 1, C, (.44, .50, .82), {}),                 # des brindilles
 (64.0, 66.7, 'n_soleil', 0, 0, 1, C, (.50, .50, .94), {}),               # brûlant le jour
 (66.7, 69.4, ('n_soleil', 'n_nuit'), 20, 0, 1, (.50, .50, .94), (.50, .50, .90), {}),   # très froid la nuit
 (69.4, 71.5, 't_tete', 46, 0, 1, (.50, .46, .92), (.50, .46, .86), {}),  # à l'intérieur : elle rentre
 (71.5, 75.4, 'c_jour', 0, 0, 1, C, (.51, .50, .88), {}),                 # la paille isole, plus frais
 (75.4, 77.6, 'c_nuit', 0, 0, 1, (.47, .52, .90), (.47, .52, .84), {}),   # plus doux la nuit
 (77.6, 80.2, 'c_jour', 36, 0, 1, (.53, .48, .70), (.53, .48, .64), {}),  # la climatisation
 (80.2, 83.2, 'n_soleil', 10, 0, 1, (.55, .54, .62), (.54, .52, .70), {}),   # sans facture
 (83.2, 86.1, 'm_perche', 20, 0, 1, (.42, .46, .70), (.44, .46, .78), {}),   # elle ne paie rien
 (86.1, 88.9, 'm_gros', 10, 0, 1, (.52, .42, .82), (.52, .42, .74), {}),  # comment elle fait
 (88.9, 93.0, 'f_pose', 0, 0, 1, C, (.52, .50, .88), {}),                 # le fauconnet d'Afrique
 (93.0, 95.1, 'f_gros', 0, 0, 1, C, (.52, .48, .92), {}),                 # tout petit faucon
 (95.1, 99.6, 'f_voisin', 0, 0, 1, C, (.52, .50, .90), {}),               # il s'installe
 (99.6, 102.6, 'f_gros', 26, 0, 1, (.54, .38, .66), (.55, .38, .58), {}), # il mange parfois
 (102.6, 106.8, 'f_pose', 6, 0, 1, (.52, .46, .72), (.52, .48, .84), {}), # là depuis des années
 (106.8, 109.7, 'f_voisin', 40, 0, 1, (.70, .46, .58), (.68, .46, .62), {}),   # il mange tes voisins
 (109.7, 111.5, 'm_profil', 46, 0, 1, (.45, .42, .66), (.44, .42, .62), {}),  # appeler quelqu'un
 (111.5, 115.0, 'n_soir', 0, 0, 1, C, (.48, .50, .92), {}),               # plus de cent ans
 (115.0, 116.5, 'm_vol', 12, 0, 1, (.50, .46, .80), (.52, .48, .80), {}), # les générations passent
 (116.5, 119.8, 't_brin', 8, 0, 1, (.42, .46, .70), (.42, .44, .62), {}), # la paille se renouvelle
 (119.8, 122.4, 'm_perche', 6, 0, 1, (.46, .50, .86), C, {}),             # pas une grande architecte
 (122.4, 124.7, 'm_gros', 40, 0, 1, C, (.52, .46, .88), {}),              # elle a compris une chose
 (124.7, 126.9, 'c_jour', 10, 0, 1, (.52, .50, .84), (.51, .50, .90), {}),   # seule, une chambre
 (126.9, 130.1, 'n_bas', 8, 0, 1, (.50, .50, .70), C, {}),                # à plusieurs, un immeuble
 (130.1, 133.7, 'n_soir', 0, 0, 1, (.45, .52, .80), C, {})]               # toujours pas d'ascenseur
T = [(10.7, 12.3, 'N° 5', ''), (12.6, 15.0, 'MONIQUE', 'Tisserin républicain  ·  désert du Kalahari'), (19.6, 21.9, '15 CENTIMÈTRES', 'un petit oiseau brun'), (39.2, 42.1, 'LE PLUS GRAND NID', "d'oiseaux du monde"), (91.5, 93.0, "FAUCONNET D'AFRIQUE", 'un tout petit faucon'), (112.6, 115.0, '100 ANS', "l'âge de certains de ces nids")]
MUSIQUES = [('Local Forecast - Elevator', 0.0, 34.2, .11), ('Bossa Antigua', 34.8, 63.6, .13), ('Carefree', 69.4, 88.2, .13), ('Sneaky Snitch', 88.6, 111.2, .11), ('Bossa Antigua', 111.8, 133.6, .13)]
BOUCLE = {}
PLUME = {p: {'g': .015, 'd': .015, 'h': .015, 'b': .015} for p in ('m_perche', 'm_gros', 'm_profil', 'm_voisins', 'm_vol', 'm_sol', 'm_toit', 't_trous', 't_brin', 't_tete', 'c_jour', 'c_nuit', 'f_pose', 'f_gros', 'f_voisin')}
FOND_TEXTE = ('15 CENTIMÈTRES', 'MONIQUE')
def besoin():
    N = {}
    for a, b, p, d, m, v, *_ in S:
        for q in (p if isinstance(p, tuple) else (p,)): n = round(b * 24) - round(a * 24); N[q] = max(N.get(q, -1), m[1] if isinstance(m, tuple) else int(d + (n + 1) * v))
    N['n_nuit'] = 0; return N   # nuit immobile : une image, fondue avec le jour
if __name__ == '__main__':
    N = besoin(); print(N); print('TOTAL', sum(N.values()) + len(N), '| plans', len(N), '| continuité', all(abs(x[1] - y[0]) < 1e-6 for x, y in zip(S, S[1:])), '| fin', S[-1][1] == FIN)
    print('cadres hors image', [(x[0], x[2]) for x in S for c in x[6:8] if min(c[0], c[1]) - c[2] / 2 < -.001 or max(c[0], c[1]) + c[2] / 2 > 1.001])
