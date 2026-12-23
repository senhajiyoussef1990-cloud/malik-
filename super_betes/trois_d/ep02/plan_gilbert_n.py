# Découpage de Gilbert, version documentaire. V : voix (fichier, début) ; S : (début, fin, plan, 1re image, mode, vitesse, cadre début, cadre fin, options)
# mode : 0 une fois, 1 en boucle, (a, b) aller-retour ; cadre = (x, y, largeur) dans l'image calculée
DOSSIER = 'ep02_les_arnaqueurs'; FIN = 146.0
V = [('s6_00', 2.6), ('s6_01', 29.6), ('s6_02', 53.6), ('s6_03', 78.6), ('s6_04', 92.6), ('s6_05', 119.6), ('s6_06', 131.6)]
B = 1; C = (.5, .5, .985)
S = [
 (0.0, 3.9, 'n_route', 0, 1, 1, (.50, .50, .985), (.47, .54, .84), dict(noir=1)),
 (3.9, 8.1, 'n_nez', 12, 0, 1, C, (.48, .52, .93), {}),
 (8.1, 9.9, 'n_routeg', 34, 0, 1, C, (.48, .52, .90), {}),
 (9.9, 13.35, 'n_portrait', 0, 0, 1, C, (.51, .48, .90), {}),
 (13.35, 17.0, 'n_marche', 0, 0, 1, C, C, {}),
 (17.0, 18.35, 'n_profil', 0, 0, 1, C, (.53, .48, .94), {}),
 (18.35, 19.75, 'n_queue', 4, 0, 1, C, (.46, .54, .92), {}),
 (19.75, 24.0, 'n_fouille', 0, 0, 1, C, (.53, .54, .90), {}),
 (24.0, 29.3, 'n_vient', 0, 0, 1, C, (.52, .54, .92), {}),
 (29.3, 32.3, 'n_gueule', 0, 0, 1, C, (.53, .47, .90), {}),
 (32.3, 35.9, 'n_gueule', 72, (38, 86), 1, (.60, .48, .66), (.62, .49, .56), {}),
 (35.9, 37.9, 'n_approche', 0, 0, 1, C, C, {}),
 (37.9, 40.6, 'n_face', 8, 0, 1, C, (.49, .52, .90), {}),
 (40.6, 45.3, 'n_recule', 8, 0, 1, C, (.48, .52, .94), {}),
 (45.3, 47.1, 'n_gueule', 44, (38, 86), 1, (.54, .47, .86), (.55, .47, .80), {}),
 (47.1, 49.5, 'n_portrait', 40, 0, 1, (.52, .46, .80), (.53, .45, .74), {}),
 (49.5, 52.2, 'n_renardg', 12, 0, 1, C, (.48, .48, .92), {}),
 (52.2, 57.0, 'n_chute', 0, 0, 1, C, (.47, .55, .90), {}),
 (57.0, 59.7, 'n_mort', 0, 1, 1, C, (.47, .53, .90), {}),
 (59.7, 62.3, 'n_gros', 0, 1, 1, C, (.44, .53, .88), {}),
 (62.3, 65.2, 'n_flanc', 0, 1, 1, C, (.50, .50, .90), {}),
 (65.2, 69.3, 'n_dessus', 0, 1, 1, (.50, .50, .90), C, {}),
 (69.3, 74.6, 'n_gros', 10, 1, 1, (.42, .54, .74), (.42, .54, .62), {}),
 (74.6, 78.2, 'n_mort', 20, 1, 1, (.50, .52, .88), C, {}),
 (78.2, 85.8, 'n_arriere', 0, 1, 1, C, (.55, .54, .84), {}),
 (85.8, 88.7, 'n_degout', 0, 0, 1, C, (.49, .49, .92), {}),
 (88.7, 92.2, 'n_mouches', 0, 0, 1, C, (.48, .50, .90), {}),
 (92.2, 95.2, 'n_approche', 44, 0, 1, C, C, {}),
 (95.2, 99.5, 'n_renifle', 0, 0, 1, C, (.50, .53, .92), {}),
 (99.5, 103.3, 'n_part', 0, 0, 1, C, C, {}),
 (103.3, 110.0, ('n_mort', 'n_morts', 'n_mortn'), 0, 1, 1, C, (.49, .52, .93), {}),
 (110.0, 113.5, 'n_mouches', 84, (0, 100), 1, (.42, .52, .70), (.42, .52, .62), {}),
 (113.5, 117.6, 'n_oeil', 0, 0, 1, C, (.45, .52, .90), {}),
 (117.6, 124.4, 'n_reveil', 0, 0, 1, C, (.48, .50, .92), {}),
 (124.4, 127.2, 'n_portrait', 36, 0, 1, (.51, .47, .90), (.51, .47, .84), {}),
 (127.2, 131.3, 'n_recule', 36, (36, 100), -1, (.50, .52, .90), (.50, .52, .90), {}),
 (131.3, 137.5, 'n_vient', 0, 0, .9, (.50, .52, .94), (.52, .54, .90), {}),
 (137.5, 146.0, 'n_loin', 0, 0, 1, (.51, .52, .92), C, {})]
S[35] = (127.2, 131.3, 'n_profil', 0, (0, 60), 1, (.52, .48, .92), (.54, .47, .84), {})
T = [(10.2, 13.0, 'N° 6', ''), (13.7, 16.8, 'GILBERT', 'Opossum de Virginie  ·  Amérique du Nord'), (21.3, 23.8, 'MARSUPIAL', 'comme le kangourou'), (30.2, 35.4, '50 DENTS', 'record des mammifères d’Amérique du Nord'), (49.8, 52.0, '0 COURAGE', 'record aussi'), (62.6, 65.0, 'SON CŒUR RALENTIT', 'pour de vrai'), (69.8, 74.2, 'AUTOMATIQUE', 'comme un évanouissement')]
MUSIQUES = [('Investigations', 0.0, 29.4, .10), ('Sneaky Snitch', 29.4, 53.0, .10), ('Local Forecast - Elevator', 57.0, 117.4, .09), ('Thatched Villagers', 121.0, 145.6, .11)]
def besoin():   # images nécessaires pour chaque plan
    N = {}
    for a, b, p, d, m, v, *_ in S:
        n = round(b * 24) - round(a * 24)
        for q in (p if isinstance(p, tuple) else (p,)):
            if isinstance(m, tuple): f = m[1]
            elif m == 1: f = -1
            else: f = int(d + (n + 1) * v)
            N[q] = max(N.get(q, -1), f)
    return N
BOUCLE = dict(n_route=57, n_mort=57, n_flanc=57, n_dessus=57, n_arriere=57, n_morts=57, n_mortn=57, n_gros=62, n_routeg=62)   # respiration : 2,4 s ; salive : 2,6 s
if __name__ == '__main__':
    N = besoin(); tot = 0
    for p, f in N.items(): f = max(f, BOUCLE.get(p, 0)); tot += f + 1; print(p, f)
    print('TOTAL', tot, '| continuité', all(abs(x[1] - y[0]) < 1e-6 for x, y in zip(S, S[1:])))
