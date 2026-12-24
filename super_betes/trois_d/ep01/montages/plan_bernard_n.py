# Découpage de Bernard, version documentaire (mêmes conventions que plan_gilbert_n) ; aller-retour 0-48 = un souffle de 4 s
DOSSIER = 'ep01_les_immortels'; FIN = 128.8
V = [('s4_00', 3.6), ('s4_01', 27.1), ('s4_02', 34.9), ('s4_03', 65.3), ('s4_04', 75.2), ('s4_05', 110.8), ('s4_06', 122.1)]
C = (.5, .5, .985); I48 = (0, 48)
S = [
 (0.0, 3.4, 'b_creuse', 0, 0, 1, C, (.53, .52, .88), dict(noir=1)),
 (3.4, 6.2, 'b_profil', 0, 0, 1, C, (.52, .51, .92), {}),                       # numéro quatre, je vous présente
 (6.2, 10.3, 'b_face', 0, (0, 83), 1, (.5, .5, .94), (.51, .50, .82), {}),      # Bernard
 (10.3, 12.5, 'b_tub', 0, 0, 1, C, (.52, .5, .92), {}),                         # on ne va pas se mentir
 (12.5, 15.9, 'b_profil', 40, (40, 89), 1, (.55, .5, .80), (.58, .49, .70), {}), # la tête d'une saucisse
 (15.9, 18.5, 'b_peau', 0, 1, 1, C, (.47, .52, .88), {}),                       # pas de poils, tout fripé
 (18.5, 21.8, 'b_dents', 0, 0, 1, C, (.53, .54, .86), {}),                      # ses dents sortent
 (21.8, 24.1, 'b_creuseg', 0, 0, 1, C, (.55, .52, .90), {}),                    # lèvres fermées derrière les dents
 (24.1, 26.8, 'b_creuse', 28, 0, 1, (.56, .54, .74), (.58, .55, .66), {}),      # la terre en creusant
 (26.8, 29.8, 'b_face', 10, (10, 83), 1, (.51, .46, .66), (.51, .45, .58), {}), # concours de beauté
 (29.8, 31.3, 'b_tub', 38, 0, 1, (.5, .52, .74), (.5, .52, .70), {}),           # il s'en fiche
 (31.3, 34.6, 'b_marche', 0, 0, 1, C, (.53, .52, .90), {}),                     # pouvoirs de super-héros
 (34.6, 39.4, 'b_souris', 0, (0, 71), 1, C, (.53, .48, .86), {}),               # une souris vit deux ou trois ans
 (39.4, 42.7, 'b_dents', 20, (10, 79), 1, (.42, .44, .80), (.36, .40, .70), {}),   # Bernard, plus de trente ans
 (42.7, 46.4, 'b_tas', 30, 1, 1, (.42, .55, .74), (.45, .54, .80), {}),         # le record
 (46.4, 50.4, 'b_course', 0, 0, .9, C, (.51, .5, .94), {}),                     # ne vieillit presque pas
 (50.4, 53.2, 'b_peau', 12, 1, 1, (.46, .52, .80), (.42, .50, .72), {}),        # son cœur
 (53.2, 55.9, 'b_recule', 14, 0, 1, C, C, {}),                                  # comme ceux d'un jeune
 (55.9, 60.4, 'b_course', 8, 0, .74, (.47, .54, .80), (.53, .54, .80), {}),     # le cent mètres
 (60.4, 62.4, 'b_face', 48, (20, 83), 1, (.52, .44, .74), (.52, .44, .70), {}), # en slip
 (62.4, 64.9, 'b_recule', 32, 0, .8, (.44, .52, .78), (.40, .52, .74), {}),     # pas de poils
 (64.9, 68.6, 'b_profil', 0, 0, 1, (.52, .5, .88), (.56, .49, .74), {}),        # résistant au cancer
 (68.6, 71.2, 'b_tasd', 0, 1, 1, (.5, .5, .90), (.52, .5, .98), {}),            # observé des milliers
 (71.2, 74.8, 'b_dents', 0, 0, .9, (.5, .52, .92), (.47, .48, .80), {}),        # extrêmement rare
 (74.8, 76.9, 'b_creuseg', 44, 0, 1, (.5, .5, .92), (.54, .52, .84), {}),       # le meilleur pour la fin
 (76.9, 81.4, 'b_tas', 0, 1, 1, C, (.5, .5, .90), {}),                          # des dizaines, des centaines de collègues
 (81.4, 85.2, 'b_file', 0, 0, .93, C, (.5, .53, .92), {}),                      # entassés dans des tunnels
 (85.2, 89.4, 'b_croise', 0, 0, .95, C, (.49, .5, .92), {}),                    # open space, sous terre
 (89.4, 92.5, 'b_tasd', 10, 1, 1, (.46, .44, .72), (.44, .46, .64), {}),        # une astuce
 (92.5, 97.7, 'b_immo', 24, I48, 1, C, (.52, .52, .86), {}),                    # privé d'oxygène, dix-huit minutes
 (97.7, 100.2, 'b_souffle', 0, I48, 1, C, (.51, .5, .93), {}),                  # son corps change de carburant
 (100.2, 104.9, 'b_immog', 24, I48, 1, C, (.53, .50, .86), {}),                 # de l'essence à l'électrique
 (104.9, 108.0, 'b_souffle', 24, I48, 1, (.45, .52, .84), (.42, .54, .74), {}), # son cœur ralentit
 (108.0, 110.6, 'b_immo', 0, I48, 1, (.60, .52, .74), (.62, .52, .68), {}),     # il attend que ça passe
 (110.6, 112.9, 'b_reveil', 0, 0, 1, C, (.52, .48, .90), {}),                   # le pouvoir de Bernard
 (112.9, 114.6, 'b_marche', 30, 0, 1, (.50, .54, .82), (.54, .55, .80), {}),    # en pleine forme
 (114.6, 118.5, 'b_immog', 0, I48, 1, (.58, .52, .76), (.60, .50, .68), {}),    # retenir sa respiration
 (118.5, 122.0, 'b_face', 0, (0, 83), 1, (.5, .47, .80), (.51, .45, .62), {}),  # sa tête, réfléchis bien
 (122.0, 125.0, 'b_profil', 44, (44, 89), 1, C, (.52, .5, .90), {}),            # sept et demi
 (125.0, 128.8, 'b_tas', 14, 1, 1, (.5, .5, .92), C, {})]                       # le courage d'affronter le miroir
T = [(3.7, 6.0, 'N° 4', ''), (6.7, 10.0, 'BERNARD', 'Rat-taupe nu  ·  Afrique de l’Est'), (36.6, 39.2, '2 OU 3 ANS', 'pour une souris'), (40.9, 45.8, '37 ANS', 'le record de l’espèce, et même un peu plus'), (95.0, 97.5, '18 MINUTES', 'sans oxygène'), (122.1, 124.8, '7,5 / 10', '')]
MUSIQUES = [('Investigations', 3.0, 30.8, .09), ('Bossa Antigua', 34.6, 56.0, .08), ('Smooth Lovin', 62.6, 89.6, .08), ('Quirky Dog', 110.8, 128.4, .09)]
ACTION = [('Movement Proposition', 4, 0.0, 3.7, -19, 0), ('Chase', 24, 30.9, 35.1, -20, 0), ('Run Amok', 0, 55.6, 62.2, -24, 0), ('Hitman', 12, 91.8, 110.7, -25, 0)]
BOUCLE = dict(b_peau=47, b_tas=95, b_tasd=47)
def besoin():
    N = {}
    for a, b, p, d, m, v, *_ in S:
        if m == 1: N[p] = max(N.get(p, -1), BOUCLE[p]); continue
        n = round(b * 24) - round(a * 24); N[p] = max(N.get(p, -1), m[1] if isinstance(m, tuple) else int(d + (n + 1) * v))
    return N
if __name__ == '__main__':
    N = besoin(); print(N); print('TOTAL', sum(N.values()) + len(N), '| plans', len(N), '| continuité', all(abs(x[1] - y[0]) < 1e-6 for x, y in zip(S, S[1:])), '| fin', S[-1][1] == FIN, '| doublons', [x[2] for x, y in zip(S, S[1:]) if x[2] == y[2]])
