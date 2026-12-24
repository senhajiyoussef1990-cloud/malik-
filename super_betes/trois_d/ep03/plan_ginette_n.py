# Découpage de Ginette, puce du chat (mêmes conventions que plan_gilbert_n), calé sur les mots de voix/repliques.json
DOSSIER = 'ep03_les_costauds'; FIN = 132.6
V = [('s6_00', 3.4), ('s6_01', 30.2), ('s6_02', 49.3), ('s6_03', 79.3), ('s6_04', 94.5), ('s6_05', 110.0), ('s6_06', 124.1)]
C = (.5, .5, .985)
S = [
 (0.0, 2.4, 'g_saut', 0, 0, 1, C, (.48, .52, .92), {}),                              # elle disparaît d'un bond
 (2.4, 6.0, 'g_large', 5, 0, 1, C, (.51, .47, .92), {}),                             # objet volant non identifié
 (6.0, 9.1, 'g_vol', 0, 0, 1, C, (.50, .49, .88), {}),                               # ah non, c'est Ginette
 (9.1, 11.3, 'g_detente', 20, 0, 1, C, (.48, .46, .92), {}),                         # elle saute, c'est tout
 (11.3, 14.3, 'g_tete', 0, 0, 1, C, (.52, .50, .88), {}),                            # numéro 6
 (14.3, 17.4, 'g_marche', 0, 0, 1, C, C, {}),                                        # Ginette est une puce
 (17.4, 19.4, 'g_large', 27, 0, 1, (.50, .55, .80), (.51, .54, .74), {}),            # elle vit sur un chat
 (19.4, 22.6, 'g_fin', 0, 0, 1, C, (.52, .50, .90), {}),                             # deux ou trois millimètres
 (22.6, 24.6, 'g_soies', 48, 0, 1, C, (.47, .47, .88), {}),                          # pas d'ailes
 (24.6, 27.6, 'g_secoue', 0, 0, 1, C, (.49, .52, .90), {}),                          # un animal qui bouge tout le temps
 (27.6, 30.0, 'g_griffe', 14, 0, 1, C, (.52, .54, .88), {}),                         # un vrai problème
 (30.0, 33.8, 'g_face', 0, 0, 1, C, (.48, .52, .88), {}),                            # plate comme une feuille
 (33.8, 36.5, 'g_glisse', 2, 0, 1, C, (.49, .49, .92), {}),                          # elle glisse entre les poils
 (36.5, 39.4, 'g_secoue', 5, 0, 1, (.44, .60, .72), (.46, .61, .64), {}),            # le chat se gratte, se lèche
 (39.4, 41.0, 'g_face', 52, 0, 1, (.48, .56, .74), (.48, .57, .68), {}),             # se tortille
 (41.0, 44.3, 'g_grimpe', 0, 0, 1, C, (.51, .47, .92), {}),                          # Ginette, elle, se promène
 (44.3, 46.8, 'g_marche', 13, 0, 1, (.50, .58, .80), (.55, .58, .76), {}),           # le colocataire
 (46.8, 49.2, 'g_tete', 14, 0, 1, (.56, .52, .74), (.58, .53, .66), {}),             # pas à le mettre dehors
 (49.2, 51.1, 'g_saut', 4, 0, 1, (.46, .56, .84), (.46, .52, .90), {}),              # son vrai talent
 (51.1, 52.4, 'g_detente', 34, 0, 1, (.46, .50, .92), (.48, .46, .90), {}),              # son vrai talent, c'est le saut
 (52.4, 55.2, 'g_fin', 14, 0, 1, (.48, .60, .72), (.46, .61, .64), {}),              # pas besoin de gros muscles
 (55.2, 58.0, 'g_ressort', 0, (0, 15), 1, C, (.52, .48, .86), {}),                   # elle a un ressort
 (58.0, 60.1, 'g_soies', 46, 0, 1, (.62, .52, .74), (.60, .52, .66), {}),            # dans son corps
 (60.1, 62.1, 'g_marche', 22, 0, 1, (.48, .56, .66), (.55, .56, .62), {}),           # un caoutchouc naturel
 (62.1, 64.3, 'g_ressort', 0, (0, 15), 1, (.60, .46, .62), (.60, .45, .50), {}),     # la résiline
 (64.3, 67.3, 'g_ressort', 11, 0, 1, C, (.50, .52, .88), {}),                        # elle le comprime doucement
 (67.3, 71.6, 'g_arme', 0, 0, 1, C, (.51, .54, .84), {}),                            # elle le bloque, comme un piège armé
 (71.6, 74.6, 'g_griffe', 0, 0, 1, (.52, .52, .84), (.54, .54, .76), {}),            # de la mécanique
 (74.6, 76.6, 'g_ressort', 68, (68, 83), 1, (.40, .60, .72), (.38, .60, .64), {}),   # de la mécanique (ressort armé)
 (76.6, 79.1, 'g_tete', 10, 0, 1, (.50, .50, .92), (.53, .50, .82), {}),             # encore plus vexant
 (79.1, 80.9, 'g_arme', 66, (66, 103), 1, (.62, .56, .66), (.63, .56, .56), {}),     # quand elle libère le ressort
 (80.9, 83.5, 'g_detente', 13, 0, 1, C, (.49, .47, .94), {}),                        # elle s'envole
 (83.5, 87.3, 'g_vol', 6, 0, 1, C, (.50, .50, .90), {}),                             # cent fois sa taille
 (87.3, 90.6, 'g_large', 4, 0, 1, (.50, .48, .88), (.51, .46, .82), {}),            # un immeuble de 50 étages
 (90.6, 92.5, 'g_vol', 52, 0, 1, (.50, .50, .74), (.50, .50, .66), {}),              # 50 étages
 (92.5, 94.3, 'g_glisse', 18, 0, 1, (.47, .50, .80), (.48, .47, .76), {}),           # pour aller chercher le pain
 (94.3, 96.0, 'g_saut', 12, 0, 1, (.48, .54, .74), (.48, .50, .80), {}),             # le départ est violent
 (96.0, 99.6, 'g_detente', 3, 0, 1, (.44, .56, .80), (.46, .44, .88), {}),           # plus de cent fois la gravité
 (99.6, 103.9, 'g_vol', 0, 0, 1, (.50, .50, .80), (.50, .50, .70), {}),              # un pilote de chasse
 (103.9, 106.8, 'g_fin', 0, 0, 1, (.62, .45, .66), (.63, .44, .56), {}),             # elle ne sent rien
 (106.8, 109.7, 'g_soies', 0, 0, 1, C, (.45, .45, .84), {}),                         # un peu décoiffé ses poils
 (109.7, 111.6, 'g_detente', 22, 0, 1, (.50, .50, .90), (.50, .46, .84), {}),        # elle change de maison
 (111.6, 113.6, 'g_vol', 30, 0, 1, (.50, .48, .92), (.50, .48, .84), {}),            # en un bond
 (113.6, 115.3, 'g_chien', 0, 0, 1, C, (.49, .52, .92), {}),                         # du chat au chien
 (115.3, 117.0, 'g_canape', 0, 0, 1, C, (.49, .52, .92), {}),                        # du chien au canapé
 (117.0, 119.6, 'g_toi', 0, 0, 1, C, (.50, .48, .86), {}),                           # du canapé à toi
 (119.6, 122.0, 'g_chien', 24, 0, 1, (.52, .62, .74), (.56, .62, .66), {}),          # elle ne paie pas le loyer
 (122.0, 124.0, 'g_grimpe', 24, 0, 1, (.50, .48, .84), (.52, .44, .80), {}),         # elle déménage toute seule
 (124.0, 126.2, 'g_tete', 18, 0, 1, C, (.55, .50, .80), {}),                         # pas la plus forte
 (126.2, 129.2, 'g_fin', 10, 0, 1, (.50, .50, .94), (.56, .48, .80), {}),            # elle a compris un truc
 (129.2, 131.2, 'g_saut', 3, 0, 1, C, (.48, .50, .94), {}),                          # on prend un ressort
 (131.2, 132.6, 'g_vol', 8, 0, 1, (.50, .50, .96), (.50, .50, .88), {})]                          # on prend un ressort
T = [(11.5, 14.1, 'N° 6', ''), (14.6, 18.0, 'GINETTE', 'Puce du chat  ·  partout dans le monde'), (20.4, 22.5, '2 À 3 MM', 'et pas d’ailes'), (62.4, 65.0, 'LA RÉSILINE', 'un caoutchouc naturel'), (84.8, 87.2, '100 FOIS', 'sa propre taille, en un bond'), (98.2, 100.4, 'PLUS DE 100 G', 'au décollage')]
MUSIQUES = [('Carefree', 0.0, 48.9, .08), ('Investigations', 49.2, 66.6, .08), ('Fig Leaf Rag', 100.2, 132.4, .08)]
ACTION = [('Stormfront', 32, 66.8, 81.3, -21, 0), ('Movement Proposition', 4, 81.3, 100.6, -20, 0)]
BOUCLE = {}
def besoin():
    N = {}
    for a, b, p, d, m, v, *_ in S:
        n = round(b * 24) - round(a * 24)
        for q in (p if isinstance(p, tuple) else (p,)): N[q] = max(N.get(q, -1), m[1] if isinstance(m, tuple) else int(d + (n + 1) * v))
    return N
if __name__ == '__main__':
    N = besoin(); print(N); print('TOTAL', sum(N.values()) + len(N), '| plans', len(N), '| continuité', all(abs(x[1] - y[0]) < 1e-6 for x, y in zip(S, S[1:])), '| fin', S[-1][1] == FIN)
