# Découpage de Papy Jean-Claude, version documentaire (mêmes conventions que plan_jessica_n)
DOSSIER = 'ep01_les_immortels'; FIN = 123.6
V = [('s3_00', 3.6), ('s3_01', 14.9), ('s3_02', 33.4), ('s3_03', 48.5), ('s3_04', 66.1), ('s3_05', 78.0), ('s3_06', 98.5), ('s3_07', 113.1)]
C = (.5, .5, .985)
S = [
 (0.0, 5.0, 'jc_surgit', 0, 0, 1, C, (.51, .47, .90), dict(noir=1)),
 (5.0, 8.5, 'jc_passe', 0, 0, 1, C, (.52, .47, .90), {}),   # un requin, énorme, plus de cinq mètres
 (8.5, 11.7, 'jc_proie', 0, 0, 1, C, (.47, .50, .92), {}),   # il fonce sur sa proie
 (11.7, 14.6, 'jc_proie', 77, 0, 1, (.56, .335, .62), (.63, .335, .65), {}),   # … un kilomètre à l'heure : la morue s'en va
 (14.6, 18.0, 'jc_gros', 0, 0, 1, C, (.54, .46, .88), {}),   # je vous présente Papy Jean-Claude
 (18.0, 21.6, 'jc_banquise', 0, 0, 1, C, (.50, .48, .86), {}),
 (21.6, 24.2, 'jc_queue', 0, 0, 1, C, (.46, .47, .88), {}),
 (24.2, 27.6, 'jc_face', 0, 0, 1, C, (.49, .47, .86), {}),   # il n'est pas pressé
 (27.6, 30.2, 'jc_large', 0, 0, 1, C, (.51, .49, .90), {}),
 (30.2, 33.2, 'jc_dessus', 0, 0, 1, C, (.50, .50, .92), {}),   # très, très long
 (33.2, 36.2, 'jc_branchies', 0, 0, 1, C, (.52, .52, .88), {}),
 (36.2, 38.1, 'jc_gros', 36, 0, 1, (.62, .40, .62), (.66, .39, .55), {}),
 (38.1, 41.9, 'jc_oeil', 0, 0, 1, (.52, .48, .94), (.62, .42, .66), {}),   # le cristallin de leurs yeux
 (41.9, 45.3, 'jc_dessous', 0, 0, 1, C, (.50, .50, .90), {}),   # 270 ans
 (45.3, 48.3, 'jc_banquise', 22, 0, 1, (.52, .47, .66), (.55, .47, .58), {}),
 (48.3, 51.6, 'jc_passe', 0, 0, 1, (.70, .46, .58), (.73, .45, .54), {}),
 (51.6, 54.4, 'jc_face', 26, 0, 1, (.49, .44, .66), (.49, .45, .58), {}),   # Louis XIV
 (54.4, 57.6, 'jc_queue', 16, 0, 1, (.42, .44, .74), (.46, .44, .82), {}),
 (57.6, 61.2, 'jc_bouche', 0, 0, 1, C, (.54, .50, .86), {}),   # il ne s'en porte pas plus mal
 (61.2, 65.7, 'jc_large', 0, 0, 1, (.47, .45, .72), (.55, .46, .82), {}),   # le vertébré qui vit le plus longtemps
 (65.7, 68.6, 'jc_dessus', 22, 0, 1, (.55, .42, .68), (.58, .38, .62), {}),
 (68.6, 72.4, 'jc_jeune', 0, 0, 1, C, (.50, .52, .90), {}),   # adulte vers 150 ans
 (72.4, 74.9, 'jc_jeune', 8, 0, 1, (.50, .57, .56), (.68, .57, .52), {}),   # 150 ans d'adolescence
 (74.9, 77.7, 'jc_gros', 12, 0, 1, (.56, .44, .78), (.58, .43, .72), {}),   # imagine les parents
 (77.7, 80.5, 'jc_surgit', 52, 0, 1, (.54, .46, .74), (.60, .45, .64), {}),
 (80.5, 85.0, 'jc_oeil', 0, 0, 1, (.54, .46, .82), (.60, .38, .56), {}),   # un minuscule parasite accroché à l'œil
 (85.0, 87.5, 'jc_parasite', 0, 0, 1, C, (.51, .45, .84), {}),   # qui abîme leur vue
 (87.5, 91.3, 'jc_dessous', 0, 0, 1, (.55, .42, .74), (.50, .48, .86), {}),   # vieux, lent
 (91.3, 93.3, 'jc_parasite', 12, 0, 1, (.52, .36, .66), (.53, .34, .58), {}),   # il voit mal
 (93.3, 96.6, 'jc_passe', 4, 0, 1, (.50, .48, .94), (.55, .46, .82), {}),   # toujours là
 (96.6, 98.6, 'jc_face', 46, 0, 1, (.49, .44, .60), (.49, .45, .54), {}),   # respect, papy
 (98.6, 102.9, 'jc_banquise', 0, 0, 1, (.50, .50, .985), (.48, .47, .80), {}),   # le froid
 (102.9, 105.4, 'jc_queue', 32, 0, 1, (.45, .47, .94), (.42, .46, .88), {}),   # son corps tourne au ralenti
 (105.4, 108.7, 'jc_jeune', 12, 0, 1, (.52, .46, .84), (.52, .48, .94), {}),   # un centimètre par an
 (108.7, 110.7, 'jc_branchies', 24, 0, 1, (.56, .60, .66), (.56, .61, .60), {}),   # il vit lentement
 (110.7, 113.0, 'jc_large', 50, 0, 1, (.56, .44, .62), (.57, .43, .58), {}),
 (113.0, 115.3, 'jc_gros', 24, 0, 1, C, (.53, .47, .93), {}),   # huit sur dix
 (115.3, 118.1, 'jc_dessous', 20, 0, 1, C, (.49, .50, .92), {}),
 (118.1, 123.6, 'jc_loin', 0, 0, 1, C, (.52, .48, .84), {})]   # il s'enfonce dans le noir
T = [(3.7, 6.0, 'N° 3', ''), (12.8, 14.5, '1 KM/H', 'sa vitesse de croisière'), (15.7, 20.0, 'PAPY JEAN-CLAUDE', 'Requin du Groenland  ·  océan Arctique'), (43.9, 48.0, '270 ANS AU MOINS', 'peut-être même autour de 400'), (70.8, 74.4, '150 ANS', "l'âge où il devient adulte"), (106.6, 109.2, '1 CM PAR AN', 'sa croissance')]
MUSIQUES = [('Investigations', 0.0, 8.6, .07), ('Fluffing a Duck', 14.7, 33.0, .055), ('Spy Glass', 33.2, 65.4, .08), ('Scheming Weasel faster', 65.9, 77.6, .055), ('Investigations', 78.0, 97.6, .07), ('Pamgaea', 98.4, 123.4, .07)]
ACTION = [('Stormfront', 32, .3, 5.4, -23, 0), ('Volatile Reaction', 24, 8.3, 11.85, -20, 1)]
BOUCLE = {}
SANS_POUSSIERE = ('jc_oeil', 'jc_parasite')
def besoin():
    N = {}
    for a, b, p, d, m, v, *_ in S: n = round(b * 24) - round(a * 24); N[p] = max(N.get(p, -1), m[1] if isinstance(m, tuple) else int(d + (n + 1) * v))
    return N
if __name__ == '__main__':
    N = besoin(); print(N); print('TOTAL', sum(N.values()) + len(N), '| plans', len(N), '| continuité', all(abs(x[1] - y[0]) < 1e-6 for x, y in zip(S, S[1:])), '| fin', S[-1][1] == FIN)
