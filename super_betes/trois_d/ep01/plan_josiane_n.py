# Découpage de Josiane, version documentaire (mêmes conventions que plan_gilbert_n)
DOSSIER = 'ep01_les_immortels'; FIN = 113.0
V = [('s1_00', 3.6), ('s1_01', 22.5), ('s1_02', 39.0), ('s1_03', 56.3), ('s1_04', 74.5), ('s1_05', 86.3), ('s1_06', 100.2)]
C = (.5, .5, .985)
S = [
 (0.0, 3.7, 'jo_banc', 0, 0, 1, C, (.48, .49, .88), dict(noir=1)),            # action sans parole : elles montent
 (3.7, 8.6, 'jo_petite', 0, 1, 1, C, (.42, .50, .72), {}),                    # plus petite que l'ongle (feuille de posidonie à côté)
 (8.6, 11.7, 'jo_estomac', 0, 1, 1, C, (.52, .52, .86), {}),                  # pas de cerveau, pas de coeur, pas d'os : on voit au travers
 (11.7, 15.2, 'jo_nage', 0, 0, 1, C, (.48, .47, .90), {}),                    # je vous présente Josiane
 (15.2, 19.3, 'jo_dessous', 0, 1, 1, C, (.50, .46, .88), {}),                 # ne jamais mourir de vieillesse
 (19.3, 22.4, 'jo_estomac', 30, 1, 1, (.52, .50, .74), (.53, .52, .64), {}),  # sans cerveau
 (22.4, 26.2, 'jo_polype', 0, 1, 1, (.50, .54, .90), C, {}),                  # accrochée au fond de la mer
 (26.2, 30.6, 'jo_polype', 20, 1, 1, (.62, .60, .62), (.60, .56, .52), {}),   # petite tige : un polype
 (30.6, 34.7, 'jo_bourgeon', 0, 0, 1, C, (.55, .49, .92), {}),                # le polype fabrique des méduses, qui nagent
 (34.7, 36.0, 'jo_tent', 0, 1, 1, C, (.50, .50, .94), {}),                    # font des bébés
 (36.0, 38.8, 'jo_vieille', 24, 0, 1, C, (.47, .54, .90), {}),                # et meurent
 (38.8, 42.4, 'jo_vieille', 0, 0, 1, (.50, .44, .78), (.46, .48, .70), {}),   # vieille, blessée
 (42.4, 45.9, 'jo_dessus', 0, 1, 1, C, (.49, .50, .86), {}),                  # plus rien dans le frigo, elle ne meurt pas
 (45.9, 48.4, 'jo_coule', 20, 0, 1, C, (.50, .54, .92), {}),                  # elle coule au fond
 (48.4, 51.6, 'jo_boule', 12, 0, 1, C, (.50, .55, .84), {}),                  # elle se roule en boule
 (51.6, 55.8, 'jo_repousse', 6, 0, 1, (.50, .53, .90), C, {}),                # et redevient un polype
 (55.8, 60.2, 'jo_repousse', 97, (60, 97), -.5, (.42, .42, .62), (.46, .40, .54), {}),
 (60.2, 64.0, 'jo_banc', 10, 0, 1, (.36, .52, .66), (.38, .50, .58), {}),     # ta grand-mère
 (64.0, 66.9, 'jo_boule', 46, 0, .6, (.48, .60, .62), (.48, .62, .52), {}),   # redevenait un bébé
 (66.9, 69.9, 'jo_bourgeon', 38, 0, .8, (.60, .48, .74), (.63, .42, .66), {}),# puis regrandissait
 (69.9, 74.3, 'jo_tent', 12, 1, 1, (.46, .56, .80), (.52, .52, .70), {}),     # encore et encore
 (74.3, 78.2, 'jo_cell', 0, 0, .55, C, (.52, .50, .86), {}),                  # ses cellules se reprogramment
 (78.2, 82.0, 'jo_cell', 42, 0, .5, (.42, .52, .66), (.44, .50, .56), {}),    # cellules jeunes
 (82.0, 86.2, 'jo_remonte', 0, 0, 1, C, (.49, .47, .90), {}),                 # biologiquement immortelle
 (86.2, 89.5, 'jo_dessous', 20, 1, 1, (.48, .42, .74), (.49, .40, .64), {}),  # attention, pas invincible
 (89.5, 93.3, 'jo_tortue', 0, 0, 1, C, C, {}),                                # une tortue la mange
 (93.3, 96.3, 'jo_coule', 0, 0, 1, (.50, .44, .84), (.51, .52, .76), {}),     # malade, elle peut mourir
 (96.3, 100.0, 'jo_nage', 12, 0, 1, (.46, .47, .80), (.46, .44, .72), {}),    # la vieillesse ? elle ne connaît pas
 (100.0, 103.2, 'jo_dessus', 30, 1, 1, (.48, .46, .70), (.49, .48, .80), {}), # dix sur dix, la reine
 (103.2, 106.4, 'jo_petite', 24, 1, 1, (.40, .50, .66), (.50, .50, .92), {}), # plus petite qu'une coccinelle
 (106.4, 109.0, 'jo_polype', 40, 1, 1, (.36, .56, .60), (.38, .54, .68), {}), # dans la nature
 (109.0, 113.0, 'jo_remonte', 4, 0, 1, (.52, .47, .80), C, {})]               # une légende
T = [(4.0, 6.4, 'N° 1', ''), (6.9, 8.5, 'QUELQUES MILLIMÈTRES', ''), (11.9, 15.0, 'JOSIANE', 'Méduse immortelle  ·  Méditerranée'), (28.8, 30.5, 'LE POLYPE', 'la petite tige où tout commence'), (53.4, 55.6, 'RETOUR EN POLYPE', 'elle remonte le temps'), (83.2, 86.0, 'IMMORTELLE', 'biologiquement')]
MUSIQUES = [('Overcast', 0.0, 45.6, .10), ('Pamgaea', 55.6, 86.0, .08), ('Overcast', 93.2, 112.8, .10)]
ACTION = [('Stormfront', 32, 45.6, 55.8, -21, 0), ('Volatile Reaction', 24, 88.6, 93.4, -20, 0)]
BOUCLE = dict(jo_petite=71, jo_estomac=71, jo_tent=71, jo_dessous=71, jo_dessus=71, jo_polype=71)   # 3 s
def besoin():
    N = {}
    for a, b, p, d, m, v, *_ in S: n = round(b * 24) - round(a * 24); N[p] = max(N.get(p, -1), m[1] if isinstance(m, tuple) else -1 if m == 1 else int(d + (n + 1) * v))
    return N
if __name__ == '__main__':
    N = besoin(); N = {p: max(n, BOUCLE.get(p, 0)) for p, n in N.items()}; print(N); print('TOTAL', sum(N.values()) + len(N), '| plans', len(N), '| continuité', all(abs(x[1] - y[0]) < 1e-6 for x, y in zip(S, S[1:])), '| fin', S[-1][1] == FIN)
